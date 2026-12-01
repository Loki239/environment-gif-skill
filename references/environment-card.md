# Environment card

Follow the [portable publication rules](replay-contract.md#portable-publication): Linux/Bash examples, relative source references, and no personal absolute paths in deliverables or generated metadata.

Input: an existing `environment_path`, optional scenario and configuration selectors, an optional episode record, and `renderer_dir` for the finished card. Default to `envs_vis/<environment-or-config-slug>` under the visualization project; honor an explicit card destination. Resolve the path and read applicable project instructions. If a repository contains multiple plausible environments, identify them and resolve the selector instead of silently choosing one.

Trace the actual episode execution path: reset, observation construction, policy/action parsing, step or phase transitions, communication delivery, reward, and termination. Read descriptions for intent, but use current implementation and selected configuration for behavior. Verify the native meaning of timestamp and status fields in their producer code instead of inferring semantics from field names. Compare a representative real record when available. Do not run training or model inference to write the card.

Write approximately one page to `<renderer_dir>/environment-card.md`, expanding only where a material rule needs explanation. Keep it reusable for the supported environment/configuration. Store detailed selected-episode audits, raw records and provenance in `work_dir` or the run output instead of bundling them with the clean runtime. Do not refer to an `episode.json` beside the card unless the user explicitly asked for that packaging.

## Opening summary for slides

Immediately after the card title, before provenance or technical details, place a short two-column English table: `Aspect | Summary`. Use these eight rows in order: **Task, Agents, Observations, Actions, Communication, Dynamics, Turns, Reward**. Keep each entry to one short, plain-language statement (two short clauses when roles differ); aim for at most 20 words. Describe the selected environment/configuration without API names, implementation details or source paths in this table. If a row does not apply, say so briefly instead of inventing a feature.

Make role-specific information access clear in Observations and state exactly what is scored in Reward. Label example-specific numbers such as the horizon; do not present one episode's values as universal rules. Follow the table with one concise **Configurable:** line naming the main settings and, only when needed, a short configuration qualifier. The entire opening block must be understandable when copied onto a slide without reading the rest of the card.

Put the fuller verified reference, source evidence and replay constraints below this opening block. When updating an existing card, preserve its detailed content unless a correction is warranted. The following fields belong in that detailed reference, not as extra rows that lengthen the slide table:

| Field | Required content |
| --- | --- |
| Identity and evidence | Environment/scenario name, source repository identifier and relative entry path, inspected date, code revision when available, supported config and concise evidence references |
| Objective | What agents must achieve and why communication may matter |
| World | Entities, locations, topology, dynamic or stochastic events |
| Agents | Count or configurable range, roles, capabilities, differences, team structure |
| Observations | Public/private information, history/memory available to the policy, observer-only ground truth |
| Actions | Accepted actions, arguments, legal/illegal behavior, effects and relevant budgets |
| Communication | Sender/recipient rules, content format, topology, delivery timing, suppression or limits |
| Time | Steps/phases, concurrent or sequential decisions, event application order, horizon |
| Outcome | Termination and truncation, success/failure definitions, reward formula and timing, separate diagnostic metrics |
| Parameters | Main configurable parameters; distinguish defaults, permitted values, and actual selected-run values |
| Replay readiness | Existing runner, logs, trace/replay/viewer code, recorded fields, missing data, a minimal adapter plan and the input/configuration boundary for reusing that adapter |

Attach concise source references using files, symbols, and verified line numbers where useful. Mark claims as verified, documented-only, inferred, or unknown when the distinction matters. Do not interpret configuration notes as experimental proof. Report code/documentation disagreements explicitly.

Keep declared answers, logged observations, model text, and hidden world truth distinct. A log of an action is not proof of the agent's internal belief. An unlogged event is unknown, not evidence that nothing happened. Identify whether old actions can be replayed against the exact original instance and compatible source version; do not silently substitute a newly generated world.

Return the card path, the most relevant files, and the questions that genuinely block design or playback. Analysis may propose a recorder, but this skill does not implement it or modify the environment.
