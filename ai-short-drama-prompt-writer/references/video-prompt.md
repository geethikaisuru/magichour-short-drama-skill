# The video prompt

Prompts here target Kling 4.0 on Magic Hour. Refer to an attached image by its `@name` (it shows as a chip in the prompt box). Keep the whole prompt under the model's character cap (see `references/models.md`). A complete filled-in prompt sits in `references/examples.md`.

Sections: 1 multi-shot form, 2 geography blocks, 3 single take, 4 writing habits, 5 timing, 6 optics, 7 video input, 8 pattern book, 9 checklist.

## 1. Multi-shot form

Skip any block the scene has no use for. Keep the block labels exactly, since the checker searches for them.

```
ELEMENTS
@<char_name> = <Name>. Defines face, hair, build <and wardrobe> only. The sheet's backdrop, layout and pose do not carry over.
@<outfit> = <Name>'s <outfit>. Defines what <Name> wears during <t-t>s, identical in every frame of those shots.
@<loc_place> = <Place>. Defines <layout, fixed objects, ground, materials, light, palette> only. NOT a keyframe: the camera angles for <t-t>s come from this prompt.
@<loc_place_side> = The <other end> of the same <place>. Defines <what stands there>, visible only during <t-t>s. Matches @<loc_place> in night, light and grade. Its own camera angle and framing do not carry over.
@<prop_thing> = <Thing>. Defines <shape, material, mechanism> only. <Who holds it and when.>
REFERENCE PRIORITY   (only if two references overlap: which wins, where in frame, and for which seconds)

STYLE: <genre, realism>, <film texture>, <lens character>. No lens flares.
LIGHTING: <each source with direction, colour and entry point>.
COLOR: matches @<loc_place>, <saturation>, highlights <#hex>, midtones <#hex>, shadows <#hex>.
CAMERA: <N> seconds, <N> shots. Hard cuts at <t>s and <t>s. Real time throughout, no speed changes.

PHYSICS
- <subject>: <mass, contact, cause and effect, numbers>.

RULES
1. <something the model tends to break>   (about 10 at most)

CHARACTERS
<Name>: <state per time range>.
<Name> (described here, no reference): <one-off background person only>.

ACTING TASKS
<t-t>s, SCENE DIRECTION (shared, unspoken): <one line>.
<NAME>, MOTIVE: <>. GOAL: <>. OBSTACLE: <>. TACTIC: <verbs aimed at the partner, eye-work included>.
(Safety: eyes stay busy with the task, no fixed glassy stare, ordinary blinking.)

ACTION TIMING
<t0-t1>s, SHOT 1: <SIZE AND ANGLE, camera position on the set, height, move, lens>:
<t-t>s: <beat>.
<t-t>s: <beat>.
END STATE: <who is where, what changed, what stayed>. Hard cut.
<t1-t2>s, SHOT 2: <...>:
<t-t>s: <beat>.
<t-t>s: <speaker, language, delivery>: "<line>".
END STATE: <...>. Hard cut.

AUDIO: location sound only, nothing added in post.
[Sound design] <t-t>s: <ambience>.
[SFX] <t>s: <sound>. <t-t>s: <sound>.
[Dialogue] <t-t>s: <speaker, language, delivery>: "<line>"
No music, narration or extra effects. No subtitles.

HOLD FOR THE FULL TIMELINE
<Name> matches @<char_name> in every shot <, wearing @<outfit>>.
<Place> from @<loc_place> during <t-t>s <, far end from @<loc_place_side> during <t-t>s>. <Props> stay put across cuts.
<3 to 6 lines covering identity, place by time range, prop state, no music, no subtitles.>
```

How to use the form.

- Each reference line states what the image supplies and what it does not. A location also says "NOT a keyframe", except when its camera is deliberately reused for one shot. In that case name the shot and the seconds, and say the other shots take framing from the prompt.
- The CAMERA line lists total length, shot count and every cut second. Stage headings begin at 0, touch end to start, and finish at the clip length.
- A stage heading opens with its timestamps, then the shot number, then size and angle. Every beat inside carries its own seconds, and speech gets a separate line with its own window.
- Close each stage with END STATE. Any frame you leave undescribed gets filled in by the model.
- A sentence begun before a hard cut continues after it, because the cut swaps only the picture. If an action should not carry across, say it is skipped.
- Put each fragile fact in RULES or HOLD once. Five repeats across a 30 s prompt weaken all of them.
- Write headings as `0-4s, SHOT 1: WIDE ...:` because the checker parses that shape.

## 2. People sharing a place

