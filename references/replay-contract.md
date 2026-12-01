# Browser replay contract, version 1

This is the small interface between an environment-specific player and the shared exporter. It does not prescribe an environment's episode schema, scene style, agent count, or turn model.

## Clean package and output layout

The finished reusable result lives in `envs_vis/<environment-or-config-slug>/`, for example `envs_vis/telephone-line-k4/`. It contains `environment-card.md` plus all code and assets required to generate animations, with a concise README and dependency manifest when needed. A supported configuration may have its own slug. The environment card describes reusable rules and configuration support; episode-specific checks and provenance belong with their records or review evidence.

Use separate destinations for:

- `renderer_dir`: the clean package; default `envs_vis/<slug>`.
- `output_dir`: one generated replay, including its copied record, player data, media and export metadata; default a new `artifacts/<slug>/runs/<episode-id>` directory.
- `work_dir`: design alternatives, review reports, screenshots and other build evidence; default `artifacts/<slug>/work`.

Honor explicit user destinations according to their purpose and keep these roles separate. Existing historical outputs may stay at their recorded paths. Tests belong in the project test area, not in the clean package. Do not deliver a clean folder containing selected episode logs, generated players/media, virtual environments, caches or analysis/review reports.

The renderer must resolve runtime resources from its own directory, not from the caller's working directory or a previous artifact folder. `scripts/export_episode.py` remains the canonical encoder for development: copy its unchanged tested implementation into the clean package when the runtime needs it, and include the required dependency manifest. Do not implement a separate encoder per environment. A copied clean folder, explicit input trajectory and installed declared dependencies must suffice for rendering outside this repository.

## Portable publication

Use Linux/Bash commands and relative paths in reusable instructions. Resolve absolute filesystem paths internally when needed, but never hardcode or publish personal absolute paths, user names or home directories in code, environment cards, prompts, documentation or generated metadata. Identify source repositories by name and relative file references; identify input records and exported files by file name, record selector, stable ID and content hash. Do not claim Linux execution was tested merely because examples use Bash. A clean package must be shareable without exposing the original machine layout.

## Standalone trajectory-to-animation entry point

A completed environment renderer must accept another compatible saved trajectory without a Codex session, model/API call, source edit, or manually written episode captions. Provide a concrete command or small script taking the input path, an explicit record selector for multi-record files, an output directory and requested formats. It prepares the browser player and uses the shared exporter for GIF/MP4. The exact CLI may follow the environment's existing tooling; no universal input schema is required.

Document supported log versions and configuration bounds, such as a fixed agent count or turn model, and reject incompatible or insufficient records with an actionable error. A renderer for one configuration is a valid deliverable. Separate reusable code/assets from generated per-episode output, preserve input identity and provenance, and protect previous results from accidental replacement.

Derive episode-specific labels, agent names, message counts, events, captions, timing and outcome from the selected record or documented deterministic rules. Keep missing information explicit. A demonstration episode's successful result, model name or source metadata must not leak into other episodes.

Acceptance includes running the same entry point on a second real compatible trajectory without modifying code or captions, then comparing its displayed events and outcome with the native record. Also copy the clean folder to an isolated location and run its documented command with output elsewhere, checking that no original project files are required and the package stays clean. Store this evidence under `work_dir`, not in the package. Record tested IDs and configurations. If a second real record is unavailable, disclose that limitation; synthetic fixtures alone do not prove compatibility with other saved episodes.

## Required interface

The page must assign `window.episodeReplay` during initialization, containing:

- `durationMs`: a finite, nonnegative number representing the complete presentation timeline. This is not necessarily simulation time. It includes any introductory or explanatory scenes you choose to show.
- `seek(timeMs)`: a function that fully renders the requested presentation time and returns either nothing or a Promise resolving after rendering is complete. Accept every time in `[0, durationMs]`, including the exact endpoint.
- `ready` (optional): a Promise resolving once the embedded/default episode and all required assets are loaded. It must not resolve while fonts or images that change the frame are still loading.
- `loadEpisode(data)` (optional): a function accepting parsed JSON, replacing the current episode, updating `durationMs`, and returning after initialization is complete. It is required when using the exporter's `--episode` option. Validate the format and fail clearly on incompatible data.

The exporter loads the page, waits for the interface and optional readiness, passes separate episode JSON to `loadEpisode` if requested, waits for fonts, reads `durationMs`, and calls `seek` for each frame before capturing the viewport. There are no automatic model calls.

## Deterministic rendering

`seek` must support arbitrary access, including backward seeks and repeated calls. Seeking 3000 → 500 → 3000 ms must produce the same final frame as a direct seek to 3000 ms. Reconstruct display state from the record or immutable snapshots; do not advance an environment simulation by elapsed wall-clock time.

Animation progress comes from the `timeMs` argument. Do not use uncontrolled CSS transitions, an independent animation loop, live network content, `Date.now()`, or unseeded randomness to determine the captured scene. Interactive playback may drive this same `seek` function with a clock. The export mode must disable that playback clock.

`seek(durationMs)` shows the complete final state and recorded result. For a zero-duration episode, `seek(0)` is still meaningful. External fonts and images should be bundled locally for reliable sharing/export. Full messages must remain readable in the interactive player; use labeled summaries or a paged presentation for long text in video.

## Viewport and export mode

The page is served on loopback with `?export=1`. Detect that parameter to hide playback controls and interaction-only panels. Fit the complete presentation inside the requested viewport; the exporter captures the viewport, not a scrolling page. Avoid scrollbars, cropped text, or hover-only explanations. Use an opaque background.

