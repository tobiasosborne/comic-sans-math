"""The remaining arrows of U+2190–21FF, U+27F0–27FF, U+2900–297F, U+2B30–2B4C
and U+279B, drawn with the marker nib and the heads of stretch.arrow.

A horizontal arrow is composed pointing rightwards about the origin: one to four
rails, an end on either side and optional marks along the shaft. Every other
direction is a mirror or a rotation of that drawing, so a barb, hook or bar keeps
its side under the same rules as the existing ↼ ⇀ ↾ ↿ families."""

import math

import strokes
from fences import crop
from ink import AXIS, Ink, poly
from marker import dab, hollow, merge, pen
from operators import circle
from scribbles import plus_sign, wipe
from stretch import family

SOURCE = "Marker / arrows"
RANGES = [(0x2190, 0x2200), (0x27F0, 0x2800), (0x2900, 0x2980), (0x2B30, 0x2B4D), (0x279B, 0x279C)]
RAILS = {1: (0,), 2: (-107, 107), 3: (-165, 0, 165), 4: (-232, -77, 77, 232)}

# Ends drawn at the right of the shaft, anchored where the shaft stops (x = 0).
HEAD = pen(strokes.ARROWHEAD, 84)  # as →
WIDE = strokes.DOUBLE_HEAD  # as ⇒, scaled for more rails
BAR = pen("M0 192 Q-8 12 0 -208", 83)  # from bar, as ↦
STOP = pen("M131 -260 V260", 78)  # to bar, as ⇥
BARB = pen(strokes.BARB, 83)  # as ⇀
FLETCH = pen("M147 233 L-36 3 L144 -214", 75)  # the tail of ↣, seen from the other end
HOOK = pen(strokes.HOOK, 76)  # as ↪
LOOP = pen("M-200 0 C-40 0 125 40 125 172 C125 292 -84 297 -92 172 C-98 72 -68 -72 -56 -218", 78)
FISH = pen("M-60 222 C95 250 158 52 0 0 C158 -52 95 -250 -60 -222", 80)
OPEN = pen("M-228 180 L12 0 L-228 -180 Z", 74)
CURL = pen(strokes.ARROWHEAD, 82, scale=0.74)
LITTLE = pen(strokes.ARROWHEAD, 84, scale=0.62)
SMALL = pen(strokes.ARROWHEAD, 84, scale=0.8)
DIAMOND = merge(
    poly((78, 0), (190, 128), (302, 0), (190, -128)), pen("M78 0 L190 128 L302 0 L190 -128 Z", 58)
)


def tip(kind, n=1):
    """The ink of one end and the x at which a rail at height y stops."""
    ys = RAILS[n]
    if n > 1:
        if kind == "head":
            s = (ys[-1] + 172) / 279
            return pen(WIDE, 85, scale=s), lambda y: 13 * s - 1.226 * abs(y) - 25
        if kind == "map":
            h = ys[-1] + 95
            return pen(f"M0 {h} Q-8 {h * 0.06} 0 {-h}", 83), lambda y: 0
        if kind == "round":
            r, k = ys[-1], ys[-1] * 0.5523
            d = f"M0 {r} C{k} {r} {r} {k} {r} 0 C{r} {-k} {k} {-r} 0 {-r}"
            return pen(d, 80, 0), lambda y: 0
        assert kind == "none", kind
        return Ink(), lambda y: 0
    stop = 0
    ink = {
        "none": Ink(),
        "head": HEAD,
        "head2": merge(HEAD, HEAD.move(-245)),
        "map": BAR,
        "tobar": merge(HEAD, STOP),
        "top": BARB,
        "bottom": BARB.xf(d=-1),
        "ntop": BARB.xf(0.8, d=0.68),
        "nbottom": BARB.xf(0.8, d=-0.68),
        "topbar": merge(BARB, STOP),
        "bottombar": merge(BARB.xf(d=-1), STOP),
        "tail": FLETCH,
        "tail2": merge(FLETCH, FLETCH.move(-150)),
        "diamond": merge(HEAD, DIAMOND),
        "open": OPEN,
        "loop": LOOP,
        "hook": HOOK,
        "hookd": HOOK.xf(d=-1),
        "fish": FISH,
        "small": SMALL,
        "little": LITTLE,
        "ring": circle(105, 105, 74).move(105),
    }[kind]
    if kind == "open":
        stop = -228
    return ink, lambda y: stop


