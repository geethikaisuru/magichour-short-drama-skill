# Asset prompt templates

Treat each template as a skeleton. Fill the <placeholders>, delete what you don't need, and refer to attached images by their Magic Hour @name. Models and prices are suggestions, so confirm them in the app (`references/models.md`).

Generate several options and choose one. Four is usual for a sheet, and eight for anything with lettering. List the price of one option and of all options in the asset list.

Habits for every asset prompt.

- Write sentences, not keyword piles, and name each object, material and light source.
- Give the camera's position, height and heading, plus the main subject's place and size in frame.
- Light only from sources that appear in the picture, with colour tied to materials and light.
- No people in a location and no lettering on a sheet, unless the lettering is the asset.
- When a look is based on a real person's photo, list the features to keep (for example "clean-shaven, wide-open eyes, as in @photo").

## 1. Character sheet from an existing look

Model. GPT Image 2 in the AI Image Generator, 16:9, look attached by @name, 4 options.

```
Turn the <man | woman> in @<look> into a character sheet on a plain grey ground, with no captions or borders. Show a full-length front view, a full-length back view and a portrait. The face and hair stay as they are. In the front view, blank out the face as a smooth oval so only the portrait carries a face.

<Outfit from @<outfit>. | Outfit, piece by piece: <...>.> <Add <accessory> from @<detail>.>
```

When face, hair and clothes come from different images.

```
Build a character sheet for <Name>. Copy the face, hair colour and hair texture exactly from @<face>, then restyle the hair as <hair>. Dress <him | her> in the clothing from @<outfit> (<garments>) and leave out the <bag, card, other props> shown there. Body type <build>. Layout is three panels (full front, full back, head-and-shoulders portrait) on neutral grey, standing relaxed, hands empty. Match the colour grade of @<outfit>. Blank out the face on the front view. No lines, captions or borders.
```

## 2. Character sheet from text

Model. Nano Banana Pro, 16:9, 4 options (Seedream 5 Pro is the cheaper alternative).

```
Photoreal character sheet, 16:9, in three equal panels side by side with thin separators. One <age> <man | woman> in all three.

<Name>: <skin, eyes, brows, cheekbones, resting expression>. Natural skin with pores and uneven tone, never airbrushed or plastic. <Hair>. <Glasses, jewellery>.

Wardrobe: <each garment with cut, colour, fabric>; <shoes>. <Build>, natural proportions, empty hands.

Panel one is a head-and-shoulders portrait facing the lens, with face and hair completely clear. Panel two shows the front of the outfit, cropped at the neck, down to the shoes. Panel three shows the back at the same crop and scale. Shoes sit on one shared ground line in both body panels. Only panel one shows a face.

Studio set-up is a mid-grey backdrop, wide soft light, light contact shadows and neutral white balance. Keep identity, clothing, proportions and colour constant across panels. No captions, labels, filters or illustration.
```

## 3. Another look for the same character

Model. Seedream 5 Pro or Nano Banana Pro with the approved sheet attached. Save under a new name.

```
Edit @<sheet> with a single change: <the change>. Face, outfit, proportions, backdrop and layout stay as they are, and the front view keeps its blanked face.
```

Clothes-only change.

```
Using the sheet in @<sheet>, keep the identical <man | woman>, layout and poses, with the portrait left, front centre and back right. Preserve <hair, eyes, expression, skin texture, proportions>. Swap only the <garment> for <new garment> and show it consistently in every view, collar in the portrait included.
```

## 4. Outfit flat-lay

Model. Seedream 5 Pro.

```
Overhead flat-lay photo of <the outfit> on a bare mid-grey surface (no texture, gradient or props). No person, mannequin or animal. The garments are arranged as one outfit in wearing order, each piece separate.
- Top: <...>.
- Centre: <...>.
- Bottom: <...>.
<Fabric detail, creases and wear.>

Gentle light from the upper left, soft shadows under each item, strong natural colour, crisp focus edge to edge, unretouched. A genuine photograph, not CGI or art. No lettering, labels or logos.
```

Include every garment, shoes too. A flat-lay that crops the trousers needs fixing later.

## 5. Group image

Model. Nano Banana Pro.

```
Photoreal group portrait of <number> <people> who are <what unites them>, in one straight evenly spaced row, facing the camera, full length from head to <shoes>, no cropping or overlap. Plain light-grey backdrop. No borders, numbers or text.
UNIFORM: shared dress code of <...>. Individuals differ in build, face, haircut and small marks such as <list>.
From left to right:
1. <outfit state, face, hair, one distinguishing mark>.
2. <...>.
```

