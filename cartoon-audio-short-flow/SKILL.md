---
name: cartoon-audio-short-flow
description: Make a vertical animated cartoon short (flat 2D round-head expressive characters in a painted 3D toon world) that the user generates in Google Flow with Gemini Omni 1.1 Flash or 1.2 Flash. Offers 10 ideas, writes the script, then from the user's voiceover produces the reference-image prompts and the locked, silent 10-second video prompts to paste into Flow (same prompt structure as the omni-storybook / omni-stickman skills), plus timing, a mix at half the voice level and final assembly. Use for any cartoon short, animated story video or 3D cartoon video request where the video is generated in Flow/Omni and not rendered inside Claude.
---

# Cartoon short for Google Flow: idea → script → voiceover → image + video prompts → finished MP4

The look: flat 2D round-head cartoon characters (a perfectly round white head with a thick black outline, small dot eyes, expressive eyebrows, a small closed mouth line, a small rounded torso, very thin long black stick arms and legs) standing in a richly painted 3D environment with realistic lighting and soft depth of field. The full character design is in `references/prompt-templates.md` §1.

**What is different from the Claude-rendered version:** Claude no longer renders the picture. Claude writes the prompts (images and video) for **Gemini Omni 1.1 Flash / 1.2 Flash in Google Flow**, the user generates them, and Claude then times, mixes and finishes.

**Omni Flash is fragile, so the prompts are locked.** Tests on 1.1 Flash and 1.2 Flash showed objects morphing, backgrounds changing mid-clip, voices and narration appearing in clips that should be silent, and references not being respected. **Flow does not accept a start frame together with references, so this skill works with references only and never uses start frames.** The prompt structure below is the one used by the omni-storybook-director and omni-stickman-director skills (header, characters, location, locks, audio line, beats with named transitions), **compressed to 150-240 words per scene**, plus the consistency rules in the next section. Every rule traces to a row in `references/failure-log.md`.

Read these as you go:
- `references/pacing.md`: scene blocks, beats and word budgets (Stages 3 and 4.2)
- `references/prompt-templates.md`: every image and video prompt template (Stages 4.3 and 4.4)
- `references/failure-log.md`: what breaks and why (read before writing any scene prompt)
- `references/example-soldier.md`: a complete worked example (20 s, 3 scenes, 8 beats)
- `scripts/timing.py`, `scripts/mix.py`, `scripts/finish.sh`, `scripts/contact_sheet.sh`

## Rules
- Stories, characters and shots are always original. Never recreate another creator's video shot for shot. Offer an original take on the same idea instead.
- No real, named living people as characters, and no brand mascots or logos.
- No captions unless the user asks. Diegetic text (a carved message, a sign) is fine only if it is 1-3 words, and it must read correctly (not mirrored). Omni garbles long text, so prefer symbols.
- Never edit or re-time the voice. The picture is timed to it. Each beat's action starts on its phrase; fine alignment is done in the editor by trimming clips (speed change at most ±8 %) so every visual reaction lands about 0.1 s before its word.
- **Omni cannot take audio input.** Neither Flow nor Higgsfield accepts an uploaded audio file for Omni, so the voiceover is never given to Omni. Every clip is requested **silent of voices and music**, and **the audio Omni returns is never trusted** (see 4.7).
- **Audio levels:** the music bed sits at 50 % of the voice level (−6 dB, gated RMS). SFX sit at 50 % or slightly less, with peaks capped so no hit pokes out over the narration. Always mix with `scripts/mix.py`, never by hand. Use no ducking or compression that would change this ratio; only one linear gain plus a peak limiter goes on the whole mix (`scripts/finish.sh`).
- **Every prompt is delivered complete, ready to paste, and short.** No placeholders, no "paste the character card here", no descriptions or cards handed over on their own. Each character, prop and place is described in full once, in the image prompt that creates it; scene prompts carry only a short identity tag, because the attached images do the describing and long prompts make Omni ignore them. Each prompt is in its own code block with its name, an `Attach:` line and, for videos, the duration (see `references/prompt-templates.md`, Delivery format).
- **Plan before prompts.** Show the scene plan and the asset prompts and get approval before any video prompt. Users lose credits when prompts arrive before the idea is agreed. Keep the user informed with a task list, and review each clip before writing the next scene.
- Facts are never invented by Omni. Anything shown as true is verified first (see Stage 2).

