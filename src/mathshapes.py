"""Miscellaneous mathematical symbols A and B and the geometric remainder:
U+27C0-27EF, U+2980-29FF (except the 2983-2986 fences), U+2B12-2B2F, U+2B50-2B54.

Every sign is drawn here with the marker nib. Families share one master each:
the ⊕ ring, the □ frame, the ◇ diamond, the △ triangle, the ⋈ bowtie, the angle
and the fence height of fences.py. Masters are repeated here as explicit paths;
the only glyph read from the book is the handwritten s of ⦞ and ⧌.
"""

import math

import strokes
from fences import fence
from ink import AXIS, Ink, poly, rect, repeat
from marker import dab, hollow, merge, pen
from operators import circle
from scribbles import star, wipe

SRC = "Marker / mathematical shapes"
T = 76  # operator nib
G = 66  # geometric frame nib
H = 1040  # smallest fence height, as fences.HEIGHTS[0]
REL = 781  # relation advance
ALONG = "Q290 -10"  # a baseline arm, sagging like the ⊥ bar; continues with "x y"
UP = "Q-10 290"  # an upright arm, bowed; continues with "x y"


def solid(p):
    """Fill the outer contour of an outline drawing."""
    return max(p.parts(), key=lambda z: abs(z.area())).orient()


def clip(p, mask):
    return hollow(p, hollow(p, mask))


def frame(d, size, t=G):
    """A closed master path redrawn at a new size with the nib weight kept."""
    return pen(d, t, scale=size)


def arc(r, a0, a1, cx=0, cy=0):
    """SVG cubic path for a circular arc, angles in degrees."""
    n = max(1, math.ceil(abs(a1 - a0) / 90))
    step = math.radians(a1 - a0) / n
    k = 4 / 3 * math.tan(step / 4)
    a = math.radians(a0)
    d = f"M{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}"
    for _ in range(n):
        b = a + step
        p0 = complex(math.cos(a), math.sin(a))
        p1 = complex(math.cos(b), math.sin(b))
        c0 = p0 + k * 1j * p0
        c1 = p1 - k * 1j * p1
        d += " C" + " ".join(f"{cx + r * z.real:.1f} {cy + r * z.imag:.1f}" for z in (c0, c1, p1))
        a = b
    return d


def head(x, y, deg, s=0.5, t=74):
    """Arrowhead of the arrow family, tip at (x, y)."""
    return pen(strokes.ARROWHEAD, t, scale=s).move(-4).rotate(deg).move(x, y)


def ray(x0, y0, x1, y1, t=T, s=0.5):
    """A straight stroke ending in an arrowhead at (x1, y1)."""
    deg = math.degrees(math.atan2(y1 - y0, x1 - x0))
    u = complex(x1 - x0, y1 - y0)
    e = complex(x1, y1) - u / abs(u) * 18
    return merge(pen(f"M{x0} {y0} L{e.real:.1f} {e.imag:.1f}", t), head(x1, y1, deg, s, t))


def vwave(h, amp, halves, x=0):
    """A smooth vertical wiggle from top to bottom."""
    step = h / halves
    y = h / 2
    d = f"M{x} {y}"
    for i in range(halves):
        a = amp * 1.33 * (-1) ** i
        d += f" C{x + a} {y - step * 0.36} {x + a} {y - step * 0.64} {x} {y - step}"
        y -= step
    return d


