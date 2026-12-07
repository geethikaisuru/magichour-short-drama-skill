---
name: ai-short-drama-prompt-writer
description: >-
  Plan, write, check and fix AI video and image prompts for AI short dramas made on Magic Hour (magichour.ai),
  keeping every shot consistent with the film around it. Starts each scene with an asset list (character
  sheets, outfits, locations and their reverse angles, props, blocking maps), hands over the exact prompt for
  each missing asset, then writes the final Kling 4.0 video prompt in block form (ELEMENTS, STYLE, LIGHTING,
  CAMERA with cut seconds, ACTION TIMING with END STATE, AUDIO, HOLD). Writes a continuity sheet and storyboard
  for approval before any new shot or change. Use it for any video or image prompt for a short drama or micro
  drama, a scene turned into prompts, a character sheet, location, prop or map, start frames, cost estimates, a
  clip that came out wrong, or a shot to add, retake, cut or reorder, even if "prompt" is never said. Not for
  spoken scripts, titles, thumbnails or descriptions. It never generates anything itself.
---

# AI short drama prompt writer for Magic Hour

This skill turns a story into prompts that keep faces, places and props the same from shot to shot. It works in a fixed order. Build the assets first, plan the film's geography second, write the video prompt last, check it, then review what came back.

Magic Hour specifics (model names, credit rates, prompt length limits, how saved references work) live in `references/models.md`. Prices change, so read the price on the Generate button before any paid run.

## Rules that never bend