## Consistency rules for Omni Flash (apply to every scene)
1. **One scene = one 10-second generation = one location = one light.** A change of place, time of day or light is a new scene (a new generation with its own location image). Never jump places inside a clip, never write a "wide reveal" of a new area, and never put a time jump inside a clip. Flow's scene extension only continues the same place.
2. **The background is locked.** The location image is the whole set. The camera only **zooms in**: a slow push-in during the beat, a quick punch-in (up to 15 %) on the reaction, a light sway of 1-2 degrees and a small shake on impacts. No pans, no crane, no orbit, no pull-back, no roll, no whip: they invent new background. Characters move freely inside the area the location image shows; buildings, hills, sky and props in the set never move, appear or change.
3. **Objects are locked.** Every prop that matters has a fixed one-line description (shape, size, colour), the same in every scene, and the prompt says it never morphs, merges or turns into anything else. At most 2 key props per beat, at most one prop change per scene. No crowds: at most 3 plain extras, and they are described in one line. No machinery, no liquids, no fire or smoke as a key subject (use them as faint ambient only).
4. **Four beats by default, each one a two-stage action.** A 10-second scene has 4 beats of about 2-2.5 s (3 when the window is under about 8 s or one beat holds a big action, never 5). Each beat is one sentence with **setup → payoff** ("leans in, then yanks the lever and recoils"), a visible reaction and an expression. **Beat 1 of every scene is the opening medium shot, framed exactly like the location image**, and the scene opens on that view. Later beats vary between medium, close-up and insert on one prop; no wide shots with tiny named characters.
5. **Characters are locked.** At most 2 named characters per scene. They fill at least a third of the frame height, face the camera, keep the same outfit and never gain or lose items. Each has a full description in its image prompt only, and an **identity tag** (8-12 words, only features that appear in that description) in every scene prompt. Distinct hair or headgear, torso colour and one distinct accent colour each.
6. **Reference budget: few references, used by name.** Attach only what the scene uses: its characters (at most 2) and its location image, 2-3 images in total, all 9:16. The style key is used to make the assets and is **not attached to video generations** (the character and location images already carry the look); add it back only if the look drifts. Attach to the generation itself and pick each from the @ list. **Name every attached reference in the beat where it acts** (`@Sentry lifts his spear`). References are the only anchor (no start frames): the location image is framed like Beat 1 and the scene opens on that view. If the references are still ignored, shorten the prompt, then use the scene composite reference (4.3).
7. **Beats change under animated transitions, not camera moves.** A named animated mask (ink swipe, card slide, dark iris) hides the re-framing between beats. Never use a continuous camera move to go from one beat to the next.
8. **Silent clips.** One audio line at the start ("No narrator, voices, crowd sounds or music; mouths stay closed") and the two-word reminder "Silent clip." at the very end. Characters' mouths stay closed (a simple mouth line, never an open mouth). No crowds, no shouting, roaring, cheering or murmur in `Sound:` lines. At most 2 physical effects per beat.
9. **Short prompts.** Omni Flash stops using the references when the prompt is long. A scene prompt is **150-220 words** with 3 beats and up to **240** with 4 (never more). Describe only what the references do not show: the action, the expression, the locks and the sound. Do not re-describe faces, outfits or places beyond the identity tag. One sentence per beat, at most 3 ambient motions, no stacked adjectives, no repeated rules, no contradictory instructions. Count the words before delivering; if over budget, cut ambient motions, then adjectives, then extras, then the smallest gesture, never the locks, the audio line, the expressions or the payoff actions.
10. **Action density.** Omni videos feel static when the prompt only describes poses. Every beat has a body movement (walk, lean, hop, point, grab, throw, stumble, spin, shrug, nod, stomp), a gesture or prop interaction and an expression change, and the movement starts in the first second of the beat. Never write a beat where the character only stands and blinks. A second character or an extra that reacts counts as movement. Verbs are in `references/prompt-templates.md` §11.

## Stage 1: Intake (always first)
If an audio file is already attached, skip to Stage 4. If a script was also given, use it for the timing.
Otherwise ask one AskUserQuestion (or plain text if that tool is missing): **"Where are you starting from?"**
- **Voiceover ready**: ask them to upload it, plus the script text if they have it (the script makes the timing exact). Go to Stage 4 when it arrives.
- **I have a script, need the voiceover**: tighten the script per Stage 3 if needed, give it back with recording tips, ask for the upload, then go to Stage 4.
- **Need video ideas and a script**: go to Stage 2.
Also ask, only if missing: the target length (default 20-30 s; 45-60 s is allowed) and the **script language** (default: the language the user writes in). The image and video prompts are always written in English; the script, any diegetic text and the final delivery notes follow the user's language.