Insert two blocks after ELEMENTS to fix everyone's position before the action begins.

```
LOCATION MAP (compass as in @<loc_place>)
<Side>: <what stands there>. <Each fixed object, with metres from a single anchor.> <Each person: spot, facing, what is behind them.> Every camera stays on the <side> of the <A> to <B> line, so <A> and its neighbours read screen-left, <B> and its neighbours read screen-right.

FIRST FRAME AND SPATIAL BLOCKING
Frame one is the <shot>. <A> at x <%> y <%>, <pose, objects in hands>. <B> at x <%>, <pose>. <Background.> <Exact head count, nobody else present.>
```

A good map anchors every distance to one point, for instance a mark 4 m from a chair and a camera 5 m from the mark at 1.4 m height. Frame one then fixes people as percentages of the frame, and the model always knows where each camera points.

Copy both blocks from the scene's continuity sheet, in its words, naming sides by body part and contacts by part and side. If a start frame is attached, describe only what it truly shows (`references/continuity.md`, section 5).

## 3. A single take or one locked shot

```
SCENE CONTEXT
ACTIVE REFERENCES
LOCATION MAP
FIRST FRAME / BLOCKING
FORMAT MODE        "one continuous shot, no cuts."
OPTICS
CAMERA
ACTION
PERFORMANCE
PHYSICS
LIGHTING
AUDIO
STYLE
OUTPUT SETTINGS
POSITIVE LOCKS
```

Use only what the shot needs, and pass `--single` to the checker. For a long take with a camera move, state three things plainly. Give a distant figure's size as a fraction of frame height. Say whether the camera turns on the spot or travels. Say if a light must stay constant instead of fading up.

## 4. Writing habits

### Describe what the lens sees

The model answers to observable facts. Convert each mood word.

| Vague | Concrete |
|---|---|
| a tense moment | he stops mid-step, one fist closing slowly, side light leaving half his face dark |
| epic fast car shot | low camera beside a car sliding through a wet bend, headlights on, spray behind the wheels, shaking frame |
| more natural motion | the dog's whole body ripples as he shakes off the rain, the twist rolling from neck to tail |
| she is sad | her gaze falls to the table and her jaw sets, and she swallows before she speaks |
| he is furious | white knuckles round the glass, shorter breaths, eyes locked on hers |

Plain commands beat long descriptions. Default to restraint, because a whisper usually plays better than a shout. Before you hand a prompt over, picture watching it. Check that nothing is ambiguous, frame one has content, the subject's position and gaze are clear, and the light has a source.

### Image and text share the work

The image carries identity and appearance. The text carries events and the details that must not drift.

- Keep character text brief, since long descriptions fight the image.
- Spell out small critical details such as lettering, logos and colours, because the model sometimes drops what the image already shows.
- A role line covers age, role, build, present state, distinctive features and anything the action needs, plus the voice if the character speaks.
- Kling 4.0 has no voice lock in the sheet, so describe the voice in every prompt where that person talks.
- Name a reference only in shots where the thing is present. Otherwise the model squeezes it into frame.

### Every generation starts blank

Earlier shots are invisible to the model. Leave out scene numbers, script headings, recaps, unused references, "as above" and people or props the shot does not use.

### Put style where it works

Open with content, not a pile of style words. Each aspect goes into the block it affects, tuned to this scene.

| Aspect | Block | Content |
|---|---|---|
| Light | LIGHTING | source, direction, exposure, key and fill, haze |
| Colour grade | COLOR, or inside the place and light lines | palette tied to a material, a light and a job |
| Lens | OPTICS | field of view, lens character, motion blur |
| Camera tone | CAMERA | latitude and highlight roll-off as a look, with no model names |
| Skin and realism | PERFORMANCE or ACTION | pores, flush, living eyes, visible breath |
| Acting | PERFORMANCE or ACTING TASKS | pauses, exact eye-lines, restraint |
| Physical behaviour | PHYSICS | gravity, inertia, mass, contact shadows, fluids |
| Composition | FIRST FRAME | the framing idea for this scene, everyone already moving |
| Continuity | HOLD or POSITIVE LOCKS | same cast, props and place across cuts |
| Costume | WARDROBE | material and condition |
| Format, grain, speed | STYLE and OUTPUT SETTINGS at the end | photoreal, grain, speed per segment |

Block order runs context, references, space and timing, action and physics, in-place style, technical suffix, locks. A lock is a brief fixer beside the thing it protects, such as "the lantern burns in every shot". Be dense where control matters and light elsewhere.

### Habits that pay

