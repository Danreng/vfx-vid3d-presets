# Prompt templates

The structure is the one used by omni-storybook-director and omni-stickman-director (header, characters, location, locks, beats with named transitions), **compressed**: Omni Flash stops using the references when a prompt is long, so the prompts are short and the references do the describing. Keep the block order; every line exists because leaving it out caused a failure (see failure-log.md). Prompts are written in English. Any diegetic text inside quotes is written in the video's language.

## Delivery format (read first)
- **Every prompt Claude gives the user is complete and ready to paste.** All brackets are resolved. Never deliver a prompt that says "paste the character card here", "same as above" or similar, and never deliver a card, sheet or description on its own for the user to paste elsewhere.
- Each prompt goes in its own code block, under a heading with its name, a line `Attach:` listing the references to attach in Flow (or "nothing"), and for videos the duration.
- **Word budgets (count them before delivering):** scene prompt 150-220 words with 3 beats, up to 240 with 4 beats (never 5 beats); asset prompts about 60-120 words; Route B scene prompts up to about 300 words, because without references the prompt has to describe everything.
- **Say only what the references do not show.** The images already carry faces, outfits, colours and places. The scene prompt adds the action, the expression, the locks and the sound. Each character appears with a short identity tag (8-12 words, only features that are identical in its image prompt); the full description lives only in the character's image prompt. Cut any adjective that does not change what is shown.
- **Name every attached reference where it acts**, in the sentence of the beat (`@Sentry lifts his spear`), not only in a header line. Omni weighs a reference more when the prompt uses it.
- One rule is stated once. The audio rule appears once at the start and as a two-word reminder at the end; the background lock appears once.

## Contents
1. The look words and the character design
2. Style key image
3. Character image
4. Location image
5. Scene composite reference (fallback only)
6. Scene prompt (10 seconds, silent, locked, short)
7. Transitions, camera and sound palettes
8. Music brief
9. Route B: direct prompt with no assets
10. Text-on variant
11. Vocabulary

---

## 1. The look words and the character design
Use these exact phrases so every prompt describes the same hybrid look: flat 2D vector-style characters with thick black outlines, standing in a richly painted 3D environment (the look of popular animated explainer shorts).