## Stage 2: 10 video ideas
Give exactly 10 ideas in one reply, numbered, and ask the user to reply with a number (or "more"). Each idea gets:
- **Title** (5-8 words, curiosity-driven, e.g. "The Soldier Who Never Left").
- **Hook line**: the first spoken sentence, a paradox stated as fact ("A man sold the Eiffel Tower. Twice.").
- **The twist** in one line (the ironic payoff that ends the video).
- **Why it animates well**: the 2-3 big visual moments (a reveal, a stamp, a fall), each doable by one or two characters and one or two props.
- **True or legend**: say plainly whether it is documented history, a disputed account or folklore.

What makes an idea "perfect" for this format:
- One surprising story with a physical cause and effect you can show.
- A clear everyman character, stakes that escalate, and a twist in the last line.
- **Few places:** at most one location per 10 seconds of voice, and no crowds, so the Omni scenes stay simple.
- A setting that reads as simple 3D shapes plus cartoon cards (towns, bridges, ships, castles, deserts, labs, palaces).
- Mix the 10 across eras and themes: ancient, medieval, 1800s, modern, science, animals, inventions, disasters, weird laws, lucky accidents.
- For anything presented as true, verify the key facts with a web search before offering it. Don't present a viral legend as fact. If the user wants it anyway, frame it as "legend says".
- No real living people as the butt of a joke, nothing graphic and nothing political.

## Stage 3: Script (after they pick)
Write the narration only (no stage directions in the spoken text), sized by the rate in `references/pacing.md`: about 3.7 words/s in English (20 s ≈ 75 words, 30 s ≈ 110, 60 s ≈ 220) and about 3.2 words/s in Spanish (20 s ≈ 64, 30 s ≈ 96, 60 s ≈ 190). Write it in **location blocks**: each block of about 8-10 seconds happens in one place and one light. Formula:
1. **Hook** (sentence 1, no setup): the absurd fact.
2. **Setting** in 1-2 lines: when, where, who, a concrete detail.
3. **Escalation**, 2-4 beats, each bigger. Others doubt or mock. Use one exaggeration joke.
4. **Mystery or pivot**: "But when..." / "You see," introduces the real mechanism, often with an everyday analogy.
5. **Twist / payoff**: short, ironic, and the last words of the video.
Use plain spoken language, contractions, sentences around 8-15 words, and numbers written as words. Never describe what the viewer already sees.