- Say what should happen. Write "stays upright, feet planted", not "doesn't fall". A short negative tail at the end ("no music", "no subtitles") is fine. Never name an unwanted object in the body.
- Give speed in km/h, fog in percent, haze in metres, and size by comparison with a person.
- Left and right follow the camera unless a body part is named, as in "his left hand".
- Describe environment physically, such as rain running through hair or wind lifting cloth.
- Show emotion through muscles and tasks, never labels.
- Write the prompt in English. Speech in another language goes in quotes as spoken, with the language named.
- Leave out director names, famous-film references and gear names.

## 5. Cuts and timing

A Kling 4.0 generation can run to 30 s. A complete arc, a beat-cut run or one unbroken take can all fit. Two minutes of film needs four or more generations. When timing matters, give the total length and land every cut on a named second.

Choose the control level.

- One take, written as "one continuous shot, no cuts."
- Cuts without clock times, labelled `CUT 1`, `CUT 2`, `CUT 3`.
- Timed multishot, with a hard cut at each stated second.
- Loose b-roll, with cuts left to the model.

Whenever you set cuts, add a line forbidding extra ones. Fades only on request. The vocabulary is `HARD CUT`, `SMASH CUT`, `MATCH CUT`, `INSERT CUT`, `REVERSE CUT` and `WHIP CUT`. Across cuts inside the clip, nothing about cast, geometry, screen direction, gaze, light, costume or props may change.

### Timed stages

- A heading looks like `0-2.2s, SHOT 1: HIGH WIDE FROM THE DOORWAY, 63° FOV:`. Times let the model locate a moment, and shot numbers let you refer to it.
- Inside rules, character notes and acting tasks, cite moments by time only.
- Stages neither overlap nor leave gaps, and the last one ends at the clip length.
- Each stage ends with END STATE, the frame as it stands on its last second.
- Describe the chain of causes, not the outcome. Say "he squeezes paste on the towel, scrubs it, drops it in the washer, presses START, and the door opens on a white towel" instead of "the towel comes out white".
- When a storyboard is locked, copy its angles, framing and order into the headings. The storyboard sets the shots, and the prompt sets timing and action.
- List references in ELEMENTS, each with what it supplies. A precise reference needs only its binding line, and the body adds what no image can show, such as how a cap opens.
- If two references overlap, add REFERENCE PRIORITY.
- Two states of one object (before and after) are two references, swapped at an exact moment, always on a cut.
- Spell out mechanisms. "She flips the hinged cap with her thumb and it stays attached" beats "she opens the tube".
- HOLD FOR THE FULL TIMELINE closes the prompt with 3 to 6 lines that repeat the key invariants.
- One wrong detail in a good take can be fixed in a still, attached as an extra reference, and tied to the seconds it covers.
- Change one thing per attempt and keep the rest as it was.

### Directing

- Blocking says where each person stands, sits and moves, what hands do and what lies between people. "She sits opposite him in the booth, knees touching" beats "they talk".
- Pace follows the drama. A confession needs air and silence, action needs short cuts, and a reveal rests on one held close-up.
- For thinking, reacting or discovering, add an ACTING TASK block before the timeline (`references/acting.md`).
- Carry state forward, such as wet or dry, hurt or fine, one time of day per place, and record it in END STATE.
- Camera wording should be exact. Give the field of view, the height, any move and why it moves, as in "47° two-shot at eye level, locked off, so the silence has room".

## 6. Optics

Two choices define a shot: its size and its focal length.

| Abbreviation | Size | Frames |
|---|---|---|
| ECU | extreme close-up | a detail such as eyes, a button or a hand |
| CU | close-up | a face, or one element filling the frame |
| MCU | medium close-up | head and shoulders |
| MS | medium shot | down to the waist |
| WS | wide shot | whole figure and surroundings |
| EWS | extreme wide | scale and place |

For planning, wide lenses (24 to 35 mm) suit action and establishing, 50 mm is neutral, 85 mm separates a face from its background, and 135 mm and longer flattens space and feels like watching from afar.

In the prompt, use degrees of field of view from this list only. The checker warns about other values.

| FOV | Roughly | Typical use |
|---|---|---|
| 180° | fisheye | point of view, dream |
| 107° | 14 to 16 mm | vast interiors, epic establishing |
| 84° | 20 to 24 mm | establishing, groups |
| 63° | 28 to 35 mm | reportage, wide observation |
| 47° | 40 to 50 mm | neutral view, mediums |
| 29° | 75 to 85 mm | dialogue busts |
| 18° | 100 to 135 mm | close portraits that keep identity |
| 12° | 180 to 200 mm | hands, objects, details |
| 8° | 300 to 400 mm | heavy compression, observation |

