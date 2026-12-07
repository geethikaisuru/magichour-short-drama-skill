# Continuity: every shot agrees with the film around it

A prompt can ask for continuity, but it cannot certify it. Models only see the prompt and its references, so nothing in the generation tells you that shot 4 contradicts shot 3. This file is the step that does.

## Why this exists

Picture a rough-cut short drama. A dog walks head-first into a mooring post in a point-of-view shot. The next shot, a wide from behind, shows the post beside his right cheek, as if it had hit his side. Two reviewers look at it and say "a viewer won't catch this". The fix plan then builds a new 5 s shot from the wide's last frame, with a prompt that says "his head right against the post", which the frame does not show.

The same film has a shot where he walks the wrong way down the quay, a post that moved from the kerb to the wall, a rigid lantern handle that became a rope, a coat that turns olive for one shot, a man who ends one shot flat on his back and opens the next sitting up, and a neighbour at 3, 30, 2 and 1.5 m in four shots. Almost every break gets found after the credits are spent, and several are seen and waved through.

The cause is always the same. Each shot is checked alone, against its own prompt, and nothing records what the shots around it need.

## When it runs

Before anything that will sit in a film.

- A new scene, shot or generation.
- A retake, an insert or an extension.
- A start frame, end frame or reference taken from the film.
- Any edit to a cut. That means a cut, trim, reorder, flip, speed change, regrade, crop or moved sound.
- A new or changed location plate, reverse angle or prop sheet.

And again after each result lands, because approval of an earlier version does not cover a new one. No change is too small. The post break sat on a single cut.

## The order

1. Look backward and forward.
2. Write the continuity sheet. Reason out every position, direction and placement.
3. Follow the change through the film and pick the fix.
4. Storyboard it, and wait for the user's yes.
5. Write the prompt from the sheet.
6. Check the prompt against the sheet and the start frame.
7. After the result, check it in the film and update the sheet.

## 1. Look backward and forward

Name the source first. That is the film file and its version, with frames given as film frame numbers (clip frames only beside them).

If a rendered film exists, make the sheets.

```
python scripts/film_sheets.py "<film>.mp4" --from <first frame> --to <last frame> --cuts <every shot's first frame, from the edit> --out "<output folder>"
```

It writes `strip.jpg` (one frame per shot), `joins.jpg` (the last frames of each shot beside the first frames of the next), a contact sheet per shot, and `shots.md`. It adds one whole shot on each side (`--context 1`). Pass `--cuts` from your edit whenever you have one, because a shot that starts on the last frame of the one before makes a cut no detector sees. The script needs Python with opencv-python and numpy.

No render yet, or no script access (for example in claude.ai)? Use the storyboard frames, plates and any exported stills the same way, and read each join by eye.

Read every sheet. At each join, go down the checklist at the end of this file.

Then search the rest of the film for anything that shares state with this part.

- The same place, from any angle, earlier or later.
- The same object, wherever it shows.
- The same character state, such as a bump, dirt, wet fur or glasses off.
- Lines and sounds that mention it, and the sound cues timed to it.
- Later beats that depend on it, such as who has seen what and who knows what.

Read the script, the story and the clip plan for what this part has to do.

A scene with nothing filmed yet starts from the script, the plates and any animatic, plus the shots already made on each side of it. Its sheet gains real frames as takes land.

## 2. The continuity sheet

One file per scene, kept up to date and never started fresh. In a chat without file access, post it as one block.

### Source

The film version, and the shot list with film frames.

### Map

- Directions in fixed words, the same in every shot. Use compass points or landmarks such as "up the quay", "the stove side", "the window side".
- Every fixed thing and its distance in metres. That covers walls, doors in order, posts, lamps, benches, the kerb and the road.
- The route, the way each person travels, and who walks on which side of whom.
- Each shot's camera, with where it stands, its height and which way it looks.
- A top-down drawing when the scene has two or more angles of one place. Show each fixed thing, each person as a dot with a facing arrow, and each shot's camera as a numbered wedge.

### Axis