Then reply with:
- The script in a copyable block, with the word count and estimated length.
- A one-paragraph visual plan (the locations and scenes you'll generate).
- Recording tips: one steady, warm narrator voice; ElevenLabs works well (a deep narrator voice, speed about 1.05-1.1, stability about 45-55 %). Mp3 or wav is fine. Leave natural pauses at sentence ends. Export without music.
- The ask: **"Upload the voiceover when it's ready and I'll write the image and video prompts for Flow."**
Keep the final script text. It drives the timing in Stage 4, so no speech recognition is needed. If they recorded a changed version, ask for the final text.

## Stage 4: Plan and prompts for Flow (after the voiceover is uploaded)
Do the planning without stopping. Ask only if the timing cannot be resolved. The deliveries are split into packages (4.0) because the user generates in Flow between them.

### 4.0 Choose the route (decide this, don't ask)
**Route A: reference images, then video prompts (default).** In Flow's image generator the user makes a style key, one image per character and one per location, then attaches them to each Omni generation with @ tags. Use it because:
- The look is a hybrid (flat dark-outlined cutout characters inside an inked 3D world). Text-only video prompts drift: everything turns 3D, or everything turns flat, or the outlines vanish.
- Characters recur across scenes and Omni merges or re-invents them without references.
- Image generations are cheap; a bad asset is caught before a video credit is spent.

**Route B: direct video prompts, no assets.** Use it only when the short is a single scene (10 s or less) with one character, or when the user asks to skip assets. Every prompt then carries the full inline text (template §9 in `references/prompt-templates.md`). Warn once that the look and the characters will drift more.

**References only:** Flow does not take a start frame together with references, so there are no start frames in this skill. The anchors against background and character drift are, in order: the location image framed like Beat 1, short prompts that name each reference where it acts, a small reference budget (2-3 images, no style key), and, as a fallback, the scene composite reference (4.3).

**Delivery packages:**
1. Package 1: the scene plan (4.2) + all asset prompts (4.3). Wait for the user to confirm the assets look right.
2. Package 2: the Scene 1 video prompt (4.4). Wait for the result and review it (4.6).
3. Package 3: the remaining scene prompts with the fixes learned, the music brief (4.7) and the assembly sheet (4.8). For shorts of 30 s or less the user may ask for all scene prompts at once; allow it.

### 4.1 Timing
Run `python3 scripts/timing.py voice.mp3 script.txt --out work`.
- It reads the voice duration, finds speech segments by silence detection, splits the script into phrases at punctuation and spreads them over the speech time in proportion to their syllables, snapping sentence ends to the real pauses. Accuracy is about ±0.3 s, which is enough because the final nudge happens in the editor.
- With no script, ask for the script. Claude cannot hear audio.
- Check `work/phrases.json`: pauses should fall at sentence ends. Total frames = round(duration × 30).
- If the tool cannot run (no ffmpeg, no file access), ask the user for the voice length and estimate the windows from word counts at the pacing rate.

### 4.2 Scene and shot plan (`work/PLAN.md` first, shown to the user)
Cut the voice timeline into **scene blocks**: a new block starts whenever the location or the light changes (rule 1), and no block is longer than 10 s (split a longer one at a sentence end). Inside a block, one beat per phrase (merge tiny phrases into the next beat), 4 beats by default (3 when the window is under about 8 s or one beat holds a big action), never 5.
Make one row per beat: scene, beat window (seconds), words, shot size (close-up, medium or insert only), location + light, characters/poses/expressions, key props, transition into the next beat, SFX cue, and the planned line for that beat.
- Beat 1 of every scene is the opening medium shot that matches its location image; in Scene 1 it is also the hook.
- Illustrate every sentence literally. Props carry the jokes, but at most 2 key props per beat.
- Light for beats: day for normal, golden for decline or drama, night-blue for explanation; the light is constant inside a scene.
- The twist line gets a low-hit SFX and the music stops there. The last shot's physical payoff lands on the final word.
- Respect the limits in 4.4. List every date, name and number and mark its source.
Show the plan and wait for approval only together with the asset prompts (Package 1).

### 4.3 World and cast (reference images)
Use the templates in `references/prompt-templates.md`. Generate in this order: **Style key → characters (style key attached) → locations (style key attached).** If a scene still drifts, add a **scene composite reference** (below).
- **Style key:** used only to make the other assets (it is not attached to video generations unless the look drifts); one full-frame vertical world image with one flat round-head cutout character in it, so the hybrid look is defined once.
- **Characters:** one front-view image per recurring character on a plain background. Use the character design in `references/prompt-templates.md` §1 (a perfectly round white head with a thick black outline, small dot eyes, expressive eyebrows, a small closed mouth line, a small rounded torso, very thin long black stick arms and legs). Decide the description once (head details, hair or headgear, clothing with exact colours, signature item, exclusions) and write it out in full in the image prompt; scene prompts only carry its identity tag. Give characters that share a scene different hair or headgear and torso colours.
- **Locations:** one full-frame vertical image per location **and per light** (the same place at dusk is a second location image). Decide the description once and write it out in full in the image prompt; the scene prompt only names the place and says the set is exactly as in the image. Frame the image as the **medium eye-level view Beat 1 opens on**, with the set uncluttered and the area where the characters will stand left open. Build from simple 3D shapes with painted textures; keep it uncluttered, because everything in the image must stay still for 10 s.
- **Scene composite reference (fallback only):** one image per scene showing the location with the scene's characters standing in their Beat 1 poses, made with the location and character images attached. Attach it to the generation **as an ordinary reference**, together with at most one character image, instead of the separate location image. It is never used as a start frame.
- Never write "diorama", "tabletop", "miniature set" or "model" for locations. These produce boxes on a desk. Write "full-frame, eye-level, fills the frame edge to edge, continues beyond it" plus "no table, no box, no frame edges, no workspace".
- Check every asset before moving on. Text inside generated images is usually garbled: remove it or use symbols.
- Save each asset in Flow with a simple hyphenated name and no spaces (`Cartoon-Style`, `Sentry`, `Pompeii-Gate`, `Pompeii-Gate-Dusk`).

### 4.4 Scene prompts
Write each scene with the short scene template in `references/prompt-templates.md` (§6). The block order is fixed: style-and-audio line, characters (identity tags), location, `Locked:` line, camera and text line, beats with transitions, hold line, closing "Silent clip." The prompt is **150-220 words** with 3 beats and up to 240 with 4 (rule 9). Non-negotiable parts:
- **Complete and short:** the prompt is ready to paste and contains no placeholders, but it never repeats what the images show. The user never has to paste anything from another message.
- **Attach:** the scene's characters and its location image, 2-3 references, not the style key. Tell the user to pick each @ asset from Flow's popup list so it is really linked, and to attach the references **to the generation itself**.
- **Reference tagging:** tag each asset in the header with @ and its name in parentheses, e.g. `@Sentry (Sentry)`, then use the tag again inside every beat where that asset acts.
- **Locations get descriptive names** in the body ("the city gate"), never their file names. File names leak onto the screen as text.
- **Inside each beat:** the shot size, the one visual action, the character's expression (eyes, eyebrows, closed-mouth shape) and `Sound:`. There is no `Narrator says:` line. Never write quoted speech anywhere, and never paste the planned narration into the prompt.
- **Between beats:** a named animated transition from §7 of the templates (the name alone is enough). Never a camera move.
- **The `Locked:` line** carries the background lock, the one-line description of each key prop, the outfit lock, the state locks and, with two or more named characters, who owns which features.
- **Limits per scene:** 4 beats by default (3 for short windows or a big action, never 5), at most 2 named characters acting plus up to 3 plain extras, one major event per beat. If a scene needs more, split it into two scenes. Overloaded scenes mix characters, skip actions and morph.
- New location or light = new generation. Use Flow's scene extension only when the shot continues in the same place and light.
- When revising, resend the whole prompt, never only the changed lines.

### 4.5 Motion (lively, but safe for Omni)
Omni Flash morphs and changes backgrounds when the **camera** does a lot, and the clip feels dead when the **characters** do little. So the camera stays simple and the characters do the moving.
- **Characters carry the action.** Every beat has a body movement, a gesture or prop interaction and an expression change (rule 10), written as setup → payoff. Characters may walk across the set, enter from the edge of the frame and step toward the camera, inside the area the location image shows. Verbs: `references/prompt-templates.md` §11.
- **Camera (zoom-in only):** a slow push-in during the beat, a quick punch-in (up to 15 %) on the reaction, a light sway (1-2 degrees), a small shake on impacts. Never pan, orbit, crane, pull back, roll or whip. The shot size changes between beats under an animated transition.
- **Faces are expressive:** thin eyebrows that move, eyelids that lift, dot pupils that look around and a closed mouth line that changes shape. Every beat names an expression and the expression changes at least once per scene (for example calm → alarmed → stubborn). The mouth never opens (audio rule). Never write the words listed under "Never write" in the templates (§1).
- **Actions:** anticipation → overshoot → settle; a stamp is a quick dip + puff + kick; laughs are an alternating tilt + bob (mouth closed).
- **Secondary motion:** up to 3 ambient things (cloth flaps, leaves, dust, drips, drifting clouds) plus a reacting extra. The set itself never moves.
- **Walks:** feet planted, a small bob; characters do not turn away from the camera.
- **Lens:** shallow depth of field on close-ups, sharp mediums.
- Arm poses, expressions and movement verbs come from the vocabulary in `references/prompt-templates.md` (§11).

### 4.6 Review each clip (before the next scene)
If the user uploads the clip, run `scripts/contact_sheet.sh <video>` and look at the grid. Check, in this order:
- **Background:** the same set from the first frame to the last (no new buildings, no sky or light change, no layout change).
- **Objects:** every key prop keeps its shape, size and colour (nothing morphs, merges or changes into something else).
- **Faces:** open, lively eyes and a clear expression that changes during the clip, not a tired or blank look.
- **References:** the characters match their images (outfit, headgear, colours, flat dark-outlined cutout look, not 3D) and the location matches its image.
- Characters are not cropped at the edges of the narrow vertical frame and are staged in depth.
- Mirrored or garbled text, and no reference or file names on screen.
- Object state: locks respected for the whole clip. Story: every beat's action happened.
- Motion: every beat shows a body movement and a reaction (not a character that only stands and blinks), the camera only zooms in, and the transitions actually happen.
- Audio: Claude can't hear audio, so ask the user to confirm **(a) no voice or speech of any kind, (b) no music of any kind**, and (c) the effects match the beats.
When something fails, find the cause in `references/failure-log.md` and use the **consistency ladder** there: simplify the prompt, use the scene composite reference, shrink the reference list, split the scene, and only then regenerate again. Carry every fix into all later scenes. Send the user a one-line shot summary with each review.

### 4.7 Sound
- **Omni's audio is untrusted.** Ask the user to listen to every clip. If any voice, narration, singing or music appears at any moment, that clip's audio is muted in the editor and its SFX come from a library or from Claude. If the clips' audio is clean, it may be used as the SFX stem. The safe default is to export `picture.mp4` with the clips' audio **muted** and build the SFX stem separately.
- **SFX stem:** from clean clips' audio, from a sound library, or ask Claude to synthesize a simple stem in the sandbox from the cue table of the plan. Typical cues: whooshes on transitions, thunk on stamps, rumble and crash on collapses, scrape on metal, ting on reveals, a low hit on the twist, creaks, snap, splash, leaves, water ambience.
- **Music is a separate stem.** Claude writes a short music brief (`references/prompt-templates.md` §8): a march-like or mood-matched instrumental loop (kick/snare, plucked bass, pad), instrumental only. The user makes it with a music tool or a library, or asks Claude to synthesize a plain loop with numpy. In the editor the music is cut at the twist line, then an optional low drone continues.
- **Mix with `scripts/mix.py`:** `python3 scripts/mix.py voice.mp3 --music music.wav --sfx sfx.wav --music-stop <twist time in s> --out mix.wav`. It sets music to exactly 50 % of the voice's gated RMS (−6 dB) and SFX to 50 % with peaks capped at 0.7× the voice peak, and prints the measured levels. Confirm music shows −6.0 dB vs voice and SFX is at or below that.
- Lock the picture timing before making the sound. Any timing change means re-exporting the picture and re-running mix.py.

### 4.8 Assembly and finish
Give the user an assembly sheet in their language: the clip order with the trim points (scene windows from the plan), a 0.2 s white flash on each time or place jump between scenes (added in the editor, never in the prompt), and the nudges (clip starts and ends so each action lands about 0.1 s before its word; speed change at most ±8 %). If a clip is longer than its window, trim the end: the last seconds of a clip are where drift appears. **Editor motion pass (adds energy the model cannot):** a punch-in (scale 100 → 115 %) on emphasised words and reaction beats, a slow push-in on any held frame, a small shake on impacts, a short whoosh on each transition. The user joins the clips in any editor and exports **`picture.mp4`**, muted, at the exact voice length, with no voice and no music added.
Then, with the user's `picture.mp4`, `voice.mp3`, the SFX stem and the music stem:
1. Run `mix.py` (4.7) to get `mix.wav`.
2. Run `bash scripts/finish.sh picture.mp4 mix.wav "Title"`. It applies one linear gain to about −14 LUFS plus a −1 dBFS peak limiter, scales and crops to 1080x1920 at 30 fps, encodes H.264 CRF 17 + AAC (the picture's own audio is ignored), runs freeze/black and loudness QA, and writes `qa_sheet.jpg`. Look at the sheet. Frozen spans of 0.4 s or more, or black frames, need a fix.
3. Deliver the MP4 with a few lines on what each shot shows. Offer captions, tweaks, or the next idea from the list.
If the user has no way to run the scripts (they only have Flow and an editor), give them the mixing levels directly: voice as the reference, music 6 dB below the voice, SFX 6 dB or more below the voice, nothing else processed.

## Flow gotchas (keep them if rewriting prompts)
- Attach every reference to the generation itself and pick it from the @ list; assets only uploaded to the project are not linked.
- Keep the prompt short (150-220 words, up to 240 with 4 beats) and name each reference in the beat where it acts: long prompts make Omni ignore the references. Attach only the scene's characters and its location, not the style key.
- Flow does not accept a start frame together with references: never plan or ask for one. The anchor is the location image framed like Beat 1 (and, as a fallback, the scene composite reference).
- One scene = one 10-second generation = one location = one light. Extension only within the same place and light.
- If Flow offers a shorter duration that covers a short scene window, use it; otherwise generate 10 s with a hold line and trim.
- Omni cannot take audio input: no voiceover track, no lip sync. Omni's own audio is untrusted.
- Frames are vertical 9:16: say so in every image and video prompt.
- Characters stay flat 2D: say it every time, or Omni drifts to 3D models.
- Omni often adds a narrator voice or scoring by default: the audio line goes at the start of every scene and "Silent clip." at the end.
- Revisions resend the whole prompt.
