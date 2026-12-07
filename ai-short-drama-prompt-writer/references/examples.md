# Worked example: The Last Light

Every file in this skill draws on one small invented film, so the templates have something concrete behind them. Swap in your own story when you use them.

The story is a micro drama. A lighthouse keeper named Edda is mending a net on a storm night when something scratches at her kitchen door. It is a stray terrier mix named Pilot. She lets him in. The scene in this file is the first 10 seconds of that moment, in three shots.

## The asset list for the scene

| Asset | Type | What it is for |
|---|---|---|
| `@char_edda` | Character | Edda's face, grey braid and build. Three panels on grey. |
| `@outfit_edda_oilskin` | Object | Her mustard-yellow oilskin coat over a navy wool jumper, as a flat-lay. |
| `@char_pilot` | Character | The dog. Shaggy brown coat, white left ear. Two panels on grey. |
| `@loc_lighthouse_kitchen` | Location | The kitchen seen from its north wall, looking south. Empty. |
| `@loc_lighthouse_kitchen_door` | Location | The other end of the same kitchen, seen from the east wall looking west to the door. Empty. |
| `@prop_lantern` | Object | A brass storm lantern with a glass chimney and a wire handle. |

Shot 1 uses the first plate. Shot 2 looks at the other end of the room, which the first plate does not show, so it needs the second plate. Both plates go on every generation set in this kitchen.

## The registry

The checker reads a markdown table with at least an `@name` column and a `status` column. Keep yours in `assets.md` in your project, or any file you choose, and pass it with `--registry`.

| @name | type | what it defines | file | prompt | status | notes |
|---|---|---|---|---|---|---|
| @char_edda | Character | face, braid, build | edda_sheet.png | see asset prompt 1 | approved | calm resting face |
| @char_pilot | Character | dog's face, coat, white left ear | pilot_sheet.png | see asset prompt 2 | approved | |
| @outfit_edda_oilskin | Object | the oilskin and jumper | oilskin_flatlay.png | | approved | |
| @loc_lighthouse_kitchen | Location | kitchen from the north wall | kitchen_north.png | | approved | |
| @loc_lighthouse_kitchen_door | Location | the door end of the kitchen | kitchen_door.png | | approved | |
| @prop_lantern | Object | brass storm lantern | lantern_sheet.png | | approved | |

Status is `approved`, `remake` (saved but weak, with the reason in notes), `missing`, or `retired`.

## Two asset prompts, filled in

Character sheet for Edda, from text (template 2 in `references/asset-prompts.md`).

```
Photoreal 16:9 character sheet in three even panels across one row, split by thin lines. The same woman, about 62, appears in each.

Edda has weathered olive skin, pale grey eyes, strong brows, high cheekbones and a calm, tired face at rest. Pores and uneven tone stay visible, never airbrushed or plastic. Long grey hair in one thick braid over her left shoulder.

Clothing: a mustard-yellow oilskin coat with a high collar over a navy wool jumper, dark canvas trousers, black rubber boots. A lean, sturdy build with natural proportions. Empty hands.

Panel one is a head-and-shoulders portrait looking at the lens, face and braid fully clear. Panel two shows the outfit from the front, cropped at the neck, down to the boots. Panel three shows it from behind at the same crop and scale. Both body panels show the boots on one ground line, and only panel one has a face.

Studio set-up is a mid-grey backdrop with wide soft light, light shadows underfoot and neutral white balance. Face, clothes, proportions and colour stay constant across panels. No captions, labels, filters or illustration.
```

The other end of the kitchen (template 8).

```
Same place, same night, same light and grade as @loc_lighthouse_kitchen, which shows the opposite end. Take only its look from it, never its camera angle or what it shows.

Cinematic wide shot, static camera at 1.4 m, standing against the east wall of a lighthouse kitchen and looking west down the room toward a plank door. The camera is offset slightly north of the centre line and turned at a gentle three-quarter angle. Focus is on the door.

The same stone-walled kitchen, same night. A scrubbed pine table 3 m long runs along the middle of the room, its west end 3 m from the door. The plank door, silvered with age, closes the far end, with an iron latch and a worn stone threshold. Rope and tins on shelves along the north wall, on the right of frame.

Foreground, out of focus: the corner of the iron stove at the left edge. Midground, sharp: the table. Background, softly out of focus: the door.

Lighting: the same warm lantern glow from the table, seen now from the stove side, and cold blue storm light from the window falling on the left wall. Low-key, readable shadows.

Color palette: low saturation, warm amber highlights, deep teal shadows.

Empty location: no people, no animals, no silhouettes, no human shadows. 16:9.
```

## The continuity sheet, in short

Full method in `references/continuity.md`. These are the rows that matter for this scene.