Later prompts can point to members by position ("the first, second and fourth from the left").

## 6. Animal sheet

Model. Seedream 5 Pro, two panels.

```
Two photographs side by side against an empty mid-grey studio backdrop. Both show the same <animal>, with matching face, coat, markings and build.

Subject: a real <age and sex> <animal>, unclothed, looking like wildlife shot on location. <Build, paws or hooves>. <Head detail>. <Body detail>.

Left: front portrait to the shoulders, eyes on the lens, <features that must show> clear, plain grey behind.

Right: full body from the front, cropped just under the chin so no head appears. <Body, legs, feet>, standing with a soft shadow beneath.

Lit from the left with a soft key and a mild shadow side, unretouched. A true photograph, not CGI, cartoon, toy or costume. No lettering or logos.

Colour is natural with neutral white balance. <Colour note.> Gentle contrast, crisp hair detail, fine grain.
```

## 7. Location plate

Model. Nano Banana Pro, 16:9, 2K, 4 options. Attach a palette card or an approved earlier place only to keep one film's look.

```
Photoreal film still of an unoccupied <place>. <Layout in plain words, covering floor or ground, walls, the far end, and metres where it matters.>

<The landmark piece by piece, what repeats around it, and its materials and wear.>

<Camera: position, height, heading. Landmark's place and size in frame. What fills the rest.> True proportions.

Light comes only from the place's own sources. <What is lit, the brightest zone, small accents, exposure, air such as haze or mist.>

<Lens character.> Focus on <the landmark>, with <items> softening behind. Edges lose some detail gradually, without flare streaks or a blurred frame border.

Colour. <Shadows, main surfaces, the light, one warm or bright accent.>

Nobody is present: no figures, human shadows or readable text. A single continuous image.
```

Plate guidelines.

- Shoot from a three-quarter angle. A dead-on symmetrical frame suits only an interview set or a subject that must face the lens.
- Build in the layout the action needs (seats, a clear path, open floor in the middle) and leave one side free.
- Pick one clear landmark and name the brightest zone.
- Show nothing the scene will alter, unless it is in the starting state.

## 8. The other side of a place

Model. Nano Banana Pro, same aspect and size as the first plate, 4 options. Attach the first plate for look only, and open with this line.

```
Same place, night and light as @<first plate>, which shows the opposite side. Borrow its look only, never its angle or its contents.
```

Then write a complete plate from the new side.

```
<Wide static shot at <height>, from <position opposite the first plate's camera>, facing <toward what>. Offset <left | right> of <the centre line> and angled <20 to 25> degrees. Focus on <this side's landmark>.>

<The same place and night: every fixed thing on this side, worded as in the first plate, with materials and wear. What lies in the doorway, the path, the distance.>

Foreground, blurred: <the edge of the first side nearest this camera, so the plates join>.
Midground, sharp: <...>.
Background, soft: <...>.

Light: <the first plate's sources, now seen from this side and where each lands>. <Exposure.>
Palette: <same as the first plate>.
Empty: no people, characters, silhouettes or shadows of people. <State of anything the story changes.>
<Lens and film character as before.> <Aspect ratio.>
```

## 9. Editing an approved place

Change one thing and say what stays. Model. Seedream 5 Pro or Nano Banana Pro with the plate attached.

Small change.

```
<Swap the sign on the washroom door for a plain WC sign.> All else unchanged.
```

Relight.

```
RELIGHT ONLY. Hold the frame exactly: camera, <ratio> composition, lens and <fixed objects> all unchanged, nothing moved, added or removed. Only the light changes.
<Which light goes. Which sources are on, with colours.> <Exposure.> <Colour.> <Empty-place rule.>
```

Recolour.

```
Change only the colour grade of this image to <look>, leaving composition, framing, <objects>, textures and light direction untouched:
- highlights <HEX>
- midtones <HEX>
- shadows <HEX>
Nothing is added, removed or moved. No text or logos.
```

Placement marker, for something that must stand in an exact spot.

```
Edit @<plate>. Turn the <object> in <where> into an untextured 3D blockout in flat matte green (#3CB043), like a clay viewport render with a simple smooth low-poly shape and soft shading. It keeps the original <object>'s position, size, perspective and angle, with a soft contact shadow on <the ground>. The rest of the image, including <list>, stays untouched.
```

