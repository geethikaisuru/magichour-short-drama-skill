#!/usr/bin/env python3
"""Look backward and forward through a rendered film before changing any shot in it.

Makes the sheets the continuity check reads (references/continuity.md).
  strip.jpg          one frame from the middle of each shot, in film order (the "now" row of a storyboard)
  joins.jpg          every cut in range, with the outgoing shot's last frames beside the incoming shot's first frames
  shot_NN_A-B.jpg    a contact sheet of each shot, with the film frame number on every tile
  shots.md           the shot list with number, film frames, seconds and length

Usage:
  python film_sheets.py FILM.mp4 [--from F] [--to F] [--context 1] [--cuts 0,183,232,...]
         [--out DIR] [--per-shot 8] [--thumb 240] [--threshold 3]

Needs Python with opencv-python and numpy. PySceneDetect is optional and only used when --cuts is not given.

Frame numbers are film frames counted from 0 by decoding the file in order, so they match ffmpeg's.
Cuts come from --cuts (the first frame of every shot) when given, else from PySceneDetect's adaptive
detector. Pass --cuts from your edit list whenever you have one. A shot that starts on the previous
shot's last frame makes a cut no detector can see, and a soft dissolve hides one too.
--from and --to pick the shots being changed. --context adds that many whole shots on each side
(default 1), because a change is judged against its neighbours, never alone.
Shot numbers count only the cuts the tool knows about. Quote film frames, which do not change.
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

BAND = 24          # label band under each tile, px
GAP = 6            # gap between tiles, px
CUT_BAR = 10       # red bar between the two sides of a cut, px


def count_frames(path):
    cap = cv2.VideoCapture(str(path))
    n = 0
    while cap.grab():
        n += 1
    cap.release()
    return n


def detect_cuts(path, threshold):
    try:
        from scenedetect import AdaptiveDetector, detect
    except ImportError:
        sys.exit("PySceneDetect isn't installed. Pass the shot start frames with --cuts 0,183,232,...")
    scenes = detect(str(path), AdaptiveDetector(adaptive_threshold=threshold, min_scene_len=6))

    def frame_of(tc):
        return int(tc.frame_num) if hasattr(tc, "frame_num") else tc.get_frames()

    starts = [frame_of(s) for s, _ in scenes]
    total = frame_of(scenes[-1][1]) if scenes else None
    return (starts or [0]), total


def label(tile, text, width):
    band = np.full((BAND, width, 3), 24, np.uint8)
    cv2.putText(band, text, (5, BAND - 7), cv2.FONT_HERSHEY_SIMPLEX, 0.48, (235, 235, 235), 1, cv2.LINE_AA)
    return np.vstack([tile, band])


def row(tiles, gap=GAP, bar_after=None):
    parts = []
    for i, t in enumerate(tiles):
        parts.append(t)
        if i < len(tiles) - 1:
            if bar_after is not None and i == bar_after:
                bar = np.zeros((t.shape[0], CUT_BAR, 3), np.uint8)
                bar[:, :] = (40, 40, 220)
                parts.append(bar)
            else:
                parts.append(np.full((t.shape[0], gap, 3), 255, np.uint8))
    return np.hstack(parts)


def stack(rows, gap=GAP):
    width = max(r.shape[1] for r in rows)
    out = []
    for i, r in enumerate(rows):
        if r.shape[1] < width:
            r = np.hstack([r, np.full((r.shape[0], width - r.shape[1], 3), 255, np.uint8)])
        out.append(r)
        if i < len(rows) - 1:
            out.append(np.full((gap, width, 3), 255, np.uint8))
    return np.vstack(out)


def spaced(a, b, n):
    if b - a + 1 <= n:
        return list(range(a, b + 1))
    return sorted({int(round(a + (b - a) * i / (n - 1))) for i in range(n)})


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter, description=__doc__)
    ap.add_argument("film")
    ap.add_argument("--from", dest="first", type=int, default=None, help="first film frame of the part being changed")
    ap.add_argument("--to", dest="last", type=int, default=None, help="last film frame of the part being changed")
    ap.add_argument("--context", type=int, default=1, help="whole shots to add on each side (default 1)")
    ap.add_argument("--cuts", default=None, help="first frame of every shot, comma separated (0 is added)")
    ap.add_argument("--out", default=None, help="output folder (default: sheets_<film name> beside the film)")
    ap.add_argument("--per-shot", type=int, default=8, help="tiles per shot sheet (default 8)")
    ap.add_argument("--thumb", type=int, default=None, help="tile width in px (default 240 for tall frames, 360 for wide frames)")
    ap.add_argument("--threshold", type=float, default=3.0, help="PySceneDetect adaptive threshold (default 3)")
    a = ap.parse_args()

    film = Path(a.film)
    if not film.exists():
        sys.exit("No such file: %s" % film)
    cap = cv2.VideoCapture(str(film))
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap.release()
    if not w or not h:
        sys.exit("Can't read %s." % film)

    if a.cuts:
        starts = sorted({0} | {int(x) for x in a.cuts.replace(" ", "").split(",") if x})
        total = count_frames(film)
        source = "--cuts"
    else:
        starts, total = detect_cuts(film, a.threshold)
        total = total or count_frames(film)
        source = "PySceneDetect's adaptive detector, threshold %g (check them against the edit)" % a.threshold
    starts = [s for s in starts if s < total]
    shots = [(i + 1, s, (starts[i + 1] - 1) if i + 1 < len(starts) else total - 1) for i, s in enumerate(starts)]

    lo = a.first if a.first is not None else 0
    hi = a.last if a.last is not None else total - 1
    hit = [i for i, (_, s, e) in enumerate(shots) if e >= lo and s <= hi]
    if not hit:
        sys.exit("No shot overlaps frames %d to %d (the film has %d frames)." % (lo, hi, total))
    i0, i1 = max(0, hit[0] - a.context), min(len(shots) - 1, hit[-1] + a.context)
    sel = shots[i0:i1 + 1]
    changed = {shots[i][0] for i in hit}

    tw = a.thumb or (240 if h >= w else 360)
    th = int(round(tw * h / w))

    want = set()
    for _, s, e in sel:
        want.add((s + e) // 2)
        want.update(spaced(s, e, a.per_shot))
    for (_, s1, e1), (_, s2, e2) in zip(sel, sel[1:]):
        want.update({max(s1, e1 - 6), e1, s2, min(e2, s2 + 6)})

    frames = {}
    cap = cv2.VideoCapture(str(film))
    top = max(want)
    n = 0
    while n <= top:
        ok = cap.grab()
        if not ok:
            break
        if n in want:
            ok, img = cap.retrieve()
            if ok:
                frames[n] = cv2.resize(img, (tw, th), interpolation=cv2.INTER_AREA)
        n += 1
    cap.release()
    blank = np.full((th, tw, 3), 60, np.uint8)

    def tile(f, text):
        return label(frames.get(f, blank), text, tw)

    out = Path(a.out) if a.out else film.parent / ("sheets_" + film.stem)
    out.mkdir(parents=True, exist_ok=True)
    tag = lambda k: ("S%d*" % k) if k in changed else ("S%d" % k)

    # strip: one frame per shot
    strip = row([tile((s + e) // 2, "%s %d-%d" % (tag(k), s, e)) for k, s, e in sel])
    cv2.imwrite(str(out / "strip.jpg"), strip, [cv2.IMWRITE_JPEG_QUALITY, 90])

    # joins: both sides of every cut
    rows = []
    for (k1, s1, e1), (k2, s2, e2) in zip(sel, sel[1:]):
        a1, b2 = max(s1, e1 - 6), min(e2, s2 + 6)
        rows.append(row([tile(a1, "%s f%d" % (tag(k1), a1)), tile(e1, "%s last f%d" % (tag(k1), e1)),
                         tile(s2, "%s first f%d" % (tag(k2), s2)), tile(b2, "%s f%d" % (tag(k2), b2))],
                        bar_after=1))
    if rows:
        cv2.imwrite(str(out / "joins.jpg"), stack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90])

    # one contact sheet per shot
    cols = 4
    for k, s, e in sel:
        fs = spaced(s, e, a.per_shot)
        tiles = [tile(f, "%s f%d %.2fs" % (tag(k), f, f / fps)) for f in fs]
        grid = [row(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
        cv2.imwrite(str(out / ("shot_%02d_%d-%d.jpg" % (k, s, e))), stack(grid), [cv2.IMWRITE_JPEG_QUALITY, 90])

    lines = ["# Shots in %s" % film.name, "",
             "%d frames at %g fps, %dx%d. Cuts from %s. Shots marked * overlap frames %d to %d; the rest are "
             "context." % (total, fps, w, h, source, lo, hi), "",
             "| Shot | Film frames | Seconds | Length |", "|---|---|---|---|"]
    for k, s, e in sel:
        lines.append("| %s | %d-%d | %.2f-%.2f | %d frames, %.2f s |"
                     % (tag(k), s, e, s / fps, (e + 1) / fps, e - s + 1, (e - s + 1) / fps))
    (out / "shots.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\n".join(lines))
    print("\nSheets in %s: strip.jpg, joins.jpg and %d shot sheets." % (out, len(sel)))
    if len(frames) < len(want):
        print("WARN  %d of %d frames couldn't be read." % (len(want) - len(frames), len(want)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