The line the cameras keep to, and the side they stay on. A point-of-view shot sits on the line. A shot that crosses the line is named with its reason, and the crossing is shown or hidden on purpose, for example by passing behind a character's back.

### Shot table

One row per shot in film order, with one shot on each side of the scene.

| Column | What goes in it |
|---|---|
| Shot | number, film frames, length |
| Camera | where on the map, height, which way it looks, how close |
| Travel | which way each person moves, on the map and on screen |
| Positions | each person's spot on the map and in the frame (screen left, centre or right; near or far) |
| Facing | which way each person faces, on the map and to camera, and what they look at |
| Sides | each person's own left and right, such as who is on their left and which side a post is on |
| Contact | what touches what, by body part and side, such as "his forehead on the post's east face" |
| Props | who holds what, in which hand, its shape and state, such as "the rigid U handle in Edda's right hand" |
| Look | clothes and their colours, glasses, fur, dirt, wet |
| Place | ground, weather, mist, time of day, the side and colour of the light, which lamps and windows are lit |
| Sound | the lines and effects in this shot, with their frames |
| Start | the state at the first frame |
| End | the state at the last frame |

Write screen left and a character's own left as separate words, never one for the other. Name sides by the body ("the man stays on the woman's right after the stairs, whatever the camera angle").

### Events and what they force

For each physical event, write down how it works, and what every later shot has to show as a result. Note where bodies touch, what supports them, their weight and momentum, and which way force travels. A blow also needs its reaction.

- The event itself. Which way the body was moving, the point of contact, the reaction, and where everything ends.
- What follows. A dog who walks head-first into a post has the post straight ahead of his nose, with his body in line behind his head. From straight behind him the post lines up with his head, with its top showing above it, and it cannot stand beside one cheek or shoulder. A man who lands flat lies flat until a shot shows him sit up. An open door stays open, and a moved object stays where it was moved to.
- The event is either seen, or the shots on each side make it unmistakable. An impact that falls between two shots is where breaks hide.

### Story logic

Who knows what, who can see what, who is pretending, and what the audience must see for the beat to read. Suppose a keeper can see and hides it, while the dog cannot and hides it. Then every look, step and catch either keeps a secret or gives one away. Write those rules here and carry them into every prompt they touch.

### Breaks

Every mismatch, with its shot, its frames and what it should be. A break stays on the list until it is fixed or the user accepts it. An acceptance is written here with its date.

## 3. Follow the change through the film

For each break, and for each change the user asks for, list every shot it touches, backward and forward, and what each must now show. Keep going until a shot needs nothing.

- A changed end state changes the next shot's start.
- A person or object moved in one shot moves in every shot of that place.
- A changed event changes every later shot that shows its result, and every line and sound about it.
- A cut or a reorder makes new joins. Check both.
- A changed look (a coat, a wound, dirt) carries forward until the story changes it.

Then pick the fix that costs least and leaves no break. Cutting, trimming, reordering, regrading and moving sound are free. A start-frame edit costs roughly the price of one image, and a Kling 4.0 take at 720p costs 80 credits a second (check the app). A free fix that leaves a hole is no fix. For a layout problem, move the cameras, not the seats.

Before any frame from the film becomes a start frame, end frame or reference, check it against its row in the sheet. It carries every error it has into the new shot. A screenshot with the headphones missing makes every take lose the headphones. If the frame fails, fix the frame, pick another, or build a new one. Image edits cannot reliably move a character, so a position fix starts from a film frame that already has the position.

## 4. Storyboard, then the user's yes

- One panel per shot in film order, with one shot on each side of the change.
- Kept shots show their real frame. New or changed shots show a marked frame (the nearest film frame or plate, with positions and arrows drawn on it) or the top-down drawing with the camera. A paid storyboard grid needs its own yes.
- Under each panel, put the camera on the map, who is where, facing, contact, start and end.
- For a fix, two rows, "now" and "plan", with each break marked.
- Hand it over with the fix plan and every cost, then stop. The prompts come after the yes. Changing a storyboard frame is far cheaper than regenerating a finished clip.