def wave(x0, x1, y, halves, amp, phase=1):
    h = (x1 - x0) / halves
    d = f"M{x0} {y}"
    for i in range(halves):
        a = amp * 1.33 * phase * (-1) ** i
        x = x0 + i * h
        d += f" C{x + h * 0.36} {y + a} {x + h * 0.64} {y + a} {x + h} {y}"
    return d


def harrow(w, left="none", right="head", n=1, shaft="line", marks=(), flat=False):
    """An arrow of advance w centred on the origin, composed rightwards."""
    (li, ls), (ri, rs) = tip(left, n), tip(right, n)

    def ext(p):
        return max(0, p.box[2] - 51) if p.value else 0

    xl, xr = -(w / 2 - 61 - ext(li)), w / 2 - 61 - ext(ri)
    p = Ink()
    for y in RAILS[n]:
        x0, x1 = xl - ls(y), xr + rs(y)
        kind, *arg = (shaft,) if isinstance(shaft, str) else shaft
        if kind == "line" and n == 1 and not flat:
            u = x1 - x0
            p += pen(f"M{x0} {y} C{x0 + u * 0.22} {y - 15} {x0 + u * 0.67} {y + 11} {x1} {y}", 83)
        elif kind == "line":
            p += pen(f"M{x0} {y} H{x1}", 80 if n > 1 else 83, 0)
        elif kind == "dash":
            # Gaps between centre lines allow for the round caps.
            g = 172
            s = (x1 - x0 - (arg[0] - 1) * g) / arg[0]
            for i in range(arg[0]):
                a = x0 + i * (s + g)
                p += pen(f"M{a} {y} L{a + s} {y + (-1) ** i * 3}", 83)
        elif kind == "dots":
            p += pen(f"M{x1 - 150} {y} H{x1}", 83)
            x = x1 - 150 - 152
            while x >= x0 - 1:
                p += dab(x, y, 48)
                x -= 152
        elif kind == "wave":
            p += pen(wave(x0, x1, y, arg[0], arg[1]), 81)
        elif kind == "zig":
            teeth, amp = arg
            stub = 240
            step = (x1 - stub - x0) / teeth
            d = f"M{x0} {y}"
            for i in range(teeth):
                d += f" L{x0 + (i + 0.5) * step} {y + amp} L{x0 + (i + 1) * step} {y - amp * 0.2}"
            p += pen(d + f" L{x1 - stub} {y} L{x1} {y}", 78)
    p = merge(p, ri.move(xr), li.xf(a=-1).move(xl))
    top = RAILS[n][-1]
    for kind, t, *arg in marks:
        x = xl + (xr - xl) * t
        if kind == "bar":
            h = 188 if n == 1 else top + 168
            for i in range(arg[0]):
                c = x + (i - (arg[0] - 1) / 2) * 104
                p = merge(p, pen(f"M{c + 5} {h} Q{c - 6} 0 {c} {-h}", 76))
        elif kind == "x":
            p = merge(p, pen(f"M{x - 142} 150 L{x + 142} -150 M{x - 142} -150 L{x + 142} 150", 78))
        elif kind == "ring":
            p = merge(p, circle(arg[0], arg[0], 68).move(x))
        elif kind == "oplus":
            p = merge(p, circle(190, 190, 78).move(x), pen(f"M{x} 190 V-190", 76, 0))
        elif kind == "ink":
            p = merge(p, arg[0].center(x, arg[1]))
    return p


def above(q, gap=96, t=0.5):
    """Mark for a small sign above (gap > 0) or below (gap < 0) a single shaft."""
    return ("ink", t, q, math.copysign(42 + abs(gap) + q.height / 2, gap))


def arc(r, a0, a1):
    """Centre line of a circular arc of radius r from angle a0 to a1 in degrees."""
    k = max(1, math.ceil(abs(a1 - a0) / 90))
    step = math.radians(a1 - a0) / k
    h = 4 / 3 * math.tan(step / 4) * r

    def at(a):
        return r * math.cos(a), r * math.sin(a)

    a = math.radians(a0)
    d = "M{:.2f} {:.2f}".format(*at(a))
    for _ in range(k):
        b = a + step
        (x0, y0), (x1, y1) = at(a), at(b)
        u = (x0 - h * math.sin(a), y0 + h * math.cos(a), x1 + h * math.sin(b), y1 - h * math.cos(b))
        d += " C{:.2f} {:.2f} {:.2f} {:.2f} {:.2f} {:.2f}".format(*u, x1, y1)
        a = b
    return d


