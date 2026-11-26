---
name: summit-obsession-motion
description: Create vertical 2D stickman and HUD motion graphics videos in the dark obsidian summit and day-counter comparison style. Use when the user asks to generate prompts, scripts, scene breakdowns, or motion graphics specifications for dark minimalist stickman comparisons (climbing slopes, training stages, progressions, rain/spotlight FX, telemetry HUDs, and bold sans-serif counters).
---

# summit-obsession-motion

## Summary

Generate structured motion graphics specifications, scene breakdowns, and runnable code or compositions using code-driven motion tools (such as HyperFrames, Remotion, or Motion Canvas) that replicate a dark, high-contrast 2D stickman comparison style with telemetry counters, dramatic lighting, and adaptable typography.

## When to Use

* Creating motion graphics storyboards or runnable 2D animations for vertical shorts (9:16) with stickman characters.
* Building comparative progression sequences across time, lanes, or contrasting approaches tailored to the script topic.
* Designing minimalist dark HUDs with live metrics (distances, angles, counters, dynamic status tags) and atmospheric effects (rain streaks, spotlights, glows, tremor lines).

## Steps

1. **Define the Container and Palette**
   * Set a vertical 9:16 canvas. Treat a rounded dark-screen frame with a subtle yellow or warm-gold outer border over a deep dark-slate or charcoal-green backdrop as an optional mobile-screen reference framing, not a mandatory constraint for every video.
   * Use near-black (`#060709` to `#0E1116`) playfields separated by crisp hairline dividers (`#242933`).
   * Keep characters crisp white (`#F4F6F8`), with crimson/red (`#FF2A2A` / `#D92626`) for high intensity, strain, or warnings, and warm amber/gold (`#F5B027`) for milestone or spotlight highlights.

2. **Structure the Layout Mode**
   * **Stacked Lane Mode:** Use a bold topic-specific top header above 2 or 3 horizontal split lanes. Each lane shows a topic-relevant concept label on the top-left, a numeric metric plus a contextual secondary status or condition tag on the top-right, a terrain or progress line with subtle markers, and a stickman moving along the path.
   * **Time / Milestone Counter + Stage Mode:** Use a large centered time or milestone header adapted to the script above evenly spaced stat columns with large tabular numerals. Below, render a dark stage with topic-fitting props (such as a pull-up bar, background posts/mesh lines, or scene elements), warm conical spotlights, and distinct character poses matching the narrative.

3. **Apply Typography and Telemetry Rules**
   * Use geometric, condensed or grotesk sans-serif uppercase display typography with tight tracking and tabular numerals (`tabular-nums`) so counters never jitter while animating.
   * Adapt all headers, column titles, metric units, status tags, and callout badges dynamically to the specific video script and subject matter rather than reusing fixed labels from a single example.
   * Render callout badges as compact dark pills or crisp high-contrast labels positioned right beside the character, and apply subtle outer bloom/glow on high-intensity elements without muddying edge sharpness.

4. **Specify Motion, Effects, and Pacing**
   * Animate stickman limbs with snappy, weight-driven 2D inverse/forward kinematics matched to the action and telemetry (heavy laboured movement under high load or steep incline, steady rhythmic motion on moderate paths, or tense exertion).
   * Layer diagonal semi-transparent rain streaks across the scene for gritty atmosphere, volumetric amber spotlight cones on the stage, and short red motion/strain ticks around overexerted limbs or falling sparks/droplets when relevant to the script.
   * Keep cuts and metric ticks punchy so every stat jump or lane overtake reads immediately on mobile screens.

5. **Select Code-Driven Rendering Tools**
   * Generate scenes and compositions directly through code or motion frameworks (such as HyperFrames, Remotion, Motion Canvas, or HTML5/CSS/Canvas/SVG pipelines) so the agent can produce exact HUDs, deterministic counters, and clean 2D kinematics without relying on external AI image or video generators.
   * Match the output format to the target tool: provide runnable scene code, component/timeline structures, or structured animation specs ready for the user's local renderer or CLI pipeline.

6. **Configure Audio and Synchronization**
   * Keep voiceover and sound effects (FX) separated and aligned to timeline timestamps or metric/stat changes.
   * If the agent or pipeline cannot generate dialogue voice audio, generate only the FX audio track or FX synthesis/cue specification (such as Web Audio, synthesized impacts, ticks, rain, or timeline FX markers) and leave slot markers or mix hooks for external voice files created by the user in tools like ElevenLabs, VoiceStudio, or similar TTS platforms.
   * Document exact timestamp cues, voice track entry/exit points, and FX triggers so external voiceovers and generated FX stay synchronized with visual transitions.

