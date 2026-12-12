"""One-stroke delimiters and roots with measured connector strips."""

import pathops

from ink import AXIS, RULE, Ink, rect, repeat
from marker import merge, pen

HEIGHTS = [1040, 1220, 1420, 1630, 1850, 2090, 2350, 2610, 2890, 3190, 3520, 3870, 4260]


def crop(p, x0, y0, x1, y1):
    a = pathops.Path()
    p.replay(a.getPen())
    b = pathops.Path()
    rect(x0, y0, x1, y1).replay(b.getPen())
    result = Ink()
    pathops.op(a, b, pathops.PathOp.INTERSECTION, clockwise=False).draw(result)
    return result


def fence(ch, h, assembly=False):
    a = h / 2
    k = (h - 1040) / 3220
    sweep = k**0.76
    t = 87 + 27 * sweep
    w = 218 + 225 * sweep
    if ch == "(":
        if assembly:
            d = f"M{w} {a} C{w * 0.215} {a - 283} 0 {a - 750} 0 595 V-595 C0 {-a + 728} {w * 0.16} {-a + 306} {w + 7} {-a}"
        else:
            d = f"M{w} {a} C{w * 0.28} {a * 0.574} 0 {a * 0.33} 0 5 C0 {-a * 0.407} {w * 0.31} {-a * 0.638} {w + 7} {-a}"
    elif ch == "{":
        l = 125 + 79 * sweep
        r = 297 + 167 * sweep
        f = min(0.52 * a, 608)
        elbow = min(0.44 * a, 416)
        drift = 0 if assembly else 8
        d = f"""M{r} {a} C{l - 16} {a - 9} {l} {a - 0.59 * f} {l} {a - f}
           L{l + drift} {elbow} C{l + drift} {elbow * 0.41} {l * 0.92} 27 0 0
           C{l * 0.93} -24 {l + drift} {-elbow * 0.41} {l + drift} {-elbow}
           L{l} {-a + f} C{l} {-a + 0.55 * f} {l + 9} {-a + 12} {r + 10} {-a}"""
    elif ch in "[⌊⌈⟦":
        arm = 206 + 82 * sweep + (157 if ch == "⟦" else 0)
        d = f"M{arm} {a + 6} Q{arm * 0.51} {a - 6} 0 {a}" if ch != "⌊" else f"M0 {a}"
        d += f" V{-a}" if assembly else f" C{14 + 3 * k} {a * 0.29} -10 {-a * 0.48} 0 {-a}"
        if ch != "⌈":
            d += f" Q{arm * 0.61} {-a + 7} {arm} {-a - 4}"
        if ch == "⟦":
            d += f" M169 {a - 12} V{-a + 10}"
    elif ch in "⟨⟪":
        d = f"M{w} {a} Q{w * 0.55} {a * 0.563} 0 0 Q{w * 0.53} {-a * 0.53} {w + 5} {-a}"
        t *= 0.917
    else:
        d = f"M{w + 102 + 120 * sweep} {a} L0 {-a}"
        t *= 0.93
    p = pen(d, t, 0 if assembly else 0.029)
    if ch == "⟪":
        p = repeat(p, 2, 189 + 60 * sweep)
    return p.fit(h=h)


