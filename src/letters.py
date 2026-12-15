"""Latin and Greek letters beyond the basic alphabets: U+00C0..U+024F,
U+0370..U+03FF and U+1E00..U+1EFF.

New letters are centre lines for the round marker, mostly the hand letters of
hands.py with a bar, hook, curl, horn or ligature, stroked with the hands' own
nib and proportion. Accented letters follow their full canonical
decomposition: one base letter and a stack of marks. A single mark sits over
the anchor; further marks stack closer and flatter, a Vietnamese tone
mark stands beside the circumflex, and the Greek tonos goes between the dots
of the dialytika. Every target is listed here, so nothing depends on which
characters an earlier module happened to map.
"""

import unicodedata as ud

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

import strokes
from hands import ALPHA, FIG, GREEK, MATCH, SHAPE
from ink import Ink, repeat
from marker import dab, merge, pen
from operators import circle

SOURCE = "Marker / letters"
NIB = 96  # hands.sketch at text size
XH = 470

# Every code point of the three blocks that the font maps.
TARGETS = """C0-180 188 190 192 195 199-19B 19E 1A0-1A1 1A5 1AA-1AB 1AD 1AF-1B0 1B5
1BA-1BB 1BE 1C0-1C3 1DE-1DF 1F0 1FA-1FF 218-21B 221 228-229 234-237 37E 384-38A
38C 38E-3A1 3A3-3CE 3D0-3D2 3D5-3D6 3D8-3E1 3F0-3F1 3F4-3F6 1E00-1EF9"""


def targets():
    for r in TARGETS.split():
        a, _, z = r.partition("-")
        yield from range(int(a, 16), int(z or a, 16) + 1)


# --- marks -------------------------------------------------------------------

# Text-size marks for precomposed letters.
TOP = {
    0x300: pen("M-65 108 L71 -10", 68),
    0x301: pen("M-66 -5 L81 119", 68),
    0x302: pen("M-116 5 L-3 123 L116 7", 64),
    0x303: pen("M-143 22 C-65 164 64 -19 142 86", 62),
    0x304: pen("M-121 71 Q-4 64 128 78", 65),
    0x306: pen("M-112 113 C-100 -23 92 -21 123 119", 61),
    0x307: dab(0, 45, 57),
    0x308: dab(-101, 47, 51) + dab(101, 58, 51),
    0x309: pen("M-62 92 C-12 190 148 108 4 -4", 62),
    0x30A: circle(78, 75, 53),
    0x30B: repeat(pen("M0 4 L66 139", 62), 2, 125),
    0x30C: pen("M-119 106 L-6 -5 L126 112", 64),
}
DIALYTIKA_TONOS = dab(-118, 47, 51) + dab(118, 58, 51) + pen("M-26 0 L34 142", 62)
ATTACHED = {
    0x327: pen(strokes.CEDILLA, 66),
    0x328: pen(strokes.OGONEK, 66),
    0x323: dab(0, -95, 57),
}
BELOW = (0x324, 0x325, 0x326, 0x32D, 0x32E, 0x330, 0x331)  # drawn by diacritics
TONES = (0x300, 0x301, 0x309)  # Vietnamese marks that sit beside a circumflex


# --- centre lines --------------------------------------------------------------


def path(ch):
    return (ALPHA | FIG | GREEK)[MATCH.get(ch, ch)]


def shift(d, x=0, y=0, a=1, e=1):
    """Affine copy of a centre line: (a*X + x, e*Y + y)."""
    p, sp = Ink(), SVGPathPen(None, ntos=lambda v: f"{round(v, 1):g}")
    parse_path(d, TransformPen(p, (a, 0, 0, e, x, y)))
    p.replay(sp)
    return sp.getCommands()


def curl(x, y=120):
    """An open loop on the right of a stem foot, as in the Latin curl letters."""
    return (
        f"C{x} {y - 50} {x + 40} {y - 160} {x + 140} {y - 160} C{x + 250} {y - 160} {x + 290} {y - 20} "
        f"{x + 220} {y + 70} C{x + 150} {y + 150} {x + 60} {y + 60} {x + 96} {y - 40} "
        f"C{x + 120} {y - 110} {x + 190} {y - 200} {x + 280} {y - 250}"
    )