Map. West wall has the plank door, opening inward. East wall has the iron stove with a kettle. North wall has the shelves. South wall has the window. The table runs east to west in the middle, its west end 3 m from the door. Edda sits at its east end, facing west.

| Shot | Camera | Edda | Pilot | Contact and props | End |
|---|---|---|---|---|---|
| 1, 0-4 s | North wall, 1.4 m, looking south, static. Edda screen-left, door screen-right | Seated, profile, facing west (screen-right) | Not in the room | Lantern on the table by her right elbow, then in her right hand | Standing at the table's east end, facing west, lantern in right hand |
| 2, 4-7 s | East wall, 1.4 m, looking west, static. On the axis from Edda to the door | Walks west, seen from behind, to the door | On the stone step, 1 m outside, facing east, soaked | Lantern swinging in her right hand, left hand on the latch | At the open door, back to camera. Pilot 1 m in front of her, looking up |
| 3, 7-10 s | 2 m north of the doorway, 1.1 m, looking south, static | Kneels inside the door, facing west. Pilot on her far side as he enters | Steps in past her left side (the south side), moving east | Lantern set on the floor at her right, the camera side | Edda kneeling, Pilot 1 m inside on her left, facing east, white left ear toward camera |

Axis. Every camera is on the north side of the line from Edda to the door, or on the line itself (shot 2).

## The final video prompt

This is the prompt for the three shots above. It is about 7,000 characters, inside Kling 4.0's limit. The checker passes it with no errors and no warnings when `@char_edda`, `@char_pilot`, `@outfit_edda_oilskin`, `@loc_lighthouse_kitchen`, `@loc_lighthouse_kitchen_door` and `@prop_lantern` are `approved` in the registry.

