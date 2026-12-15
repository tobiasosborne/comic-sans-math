"""Miscellaneous Symbols U+2680-26FF and selected Dingbats.

Every sign is drawn with the marker nib as an original silhouette. Families
share their masters: one die frame and pip grid, one ring for the gender and
astronomical signs, one cloud, one car, one road kit, one gear profile and one
pentagram. Nothing is read from the book, so the order of the modules and the
state of the neighbouring U+2600-267F pictograms do not matter.
"""

import strokes
from ink import AXIS, Ink, ink, oval, poly, rect
from marker import dab, hollow, merge, pen
from operators import circle
from technical import arc, at, head, solid

SRC = "Marker / pictograms"
T = 70  # main nib, as technical.py
F = 56  # detail nib
P = 330  # centre of a pictogram that stands on the baseline


def clip(p, mask):
    return hollow(p, hollow(p, mask))


def ellipse(rx, ry, cx=0, cy=0):
    return arc(cx, cy, rx, 0, 360, ry) + " Z"


def rounded(x0, y0, x1, y1, r):
    return (
        f"M{x0 + r} {y0} H{x1 - r} Q{x1} {y0} {x1} {y0 + r} V{y1 - r} Q{x1} {y1} {x1 - r} {y1}"
        f" H{x0 + r} Q{x0} {y1} {x0} {y1 - r} V{y0 + r} Q{x0} {y0} {x0 + r} {y0} Z"
    )


def path(*pts, close=False):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return d + (" Z" if close else "")


def fill(d, t=36):
    """A solid silhouette with the softened corners of the nib."""
    return solid(pen(d, t, 0))


def disc(cx, cy, r):
    """A round disc; dab() is a slanted dot meant for small marks."""
    return oval(cx, cy, r)


def seal(p, least=1500):
    """Fill counters too small to stay open in print, where strokes meet at an angle."""
    return sum((q for q in merge(p).parts() if q.area() > 0 or -q.area() >= least), Ink())


def ring(r, cx=0, cy=0, t=T):
    return circle(r, r, t).move(cx, cy)


def knock(p, *cuts):
    return hollow(p, merge(*cuts))


def dashes(x0, y0, x1, y1, n, fill_ratio=0.3):
    """n evenly spaced dashes on a line, the first and last at the ends."""
    d = ""
    for i in range(n):
        s = i / (n - fill_ratio)
        e = s + fill_ratio / (n - fill_ratio)
        d += f" M{x0 + (x1 - x0) * s:.1f} {y0 + (y1 - y0) * s:.1f}"
        d += f" L{x0 + (x1 - x0) * e:.1f} {y0 + (y1 - y0) * e:.1f}"
    return d


def star_points(n, r, inner, rot=90):
    pts = []
    for i in range(2 * n):
        pts.append(at(0, 0, r if i % 2 == 0 else inner, rot + i * 180 / n))
    return path(*pts, close=True)


# ---------------------------------------------------------------- dice, circles


def dice(put):
    frame = pen(rounded(-310, -310, 310, 310, 78), T)
    o = 172
    faces = [
        [(0, 0)],
        [(-o, o), (o, -o)],
        [(-o, o), (0, 0), (o, -o)],
        [(-o, o), (o, o), (-o, -o), (o, -o)],
        [(-o, o), (o, o), (0, 0), (-o, -o), (o, -o)],
        [(x, y) for y in (o, 0, -o) for x in (-o + 22, o - 22)],
    ]
    for u, pips in zip(range(0x2680, 0x2686), faces):
        put(u, frame + sum((dab(x, y, 54) for x, y in pips), Ink()), y=AXIS)

    black, outline = disc(0, 0, 352), ring(318)
    one, two = [(162, 0)], [(-140, 0), (140, 0)]
    for u, eyes in zip(range(0x2686, 0x2688), (one, two)):
        put(u, outline + sum((dab(x, y, 52) for x, y in eyes), Ink()), y=AXIS)
    for u, eyes in zip(range(0x2688, 0x268A), (one, two)):
        put(u, knock(black, *(dab(x, y, 60) for x, y in eyes)), y=AXIS)


def yijing(put):
    """Monograms and digrams: unbroken yang and broken yin bars, read top first."""
    h, gap, w = 360, 82, 108

    def bar(y, broken):
        if broken:
            return f"M{-h} {y} L{-gap} {y} M{gap} {y} L{h} {y}"
        return f"M{-h} {y} L{h} {y}"

    put(0x268A, pen(bar(0, False), w, 0), y=AXIS)
    put(0x268B, pen(bar(0, True), w, 0), y=AXIS)
    for u, (top, low) in zip(
        range(0x268C, 0x2690), [(False, False), (True, False), (False, True), (True, True)]
    ):
        put(u, pen(bar(134, top) + " " + bar(-134, low), w, 0), y=AXIS)


# ---------------------------------------------------------------- flags


def flag_cloth(top=330, low=60, x0=-200, x1=270):
    """Closed outline of a flag waving from a pole at x0."""

    def wave(y, back=False):
        pts = [
            (x0, y),
            (x0 + 100, y + 55),
            (x0 + 190, y - 45),
            (x0 + 290, y - 5),
            (x0 + 380, y + 25),
            (x1 - 30, y + 20),
            (x1, y),
        ]
        if back:
            pts = pts[::-1]
        a = pts[0]
        d = f"{a[0]} {a[1]}"
        for i in range(1, 7, 3):
            d += " C" + " ".join(f"{x} {y}" for x, y in pts[i : i + 3])
        return d

    return f"M{wave(top)} L{wave(low, True)} Z"