def horn(x, y, s=1):
    return (
        f"M{x} {y} C{x + 80 * s} {y + 4 * s} {x + 132 * s} {y + 40 * s} {x + 112 * s} {y + 150 * s}"
    )


EZH = "M88 456 C196 449 332 455 432 463 C356 382 278 311 203 247 C364 251 458 152 441 21 C416 -170 182 -262 58 -152"
GLOTTAL = "M70 585 C112 790 499 750 439 559 C405 452 247 430 241 300 C238 200 241 104 240 12"
LONG_S = "M425 746 C177 766 216 561 206 349 C202 221 212 79 195 -28"
STIGMA = "M520 452 C430 472 330 470 262 446 C122 396 64 252 112 139 C153 27 411 76 389 -69 C379 -138 282 -178 182 -170"
SAMPI = "M70 452 C300 440 458 236 476 -210 M290 318 L120 100 M410 130 L250 -84"
KOPPA = "M170 470 C130 380 105 300 84 238 C200 238 330 240 444 246 C400 110 360 -40 320 -196"

# Letters with bars, hooks, tails and curls: (centre line, proportion key, sidebearings)
NEW = {
    0xC6: (
        "M34 20 C160 300 290 520 398 694 C520 702 640 700 770 688 M400 690 C410 480 398 230 418 30 "
        "C540 22 660 30 776 30 M128 246 L404 256 M414 362 C520 360 612 372 726 372",
        "E",
        (50, 45),
    ),
    0xE6: (
        path("a").split(" M")[0]
        + " M409 425 C392 300 394 140 418 40 M412 226 C500 250 770 312 748 392 "
        "C726 470 592 494 520 436 C450 380 420 300 420 210 C420 60 520 -10 640 15 C700 28 750 50 790 85",
        "e",
        (35, 38),
    ),
    0x152: (
        "M430 692 C206 744 74 560 82 360 C92 140 220 4 420 18 M432 696 C428 480 420 240 430 20 "
        "M430 692 C560 704 680 700 800 688 M432 24 C560 18 690 30 806 30 M444 362 C560 360 650 372 760 372",
        "E",
        (55, 45),
    ),
    0x153: (
        "M296 465 C410 456 444 345 432 192 C422 72 350 8 260 15 C130 24 72 128 92 260 C112 382 190 472 296 465 Z "
        "M436 226 C520 250 780 312 760 392 C738 470 602 494 530 436 C462 380 436 300 436 210 "
        "C436 60 530 -10 650 15 C710 28 760 50 800 85",
        "e",
        (50, 38),
    ),
    0xD0: (path("D") + " M20 362 L282 368", "D", (40, 57)),
    0x111: (path("d") + " M306 636 L572 644", "d", (50, 40)),
    0xDE: (
        "M108 18 C110 260 104 500 112 708 M114 560 C300 600 496 520 480 380 C462 220 260 200 118 236",
        "P",
        (74, 46),
    ),
    0x126: (path("H") + " M30 562 L716 570", "H", (40, 40)),
    0x138: (path("κ"), "κ", (75, 39)),
    0x149: ("M76 722 Q85 623 25 576 " + shift(path("n"), 150), "n", (40, 43)),
    0x14A: (
        "M102 18 C110 250 100 500 98 706 M102 500 C210 690 560 760 602 560 C626 420 612 120 604 -40 "
        "C596 -170 486 -220 394 -168",
        "N",
        (78, 66),
    ),
    0x14B: (
        path("n").replace(
            "C443 406 373 219 444 17", "C443 406 432 160 434 -60 C436 -198 352 -256 262 -206"
        ),
        "n",
        (68, 43),
    ),
    0x166: (path("T") + " M170 360 L520 366", "T", (39, 23)),
    0x167: (path("t") + " M80 236 L360 244", "t", (38, 40)),
    0x17F: (LONG_S, "f", (60, 20)),
    0x180: (path("b") + " M20 616 L262 620", "b", (40, 48)),
    0x188: (
        path("c").replace("M414 416", "M396 428") + " M396 428 C410 560 500 630 582 572",
        "c",
        (48, 20),
    ),
    0x190: (shift(GREEK["ε"], 20, -10, 1.32, 1.62), "ε", (52, 40)),
    0x192: (
        "M520 694 C330 772 280 610 270 400 C262 210 262 20 214 -110 C178 -214 96 -228 40 -168 M120 446 L414 462",
        "f",
        (30, 30),
    ),
    0x195: (
        "M98 737 C128 523 96 227 97 16 M102 251 C149 379 285 531 380 441 C434 391 384 168 424 74 "
        "C462 -10 580 -10 628 74 C664 140 664 320 640 470",
        "h",
        (75, 40),
    ),
    0x199: (
        "M107 16 C110 250 104 480 124 604 C142 712 240 760 340 706 "
        "M433 472 C359 385 248 280 115 216 M270 306 C335 209 405 130 450 12",
        "k",
        (75, 39),
    ),
    0x19A: (path("l") + " M18 384 L226 388", "l", (40, 40)),
    0x19B: (path("λ") + " M60 588 L318 704", "λ", (55, 50)),
    0x19E: (
        path("n").replace("C443 406 373 219 444 17", "C443 406 430 150 438 -230"),
        "n",
        (68, 43),
    ),
    0x1A5: (
        "M108 -238 C126 -38 104 250 106 560 C108 690 230 740 330 680 "
        "M113 340 C279 513 471 509 448 225 C436 67 310 5 124 48",
        "p",
        (71, 48),
    ),
    0x1AA: (
        "M240 500 C80 490 40 700 160 736 C300 776 320 600 240 500 C228 380 238 160 240 20 "
        "C242 -112 316 -196 424 -168",
        "l",
        (50, 50),
    ),
    0x1AB: (
        path("t") + " M221 34 C300 20 330 -40 302 -100 C276 -152 206 -160 160 -120",
        "t",
        (38, 40),
    ),
    0x1AD: (
        "M221 34 C226 230 214 470 236 560 C254 640 330 660 390 610 M56 427 C164 410 278 442 374 421",
        "t",
        (38, 30),
    ),
    0x1B5: (path("Z") + " M150 360 L560 372", "Z", (48, 38)),
    0x1BA: (
        EZH.replace(
            "C416 -170 182 -262 58 -152",
            "C430 -150 300 -236 196 -240 C70 -244 24 -130 110 -96 C210 -56 300 -190 430 -270",
        ),
        "ε",
        (50, 40),
    ),
    0x1BB: (path("2") + " M72 330 L520 344", "2", (50, 50)),
    0x1BE: (shift(GLOTTAL, 0, 470, 0.85, -0.62) + " M110 330 L320 336", "", (50, 50)),
    0x1C0: ("M110 720 L112 -200", "", (80, 80)),
    0x1C1: ("M110 720 L112 -200 M290 720 L292 -200", "", (80, 80)),
    0x1C2: ("M200 720 L202 -200 M40 380 L360 384 M40 180 L360 184", "", (50, 50)),
    0x1C3: ("M110 720 C112 520 110 360 112 180 M111 22 L111 23", "", (80, 80)),
    0x221: (
        path("d").replace("C439 521 399 196 451 15", "C439 521 430 260 440 120 " + curl(440)),
        "d",
        (50, 30),
    ),
    0x234: ("M125 751 C129 503 117 280 117 120 " + curl(117), "l", (80, 40)),
    0x235: (
        path("n").replace("C443 406 373 219 444 17", "C443 406 434 260 434 120 " + curl(434)),
        "n",
        (68, 30),
    ),
    0x236: (
        "M207 622 C208 438 230 260 230 120 " + curl(230) + " M56 427 C164 410 278 442 374 421",
        "t",
        (38, 40),
    ),
    0x1E9C: (LONG_S + " M80 236 L340 460", "f", (40, 30)),
    0x1E9D: (LONG_S + " M80 560 L330 572", "f", (40, 30)),
    0x1E9E: (
        "M110 18 C110 300 100 520 130 640 C170 740 330 736 500 700 C430 600 370 510 318 440 "
        "C520 430 620 330 600 200 C580 50 420 -20 250 40",
        "B",
        (90, 41),
    ),
    0x1E9F: (path("δ"), "δ", (50, 50)),
    # Greek
    0x3D0: (
        "M300 390 C460 330 470 90 340 26 C230 -26 110 40 96 210 C84 380 70 560 110 660 "
        "C150 760 270 776 350 716 C440 650 420 520 330 476 C270 446 190 436 100 444",
        "β",
        (55, 45),
    ),
    0x3D2: (
        "M60 608 C110 700 220 690 270 560 L346 355 M632 608 C582 700 472 690 422 560 L346 355 "
        "M346 355 C331 227 357 101 345 22",
        "Υ",
        (40, 40),
    ),
    0x3D8: (path("O") + " M400 9 L404 -220", "O", (62, 58)),
    0x3D9: (path("o") + " M254 15 L258 -230", "o", (53, 53)),
    0x3DA: (shift(STIGMA, 10, 30, 1.25, 1.45), "ς", (50, 40)),
    0x3DB: (STIGMA, "ς", (50, 40)),
    0x3DE: (
        "M200 704 C160 600 110 470 74 376 C230 378 390 384 540 392 C490 270 440 140 400 4",
        "",
        (50, 50),
    ),
    0x3DF: (KOPPA, "", (50, 50)),
    0x3E0: ("M58 696 C400 690 640 420 650 -10 M390 528 L148 198 M560 270 L330 -8", "", (40, 40)),
    0x3E1: (SAMPI, "", (40, 40)),
    0x3F6: (shift(GREEK["ϵ"], 0, 0, -1), "ϵ", (50, 50)),
}


