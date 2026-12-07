# Magic Hour: tools, models, prices and limits

This is the one file that depends on the product. It says which model fits which job, what each costs, and how saved references work in the app.

Prices and limits change. Treat every number below as a starting estimate and read the price on the Generate button before each generation. If the app and this file disagree, the app wins.

## Which model for which job

| Job | Model on Magic Hour | Credits (check the app) |
|---|---|--:|
| Faces and people from text, photoreal | Nano Banana Pro in the AI Image Generator | 150 an image |
| Locations and cinematic stills | Nano Banana Pro | 150 an image |
| A sheet that combines a face, an outfit and a detail close-up, logos, words on objects | GPT Image 2 (or GPT Image 2.5 Flare) | 50 (100) |
| Edits to an approved image, texture passes, animal sheets, outfit flat-lays | Seedream 5 Pro | 75 |
| Storyboards and quick edits | Nano Banana 2.1 (a 4, 9 or 16 panel grid is 150 in all) | 50 |
| Saved assets that attach by typing a name | Saved references ("Add References": upload, name, choose a type) | free |
| The video | Kling 4.0 by default. Seedance 2.5 only when Kling 4.0 fails twice at something the scene cannot lose | 80 or 336 a second at 720p |

No draft mode exists for Kling 4.0. Seedance 2.5 at 480p is a separate, cheaper tier, and it makes a new take, not a draft of an old one.

## Image models in the AI Image Generator

| Model | Credits an image | Max size | The app's own note |
|---|--:|---|---|
| Nano Banana Pro | 150 | 4K | Best for realistic appearance edits |
| Seedream 5 Pro | 75 | 2K | Detailed generation and multi-image editing |
| GPT Image 2 | 50 | 4K | Best for background, colour and outfit changes |
| GPT Image 2.5 Flare | 100 | 4K | Fast, high-quality generation and editing |
| Nano Banana 2.1 | 50 | 4K | Detailed generation and edits |
| Seedream 5 Flash | 30 | 2K | Fast, low-cost generation and multi-image editing |
| Seedream 4.5 | 50 | 4K | Stylized generation and editing |
| Seedream 4 | 40 | 4K | Up to 9 references |
| Qwen Image 2.1 | 10 | 2K | Up to 3 input images |

Each generation makes 1, 4, 9 or 16 images on the Nano Banana models, and 1 to 4 on the others. Making four options of a character sheet and picking one is normal practice, so a sheet on Nano Banana Pro is 600 credits for four. List both the one-option and the all-options price in the asset list.

Nano Banana Pro takes at most 3 references per edit. The app shows a notice when you add more.

## Video models

Rates are credits per output second. A failed job is not charged. A bad clip that was delivered is.

| Model | 720p | 1080p | Other | Sound | Length | Prompt limit |
|---|--:|--:|---|---|---|--:|
| Kling 4.0 | 80 | 120 | none | included | 3 to 30 s | 10,000 characters |
| Seedance 2.5 | 336 | 840 | 480p 168, 4K 1,260 | included | 4 to 30 s | 4,000 |
| Google Omni 1.2 | 72 | 102 | 360p 30, 4K 192 | included | 3 to 15 s | 4,000 |
| Kling 3.0 | 60 | 72 | 4K 264 | +24 a second | 3 to 15 s | 2,500 |

- Kling 4.0 with a video reference is 96 a second at 720p. The AI Video Editor on Kling 4.0 is 96 a second from 3 s.
- The same rates are built into `scripts/check_prompt.py`. If Magic Hour changes them, edit the `MODELS` table at the top of that script.

### Kling 4.0, the default

- Multi-shot and sound have no on/off switch. To get a single take, write "one continuous shot, no cuts" in the prompt.
- It follows block-style prompts as written. It cut at the exact seconds requested and held a saved face across two shots in testing.
- 10,000 characters is about 1,500 words. A dense dialogue scene takes roughly 140 words per second of screen time when every shot is fully described, and an action scene takes roughly 40 to 85. So one generation holds about 10 s of dense dialogue or up to 25 s of action. Split a longer scene at a cut and write each part as its own prompt, opening in the middle of the situation.
- Up to 10 references in one generation, start and end frames included, with at most one video.
- Image to Video takes a start frame, and an end frame on clips up to 10 s. Include a start frame if you use an end frame with references.
- If a generation with several reference chips fails with an unknown error, shorten the prompt. Prompts under about 6,000 characters, with each reference named once in ELEMENTS, are the safest.

### Seedance 2.5

A stronger but expensive model. At 336 a second at 720p, one 10 s try is 3,360 credits, and the prompt box stops at 4,000 characters, which is too short for most block prompts. Use it only when Kling 4.0 has failed twice at something the scene cannot lose, cut the prompt to fit, and say the price in the handover.

### Omni 1.2 and Kling 3.0

This skill's block prompts are written for Kling 4.0. Omni cuts on its own unless told "In a single continuous shot, no scene cuts." Kling 3.0's Multi-Shot is a switch with a box per shot under 512 characters, so a full block prompt does not fit it.

## References in the app

- Save an asset with "Add References" in the AI Image Editor or Generator. Upload the image, give it a name, and pick a type (Character, Object, Location, Moodboard, Brand Kit). The name becomes its @name everywhere, Text to Video included.
- Names can carry underscores (`@char_edda`), so use the scheme in `references/assets.md`.
- To attach one in a prompt, type the full @name, wait about a second, then press Enter. A chip appears. Pressing Enter too soon leaves plain text and attaches nothing. Clearing the prompt box drops every chip.
- Every attached reference must be named in the prompt, and every name in the prompt must be attached.
- Never name a reference in a shot where that thing is not in frame. The model will force it in. A cottage reference named in a shot that never shows the cottage ends up behind the actor.
- Text to Video may open on a different default model than the one you want. Set the model, resolution and length first, then read the price.
- Accounts run a limited number of jobs at once. If a click opens an upgrade dialog, nothing has been charged. Close it and wait for a job to finish.