Stick to degrees or to millimetres within one prompt. In a multishot, give a field of view per shot and add "no drift mid-segment". Camera information belongs third among the core layers (subject, action, camera, style, constraints). At the end it tends to be ignored, and at the front it clashes with identity.

### Techniques

- A hidden-camera look needs three things together. They are a blurred obstruction across 20 to 30% of the frame, haze between lens and subject, and a distant 8° to 12° vantage. Vary the obstruction between beats and keep one vantage.
- A sports-broadcast feel is an 8° lens with a 1 to 2 cm handheld tremor, as if the operator were far away hunting for the action.
- To make a small object loom, use an 84° lens low and close to it.
- For an intimate wide, put a 63° to 84° lens close on a face.
- Telephoto compression can be described as dust or heat shimmer stacked in the air between camera and subject.
- Extreme lenses (8°, 107°) hold across a multishot only with four habits. Use one location reference for the sequence, open each beat with a lens line, close it with a lens confirmation, and describe colour through material and light.
- A whip pan under 0.8 s reads as a plain cut, so time it as subject A settled, the whip, subject B settled.
- Real-time and slow-motion shots may only meet on hard cuts. Each shot keeps one speed. Avoid slow motion on clips below 30 fps because it stutters.
- For a break with no impact, write that pressure builds and cracks spread from the edge inward.
- Fix white balance in Kelvin (3200, 4000, 5600 or 8500) for the scene's mood.
- Describe the look instead of the equipment.
- Tie colour to a material, a light and a role. A crimson scarf catching cold tungsten spill reads better than "she wears red".
- Describe depth in layers (foreground, midground, background), and put the camera on the shadow side with the operator axis named.

## 7. Video input

Video-to-video edits real footage, for example swapping a character or adding a creature.

- Source clips need at least 4 s. Freeze the last frame to pad a shorter one.
- Match the output length to the source, usually 4 s. A longer output makes the model invent beyond the footage.
- Call the source the master for everything it already fixes (camera, framing, focus, motion, timing, background, light, grain, length). Then describe the one edit and lock the rest, for instance that every pixel outside the replaced subject matches the source.
- When the same flaw survives four batches, the prompt or the source is wrong, and more batches only burn credits. Often the wanted action has nothing to anchor to in the source. Switch to image-to-video from a captured frame, write the action fresh, and plan a 1 to 2 s empty pause where you will join takes.

## 8. Pattern book for multi-shot prompts

Use it for clips with several shots, exact times, speech and characters who must keep their seats.

### Layout

```
<One-line logline: length, aspect, event, and the cut trick.>
<Opens mid-situation: world state at frame 0, when continuing a clip.>

REFERENCES
@handle: what it is, what to use from it (face, clothes, geometry), and what to disregard (studio backdrop, people in a plate, a map's colours). Note when a plate's own angle is the first shot's angle.

LOOK
One paragraph on lens family, colour intent and light for each place.

CHARACTERS
Name: two or three traits, manner of speech, one behaviour rule.

<PROP RULES, for example the phone screen never faces camera.>

WHERE EVERYONE IS (fixed for the clip)
For each place, give seats as clock positions (the open side is 6 o'clock) or as screen left, centre or right seen from a named camera side, and note who or what sits behind each person.

SHOTS
<t0-t1>s: <camera spot, lens, move>. <Who is where.> BACKGROUND: <what is behind each person from here.> <Beats with times.> <Lines with times and delivery.> <Cut type and frame.>

SOUND
Music policy, ambience per place with change frames, and "Lines, each spoken once and nothing else", then the list.

KEEP CONSISTENT
8 to 14 one-line rules on what the model tends to break.
```

Geometry comes first, then action, and every shot is self-contained (camera, positions, background, action, light). The closing rules repeat what is fragile.

### Shot rules

- Name the first frame outright. If a plate defines the angle, say the shot matches that plate's angle. An establishing wide can be its own 1 to 1.5 s shot. If it is cut later, shift every time and restate the first frame.
- Each shot gives camera position, lens and move, and says the move continues through lines.
- Each shot has a BACKGROUND line. It is the cheapest way to keep seats stable.
- Say "X is out of frame" instead of leaving it implied.
- Time every beat (bite, grab, tap, look). A line gets start and end. Lines do not cross cuts unless the transition depends on it.
- State the contents of each hand at the start of each shot.
- Stage reactions inside the same shot, such as "right after the reveal, still in this shot...".
- Keep prohibitions to a brief closing tail. Never outlaw grain or a deliberate look across the whole prompt. If colour looks faded, edit the grade wording.
- For a band or crowd, give exact positions and facing, and say they keep performing and never wander off.