def install(b):
    for pair in ("()", "{}", "[]", "⌊⌋", "⌈⌉", "⟦⟧", "⟨⟩", "⟪⟫", "/\\", "⧸⧹"):
        kind = pair[0]
        extend = kind in "({[⌊⌈⟦"
        heights = HEIGHTS if extend else HEIGHTS + [4860, 5650, 6510, 7530]
        for j, c in enumerate(pair):
            sizes = []
            n = b.n(c)

            def fitted(h, assembly=False):
                p = fence(kind, h, assembly)
                if j:
                    p = p.xf(a=-1)
                edge, inner = (70, 40) if kind in "([⌊⌈⟦" else (55, 49)
                w = round(edge + inner + p.width)
                return p.move((inner if j else edge) - p.box[0]).center(y=AXIS), w

            for i, h in enumerate(heights):
                p, w = fitted(h)
                z = b.set(n if not i else f"{n}.v{i}", p, w, "Marker / fences")
                sizes.append((z, h))
            parts = []
            if extend:
                p, w = fitted(4260, True)
                p = p.move(y=-p.box[1])
                strips = (
                    [(0, 1255), (810, 1470), (1390, 2870), (2790, 3450), (3005, 4260)]
                    if kind == "{"
                    else [(0, 1910), (1835, 2425), (2350, 4260)]
                )
                for k, (lo, hi) in enumerate(strips):
                    q = crop(p, -50, lo, w + 50, hi).move(y=-lo)
                    nm = b.set(n + f".part{k}", q, w, "Marker / fence pieces")
                    over = 235 if not k % 2 else hi - lo - 8
                    parts.append(
                        (nm, k % 2, over if k else 0, over if k < len(strips) - 1 else 0, hi - lo)
                    )
            b.variants(n, sizes, parts=parts)
            b.feats["ssty"].pop(n, None)
    for c, num in zip("|∣‖∥⦀", (1, 1, 2, 2, 3)):
        w = 266 + 172 * (num - 1)
        n = b.n(c)
        sizes = []
        for i, h in enumerate(HEIGHTS):
            p = pen(f"M0 0 C8 {h * 0.29} -11 {h * 0.6} 0 {h}", 76 if num == 1 else 71, 0.014)
            p = repeat(p.fit(h=h), num, 172).center(w / 2, AXIS)
            name = b.set(n if not i else f"{n}.v{i}", p, w, "Marker / rules")
            sizes.append((name, h))
        p = repeat(rect(0, 0, 76 if num == 1 else 71, 708), num, 172).center(w / 2)
        ext = b.set(n + ".extra", p, w, "Marker / rule piece")
        b.variants(n, sizes, parts=[(ext, 0, 0, 700, 708), (ext, 1, 700, 700, 708)])
        b.feats["ssty"].pop(n, None)
    roots(b)


def roots(b):
    heights = [
        854,
        979,
        1106,
        1247,
        1400,
        1570,
        1760,
        1968,
        2200,
        2460,
        2740,
        3050,
        3390,
        3760,
        4170,
    ]
    for ch in "√∛∜":
        sizes = []
        n = b.n(ch)

        def radical(h, parts=False):
            f = (h - 854) / 3316
            w = 755 + 195 * f**0.53
            x = w - 114
            tip = 351 + 59 * f
            entry = min(906, h * 0.456)
            # Round the felt-tip turn into a flat terminal of precisely RULE units.
            y = h - RULE / 2
            d = f"M86 {entry - 37} Q117 {entry + 6} 169 {entry} C215 {entry - 11} {tip - 77} {entry * 0.30} {tip} 48"
            bottom = pen(d, 96 + 17 * f, 0.034)
            if parts:
                rising = pen(f"M{tip} 48 C{tip + 116} 381 {x} 965 {x} 1488 V1920", RULE, 0)
                p = crop(merge(bottom, rising), -100, -100, w + 50, 1820)
                p = p.move(y=-p.box[1])
            else:
                d = f"M{tip} 48 C{tip + 86} {h * 0.284} {x - 44} {y - 54} {x} {y} H{w + 60}"
                # The curved approach meets the top centreline at its rightmost turn.
                up = pen(d, RULE, 0)
                p = crop(merge(bottom, up), -100, -150, w + 26, h + 80)
                p = p.fit(h=h).move(y=-p.box[1] * h / p.height)
            if ch != "√":
                g = b["3" if ch == "∛" else "4"].outline
                p += g.fit(h=308).center(189, entry + 238)
            return p, w, x

        for i, h in enumerate(heights):
            p, w, _ = radical(h)
            key = b.set(n if not i else f"{n}.v{i}", p.move(y=AXIS - h / 2), w, "Marker / roots")
            sizes.append((key, h))
        p, w, x = radical(4170, True)
        ext = rect(x - RULE / 2, 0, x + RULE / 2, 710)
        head = crop(pen(f"M{x} -72 V710 H{w + 80}", RULE, 0), 0, 0, w + 26, 810)
        parts = []
        for j, obj in enumerate((p, ext, head)):
            key = b.set(n + f".part{j}", obj, w, "Marker / root piece")
            parts.append((key, int(j == 1), [0, 690, 600][j], [277, 690, 0][j], obj.height))
        b.variants(n, sizes, parts=parts)
        b.feats["ssty"].pop(n, None)