def flags(put):
    cloth = flag_cloth()
    pole = pen("M-200 335 L-200 -335", T)
    white = merge(pole, pen(cloth, T))
    put(0x2690, white, y=P)
    put(0x2691, merge(pole, fill(cloth, T)), y=P)
    stripe = pen(
        "M-200 196 C-100 251 -10 151 90 191 C180 221 240 216 270 196", 100, 0
    )  # midline of the cloth
    put(0x26FF, merge(white, clip(stripe, fill(cloth, T))), y=P)

    # Flag in hole: a pennant on a pin standing in the cup.
    green = pen(ellipse(340, 92, 0, -255), F)
    cup = disc(0, 0, 100).xf(d=0.38).move(40, -262)
    pin = pen("M40 -250 L40 340", T)
    pennant = fill("M40 345 L330 236 L40 128 Z", 40)
    put(0x26F3, merge(green, cup, pin, pennant), y=P)


# ---------------------------------------------------------------- tools and emblems


def hammer():
    handle = pen("M0 -400 L0 250", T)
    block = fill(rounded(-170, 250, 120, 385, 26), 30)
    return merge(handle, block)


def pick():
    handle = pen("M0 -400 L0 300", T)
    blade = fill(
        "M-290 200 Q-120 330 0 352 Q120 330 290 200 Q110 296 0 296 Q-110 296 -290 200 Z", 30
    )
    return merge(handle, blade)


def sword():
    blade = fill("M-40 -210 L-34 330 L0 430 L34 330 L40 -210 Z", 30)
    guard = pen("M-135 -222 Q0 -196 135 -222", T)
    grip = pen("M0 -230 L0 -360", 78)
    return merge(blade, guard, grip, dab(0, -392, 50))


def snake(sign=1, top=200, low=-290, n=4):
    """A serpent winding up a staff, head to the right when sign is 1."""
    s = sign
    step = (top - low) / n
    d = f"M{-20 * s} {low}"
    y = low
    for i in range(n):
        x = 150 * s * (1 if i % 2 == 0 else -1)
        d += f" C{x} {y + step * 0.15:.0f} {x} {y + step * 0.85:.0f} 0 {y + step:.0f}"
        y += step
    d += f" C{70 * s} {y + 50:.0f} {110 * s} {y + 60:.0f} {130 * s} {y + 30:.0f}"
    return d


def over(under, top_path, t, gap=24):
    """Draw top_path in front of under, cutting a white margin in the strokes beneath."""
    return merge(hollow(under, pen(top_path, t + 2 * gap, 0)), pen(top_path, t))


def emblems(put):
    put(0x2692, merge(hammer().rotate(42), pick().rotate(-42)), y=P)
    put(0x26CF, pick().fit(820, 780).rotate(36), y=P)

    # Anchor: ring, stock, shank, curved arms with flukes.
    anchor = pen(
        "M0 236 L0 -305 M-150 160 L150 160"
        " M-300 -60 C-280 -240 -150 -320 0 -320 C150 -320 280 -240 300 -60"
        + head(-300, -60, 100, 115, 42)
        + head(300, -60, 80, 115, 42),
        T,
    )
    put(0x2693, merge(anchor, ring(56, 0, 290, F)), y=P)

    put(0x2694, merge(sword().rotate(40), sword().rotate(-40)), y=P)

    staff = pen("M0 -345 L0 330", T)
    put(0x2695, merge(over(staff, snake(), F), dab(140, 228, 34)), y=P)

    wings = fill(
        "M-30 250 C-90 330 -240 360 -360 300 C-290 280 -250 250 -230 225"
        " C-180 230 -130 215 -100 195 C-70 205 -45 220 -30 250 Z",
        30,
    )
    rod = pen("M0 -345 L0 270", T)
    snakes = merge(*(pen(snake(s, 160, -310, 3), F) for s in (1, -1)))
    caduceus = merge(hollow(rod, pen(snake(1, 160, -310, 3), F + 48, 0)), snakes)
    put(0x269A, seal(merge(caduceus, wings, wings.xf(a=-1), dab(0, 300, 52))), y=P)

    # Scales: post, beam, cords and shallow pans.
    def pan(x):
        return merge(
            pen(f"M{x} 230 L{x - 130} -70 M{x} 230 L{x + 130} -70", F),
            fill(f"M{x - 165} -70 Q{x} -240 {x + 165} -70 Z", 34),
        )

    frame = pen("M0 -330 L0 280 M-190 -330 L190 -330 M-310 230 Q0 270 310 230", T)
    put(0x2696, merge(frame, pan(-310), pan(310), dab(0, 310, 44)), y=P)

    # Alembic: a round pot under a domed head whose beak runs down to the side.
    pot = pen("M-233 11 C-332 -73 -275 -222 -110 -222 C58 -222 118 -69 12 11 Z", 59)
    dome = pen("M-253 80 C-253 304 -87 370 55 219 Q210 54 362 -91", 69)
    lid = pen("M-238 11 L-249 75 Q-121 62 8 75 L49 219 M8 75 L12 11", 60)
    legs = pen("M-216 -188 L-261 -305 M-5 -188 L38 -305", 64)
    put(0x2697, merge(pot, dome, lid, legs), y=P)

    leaf = fill("M-15 -310 C-70 -150 -200 -40 -330 40 C-330 -140 -190 -280 -15 -310 Z", 30)
    put(
        0x2698,
        merge(pen("M0 -335 L0 60", T), ring(115, 0, 190), leaf, leaf.xf(a=-1)),
        y=P,
    )

    # Atom: three orbits and a nucleus.
    orbit = pen(ellipse(420, 150), F)
    put(0x269B, merge(*(orbit.rotate(a) for a in (0, 60, -60))) + dab(0, 0, 66), y=AXIS)

    # Fleur-de-lis: a pointed central petal and two curled petals bound by a band,
    # with a pointed foot and two small curls below. White margins part band and petals.
    petal = "M0 360 C95 250 110 120 55 -10 L-55 -10 C-110 120 -95 250 0 360 Z"
    curl = (
        "M-70 -30 C-90 140 -200 230 -300 200 C-380 175 -370 70 -300 60"
        " C-250 55 -230 100 -250 130 C-170 120 -110 60 -100 -30 Z"
    )
    foot = merge(
        fill("M-55 -120 L55 -120 L0 -335 Z", 24),
        pen("M-75 -120 C-120 -230 -220 -255 -275 -195", T),
        pen("M75 -120 C120 -230 220 -255 275 -195", T),
    )
    band = fill(rounded(-215, -100, 215, -30, 26), 20)
    margin = fill(rounded(-245, -128, 245, -2, 30), 10)
    lis = merge(
        knock(merge(fill(petal, 30), fill(curl, 30), fill(curl, 30).xf(a=-1), foot), margin),
        band,
    )
    put(0x269C, lis, y=P)