The video prompt then says the real object stands where the green placeholder is, matching its position, size, orientation and angle. The placeholder only marks the spot, gets fully replaced, and never appears.

## 10. Prop sheet

Model. Seedream 5 Pro, 16:9, 4 options.

```
Photoreal <two | three>-panel sheet of one <object>, 16:9, on plain light grey, panels divided by thin vertical lines.

<Shape, size, colour, material, finish, every visible part, and how moving parts work.> No logo, engraving or branding.

LEFT <view 1>, CENTRE <view 2>, RIGHT <view 3, perhaps a three-quarter turn of about 40 degrees>.

Same scale and ground line in every panel, eye-level product photography, wide soft light, balanced exposure, light grounded shadow. <Material notes.> No labels or extra objects.
```

For worn, hollow items such as a knee sleeve, add that the item is empty, with no limb, mannequin, stand or hand.

## 11. Lettering on an object

Words in the picture should come from an image asset and never from the video prompt. Stills cost little, so generate eight and keep the cleanest.

In the prop prompt, spell the word and describe its type. For example, the wordmark reads exactly "<WORD>" in <lowercase | capitals>, set in <typeface description>, correctly spelled and crisp with no garbled, doubled or warped letters.

For a note or sign shot alone for compositing, ask for the object on pure black, give the exact words in capitals, and state that no other symbols or words appear.

Model. GPT Image 2, 8 options.

## 12. Two states of one object

Make the first state, then edit it into the second with everything else frozen. Model. Seedream 5 Pro for each, with the first state attached for the second.

```
Edit the attached <object> @<state 1> so that only <the one thing> changes. All else remains an exact copy.

FROZEN, top priority: framing, crop and composition; every named part of the object; background; light; grade. No reframing, zoom, relighting or tidying.

THE ONLY CHANGE: <THE ONE THING> becomes <the new state>.

The result should look like the same image with one difference. Avoid <failure modes>.
```

In the video these are two references with time ranges, and the change happens only across a cut, as sequential states of one object.

## 13. Blocking map

Model. GPT Image 2 or Nano Banana 2.1, 16:9.

```
Flat overhead blocking diagram on white, 16:9, drawn straight down with no perspective. Thin light-grey outlines for <objects>, muted coloured outlines for <N> simplified people. No shading, fills, labels or texture.

Positions are percentages of the frame, X from the left and Y from the top. <Each object with shape, X and Y ranges or a centre point, and contents.>

<Small items, their spots and facing.>

People are overhead outlines (oval heads, shoulders, arms, hands) with no face or clothing detail. Muted <COLOUR> person on the <side>, X <a> to <b>, Y <c> to <d>, head at (<x>,<y>), hands reaching <direction> to (<x>,<y>). <Repeat per person.>

Leave out <the empty side>, floor, <room items>, realistic props, text and labels.
```

In the video prompt, say what the map controls (where the people stand) and tie each colour to a character's @name. Remind the model these are overhead directions, not fixed screen positions.

## 14. Storyboard

Model. Nano Banana 2.1 grid (about 150 credits for 4, 9 or 16 panels) or Seedream 5 Pro, one sheet per call.

```
Draw <N> black-and-white storyboard sheets for <the film>, one per call, 16:9, in clean pencil and ink with light grey shading and numbered panels. Character, room layout and props stay the same throughout.

STORY AND CONTINUITY
<Who they are and how they look, each place's layout, how each prop works, what changes and when.>

SHEET 1, <NAME>
Shots <a> to <b>: <camera and action per shot, in order>.

SHEET 2, <NAME>
...

Respect the camera angles and action order given. No colour, extra characters, captions or invented scenes. Return all <N> sheets in order.
```

A locked storyboard fixes the shots. Move its angles, framing and order straight into the stage headings.

## 15. A creature or costume that must look real

A layered process suits creatures, costumes and objects, but not rooms.

1. Sculpt the shape as a grey clay-style model.
2. Pick a real photo of an animal or person to supply the face.
3. Take macro shots of each real material (skin, scale, fabric, metal).
4. Merge them in one prompt where each image has a single job and every material maps to a named body part.
5. End on a plain, unstyled flash photo, which reads as real.
6. Only then make the video.

Use Nano Banana Pro for the sculpt and merge steps and Seedream 5 Pro for material passes.