The shared presentation standard is **1280×900**, device scale factor 1. Use it across environments unless the user explicitly requests another format. Compose for the canvas itself; do not letterbox a widescreen dashboard or stretch it. Width, height, and frame rate remain CLI settings for explicit overrides. MP4 may pad odd dimensions to even values for H.264 compatibility.

In the browser, display the same composition as a bounded canvas card that never expands with the page or browser window. A narrow screen may proportionally scale the card down without changing its layout or export resolution. Place playback controls, expandable raw messages, source metadata, and diagnostic panels outside the canvas; exclude them in export mode.

## Text and visual hierarchy

The scene is the main content. Show only the names and state values necessary to understand it, plus at most one short event or message caption at a time. Prefer a short combined caption for concurrent events rather than several overlapping labels. Keep the final outcome readable. Omit boilerplate footers, technical timestamps, repeated role descriptions, and long explanations from the exported composition. A concise synthetic/demo marker must remain when the example is not a real rollout.

At 1280×900, use at least 24 px for essential labels and captions, 32 px for a title, and 36 px for prominent values where useful. A secondary provenance marker may be smaller, but must not carry task-critical meaning. Do not shrink text to fit extra content. Simplify the visible state, focus on a relevant region, or split explanations across successive scenes. Preserve raw text and provenance outside the canvas and in the export metadata rather than discarding them.

Preview at both 1280×900 and 640×450. The objective, key state change, and outcome should remain understandable at slide size without reading small print. Labeled summaries may shorten messages for display but must preserve their meaning and leave originals accessible in the interactive details.

## Data fidelity

### Showing how a team communicates

When the requested subject is coordination, choose a recorded exchange and the decision it concerns. In the exported animation, show who knew what during the discussion, the sender's actual proposal, its delivery to the specific reader and that reader's response when present. Use a legible excerpt on the board or moving message. Show the later simultaneous actions and their recorded payout on the same scene. Preserve the order across a break, a public announcement and a decision. For a conditional plan, show the proposed branches while the outcome is still unknown, then reveal the realized condition at its recorded time.

An acknowledgement needs a matching reply after receipt. Label an unanswered proposal, a conflicting plan or a departure from the plan when that is what happened. A subsequent matching action is observable evidence of execution; causal claims about how the model chose it need additional evidence. Make the essential exchange readable at slide size with the transcript closed. During review, trace the on-screen excerpts to the sender, recipient, delivery tick and action in the native record. Label a scripted demonstration in the exported scene.

Preserve raw records. Put adapter-specific interpretation in code and document it in the visualization design. Record portable source identifiers and file names, source hashes, environment version when available, selected config/instance, and the identity of the model run when available. Hashes of the HTML and optional episode file in the export sidecar are useful provenance, but do not replace a complete asset or environment manifest.

Map simulation steps/phases to presentation time explicitly. Simultaneous actions remain simultaneous in meaning even if captions are shown sequentially for readability. Distinguish message sent, in transit, delivered, dropped, and unknown when the log supports those states. Do not infer delivery merely from the presence of message text.

Distinguish observer truth, private observations, declared values, and annotations. A value selected by a model is not proof of its internal belief. Do not expose observer-only information as if an agent knew it. Missing values are unknown, not zero, failure, or success. Do not fill absent history by inventing plausible events.

## Export behavior

Use the bundled `export_episode.py --html PLAYER --output RESULT.gif` or `RESULT.mp4` at runtime; the canonical development copy is `scripts/export_episode.py`. Generated players and media belong in `output_dir`, outside the clean package. A separate `--episode RECORD.json` is optional. Frame timing is fixed; `--hold-final` controls the time spent at the exact endpoint, which is included for at least one frame even when the hold is zero. Set a positive final hold for demonstrations so the result remains readable. Exports have no audio.

The script writes the file and `RESULT.ext.export.json` only after successful capture/encoding. Browser/render failures should be fixed in the player rather than hidden with arbitrary sleeps. Dependency errors must be reported as incomplete export, not a successful deliverable.

## Acceptance check

Compare the initial, intermediate, boundary, and final states with the native record; check a backward seek and repeated timestamp. Inspect both GIF and MP4 for clipping, message legibility, timing, and final-result visibility at full size and a 640×450 thumbnail. Verify that the encoded media is 1280×900 unless the user explicitly selected another format, and verify encoded duration within the format's frame-time precision. Check that resizing the browser does not enlarge the presentation or introduce a full-page layout. GIF may coalesce identical consecutive frames while preserving their cumulative delay.

The synthetic `examples/replay.html` at the skill root demonstrates this API at its own explicit 720×720 size. It is an exporter fixture, not the object-story visual template. Its node/transfer JSON format is deliberately just an example, not a new standard for research environments.

## Mechanism scenes and matched style previews

The canvas media format does not prescribe the layout of a larger interactive application. Keep player controls above or beside the visible scene; provenance, full transcripts and diagnostic tables remain outside the export. For physical environments, changing geometry must correspond to a recorded state transition or measured observation. A table or active-role highlight does not replace the requested object animation.

Pass the permitted observation projection to a role-specific renderer, not a full state with visual hiding. Perspective and material treatment are schematic. Before a hidden feature is measured, use neutral geometry; after measurement, distinguish an observer seeing the result from delivery to another agent. A CPU physical plan with no messages must not acquire invented communication during illustration.

For requested style alternatives, use the same passage, instance, captions, timing, knowledge boundary and resolution. Vary composition, object treatment and motion, rather than only palette. Bounded preview code and sample media are valid design deliverables; they do not commit a production replacement. Keep app layout, scene layout, drawing style and motion acceptance separate. Check the actual animated property at two times inside an event and inspect encoded frames at 1280×900 and 640×450.
