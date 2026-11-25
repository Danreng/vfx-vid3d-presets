# Pacing: length, scene blocks, beats and word budgets

The clips are silent of voices and music. The voiceover is recorded first and the picture is timed to it, so the voice decides every window below. Omni's own timing inside a clip is approximate, so the final alignment is done in the editor.

## Speaking rate and script size
| Language | Words per second | 20 s | 30 s | 45 s | 60 s |
|---|---|---|---|---|---|
| English | about 3.7 | 75 | 110 | 165 | 220 |
| Spanish | about 3.2 | 64 | 96 | 144 | 190 |

These are estimates for a brisk narrator with short pauses at sentence ends. After the voice is recorded, trust its measured length, not the estimate. Sentences of 8-15 words, numbers written as words.

## Scene blocks (one location + one light = one scene)
Each scene is one Omni generation of at most 10 seconds. **A new scene starts whenever the location or the light changes**, and a block longer than 10 s is split at a sentence end. So the scene count comes from the story's places, not from dividing the length by ten.

| Voice length | Typical scenes | Typical shape |
|---|---|---|
| up to 10 s | 1 | hook → twist, one place |
| 11-20 s | 2-3 | place A (hook, setting, escalation) → place B or the same place in another light (pivot) → twist |
| 21-30 s | 3-4 | one place per ~8-10 s |
| 31-45 s | 4-6 | as above, one extra escalation or reaction scene |
| 46-60 s | 5-8 | as above |

Write the script in location blocks (Stage 3) so each place has about 8-10 s of voice. More than one location per 10 s is a sign to simplify the story.

## Short windows
A block of less than about 4 s (a quick twist in a new place) is still its own scene. Ask for the shortest duration Flow offers that covers it, or generate 10 s with the **Hold** line and trim the clip at the window end. Plan it as a single beat. Prefer merging the short block into a neighbouring scene only when it shares the same location and light.

## Beats per scene
- **4 beats by default** in a 10-second scene: about 2-2.5 s each. Short cuts every couple of seconds are what keeps explainer shorts moving.
- 3 beats when the window is under about 8 s, or when one beat holds a big physical action (it needs at least 3 seconds).
- Never 5 or more beats in 10 seconds.
- One beat per phrase; split a long phrase (more than about 10 words) into two beats and merge a phrase shorter than about 1.5 s into the next beat.
- **Each beat is one two-stage action (setup → payoff)** with a visible reaction and an expression change, and it starts moving in the first second. Beats change under an animated transition (ink swipe, card slide, dark iris), never by a camera move.
- Beat boundaries are the sync points for the voice, so each beat's picture illustrates exactly one phrase or half-phrase.

## Shot sizes
Beat 1 of every scene is the opening medium shot (it matches the location image). Later beats vary among medium, close-up and insert on one prop. Typical order across a short: opening medium (hook) → closer medium two-shot → insert on the key prop → opening medium of the next scene → reaction close-up → medium payoff. Avoid repeating the same size in consecutive beats. No wide shots with tiny named characters, and no wide reveals of new areas.

## When to split a scene
Split into two scenes when any of these is true:
- the location or the light changes
- more than one major event in the scene
- more than 2 named characters acting
- a key prop has to change state more than once
- the phrases in the scene run over about 38 English words or 33 Spanish words

## Light by scene
Day for normal, golden for decline or drama, night-blue for explanation. The light is constant inside a scene; a different light is a different scene with its own location image. Time jumps between scenes get a 0.2 s white flash added in the editor.
