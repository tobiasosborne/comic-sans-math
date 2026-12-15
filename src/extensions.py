"""White delimiters, technical bracket pieces, stretchable marks and overlays."""

from fences import HEIGHTS, crop, fence
from ink import AXIS, RULE, rect, repeat
from marker import dab, merge, pen
from operators import circle
from scribbles import star
from stretch import arrow


def white_brackets(b):
    for pair in ("❲❳", "⦃⦄", "⦅⦆"):
        rows = [[], []]
        for i, h in enumerate(HEIGHTS):
            k = (h - 1040) / 3220
            nib = 72 + 18 * k
            a = (h - nib) / 2
            w = 235 + 173 * k
            if pair[0] == "❲":
                p = pen(f"M{w} {a} L0 {a - w} Q14 0 0 {w - a} L{w} {-a}", nib)
            elif pair[0] == "⦃":
                brace = fence("{", h)
                x = brace.box[2] - 47
                p = merge(brace, pen(f"M{x} {a} Q{x - 9} 0 {x} {-a}", nib * 0.87))
            else:
                p = pen(
                    f"M{w} {a} C{-w * 0.49} {a * 0.55} {-w * 0.55} {-a * 0.58} {w} {-a} "
                    f"C{w * 0.41} {-a * 0.58} {w * 0.46} {a * 0.62} {w} {a} Z",
                    nib,
                )
            p = p.fit(h=h)
            advance = round(p.width + 122)
            for j, ch in enumerate(pair):
                n = b.n(ch)
                q = p.xf(a=-1 if j else 1).center(advance / 2, AXIS)
                key = b.set(n if not i else f"{n}.s{i}", q, advance, "Marker / white bracket")
                rows[j].append((key, h))
        for ch, sizes in zip(pair, rows):
            b.variants(ch, sizes)


def pieces(b):
    # Crop the same master for the Unicode technical pieces and for math
    # assemblies. Flat cuts give the repeaters constant width at both joins.
    for pair, kind in [("⎛⎞", "("), ("⎡⎤", "["), ("⎧⎫", "{")]:
        p = fence(kind, 4260, True)
        p = p.move(y=-p.box[1])
        for j, ch in enumerate(pair):
            q = p.xf(a=1 - 2 * j)
            width = 670 if kind == "{" else round(q.width + 115)
            q = q.center(width / 2)
            spans = (
                [(3050, 4260), (1650, 2610), (0, 1210)]
                if kind == "{"
                else [(2350, 4260), (1710, 2550), (0, 1910)]
            )
            for k, (lo, hi) in enumerate(spans):
                z = crop(q, -100, lo, width + 100, hi).move(y=-lo)
                if kind == "{":
                    # Align the straight side of both curly brackets to x=335.
                    edge = crop(q, -100, 1020, width + 100, 1110)
                    z = z.move(335 - (edge.box[0] + edge.box[2]) / 2)
                    if j == 0 and k == 0:
                        ext = crop(q, -100, 875, width + 100, 1440).center(335).move(y=-875)
                        b.set("⎪", ext, width, "Marker / brace extender")
                b.set(chr(ord(ch) + k), z, width, "Marker / bracket piece")
    b.set("⎮", rect(290, 0, 410, 950), 700, "Marker / integral extender")
    b.set("⎯", rect(0, AXIS - RULE / 2, 540, AXIS + RULE / 2), 540, "Marker / horizontal extender")
    for j, ch in enumerate("⎰⎱"):
        p = pen("M242 506 C26 482 0 369 0 178 V-178 C0 -388 -64 -496 -242 -506", 91)
        b.set(ch, p.xf(a=1 - 2 * j).center(335, AXIS), 670, "Marker / brace section")
        parts = []
        for i, part in enumerate(("⎭⎪⎧", "⎩⎪⎫")[j]):
            parts.append(
                (
                    b.n(part),
                    int(i == 1),
                    180 if i else 0,
                    180 if i < 2 else 0,
                    round(b[part].outline.height),
                )
            )
        b.variants(ch, [(ch, round(p.height))], parts=parts)


