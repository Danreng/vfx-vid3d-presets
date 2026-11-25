# Worked example: "The Soldier Who Never Left" (about 20 s, 9:16, 3 scenes, 8 beats)

Source: **legend**, not documented history. The Pompeii sentry story is a popular retelling and its details are disputed. The facts below are a demonstration of format; verify every date and name before a real production, and keep the "Legend says" framing in the hook.
Palette: warm cream, terracotta, olive green, ash grey, volcano orange.
Script language: English. Route A (references only; Flow does not accept start frames together with references). Silent clips: no narrator, no music; SFX and music are separate stems.
Assets: `Cartoon-Style` (style key, used only to make the others), `Sentry`, `Digger`, `Gate-Day`, `Gate-Dusk`, `Dig-Site`. Each scene attaches only its character and its location (2 images), and every scene prompt is 150-240 words.

Why three scenes: the story changes place or light twice (the gate by day → the same gate in ash dusk → the dig site centuries later). Each change is a new generation, and the editor joins them.

## Script (62 words, 8 phrases)
1. Legend says a soldier kept guard while a volcano buried his city.
2. Pompeii, the year seventy-nine.
3. The mountain roared, and the whole town ran.
4. Ash fell like snow.
5. His fellow guards fled.
6. But no officer had ever ordered him to leave.
7. So he stayed, spear in hand, as the sky went black.
8. Centuries later, diggers found him. Still at his post.

## Timing (illustrative output of timing.py for a 19.7 s voice)
| Phrase | Window (s) | Words |
|---|---|---|
| 1 | 0.0-3.5 | 12 |
| 2 | 3.5-5.6 | 5 |
| 3 | 5.6-7.9 | 8 |
| 4 | 7.9-9.9 | 4 |
| 5 | 9.9-11.8 | 4 |
| 6 | 11.8-14.4 | 9 |
| 7 | 14.4-17.2 | 11 |
| 8 | 17.2-19.7 | 9 |

Scene blocks: Scene 1 = 0-9.9 s (Gate-Day), Scene 2 = 9.9-17.2 s (Gate-Dusk, 7.3 s), Scene 3 = 17.2-19.7 s (Dig-Site, 2.5 s). Total frames = round(19.7 × 30) = 591.

## Scene plan (Package 1, shown to the user with the asset prompts)
| Scene | Beat | Window (rel. to scene) | Shot | Visual (setup → payoff) | Planned line (not in the prompt) | Key props | Sound |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0-3.5 | opening medium | taps his spear twice, glances back at the smoking mountain, snaps front | "Legend says a soldier kept guard while a volcano buried his city." | spear | spear taps, low wind |
| 1 | 2 | 3.5-5.6 | closer medium | the mountain rumbles; he flinches, hops back a step, squares his shoulders | "Pompeii, the year seventy-nine." | spear | deep rumble |
| 1 | 3 | 5.6-7.9 | medium | two townsfolk sprint past with bundles; he stays rooted, head swinging | "The mountain roared, and the whole town ran." | spear | pounding footsteps, cloth flaps |
| 1 | 4 | 7.9-10 | insert close-up | ash flakes land on his helmet; he blinks and brushes them off | "Ash fell like snow." | spear | soft hiss of ash |
| 2 | 5 | 0-1.9 | opening medium | two guards run off, spears bouncing; his head whips after them, then snaps front | "His fellow guards fled." | spear | quick footsteps, armor rattle |
| 2 | 6 | 1.9-4.5 | close-up | he stomps once, folds an arm, puffs his cheeks; the empty stool rocks | "But no officer had ever ordered him to leave." | spear, stool | stomp, wood creak |
| 2 | 7 | 4.5-7.3 | medium | he lifts his spear overhead and slams it down; ash swirls | "So he stayed, spear in hand, as the sky went black." | spear | spear thunk, wind |
| 3 | 8 | 0-2.5 | opening medium | Digger sweeps his brush fast, ash puffs; the crest appears, he jolts back, then smiles | "Centuries later, diggers found him. Still at his post." | helmet, spear | brush strokes, one low hit |

Light is constant inside each scene. The join between Scene 1 and Scene 2 is a plain hard cut (same place, the light deepens); the 0.2 s white flash goes at 17.2 s (Scene 2 → Scene 3, a time jump), added in the editor. Facts to verify: year of the eruption, the sentry legend, who found what and when. The twist shows only the helmet and spear, nothing graphic.

## Package 1: asset prompts (complete, ready to paste, about 60-120 words each)
Generate in this order. Each prompt says what to attach in Flow.