NEW[0x110] = NEW[0xD0]


def nib(ch):
    return NIB * (0.956 if ch and ch in "eεξβωϑΦΘϖgB8" else 0.97 if ch in ("m", "M", "W") else 1)


def stroke(d, ch=""):
    return pen(d, nib(ch)).xf(a=SHAPE.get(ch, 1))


def install(b):
    def drawn(ch):
        """A handwritten glyph of this book, or of this module."""
        if ord(ch) not in b.c:
            return None
        g = b.g.get(b.c[ord(ch)])
        return g if g and g.origin.startswith("Marker") else None

    def put(u, p, w, accent, origin=SOURCE, ic=0):
        n = b.set(chr(u), p, w, origin, ic, accent)
        for t in b.feats.values():  # no script or dotless forms inherited
            t.pop(n, None)

    def place(u, p, l, r, accent=None):
        p = p.move(l - p.box[0])
        if accent is None:
            body = [c for c in p.parts() if c.box[1] < 300 and c.box[3] > 200] or [p]
            accent = (min(c.box[0] for c in body) + max(c.box[2] for c in body)) / 2
        put(u, p, round(p.width + l + r), accent)

    def todo(u):
        return u not in b.c or not drawn(chr(u))

    # 1. New letters drawn from centre lines. Eth and D with stroke share a drawing.
    for u, (d, ch, (l, r)) in NEW.items():
        if todo(u):
            place(u, stroke(d, ch), l, r)

    # 2. Letters assembled from existing hand letters.
    def beside(u, *chs, gap=0):
        if not todo(u):
            return
        p, x = Ink(), 0
        for ch in chs:
            g = drawn(ch)
            p += g.outline.move(x)
            x += g.width + gap
        put(u, p, x - gap, x / 2)

    beside(0x132, "I", "J", gap=-40)
    beside(0x133, "i", "j", gap=-30)
    for u, ch, x, y in [(0x13F, "L", 270, 360), (0x140, "l", 250, 380)]:  # middle dot
        if todo(u):
            g = drawn(ch)
            place(u, g.outline + dab(g.outline.box[0] + x, y, 62), g.outline.box[0], 60, g.accent)
    if todo(0x1E9A):  # a with right half ring
        g = drawn("a")
        ring = pen("M-10 0 C56 0 82 40 82 80 C82 124 50 158 -10 158", 62)
        place(
            0x1E9A,
            g.outline + ring.move(g.outline.box[2] - 40, g.outline.box[3] + 50),
            g.outline.box[0],
            40,
            g.accent,
        )
    if todo(0x387):  # ano teleia: a dot at the top of the lower case
        place(0x387, dab(0, 420, 62), 70, 70)
    if todo(0x37E):
        g = drawn(";")
        place(0x37E, g.outline, g.outline.box[0], g.width - g.outline.box[2], g.accent)
    for u, m in [(0x384, TOP[0x301]), (0x385, DIALYTIKA_TONOS)]:
        if todo(u):
            place(u, m.move(y=XH + 61 - m.box[1]), 50, 50)

    # 3. Horned letters: the horn grows from the right shoulder, in glyph units.
    HORN = {"O": (641, 600, 1), "o": (395, 410, 0.8), "U": (628, 690, 1), "u": (436, 452, 0.8)}

    # 4. Everything else is a base letter and its marks.
    def compose(u):
        base, *marks = ud.normalize("NFD", chr(u))
        g = drawn(base)
        if g is None or not marks:
            return
        p, w = g.outline, g.width
        ax = g.accent if g.accent is not None else w / 2
        upper = base.isupper()
        if base in "ij" and any(ord(m) in TOP for m in marks):
            p = drawn("ıȷ"[base == "j"]).outline
        top, low = p.box[3], p.box[1]
        stack = []
        for m in map(ord, marks):
            if m == 0x31B:
                x, y, s = HORN[base]
                p = merge(p, pen(horn(x, y, s), nib(base) * 0.85))
                w = max(w, p.box[2] + 30)
            elif m in ATTACHED:
                if m == 0x323:
                    # Clear the sloping descender of y on its right.
                    x, y = (w * 0.72, -125) if base == "y" else (ax, low - 95)
                    q = ATTACHED[m].center(x, y)
                else:
                    q = ATTACHED[m].center(w * 0.56).move(y=low + 13)
                p = merge(p, q)
                low = min(low, q.box[1])
            elif m in BELOW:
                q = b[chr(m)].outline
                q = q.center(ax).move(y=low - 40 - q.box[3])
                p, low = p + q, q.box[1]
            elif m in TOP:
                stack.append(m)
            else:
                raise ValueError(f"U+{u:04X}: no mark for U+{m:04X}")
        if upper and base in "ΑΕΗΙΟΥΩ" and stack == [0x301]:
            # Capital tonos goes before the letter. Tuck it into the
            # white space over the diagonal of alpha or the bowl of omicron.
            pad = {"Α": 5, "Ο": 108, "Ω": 126}.get(base, 192)
            tonos = pen("M42 594 L117 753", 66)
            p, w, ax = p.move(pad) + tonos, w + pad, ax + pad
            stack.clear()
        if stack == [0x308, 0x301] and "GREEK" in ud.name(base):
            stack = ["dialytika"]
        placed = []
        for k, m in enumerate(stack):
            q = DIALYTIKA_TONOS if m == "dialytika" else TOP[m]
            if upper and len(stack) > 1:  # keep stacks on capitals inside the ascent
                q = q.xf(a=0.9, d=0.72)
            elif k:  # later marks are flatter and closer
                q = q.xf(d=0.86)
            if k and stack[k - 1] == 0x302 and m in TONES:
                # The tone stands at the right arm of the circumflex; centre the pair.
                hat = placed[-1]
                q = q.move(hat.box[2] - 18 - q.box[0], hat.box[1] + 0.45 * hat.height - q.box[1])
                dx = (q.box[2] - hat.box[2]) / 2
                placed[-1], q = hat.move(-dx), q.move(-dx)
            else:
                if k:
                    y = placed[-1].box[3] + (22 if upper else 34)
                else:
                    y = top + 61 - (22 if upper and len(stack) > 1 else 0)
                q = q.center(ax).move(y=y - q.box[1])
            placed.append(q)
        for q in placed:
            p += q
        # Marks wider than a narrow letter widen it rather than touch its neighbours.
        if len(stack) > 1 or stack == ["dialytika"]:
            over = max(
                0, 12 - min(q.box[0] for q in placed), max(q.box[2] for q in placed) - w + 12
            )
            p, w, ax = p.move(over), w + 2 * over, ax + over
        put(u, p, w, ax, "Marker / accented", g.ic)

    for u in targets():
        if todo(u):
            compose(u)
    missing = [f"U+{u:04X}" for u in targets() if todo(u)]
    assert not missing, missing