def horizontal(b):
    for ch, y in [("_", -140), ("‾", 666)]:
        n = b.set(ch, rect(0, y, 540, y + RULE), 540, "Marker / horizontal rule")
        b.variants(ch, [(n, 540)], False, [(n, 0, 0, 510, 540), (n, 1, 510, 510, 540)])

    for ch in "⎴⎵⏜⏝⏠⏡":
        top = ch in "⎴⏜⏠"
        n = b.n(ch)
        sizes = []
        for i, w in enumerate((640, 1000, 1500, 2100, 2900, 3900)):
            h = 153 + 20 * i
            if ch in "⎴⎵":
                d = f"M34 0 V{h} H{w - 34} V0"
            elif ch in "⏜⏝":
                r = min(800, w * 0.46)
                d = f"M34 0 Q{r * 0.37} {h} {r} {h} H{w - r} Q{w - r * 0.37} {h} {w - 34} 0"
            else:
                d = f"M34 0 L{h} {h} H{w - h} L{w - 34} 0"
            p = pen(d, 68, 0).xf(d=1 if top else -1, y=652 if top else -121)
            z = b.set(n if not i else f"{n}.s{i}", p, w, "Marker / wide bracket")
            sizes.append((z, w))
        parts = []
        if ch not in "⏠⏡":
            for j, (lo, hi) in enumerate([(0, 1410), (1410, 2490), (2490, 3900)]):
                q = crop(p, lo, -1100, hi, 1200).move(-lo)
                part = b.set(f"{n}.part{j}", q, hi - lo, "Marker / wide bracket piece")
                parts.append((part, int(j == 1), 300 if j else 0, 300 if j < 2 else 0, hi - lo))
        b.variants(ch, sizes, False, parts)


def accents(b):
    for ch in "̰⃬⃭⃮⃯⃐⃑":
        n = b.n(ch)
        sizes = []
        for i, w in enumerate((440, 875, 1350, 1850, 2600, 3600)):
            if ch == "̰":
                a = w * 0.47
                h = 143 + 30 * i
                p = (
                    pen(f"M{-a} 0 C{-a * 0.46} {h} {a * 0.47} {-h} {a} 4", 61)
                    .fit(w)
                    .center(w / 2, -173)
                )
            else:
                barb = pen("M184 136 Q115 59 32 0", 64)
                if ch in "⃬⃭":
                    barb = barb.xf(d=-1)
                if ch in "⃮⃯":
                    barb = merge(barb, barb.xf(d=-1))
                p = merge(barb, rect(32, -32, w, 32))
                if ch in "⃬⃯⃑":
                    p = p.xf(a=-1, x=w)
                p = p.move(y=-222 if ch in "⃮⃯" else 790 if ch in "⃬⃭" else 650)
            ax = w / 2 if i else -250
            key = b.set(
                n if not i else f"{n}.s{i}",
                p.center(ax),
                w if i else 0,
                "Marker / wide accent",
                accent=ax,
            )
            sizes.append((key, w))
        parts = []
        if ch in "⃮⃯":
            ext = b.set("underArrow.ext", rect(0, -254, 570, -190), 570, "Marker / under arrow")
            parts = (
                [(sizes[1][0], 0, 0, 516, 875), (ext, 1, 516, 516, 570)]
                if ch == "⃮"
                else [(ext, 1, 516, 516, 570), (sizes[1][0], 0, 516, 0, 875)]
            )
        b.variants(ch, sizes, False, parts)

    def put(ch, p, y=AXIS):
        b.set(ch, p.center(-250, y), 0, "Marker / overlay", accent=-250)

    put("⃒", pen("M2 -410 Q-12 0 1 415", 62))
    put("⃓", pen("M1 -223 L-2 226", 61))
    for ch, mirror in [("⃔", 1), ("⃕", -1)]:
        put(
            ch,
            pen("M227 0 C223 273 -208 301 -224 1 M-283 105 L-224 1 L-101 76", 56).xf(a=mirror),
            765,
        )
    put("⃘", circle(129, 132, 54))
    for ch, mirror in [("⃙", 1), ("⃚", -1)]:
        tip = pen("M25 85 L110 55 L153 148", 45)
        put(ch, merge(circle(133, 130, 50), tip).xf(a=mirror))
    put("⃝", circle(486, 495, 61))
    put("⃞", pen("M-480 470 L478 477 L481 -479 L-470 -474 Z", 60))
    put("⃟", pen("M0 611 L609 0 L0 -612 L-614 0 Z", 62))
    put("⃤", pen("M0 666 L710 -468 L-703 -459 Z", 63))
    put("⃥", pen("M-181 419 L182 -417", 59))
    put("⃦", repeat(pen("M0 390 L2 -386", 57), 2, 174))
    put("⃧", pen("M-390 696 L387 702 L391 -80", 62), 310)
    put("⃨", repeat(dab(0, 0, 52), 3, 186), -155)
    put("⃩", pen("M-240 0 L-238 95 L237 99 L241 2", 59), 706)
    put("⃪", arrow("head", "none", 1010).fit(850, 312))
    put("⃫", repeat(pen("M-172 -441 L169 445", 59), 2, 171))
    put("⃰", star(124, 52, 5), 765)


def install(b):
    white_brackets(b)
    pieces(b)
    horizontal(b)
    accents(b)
