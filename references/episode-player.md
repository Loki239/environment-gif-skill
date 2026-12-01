# Build and export an episode player

Follow the [portable publication rules](replay-contract.md#portable-publication): Linux/Bash examples, relative source references, and no personal absolute paths in deliverables or generated metadata.

Inputs: resolved environment source path and scenario, verified card, selected concept, episode data or an authorized recording plan, clean `renderer_dir`, generated-run `output_dir`, and evidence `work_dir`. Resolve missing destinations using the [contract's layout](replay-contract.md#clean-package-and-output-layout). If a build is requested without a chosen concept, use [visualization-design](visualization-design.md) and choose a suitable recommendation unless the user specifies otherwise. Obtain independent review of a substantive new design through [visualization-review](visualization-review.md) before implementing it; reuse a completed design review supplied by the coordinator. Limit this stage to two correction-and-review cycles. An authorized build does not require another user approval merely because the design review is complete.

The skill root is the parent of this references directory; the user's working project is separate. Read [replay contract](replay-contract.md) before coding. Use the canonical `scripts/export_episode.py` from the skill root, copying its unchanged tested implementation into `renderer_dir` for standalone use. Include the required dependency manifest; do not build a second GIF/video encoder for each environment.

Deliver the contract's standalone trajectory-to-animation entry point, not only an HTML file preloaded with the demonstration episode. Reuse an existing compatible entry point when the user supplies another episode; ordinary rendering does not need source analysis, redesign, or a Codex call. Supporting one documented environment/configuration is sufficient; do not build a speculative universal log parser.

Implement the shared 1280×900 canvas composition and bounded browser card. Controls and expandable details belong outside the exported stage. Keep essential text large and captions sparse according to the contract; the browser may proportionally scale down on narrow screens but must not expand the card with the page. Only an explicit user request changes the standard format.

## Data and rendering

Inspect existing runner, trace, replay, and viewer code before adding adapters. Reuse recorded data and canonical environment transitions. Put reusable parsing, scene code/assets, the bundled exporter, a concise README/dependency manifest, and `environment-card.md` in `renderer_dir` (default `envs_vis/<slug>`). Write native records, generated HTML/data/media and export metadata to `output_dir`; write design/review reports and screenshots to `work_dir`. Keep tests, caches, virtual environments and selected records outside the clean package. Do not copy or alter the training pipeline just to render an episode. Source-repository edits must be within the user's actual request.

An adapter may normalize observations, actions, messages, outcomes, and presentation timestamps. Preserve source IDs, source step/phase, missing-data indicators, and the relevant provenance. Never infer receipt from send alone, derive cognition from model text, or recompute rewards with a guessed frontend rule. If reconstructing state from actions, use the compatible original environment and instance and compare available outcomes.

Expose the contract's `window.episodeReplay`: `durationMs`, deterministic `seek(timeMs)`, optional readiness promise, and `loadEpisode(data)` when accepting external episode JSON. Support arbitrary forward/backward seeks and the exact final time. Make export mode selected by `?export=1` hide interactive controls and present readable captions/outcome. Wait for local assets and fonts. Avoid wall-clock animation, unseeded randomness, network-dependent assets, or inference during playback.

When GSAP is selected for a new renderer or preview, follow the [deterministic replay reference](gsap-deterministic-replay.md) and use the official [GSAP Core](https://gsap.com/docs/v3/GSAP/) or [GSAP Timeline](https://gsap.com/docs/v3/GSAP/Timeline/) skill for API details. Keep GSAP optional for existing renderers, use a local pinned runtime, and retain the canonical exporter.

## Mechanism and observation checks

For a new design or a requested restyle, implement the latest [agents-and-messages direction](visual-style-team.md) in new versioned outputs. An ordinary export through a compatible existing player does not require a redesign. Use only recorded send/delivery events and keep physical motion distinct from message motion. Use the current top-row graph/task and bottom-row team/world composition. Bind accepted actions to their actors and exact scene targets; unknown foreign actions and unmapped targets must not acquire invented labels or links. Preserve protected originals, their source records and existing embeddings; compare hashes after export. The selected style does not permit replacing an approved GIF through a shared regeneration command.

For a physical scene, derive changing poses and fills from immutable before/after states, and derive instrument readouts from the permitted observation projection. Filter unavailable fields before passing data to the scene; do not merely hide already-rendered secrets with CSS. Layout coordinates, perspective and material shading are presentation choices, not measured geometry.

Drive both preview and export through the same deterministic event progress. Verify that a relevant object's transform, fill level or other meaningful property changes at two intermediate times within an event; different captions or a pulsing outline alone do not verify motion. A role switch or detail expansion must not replay the last operation. Honor reduced-motion settings in interactive playback without removing the final state.

When adding a promised scene to a catalogue, wire it into manual play, replay, the scene filter and the standalone/offline package. A working renderer that the selector never reaches is incomplete. Keep the playback controls above or next to the visible animated area.

## Export

Run the bundled shared exporter using an explicit Python interpreter from the chosen environment. Quote every path. The common invocation is:

```bash
python3 "<renderer-dir>/export_episode.py" --html "<output-dir>/index.html" --output "<output-dir>/episode.mp4" --fps 20 --width 1280 --height 900 --hold-final 1
python3 "<renderer-dir>/export_episode.py" --html "<output-dir>/index.html" --output "<output-dir>/episode.gif" --fps 20 --width 1280 --height 900 --hold-final 1
```

Use `--episode "<record.json>"` only for a player implementing `loadEpisode`. Optional `--browser-executable` and `--ffmpeg` select existing binaries. Use `--overwrite` only for outputs intentionally being replaced. Refer to `--help` and the replay contract for current behavior and dependencies.

For a requested full build, produce the requested formats; if neither is specified, prefer both GIF and MP4. If an export dependency is missing, report the exact prerequisite and complete unaffected work. Do not call an unexecuted command a successful export. Keep export metadata beside the media.

## Verify

Check a real episode end to end: original outcome, delivery times, simultaneous actions, missing values, first/final scene, backward seek, and repeated seek to the same time. Then run the same command on a second compatible real trajectory without editing source or captions, and verify that its metadata, events and outcome change correctly. Prefer an available unsuccessful or changing-state episode where it exposes assumptions. If no second real record exists, report that reuse remains unverified; do not start model runs just to manufacture test cases. Synthetic test fixtures must be labeled.

Copy only the clean package to an isolated directory and test its documented entry point with an explicit trajectory and a separate output directory. Verify all runtime resources resolve locally, the bundled encoder matches the canonical shared implementation, and no generated files enter the clean package. Keep verification evidence in `work_dir`.

Open the player and inspect rendered frames. Decode or inspect first, middle, and last frames from each produced media format, not only a browser screenshot. Check 1280×900 dimensions, duration, final outcome, and lack of controls or clipping. Inspect readability at 1280×900 and 640×450, and confirm that a larger browser window does not enlarge the bounded card. Have an independent reviewer use [visualization-review](visualization-review.md). Give the user artifact links and exact rerun/export commands.