**Character design (the look to match):**
- **Head:** a large, **perfectly round white head (a circle, never an egg or an oval)**, about 45 % of the figure's height, with a thick black outline of even weight and soft pale grey-lilac shading on its lower side. Face: two small black dot eyes with a thin upper-lid line (open and alert by default), thin expressive eyebrows, a small nose line and a small closed mouth line. No ears. On top, a separate hair shape with its own thick black outline (spiky, swept, tufts) or a hat (top hat, bowler, cap, ranger hat) in one solid colour.
- **Body:** a small rounded torso dressed for the era (vest, jacket, uniform, tunic) in flat colours with a thick black outline and one soft shade tone. Very thin, long black stick arms and legs (the legs about half of the figure's height), small simple hands and small shoes.
- **Rendering:** thick black outlines on the head, hair, clothes and any prop the character holds; flat colour fills with one soft grey-lilac shade tone; no 3D shading, like a 2D vector cutout.
- **Expression:** lively and readable at a glance. Emotions are carried by the eyebrows (raised, pinched, angled, low), the eyelids (lifted wide for surprise or fear, a flat lid line for a smug moment), the dot pupils (looking left, right, up), a closed mouth line that changes shape (smile, wide closed grin, frown, wavy worry line, flat line, smirk, pressed lips) and big posture. The mouth never opens (see the audio rule). At most one small effect mark per beat (a sweat drop, a blush, a few sparkles), never letters or punctuation marks.
- **Never write:** egg, egg-shaped, oval head, sleepy, tired, deadpan, bored, half-closed, heavy-lidded, droopy. They produce egg heads and exhausted faces.
- **Variety between characters:** hair or hat shape and colour, torso colour, height and one accessory. The round white head, the thick black outline and the stick limbs stay the same so the cast reads as one world.

**Cards phrase** (the short form used inside prompts): flat 2D round-head cartoon characters with a perfectly round white head, a thick black outline, small dot eyes, a small torso and thin stick arms and legs.
**World:** a fixed, richly painted 3D environment (sky, far background, midground, foreground props) with realistic lighting, saturated colours, soft painterly textures and depth of field. No outlines on the environment: the thick black outline belongs to the characters and the props they hold.
**Camera and lens:** slow push-in, a quick punch-in on reactions, shallow depth of field on close-ups, sharp mediums.
**Always add (short form in scene prompts):** "flat 2D round-head characters with thick black outlines and thin stick limbs (never 3D, never side profile)". The long form ("they squash, stretch, tilt and bob like cutouts") is only for asset prompts when the result comes out 3D.

---

## 2. Style key image
Attach: nothing. It is used to make the other assets and is **not attached to video generations** unless the look drifts.
```
Full-frame vertical 9:16 illustration of [setting], in [palette: 4-5 named colours], as a fixed richly painted 3D environment with realistic lighting, soft painterly textures and no outlines. In the middle stands one flat 2D cartoon figure: a perfectly round white head with a thick black outline, small black dot eyes, thin eyebrows, small nose line, small closed mouth line, [hair or hat with its own outline], a small rounded [colour] torso with a thick black outline, very thin long black stick arms and legs. Soft depth of field, [light]. Eye level, edge to edge. No table, box, frame, workspace or text.
```

## 3. Character image
Attach: the style key. One image per recurring character. The full description lives here; scene prompts only carry its identity tag.
```
Flat 2D round-head cartoon character in the attached style: [Name], [age and role]: perfectly round white head with a thick black outline, small black dot eyes with thin upper lids, thin expressive eyebrows, small nose line, small closed mouth line, [hair or hat, with its own thick outline], small rounded torso in [clothing, exact colours] with a thick black outline, very thin long black stick arms and legs (legs about half the height), small hands, [shoes], [signature item], [exclusions, e.g. no beard]. Flat fills with one soft grey-lilac shade, no 3D shading, 2D vector look. Alert, friendly neutral face, arms hanging. Front view, full body, plain light grey background. Vertical 9:16. No text.
```
Checks Claude makes before delivering:
- The identity tag used in scene prompts contains only features that appear in this description.
- The outfit or face does not resemble a famous character, a mascot or a real living person.
- Two characters who share a scene differ in hair or hat, torso colour and one accent colour.
- If the generated head comes out egg-shaped or oval, regenerate with "the head is a perfect circle". If the result is 3D or shaded, regenerate with "no 3D shading, no gradients, flat 2D vector".
- The background is plain: a background in the character image leaks into the scene.

## 4. Location image
Attach: the style key. One image per place and per light (the same place at dusk is a second image, e.g. `Gate-Day`, `Gate-Dusk`). It is framed as the **medium eye-level view Beat 1 opens on**.
```
In the attached style, full-frame vertical 9:16 [exterior/interior] of [place], eye level, medium framing, richly painted 3D environment with realistic lighting, soft painterly textures and no outlines. [Key objects with colours and positions, background layers, light and sky]. Uncluttered, nothing moving, open floor space in the middle. Edge to edge. No table, box, frame, workspace, text or people.
```
Never write: diorama, tabletop, miniature, model set, shadow box.

## 5. Scene composite reference (fallback only)
Flow does not accept a start frame together with references, so this is **not** a start frame. Use it only when a scene still drifts (see the ladder in failure-log.md). Attach: the location image and the scene's character.
```
In the attached style, one medium eye-level image of [place and light] with [Name, short identity tag] standing [pose, expression], facing the camera, [key prop in its starting state]. Flat 2D round-head character with a thick black outline in a richly painted 3D environment. Vertical 9:16, [light]. Nothing else. No text.
```
The user then attaches this image to the scene generation **as an ordinary reference**, with at most one character image, instead of the separate location image.

---

## 6. Scene prompt (10 seconds, silent, locked, short, full of action)
Attach: the characters in the scene (at most 2) and the location image. Not the style key.
```
Silent 9:16 cartoon in the attached style: flat 2D round-head characters, thick black outlines, thin stick limbs (never 3D, never side profile), in a fixed painted 3D environment. [Light]. No narrator, voices, crowd sounds or music; mouths stay closed.
@[Name] ([Name]): [identity tag, 8-12 words]. [Extras, at most 3: one short phrase.]
@[Location-File] ([descriptive name]): the set exactly as in the image; the scene opens on this view.
Locked: background exactly as in the image, same light, nothing added or moved. [Prop]: [one-line fixed description], never changes. Same outfits. [State lock, e.g. the Sentry never leaves the gate.] [Only when 2+ named characters: only @A has [feature]; only @B has [feature].]
Camera: zoom-in only, quick punch-in on reactions, small shake on impacts, no pans or pull-backs. No on-screen text.

Beat 1 (0-[t]s): opening medium. @[Name] [setup movement], then [payoff action with a prop or a gesture]; [expression: eyes, eyebrows, closed mouth]. Sound: [1-2 physical effects].
Transition: [name].
Beat 2 ([t]-[t]s): [medium / close-up / insert]. @[Name] [setup movement], then [payoff]; [expression]. Sound: [effects].
(4 beats by default, 3 when the window is under about 8 s or one beat holds a big action, never 5; the last beat ends at the end of the scene window)
Hold: [only if the window is under 10 s] same frame, [one ambient motion and a small idle movement].
Silent clip.
```
Notes:
- **Action density (what makes the clip move):** every beat has (a) a body movement (walk, lean, hop, point, grab, throw, stumble, spin, shrug, nod, stomp, pace), written as **setup → payoff** in one sentence ("leans in, then yanks the lever and recoils"), (b) a gesture or a prop interaction, and (c) an expression change. The movement starts in the first second of the beat. Never write a beat where the character only stands and blinks. A second character or an extra that reacts counts as movement.
- **Expressions:** every beat names the expression of the character on screen (eyebrows, eyelids, pupils, closed-mouth shape); the expression changes at least once per scene. Never write the words listed under "Never write" in §1.
- Beat times are relative to the scene start. If the window is shorter than 10 s, the Hold line covers the remaining seconds and they are trimmed in the editor. If Flow offers a shorter duration that covers the window, use it and drop the Hold line.
- Beat 1 of every scene, including the hook, is the opening medium shot and starts on the view of the location image. There are no start frames.
- The shot size changes between beats only under the transition. Never write wide shots with tiny characters; named characters fill at least a third of the frame height.
- Characters may walk across the set, enter from the edge of the frame or step toward the camera, always inside the area the location image shows.
- The props named in `Locked:` are the only props that act; the rest of the set is fixed background.
- Never write quoted speech or the planned narration in the prompt.
- **Cut order if over budget:** ambient motions, then adjectives, then the extras, then the smallest gesture. Never cut the locks, the audio line, the expressions or the payoff actions.

---

## 7. Transitions, camera and sound palettes
**Transitions between beats (animated masks inside the same location and light; a different one at each change; the name alone is enough to start, e.g. `Transition: ink swipe.`; add a 2-3 word description only if Omni ignores a transition):**
- **Ink swipe:** a thick black ink brush stroke sweeps across the frame and reveals the next beat.
- **Card slide:** a flat painted card slides across the frame and off, revealing the next beat.
- **Dark iris:** the frame closes into a circle drawn by one dark line and opens on the next beat.
Scene-to-scene joins (place, time or light changes) are made in the editor: a hard cut, with a 0.2 s white flash on time jumps. They are never written into a prompt.

**Camera (zoom-in moves only, they never reveal new space):** a slow push-in (about 10 %) during the beat; a quick punch-in (up to 15 %) on the reaction; a light handheld sway (1-2 degrees); a small shake on impacts. **Never** pan, orbit, crane, pull back, roll or whip: those invent new background.

**Sound palette (physical, restrained, nothing vocal):** cloth flap, footsteps on stone or dust, armor clink, wood creak, spear thunk, paper rustle, wind, soft hiss of ash or sand, brush strokes, ink swoosh on transitions, a single low hit on the twist.
**Never in a Sound line:** voices, murmur, crowd, shout, roar, scream, cheer, laugh, sigh, whisper, singing, humming, music, score, melody, theme, choir, bell chimes that read as music.

---

## 8. Music brief
Deliver once per short (Package 3). Instrumental only, loopable.
```
Instrumental loop, [BPM, e.g. 96 BPM], [mood: playful march / suspenseful / warm folk], built from [kick and snare, plucked bass, brass or synth pad, light percussion]. Steady, simple, no vocals, no lyrics. Length at least [voice length + 5] seconds, or a clean loop. No intro build, no big ending.
```
Cut plan for the editor: the music plays from the first frame, **stops at the twist line** (give the time in seconds from the plan), and an optional low drone continues under the last words.

---

## 9. Route B: direct prompt with no assets
Same as §6, without @ tags and with the look and the characters described inline (this is why it is longer, up to about 300 words):
```
Silent 9:16 cartoon: flat 2D round-head characters with thick black outlines and thin stick limbs (never 3D, never side profile), [character design phrase from §1], in a fixed richly painted 3D environment. [Light]. No narrator, voices, crowd sounds or music; mouths stay closed.
[Name]: [full description as in §3].
Location ([descriptive name]): [full description as in §4].
Locked: ...
```
Everything else (locks, camera line, beats, hold, closing line) stays. Warn the user once that characters and style will drift more than with references.

---

## 10. Text-on variant
Use only if the user asks for diegetic text (a carved message, a sign). Replace "No text on screen." with:
```
The only text in this clip is "[1-3 words]" carved on [the object], large, readable, not mirrored. No other text.
```
and put `Text: "[1-3 words]"` in the beat where it appears.

---

## 11. Vocabulary
**Outfits (on the small rounded torso):** tunic, cape, armor, helmet, vest and tie, apron, dress, toga, leaf-print shirt, stripes. State exact colours and materials, plus one signature item.
**Hair and headgear (one solid colour, with its own thick black outline):** dark tufts, side-parted swoosh, orange spikes, top hat, bowler hat, straw hat, cap, ranger hat, helmet, crown.
**Movement verbs (setup → payoff):** walk in, pace, hop, lean in, point, grab, pull, yank, push, lift, throw, catch, stumble, spin, shrug, nod, shake the head, stomp, tip the hat, wipe the forehead, recoil, double take (look away, look back), wave an arm, dust off.
**Arm poses:** hang, spear, point, up, wave, hip, belly, temple (scratching the head), lift, reach, cheek, shield, cross, thumb.
**Expressions (always a closed mouth; carried by eyes, eyebrows, mouth shape and posture):** happy (clear curved smile, eyes bright), excited (wide closed grin, eyes sparkling, brows high), proud (chin up, firm smile), surprised (eyes very wide, brows raised high, mouth a small tight line), scared (eyes wide with tiny pupils, brows pinched up, wavy mouth line, one sweat drop), worried (brows pinched, wavy line), confused (one brow up, one down, mouth skewed), embarrassed (blush, eyes looking away), sad (brows tilted up in the middle, mouth turned down), angry (brows low and angled, pressed lips, puffed cheeks), stubborn (round fixed eyes, low angled brows, firm straight line), smug (one brow raised, a small closed smirk), determined (bright eyes, firm line), asleep (closed eyes) only when the story needs it.
**Camera:** slow push-in, quick punch-in on reactions, light sway, small shake on impacts. **Shot sizes:** close-up, medium, insert on one prop.
**Transitions:** ink swipe, card slide, dark iris.