## 5. Write the prompt from the sheet

- The LOCATION MAP and FIRST FRAME AND SPATIAL BLOCKING blocks (`references/video-prompt.md`, section 2) come from the sheet in its words. They give each person's spot in the frame, their facing, what each hand holds, and what is behind them.
- Give each position in world words and in screen words, such as "on the quay side, at Edda's right, screen right of her".
- Name each side by the body and each contact by part and side, such as "the post straight ahead of his nose, his forehead against it".
- When a start frame is attached, describe what it actually shows and check each sentence against the image. If the words and the frame disagree, the model gets two orders.
- When the clip continues another, write that clip's last frame in words first.
- The END STATE copies the next shot's start from the sheet, word for word. A held state is repeated in identical wording each time.
- Keep the fragile facts short, in the HOLD block. A bloated prompt loses its most important facts.

## 6. Check the prompt before anyone pays

- Read it against the sheet line by line. Check every position, side, facing, contact, prop, look and light.
- Blind read. Give a fresh reviewer (a new chat or a subagent) only the prompt and the start frame. Ask where everyone stands and faces, what touches what and which way they move, at the first and the last second. Compare the answer with the storyboard and fix every difference before the hand-over.

## 7. After the result

- Check the take against its rows in the sheet, with the frames of the shots on both sides. Cover positions, sides, facing, contact, props, look, light and sound.
- Cut it in, rerun `scripts/film_sheets.py` on the new film, and read both joins. Include enough footage before and after to judge speed and colour, because a standalone clip can hide a bad handoff.
- Blind viewer read. A fresh reviewer gets only the scene's frames, not the plan, and says what happened, where everyone is and what touched what. If it cannot tell the beat (for the post, "the dog walked into the post with his head"), the scene fails.
- Update the sheet to what is on screen now. The take's real end state is the next shot's start.

## No waivers

Every break goes to the user as a fault, with its frames, the fix and the cost. Nobody, reviewer or Claude, writes one off as minor, hidden by the cut, acceptable, or something a viewer will not notice. The camera does not hide an error. Only the user accepts a break, and the sheet records it with the date.

"Minor" is for grain, a soft focus or a one-frame flicker. Position, direction, side, facing, contact, props, look, light, sound sync and story logic are never minor.

These phrases all came back later as real breaks, so treat each one as a red flag. "A viewer will not catch this." "Most viewers will not notice it." "Minor, hidden by the cut." "Hard to see in a 12 s short." "Acceptable." "Cuts hide it."

## The checklist at every join

| Check | The break it would catch |
|---|---|
| Direction of travel is the same in every shot unless a shot shows the turn | One shot walks west along the quay and every other shot walks east |
| Sides, meaning who is on whose left and on which side of each fixed thing | The dog on two different sides of the post in shots that cut together |
| Fixed things stand in the same spot, count and order from every angle | A post mid-quay in the point of view and at the kerb in the wide. A reverse plate with a second green door and no bench |
| Contact, meaning the body part and side that touched | A head-on hit shown at his cheek in the next shot |
| Pose, where the end pose is the next start pose | Flat on his back, then sitting in a hug five frames later |
| Other people, with distance and side in every shot | A neighbour at 3, 30, 2 and 1.5 m |
| Props, with shape, hand and state | The rigid handle as a loop, then a cord, then 2 m of rope |
| Look, covering colours, glasses and fur | An olive coat in one shot, black lenses gone clear side-on |
| Place, covering ground, weather, mist, light and time of day | Dawn, gold, cool pink and blue dusk inside one minute, or slush then snow |
| Eye-lines and the axis, meaning who looks which way across the cut | A character mirror-flipped across a cut |
| Story logic, meaning who can see what and who is hiding it | A character who can secretly see never reads as steering round the post |
| Sound, with each line and effect on the right shot and the right mouth | A horn on the wrong shot, or a line over a hidden mouth |
| Start frame passes the sheet before it is used | A new shot planned on a wide's last frame, with the post at the dog's cheek |
| Prompt words match the start frame | "his head right against the post" written for a frame that does not show it |