### Transitions

- A match cut on an action repeats lens, angle, face size, pose and camera move on both sides, so the character is mid-action on the cut frame. Describe the new background. Reaction to the new place comes after the cut, with a time. Ambience switches on that frame.
- A hidden cut uses full occlusion. The camera slides behind a near shoulder until cloth fills the frame, the world changes inside, and the camera emerges at the same speed into the new place. These drift more often than match cuts.
- A foreground wipe has a solid silhouette crossing the frame while the next place appears around its edges. It needs no full-frame occlusion.
- If an object has to disappear along with the old world, it goes at the cut and never earlier. The reaction follows within that shot.

A match-cut sample from the film in `references/examples.md`.

```
9.8-12.2s: Edda at the door, 28mm, waist-up. The lantern hangs from her right hand. A slow push-in begins behind her right shoulder and keeps moving through the line. 10.0-11.1s, eyes on the dog, quiet: "Come on, then." Only after the last word does she glance at the latch. At 12.2s she lifts it, and the cut lands on that motion.
12.2-16.5s: MATCH CUT to the storm outside. Same 28mm, same push-in speed, same size and place of Edda in frame. Rain slants across the step behind her and the dog is already there, looking up. Ambience changes on the cut.
```

### Speech and voice

- Lines come from the user as fixed text. Never add or reorder words. Each line is spoken once, and one list of lines carries the same times as the shots.
- Give delivery per line, covering pace, feeling, where the eyes rest and the physical state.
- When one person cuts in on another, start the interruption inside the other's gesture with no gap.
- A clean voice spec helps, such as "close studio recording, dry, no echo or noise, no microphone in frame".
- Sound policy is no score, stings or whooshes. Music comes only from a source in the scene, with on and off frames. Ambience is set per place.
- For voice-over, give the text, timing, voice character and pronunciation.

### Usual keep-consistent lines

Treat these as options, and use only what the current shot needs. Faces and clothes match the references, with per-character quirks. Seats stay fixed within a place. The clip opens on a named shot. One prop, who holds it, and where it ends. Cut frames and their types. Groups keep performing. The camera never pauses for a line. Table settings stay exact. Colour stays rich in every shot. No subtitles or on-screen text. List what the clip leaves out.

### Blocking diagrams

- Pick the view the shot needs. A straight-down shot gets a top-down map, and any other angle gets its own view. Don't copy a source photo's perspective by default.
- Give each supplied image one job. A failed take might show an unwanted extra place setting, which must not be copied. Don't assume a map is attached until it exists.
- Turn the geometry into an image prompt. With no coordinates supplied, propose rough X and Y percentages, and keep perspective references apart from the new angle.
- Use thin outlines on white, one muted colour per figure, grey furniture, and no faces, clothes or photographic detail. Add no labels unless asked.
- Give exact counts and positions for settings, shared plates and small objects. A shared plate is not a seat.
- In the video prompt, take positions from the map and identity, light, room and costume from the other images. Bind each colour to a character's name. The map shows overhead directions, not fixed screen positions.
- Keep every needed reference attached beside the map, and check that text, map and images agree.

### Common variants

- Shorter cut of a prompt. Remove the shot, move every later time back by its length, restate frame one, revise SOUND and KEEP CONSISTENT, then run the checker again.
- Retake fragment of 2 to 3 shots. Trim the header blocks to that place, open mid-situation, and keep the master's lines and geometry.
- Looser seating on request. Remove position detail for that character and add "each keeps the spot of their first shot".

## 9. Checklist

- Are the blocks in order, with style placed in its home blocks and the technical suffix last?
- Do reference names match the registry, and does each appear only where its subject is in shot?
- Does the prompt open on content, with no style prefix?
- Is style tuned to this scene?
- Is the body positive, with no "does not" lines?
- Are speeds in km/h, atmosphere in percent and metres, scale by human height?
- Is emotion shown through muscles and tasks?
- Do left and right follow the camera or a named body?
- Is the field of view in table degrees, or millimetres throughout?
- Is camera information third among the core layers?
- Is white balance given in Kelvin?
- Is colour tied to material, light and role?
- Is the camera on the shadow side with the axis stated?
- Is depth described in layers?
- In a multishot, is there a field of view per shot plus "no drift mid-segment"?
- In a timeline, do headings lead with times, every stage have an END STATE, references come first, and HOLD come last?