def install(b):
    def put(cp, p, w=None, y=AXIS):
        w = round(w or p.width + 138)
        n = b.set(chr(cp), p.center(w / 2, y), w, SRC)
        b.feats["ssty"].pop(n, None)
        return n

    def pair(cps, p, w=None, y=AXIS):
        """Left form first; the second is its mirror image."""
        put(cps[0], p, w, y)
        put(cps[1], p.xf(a=-1), w, y)

    def base(cp, p, w=None, bottom=-6):
        put(cp, p, w, bottom + p.height / 2)

    def bracket(cps, p):
        """Fence spacing of fences.py: 70 outside, 40 inside, centred on the axis."""
        w = round(110 + p.width)
        for i, ch in enumerate(cps):
            q = p.xf(a=-1) if i else p
            q = q.move((40 if i else 70) - q.box[0]).center(y=AXIS)
            n = b.set(chr(ch), q, w, SRC)
            b.feats["ssty"].pop(n, None)

    def stack(p, q, g=74):
        return p.center(0, (p.height + g) / 2) + q.center(0, -(q.height + g) / 2)

    dot = dab(0, 0, 58)

    # Ring, frame, diamond and triangle masters.
    R, RT = 316, 75  # the ⊕ ring
    ring = circle(R, R, RT)
    square = frame(strokes.SQUARE, 1, T)  # the ⊞ frame, 600 across
    diamond = pen(strokes.DIAMOND, 64)  # the ◇ of geometry.py
    tri = frame(strokes.TRIANGLE, 1.46, 72)  # the △ of classroom.py, weight kept

    # ----- Miscellaneous Mathematical Symbols-A, U+27C0-27EF -----

    # Three rays: up, along, and the receding diagonal between them.
    base(0x27C0, pen(f"M0 590 {UP} 0 0 {ALONG} 600 0 M30 30 L470 470", T))
    small = frame(strokes.TRIANGLE, 0.66, 64).move(0, -40)
    put(0x27C1, tri + small)
    # Perpendicular: a relation, wider and lower than the up tack ⊥.
    base(0x27C2, pen("M-300 8 Q-10 18 300 10 M2 560 L-2 14", T), REL, -26)
    subset = pen(strokes.SUBSET, 80)
    pair((0x27C3, 0x27C4), subset + circle(86, 86, 56).move(52, 2), REL)
    # ⟅ ⟆: the bag fences. ⟆ swings as an integral; ⟅ is its mirror.
    bag = pen(
        "M150 400 C135 500 20 505 5 395 C-10 260 60 130 50 0 "
        "C40 -140 -15 -260 -25 -400 C-35 -505 -140 -505 -160 -410",
        80,
    )
    bracket((0x27C6, 0x27C5), bag.fit(h=H))
    # ⟇ ⟑: an open ∨ ∧ with room for the dot inside the arms.
    vee = pen("M-262 262 Q-120 0 0 -262 Q120 0 262 262", 80)
    put(0x27C7, vee + dab(0, 70, 52), 770)
    put(0x27D1, vee.rotate(180) + dab(0, -70, 52), 770)
    slash = pen("M-120 -270 L120 270", 78)
    put(0x27C8, slash.xf(a=-1).move(-375) + subset.move(130), 1070)
    put(0x27C9, subset.xf(a=-1).move(-130) + slash.move(375), 1070)
    diag = pen("M-390 -470 L390 470", 72)
    put(0x27CB, diag, 900, 270)
    put(0x27CD, diag.xf(a=-1), 900, 270)
    # Long division: the bracket bows down from its bar, which runs over the dividend.
    put(0x27CC, pen("M330 820 H40 C190 600 210 120 30 -260", 78), 380, 300)
    put(0x27D0, diamond + dab(0, 0, 66))
    put(0x27D2, merge(subset, pen(strokes.MEMBERSHIP_BAR, 78)).rotate(90), 770)
    corner = pen("M-260 -240 L240 -240 L240 300", T)
    put(0x27D3, corner + dot.move(-40, -30), REL)
    put(0x27D4, corner.rotate(180) + dot.move(40, 30), REL)
    # Joins: the ⋈ cross with tails ruled outwards from the closing bars.
    cross = strokes.BOWTIE
    left = strokes.BOWTIE_END
    tail = "M-293 259 H-480 M-289 -251 H-480"
    right = "M293 259 Q284 -2 289 -251"
    rtail = "M293 259 H480 M289 -251 H480"
    put(0x27D5, pen(" ".join([cross, left, right, tail]), 77))
    put(0x27D6, pen(" ".join([cross, left, right, rtail]), 77))
    put(0x27D7, pen(" ".join([cross, left, right, tail, rtail]), 77))
    tack = pen("M-360 0 Q-20 12 360 4 M0 0 Q-12 465 -6 930", 80)
    put(0x27D8, tack, 860)
    put(0x27D9, tack.rotate(180), 860)
    stems = "M-70 300 L-72 -300 M70 300 L72 -300"
    double = " M-70 100 H-400 M-70 -100 H-400 M70 100 H400 M70 -100 H400"
    put(0x27DA, pen(stems + double, T), 960)
    put(0x27DB, pen(stems + " M-70 0 H-400 M70 0 H400", T), 960)
    put(0x27DC, merge(circle(132, 132, 65).move(-229), wipe(482, 74).move(134)))
    long_tack = pen("M0 230 Q-8 0 0 -230 M0 0 C400 -10 900 10 1360 0", T)
    pair((0x27DD, 0x27DE), long_tack, 1540)
    up_tack = pen("M-280 0 Q0 8 280 2 M0 0 Q-8 250 -2 500", T)
    put(0x27DF, merge(up_tack, circle(90, 90, 62).move(0, 620)), 700)
    lozenge = pen(strokes.LOZENGE, 74)
    put(0x27E0, merge(lozenge, pen("M-290 0 L290 0", 70)))
    sides = "C60 160 160 60 340 0 C160 -60 60 -160 0 -340 C-60 -160 -160 -60 -340 0"
    astroid = pen(f"M0 340 {sides} C-160 60 -60 160 0 340 Z", 70)
    put(0x27E1, astroid)
    pair((0x27E2, 0x27E3), merge(astroid, pen("M-340 0 H-520", 70)))
    box = frame(strokes.SQUARE, 1.15, 70)
    pair((0x27E4, 0x27E5), merge(box, pen("M-345 0 H-560", 70)))
    # Tortoise shells at the size of ❲ ❳, white (a second stem) and black (filled).
    nib = 72
    a = (H - nib) / 2
    w = 320
    shell = pen(f"M{w} {a} L0 {a - w} Q14 0 0 {w - a} L{w} {-a}", nib)
    k = 0.55 * w
    inner = f"M{k} {a - k} Q{k + 10} 0 {k} {k - a}"
    bracket((0x27EC, 0x27ED), merge(shell, pen(inner, 64)))
    fill = poly((w, a), (0, a - w), (0, w - a), (w, -a), (k, k - a), (k, a - k))
    bracket((0x2997, 0x2998), merge(shell, fill, pen(inner, 64)))
    # Flattened parentheses: a shallow bow, far flatter than ( ).
    flat = f"M105 {a} C25 {a * 0.6} 0 {a * 0.3} 0 0 C0 {-a * 0.3} 25 {-a * 0.6} 110 {-a}"
    bracket((0x27EE, 0x27EF), pen(flat, 84))

    # ----- Miscellaneous Mathematical Symbols-B, U+2980-29FF -----

    put(0x2981, dab(0, 0, 190), 640)
    put(0x2982, repeat(circle(66, 66, 54), 2, dy=300).center(0, 0), 380)
    image = pen(f"M200 {a} C-60 {a * 0.62} -60 {-a * 0.62} 200 {-a} Z", 80)
    bracket((0x2987, 0x2988), image)
    binding = pen(f"M200 {a} L-20 0 L200 {-a} Z", 80)
    bracket((0x2989, 0x298A), binding)
    sq = fence("[", H).center(0, 0)
    x0, y1 = sq.box[0] + 44, sq.box[3] - 50
    bracket((0x298B, 0x298C), sq + pen(f"M{x0 - 20} {-a - 130} H{x0 + 250}", 74))
    tick = pen(f"M{x0 + 10} {y1 - 10} L{x0 + 185} {y1 - 185}", 66)
    top = merge(sq, tick)  # tick in the top corner of the left bracket
    low = merge(sq, tick.xf(d=-1))  # tick in the bottom corner
    bracket((0x298D, 0x2990), top)  # ⦍ and its mirror ⦐: tick in the top corners
    bracket((0x298F, 0x298E), low)  # ⦏ and its mirror ⦎: tick in the bottom corners
    angle = fence("⟨", H).center(0, 0)
    bracket((0x2991, 0x2992), angle + dot.move(angle.box[0] + 170, 0))
    less = pen("M340 330 L-230 0 L340 -330", 80)
    bow = "M330 470 C70 300 70 -300 330 -470"
    bracket((0x2993, 0x2994), merge(less, pen(bow, 76)))
    more = less.xf(a=-1)
    bows = "M-90 470 C-350 300 -350 -300 -90 -470 M50 470 C-210 300 -210 -300 50 -470"
    bracket((0x2995, 0x2996), merge(more, pen(bows, 72)))
    put(0x2999, repeat(dab(0, 0, 52), 4, dy=270).center(0, 0), 300)
    zig = "".join(f" L{70 * (-1) ** i} {440 - 880 * (i + 1) / 9:.0f}" for i in range(8))
    zig = f"M0 440{zig} L0 -440"
    put(0x299A, pen(zig, 64), 360)

    # Angles. The vertex stands on the baseline; arcs cross both arms.
    def angle_d(deg, L=700, B=580):
        r = math.radians(deg)
        return f"M{L * math.cos(r):.0f} {L * math.sin(r):.0f} L0 0 {ALONG} {B} 0"

    ang = pen(angle_d(50), T)
    measured = merge(ang, pen(arc(330, -14, 64), 70))
    base(0x299B, measured.xf(a=-1), None, -90)
    base(0x299C, pen(f"M0 580 {UP} 0 0 {ALONG} 580 0 M0 200 H200 V0", T))
    elbow = pen(f"M0 580 {UP} 0 0 {ALONG} 580 0", T)
    base(0x299D, merge(elbow, pen(arc(250, 0, 90), 68)) + dab(98, 98, 50))
    s = b["s"].outline
    s = s.xf(a=230 / s.height, d=230 / s.height)
    base(0x299E, ang + s.center(440, 160))
    base(0x299F, pen(angle_d(30, 660, 620), T))
    spherical = pen(strokes.MEASURED_ARC, 73)
    put(0x29A0, spherical.xf(a=-1))
    put(0x29A1, spherical.rotate(90))
    base(0x29A2, ang.rotate(180))
    base(0x29A3, ang.xf(a=-1))
    underbar = pen("M-20 -150 Q290 -140 600 -148", 70)
    base(0x29A4, ang + underbar)
    base(0x29A5, (ang + underbar).xf(a=-1))
    oblique = pen(f"M-220 520 L0 0 {ALONG} 580 0", T)
    base(0x29A6, oblique)
    base(0x29A7, oblique.xf(d=-1))

    # Measured angles with an arrow on the open arm. A: arms along and at 50°.
    # V: arms up and at 45°. Mirrors and flips give the other three of each.
    tip_a = (700 * math.cos(math.radians(50)), 700 * math.sin(math.radians(50)))
    arm_a = merge(pen(f"M0 0 {ALONG} 580 0", T), ray(0, 0, *tip_a), pen(arc(330, -14, 64), 68))
    tip_v = (640 * math.cos(math.radians(40)), 640 * math.sin(math.radians(40)))
    arm_v = merge(pen("M0 0 Q-10 320 0 640", T), ray(0, 0, *tip_v), pen(arc(330, 26, 104), 68))
    for (ch_a, ch_v), (sx, sy) in zip(
        [(0x29A8, 0x29AC), (0x29A9, 0x29AD), (0x29AA, 0x29AE), (0x29AB, 0x29AF)],
        [(1, 1), (-1, 1), (1, -1), (-1, -1)],
    ):
        put(ch_a, arm_a.xf(a=sx, d=sy), None, AXIS + 20)
        put(ch_v, arm_v.xf(a=sx, d=sy), None, AXIS + 20)

    # Empty sets.
    empty = merge(circle(280, 288, 80), pen("M-226 -330 L256 346", 74))
    put(0x29B0, empty.xf(a=-1), 783)
    top = empty.box[3]
    put(0x29B1, empty + pen(f"M-250 {top + 90} H250", 70), 783)
    put(0x29B2, empty + circle(78, 78, 54).move(0, top + 120), 783)
    small = ray(-230, 0, 240, 0, 66, 0.42)
    put(0x29B3, empty + small.move(0, top + 110), 783)
    put(0x29B4, empty + small.xf(a=-1).move(0, top + 110), 783)

    # Circled signs on the ⊕ ring.
    r = R - 6
    inside = {
        0x29B5: "M-430 0 H430",
        0x29B6: f"M0 {r} V{-r}",
        0x29B7: f"M-80 {r - 40} V{-r + 40} M80 {r - 40} V{-r + 40}",
        0x29B8: f"M{-r * 0.707} {r * 0.707} L{r * 0.707} {-r * 0.707}",
        0x29B9: "M-170 -110 H170 M0 -110 V200",
        0x29BA: f"M{-r} 0 H{r} M0 0 Q-8 {r / 2} 0 {r}",
        0x29BB: "M-390 390 L390 -390 M-390 -390 L390 390",
        0x29BC: "M-170 -170 L170 170",
    }
    for cp, d in inside.items():
        q = merge(ring, pen(d, 72))
        if cp == 0x29BC:
            q = q + dab(-112, 112, 50) + dab(112, -112, 50)
        put(cp, q, 862 if cp not in (0x29B5, 0x29BB) else None)
    put(0x29BD, merge(ring, ray(0, -470, 0, 520, 72, 0.5)), 862)
    put(0x29BE, ring + circle(104, 104, 56), 862)
    put(0x29BF, ring + dab(0, 0, 140), 862)
    lt = pen("M150 160 L-170 0 L150 -160", 72)
    pair((0x29C0, 0x29C1), merge(ring, lt), 862)
    put(0x29C2, ring + circle(76, 76, 56).move(R + 170, 0))
    put(0x29C3, merge(ring, pen(f"M{R} 90 H{R + 230} M{R} -90 H{R + 230}", 70)))

    # Squared signs on the ⊞ frame.
    c = 296
    for cp, q in {
        0x29C4: pen(f"M{-c} {-c} L{c} {c}", 72),
        0x29C5: pen(f"M{-c} {c} L{c} {-c}", 72),
        0x29C6: star(190, 68, 6),
        0x29C7: circle(118, 118, 60),
        0x29C8: frame(strokes.SQUARE, 0.45, 66),
    }.items():
        put(cp, merge(square, q) if cp in (0x29C4, 0x29C5) else square + q, 812)
    two = frame(strokes.SQUARE, 0.7, 70)
    put(0x29C9, merge(two.move(-106, 106), two.move(106, -106)))

    # Triangles on the △ master.
    peak, foot = tri.box[3], tri.box[1]
    put(0x29CA, tri + dab(0, peak + 110, 60))
    put(0x29CB, tri + pen(f"M{tri.box[0]} {foot - 110} H{tri.box[2]}", 72))
    put(0x29CC, merge(tri, s.xf(a=1.4, d=1.4).center(0, foot + 215)))
    put(0x29CD, merge(tri, pen(f"M{tri.box[0] - 90} {foot + 34} H{tri.box[2] + 90}", 72)))
    little = frame(strokes.TRIANGLE, 0.7, 68)
    put(0x29CE, stack(little.rotate(-90), little.rotate(90), 30))
    lefty = frame(strokes.TRIANGLE, 1, 72).rotate(90)  # the ⊲ of classroom.py
    stem = pen("M0 270 Q-10 0 0 -270", T)
    pair((0x29CF, 0x29D0), lefty + stem.move(lefty.box[2] + 120), 900)

    # Bowties, crosses and hourglasses on the ⋈ master.
    bowtie = pen(" ".join([cross, left, right]), 77)
    wing = poly((-291, 255), (0, 3), (-290, -249))
    put(0x29D1, merge(bowtie, wing), 804)
    put(0x29D2, merge(bowtie, wing.xf(a=-1)), 804)
    put(0x29D3, merge(bowtie, wing, wing.xf(a=-1)), 804)
    times = pen(" ".join([cross, left]), 77)
    put(0x29D4, merge(times, wing), 804)
    put(0x29D5, merge(times, wing).xf(a=-1), 804)
    put(0x29D6, bowtie.rotate(90), 700)
    put(0x29D7, merge(bowtie, wing, wing.xf(a=-1)).rotate(90), 700)

    wiggle = pen(vwave(860, 62, 7), 66)
    pair((0x29D8, 0x29D9), wiggle, 340)
    pair((0x29DA, 0x29DB), repeat(wiggle, 2, 170).center(0, 0), 510)

    lobe = pen(strokes.LOOP, 81)
    infinity = merge(lobe, lobe.rotate(180))
    open_lobe = pen("M0 0 C157 -253 373 -198 377 -9 C379 100 350 180 290 236", 81)
    put(0x29DC, merge(lobe, open_lobe), 963)
    put(0x29DD, stack(pen("M-300 -40 C-180 120 180 120 300 -40", 70), infinity, 50), 963)
    put(0x29DE, merge(infinity, pen("M0 460 L0 -460", 74)), 963)
    eye = circle(118, 118, 62)
    put(0x29DF, merge(eye.move(-420), wipe(600, 72), eye.move(420)))
    # A raised square: an outer contour along the top and left, bevelled at both ends.
    put(0x29E0, merge(box, pen("M-345 -345 L-440 -250 V440 H250 L345 345", 66)))
    put(0x29E1, stack(pen("M-300 -130 L300 190 L300 -130 Z", 72), pen("M-300 0 H300", 72), 90))
    sha = "M-300 420 Q-290 200 -300 0 H300 Q290 200 300 420 M0 420 Q-6 210 0 0"
    base(0x29E2, pen(sha, T))
    slants = "M-130 -420 L20 420 M40 -420 L190 420"
    rails = repeat(wipe(520, 72), 2, dy=214).center(0, 0)
    put(0x29E3, merge(rails, pen(slants, 72)).center(0, 0), REL)
    tilde = pen(strokes.SHORT_TILDE, 70)
    put(0x29E4, stack(tilde, merge(rails, pen(slants, 72)), 50), REL)
    put(0x29E5, merge(repeat(wipe(520, 72), 3, dy=180).center(0, 0), pen(slants, 72)), REL)
    posts = "M-280 300 Q-290 0 -280 -300 M280 300 Q290 0 280 -300"
    put(0x29E6, pen(posts + " M-280 100 H280 M-280 -100 H280", T), 840)
    put(0x29E7, merge(rails, pen("M0 470 Q-8 0 0 -470", 74)), REL)

    down = tri.rotate(180)
    half = poly((0, -600), (-600, 600), (0, 600))
    put(0x29E8, merge(down, clip(solid(down), half)))
    put(0x29E9, merge(down, clip(solid(down), half.xf(a=-1))))

    def below(shape):
        y = shape.box[1]
        return merge(shape, ray(0, y + 20, 0, y - 330, 72, 0.48))

    medium = pen(strokes.DIAMOND, 66, scale=0.82)
    put(0x29EA, below(solid(medium)))
    disk = circle(250, 252, 72)
    put(0x29EC, below(disk))
    put(0x29ED, below(solid(disk)))

    for cp, shape in [
        (0x29EE, frame(strokes.SQUARE, 0.8, 70)),
        (0x29F0, pen(strokes.DIAMOND, 66, scale=0.7)),
        (0x29F2, circle(240, 242, 70)),
    ]:
        h = shape.height / 2 + 170
        beam = pen(f"M0 {h} V{-h} M-120 {h} H120 M-120 {-h} H120", 66)
        put(cp, merge(hollow(beam, solid(shape)), shape))
        put(cp + 1, merge(beam, solid(shape)))

    put(0x29F4, repeat(dot, 2, dy=284).center(-420, 0) + ray(-260, 0, 420, 0, 76, 0.6))
    put(0x29F5, pen("M-180 520 L180 -470", 78), 520, 260)
    solidus = pen("M-140 -340 L140 340", 78)
    put(0x29F6, solidus + pen("M30 480 H260", 70))
    put(0x29F7, merge(solidus.xf(a=-1), pen("M-160 0 H160", 70)))

    def pluses(n):
        upright = pen("M0 -270 Q-8 0 0 270", 84)
        stems = (upright.move(200 * (i - (n - 1) / 2)) for i in range(n))
        return merge(wipe(320 + 200 * n, 84), *stems)

    put(0x29FA, pluses(2), 920)
    put(0x29FB, pluses(3), 1120)
    curved = pen(f"M250 {a} C180 200 100 60 0 0 C100 -60 180 -200 250 {-a}", 80)
    bracket((0x29FC, 0x29FD), curved)
    # Tiny and miny: arms pinched at the centre and flared at the ends.
    arm = pen("M20 -12 L240 -40 Q252 0 240 40 L20 12 Z", 30)
    arm = merge(arm, poly((20, -12), (240, -40), (240, 40), (20, 12)))
    put(0x29FE, merge(*(arm.rotate(90 * i) for i in range(4)), dab(0, 0, 30)))
    put(0x29FF, merge(arm, arm.xf(a=-1), rect(-30, -24, 30, 24)))

    # ----- Miscellaneous Symbols and Arrows, U+2B12-2B2F and U+2B50-2B54 -----
    # The ◧ ◩ masters of geometry.py: a 746 frame and its ink.
    def gput(cp, p, w=None):
        put(cp, p, w or p.width + 136)

    square = pen(strokes.SQUARE, 76).center(0, 0).fit(746, 746)  # □ as geometry.py fits it
    block = solid(square)
    for cp, mask in [
        (0x2B12, rect(-500, 0, 500, 500)),
        (0x2B13, rect(-500, -500, 500, 0)),
        (0x2B14, poly((-500, 500), (500, 500), (500, -500))),
        (0x2B15, poly((-500, 500), (-500, -500), (500, -500))),
    ]:
        gput(cp, merge(square, clip(block, mask)))
    full = solid(diamond)
    for cp, mask in [
        (0x2B16, rect(-500, -500, 0, 500)),
        (0x2B17, rect(0, -500, 500, 500)),
        (0x2B18, rect(-500, 0, 500, 500)),
        (0x2B19, rect(-500, -500, 500, 0)),
    ]:
        gput(cp, merge(diamond, clip(full, mask)))
    edge = 340
    dots = Ink()
    for i in range(4):
        for j in range(4):
            dots += dab(-edge + 2 * edge * j / 4, edge, 34).rotate(90 * i)
    gput(0x2B1A, dots)
    large = pen(
        "M-415 405 Q60 420 420 408 Q412 40 415 -418 Q-10 -405 -414 -416 Q-424 -40 -415 405 Z", 70
    )
    gput(0x2B1B, solid(large))
    gput(0x2B1C, large)
    gput(0x2B1D, solid(frame(strokes.SQUARE, 0.26, 40)), 300)
    gput(0x2B1E, frame(strokes.SQUARE, 0.3, 48), 320)

    def polygon(n, r, start, t=G):
        turns = [math.radians(start + 360 * k / n) for k in range(n)]
        d = "M" + " L".join(f"{r * math.cos(u):.0f} {r * math.sin(u):.0f}" for u in turns) + " Z"
        return pen(d, t)

    pentagon = polygon(5, 450, 90)
    gput(0x2B1F, solid(pentagon))
    gput(0x2B20, pentagon)
    hexagon = polygon(6, 450, 90)
    gput(0x2B21, hexagon)
    gput(0x2B22, solid(hexagon))
    gput(0x2B23, solid(polygon(6, 450, 0)))
    gput(0x2B24, dab(0, 0, 470))
    gput(0x2B25, solid(pen(strokes.DIAMOND, 64, scale=0.8)))
    gput(0x2B26, pen(strokes.DIAMOND, 64, scale=0.8))
    gput(0x2B27, solid(pen(strokes.LOZENGE, 66, scale=0.82)))
    gput(0x2B28, pen(strokes.LOZENGE, 66, scale=0.82))
    gput(0x2B29, solid(pen(strokes.DIAMOND, 50, scale=0.56)))
    gput(0x2B2A, solid(pen(strokes.LOZENGE, 52, scale=0.58)))
    gput(0x2B2B, pen(strokes.LOZENGE, 52, scale=0.58))
    ellipse = circle(400, 260, G)
    gput(0x2B2C, solid(ellipse))
    gput(0x2B2D, ellipse)
    gput(0x2B2E, solid(ellipse.rotate(90)))
    gput(0x2B2F, ellipse.rotate(90))
    gput(0x2B50, pen(strokes.STAR, 64, scale=1.22))
    gput(0x2B51, solid(pen(strokes.STAR, 60, scale=1.04)))
    gput(0x2B52, pen(strokes.STAR, 58, scale=1.04))
    house = polygon(5, 450, 0)
    gput(0x2B53, solid(house))
    gput(0x2B54, house)
