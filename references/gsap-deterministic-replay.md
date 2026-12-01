# Deterministic GSAP for environment replays

Use this reference only when an authorized new renderer or preview uses GSAP. It is a presentation layer for the existing `window.episodeReplay` contract; GSAP is optional, so existing players and exports do not gain a new dependency.

## Seek from the contract time

Keep one paused timeline and map contract milliseconds to GSAP seconds. Each seek must set the whole requested state directly, including backward and arbitrary-order seeks:

```js
const durationMs = 4_000;
const timeline = gsap.timeline({ paused: true });

timeline.to("#cart", { x: 160, duration: 1, ease: "none" }, 1.25);

function seek(timeMs) {
  const boundedMs = Math.max(0, Math.min(durationMs, timeMs));
  timeline.time(boundedMs / 1000, true);
}

window.episodeReplay = { durationMs, seek };
```

Do not call `play()` or let an autonomous ticker set export progress. Interactive controls may use one playback clock that calls the same `seek(timeMs)`; the exporter calls it directly. Do not let CSS transitions or SMIL animate properties owned by GSAP. Bundle a version-pinned local GSAP file with the renderer; do not load it from a CDN.

Derive source state, captions and readings directly from `timeMs` or immutable snapshots, never from `onStart`, `onComplete` or `onUpdate`: `.time(..., true)` suppresses callbacks, and callback-side state breaks when seeking backward.

## Keep the replay source-grounded

- Map recorded simulation events to an explicit presentation timeline. A camera move or visual emphasis must not invent a world action.
- Show only actual message sends and deliveries, at their recorded times and to their recorded recipients. A sent message is not a delivered message.
- Pass role renderers only the observations they are permitted to know. Keep private readings, observer truth and delivered information distinct.
- Preserve the selected team style: outline people, stable role colors, the acting person and operated object, and real messages. GSAP changes how recorded events are presented; it does not change the environment, records or communication timing.
- Keep `scripts/export_episode.py` as the canonical encoder. Package its unchanged implementation when a clean standalone renderer needs it.

## Check arbitrary seeks

Exercise the exact `seek` function in export mode. Capture or inspect a timestamp, seek to an earlier point, then return to the first timestamp; the repeated frame must match a direct seek. Also check initial and exact final time, actual event delivery boundaries, and intermediate motion. Use the same event-to-time mapping for interactive playback and export.