# ---------------------------------------------------------------- gender and partnership


def gender(put):
    r = 150

    def spur(cx, cy, deg, kind, length=245):
        x0, y0 = at(cx, cy, r, deg)
        x1, y1 = at(cx, cy, r + length, deg)
        d = f" M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}"
        if kind == "arrow":
            d += head(x1, y1, deg, 135, 40)
        elif kind in ("cross", "bar"):
            mx, my = at(cx, cy, r + (135 if kind == "cross" else 126), deg)
            a, b = at(mx, my, 100, deg + 90), at(mx, my, 100, deg - 90)
            d += f" M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}"
        return d

    def sign(cx, cy, *arms, length=245):
        d = "".join(
            spur(cx, cy, deg, kind, length if kind == "arrow" else 245) for deg, kind in arms
        )
        return merge(ring(r, cx, cy), pen(d, T))

    venus, mars = (-90, "cross"), (45, "arrow")
    put(0x26A2, merge(sign(-92, 100, venus), sign(92, 100, venus)), y=P)
    put(0x26A3, merge(sign(-130, -40, mars), sign(105, -125, mars)), y=P)
    put(0x26A4, merge(sign(-118, 20, venus), sign(112, -40, mars)), y=P)
    put(0x26A5, sign(0, 0, venus, mars), y=P)
    # Leave a clear stroke between the crossbar and the arrowhead.
    for u, angle, arms in [
        (0x26A6, 45, ()),
        (0x26A7, 135, (venus, mars)),
        (0x26A8, 90, ()),
        (0x26A9, 0, ()),
    ]:
        p = sign(0, 0, *arms, (angle, "arrow"), length=402)
        put(u, merge(p, pen(spur(0, 0, angle, "bar"), T)), y=AXIS if u == 0x26A9 else P)
    put(0x26B2, sign(0, 0, (-90, "plain")), y=P)

    put(0x26AA, ring(272), y=AXIS)
    put(0x26AB, disc(0, 0, 306), y=AXIS)
    put(0x26AC, ring(178, t=64), y=AXIS)
    a = 175
    put(0x26AD, merge(ring(a, -105), ring(a, 105)), y=AXIS)
    put(0x26AE, merge(ring(a, -310), ring(a, 310), pen("M-135 0 L135 0 M0 -150 L0 150", T)), y=AXIS)
    put(0x26AF, merge(ring(a, -290), ring(a, 290), pen("M-115 0 L115 0", T)), y=AXIS)


# ---------------------------------------------------------------- astronomy and astrology


