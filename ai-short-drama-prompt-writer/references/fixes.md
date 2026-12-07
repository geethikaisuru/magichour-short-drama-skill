# When a clip comes back wrong

Every retry is a new paid generation, so the user decides whether to run it. This file covers how to work through a failure, then groups common failures by the kind of cause.

## Working through a failure

1. Describe what went wrong and when. Judge the clip against the brief on identity, clothing, lettering, anatomy, contact between objects, who stands where, order of actions and whether the feeling reads. Write each problem with its seconds.
2. Look for the cause. If the prompt already asked for the thing, the fault is an ignored instruction, so search for whatever contradicts it, such as a reference, the start frame or another line.
3. Fix in this order.
   1. Bad reference image. Repair the image first. Whatever a reference contains (a smile, firelight, a backdrop) will return in every take, and no wording overrides it.
   2. No defined start. Open on a static wide shot that shows the pose and who stands where.
   3. A layout that words can't pin. Use a blocking map, a marked frame, a 3D preview or filmed footage.
   4. A single prompt edit. Decide what to change before you spend credits again.
4. Choose the cheapest repair that preserves the good parts. Mix passages from several takes. When a good take has one flawed detail, grab the frame, repair just that detail with an image model, then attach the repaired still as a reference limited to the seconds it appears in.
5. Alter one variable per attempt and keep everything else identical. That is the only way to learn what worked.
6. After three failures from the same mechanism, change the approach. Make the action simpler, split the shot, start already inside the needed state, or add a visual reference.
7. Run the continuity step on both neighbouring shots, and on anything else the fix touches, before the retake and again after it (`references/continuity.md`).

Keep a short lesson log in your own project, in the form symptom, likely mechanism, correction that worked, limits. Add an entry only once the result confirms it. Don't edit installed skills automatically.

## Failures grouped by cause

### The model has no anchor for something

| What you see | Remedy |
|---|---|
| A room changes when the camera faces a side the plate lacks | Add a second plate of that side (`@loc_<place>_<side>`), or describe the missing end and mark the plate as not a start frame |
| The reverse angle shows the wrong thing behind a person | Describe what sits beside the camera and what it faces, using landmarks |
| Ground or road copies the nearest visible surface | Contrast the two surfaces in words, such as small dark rounded cobbles against big pale slabs |
| Product details drift | Bind the product reference and list its critical features |
| A face wanders between portrait and body panels | Blank the face on the full-length view so one face remains |
| Lettering comes out garbled | Make the word in an image asset first, generate eight, keep the cleanest, and repair frames with a locked edit |
| Seats swap between shots | Add a seating block, a BACKGROUND line per shot and a note on what is behind each person |
| The clip opens on the wrong frame | State the first frame outright, forbid the wrong opening in HOLD, and give the wide its own short shot |

### The prompt is unclear or contradicts itself

| What you see | Remedy |
|---|---|
| An unwanted object appears | Stop naming it. Describe the state you want to see |
| A character is duplicated | Say one of each, with a closed cast list |
| Extras vanish | Set their first-frame spots and ongoing activity per shot |
| Characters stare into the lens | Aim each gaze at a named spot, measured from the frame and the camera |
| A "pull back" turns into a zoom | Describe physical travel with a fixed focal length |
| The camera drifts during a zoom | Fix the camera position and describe the lens change alone |
| A static shot appears | Delete the line that conflicts, and state one camera action |
| A dead opening wastes seconds | Start mid-action, and mid-move for the camera |
| A line reaches the wrong listener, or is said twice | Name who is addressed and where they look, keep a single master list of lines, and mark lines as one-time after match cuts |
| Dialogue or action gets lost | Cut repetition and put per-shot requirements first |
| Washed-out colour | Drop film-emulation words and ask for clean digital cinema with deep blacks, punchy contrast and the location references' saturation |
| Eyes shut | Add a rule that the eyes stay open and the pupils show throughout the shot |

### The task is too hard or too wide

| What you see | Remedy |
|---|---|
| A tough action keeps failing | Split it, simplify the staging, or add a reference |
| An edit changes too much | Narrow it and name the protected regions |
| A crowd freezes or wanders off | Place each person exactly and write that they perform for the whole time and never walk |
| A prop shows up or disappears early | List what each hand holds per shot, and tie changes to the world change at the cut |
| A transition drifts | Check camera path and coverage before suggesting another transition |
| Posed, lifeless acting | Replace the emotion word with a goal, an obstacle and a visible tactic |
| The model invents preparation | Start inside the action, with the character already mid-stride |
| A blocking map is ignored | Bind its colours and positions to character names, and keep geometry apart from appearance. Resolve conflicts toward the requested layout and never quietly drop an approved map |
| A diagram shows up as scenery | Draw faint outlines and call it geometry-only guidance |

### The tool has limits

| What you see | Remedy |
|---|---|
| An image edit returns the same picture | Editors don't reliably move characters or props. Begin from a frame that already has the positions, or nudge a small prop locally |
| Dark lenses turn clear when a face turns side-on | Keep the face three-quarter to camera, cut before the turn, or darken the lenses in post |
| Several reference chips plus a long prompt gives an unknown error | Shorten it. Staying under roughly 6,000 characters, with each reference named once, is the safe zone |
| The same fault shows up in every take | The prompt or source is the cause, so restructure instead of batching |

## Two habits that save credits

- Make a single generation and inspect it before making the next. A batch started before the first check can pay for one defect many times.
- Ask the model directly for an effect once before building a workaround. A faked rack focus or a flare assembled from two clips usually costs more than one honest attempt.