```
ELEMENTS
@char_edda = Edda, the lighthouse keeper. Supplies her face, grey braid and build only. Nothing from the sheet's backdrop, layout or pose carries over.
@char_pilot = Pilot, a stray terrier mix. Supplies his face, shaggy brown coat, white left ear and build only. Nothing from the sheet's backdrop or pose carries over.
@outfit_edda_oilskin = Edda's oilskin. Defines the clothes she wears at 0-10s, a mustard-yellow oilskin coat over a navy wool jumper, in every frame.
@loc_lighthouse_kitchen = The lighthouse kitchen. NOT a keyframe, so the prompt sets camera angles for 0-4s and 7-10s. Supplies layout, fixed objects, floor, materials, light and palette only.
@loc_lighthouse_kitchen_door = The door end of the same kitchen. Defines the plank door, the stone step and the storm outside, seen only at 4-7s. Same night, same light, same grade as @loc_lighthouse_kitchen. Not inherited: its camera angle and framing.
@prop_lantern = Storm lantern. Defines its brass body, glass chimney and wire handle only. It sits on the table until 3s, then Edda carries it in her right hand until 7.5s.

LOCATION MAP (compass as in @loc_lighthouse_kitchen)
West wall: the plank door, opening inward. East wall: the iron stove with a kettle, 1 m from the table's east end. North wall: shelves of tins and rope. South wall: the small window onto the storm. The scrubbed pine table runs east to west down the middle, 3 m long, its west end 3 m from the door. Edda sits at the table's east end with the stove behind her, facing west toward the door. Pilot waits outside on the stone step, west of the door. Shot 1 camera stands against the north wall at 1.4 m, looking south, so Edda and the stove are screen-left and the door is screen-right. Shot 2 camera stands against the east wall at 1.4 m, looking west down the room. Shot 3 camera stands 2 m north of the doorway at 1.1 m, looking south. Every camera is on the north side of the line from Edda to the door, or on the line itself.

FIRST FRAME AND SPATIAL BLOCKING
Frame one is the wide. Edda sits at x 28% y 55%, in profile facing screen-right, a fishing net across her knees and a wooden needle in her hand. The lit lantern stands on the table beside her right elbow at x 38%. The stove is at x 12%. The shut plank door is at x 85%. One person is in the room. No one else is there and there is no dog.

STYLE: naturalistic live-action drama, fine film grain, soft 35mm lens look, shallow depth of field. No lens flares.
LIGHTING: warm lantern light at 2700K from the table, cold blue storm light through the south window, a faint red glow from the stove vent.
COLOR: grade matches @loc_lighthouse_kitchen with low saturation, warm amber highlights and deep teal shadows.
CAMERA: 10 seconds, 3 shots. Hard cuts at 4s and 7s. Everything runs at real speed.

PHYSICS
- Rain is driven sideways by the wind across the doorway and darkens the stone step.
- Pilot weighs about 12 kg. His soaked coat sheds drops when he moves and clings flat to his ribs.
- Edda's lantern swings with her stride and steadies when she stops.

RULES
1. Edda has one braid, two hands and one lantern.
2. Pilot's white ear is his left one, in every frame he is visible.
3. Edda faces west whenever she is at the table's east end or in the doorway.
4. The door opens once, inward, at 6s.

CHARACTERS
Edda: seated and mending at 0-3s, standing and walking at 3-7s, kneeling at 7-10s.
Pilot: absent at 0-6.5s, on the step at 6.5-7s, entering the room at 8-10s.

ACTING TASKS
0-10s, SCENE DIRECTION (shared, unspoken): keep the night ordinary.
EDDA, MOTIVE: she has kept this light alone for years and trusts her routine. GOAL: finish the net before the storm peaks. OBSTACLE: the scratch at the door breaks her routine. TACTIC: she listens before she moves, checks the door twice with her eyes, and decides whether the sound is real before she stands.
PILOT, MOTIVE: hunger and cold. GOAL: get through the door without being chased off. OBSTACLE: he does not know if she is safe. TACTIC: he holds still, watches her hands, then her eyes, and steps forward only when her hands open.
(Safety: both keep their eyes busy with the task and blink normally, with no fixed stare.)

ACTION TIMING
0-4s, SHOT 1: WIDE FROM THE NORTH WALL, 1.4 m HIGH, STATIC, 63° FOV:
0-2s: Edda mends the net, pulling the thread through, eyes on her work.
2-2.5s: three short scratches on wood from the door.
2.5-3s: her hands stop and her eyes go to the door.
3-4s: she stands, takes the lantern in her right hand and lets the net slip onto the chair.
END STATE: Edda standing at the table's east end, lantern in her right hand, facing west toward the door, net on the chair. Hard cut.
4-7s, SHOT 2: MEDIUM-WIDE FROM THE EAST WALL, 1.4 m HIGH, LOOKING WEST, STATIC, 47° FOV:
4-6s: seen from behind at screen-left of centre, Edda walks west the 3 m to the door at about 5 km/h, the lantern swinging low in her right hand.
6-6.5s: she lifts the latch with her left hand and pulls the door inward.
6.5-7s: rain blows across the step. Pilot stands on it, 1 m outside the door, soaked, looking up at her.
END STATE: Edda at the open doorway, back to camera, lantern low in her right hand, Pilot on the step 1 m in front of her, facing east. Hard cut.
7-10s, SHOT 3: TWO-SHOT FROM 2 m NORTH OF THE DOORWAY, 1.1 m HIGH, LOOKING SOUTH, STATIC, 47° FOV:
7-7.5s: Edda kneels in the doorway, facing west, and sets the lantern on the floor at her right, on the camera side. Pilot is on the step in front of her at screen-right, facing screen-left.
7.5-8s: a held look between them.
8-10s: Edda, low and warm, to Pilot: "Well, you'd better come in."
9-10s: on the last word Pilot steps over the threshold, passing Edda's left side on the far side from the camera, moving screen-left, shaking water from his coat.
END STATE: Edda kneeling inside the doorway facing west, lantern on the floor at her right, Pilot 1 m inside the room at screen-left of her, facing east, his white left ear toward the camera.

AUDIO: raw diegetic production sound only, nothing added afterwards.
[Sound design] 0-10s: storm wind and surf against the tower, old timber creaking, the stove ticking.
[SFX] 2-2.5s: three short scratches on wood. 6-6.5s: the latch lifts and the hinges groan. 6.5-10s: rain hits the stone step. 7.2s: the lantern touches the floor with a soft clink.
[Dialogue] 8-10s: Edda, English, low and warm: "Well, you'd better come in."
No music, narration or extra effects on the track. No subtitles.

HOLD FOR THE FULL TIMELINE
Edda identical to @char_edda in every shot, dressed in @outfit_edda_oilskin.
Pilot identical to @char_pilot, his left ear white, in every shot he appears.
The kitchen from @loc_lighthouse_kitchen at 0-4s and 7-10s and its door end from @loc_lighthouse_kitchen_door at 4-7s. The stove, table and door keep their places across cuts.
One storm night, one lit lantern. No music, no subtitles.
```

Run the checker on it with `--model kling-4.0 --seconds 10 --registry assets.md`. The cost line reads 800 credits at 720p.

## A failure and its fix

Symptom. In a first take of shot 3, Pilot came in on the camera side of Edda and his right ear showed. It was black.

Cause. The prompt said "Pilot steps inside" with no side, and the start frame was a mirror of the plate.

Fix. The side was written by the body and the map. "Passing Edda's left side on the far side from the camera, moving screen-left," plus a rule that the white ear is the left one. One change, everything else kept word for word.