def astrology(put):
    hook = "M-165 225 C-130 350 165 350 165 190 C165 70 30 40 0 -10 L0 -345"
    put(0x26B3, pen(hook + " M-125 -225 L125 -225", T), y=P)
    put(0x26B4, pen("M0 345 L135 210 L0 75 L-135 210 Z M0 75 L0 -345 M-125 -215 L125 -215", T), y=P)
    asterisk = "M-140 210 L140 210 M-99 309 L99 111 M-99 111 L99 309"
    put(0x26B5, pen("M0 345 L0 -345 " + asterisk + " M-125 -215 L125 -215", T), y=P)
    put(
        0x26B6,
        merge(
            pen("M-330 -20 L-210 -20 L0 -290 L210 -20 L330 -20 M-120 40 L0 -70 L120 40", T),
            pen("M0 345 C-80 300 60 240 -10 180 C-50 145 20 120 0 95", F),
        ),
        y=P,
    )
    put(0x26B7, merge(ring(115, 0, -225), pen("M0 -110 L0 345 M170 345 L0 190 L170 40", T)), y=P)
    moon = hollow(disc(0, 165, 185), disc(95, 205, 165))
    put(0x26B8, merge(moon, pen("M0 -10 L0 -345 M-125 -215 L125 -215", T)), y=P)
    spoke = pen("M-330 0 L330 0", T)
    put(0x26B9, merge(*(spoke.rotate(a) for a in (0, 60, -60))), y=AXIS)
    vee = pen("M-250 330 L0 -255 L250 330 M-330 -310 L330 -310", T)
    put(0x26BA, vee, y=P)
    put(0x26BB, vee.rotate(180), y=P)
    put(0x26BC, pen("M-230 -60 L-230 330 L230 330 L230 -60 Z M0 -60 L0 -330 L240 -330", T), y=P)
    put(
        0x26E2,
        merge(
            ring(165, 0, -165),
            dab(0, -165, 46),
            pen("M0 -40 L0 340" + head(0, 340, 90, 130, 40), T),
        ),
        y=P,
    )
    put(
        0x26E3,
        merge(ring(190, 0, -130), pen("M0 60 L0 170", T), dab(-150, 230, 62), dab(150, 230, 62)),
        y=P,
    )
    put(
        0x26CE,
        pen(
            "M-140 330 L-140 -150 C-140 -360 140 -360 140 -150 L140 330"
            " M-370 -20 C-260 110 -150 80 -20 0 C110 -80 230 -110 370 20",
            T,
        ),
        y=P,
    )


# ---------------------------------------------------------------- stars


def stars(put):
    pts = [at(0, 0, 370, 90 + 144 * k) for k in range(5)]
    pentagram = path(*pts, close=True)
    put(0x26E4, pen(pentagram, T), y=P)
    put(0x26E7, pen(pentagram, T).rotate(180), y=P)

    def interlaced():
        """The pentagram as a knot: each edge passes over the second edge after it,
        and the edge beneath breaks on both sides of the crossing."""
        lace = pen(pentagram, T)
        for k in range(5):
            (a, b), (c, d) = pts[k], pts[(k + 1) % 5]
            (e, f), (g, h) = pts[(k + 2) % 5], pts[(k + 3) % 5]
            den = (a - c) * (f - h) - (b - d) * (e - g)
            s = ((a - e) * (f - h) - (b - f) * (e - g)) / den
            x, y = a + s * (c - a), b + s * (d - b)
            top = pen(path((a, b), (c, d)), T)
            lace = merge(hollow(lace, disc(x, y, 72)), clip(top, disc(x, y, 80)))
        return lace

    lace = interlaced()
    put(0x26E5, lace, y=P)
    put(0x26E6, lace.xf(a=-1), y=P)

    put(0x269D, merge(pen(star_points(5, 370, 150), T), pen(star_points(5, 160, 66), 44)), y=P)
    put(0x272A, knock(disc(0, 0, 352), fill(strokes.STAR, 30).xf(a=0.92, d=0.92)), y=AXIS)
    put(0x2736, ink(star_points(6, 360, 112)), y=AXIS)
    tear = fill(
        "M0 45 C25 110 72 180 72 255 C72 300 40 335 0 335 C-40 335 -72 300 -72 255 C-72 180 -25 110 0 45 Z",
        20,
    )
    put(0x273D, merge(*(tear.rotate(45 * i) for i in range(8)), disc(0, 0, 70)), y=AXIS)
    arm = fill("M0 15 C-25 140 -120 270 -205 350 Q0 270 205 350 C120 270 25 140 0 15 Z", 26)
    put(0x2720, merge(*(arm.rotate(90 * i) for i in range(4)), dab(0, 0, 40)), y=AXIS)


# ---------------------------------------------------------------- miscellany


def signs(put):
    put(0x269E, pen("M-300 235 L285 105 M-300 0 L285 0 M-300 -235 L285 -105", T), y=AXIS)
    put(0x269F, pen("M300 235 L-285 105 M300 0 L-285 0 M300 -235 L-285 -105", T), y=AXIS)
    put(
        0x26A0,
        merge(
            pen(rounded_triangle(470, 400, -330), T),
            pen("M0 215 L0 -85", 88),
            dab(0, -205, 52),
        ),
        y=P,
    )
    put(0x26A1, fill("M90 360 L-200 -20 L-10 -20 L-120 -360 L210 70 L25 70 L180 360 Z", 34), y=P)
    put(0x26B0, pen("M-470 0 L-320 145 L460 95 L460 -95 L-320 -145 Z", T), y=AXIS)
    put(
        0x26B1,
        merge(
            fill(
                "M-80 285 C-200 205 -215 10 -125 -215 L-160 -320 L160 -320 L125 -215"
                " C215 10 200 205 80 285 Z",
                30,
            ),
            fill(rounded(-130, 285, 130, 345, 20), 24),
        ),
        y=P,
    )


