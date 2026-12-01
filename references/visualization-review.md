# Review an environment visualization

Follow the [portable publication rules](replay-contract.md#portable-publication): Linux/Bash examples, relative source references, and no personal absolute paths in deliverables or generated metadata.

Input: the original environment path, relevant configuration and episode data, card, selected design or player, clean `renderer_dir`, run `output_dir`, evidence `work_dir`, and exported media when available. Read source evidence directly; treat the card and builder's explanation as claims to check. Do not edit the implementation or run model inference.

For a design review, assess whether the proposed event mapping and storyboard are supported by data and explain the task to a new viewer. For a build review, open the player, inspect actual renders, and compare a concrete episode with its record. Review first, middle, and final decoded frames of requested GIF/MP4 files as well as the browser state. If browser or media inspection is unavailable, state the resulting verification gap; do not claim a visual pass from code alone.

Check the relevant invariants:

- For the [agents-and-messages direction](visual-style-team.md), verify that sender, all evidenced recipients, message content, delivery and the following action are visible and source-grounded. Check the normal entry path, not only a special replay URL. Check that a physical action identifies its actor and actual target, that matching role colors identify operated objects without connectors from people, while message paths remain distinct, and that simultaneous actions remain visible without leaking unknown foreign calls. If equipment uses Style B, also compare its treatment with the [earlier reference](visual-style-b.md). Verify the target set, source fidelity and preservation of approved/embedded originals. A correct restyle is not permission to relink existing slides or pages.

- The environment card begins directly after its title with the environment-card skill's concise eight-row English slide table and a short Configurable line. Role differences and the reward criterion are clear; example-specific values are labeled, with source details below the summary.
- Agent observations, observer-only truth, declared values, and generated annotations are distinguishable.
- Messages are shown received only at actual delivery times; failed or suppressed delivery is not animated as success.
- Concurrent actions, dynamic events, transitions, termination, and final outcome match source semantics.
- Missing fields remain unknown; old records are not silently reinterpreted against incompatible instances or rules.
- Repeated and backward seeks show the same state; playback and export share the same scene logic.
- When a new renderer uses GSAP, verify it seeks the paused timeline from contract milliseconds, produces the same frame after backward/repeated seeks, and has no competing CSS/SMIL animation or export ticker. Confirm that the local pinned library is packaged and the canonical exporter remains in use.
- The standalone command accepts a second compatible real trajectory without source edits or model calls; episode identity, names, counts, captions, provenance and outcome come from that input. Record both tested IDs and any compatibility limits. A single-episode demonstration does not establish reuse.
- The clean `envs_vis/<slug>` package contains the environment card and all runtime code/assets/dependency instructions, and works after copying it outside the project. It does not rely on an old artifact folder or the original shared-script path. Native records, generated players/media, screenshots, tests, caches and design/review documents remain outside it.
- The silent recording makes the objective, roles, key events, and result understandable without interaction.
- Captions, message text, colors/icons, layout, aspect ratio, and pacing remain readable in the actual export.
- The presentation is natively composed for 1280×900 unless the user explicitly requested another format; verify encoded dimensions and inspect a 640×450 thumbnail as well as full size. A larger browser window must not enlarge the bounded canvas card.
- The scene uses large essential names/values and one short caption at a time. Small boilerplate, debug timestamps, repeated role labels, and controls stay outside the export; raw messages remain accessible in details. Keep a concise synthetic marker when applicable. Simplification or successive views should handle complexity instead of smaller fonts.

For style-comparison reviews, check that candidates use the same source passage, knowledge timing, captions and duration, and that their composition or treatment differs substantially. Separate the user's acceptance of interaction/layout from acceptance of drawing/motion. A useful recommendation is not a recorded user choice.

For physical animations, inspect two times inside a consequential operation: a recognizable part must move or change state. Check that switching the viewed role does not repeat that action. In a selected agent view, another role's hidden reading must be absent from the supplied/rendered view; an explicit observer view may show recorded private readings with their owners labeled, without implying delivery. For catalogue integrations, check the actual selection path, replay controls and copied/offline result. Treat data tables and decorative pulses as supporting UI, not as evidence that the promised mechanism scene exists.

Write `<work_dir>/review.md` with the reviewed artifact/version, checked episode IDs, methods actually executed, and findings. Keep screenshots and other inspection evidence there, outside the clean runtime package. Keep design and final-player reviews in clearly identified sections so a later review does not erase earlier stage evidence. Each finding needs severity, location or timestamp, evidence, viewer impact, and a proposed correction. Separate factual blockers from usability issues and optional aesthetic preferences. Report no findings when the evidence warrants that result.

Return `pass`, `pass with limitations`, or `needs changes` and explain any unverified areas. A missing requested export or an incorrect event/outcome prevents a full pass. The coordinator owns revision limits and integration; your job is to supply independent evidence, not to continue an unlimited critic-builder loop.
