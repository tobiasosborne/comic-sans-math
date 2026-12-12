"""Thumbtack dots, bendy vector hats, and annotated arrows."""

from fences import crop, fence
from ink import AXIS, RULE, Ink, rect, repeat
from marker import dab, merge, pen


def arrow(left, right, width, double=False, flat=False):
    a = width * 0.5 - 61
    p = Ink()
    for y in [-107, 107] if double else [0]:
        body = pen(f"M{-a} {y} C{-a * 0.56} {y - 15} {a * 0.34} {y + 11} {a} {y}", 83)
        if flat:
            body = pen(f"M{-a} {y} H{a}", 83, 0)
        if double:
            body = pen(f"M{-a + 140 * (left == 'head')} {y} H{a - 140 * (right == 'head')}", 80, 0)
        p += body
    for end, flip in [(left, -1), (right, 1)]:
        if end == "none":
            continue
        if end == "map":
            q = pen("M0 192 Q-8 12 0 -208", 83)
        if end == "head":
            q = pen("M-289 237 C-211 173 -89 74 9 1 C-77 -48 -190 -129 -275 -216", 84)
            if double:
                q = pen("M-329 279 Q-163 110 13 0 Q-177 -123 -316 -283", 85)
        if end in ["top", "bottom"]:
            q = pen("M-269 216 Q-181 130 0 1", 83).xf(d=1 if end == "top" else -1)
        if end == "hook":
            q = pen("M-79 0 C73 15 -14 192 -146 180", 76)
        p = merge(p, q.move(a).xf(a=flip))
    return p.move(width * 0.5)


ARROWS = [
    ("←→↔↤↦", 0, 0, 0),
    ("⇐⇒⇔⤆⤇", 1, 0, 0),
    ("⟵⟶⟷⟻⟼", 0, 0, 1),
    ("⟸⟹⟺⟽⟾", 1, 0, 1),
    ("↓↑↕", 0, 1, 0),
    ("⇓⇑⇕", 1, 1, 0),
]


def family(b, ch, l, r, double=False, vertical=False, long=False):
    n = b.n(ch)
    start = 1170 if l == r or double else 1032
    if vertical:
        start = 1100 if l == r else 1014
    sizes = []
    for i, w in enumerate(([1690] if long else [start, 1375, 1690]) + [2070, 2580, 3180]):
        p = arrow(l, r, w, double)
        if vertical:
            p = p.rotate(90)
            wid = p.width + 120
            p = p.center(wid / 2, AXIS)
        else:
            wid = w
            p = p.move(y=AXIS)
        name = b.set(n if not i else f"{n}.v{i}", p, wid, "Marker / arrows")
        sizes.append((name, p.height if vertical else w))
    ref = arrow(l, r, 2400, double, True)
    parts = []
    for i, (lo, hi) in enumerate(((0, 885), (900, 1500), (1515, 2400))):
        q = crop(ref, lo, -450, hi, 450).move(-lo)
        if vertical:
            q = q.rotate(90).move(wid / 2)
            q = q.move(y=-q.box[1])
            w = q.height
        else:
            q = q.move(y=AXIS)
            w = hi - lo
        name = b.set(n + f".pc{i}", q, wid if vertical else w, "Marker / arrow piece")
        parts.append((name, int(i == 1), [0, 570, 376][i], [376, 570, 0][i], w))
    b.variants(n, sizes, vertical, parts)
    b.feats["ssty"].pop(n, None)


def arrows(b):
    for series, dbl, vert, lg in ARROWS:
        for ch, (l, r) in zip(
            series,
            [
                ("head", "none"),
                ("none", "head"),
                ("head", "head"),
                ("head", "map"),
                ("map", "head"),
            ],
        ):
            family(b, ch, l, r, dbl, vert, lg)
    for ch, l, r in [
        ("↩", "head", "hook"),
        ("↪", "hook", "head"),
        ("↼", "top", "none"),
        ("↽", "bottom", "none"),
        ("⇀", "none", "top"),
        ("⇁", "none", "bottom"),
    ]:
        family(b, ch, l, r)
    for ch, rot in zip("↖↗↘↙", (135, 45, -45, -135)):
        p = arrow("none", "head", 985).rotate(rot)
        b.set(ch, p.center(445, AXIS), 890, "Marker / arrows")
    for ch, mirror in [("⇌", 1), ("⇋", -1)]:
        p = arrow("none", "top", 1125).move(-562.5, 118)
        b.set(ch, (p + p.rotate(180)).xf(a=mirror).move(562.5, AXIS), 1125, "Marker / arrows")
    for ch, orig in zip("↚↛↮⇍⇏⇎", "←→↔⇐⇒⇔"):
        p = b[orig]
        slash = pen("M-183 -353 L169 340", 71).center(p.width / 2, AXIS)
        b.set(ch, merge(p.outline, slash), p.width, "Marker / arrows")
    for ch, flip in [("↠", 1), ("↞", -1)]:
        p = arrow("none", "head", 1180)
        p = merge(p, pen("M-279 218 Q-113 77 0 0 L-271 -208", 79).move(872))
        b.set(ch, p.xf(a=flip).center(590, AXIS), 1180, "Marker / arrows")


