#!/usr/bin/env python3
"""Check a Magic Hour video prompt, written in block form, before anyone pays for it.

Usage:
  python -I check_prompt.py prompt.txt --model kling-4.0 --seconds 10 [--res 720p]
         [--registry assets.md] [--no-registry] [--single] [--no-audio]

The asset gate. Every @name in the prompt must be in your asset registry (a markdown table with
an "@name" column and a "status" column, default file assets.md in the current folder) with the
status "approved". Anything else is an error. Pass --no-registry to skip the gate.

Continuity (references/continuity.md). Two or more characters need a LOCATION MAP and a FIRST FRAME
block, and an attached start frame needs a FIRST FRAME block that describes it. Both are warnings.

Exit code 1 if there are errors, 0 otherwise. Warnings do not fail the run.
Rates and limits below are starting estimates. Magic Hour changes them, and the price on the
Generate button is the one that counts. Edit the MODELS table if they move.
"""
import argparse
import re
import sys
from pathlib import Path

MODELS = {
    "kling-4.0": {"chars": 10000, "dur": (3, 30), "max_refs": 10,
                  "rates": {"720p": 80, "1080p": 120}, "audio_extra": {}},
    "seedance-2.5": {"chars": 4000, "dur": (4, 30), "max_refs": None,
                     "rates": {"480p": 168, "720p": 336, "1080p": 840, "4k": 1260}, "audio_extra": {}},
    "omni-1.2": {"chars": 4000, "dur": (3, 15), "max_refs": 6,
                 "rates": {"360p": 30, "720p": 72, "1080p": 102, "4k": 192}, "audio_extra": {}},
    "kling-3.0": {"chars": 2500, "dur": (3, 15), "max_refs": None,
                  "rates": {"720p": 60, "1080p": 72, "4k": 264},
                  "audio_extra": {"720p": 24, "1080p": 36, "4k": 24}},
}

FOV_STEPS = {180, 107, 84, 63, 47, 29, 18, 12, 8}
EQUIPMENT = ["arri", "alexa", "red komodo", "red v-raptor", "panavision", "cooke", "zeiss", "kodak",
             "fujifilm", "sony venice", "blackmagic", "canon c", "imax"]
EMPTY = ["masterpiece", "best quality", "award-winning", "award winning", "breathtaking", "stunning", "epic"]
OPEN_CHOICES = ["best angle", "best composition", "if it looks better", "or similar", "something like",
                "etc", "and so on", "as needed", "feel free", "as you see fit", "any angle"]
STALE = [r"\bas before\b", r"\bsame as before\b", r"\bas above\b", r"\bcontinues from\b",
         r"\bprevious (?:shot|clip|scene|generation)\b", r"\bscene \d+\b"]

NUM = r"(\d+(?:\.\d+)?)"
DASH = r"\s*(?:-|\u2013|\u2014|to)\s*"
# "0-10s, SHOT 1: ...", "0.0s to 2.2s, SHOT 2: ..."
RE_STAGE_TIME_FIRST = re.compile(r"^\s*" + NUM + r"\s*s?" + DASH + NUM + r"\s*s\b(.*)$", re.I | re.M)
# "SHOT 1: 0-6 s", "Shot 1, 0-3 s:"
RE_STAGE_SHOT_FIRST = re.compile(r"^\s*SHOT\s+\d+\s*[,\u2014\u2013:\-]+\s*" + NUM + r"\s*s?" + DASH + NUM + r"\s*s\b(.*)$",
                                 re.I | re.M)
RE_END_BLOCK = re.compile(r"^\s*(?:AUDIO|SOUND|HOLD FOR THE FULL TIMELINE|KEEP CONSISTENT|POSITIVE LOCKS|"
                          r"STYLE\b|OUTPUT SETTINGS|ACTING TASK|PHYSICS|LIGHTING|COLOU?R\b|RULES|CHARACTERS|"
                          r"PERFORMANCE|WARDROBE)\b", re.M)
RE_QUOTE = re.compile(r"[\"“]([^\"”]{2,})[\"”]")
RE_REF = re.compile(r"(?<![\w.])@([A-Za-z][A-Za-z0-9_]*)")


def fmt(x):
    return "%g" % x