7. **Deliver the Output**
   * Provide a concise visual style summary, runnable code or scene specifications tailored to the chosen rendering framework, an audio/sync plan (FX and voice track slots), and a structured shot/layer breakdown with exact text, colors, HUD values, and animation cues.

## Gotchas

* Avoid cluttering the dark playfield with busy textures or complex scenery; the contrast between empty obsidian space and crisp white/red silhouettes is what makes the HUD legible.
* Keep stat labels and numbers aligned across time jumps or scene transitions so the viewer immediately sees which metric compounds and which stays flat.
* Match character posture, environment cues, and HUD labels to the video script so the visuals never feel like recycled text from an unrelated topic.
* Prefer deterministic 2D code/vector rendering (HTML/CSS/Canvas/SVG, HyperFrames, Remotion, or Motion Canvas) over external AI image/video generators so text, numbers, and HUD layouts stay crisp and accurate.
* When dialogue voice generation is unavailable, do not fake or skip sync timing: generate FX only and provide explicit timestamp slots so external voiceovers from ElevenLabs, VoiceStudio, or similar tools align cleanly with the cuts and counter jumps.

## Dan's production standard — "V3 quality" (set 2026-11-25, applies to EVERY summit video)

Reference production: "Dormir 5 horas vs 8 horas" v3/v4 (`~/workspace/videos/dormir-vs/`, in-house Canvas engine: page.html + render2d.js from the inhouse-2d-short skill). Dan's verdict on v3: "rozando lo perfecto". Adapt the staging to each new topic, but keep this quality, creativity and dynamism:

### Character (from Dan's own reference images)
* Head = SOLID filled disc attached directly to the torso — no gap, no outline-only head. The torso stroke rises and tucks under the disc.
* Thick bold strokes (torso ≈31px, legs ≈25px, arms ≈22px at 1080×1920) with round caps/joins; capsule feet; warm amber glow (shadowBlur) around the figure.
* Small expressive eyes + mouth, FRONT VIEW ONLY: neutral = dot eyes + soft smile; strained/tired = droopy lidded eyes + downturned mouth + red strain ticks + a sweat drop; energized = bright eyes + open smile. Faces never appear in profile view.
* Walk-ins in side profile: body faces the direction of travel, arms swing in CONTRAFASE with the same-side leg, knees bend only backward during the swing, capsule feet mirrored to the walking direction, far limbs dimmer for depth. On arrival, a 3D flip (scaleX squash) turns the character to front view.

### Stage and motion design
* NO background grid/retícula (Dan, v4): clean empty obsidian stage — only spotlights, characters, props the script calls for, and effects. The empty-space contrast is the look.
* Dynamic transitions are mandatory, not decoration: 3D flip on header changes (SEMANA 1→4 style), parallax push-in (HUD layer static, stage layer slowly zooms), light sweeps on rises, impact rings when a metric lands, scale pops on landed counters, screen shake on collapses, slight camera tilt under final rain.
* Nothing may look frozen: continuous breathing/sway, floating dust in the light beams, flickering cones, subtle per-frame film grain. QA freezedetect must report ZERO freezes ≥0.4 s.
* Props must serve the narration (e.g. a fast-spinning clock behind the character who is "running behind the clock").

### HUD, captions, audio, QA, delivery
* Counters animate (count up / fall / rise) in sync with the narration phrases; values turn red when collapsed, amber when excellent; callout pills (AGOTADO, LUCIDEZ ALTA style) pop beside the character.
* Viral word-block captions (Dan's house style): Anton, uppercase, white with thick black outline + hard shadow, 1–3 word blocks, keywords in #FFD600 yellow — uppercase the text BEFORE inserting lowercase `<span class="hl">` and verify the yellow is visible in frames from the FINAL MP4; blocks lead the voice by 0.12 s.
* Audio: Dan supplies the voiceover; measure its real phrase timings (silence/RMS analysis) and adapt the scene timeline to them. Synthesize the FX track from his cue sheet (counter clicks, falling/rising tones, alert ticks, rain, closing hit), mix under the voice, finish at ≈ −14 LUFS, true peak ≤ −1 dB.
* QA before delivery: freezedetect 0, blackdetect 0, loudness measured, and visual check of frames extracted from the FINAL MP4 (walk moment, each expression, final state).
* Deliver revisions under a NEW filename (-v2, -v3…) — same-name attachments get cached by Dan's client and look unchanged.