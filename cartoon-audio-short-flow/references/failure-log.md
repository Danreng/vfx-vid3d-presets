# Failure log

Three kinds of entries:
- **Inherited (I):** real failures from the earlier Google Flow / Gemini Omni skills (storybook, stickman, claymation). The cause and the fix do not depend on the visual style.
- **Reported (R):** failures the user saw testing this skill on Omni 1.1 Flash and 1.2 Flash. The failures are real; the causes listed are the most likely ones and have not been isolated one by one, so after each new test confirm or correct the cause and note which model showed it.
- **Preventive (P):** rules for this look, the vertical frame and silent clips, from known video-model behaviour and not yet from a failed generation of this skill. Confirm or delete after the first generations.

| # | Type | What went wrong | Likely cause | Rule that fixes it |
|---|---|---|---|---|
| 1 | I | Omni invented its own rooms and characters; nothing matched the saved assets | References were uploaded to the project but not attached to the generation | Attach every reference to the generation itself, and pick it from the @ list |
| 2 | I | Locations came out as little boxes on a desk | "Diorama" or "tabletop" in the style prompt | Full-frame, eye-level, edge to edge; no table, box or workspace; never say diorama, miniature or model set |
| 3 | I | A character looked like a famous figure | Famous colour-and-prop combination | Choose colours and shapes away from famous looks; add exclusions |
| 4 | I | The screen showed a file name instead of story text | Location file names in the prompt body | Descriptive names in the body; the text rule forbids reference and file names |
| 5 | I | On-screen text dropped words | Long text in one beat | Diegetic text is 1-3 words; prefer symbols |
| 6 | I | A key object was in the wrong state | No state lock | State locks: where the object stays, until when, and the end result |
| 7 | I | One character wore another's clothing; the wrong character did the action | Two similar figures plus too many events in 10 s | Character rule with exclusive features; only the named character touches the object; split overloaded scenes |
| 8 | I | Big actions were skipped | Too many big actions in one scene | One major event per beat; split into two scenes |
| 9 | I | Clips felt static | Calm shots with one idea | 4 beats, a few ambient motions, animated transitions between beats; see #31 for the action rules |
| 10 | I | A new scene tried to "continue" a different location | Scene extension used across a location change | New location = new generation; extend only within the same place and light |
| 11 | I | The upload was rejected: "can't use audio input for video generation" | Omni doesn't accept audio references | Never plan lip sync or an uploaded voice track with Omni |
| 12 | R | **Objects morph**: props change shape, merge with the character or turn into something else mid-clip | Too many props and events per clip; crowds and small far objects; camera moves that re-render the scene; objects with no fixed description | Consistency rules 3, 4 and 7: at most 2 key props per beat, no crowds, fixed one-line prop descriptions in the consistency lock, one action per beat, shot changes under animated transitions. Also trim the last seconds of the clip |
| 13 | R | **The background changes halfway through the clip** | Wide reveals, crane, pan or orbit moves that invent new space; a location or light change inside one clip; "constant camera motion" wording; ambient effects such as smoke or ash that repaint the sky | Consistency rules 1 and 2: one location + one light per scene, a location image per light, background lock, camera limited to one very slow push-in, no reveals, no time jumps inside a clip, ambient effects faint and named |
| 14 | R | **A narrator or voices appear** in a clip requested silent | Story-like prompts invite a narrator; characters with open mouths; crowds, shouts or roars in the sound cues; the audio rule buried in a long prompt | Rule 8: one audio line at the start and "Silent clip." at the end; closed mouth lines; no crowds; no vocal words in `Sound:` lines. Treat Omni's audio as untrusted: if a voice appears in a clip, mute it in the editor and use library or synthesized SFX |
| 15 | R | **Music or a musical sting appears** | Omni adds scoring to dramatic scenes by default | Same as #14; the audio line names "no voices or music"; the music is a separate stem added later |
| 16 | R | **References are not respected**: characters or locations do not look like the attached images | Too many references (style key + characters + locations); the text description disagreeing with the image; characters small or far in wide shots; the hybrid 2D-in-3D style fighting the references; the style key attached on top of an already styled location | Rules 5, 6 and 9: short scene prompts (150-220 words) that name each reference in the beat where it acts, identity tags that match the image prompts, 2-3 attachments (characters + location, no style key), characters at least a third of the frame height, location image framed like Beat 1. See the ladder below |
| 30 | R | **Omni ignores the references** and invents its own look, often with long prompts | The user's hypothesis, plausible but not isolated: long prompts dilute the model's attention to the attached images; the references are not named where the action happens; too many attachments (the style key on top of character and location images); the prompt re-describes what the images already show and sometimes contradicts them | Rules 6 and 9: 150-220 words, only the action, expression, locks and sound; `@Name` inside every beat; at most 2 characters + 1 location attached, no style key; identity tags limited to features present in the image prompt; ladder steps 2 and 5. Record which model (1.1 or 1.2 Flash) and how long the prompt was each time it happens |
| 17 | P | Characters render as 3D models or as realistic people | The 2D-in-3D hybrid is not stated strongly enough | Cards look words + "Characters stay flat 2D at all times" in every scene; regenerate assets if they are shaded |
| 18 | P | Characters lose the thick black outline, or the environment gets outlines too | Look words dropped or shortened | Keep the look phrase in every prompt: thick black outlines on the characters only, an unoutlined painted 3D environment |
| 19 | P | Characters turn to side profile and look like 3D heads | Camera orbits or characters walk away from the camera | No orbits; characters always face the camera; "never rotate into side profile" |
| 20 | P | Characters cropped or lost at the edges of the vertical frame | Side-by-side staging in a narrow frame | Keep characters inside the centre 60 %, stage in depth |
| 21 | P | Diegetic text mirrored or garbled | Curved or long text | 1-3 words, flat surface, "large and not mirrored"; or no text at all |
| 22 | P | Narration doesn't match the picture once the voice is laid over | Beat windows ignored or too many ideas per beat | Beat windows from `timing.py`; one beat per phrase; nudge in the editor, speed change at most ±8 % |
| 23 | P | A beat's action lands late or early against its word | Omni's internal beat timing is approximate | Plan beats from the voice windows; trim and nudge clip starts so the action lands about 0.1 s before the word |
| 24 | P | The twist beat is graphic or in poor taste | Literal depiction of a death or disaster | Show the consequence through objects, light and empty places (a helmet in the ash); no bodies, no gore |
| 25 | P | The clip's fps or size differs from 1080x1920 at 30 fps | Flow's export format | `finish.sh` scales, crops and converts; export from Flow at the highest quality |
| 26 | P | The held last seconds of a short-window clip drift or morph | The Hold line asks Omni to keep generating after the action is done | Use a shorter Flow duration when offered; otherwise one ambient motion in the Hold line and trim the clip at the window end |
| 27 | P | The set at second 0 looks different from the location image, or the first beat is a close-up with a re-invented background | No start frame is available, and Beat 1 was framed differently from the location image | Beat 1 of every scene is the opening medium shot matching the location image; the Location line ends with "The scene opens on this exact view." |
| 28 | P | Characters come out with egg-shaped or oval heads, big mouths, ears or noses, or like generic bean characters | The head shape was not stated as a circle, or the design was not stated in full | Use the character design in templates §1: a perfectly round white head (a circle) with a thick black outline, small dot eyes, a small closed mouth line, a small rounded torso, very thin long black stick limbs; add "the head is a perfect circle" and "no ears, no open mouth" if it drifts |
| 29 | P | Faces look tired, sleepy or bored, and every beat has the same blank look | Half-closed or heavy-lidded eyes or "deadpan" in the design; no expression named in the beats | Eyes open and alert by default, expressive eyebrows and eyelids that lift; every beat names an expression (eyebrows, eyelids, pupils, closed-mouth shape) and it changes at least once per scene; never write sleepy, tired, deadpan, bored, half-closed or heavy-lidded; the mouth stays closed, so emotion comes from eyebrows, eyelids, mouth line and posture |
| 31 | R | **The videos have little movement or action**: characters stand and blink, the clip feels static | Prompts that describe poses and not movements; camera locked to a very slow push-in; 3 beats with one small action each; "hold" frames | Rules 2, 4 and 10: 4 beats of two-stage actions (setup → payoff) with a reaction, a body movement and a gesture or prop interaction in every beat, movement from the first second, characters crossing the set, a quick punch-in and a small shake allowed, a punch-in and shake pass in the editor. Keep the camera zoom-in only: pans, cranes and pull-backs bring back the background changes (#13) |

## Consistency ladder (when a clip drifts or ignores the references)
Work down one step at a time, regenerate after each, and carry what works into every later scene:
1. **Simplify the scene:** remove one beat, one prop, one extra or one ambient motion.
2. **Shorten the prompt:** cut it to 150 words or fewer (ambient motions, then adjectives, then extras). Delete anything the images already show.
3. **Name the references where they act:** put `@Name` in every beat and keep the header lines to one line each.
4. **Check the descriptions:** the identity tags must contain only features that appear in the image prompts, and the reference images must show nothing the prompt contradicts.
5. **Shrink the references:** attach only the character in the beat and the location, never the style key. Try with a single character.
6. **Check the opening view:** the location image must be framed like Beat 1, and Beat 1 must be the opening medium shot that says "the scene opens on this view". If it still drifts, use the **scene composite reference** (location + character in their Beat 1 pose) as an ordinary reference. Start frames are not available together with references and are never used.
7. **If the look drifts instead** (3D characters, lost outlines), attach the style key back and lengthen the look phrase by one clause.
8. **Word the failing rule positively** ("the background stays exactly as in the image") and put it first in the `Locked:` line.
9. **Split the scene** into two shorter scenes with fewer beats each.
10. **Take more than one take** if Flow gives variations, and pick the one that matches the references.
11. **Repair in the editor:** trim the drifting seconds, mute stray audio, and use library SFX.

## Diagnosing a bad clip
1. Background or light changed → #13, #27, #2, #10, #26.
2. A prop or character changed shape → #12, #7, #26.
3. Does not match or ignores the references → #30, #16, #1, #17, #18, #28, #3.
3b. Faces look tired or blank → #29.
4. Voice or music present → #14, #15.
5. Wrong text → #4, #5, #21.
6. Wrong object state or wrong actor → #6, #7.
7. Missing actions → #8.
8. Feels static → #31, #9.
9. Cropped characters → #20.
10. Voice doesn't fit the picture → #22, #23.
Fix the prompt, regenerate, and carry the fix into all later scenes.