def load_registry(path):
    """Return {name: {"type":..., "status":..., "notes":...}} from the markdown table."""
    reg = {}
    text = path.read_text(encoding="utf-8")
    header = None
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        low = [c.lower() for c in cells]
        if header is None:
            if any("@name" in c for c in low) and "status" in low:
                header = low
            continue
        if set(line.replace("|", "").strip()) <= set("-: "):
            continue
        row = dict(zip(header, cells))
        name = row.get("@name", "").strip("` ").lstrip("@")
        if name:
            reg[name] = {"type": row.get("type", ""), "status": row.get("status", "").strip("` ").lower(),
                         "notes": row.get("notes", "")}
    return reg


def find_stages(text):
    """Return a list of (start, end, heading_rest, body). Prefer headings that carry a SHOT label."""
    shot_first = list(RE_STAGE_SHOT_FIRST.finditer(text))
    time_first = list(RE_STAGE_TIME_FIRST.finditer(text))
    labelled = [m for m in time_first if re.search(r"\bSHOT\s+\d+", m.group(3), re.I)]
    if labelled:
        ms = labelled
    elif shot_first:
        ms = shot_first
    else:
        # timed-prompts style: every timestamp-led line is a stage, if they chain from 0
        ms = time_first
    stages = []
    for i, m in enumerate(ms):
        stop = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        body = text[m.end():stop]
        if i + 1 == len(ms):
            end_block = RE_END_BLOCK.search(body)
            if end_block:
                body = body[:end_block.start()]
        stages.append((float(m.group(1)), float(m.group(2)), m.group(3), m.group(3) + "\n" + body))
    return stages


