# Style and shot planning

## Default template: vertical viral (applies to EVERY video unless Dan says otherwise)

This template overrides the overlay and typography parts of "The look" below.

- **Format**: vertical 9:16, **1080x1920** — `render.js` already defaults to it; only pass
  `--size` when Dan asks for another format. Frame every shot for 9:16: subject centred,
  HUD corners and the caption band (bottom ~12 %) kept clear.
- **Typography**: heavy local fonts, loaded from `studio/fonts/` (no network needed) —
  **Anton** for the counter value, titles and captions; **Montserrat 800/900** for HUD
  labels and status. All overlay text is **UPPERCASE, pure white, with a thick black
  outline and a hard offset shadow, and NO box or background behind the text**.
- **Captions — word blocks, not lines**: build them from the voiceover's word timestamps.
  Generate the voice with edge-tts `--write-subtitles`, mark keyword words in the script
  with `*asterisks*` (e.g. `aquí empieza la *trampa*`), then run
  `python3 studio/tools/wordcaps.py subs.vtt script.txt --out caps.js` and pass the result
  as `K.config({ wordCaps: CAPS })`. Blocks of **1–3 words** pop in synced to the voice;
  marked words flash **bright yellow #FFD600** (`<span class="hl">`). Fallback when there
  is no word track: the per-shot `caption:` string, in the same viral style.
  **Audio note**: edge-tts cannot reach Microsoft from this machine, so **Dan supplies
  the dialogue/voiceover audio himself**. Test videos may be rendered silent or with
  FX sounds only.
- **SVG FX layer** (`K.fx`, drawn over the 3D scene, under the HUD): use it for emphasis
  in any shot, called from `update(t, k)` with stage-pixel coordinates —
  `K.fx.rings(x, y, t)` animated concentric radar/sound waves, `K.fx.focus(x, y, t)`
  focus circle with corner ticks, `K.fx.arrow(x1, y1, x2, y2, t)` self-drawing arrow,
  `K.fx.tag(x, y, 'TEXT', t, { hl: true })` floating label. One FX accent per beat is
  enough; keep it off the caption band and the HUD corners.
- **HUD**: same behaviour as below (it tracks the story's escalating quantity), only the
  typography above replaces the old serif look. The counter prefix is #FFD600.
- **Sets and characters (Dan's feedback, 2026-11-24)**: never leave a set empty — dress
  every scene with props and details tied to the video's theme, and give characters a
  worked, recognisable look (distinct outfit, hair, signature item), not bare defaults.
- **Cinematic camera**: plan shots and transitions with zoom in / zoom out moves
  (slow push-ins, punch-ins on reactions, gentle pull-backs to reveal), not only
  static framings and lateral dollies.

## The look

- **Geometry**: boxes, cylinders, low-detail icosahedrons. Flat shading. No textures except
  text on signs and boards. Characters are blocky: box torso, tube limbs, round head with a hair
  cap, dot eyes, a line mouth.
- **Light**: one soft sun with soft shadows, hemisphere fill. Warm haze outdoors by day; deep
  navy and blue moonlight at night; near-black with a single key light in space.
- **Palette**: muted, natural colours for the world; the hero keeps one outfit (teal shirt,
  khaki trousers by default) across the whole video so they read instantly. Gold `#e8c56a` for
  the counter prefix and highlights, coral `#ff7a66` for danger or escalation.
- **Overlay**: small-caps label + big serif value top-left; small-caps label + heavy status word
  + small sub-label top-right; italic serif caption bottom centre, two lines; occasional dark
  glass card for numbers, charts or definitions; a big spaced title for chapter moments.
- **Camera**: one clear subject per shot, slow push-ins and drifts, often low and wide. Avoid
  fast spins and shaky moves.

## Choosing the HUD

The HUD tracks the story's escalating quantity. Pick it per topic, keep it stable, and change
the value at the moment the narration does:

| Topic | Left (label: value) | Right (label: status / sub) |
| --- | --- | --- |
| "What if" escalation | YOUR LUCK: ×1 → ×10⁹⁸ | YOU ARE: AVERAGE → UNBEATABLE / DAY 9 |
| Science explainer | SLEEP STAGE: REM, or MOONS: 2 | YOU ARE: DREAMING / 3:12 AM |
| History | YEAR: 1936 | LOCATION: RHINELAND / MARCH 7 |
| Countdown or scale | DISTANCE: 384,400 km | STATUS: ORBITING |

Set `prefix: ''` unless the value is a multiplier. Hide the HUD (`hud: false`) when it would
trivialise the moment.

## Planning shots

- One shot per beat (a sentence or clause), cut in the pause after it. Typical length 2–6 s;
  split anything over ~7 s into two camera setups of the same set.
- Show the literal thing first. "A coin lands on its edge" is a coin landing on its edge.
  Abstract lines become diagrams: a map with arrows, an orbit, a chart card, labelled objects
  popping in as each word is spoken.
- Alternate scale: wide establishing → close detail → diagram → back to the world.
- Reuse a set over consecutive beats, changing the camera and one element each time.
- Lists in the narration ("size, distance, path") get one visual change per item, timed to the
  words, and a status word that follows along.
- Open on a strong image of the premise; give the title card to the beat that names the topic.

## Timing inside a shot

Use the timing table: if a beat runs 22.75–27.81 and the second item is spoken around 24.7,
trigger it at `t = 24.7 - 22.75 ≈ 1.95`. Use `capIn: .08, capOut: .18` with voiceover so
captions track speech; the defaults (.35) suit silent videos.

## QC checklist (stills sheet)

- Subject visible, lit and centred enough; nothing important cut off by the frame.
- No label colliding with the HUD corners or the caption band (bottom ~18%).
- Night scenes are dark but readable: hills, trees and characters visible against the sky.
- Text on signs reads the right way round (signs facing away from camera show mirrored text).
- Diagram scale works: glowing or transparent overlays do not swallow the subject.
- Things that animate over time (phases, counters, water levels) are computed from `t`, not
  accumulated, or stills will be wrong.