WIDTHS = [324, 455, 588, 753, 956, 1186, 1466, 1752, 2153, 2635, 3194, 3820, 4640, 5598]


def series(b, ch, draw, sizes=WIDTHS, y=608, flat=True):
    n = b.n(ch)
    for f in range(1 + int(flat)):
        key = n + ".short" if f else n
        if f:
            b.feats["flac"][n] = key
        rows = []
        for i, w in enumerate(sizes):
            p = draw(w, f)
            ax = w / 2 if i else -250
            p = p.center(ax).move(y=y - p.box[1])
            name = b.set(
                key if not i else f"{key}.w{i}", p, w if i else 0, "Marker / accents", accent=ax
            )
            rows.append((name, w))
        if len(rows) > 1:
            b.variants(key, rows, False)
    b.feats["ssty"].pop(n, None)


def accents(b):
    def hat(w, f):
        a = w / 2 - 29
        h = (110 + 118 * (1 - 310 / w)) * (0.79 if f else 1)
        return pen(f"M{-a} 0 Q{-a * 0.45} {h * 0.62} -4 {h} Q{a * 0.49} {h * 0.52} {a} 4", 62)

    series(b, "\u0302", hat)
    series(b, "\u030c", lambda w, f: hat(w, f).xf(d=-1))

    def tilde(w, f):
        a = w / 2 - 34
        h = (116 + 132 * (1 - 310 / w)) * (0.79 if f else 1)
        return pen(f"M{-a} 0 C{-a * 0.54} {h} {a * 0.42} {-h} {a} 7", 64)

    series(b, "\u0303", tilde)
    for i, ch in enumerate("\u0307\u0308\u20db\u20dc", 1):
        series(
            b,
            ch,
            lambda w, f: repeat(dab(0, 0, (60 - f * 3) - (4 if i > 1 else 0)), i, 197, 4),
            [118 + 197 * (i - 1)],
        )
    for ch, stroke in [
        ("\u0304", "M0 0 Q111 12 249 0"),
        ("\u0300", "M-20 142 L112 11"),
        ("\u0301", "M0 0 L131 151"),
        ("\u0306", "M0 104 C28 -41 216 -44 241 115"),
    ]:
        series(b, ch, lambda w, f: pen(stroke, 62).xf(d=0.84 if f else 1), [302])
    from operators import circle

    series(b, "\u030a", lambda w, f: circle(78, 75, 47), [206])
    for ch, l, r in [
        ("\u20d7", "none", "head"),
        ("\u20d6", "head", "none"),
        ("\u20e1", "head", "head"),
    ]:

        def vector(w, f):
            a = arrow(l, r, 1000 if w < 558 else w + 345)
            return a.fit(w, 202 if f else 239)

        series(b, ch, vector, [427, *WIDTHS[2:]])
    for c in "\u0305\u0332":
        bot = 601 if c == "\u0305" else -146
        series(b, c, lambda w, f: rect(0, 0, w, RULE), WIDTHS, bot, False)
        n = b.n(c)
        part = b.set(n + ".ext", rect(0, bot, 505, bot + RULE), 505, "Marker / accents")
        b.ha[n] = ([(part, 0, 0, 495, 505), (part, 1, 495, 495, 505)], 0)


def braces(b):
    for c, sgn, y in [("⏞", 1, 617), ("⏟", -1, -77)]:
        n = b.n(c)

        def draw(w, join=False):
            p = fence("{", max(w, 1040), join).rotate(-90)
            p = p.fit(w, 193 + min(136, w * 0.039))
            return p.move(-p.box[0], -p.box[1]).xf(d=sgn, y=y)

        sizes = []
        for i, w in enumerate([714, 968, 1210, 1520, 1830, 2270, 2730, 3200, 3780, 4260]):
            z = b.set(n if not i else f"{n}.v{i}", draw(w), w, "Marker / horizontal brace")
            sizes.append((z, w))
        parts = []
        p = draw(4260, True)
        for i, (a, d) in enumerate(
            [(0, 1255), (810, 1470), (1390, 2870), (2790, 3450), (3005, 4260)]
        ):
            q = crop(p, a, -1150, d, 1150).move(-a)
            z = b.set(n + f".part{i}", q, d - a, "Marker / brace piece")
            join = 235 if not i % 2 else d - a - 10
            parts.append((z, i % 2, join if i else 0, join if i != 4 else 0, d - a))
        b.variants(n, sizes, False, parts)


def install(b):
    arrows(b)
    accents(b)
    braces(b)