def rounded_triangle(half, top, low):
    return f"M{-half} {low} L0 {top} L{half} {low} Z"


def games(put):
    # Soccer ball: a black pentagon at the centre, seams to the patches at the rim.
    pent = path(*(at(0, 0, 118, 90 + 72 * k) for k in range(5)), close=True)
    seams = "".join(
        path(at(0, 0, 118, 90 + 72 * k), at(0, 0, 230, 90 + 72 * k)) + " " for k in range(5)
    )
    patch = poly(*(at(0, 0, 100, 72 * j - 90) for j in range(5))).move(0, 330)
    rim = merge(*(patch.rotate(72 * k) for k in range(5)))
    ball = merge(ring(330), fill(pent, 30), pen(seams, F), clip(rim, disc(0, 0, 310)))
    put(0x26BD, ball, y=AXIS)

    def seam(s):
        d = arc(-440 * s, 0, 300, -50, 50) if s > 0 else arc(440, 0, 300, 130, 230)
        ticks = ""
        for a in (-33, -11, 11, 33):
            c = 180 + a if s < 0 else a
            x, y = at(-440 * s, 0, 300, c)
            p, q = at(x, y, 44, c - 30 * s), at(x, y, -44, c + 30 * s)
            ticks += f" M{p[0]:.1f} {p[1]:.1f} L{q[0]:.1f} {q[1]:.1f}"
        return pen(d, F), pen(ticks, 40)

    put(0x26BE, merge(ring(330), *seam(1), *seam(-1)), y=AXIS)

    key = merge(ring(82, 0, 145, F), pen("M0 63 L0 -250 M0 -250 L92 -250 M0 -165 L72 -165", F))
    put(0x26BF, merge(pen(rounded(-330, -330, 330, 330, 30), T), key), y=AXIS)

    # Draughts: a flat cylinder seen from above; a king is two men stacked.
    rx, ry, h = 330, 105, 120

    def side(y):
        return f"M{-rx} {y} L{-rx} {y - h}" + arc(0, y - h, rx, 180, 360, ry, " L") + f" L{rx} {y}"

    def silhouette(y):
        return merge(fill(ellipse(rx, ry, 0, y), 20), fill(side(y) + " Z", 20))

    def white(y=0):
        return merge(pen(ellipse(rx, ry, 0, y), T), pen(side(y), T))

    def black(y=0):
        rim = arc(0, y, rx - 30, 190, 350, ry - 30)
        return knock(merge(silhouette(y), white(y)), pen(rim, 38, 0))

    def king(draw):
        low, high = draw(-130), draw(100)
        return merge(hollow(low, silhouette(100)), high)

    put(0x26C0, white(), y=AXIS)
    put(0x26C1, king(white), y=AXIS)
    put(0x26C2, black(), y=AXIS)
    put(0x26C3, king(black), y=AXIS)

    shogi = "M-250 330 L250 330 L215 -150 L0 -330 L-215 -150 Z"
    put(0x26C9, pen(shogi, T), y=P)
    put(0x26CA, fill(shogi, T), y=P)


def snowmen(put):
    arms = pen("M-195 -20 L-340 90 M-290 52 L-305 140 M195 -20 L340 90 M290 52 L305 140", F)
    head_, body = disc(0, 185, 135), disc(0, -140, 205)
    eyes = [dab(x, 205, 24) for x in (-48, 48)]
    buttons = [dab(0, y, 26) for y in (-70, -190)]
    white = merge(ring(132, 0, 185), hollow(ring(200, 0, -140), disc(0, 185, 170)), arms)
    put(0x26C4, white + sum(eyes + buttons, Ink()), y=P)
    put(0x26C7, merge(knock(merge(head_, body), *eyes, *(b.xf() for b in buttons)), arms), y=P)


CLOUD = (
    "M-300 -150 C-420 -150 -430 30 -305 40 C-320 170 -160 215 -95 130"
    " C-50 280 190 275 215 110 C335 125 390 -150 250 -150 Z"
)