### Cartoon-Style (style key)
Attach: nothing. Only used to make the other assets; not attached to the videos.
```
Full-frame vertical 9:16 illustration of a sunny hillside Roman town with a stone gate, cypress trees and a smoking mountain, in warm cream, terracotta, olive green and ash grey, as a fixed richly painted 3D environment with realistic lighting, soft painterly textures and no outlines. In the middle stands one flat 2D cartoon figure: a perfectly round white head with a thick black outline, small black dot eyes, thin eyebrows, small closed mouth line, spiky dark hair, a small rounded cream torso, very thin long black stick arms and legs. Soft depth of field, golden daylight. Eye level, edge to edge. No table, box, frame, workspace or text.
```

### Sentry (character)
Attach: Cartoon-Style.
```
Flat 2D round-head cartoon character in the attached style: Sentry, a young Roman gate guard: perfectly round white head with a thick black outline, small black dot eyes, thin expressive eyebrows, small closed mouth line, bronze helmet with a tall red crest, small rounded torso in a terracotta tunic with a bronze chest plate, short red cape, very thin long black stick arms and legs, bronze sandals, long wooden spear, round olive-green shield, no beard. Flat fills with one soft grey-lilac shade, no 3D shading, 2D vector look. Alert, friendly neutral face, arms hanging. Front view, full body, plain light grey background. Vertical 9:16. No text.
```

### Digger (character)
Attach: Cartoon-Style.
```
Flat 2D round-head cartoon character in the attached style: Digger, a modern archaeologist: perfectly round white head with a thick black outline, small black dot eyes behind round glasses, thin expressive eyebrows, short grey moustache, small closed mouth line, wide straw hat, small rounded torso in a khaki vest over a white shirt, very thin long black stick arms and legs, brown boots, small soft brush, no helmet, no cape, no spear. Flat fills with one soft grey-lilac shade, no 3D shading, 2D vector look. Alert, friendly neutral face, arms hanging. Front view, full body, plain light grey background. Vertical 9:16. No text.
```

### Gate-Day (location)
Attach: Cartoon-Style.
```
In the attached style, full-frame vertical 9:16 exterior of a Roman city gate, eye level, medium framing, richly painted 3D environment with realistic lighting, soft painterly textures and no outlines. A stone archway with a small wooden sentry box on the left, a cobbled street running through the gate toward terracotta-roofed houses and cypress trees, a smoking grey-orange mountain behind under a painted cloud sky, warm golden hazy light. Uncluttered, nothing moving, open floor space in the middle. Edge to edge. No table, box, frame, workspace, text or people.
```

### Gate-Dusk (location)
Attach: Cartoon-Style.
```
In the attached style, full-frame vertical 9:16 exterior of a Roman city gate, eye level, medium framing, richly painted 3D environment with realistic lighting, soft painterly textures and no outlines. The same stone archway with a small wooden sentry box on the left and the cobbled street, under a dark red-grey sky of thick ash, dim red-orange dusk light, houses and mountain faint in the haze. Uncluttered, nothing moving, open floor space in the middle. Edge to edge. No table, box, frame, workspace, text or people.
```

### Dig-Site (location)
Attach: Cartoon-Style.
```
In the attached style, full-frame vertical 9:16 exterior of a Roman city gate, eye level, medium framing, richly painted 3D environment with realistic lighting, soft painterly textures and no outlines. The same stone archway and wooden sentry box on the left, half uncovered from a thick layer of pale grey volcanic ash, small wooden scaffolding and a bucket beside it, clean grey morning light under a calm blue-grey sky. Uncluttered, nothing moving, open floor space in the middle. Edge to edge. No table, box, frame, workspace, text or people.
```

**No start frames.** Flow does not accept them together with references. Each location image is framed as the medium eye-level view that Beat 1 opens on, and each scene prompt says "the scene opens on this view". Fallback if a scene still drifts: a scene composite reference (templates §5), attached as an ordinary reference.

## Package 2: Scene 1 prompt (10 s, 4 beats; attach Sentry and Gate-Day; no style key)
```
Silent 9:16 cartoon in the attached style: flat 2D round-head characters, thick black outlines, thin stick limbs (never 3D, never side profile), in a fixed painted 3D environment. Warm golden hazy light. No narrator, voices, crowd sounds or music; mouths stay closed.
@Sentry (Sentry): Roman guard, bronze helmet with tall red crest, terracotta torso, red cape. Extras: two townsfolk with bundles.
@Gate-Day (city gate): the set exactly as in the image; the scene opens on this view.
Locked: background exactly as in the image, same light, nothing added or moved. Spear (long wooden shaft, bronze tip) never changes. The Sentry never leaves the gate; only he has the crest, cape and spear.
Camera: zoom-in only, quick punch-in on reactions, small shake on impacts, no pans or pull-backs. No on-screen text.

Beat 1 (0-3.5s): opening medium. @Sentry taps his spear twice, glances back at the smoking mountain, snaps front; eyebrows pinched, eyes wide. Sound: spear taps, low wind.
Transition: ink swipe.
Beat 2 (3.5-5.6s): closer medium. The mountain rumbles; @Sentry flinches, hops back, squares his shoulders; eyebrows high, eyes wide. Sound: deep rumble.
Transition: card slide.
Beat 3 (5.6-7.9s): medium. Two townsfolk sprint past @Sentry, bundles bouncing; he stays rooted, head swinging, eyebrows raised, wavy mouth. Sound: pounding footsteps, cloth flaps.
Transition: dark iris.
Beat 4 (7.9-10s): insert close-up on helmet. Ash flakes land on @Sentry; he blinks, brushes them off, worried eyebrows. Sound: soft hiss of ash.
Silent clip.
```