1. This skill never generates anything, image or video. The user makes every asset and runs every generation. Claude only plans, writes, checks and reviews.
2. Assets first. No final video prompt until every asset that generation needs exists, is approved, and is saved in Magic Hour under the exact @name listed in the asset registry (a file called `assets.md` in the user's project, or another file they choose). If one is missing or weak, hand over the "Make these first" list (Step 4) and stop.
3. Every paid generation is the user's call. Remind them to run one at a time, to look at the result before the next one, and to read the credit price on the button first.
4. Keep the story as given. Never pad a prompt with invented speech, people, objects, camera moves or places, because a silent reaction can carry a beat. Dialogue is fixed, so don't add, drop or reorder any word.
5. Continuity before any change. Before a new shot, retake, insert, start frame, reference taken from the film, or edit to a cut (cut, trim, reorder, flip, speed, regrade, moved sound), look backward and forward through the film, update the scene's continuity sheet and get the user's yes on the storyboard (Step 3). Every continuity break goes to the user as a fault, with its frames, the fix and the cost. Never wave one through as minor or hidden by the cut. Only the user can accept a break.

## Step 1. Read the scene as a director

Find the dramatic shape. Where does the scene turn, land and breathe? Take the beats, lines, layout and camera from the script, shot list or animatic when they exist. Read the film around the scene as well: the shots before and after it, and every other shot of the same place, object or character state.

When the idea is vague, settle the open points by asking before you write, since the model will invent answers of its own, rarely the intended ones. Gaps to close are blocking, angle, light, timing, character behaviour, what is in the first frame and how the shot ends. Ask only what would change the scene, and write small guesses down as assumptions.

## Step 2. Divide the story into generations

Decide how much action fits in one generation and how each shot leads into the next. For every generation write down:

- its length, its shots, and the second each cut lands on;
- for each shot, where the camera stands on the set, which way it looks, and what is behind the subject from there;
- each shot's start state, action and END STATE, with the end state carried into the next shot.

Kling 4.0 holds about 10 s of a dense dialogue scene or up to 25 s of action inside its 10,000 characters (see `references/models.md`). Split longer scenes at a cut. The next part opens in the middle of the situation.

These rows start the scene's continuity sheet in Step 3.

## Step 3. Continuity, then storyboard

Image and video models only know what is in the prompt and its references. They do not remember the film. So the check that shots agree with each other has to be done by hand, before anyone pays. `references/continuity.md` has the full method, the sheet's columns and the checklist for every join. Run it for every new scene, shot, retake, frame taken from the film and edit to a cut.

1. Look backward and forward. If a rendered film exists, run `scripts/film_sheets.py` on the part being changed, with a whole shot on each side, and read every join. Then find every other shot that shares a place, object, character state, line or sound with it.
2. Write or update the continuity sheet for the scene. It holds the map with every fixed thing and each shot's camera, then one row per shot covering camera, travel, positions, facing, each character's own left and right, contact by body part and side, props, look, place and light, sound, start and end. Write out what each physical event forces in later shots, and the story logic (who can see what, who is hiding what).
3. Follow the change through the film, every shot it touches, backward and forward, until one needs nothing. Pick the cheapest fix that leaves no break. Check any frame against its row before it becomes a start frame or reference.
4. Storyboard it. One panel per shot, with "now" and "plan" rows for a fix, and the camera, positions, facing and contact under each panel. Hand it to the user with the fix plan and the costs, and stop until they say yes.

A new scene with nothing filmed yet gets its sheet from the script, the plates and any animatic, and its storyboard from those.

## Step 4. The asset list, the gate

Turn the story into a short list of the characters, outfits, locations and props the scene needs. Build each one as a saved reference before writing any scene prompt.

Go through every generation from Step 2 and list what it needs, using the rules in `references/assets.md`.

- Every person, animal and group needs a character sheet (`@char_<name>`), and a second sheet for every other look.
- Every outfit that changes or must be swapped needs an outfit flat-lay (`@outfit_<name>`).
- Every place needs a location plate (`@loc_<place>`), plus a second image of any side a camera looks at that the plate does not show (a reverse angle, the other end of a room).
- Every prop that is handled, repeated, changes state or carries words needs a prop sheet (`@prop_<thing>`), one per state.
- Three or more people seated together, or an overhead shot, need a blocking map (`@map_<scene>`).

Check each one against the registry. It is either approved, saved but weak (say why), or missing. Look at the image itself when you can. A saved reference with a scene behind it, or a smile baked into the face, comes through in every take.

If anything is missing or weak, hand over "Make these first" in this form, one entry per asset, in this order: characters, outfits, locations, extra location views, props, maps.

```
<n>. @<name> (<Magic Hour reference type>): <what it is>
For: <which generations and shots use it>
Why: <missing, or what is wrong with the current one>
Make it in: <tool and model>, <aspect ratio>, <size>, <how many options>. Attach: <@names, with what each is for>
Cost: <credits for one option> (<credits for all the options>)
Prompt:
<the full prompt in a code block, from references/asset-prompts.md>
Approve it when: <the checks from references/assets.md for this kind of asset>
Save as: @<name>, type <Character | Object | Location>
```

End with "When these are saved under these names, tell me and I'll write the final video prompts." Offer to save the list in a file in the user's project so they can copy the prompts. Then stop. Do not write the video prompt yet.

## Step 5. Approve and save

The user makes the assets. A dependable routine is to generate a few options, choose one with a reason, and repair any flaw with a narrow edit such as a clothes-only change. One flaw never justifies rebuilding an approved asset. Before paying for video, compare face and body proportions with the original.

When the user says an asset is done, look at it (ask for the file if you can't see it) against the checks in `references/assets.md`. Then record it in the registry with its @name, type, what it defines, the file, the prompt, and the status "approved".

## Step 6. Write the final video prompt

Use `references/video-prompt.md`. The structure, in order:

- ELEMENTS, one role line per asset. Each line says what the asset defines and what it does not pass on. Every location also says it is not a keyframe, because camera angles come from the prompt.
- STYLE, LIGHTING, COLOR.
- A CAMERA line with the length, the shot count and every cut second.
- PHYSICS and RULES.
- CHARACTERS and ACTING TASKS (`references/acting.md`).
- ACTION TIMING. Stage headings start with the timestamps, beats carry their own seconds, and every stage ends with an END STATE.
- AUDIO, with tagged sound and dialogue windows.
- HOLD FOR THE FULL TIMELINE.

When two or more people share a place, add a LOCATION MAP (compass sides and metres, "as in @loc_x") and a FIRST FRAME block with frame positions. Take both from the continuity sheet, in its words. Give positions in world words and screen words, name every side by the body ("his right cheek") and every contact by part and side, and copy the END STATE from the next shot's start. When a start frame is attached, describe what it actually shows, checked sentence by sentence against the image.

Each generation is a blank slate. No scene numbers, no "as before", and no asset that is not in frame.

## Step 7. Check

Save the prompt to a file and run the checker from the skill folder.

```
python -I scripts/check_prompt.py <prompt file> --model kling-4.0 --seconds 10 --registry assets.md
```

It checks every @name against the registry (the gate), that each reference has a role line and each location says it is not a keyframe, the stage timing (from 0, back to back, ending at the clip length, matching the CAMERA line's cut seconds), an END STATE per stage, dialogue that fits its window, the audio and hold blocks, a LOCATION MAP and FIRST FRAME when two or more characters share the frame, the model's limits, and the cost. Fix every error. Fix each warning or say in the handover why it stays. If the user has no registry file yet, `--no-registry` skips the gate, but say so.

Next, imagine watching the result. Nothing should be ambiguous, frame one should hold something, and the subject's position, gaze and light source should all be clear.

Then run the continuity read (`references/continuity.md`, section 6). Read the prompt against the sheet row by row, and run a blind read. A fresh reviewer (a new chat or a subagent) gets only the prompt and the start frame and says where everyone stands and faces, what touches what and which way they move, at the first and the last second. Fix every difference from the storyboard.

## Step 8. Hand it over

1. The full prompt in one code block. Never a diff or "same as before".
2. Settings on one line (tool, model, length, resolution, aspect ratio, sound).
3. The @names to attach, in the order they appear in ELEMENTS. Each must show as a chip in the app, not plain text.
4. The cost for one take, with a reminder to confirm it on the button.
5. What to check when it comes back, most likely failure first. That means where each person stands and on which side, the contact, the pose, the props, any text, the place against the location plate, and the joins with the shots on both sides.
6. Assumptions.

## Step 9. After the result

Judge the clip against the brief. Look at identity, clothing, lettering, anatomy, contact between objects, who stands where, order of actions and whether the feeling comes through. Log each problem with the seconds it occupies.

Then check it in the film (`references/continuity.md`, section 7). Compare the take against its rows in the continuity sheet, with the frames of the shots on both sides. Cut it in, rerun `scripts/film_sheets.py` and read both joins. Run a blind viewer read of the scene and update the sheet to what is on screen. An earlier approval does not cover a new version. No continuity break is ever minor (rule 5).

Fix in this order (`references/fixes.md`).

1. A wrong image. Fix the reference first. Rewriting the prompt around a bad reference wastes credits.
2. A missing start state. Open with a static wide shot that shows the pose.
3. A position words cannot carry. Use a blocking map, a marked frame or a filmed clip.
4. One prompt change, with everything that worked kept word for word. Decide what to change before the next try, because every generation costs credits.

Because the planned shots are identical across takes, you can splice the best passages together. A fault that returns three times calls for a new structure, so simplify, split the shot, begin inside the needed state, or add a reference.

Every retake goes through Step 3 again, covering the shots on both sides and every shot the fix touches.

## Files

- `references/continuity.md` covers the continuity step. It explains looking backward and forward, the continuity sheet, following a change through the film, the storyboard, writing and checking positions, no waivers, and the checklist for every join.
- `references/assets.md` is the asset gate. It covers what needs an asset, naming, the registry format, extra views of a place, attaching, and approval checks.
- `references/asset-prompts.md` has the prompt templates for character sheets, second looks, outfits, groups, animals, locations, reverse angles and edits, props and states, text, maps, placement edits, storyboards and creatures.
- `references/video-prompt.md` has the video prompt blocks, timing, optics, rules, dialogue, transitions and the checklist.
- `references/acting.md` covers the ACTING TASK method.
- `references/models.md` lists Magic Hour models, rates, limits and how saved references work.
- `references/fixes.md` has the failure-to-fix tables.
- `references/examples.md` has a full worked example (a lighthouse keeper and a stray dog) that every file draws on.
- `scripts/check_prompt.py` is the checker.
- `scripts/film_sheets.py` makes the strip, the joins and a contact sheet per shot for any part of a rendered film, with film frame numbers. It needs Python with OpenCV and NumPy installed.