def weather(put):
    d = CLOUD
    outline = pen(d, T)
    body = fill(d, T)
    sun = merge(
        ring(120, -170, 150, F),
        *(pen("M0 175 L0 255", F).rotate(a).move(-170, 150) for a in range(0, 360, 45)),
    )
    put(0x26C5, merge(hollow(sun, body.move(110, -90)), outline.move(110, -90)), y=P)

    def drops(n, y=-240):
        return pen(
            "".join(f" M{x} {y} L{x - 40} {y - 90}" for x in range(-200, 201, 400 // (n - 1))), F
        )

    cloudy = body.move(0, 120)
    put(0x26C6, merge(cloudy, drops(4, -110)), y=P)
    bolt = fill("M40 300 L-80 130 L5 130 L-55 -20 L110 165 L25 165 L95 300 Z", 20)
    put(0x26C8, merge(knock(cloudy, bolt), drops(4, -110)), y=P)


def car(fill_in=False):
    """Front view of a car: roof, body, lamps and wheels."""
    roof = "M-210 160 L-150 300 L150 300 L210 160"
    body = rounded(-300, -40, 300, 160, 40)
    wheels = rect(-260, -130, -160, -30) + rect(160, -130, 260, -30)
    lamps = [dab(x, 70, 42) for x in (-205, 205)]
    grille = pen("M-90 50 L90 50 M-90 100 L90 100", 30)
    if fill_in:
        shape = merge(fill(roof + " Z", 30), fill(body, 30), wheels)
        return knock(shape, fill("M-150 175 L-115 265 L115 265 L150 175 Z", 10), *lamps, grille)
    return merge(pen(roof, F), pen(body, F), wheels, *lamps, grille)


def traffic(put):
    put(
        0x26CD,
        merge(car().xf(a=0.82, d=0.82).move(-200, 90), pen("M100 -330 L460 -330 L280 -20 Z", T)),
        y=P,
    )
    skid = pen(
        "M-330 -330 C-400 -230 -220 -190 -140 -250 C-80 -300 20 -230 60 -280"
        " M40 -340 C0 -240 160 -190 240 -260 C300 -310 360 -280 380 -330",
        72,
    )
    put(0x26D0, merge(car(True).rotate(-12).move(0, 130), skid), y=P)

    crossing = "M-280 330 L280 -330 M-280 -330 L-60 -71 M60 71 L280 330"
    put(0x26CC, pen(crossing, T), y=P)
    put(0x26D2, merge(ring(340), pen(crossing, T, scale=0.66)), y=AXIS)

    put(0x26D4, knock(disc(0, 0, 350), fill(rounded(-250, -70, 250, 70, 30), 10)), y=AXIS)

    up = pen("M-170 -335 L-170 320" + head(-170, 330, 90, 130, 42), T)
    down = pen(
        "M110 335 L110 190 C110 100 -10 130 -10 40 C-10 -50 110 -30 110 -120 L110 -320"
        + head(110, -330, -90, 130, 42),
        T,
    )
    put(0x26D5, merge(up, down), y=P)

    diamond = "M0 400 L400 0 L0 -400 L-400 0 Z"
    pair = pen(
        "M-80 -190 L-80 190"
        + head(-80, 200, 90, 95, 42)
        + " M80 190 L80 -190"
        + head(80, -200, -90, 95, 42),
        52,
    )
    put(
        0x26D6,
        knock(
            fill(diamond, T),
            pen(
                "M-80 -190 L-80 190"
                + head(-80, 200, 90, 95, 42)
                + " M80 190 L80 -190"
                + head(80, -200, -90, 95, 42),
                56,
            ),
        ),
        y=AXIS,
    )
    put(0x26D7, merge(pen(diamond, T), pair), y=AXIS)

    merge_lane = "M-270 -330 L-270 60 L-30 260 L-30 330"
    put(0x26D8, fill("M-270 -330 L270 -330 L270 330 L-30 330 L-30 260 L-270 60 Z", 30), y=P)
    put(
        0x26D9,
        merge(pen(merge_lane + " M270 -330 L270 330", T), pen(dashes(-30, -330, -30, 140, 4), F)),
        y=P,
    )
    closed = "M-300 -330 L-300 40 L-120 190 L-120 330 M-120 -330 L-120 -140 M300 -330 L300 330"
    put(0x26DC, merge(pen(closed, T), pen(dashes(90, -330, 90, 330, 5), F)), y=P)
    put(
        0x26E0,
        merge(
            pen("M-300 330 L280 330 L280 -330", T),
            pen(dashes(10, 240, 10, -330, 4), F),
            fill("M-300 330 L-80 330 L-80 80 Z", 26),
        ),
        y=P,
    )
    put(
        0x26E1,
        merge(
            pen("M-300 330 L-300 -330 L330 -330 L20 -20", T),
            fill("M-300 330 L-300 80 L-110 150 Z", 26),
            fill("M-300 -330 L-30 -330 L-30 -60 Z", 26),
        ),
        y=P,
    )

    corners = knock(
        fill(rounded(-330, -330, 330, 330, 30), 10),
        disc(0, 0, 250),
        rect(-95, -400, 95, 400),
        rect(-400, -95, 400, 95),
    )
    put(0x26DA, corners, y=AXIS)
    put(0x26DB, pen("M-330 270 L330 270 L0 -330 Z", 116), y=P)

    square = pen(rounded(-330, -330, 330, 330, 24), T)
    put(0x26CB, merge(square, pen("M0 255 L255 0 L0 -255 L-255 0 Z", F)), y=AXIS)
    put(0x26DD, merge(square, pen("M-330 330 L330 -330 M-330 -330 L330 330", F)), y=AXIS)
    put(
        0x26F6,
        pen(
            "".join(
                f" M{x * 330} {y * 150} L{x * 330} {y * 330} L{x * 150} {y * 330}"
                for x in (-1, 1)
                for y in (-1, 1)
            ),
            T,
        ),
        y=AXIS,
    )
    window = disc(0, 0, 262)
    put(
        0x26DE,
        merge(
            knock(fill(rounded(-330, -330, 330, 330, 24), 10), window),
            clip(pen("M-300 300 L300 -300", 96, 0), window),
        ),
        y=AXIS,
    )

    truck = merge(
        fill(rounded(-480, -150, 110, 280, 22), 10),
        fill("M140 -150 L450 -150 L450 40 L370 170 L140 170 Z", 30),
    )
    wheels = [(-300, -190), (300, -190)]
    truck = knock(
        truck,
        fill("M210 30 L360 30 L320 130 L210 130 Z", 10),
        *(disc(x, y, 120) for x, y in wheels),
    )
    put(0x26DF, merge(truck, *(knock(disc(x, y, 88), dab(x, y, 30)) for x, y in wheels)), y=P)

    helmet = fill("M-300 -40 C-300 380 300 380 300 -40 Z", 30)
    plus = merge(rect(-38, 30, 38, 250), rect(-110, 102, 110, 178))
    put(
        0x26D1,
        merge(
            knock(helmet, plus),
            pen("M-380 -50 L380 -50", 80),
            pen("M-210 -60 C-210 -330 210 -330 210 -60", T),
        ),
        y=P,
    )

    shield = "M-280 330 L280 330 L280 40 C280 -130 150 -250 0 -340 C-150 -250 -280 -130 -280 40 Z"
    put(0x26E8, merge(pen(shield, T), rect(-50, -170, 50, 230), rect(-170, 15, 170, 115)), y=P)

    def link(cx, cy, face):
        if face:
            return pen(ellipse(75, 115, cx, cy), 52)
        return pen(f"M{cx} {cy - 120} L{cx} {cy + 120}", 64)

    chain = merge(
        *(
            link(x, y, (i + j) % 2 == 0)
            for j, x in enumerate((-140, 140))
            for i, y in enumerate((210, 0, -210))
        )
    )
    put(0x26D3, chain, y=P)


def gears(put):
    def profile(n=8, ro=345, ri=262):
        step = 360 / n
        pts = []
        for i in range(n):
            c = 90 + i * step
            pts += [
                at(0, 0, ri, c - 0.3 * step),
                at(0, 0, ro, c - 0.17 * step),
                at(0, 0, ro, c + 0.17 * step),
                at(0, 0, ri, c + 0.3 * step),
            ]
        return fill(path(*pts, close=True), 30)

    g = profile()
    put(0x2699, knock(g, knock(disc(0, 0, 175), disc(0, 0, 90))), y=AXIS)
    put(0x26ED, knock(g, disc(0, 0, 175)), y=AXIS)
    handles = pen(
        "".join(
            f" M{at(0, 0, 330, a)[0]:.1f} {at(0, 0, 330, a)[1]:.1f} L{at(0, 0, 430, a)[0]:.1f} {at(0, 0, 430, a)[1]:.1f}"
            for a in (45, 135, 225, 315)
        ),
        66,
    )
    knobs = [dab(*at(0, 0, 440, a), 52) for a in (45, 135, 225, 315)]
    put(0x26EE, merge(knock(profile(8, 300, 225), disc(0, 0, 145)), handles, *knobs), y=AXIS)
    rays = pen(
        "".join(
            f" M{at(0, 0, 225, a)[0]:.1f} {at(0, 0, 225, a)[1]:.1f} L{at(0, 0, 340, a)[0]:.1f} {at(0, 0, 340, a)[1]:.1f}"
            for a in range(0, 360, 45)
        ),
        T,
    )
    put(0x26EF, merge(ring(150), rays, dab(0, 0, 58)), y=AXIS)


def places(put):
    put(
        0x26E9,
        merge(
            fill("M-440 345 Q0 295 440 345 L420 265 Q0 228 -420 265 Z", 24),
            fill(rounded(-330, 120, 330, 178, 12), 10),
            pen("M-235 255 L-265 -335 M235 255 L265 -335 M0 250 L0 170", 82),
        ),
        y=P,
    )
    put(
        0x26EA,
        merge(
            pen("M-280 -330 L-280 50 L0 230 L280 50 L280 -330 Z", T),
            pen("M-80 -330 L-80 -170 C-80 -80 80 -80 80 -170 L80 -330", F),
            pen("M0 230 L0 395 M-65 335 L65 335", F),
        ),
        y=P,
    )
    merlons = "M-300 -330 L-300 300 L-200 300 L-200 210 L-100 210 L-100 300 L0 300 L0 210 L100 210 L100 300 L200 300 L200 210 L300 210 L300 300"
    put(
        0x26EB,
        merge(
            pen(merlons, T),
            pen("M300 300 L300 -330 L-300 -330", T),
            pen("M-90 -330 L-90 -180 C-90 -90 90 -90 90 -180 L90 -330", F),
            rect(-30, 30, 30, 120),
        ),
        y=P,
    )
    put(
        0x26EC, sum((disc(x, y, 100) for x, y in [(0, 175), (-200, -160), (200, -160)]), Ink()), y=P
    )
    put(
        0x26F0,
        merge(
            pen("M-450 -330 L-170 220 L-60 50 L90 310 L450 -330 Z", T),
            pen("M5 180 L60 110 L125 175", F),
        ),
        y=P,
    )
    canopy = "M-360 40 C-300 340 300 340 360 40 Q240 105 120 40 Q0 105 -120 40 Q-240 105 -360 40 Z"
    umbrella = merge(pen(canopy, T), pen("M0 255 L0 -330", T)).rotate(-16).move(40, 0)
    put(0x26F1, merge(umbrella, pen("M-430 -340 L430 -340", T)), y=P)
    put(
        0x26F2,
        merge(
            fill("M-330 -110 L330 -110 C300 -250 -300 -250 -330 -110 Z", 30),
            pen("M0 -230 L0 -340 M-160 -340 L160 -340 M0 -110 L0 180", T),
            pen("M0 180 C-140 320 -300 220 -300 -40 M0 180 C140 320 300 220 300 -40", F),
            pen("M0 100 C-70 190 -160 150 -170 40 M0 100 C70 190 160 150 170 40", F),
        ),
        y=P,
    )
    hull = fill("M-480 -140 L480 -140 L370 -330 L-370 -330 Z", 30)
    decks = merge(
        fill(rounded(-320, -150, 260, 40, 16), 10),
        fill(rounded(-190, 30, 140, 170, 16), 10),
        rect(-50, 160, 40, 300),
    )
    windows = [rect(x, -80, x + 60, -20) for x in range(-260, 220, 100)]
    put(0x26F4, merge(hull, knock(decks, *windows)), y=P)
    put(
        0x26F5,
        merge(
            pen("M-370 -160 L370 -160 L260 -320 L-260 -320 Z", T),
            pen("M0 -160 L0 345", T),
            pen("M40 300 L330 -90 L40 -90 Z M-40 240 L-290 -90 L-40 -90 Z", F),
        ),
        y=P,
    )
    put(
        0x26FA,
        merge(pen("M-440 -330 L0 330 L440 -330 Z", T), fill("M-150 -330 L0 30 L150 -330 Z", 20)),
        y=P,
    )
    put(
        0x26FB,
        pen(
            "M-260 140 C-200 330 200 330 260 140 C150 100 150 -100 260 -140"
            " C200 -330 -200 -330 -260 -140 C-150 -100 -150 100 -260 140 Z",
            T,
        ),
        y=AXIS,
    )
    stone = "M0 330 L0 150 M-130 150 L130 150"
    put(
        0x26FC,
        pen(
            stone
            + "".join(f" M{x} -50 L{x} -330 M{x - 130} -330 L{x + 130} -330" for x in (-240, 240)),
            T,
        ),
        y=P,
    )
    put(
        0x26FD,
        merge(
            knock(fill(rounded(-320, -280, 80, 330, 40), 30), rect(-240, 140, 0, 260)),
            rect(-390, -340, 150, -270),
            pen(
                "M80 170 L180 170 L230 110 L230 -150 C230 -240 340 -240 340 -150 L340 130 L280 210",
                F,
            ),
        ),
        y=P,
    )
    cup = merge(
        fill("M-180 150 L140 150 C140 -40 60 -110 -20 -110 C-100 -110 -180 -40 -180 150 Z", 24),
        pen("M135 110 C250 110 250 -20 115 -20", 46),
        pen("M-260 -170 L220 -170", 50),
    )
    put(0x26FE, knock(fill(rounded(-330, -330, 330, 330, 30), 10), cup), y=AXIS)


def people(put):
    # Skier: crouched on skis running down a slope, a pole planted behind.
    put(
        0x26F7,
        merge(
            dab(142, 309, 73),
            pen(
                "M94 181 L-76 53 L104 -47 L0 -152 M53 149 L224 39 L314 97",
                T,
            ),
            pen("M-420 -275 L391 -40 Q449 -23 433 32 M307 91 L-230 246", F),
        ),
        y=P,
    )
    put(
        0x26F8,
        merge(
            fill("M-250 345 L60 345 L60 60 C210 50 300 10 300 -120 L-280 -120 Z", 30),
            pen(
                "M-200 -120 L-200 -250 M200 -120 L200 -250 M-340 -250 L330 -250 C390 -250 400 -190 370 -160",
                T,
            ),
        ),
        y=P,
    )
    put(
        0x26F9,
        merge(
            dab(-60, 270, 66),
            pen(
                "M-60 180 L-60 -60 L-170 -330 M-60 -60 L60 -330 M-60 120 L-200 0 M-60 120 L130 40",
                T,
            ),
            disc(240, 20, 88),
        ),
        y=P,
    )


def dingbats(put):
    blade = fill("M-150 60 L440 -20 Q330 -80 -130 -60 Z", 20)
    blades = merge(blade, blade.xf(d=-1))
    loops = merge(ring(95, -300, 130), ring(95, -300, -130))
    arms = pen("M-215 105 L-90 20 M-215 -105 L-90 -20", T)
    put(0x2702, knock(merge(blades, loops, arms), dab(-40, 0, 26)), y=AXIS)
    put(
        0x2709,
        merge(pen(rounded(-400, -270, 400, 270, 20), T), pen("M-380 250 L0 -40 L380 250", F)),
        y=AXIS,
    )
    put(0x2713, pen("M-300 30 C-220 -40 -160 -150 -110 -300 C0 -60 150 150 330 330", 100), y=P)


def install(b):
    def put(u, p, w=None, y=P):
        ch = chr(u)
        n = b.n(ch)
        w = w or round(p.width + 140)
        b.set(ch, p.center(w / 2, y), w, SRC)
        b.feats["ssty"].pop(n, None)

    for family in (
        dice,
        yijing,
        flags,
        emblems,
        gender,
        astrology,
        stars,
        signs,
        games,
        snowmen,
        weather,
        traffic,
        gears,
        places,
        people,
        dingbats,
    ):
        family(put)
