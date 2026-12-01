"""Portable checks for replay timing, output safety, and encoder selection."""

import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "export_episode.py"
SPEC = importlib.util.spec_from_file_location("export_episode", SCRIPT)
exporter = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = exporter
SPEC.loader.exec_module(exporter)


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.html = self.root / "replay.html"
        self.html.write_text("<!doctype html><title>Replay</title>", encoding="utf-8")

    def tearDown(self):
        self.temporary.cleanup()

    def args(self, *extra):
        return exporter.parser().parse_args(["--html", str(self.html), "--output", str(self.root / "out.mp4"), *extra])

    def test_non_integer_duration_includes_exact_endpoint(self):
        self.assertEqual(exporter.frame_times(125, 20, 0), [0, 50, 100, 125])

    def test_regular_frames_and_final_hold(self):
        times = exporter.frame_times(1000, 20, 1)
        self.assertEqual(times[:20], list(range(0, 1000, 50)))
        self.assertEqual(times[20:], [1000] * 20)

    def test_zero_duration_has_visible_final_frame(self):
        self.assertEqual(exporter.frame_times(0, 20, 0), [0])

    def test_invalid_schedule_values(self):
        for values in [(float("nan"), 20, 1), (float("inf"), 20, 1), (-1, 20, 1), (1, 0, 1), (1, 121, 1), (1, float("nan"), 1), (1, 20, -1)]:
            with self.subTest(values=values), self.assertRaises(exporter.ExportError):
                exporter.frame_times(*values)

    def test_existing_sidecar_is_protected(self):
        args = self.args()
        exporter.sidecar_path(args.output).write_text("old", encoding="utf-8")
        with self.assertRaises(exporter.ExportError):
            exporter.validate_args(args)
        args.overwrite = True
        exporter.validate_args(args)

    def test_timeout_must_be_positive(self):
        with self.assertRaises(exporter.ExportError):
            exporter.validate_args(self.args("--timeout-ms", "0"))

    def test_input_cannot_be_overwritten_even_with_flag(self):
        args = self.args("--overwrite")
        args.episode = exporter.sidecar_path(args.output)
        args.episode.write_text("{}", encoding="utf-8")
        with self.assertRaises(exporter.ExportError):
            exporter.validate_args(args)

    def test_gif_has_palette_filter_and_mp4_is_even_sized(self):
        gif = exporter.encoder_command("ffmpeg", self.root, self.root / "test.gif", 20)
        mp4 = exporter.encoder_command("ffmpeg", self.root, self.root / "test.mp4", 20)
        self.assertIn("palettegen", " ".join(gif))
        self.assertIn("paletteuse", " ".join(gif))
        self.assertIn("pad=ceil(iw/2)*2:ceil(ih/2)*2", mp4)
        self.assertIn("yuv420p", mp4)

    def test_publish_does_not_overwrite_racing_file(self):
        media = self.root / "temporary.mp4"
        meta = self.root / "temporary.json"
        output = self.root / "published.mp4"
        media.write_bytes(b"new")
        meta.write_text("{}", encoding="utf-8")
        output.write_bytes(b"old")
        with self.assertRaises(FileExistsError):
            exporter.publish(media, meta, output, False)
        self.assertEqual(output.read_bytes(), b"old")

    def test_encode_failure_preserves_previous_outputs(self):
        args = self.args("--overwrite")
        args.output.write_bytes(b"original")
        sidecar = exporter.sidecar_path(args.output)
        sidecar.write_text("original metadata", encoding="utf-8")
        result = type("Result", (), {"returncode": 1, "stderr": "encoder unavailable"})()
        with patch.object(exporter, "find_ffmpeg", return_value="ffmpeg"), patch.object(exporter, "capture", return_value=([0], 0)), patch.object(exporter.subprocess, "run", return_value=result):
            with self.assertRaises(exporter.ExportError):
                exporter.export(args)
        self.assertEqual(args.output.read_bytes(), b"original")
        self.assertEqual(sidecar.read_text(encoding="utf-8"), "original metadata")
        self.assertFalse(list(self.root.glob(".episode-export-*")))

    def test_publish_failure_restores_previous_outputs(self):
        media = self.root / "temporary.mp4"
        meta = self.root / "temporary.json"
        output = self.root / "published.mp4"
        sidecar = exporter.sidecar_path(output)
        media.write_bytes(b"new media")
        meta.write_text("new metadata", encoding="utf-8")
        output.write_bytes(b"old media")
        sidecar.write_text("old metadata", encoding="utf-8")
        real_replace = exporter.os.replace
        def replace(source, target):
            if source == meta:
                raise PermissionError("metadata publication failed")
            real_replace(source, target)
        with patch.object(exporter.os, "replace", side_effect=replace):
            with self.assertRaises(PermissionError):
                exporter.publish(media, meta, output, True)
        self.assertEqual(output.read_bytes(), b"old media")
        self.assertEqual(sidecar.read_text(encoding="utf-8"), "old metadata")

    def test_metadata_matches_successful_export(self):
        args = self.args()
        args.episode = self.root / 'input.json'
        args.episode.write_text('{}', encoding='utf-8')
        def encode(command, **kwargs):
            Path(command[-1]).write_bytes(b"encoded media")
            return type("Result", (), {"returncode": 0, "stderr": ""})()
        with patch.object(exporter, "find_ffmpeg", return_value="ffmpeg"), patch.object(exporter, "capture", return_value=([0, 50, 75], 75)), patch.object(exporter.subprocess, "run", side_effect=encode):
            metadata = exporter.export(args)
        self.assertEqual(metadata["viewport"], {"width": 720, "height": 720})
        self.assertEqual(metadata["encoded_size"], {"width": 720, "height": 720})
        self.assertEqual(metadata["frame_count"], 3)
        self.assertEqual(json.loads(exporter.sidecar_path(args.output).read_text(encoding="utf-8")), metadata)
        self.assertEqual(metadata["media_sha256"], exporter.sha256(args.output))
        self.assertEqual(metadata['output'], args.output.name)
        self.assertEqual(metadata['html']['path'], self.html.name)
        self.assertEqual(metadata['episode']['path'], 'input.json')
        self.assertNotIn(str(self.root), json.dumps(metadata))


@unittest.skipUnless(os.environ.get("EPISODE_EXPORT_BROWSER"), "Set EPISODE_EXPORT_BROWSER to run the real-browser timeout check.")
class BrowserIntegrationTests(unittest.TestCase):
    def test_unresolved_seek_fails_instead_of_hanging(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            html = directory / "replay.html"
            html.write_text("<script>window.episodeReplay = {durationMs: 0, seek: () => new Promise(() => {})};</script>", encoding="utf-8")
            args = exporter.parser().parse_args([
                "--html", str(html), "--output", str(directory / "unused.mp4"),
                "--browser-executable", os.environ["EPISODE_EXPORT_BROWSER"], "--timeout-ms", "3000",
            ])
            with self.assertRaisesRegex(Exception, "Renderer seek timed out"):
                exporter.capture(args, directory)
            self.assertFalse((directory / "unused.mp4").exists())


if __name__ == "__main__":
    unittest.main()