def headed(d, end, deg, t=83, head=HEAD):
    """A bent or curved shaft with a head turned to the direction deg."""
    return merge(pen(d, t), head.rotate(deg).move(*end))


def bend(r, a1, sign):
    """End point of an arc and the direction of its last 200 units: on a tight
    curve the head follows the chord, so both barbs clear the stroke."""
    back = a1 - sign * min(60, math.degrees(200 / r))
    (x0, y0), (x1, y1) = [
        (r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in (back, a1)
    ]
    return (x1, y1), math.degrees(math.atan2(y1 - y0, x1 - x0))


def curved(r, a0, a1):
    end, deg = bend(r, a1, math.copysign(1, a1 - a0))
    return headed(arc(r, a0, a1), end, deg, head=CURL)


def white():
    return pen("M-325 98 L35 98 L35 262 L330 0 L35 -262 L35 -98 L-325 -98 Z", 74)


def install(b):
    def fresh(ch):
        return b.n(ch) not in b.g

    def put(ch, p, w=None, y=AXIS, keep=False):
        """keep: p is already laid out on [0, w] about y = 0; otherwise centre it."""
        if not fresh(ch):
            return
        w = w or round(p.width + 138)
        p = p.move(w / 2, y) if keep else p.center(w / 2, y)
        n = b.set(ch, p, w, SOURCE)
        b.feats["ssty"].pop(n, None)
        b.h.pop(n, None)
        b.ha.pop(n, None)
        b.v.pop(n, None)
        b.va.pop(n, None)

    def h(ch, w, *a, **k):
        put(ch, harrow(w, *a, **k), w, keep=True)

    def v(ch, w, *a, **k):
        p = harrow(w, *a, **k).rotate(90)
        put(ch, p, round(p.width + 120))

    def mirror(chars, w, *a, **k):
        """The first character points rightwards, the second is its mirror."""
        p = harrow(w, *a, **k)
        for ch, q in zip(chars, (p, p.xf(a=-1))):
            put(ch, q, w, keep=True)

    def stretchy(ch, draw, vertical=False, short=1032):
        """Size variants and a three-piece assembly, measured like stretch.family."""
        if not fresh(ch):
            return
        n = b.n(ch)
        sizes = []
        for i, w in enumerate([short, 1375, 1690, 2070, 2580, 3180]):
            p = draw(w, False)
            if vertical:
                p = p.rotate(90)
                wid = round(p.width + 120)
                p = p.center(wid / 2, AXIS)
            else:
                wid = w
                p = p.move(w / 2, AXIS)
            name = b.set(n if not i else f"{n}.v{i}", p, wid, SOURCE)
            sizes.append((name, round(p.height) if vertical else w))
        ref = draw(2400, True).move(1200)
        parts = []
        for i, (lo, hi) in enumerate(((0, 885), (900, 1500), (1515, 2400))):
            q = crop(ref, lo, -700, hi, 700).move(-lo)
            if vertical:
                q = q.rotate(90).move(wid / 2)
                q = q.move(y=-q.box[1])
                adv = round(q.height)
            else:
                q = q.move(y=AXIS)
                adv = hi - lo
            name = b.set(n + f".pc{i}", q, wid if vertical else adv, SOURCE + " piece")
            parts.append((name, int(i == 1), [0, 570, 376][i], [376, 570, 0][i], adv))
        b.variants(n, sizes, vertical, parts)
        b.feats["ssty"].pop(n, None)

    # Use stretch.family for harpoons and a separate assembly for multiple rails.
    for ch, l, r in [
        ("⥎", "top", "top"),
        ("⥐", "bottom", "bottom"),
        ("⥚", "top", "map"),
        ("⥛", "map", "top"),
        ("⥞", "bottom", "map"),
        ("⥟", "map", "bottom"),
    ]:
        if fresh(ch):
            family(b, ch, l, r)
    for ch, n, l, r, vert in [
        ("⇚", 3, "head", "none", 0),
        ("⇛", 3, "none", "head", 0),
        ("⤊", 3, "none", "head", 1),
        ("⤋", 3, "head", "none", 1),
        ("⟰", 4, "none", "head", 1),
        ("⟱", 4, "head", "none", 1),
    ]:
        stretchy(
            ch,
            lambda w, flat, n=n, l=l, r=r: harrow(w, l, r, n, flat=flat),
            vert,
            1014 if vert else 1032,
        )
    mirror("⭆⭅", 1032, "none", "head", 4)

    # Single horizontal arrows and their mirrors: (rightwards, leftwards).
    W, WW = 1032, 1170
    for chars, w, l, r, k in [
        ("⥊⥋", W, "top", "bottom", {}),
        ("⇸⇷", W, "none", "head", dict(marks=[("bar", 0.5, 1)])),
        ("⇻⇺", W, "none", "head", dict(marks=[("bar", 0.5, 2)])),
        ("⤀⬴", 1300, "none", "head2", dict(marks=[("bar", 0.3, 1)])),
        ("⤁⬵", 1300, "none", "head2", dict(marks=[("bar", 0.3, 2)])),
        ("⤃⤂", WW, "none", "head", dict(n=2, marks=[("bar", 0.45, 1)])),
        ("⤅⬶", W, "map", "head2", {}),
        ("⤍⤌", W, "none", "head", dict(shaft=("dash", 2))),
        ("⤏⤎", WW, "none", "head", dict(shaft=("dash", 3))),
        ("⤐⬷", 1446, "tail", "head2", dict(shaft=("dash", 4))),
        ("⤑⬸", WW, "none", "head", dict(shaft="dots")),
        ("⤔⬹", WW, "tail", "head", dict(marks=[("bar", 0.5, 1)])),
        ("⤕⬺", WW, "tail", "head", dict(marks=[("bar", 0.5, 2)])),
        ("⤖⬻", WW, "tail", "head2", {}),
        ("⤗⬼", 1300, "tail", "head2", dict(marks=[("bar", 0.3, 1)])),
        ("⤘⬽", 1300, "tail", "head2", dict(marks=[("bar", 0.3, 2)])),
        ("⤚⤙", W, "tail", "none", {}),
        ("⤜⤛", W, "tail2", "none", {}),
        ("⤞⤝", W, "none", "diamond", {}),
        ("⤠⤟", W, "map", "diamond", {}),
        ("⥓⥒", W, "none", "topbar", {}),
        ("⥗⥖", W, "none", "bottombar", {}),
        ("⥇⬾", WW, "none", "head", dict(marks=[("x", 0.47)])),
        ("⇴⬰", W, "none", "head", dict(marks=[("ring", 0.3, 128)])),
        ("⟴⬲", 1229, "none", "head", dict(marks=[("oplus", 0.3)])),
        ("⇾⇽", W, "none", "open", {}),
        ("⥅⥆", W, "none", "head", dict(marks=[above(plus_sign(0.5), -64, 0.3)])),
        ("↬↫", W, "loop", "head", {}),
        ("⥽⥼", 900, "none", "fish", {}),
        ("⤳⬿", W, "none", "head", dict(shaft=("wave", 3, 92))),
        ("⟿⬳", 1612, "none", "head", dict(shaft=("zig", 5, 118))),
    ]:
        mirror(chars, w, l, r, **k)
    h("⇹", WW, "head", "head", marks=[("bar", 0.5, 1)])
    h("⇼", WW, "head", "head", marks=[("bar", 0.5, 2)])
    h("⤄", WW, "head", "head", 2, marks=[("bar", 0.5, 1)])
    h("⇿", WW, "open", "open")
    h("⥈", WW, "head", "head", marks=[("ring", 0.5, 128)])
    h("⥰", W, "none", "round", 2)

    # Waves: ↝ rises into a head turned along the curve, ⤳ (above) levels out first.
    d = "M-512 -16 C-453 128 -308 124 -240 4 C-172 -103 -77 -110 2 -19 Q98 74 250 78"
    p = headed(d, (250, 78), 4, 81, CURL)
    for ch, q in zip("↝↜", (p, p.xf(a=-1))):
        put(ch, q, 997)

    # Relations stacked on arrows. The arrow stays on the axis, the sign sits
    # over the shaft away from the head.
    sign = {
        "=": b["="].outline.fit(300, 150),
        "∼": b["∼"].outline.fit(330, 130),
        "∽": b["∼"].outline.fit(330, 130).xf(a=-1),
        "≈": b["≈"].outline.fit(330, 260),
        "≈r": b["≈"].outline.fit(330, 260).xf(a=-1),
    }
    for right, left, s, gap in [
        ("⥱", "⭀", "=", 96),
        ("⥲", "⭉", "∼", 96),
        ("⭇", "⭁", "∽", 96),
        ("⥴", "⥳", "∼", -96),
        ("⭌", "⭋", "∽", -96),
        ("⥵", "⭊", "≈", -90),
        ("⭈", "⭂", "≈r", -90),
    ]:
        p = harrow(W, "none", "head", marks=[above(sign[s], gap, 0.38)])
        put(right, p, W, keep=True)
        q = harrow(W, "head", "none", marks=[above(sign[s], gap, 0.62)])
        put(left, q, W, keep=True)
    # Over an arrow the relation keeps its own nib; the arrow takes a small head.
    less = b["<"].outline.fit(470, 380)
    sub = b["⊂"].outline.fit(470, 380)
    for ch, q, r in [
        ("⥶", less, "←"),
        ("⥸", less.xf(a=-1), "→"),
        ("⥹", sub, "→"),
        ("⥻", sub.xf(a=-1), "←"),
    ]:
        arrow_ = harrow(800, *(("little", "none") if r == "←" else ("none", "little")))
        put(ch, q.center(0, (q.height + 72) / 2) + arrow_.center(0, -(arrow_.height + 72) / 2), 940)
    lt = b["<"].outline.fit(564, 537)
    sb = pen(
        "M250 210 L45 210 C-105 210 -180 125 -180 0 C-180 -125 -105 -210 45 -210 L250 -210", 80
    )
    for chars, q in [("⭃⥷", lt), ("⭄⥺", sb)]:
        p = harrow(WW, "head", "none", marks=[("ink", 0.615, q, 0)])
        for ch, z in zip(chars, (p.xf(a=-1), p)):
            put(ch, z, WW, keep=True)

    # Vertical arrows are horizontal ones turned a quarter left: right → up and
    # +y → left, so a barb "up" becomes a barb on the left.
    V, VV = 1014, 1100
    for ch, w, l, r, k in [
        ("↟", V, "none", "head2", {}),
        ("↡", V, "head2", "none", {}),
        ("↥", V, "map", "head", {}),
        ("↧", V, "head", "map", {}),
        ("⤒", V, "none", "tobar", {}),
        ("⤓", V, "tobar", "none", {}),
        ("↨", VV, "tobar", "head", {}),
        ("⤉", V, "none", "head", dict(marks=[("bar", 0.45, 1)])),
        ("⤈", V, "head", "none", dict(marks=[("bar", 0.55, 1)])),
        ("⇞", V, "none", "head", dict(marks=[("bar", 0.45, 2)])),
        ("⇟", V, "head", "none", dict(marks=[("bar", 0.55, 2)])),
        ("⇡", V, "none", "head", dict(shaft=("dash", 3))),
        ("⇣", V, "head", "none", dict(shaft=("dash", 3))),
        ("⥉", V, "ring", "head2", {}),
        ("⥌", VV, "top", "bottom", {}),
        ("⥍", VV, "bottom", "top", {}),
        ("⥏", VV, "bottom", "bottom", {}),
        ("⥑", VV, "top", "top", {}),
        ("⥔", V, "none", "bottombar", {}),
        ("⥕", V, "bottombar", "none", {}),
        ("⥘", V, "none", "topbar", {}),
        ("⥙", V, "topbar", "none", {}),
        ("⥜", V, "map", "bottom", {}),
        ("⥝", V, "bottom", "map", {}),
        ("⥠", V, "map", "top", {}),
        ("⥡", V, "top", "map", {}),
        ("⥾", 900, "none", "fish", {}),
        ("⥿", 900, "fish", "none", {}),
    ]:
        v(ch, w, l, r, **k)
    p = white()
    for ch, deg in zip("⇨⇧⇦⇩", (0, 90, 180, 270)):
        put(ch, p.rotate(deg))
    box = pen("M-130 -450 H130 V-600 H-130 Z", 66)
    put("⇪", merge(p.rotate(90), box))

    # Pairs and triples. Harpoon pairs follow ⇌: 118 off the shaft, barbs outward;
    # inward barbs are shortened and the rails spread.
    def pair(top, bottom, dy=118, w=1125):
        return harrow(w, *top).move(y=dy) + harrow(w, *bottom).move(y=-dy)

    pairs = {
        "⥢": (("top", "none"), ("bottom", "none")),
        "⥤": (("none", "top"), ("none", "bottom")),
        "⥦": (("top", "none"), ("none", "ntop")),
        "⥧": (("nbottom", "none"), ("none", "bottom")),
        "⥨": (("none", "top"), ("ntop", "none")),
        "⥩": (("none", "nbottom"), ("bottom", "none")),
    }
    for ch, (t, u) in pairs.items():
        put(ch, pair(t, u, 118 if ch in "⥢⥤" else 150), 1125, keep=True)
    for ch, t, u in [
        ("⥣", ("none", "top"), ("none", "bottom")),
        ("⥥", ("top", "none"), ("bottom", "none")),
        ("⥮", ("none", "top"), ("bottom", "none")),
        ("⥯", ("top", "none"), ("none", "bottom")),
    ]:
        q = pair(t, u, w=1014).rotate(90)
        put(ch, q, round(q.width + 120))
    dash = harrow(1125, "none", "none")
    for ch, arrow_, up in [
        ("⥪", ("top", "none"), True),
        ("⥫", ("bottom", "none"), False),
        ("⥬", ("none", "top"), True),
        ("⥭", ("none", "bottom"), False),
    ]:
        q = harrow(1125, *arrow_)
        top, low = (q, dash) if up else (dash, q)
        put(ch, top.move(y=118) + low.move(y=-118), 1125, keep=True)
    # Short companions and parallel pairs follow ⇄ and ⇈.
    long_ = harrow(1040, "none", "head").fit(h=325)
    short = harrow(660, "none", "head").fit(h=325)
    for ch, t, u in [
        ("⥂", long_, short.xf(a=-1).move(-190)),
        ("⥃", long_.xf(a=-1), short.move(-190)),
        ("⥄", short.move(190), long_.xf(a=-1)),
    ]:
        put(ch, t.move(y=172) + u.move(y=-172), 1121, keep=True)
    up = harrow(1026, "none", "head").fit(h=355)
    for ch, a, c in [("⇅", 1, -1), ("⇵", -1, 1)]:
        put(ch, up.xf(a=a).move(y=187.5).rotate(90) + up.xf(a=c).move(y=-187.5).rotate(90))
    three = harrow(1032, "none", "head").fit(h=300)
    for ch, q in [("⇶", three), ("⬱", three.xf(a=-1))]:
        put(ch, q.move(y=320) + q + q.move(y=-320), 1032, keep=True)
    stop = harrow(1032, "tobar", "none").fit(h=330)
    put("↹", stop.move(y=172) + stop.xf(a=-1).move(y=-172), 1032, keep=True)

    # Diagonals turn the horizontal drawing by multiples of 45°.
    D = 985
    for ch, deg in zip("⇗⇖⇙⇘", (45, 135, 225, 315)):
        put(ch, harrow(D, "none", "head", 2).rotate(deg))
    put("⤡", harrow(1100, "head", "head").rotate(-45))
    put("⤢", harrow(1100, "head", "head").rotate(45))
    # The hook curls under ⤣ ⤤ and over ⤥ ⤦, as in the reference forms.
    for ch, deg, l in [
        ("⤣", -45, "hookd"),
        ("⤤", 45, "hookd"),
        ("⤥", -45, "hook"),
        ("⤦", 45, "hook"),
    ]:
        p = harrow(1060, "head", l) if ch in "⤣⤦" else harrow(1060, l, "head")
        put(ch, p.rotate(deg))
    # Crossed pairs take a smaller head so neighbouring heads stay apart.
    L = 1150
    ar = {
        "↗": harrow(L, "none", "small").rotate(45),
        "↖": harrow(L, "none", "small").rotate(135),
        "↙": harrow(L, "none", "small").rotate(225),
        "↘": harrow(L, "none", "small").rotate(315),
        "/": harrow(L, "none", "none").rotate(45),
        "\\": harrow(L, "none", "none").rotate(-45),
    }
    gap = {k: pen("M-700 0 H700", 83 + 2 * 66, 0).rotate(45 if k in "↗↙/" else -45) for k in ar}

    def cross(top, under):
        return merge(ar[top], hollow(ar[under], gap[top]))

    for ch, a, c in [("⤧", "↖", "↗"), ("⤨", "↗", "↘"), ("⤩", "↘", "↙"), ("⤪", "↙", "↖")]:
        put(ch, merge(ar[a], ar[c]))
    for ch, a, c in [
        ("⤫", "/", "\\"),
        ("⤬", "\\", "/"),
        ("⤭", "↘", "↗"),
        ("⤮", "↗", "↘"),
        ("⤯", "\\", "↗"),
        ("⤰", "/", "↘"),
        ("⤱", "↗", "↖"),
        ("⤲", "↖", "↗"),
    ]:
        put(ch, cross(a, c))
    nw = harrow(985, "none", "head").rotate(135)
    put("↸", merge(nw.center(0, 0), pen("M-360 405 Q0 395 360 402", 80)))

    # Corners and bends.
    for ch, d, end, deg in [
        ("↰", "M150 -330 L150 115 Q150 190 75 190 L-215 190", (-215, 190), 180),
        ("↲", "M150 330 L150 -115 Q150 -190 75 -190 L-215 -190", (-215, -190), 180),
        ("↴", "M-320 200 L115 200 Q190 200 190 125 L190 -250", (190, -250), -90),
        ("↵", "M250 330 L250 -55 Q250 -130 175 -130 L-275 -130", (-275, -130), 180),
        ("⤴", "M-300 -230 L-60 -230 C85 -230 150 -160 150 -20 L150 250", (150, 250), 90),
        ("⤵", "M-300 230 L-60 230 C85 230 150 160 150 20 L150 -250", (150, -250), -90),
        ("⤶", "M210 330 L210 60 C210 -85 140 -150 0 -150 L-210 -150", (-210, -150), 180),
    ]:
        put(ch, headed(d, end, deg, head=SMALL))
    for ch, src in [("↱", "↰"), ("↳", "↲"), ("⤷", "⤶")]:
        put(ch, b[src].outline.xf(a=-1), b[src].width)
    fall = math.degrees(math.atan2(-345, -190))
    put("↯", headed("M150 370 L-110 45 L120 55 L-70 -290", (-70, -290), fall, head=SMALL))

    # Arcs and circles, from the angle of departure to the head.
    for ch, r, a0, a1 in [
        ("⤸", 330, 72, -72),
        ("⤹", 330, 108, 252),
        ("⤺", 370, 28, 152),
        ("⤻", 370, 208, 332),
        ("⤾", 285, 62, -188),
        ("⤿", 285, 118, 368),
        ("⟲", 300, 205, 515),
        ("⟳", 300, -25, -335),
    ]:
        put(ch, curved(r, a0, a1))
    minus, plus = wipe(250, 74), plus_sign(0.48)
    put("⤼", merge(curved(370, 152, 28), minus.move(-60, 100)))
    put("⤽", merge(curved(370, 28, 152), plus.move(60, 70)))
    ring = circle(300, 300, 80)
    for ch, s in [("⥀", 1), ("⥁", -1)]:
        end, deg = bend(300, 90 + s * 22, s)
        put(ch, merge(ring, CURL.rotate(deg).move(*end)))

    # ➛ has a drafting point: a filled dart on a lighter shaft.
    dart = merge(
        poly((-250, 150), (60, 0), (-250, -150), (-170, 0)),
        pen("M-250 150 L60 0 L-250 -150 L-170 0 Z", 50),
    )
    put("➛", merge(pen("M-700 0 L-180 0", 70), dart), 940)

    check(b)


def check(b):
    """Every code point of the arrow ranges, its size variants and assembly pieces
    are marker drawings."""
    bad = []
    for lo, hi in RANGES:
        for u in range(lo, hi):
            if u not in b.c:
                continue
            n = b.c[u]
            names = [n]
            for v, asm in ((b.h, b.ha), (b.v, b.va)):
                names += [g for g, _ in v.get(n, [])]
                names += [row[0] for row in asm.get(n, ([], 0))[0]]
            bad += [f"U+{u:04X} {g}" for g in names if not b.g[g].origin.startswith("Marker")]
    assert not bad, bad