def block_present(text, *names):
    return any(re.search(r"^\s*" + re.escape(n) + r"\b", text, re.M | re.I) for n in names)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter, description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--model", required=True, choices=sorted(MODELS))
    ap.add_argument("--seconds", required=True, type=float)
    ap.add_argument("--res", default="720p")
    ap.add_argument("--registry", default=None, help="asset registry, a markdown table with @name and status columns (default: assets.md)")
    ap.add_argument("--no-registry", action="store_true", help="skip the asset gate (for checking someone else's prompt)")
    ap.add_argument("--single", action="store_true", help="one continuous take")
    ap.add_argument("--no-audio", action="store_true", help="sound switched off (Kling 3.0)")
    a = ap.parse_args()

    text = Path(a.file).read_text(encoding="utf-8").strip()
    low = text.lower()
    m = MODELS[a.model]
    errors, warns, notes = [], [], []

    # Limits
    n_chars, n_words = len(text), len(text.split())
    if n_chars > m["chars"]:
        errors.append("Prompt is %d characters; %s takes %d on Magic Hour. Split the scene at a cut."
                      % (n_chars, a.model, m["chars"]))
    lo, hi = m["dur"]
    if not lo <= a.seconds <= hi:
        errors.append("%s runs %d to %d s; asked for %s s." % (a.model, lo, hi, fmt(a.seconds)))
    if a.res not in m["rates"]:
        errors.append("%s has no %s. Options: %s." % (a.model, a.res, ", ".join(m["rates"])))

    # References and the asset gate
    refs = sorted(set(RE_REF.findall(text)))
    if refs and not a.no_registry:
        reg_path = Path(a.registry or "assets.md")
        if not reg_path.exists():
            errors.append("Asset registry not found at %s. Create it, pass --registry PATH, or use --no-registry." % reg_path)
            registry = {}
        else:
            registry = load_registry(reg_path)
        for r in refs:
            info = registry.get(r)
            if info is None:
                errors.append("@%s isn't in the asset registry. Make it first and register it (references/assets.md)." % r)
            elif info["status"] != "approved":
                errors.append("@%s is '%s' in the registry, so it can't go into a video prompt. %s"
                              % (r, info["status"], info["notes"][:120]))
    else:
        registry = {}
    if m["max_refs"] and len(refs) > m["max_refs"]:
        errors.append("%d references; %s takes %d, start and end frames included." % (len(refs), a.model, m["max_refs"]))
    if refs and not block_present(text, "ELEMENTS", "ACTIVE REFERENCES", "REFERENCES"):
        warns.append("No ELEMENTS (or ACTIVE REFERENCES) block. Open the prompt with one role line per reference.")
    for r in refs:
        role = re.search(r"^\s*@" + re.escape(r) + r"\b\s*(?:=|\u2014|\u2013|-|:)\s*(.+)$", text, re.M)
        if not role:
            warns.append('@%s has no role line ("@%s = <Role>. Defines ... only. ... not inherited.").' % (r, r))
            continue
        line = role.group(1).lower()
        if not re.search(r"\bdefines?\b|\bonly\b|not inherited|100%|matches the reference", line):
            warns.append("@%s's role line doesn't say what it defines only, or what isn't inherited." % r)
        is_loc = registry.get(r, {}).get("type", "").lower() == "location" or r.startswith("loc_")
        if is_loc and not re.search(r"keyframe|not inherited|camera (?:position|angle)", line):
            warns.append('@%s is a location: add "NOT a keyframe: camera angles come from this prompt" '
                         "(or say which shot uses its camera on purpose)." % r)

    # Stages and timing
    stages = find_stages(text)
    said_single = bool(re.search(r"one continuous (?:shot|take)|does not cut on its own|no cuts|one take", low))
    if a.single:
        if len(stages) > 1 and not said_single:
            errors.append("--single was given but the prompt has %d timed stages and no one-take line." % len(stages))
        if not said_single:
            warns.append('For a single take, write "one continuous shot, no cuts."')
    else:
        if not stages:
            errors.append('No timed stages found. Use "0-3s, SHOT 1: <size and angle>:" headings at the start of a line, or pass --single.')
    if stages and not a.single:
        if abs(stages[0][0]) > 1e-6:
            errors.append("The first stage starts at %s s, not 0." % fmt(stages[0][0]))
        for i in range(1, len(stages)):
            if abs(stages[i][0] - stages[i - 1][1]) > 1e-6:
                errors.append("Stage %d ends at %s s but stage %d starts at %s s. Stages run back to back."
                              % (i, fmt(stages[i - 1][1]), i + 1, fmt(stages[i][0])))
        if abs(stages[-1][1] - a.seconds) > 1e-6:
            errors.append("Stages end at %s s but the clip is %s s." % (fmt(stages[-1][1]), fmt(a.seconds)))
        cuts = [s[1] for s in stages[:-1]]
        cam = re.search(r"CAMERA:\s*" + NUM + r"\s*seconds?", text, re.I)
        if len(stages) > 1:
            if not cam:
                warns.append("No CAMERA line. Add \"CAMERA: <N> seconds, <N> shots. Hard cuts at <t>s and <t>s.\"")
            else:
                if abs(float(cam.group(1)) - a.seconds) > 1e-6:
                    errors.append("CAMERA line says %s seconds; the clip is %s." % (cam.group(1), fmt(a.seconds)))
                cut_line = re.search(r"cuts? at ([^\n]+)", text[cam.start():cam.start() + 400], re.I)
                if cut_line:
                    span = re.split(r"\.\s+(?=[A-Z])", cut_line.group(1))[0]
                    said = [float(x) for x in re.findall(NUM + r"\s*s\b", span)]
                    if said and sorted(said) != sorted(cuts):
                        errors.append("CAMERA line cuts at %s s, stage boundaries at %s s."
                                      % (", ".join(fmt(x) for x in said), ", ".join(fmt(x) for x in cuts)))
        for i, (s, e, head, body) in enumerate(stages, 1):
            length = e - s
            if length <= 0:
                errors.append("Stage %d has no length (%s to %s s)." % (i, fmt(s), fmt(e)))
                continue
            if length < 1.0:
                warns.append("Stage %d is %s s. Under a second tends to get merged; a whip under 0.8 s renders as a hard cut."
                             % (i, fmt(length)))
            if len(stages) > 1 and not re.search(r"END STATE", body):
                warns.append("Stage %d has no END STATE. Unstated frames get filled in by the model, so close each stage by describing its last frame." % i)
            words = sum(len(q.split()) for q in RE_QUOTE.findall(body) if len(q.split()) >= 1)
            if words and words / length > 5:
                errors.append("Stage %d: %d spoken words in %s s. Give the line a longer window; never trim it."
                              % (i, words, fmt(length)))
            notes.append("Stage %d: %s to %s s (%s s), %d words" % (i, fmt(s), fmt(e), fmt(length), len(body.split())))

    # Dialogue windows written as "<t>-<t>s: ... "line""
    for dm in re.finditer(r"^\s*(?:\[Dialogue\]\s*)?" + NUM + r"\s*s?" + DASH + NUM + r"\s*s\s*:([^\n]*)", text, re.M):
        win = float(dm.group(2)) - float(dm.group(1))
        q = RE_QUOTE.findall(dm.group(3))
        w = sum(len(x.split()) for x in q)
        if q and win > 0:
            if w / win > 5:
                errors.append('The line in %s-%s s has %d words in %s s. Widen its window.'
                              % (dm.group(1), dm.group(2), w, fmt(win)))
            elif w / win > 3.5:
                warns.append('The line in %s-%s s runs %.1f words a second. Fast; check it reads natural.'
                             % (dm.group(1), dm.group(2), w / win))

    # Blocks every prompt closes with
    if not a.no_audio:
        if not block_present(text, "AUDIO", "SOUND"):
            errors.append("No AUDIO block. Kling 4.0 makes sound: say what is heard, with seconds.")
        if "subtitle" not in low:
            warns.append('Add "No subtitles."')
        if "music" not in low:
            warns.append('Say the music policy ("no music" unless it\'s wanted).')
    if not block_present(text, "HOLD FOR THE FULL TIMELINE", "POSITIVE LOCKS", "KEEP CONSISTENT"):
        warns.append("No HOLD FOR THE FULL TIMELINE block. End with 3 to 6 lines restating identity, place, props.")
    if len(stages) > 1 and not re.search(r"hard cut|match cut|cuts? at", low):
        warns.append('Say the cut type ("Hard cut.") at the end of each stage.')

    # Continuity (references/continuity.md): positions come from the scene's continuity sheet
    cast = {r for r in refs if r.lower().startswith("char_")
            or registry.get(r, {}).get("type", "").lower().startswith("char")}
    cb = re.search(r"^\s*CHARACTERS\b[^\n]*\n(.*?)(?:\n\s*\n|\Z)", text, re.M | re.S)
    if cb:
        for n in re.findall(r"^\s*([A-Z][A-Za-z.'’ ]{0,30}?)\s*=", cb.group(1), re.M):
            n = re.sub(r"['’]s\b.*$", "", n.strip())        # "Ms. Thorn's hand" is Ms. Thorn
            if not re.match(r"(?:The|A|An)\s", n):           # "The form" is a prop
                cast.add(n)
    start_frame = bool(re.search(r"\bstart(?:ing)? frame\b", low))
    if len(cast) >= 2 and not block_present(text, "LOCATION MAP"):
        warns.append("%d characters share this clip but there's no LOCATION MAP. Take it from the scene's "
                     "continuity sheet (references/continuity.md)." % len(cast))
    if (len(cast) >= 2 or start_frame) and not block_present(text, "FIRST FRAME"):
        warns.append("No FIRST FRAME block. Say who is where in frame one, facing which way and touching what%s."
                     % (", exactly as the attached start frame shows it" if start_frame else ""))

    # Words
    for d in re.findall(r"(\d+)\s*°", text):
        if int(d) not in FOV_STEPS:
            warns.append("%s° isn't a step of the FOV table (180, 107, 84, 63, 47, 29, 18, 12, 8)." % d)
    for w in EQUIPMENT:
        if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", low):
            warns.append('Equipment name "%s". Describe the look, not the gear.' % w)
    for w in EMPTY:
        if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", low):
            warns.append('Empty word "%s". Write what the camera sees.' % w)
    for w in OPEN_CHOICES:
        if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", low):
            errors.append('Open choice "%s". Decide it in the prompt.' % w)
    for rx in STALE:
        hit = re.search(rx, low)
        if hit:
            warns.append('"%s": each generation is a blank slate. Write the actual state instead.' % hit.group(0))

    # Cost
    cost = None
    if a.res in m["rates"]:
        rate = m["rates"][a.res] + (0 if a.no_audio else m["audio_extra"].get(a.res, 0))
        cost = rate * a.seconds

    print("%s, %s s, %s, %d words, %d characters (limit %d)" % (a.model, fmt(a.seconds), a.res, n_words, n_chars, m["chars"]))
    if refs:
        print("References, attach in this order of first mention: "
              + ", ".join("@" + r for r in sorted(refs, key=lambda r: text.index("@" + r))))
    for n in notes:
        print("  " + n)
    for e in errors:
        print("ERROR  " + e)
    for w in warns:
        print("WARN   " + w)
    if cost is not None:
        print("Cost: about %d credits a take at the rate in this script. Prices change, so read the price on the Generate button." % round(cost))
    print("Continuity: before the hand-over, read it against the scene's continuity sheet row by row and run "
          "the blind read (references/continuity.md, section 6).")
    print("%d error(s), %d warning(s)." % (len(errors), len(warns)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
