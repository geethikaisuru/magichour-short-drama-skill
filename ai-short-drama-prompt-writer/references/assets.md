# Assets: the gate

Build every asset before writing a scene prompt, and attach the images to every generation. Text alone cannot reproduce an exact face or place. The quality of the image inputs sets the ceiling for the quality of the film.

## What needs an asset

| Thing in the scene | Asset | Rule |
|---|---|---|
| A person | Character sheet, `@char_<name>` | Make it before any scene that includes them. |
| The same person in another look (hair down, other clothes, a wound, a brace) | A second sheet made by editing the approved one, `@char_<name>_<look>` | Alter only what the look requires, then check face and body proportions against the original before paying for video. |
| An outfit that changes or must be put on a character | Outfit flat-lay, `@outfit_<name>` | Attach it beside the character. |
| A group (a band, guards, a crew) | One group image, `@char_<group>` | One image with everyone, one dress code, each member different, listed left to right. |
| An animal | Two-panel animal sheet, `@char_<name>` | Same idea as a person, with "no clothes" written on the sheet. |
| A place | Location plate, `@loc_<place>` | Attach it to every generation set there. |
| A side of the place that a camera looks at and the plate does not show | A second plate of that side, `@loc_<place>_<side>`, attached with the first | Without it the model invents that side. |
| A prop that is handled, repeated, changes state or carries words | Prop sheet, `@prop_<thing>`, one per state | Phone, packaging, a towel before and after, a car dirty and clean. |
| Any written word in the picture | An image asset with the exact spelling | Generate lettering as a still first, never describe it inside the video prompt. |
| Three or more people seated together, or an overhead shot | Blocking map, `@map_<scene>` | A simple diagram separates placement from faces, clothes and light. |
| Something the shot changes in a place (a car parked where the hero car must stand) | A placement edit of the plate | A flat green blockout as a position marker. |

One exception. A person or place seen once, briefly, in the background can be written in words and labelled in the prompt "(described here, no reference)". Put it in the asset list anyway as optional, so the user decides.

A one-off prop that nobody handles stays in words, with its size in centimetres and a comparison.

A storyboard before assets helps when a scene has many shots. A frame is much cheaper to change than a clip. On Magic Hour a Nano Banana 2.1 grid of 4, 9 or 16 panels costs about 150 credits in all (check the app). Offer one for any generation with four or more shots.

## Extra views of one place

A location plate shows one side. When a camera turns to a side it does not show, the model invents that side and moves things around. Four fixes, in the order to try them.

1. A second plate of the other side, attached with the first. It is the default when the film cuts back and forth. The second prompt re-describes the same fixtures, materials and light from the opposite wall. Name the pair by what each side shows, such as `@loc_lighthouse_kitchen` and `@loc_lighthouse_kitchen_door`. Attach both to every generation in that room.
2. Describe the missing side in the video prompt and label the plate as no start frame. For instance, the plate faces the front of the room while shot 2 faces the back wall, which the photo omits and the text supplies. Add a line stating the room has two ends. This works only when that other side is plain.
3. A room-views clip. Make a short video of the empty place with several static angles on one lens, with both plates attached. It is a paid video generation, so treat it as a last resort.
4. Keep every camera on one side of the action, so no shot looks at a side the plate lacks.

For an overhead of a seated group, make a blocking map.

## Names

Underscores work in Magic Hour reference names. Use this scheme.

- `@char_<name>`, `@char_<name>_<look>`, `@char_<group>`
- `@outfit_<name>`
- `@loc_<place>`, and `@loc_<place>_<side>` for the pair
- `@prop_<thing>`, `@prop_<thing>_<state>`
- `@map_<scene>`

Use the registry name exactly, in the prompt and in the app.

## The registry

Keep one file in your project for every saved reference. The default name is `assets.md`, and you can use any file you like and pass it to the checker with `--registry`. It is a markdown table with these columns.

```
| @name | type | what it defines | file | prompt | status | notes |
|---|---|---|---|---|---|---|
| @char_edda | Character | face, braid, build | edda_sheet.png | asset prompt 1 | approved | calm resting face |
```

The checker needs the `@name` and `status` headers and ignores the rest. Status is one of the following.

- `approved` means it meets the checks below and can go into a video prompt.
- `remake` means it exists in Magic Hour but is weak. The notes say why.
- `missing` means it is listed for a scene and not made yet.
- `retired` means it was replaced and is kept for the record.

Add a row when an asset is planned, and change its status when the user approves it.

## Approve it when

Make several options, pick one, say why the others lose, then fix only the mistake. A video test with the assets attached is a paid generation and needs the user's yes.

Character sheet.
- One 16:9 image on a plain mid-grey backdrop, soft even light, no scene light or fire.
- Three panels at the same scale on the same ground line. They are a head-and-shoulders portrait, a full-body front view and a full-body back view.
- The face appears only in the portrait. The front body panel has the face erased to a blank oval, or is cropped at the neck. The video model then has exactly one face to follow.
- A neutral standing pose and empty hands, unless an item is part of the body. Props get their own sheet.
- The resting expression the character should have. A smile baked into a sheet comes back in every take.
- The face matches its source. If the look is built on a real person's photo, check the details you were told to keep (facial hair, eye shape, age).
- Every costume detail the story needs, front and back. No text, labels or frames.

Location plate.
- Empty. No people, figures, shadows of people or readable text.
- A three-quarter view, not straight on, so layout and depth read. When a camera changes angle, the video model has to guess the rest of the room.
- One clear landmark, with a clear place in the frame and a clear size.
- Light only from the place's own sources (the moon, a lamp, a fire), with the brightest part of the frame obvious.
- Space for the action, with a clear path, the seats the scene needs and nothing in the way.
- Nothing in it that the action will change, unless it is in the state the scene starts in.

Second side of a place.
- Same materials, palette, light and night as the first plate.
- Every fixed thing stands where the first plate puts it, seen from the other side, with left and right swapped.

Prop sheet.
- Plain grey. The same object in every panel at the same scale, with every view and state the action needs.
- Words spelled exactly, with no gibberish. No labels or extra objects.

Blocking map.
- Flat top-down on white, thin outlines, one muted colour per person, exact counts, no labels, faces or clothes.

## Attaching in the video prompt

- Attach every asset to every generation where it is in frame. The location goes on every generation set in that place.
- Give every asset a role line stating what it supplies and what it leaves behind. A location also says "NOT a keyframe: camera angles come from this prompt", unless one shot deliberately reuses its camera, in which case name that shot and its seconds.
- Bind a reference to seconds when it is only true for part of the clip ("defines the clothes Edda wears at 0-10s").
- Never name an asset in a shot where that thing is not present.
- Three to six references per generation is typical. Kling 4.0 takes 10 in all, start and end frames included. Group sheets keep the count down.
- In the handover, list the @names in the order they appear in ELEMENTS.
