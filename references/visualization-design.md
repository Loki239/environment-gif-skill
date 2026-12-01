# Design an episode visualization

Use the latest [agents-and-messages direction](visual-style-team.md); [Style B](visual-style-b.md) can support the physical objects. For an application of this style, design the scene mapping directly; the three-concept comparison below applies only when the user asks for alternatives or the choice is still open. Preserve existing approved and embedded media.

Follow the [portable publication rules](replay-contract.md#portable-publication): Linux/Bash examples, relative source references, and no personal absolute paths in deliverables or generated metadata.

Use a verified environment card, selected configuration, and a representative episode when available. If the card is absent, obtain it with [environment-card](environment-card.md). Prefer a clear demonstration for a first-time viewer unless the user selects a different audience. Record the environment, clean `renderer_dir`, generated-run `output_dir`, and design/review `work_dir` paths explicitly, using the [contract's layout](replay-contract.md#clean-package-and-output-layout).

Design every concept for the same 1280×900 canvas unless the user explicitly requests another format. The preview must be a bounded card, not a full-page dashboard. Compose natively for the canvas, with large scene elements and only essential names/values plus one short caption at a time. Keep full messages, provenance, controls, and long explanations outside the exported canvas. Apply the typography and 640×450 thumbnail checks in the shared [replay contract](replay-contract.md); simplify or use successive views instead of shrinking text.

When the style choice is open, propose three genuinely distinct concepts, such as a spatial scene, communication graph, annotated timeline, or storyboard. Choose concepts that fit the actual environment; a pixel game is one option, not a universal template. For each, describe:

- The central question a viewer should understand.
- Visible entities, labels, interactions, and events.
- How recorded events become motion, transitions, or annotations.
- Information omitted by default and how a viewer can inspect it.
- What the data can and cannot support, implementation effort, and export readability.

## Matched style comparisons

When revising an existing style, hold the environment, instance, source events, visible information, captions, duration and output size constant across previews. Vary composition, shape/material treatment and motion deliberately; three palette swaps do not establish three concepts. For a physical task, useful candidates include a technical cutaway, a volumetric object scene and a close-up sequence. These are examples, not a required taxonomy.

Use one short representative passage with an actual state change and, where present, late information. Produce bounded animated previews when the user asks to compare GIF styles. Mark these as proposals; do not replace the current site's style or write an aesthetic preference as accepted before the user chooses. A design-only request may include these comparison prototypes; a reusable production renderer remains a separate build scope.

Keep before-action and after-action knowledge separate. Use a neutral geometry until a hidden feature is measured; label the observation with its actual owner. Observer access to a reading does not imply that another agent received it. If the source is an omniscient CPU physical plan without messages, label that scope and animate only physical operations and recorded observations. Do not insert plausible message arrows to make the story look collaborative.

Map geometry to public state or permitted observations. Animate a state transition once, then hold its result long enough to read. Changing the selected role, opening details or resizing is not another physical action. Reserve pulses for a specific recorded operation; avoid continuous bouncing and decorative activity that competes with the event.

If an authorized concept uses GSAP, use the [deterministic replay reference](gsap-deterministic-replay.md) and consult [GSAP Core](https://gsap.com/docs/v3/GSAP/) or [GSAP Timeline](https://gsap.com/docs/v3/GSAP/Timeline/) for API details. Preserve the selected outline people, role colors, source events and information boundaries.

Recommend one concept and explain its fit. Map each important visual element to an actual recorded field or an explicit derivation. Identify any missing fields before promising an effect. Provide a short storyboard of four to six meaningful moments when appropriate, using a real episode's events or clearly labeled illustrative examples.

Design the event-to-caption and event-to-motion rules for repeated use within the supported configuration. The selected episode illustrates those rules; its names, timing, message counts and successful outcome must not become fixed assumptions in the renderer. State which configuration changes would need a different layout or adapter.

Design for both an interactive browser player and a silent GIF/MP4. The recording must explain the objective, roles, consequential events, and outcome without hover, clicks, or spoken narration. Keep original long messages available in the player; selected captions or summaries must be labeled and must not replace the raw record. Plan sufficient time to read labels and the final result. Use shape, text, or icons alongside color distinctions.

Preserve visibility and timing: distinguish the viewer's knowledge of hidden state from information delivered to an agent; distinguish send from receive; preserve concurrency even if an explanatory animation staggers visual emphasis. Do not invent movement, emotional reactions, causal claims, or internal beliefs as observed facts. Decorative motion must not imply an action absent from the environment.

Describe playback controls outside the card, the 1280×900 composition, final-frame hold, and how crowded or long episodes remain readable through focus or successive scenes. Do not add boilerplate footers, debug timestamps, or repeated role labels to the export. Retain a concise synthetic marker for illustrative fixtures. Keep rendering time separate from environment steps. For implementation details, refer to the shared [replay contract](replay-contract.md).

Write `<work_dir>/visualization-design.md` with the selected style, storyboard, event mapping and acceptance criteria; include alternatives when a style choice is open. Keep design alternatives and storyboards outside the clean `envs_vis/<slug>` package. For a design-only request, return the design and card plus any requested bounded comparison previews; do not replace or build a production renderer. For an authorized build, make a reasonable recommendation and continue; ask only for a decision that materially changes the result and cannot be inferred.