## Package 3: Scene 2 prompt (7.3 s window, 3 beats; a new generation because the light changes; attach Sentry and Gate-Dusk)
```
Silent 9:16 cartoon in the attached style: flat 2D round-head characters, thick black outlines, thin stick limbs (never 3D, never side profile), in a fixed painted 3D environment. Dim red ash dusk light. No narrator, voices, crowd sounds or music; mouths stay closed.
@Sentry (Sentry): Roman guard, bronze helmet with tall red crest, terracotta torso, red cape. Extras: two guards in plain helmets.
@Gate-Dusk (city gate in ash dusk): the set exactly as in the image; the scene opens on this view.
Locked: background exactly as in the image, same light, nothing added or moved. Spear and stool never change. The Sentry never leaves; the guards leave in Beat 5.
Camera: zoom-in only, quick punch-in on reactions, small shake on impacts, no pans or pull-backs. No on-screen text.

Beat 5 (0-1.9s): opening medium. Two guards run out of frame; @Sentry's head whips after them, eyes wide, then snaps front, eyebrows low. Sound: quick footsteps.
Transition: dark iris.
Beat 6 (1.9-4.5s): close-up. @Sentry turns stubborn: stomps, folds his free arm, puffs his cheeks, eyebrows low, flat mouth; the empty stool rocks. Sound: stomp, wood creak.
Transition: ink swipe.
Beat 7 (4.5-7.3s): medium. @Sentry lifts his spear overhead, slams it down with a punch-in; chin up, angled eyebrows, proud smirk. Sound: spear thunk, wind.
Hold: same frame, ash drifting.
Silent clip.
```
Use a shorter Flow duration if offered; otherwise generate 10 s and trim at 7.3 s.

## Package 3: Scene 3 prompt (2.5 s window, 1 beat; attach Digger and Dig-Site)
```
Silent 9:16 cartoon in the attached style: flat 2D round-head characters, thick black outlines, thin stick limbs (never 3D, never side profile), in a fixed painted 3D environment. Clean grey morning light. No narrator, voices, crowd sounds or music; mouths stay closed.
@Digger (Digger): archaeologist, wide straw hat, round glasses, grey moustache, khaki vest, soft brush.
@Dig-Site (dig site): the set exactly as in the image; the scene opens on this view.
Locked: background exactly as in the image, same light, nothing added or moved. A bronze helmet with tall red crest and a long wooden spear lie in the sentry box, never change. No soldier or body, only objects.
Camera: zoom-in only, quick punch-in on reactions, small shake on impacts, no pans or pull-backs. No on-screen text.

Beat 8 (0-2.5s): opening medium. @Digger kneels at the sentry box, sweeps his brush fast, ash puffing; the helmet's crest appears, he jolts back, eyes wide, eyebrows shooting up, then smiles delightedly. Sound: quick brush strokes, one low hit.
Hold: same frame, dust drifting, Digger bobbing happily.
Silent clip.
```
Use a shorter Flow duration if offered; otherwise generate 10 s and trim at 2.5 s.

## Package 3: music brief
```
Instrumental loop, 96 BPM, playful march built from kick and snare, plucked bass and a soft brass pad, light percussion. Steady, simple, no vocals, no lyrics. Length at least 25 seconds, or a clean loop. No intro build, no big ending.
```
Cut plan: music from frame 0, **stops at 17.2 s** (start of "Centuries later..."), optional low drone under the last 2.5 s.

## Assembly sheet
1. Scene 1 clip: 0-9.9 s. Scene 2 clip: trim to 7.3 s and cut in at 9.9 s (a plain hard cut; same place, deeper light). Scene 3 clip: trim to 2.5 s and cut in at 17.2 s with a 0.2 s white flash added in the editor.
2. Nudge each clip so the action lands about 0.1 s before its word; speed change at most ±8 %. Editor motion pass: a punch-in (100 → 115 %) on the slam in Beat 7 and on the reveal in Beat 8, a small shake on the spear thunk, a short whoosh on each transition.
3. Listen to every clip: if any voice or music appears, mute that clip's audio. Export `picture.mp4` muted at 19.7 s.
4. Build the SFX stem (clean clip audio, a library, or synthesized) and the music stem, then run `mix.py` and `finish.sh` (music −6 dB and SFX −6 dB or lower versus the voice).
