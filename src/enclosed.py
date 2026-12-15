"""Numbered items and letter badges made from the handwriting masters."""

import string

from ink import AXIS, Ink
from marker import hollow, pen
from operators import circle


def install(b):
    def put(cp, p, w):
        b.set(chr(cp), p.center(w / 2, AXIS), w, "Marker / enclosed")

    def label(text, sans=False):
        # Fit the whole inscription, preserving a common baseline for pairs.
        p = Ink()
        for ch in text:
            key = chr(0x1D7E2 + int(ch)) if sans else ch
            glyph = b[key]
            master = b[b.feats["ssty"][b.n(key)][0]] if ch.isdigit() else glyph
            left = p.box[2] + 52 if p.value else 0
            p += master.outline.move(left - master.outline.box[0])
        return p

    ring = circle(349, 351, 65)
    disc = max(ring.parts(), key=lambda c: abs(c.area())).orient()
    double = circle(394, 396, 53) + circle(294, 296, 50)
    left = pen("M-263 370 C-467 234 -461 -222 -268 -367", 67)
    brackets = left + left.rotate(180)

    def badge(cp, text, style="ring", sans=False):
        p = label(text, sans)
        if style == "brackets":
            inner = p.fit(min(495, p.width * 0.66), min(536, p.height * 0.67))
            put(cp, brackets + inner.center(0, 0), 1000)
        elif style == "period":
            p = p.fit(min(540, p.width * 0.75), 565)
            point = b["."].outline.fit(104, 104)
            put(cp, p + point.move(p.box[2] + 66 - point.box[0], p.box[1] - point.box[1]), 858)
        else:
            # Leave clear corners inside the ring even on M, W and two digits.
            width = 428 if len(text) > 1 else 367
            height = 362 if len(text) > 1 else 423
            if style == "double":
                width, height = 352, 319
            p = p.fit(min(width, p.width * 0.69), min(height, p.height * 0.69)).center(0, 0)
            if style == "negative":
                put(cp, hollow(disc, p), 866)
            elif style == "double":
                put(cp, double + p, 940)
            else:
                put(cp, ring + p, 866)

    for start, count, first, style in [
        (0x2460, 20, 1, "ring"),
        (0x2474, 20, 1, "brackets"),
        (0x2488, 20, 1, "period"),
        (0x24EA, 1, 0, "ring"),
        (0x24EB, 10, 11, "negative"),
        (0x24F5, 10, 1, "double"),
        (0x24FF, 1, 0, "negative"),
        (0x2776, 10, 1, "negative"),
        (0x2780, 10, 1, "ring"),
        (0x278A, 10, 1, "negative"),
    ]:
        for i in range(count):
            badge(start + i, str(first + i), style, sans=start >= 0x2780)
    for i, ch in enumerate(string.ascii_lowercase):
        badge(0x249C + i, ch, "brackets")
        if ch != "s":  # The AMS circled S already lives in textmarks.
            badge(0x24B6 + i, ch.upper())
        badge(0x24D0 + i, ch)

    blank = b["b"].outline
    put(0x2422, blank.union(pen("M-11 548 L222 621", 64)), 660)
    put(0x2423, pen("M-282 58 L-278 -114 L281 -108 L284 65", 65), 740)
