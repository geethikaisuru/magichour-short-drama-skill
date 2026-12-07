# AI Short Drama Prompt Writer

A free Claude skill for writing video and image prompts for AI short dramas on Magic Hour (magichour.ai), mainly with Kling 4.0.

Give it a story or a scene and it works in a fixed order.

1. It reads the scene like a director and splits it into generations.
2. It lists every asset the scene needs (character sheets, outfits, locations and their other sides, props, blocking maps) and writes the exact prompt for each one you still have to make.
3. It writes a continuity sheet and a storyboard so every shot agrees with the shots around it, and waits for your yes.
4. Only when every asset is saved in Magic Hour does it write the final video prompt, with timed shots, end states, audio and a hold block.
5. It checks the prompt with a small script, then helps you fix any clip that comes back wrong.

It never generates anything. You make the assets and run every generation in Magic Hour yourself, so you stay in control of your credits. Prices change, so read the price on the Generate button before each run.

## Install in claude.ai

1. Download `ai-short-drama-prompt-writer.zip` from this repo's [latest release](https://github.com/geethikaisuru/magichour-short-drama-skill/releases/latest). Keep it zipped.
2. In claude.ai open Settings, then Capabilities (or Customize), and find Skills.
3. Choose Upload skill and pick the zip.
4. Switch the skill on, then start a new chat and describe your scene.

The menu names move around from time to time. If you can't find Skills, search Claude's help for "upload a skill". The scripts need code execution turned on. Without it the skill still writes prompts, and you check them by hand.

## Install in Claude Code

Unzip it so the folder lands here.

```
~/.claude/skills/ai-short-drama-prompt-writer/
```

On Windows that is `C:\Users\<you>\.claude\skills\ai-short-drama-prompt-writer\`. For a single project, use `.claude/skills/` inside that project instead. Start a new session and ask for a prompt for your scene.

## Try it

Say something like "Write the prompts for a 10 second scene where a lighthouse keeper opens her door to a stray dog on a storm night." A full worked example of that scene is in `references/examples.md`.

## What is inside

- `SKILL.md` has the method.
- `references/` holds the asset rules, prompt templates, video prompt blocks, acting method, continuity method, fix tables and Magic Hour model notes.
- `scripts/check_prompt.py` checks a prompt before you pay. It needs Python 3 and nothing else.
- `scripts/film_sheets.py` makes contact sheets of a rendered film so you can check the joins between shots. It needs Python with `opencv-python` and `numpy`.

The skill keeps a list of your saved Magic Hour references in a file called `assets.md` in your project. The checker reads it, so a prompt can't use an asset you haven't approved.
