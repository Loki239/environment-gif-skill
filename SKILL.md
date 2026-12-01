---
name: visualize-environment
description: Create source-grounded animations of recorded multi-agent environments, with recognizable interacting objects, visible agents and messages, and deterministic GIF/MP4 export. Use for environment visualization, replay design, implementation, or export; not for generating new environment rules or launching model experiments.
---

# Visualize an environment

Turn an environment and its saved episodes into a reusable browser renderer and readable GIF/MP4. Inspect the actual source and records; do not infer mechanics from a story title. Keep reusable instructions in English and communicate in the user's language.

This portable edition packages the selected **object-story method**. Read [the visual standard](references/visual-style-object-stories.md) first. Its default is a wide **1280×900** frame: graph and short task above, original outline people on the lower left, the complete physical scene on the lower right. Preserve a supplied approved renderer's people and message animation. User instructions override defaults. Do not restart style selection when asked for more GIFs in the same style.

## Resolve inputs and scope

- `environment_path`: existing source directory or entry file. Read applicable project instructions, selected configuration and relevant implementation.
- `scenario`: optional selector when the source contains several environments. Infer it only when unambiguous.
- `episode_path`: a saved native record. Prefer the supplied record, then relevant existing records. No record means no claimed replay.
- `renderer_dir`: clean reusable runtime, default `envs_vis/<slug>` in the user's working project.
- `output_dir`: generated record/player/media/metadata, default `artifacts/<slug>/runs/<episode-id>`.
- `work_dir`: design, review and verification evidence, default `artifacts/<slug>/work`.

Distinguish `card`, `design`, `build`, and `export` requests. A design-only request does not authorize replacing a production renderer. A build request authorizes routine implementation decisions; do not add a mandatory approval round. Ask promptly when a consequential choice cannot be recovered from the provided context, and continue unaffected work.

The **skill root** contains this file, `references/`, and `scripts/`. Resolve bundled resources from that root, independently of the current directory and `environment_path`. Resolve output destinations against the user's working project unless specified otherwise. Never write generated outputs into the installed skill.

## Reuse before building

Look for an existing renderer whose documented configuration and record format cover the input. Rendering another compatible episode uses its standalone command and relevant output checks; it does not restart source analysis or design. New or incompatible environments require the appropriate stages below.

1. **Verify the environment.** Follow [environment-card](references/environment-card.md). Trace observations, actions, transitions, delivery, termination and reward. Keep source facts separate from presentation choices and missing evidence.
2. **Map events to objects.** Follow [visualization-design](references/visualization-design.md). Write `recorded action → state before/after → actor → affected object → meaningful motion → short caption`. Choose three alternatives only when the user asks for alternatives or the style choice is open.
3. **Review a substantive new design.** Use an independent reviewer with [visualization-review](references/visualization-review.md), the source, record and storyboard. Review data fidelity and first-time viewer clarity, not an unconstrained aesthetic search.
4. **Build the player.** Follow [episode-player](references/episode-player.md) and [the replay contract](references/replay-contract.md). Assign one implementation owner. Later compatible records must render without Codex, model calls, code edits or manually rewritten captions.
5. **Review the actual exports.** Independently inspect the browser and decoded GIF/MP4 frames against the native record. Run only the checks relevant to the change.

When delegation is available, use scoped analyst, builder and reviewer tasks; custom role names are optional. Give each worker explicit ownership and keep reviewers read-only. When delegation is unavailable, perform separate analysis and review passes and disclose that review was not independent. Limit each review stage to two correction cycles before reporting concrete unresolved issues; do not prolong cosmetic iteration without a new reason.

## Source and motion invariants

- Show actual sends, recipients and deliveries. A send is not proof of receipt; observer knowledge is not an agent's knowledge. A physical CPU plan without messages must not gain invented exchanges.
- Label scripted CPU demonstrations, synthetic examples and model episodes distinctly. Preserve incomplete records as incomplete. Never invent completion, measurement, acknowledgement or a belief.
- Keep the world visible in a stable frame. Animate consequential object parts and retain their resulting state. Color changes, labels and pulses alone do not demonstrate an operation.
- Keep role colors stable. Outline people sit in a circle, possible channels use rounded curves, and recorded messages use dashed paths with visible moving envelopes. Show the working object with a large role-colored ring; no person-to-object arrows or numbered badges.
- Put a short task above the world and one short current-event sentence above the physical scene. Omit labels on obvious objects; retain readable readings and ambiguous values. Shorten wording instead of shrinking type.
- Keep mini topology nodes colored and unlabeled; expose the full action graph separately when the surrounding application supports it.
- Preserve concurrency, late information and unknown fields. Repeated presentation of the latest delivery must be labeled as a replay, not counted as another send.

## Deterministic export

Use the unchanged [shared exporter](scripts/export_episode.py), with [dependencies](requirements.txt). It captures local HTML implementing `window.episodeReplay`: finite `durationMs`, deterministic arbitrary `seek(timeMs)`, optional `ready`, and `loadEpisode(data)` when using `--episode`. Interactive playback and export must use the same scene logic. See [the contract](references/replay-contract.md) for the full interface and packaging rules.

Copy the exporter into a completed standalone renderer when needed. Its legacy CLI defaults remain 720×720; **always pass the selected dimensions explicitly** for object stories:

```bash
python3 "<skill-root>/scripts/export_episode.py" --html "<output-dir>/index.html" --output "<output-dir>/episode.gif" --width 1280 --height 900 --fps 12 --hold-final 1
python3 "<skill-root>/scripts/export_episode.py" --html "<output-dir>/index.html" --output "<output-dir>/episode.mp4" --width 1280 --height 900 --fps 24 --hold-final 1
```

Use `--episode "<record.json>"` only for compatible `loadEpisode` implementations. Optional `--browser-executable` and `--ffmpeg` select existing binaries. Do not overwrite approved media by default. Keep the export sidecar with the output. GSAP is optional; when selected, use [the deterministic timeline reference](references/gsap-deterministic-replay.md) and a pinned local runtime.

## Completion

Verify first, intermediate and final states, an actual physical operation at two intermediate times, delivery timing, backward and repeated seeks, readable captions, and encoded dimensions/duration. Inspect full size and a 640×450 preview. Test a second compatible real record and a copied standalone package; if unavailable, state that reuse remains unverified. Synthetic fixtures test the exporter, not real-episode compatibility.

For website integration, test the ordinary catalogue selection and fresh public URL, not only a local gallery or a special debug link. Verify visible envelope motion without requiring a preliminary “next message” click. If publication is requested, verify deployed assets and links after the push; a local export is not a published result.

Deliver the clean runtime, requested GIF/MP4, exact rerun command, supported configurations and material limitations. Keep evidence separate from runtime. Report executed checks accurately and distinguish technical review from the user's visual acceptance.
