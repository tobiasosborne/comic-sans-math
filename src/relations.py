"""Supplemental mathematical operators, nested relations and display forms.

Every sign is composed from the parent marker families (< ≺ ⊂ ∪ ∧ = ∼ ⊢ ∫ Σ)
with the same nib, so a relation and its decorated relatives keep one colour.
Sized forms (.large, .v1, .v2, ⫼'s .ext piece) and the FE00 variation forms
(.var) are drawn here too, under the names the MATH and cmap tables use.
Call install(b) after supplemental.install and before ams.install.
"""

import math
import re

import pathops

import strokes
from ink import AXIS, Ink, oval, rect, repeat
from marker import dab, hollow, merge, pen
from operators import big, circle, cup, integral, sigma
from scribbles import plus_sign, times_sign, wipe

W = 781  # advance of the elementary relations
SOURCE = "Marker / relations"

# Centre lines of the scribbles < ≺ ⊂ and classroom △, re-drawn here at other
# sizes so a nested or reduced member keeps the full nib.


def tf(d, sx=1.0, sy=None, dx=0.0, dy=0.0):
    """Affine copy of an absolute M/L/C/Q/Z centre line."""
    sy = sx if sy is None else sy
    out, xy = [], []
    for tok in re.findall(r"[A-Za-z]|-?\d+(?:\.\d+)?", d):
        if tok.isalpha():
            out.append(tok)
            continue
        xy.append(float(tok))
        if len(xy) == 2:
            out.append(f"{xy[0] * sx + dx:.1f} {xy[1] * sy + dy:.1f}")
            xy = []
    return " ".join(out)


def chevron(w, h, t=80, src=strokes.LESS):
    """The < (or ≺) centre line with its apex at x=-w/2 and open ends at x=+w/2."""
    return pen(tf(src, w / 549, h / 501, -w / 2 + 269 * w / 549), t)


def nest(w, h, k, t=80, gap=66):
    """k chevrons nested with parallel arms, all open ends on x=+w/2."""
    d = (gap + t) * math.hypot(w, h / 2) / (h / 2)  # apex step for a parallel gap
    return merge(*(chevron(w - j * d, h * (w - j * d) / w, t).move(j * d / 2) for j in range(k)))


def arc(cx, cy, r, a0, a1, ry=None):
    """Elliptical arc between angles in degrees, as a cubic centre line."""
    ry = ry or r
    n = max(1, math.ceil(abs(a1 - a0) / 90))
    step = math.radians(a1 - a0) / n
    k = 4 / 3 * math.tan(step / 4)
    a = math.radians(a0)
    d = f"M{cx + r * math.cos(a):.1f} {cy + ry * math.sin(a):.1f}"
    for _ in range(n):
        e = a + step
        c, s, C, S = math.cos(a), math.sin(a), math.cos(e), math.sin(e)
        pts = [(c - k * s, s + k * c), (C + k * S, S - k * C), (C, S)]
        d += " C" + " ".join(f"{cx + r * u:.1f} {cy + ry * v:.1f}" for u, v in pts)
        a = e
    return d


def stack(*parts, gap=70):
    """Top to bottom, each part centred on x=0; the result is centred on the origin."""
    gaps = list(gap) if isinstance(gap, (list, tuple)) else [gap] * (len(parts) - 1)
    out, y = Ink(), 0
    for i, p in enumerate(parts):
        y -= gaps[i - 1] if i else 0
        out += p.center(0, y - p.height / 2)
        y -= p.height
    return out.center(0, 0)


def beside(*parts, gap=60):
    out, x = Ink(), 0
    for p in parts:
        out += p.center(x + p.width / 2, 0)
        x += p.width + gap
    return out.center(0, 0)


def lines(*pts, closed=False):
    """Polyline centre line through (x, y) points."""
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return d + (" Z" if closed else "")


def slice_x(p, y):
    """Centre of the ink crossing height y: an integral's stem position."""
    a, s = pathops.Path(), pathops.Path()
    p.replay(a.getPen())
    rect(-3000, y - 1, 3000, y + 1).replay(s.getPen())
    out = Ink()
    pathops.op(a, s, pathops.PathOp.INTERSECTION).draw(out)
    return (out.box[0] + out.box[2]) / 2


def install(b):
    def mark(ch):
        return b[ch].outline.center(0, 0)

    def put(key, p, w=W, y=AXIS, source=SOURCE):
        w = w or round(p.width + 138)
        n = b.set(key, p.center(w / 2, y), w, source)
        b.feats["ssty"].pop(n, None)
        return n

    def pair(chars, p, w=W, y=AXIS):
        """A left-facing drawing and its mirror share one advance."""
        w = w or round(p.width + 138)
        for ch, s in zip(chars, (1, -1)):
            put(ch, p.xf(a=s), w, y)

    def struck(p, t=60, lean=0.36, over=64):
        """Short denial stroke through a reduced lower member."""
        h = p.height / 2 + over
        return merge(p, pen(f"M{-h * lean} {-h} L{h * lean} {h}", t))

    dot = dab(0, 0, 58)
    minus, eq, wave, approx = mark("−"), mark("="), mark("∼"), mark("≈")
    lt = mark("<")
    rel = lt.fit(h=455)  # the reduced < of ≤ ⩽ ≶
    gtr = rel.xf(a=-1)
    slant = pen("M-271 92 L268 -105", 75)  # the lower stroke of ⩽
    les = mark("⩽")
    bump = pen(strokes.BUMP, 75)  # of ≎ ≏

    # Less-than family. Each drawing faces left; pair() mirrors it.
    question = merge(
        pen("M-66 92 C-58 222 132 214 116 104 C104 34 12 44 12 -34", 58), dab(12, -118, 40)
    )
    pair("⩹⩺", merge(lt, circle(66, 66, 50).move(92)))
    for ch, s in [("⩻", 1), ("⩼", -1)]:
        # The question mark is never mirrored.
        put(ch, rel.xf(a=s).move(y=-100) + question.move(105 * s, 300))
    pair("⩿⪀", les + dot.move(78, 112))
    pair("⪁⪂", les + dot.move(-170, 306))
    pair("⪃⪄", les + dot.move(267, 450))
    pair("⪋⪌", stack(rel, eq, gtr, gap=61))
    pair("⪍⪎", stack(rel, mark("≃"), gap=61))
    pair("⪏⪐", stack(rel, wave, gtr, gap=61))
    pair("⪑⪒", stack(rel, gtr, eq, gap=61))
    pair("⪓⪔", stack(les, les.xf(a=-1), gap=56))
    pair("⪕⪖", les.xf(d=-1))
    pair("⪗⪘", les.xf(d=-1) + dot.move(78, -112))
    pair("⪙⪚", stack(eq, rel, gap=63))
    double = stack(rel, slant, slant, gap=[-31, 40])
    pair("⫹⫺", double)
    pair("⪛⪜", double.xf(d=-1))
    pair("⪝⪞", stack(wave, rel, gap=63))
    pair("⪟⪠", stack(wave, rel, eq, gap=61))
    for ch, s in [("⪝", 1), ("⪞", -1)]:
        # The variant lays the tilde along the upper arm.
        p = rel.xf(a=s) + wave.fit(430).rotate(24 * s).move(-60 * s, 330)
        put(b.n(ch) + ".var", p)
    nested = nest(620, 540, 2)
    pair("⪡⪢", nested)
    put("⪣", stack(nested, wipe(660, 78), gap=64), None)
    pair("⫷⫸", nest(1000, 780, 3, 76, 52), None)
    v = chevron(470, 540)
    put("⪤", merge(v.move(110), v.xf(a=-1).move(-110)), None)
    put("⪥", beside(v.xf(a=-1), v, gap=36), None)
    closed = merge(lt, pen("M278 254 C350 113 352 -108 271 -242", 80))
    pair("⪦⪧", closed)
    pair("⪨⪩", stack(closed.fit(h=455), slant, gap=-31))
    smaller = merge(lt, pen("M-262 3 Q20 -6 300 2", 78))
    pair("⪪⪫", smaller)
    pair("⪬⪭", stack(smaller.fit(h=455), minus, gap=67))
    for ch, s in [("⪬", 1), ("⪭", -1)]:
        put(b.n(ch) + ".var", stack(smaller.fit(h=455), slant, gap=-31).xf(a=s))
    put("⪮", stack(bump, eq, gap=46))

    # Precedes family, on the reduced ≺ of ≼ ≾.
    pre = mark("≺").fit(h=466)
    bar_ne = merge(minus.fit(452), pen("M-84 -104 L85 93", 60))  # the stroke of ⪇
    pair("⪯⪰", stack(pre, minus, gap=65))
    pair("⪱⪲", stack(pre, bar_ne, gap=40))
    pair("⪳⪴", stack(pre, eq, gap=63))
    pair("⪵⪶", stack(pre, struck(eq), gap=40))
    pair("⪷⪸", stack(pre, approx, gap=63))
    pair("⪹⪺", stack(pre, struck(approx), gap=40))
    curl = chevron(521, 546, 79, strokes.PRECEDES)
    pair("⪻⪼", merge(curl.move(-170), curl.move(170)), None)

    # Subset family.
    subset = mark("⊂")
    sub_eq = mark("⊆")
    small = pen(strokes.SUBSET, 80, scale=0.66).center(0, 0)
    pair("⪽⪾", subset + dot.move(60))
    pair("⪿⫀", stack(subset, plus_sign(0.44), gap=42))
    pair("⫁⫂", stack(subset, times_sign(0.5), gap=42))
    pair("⫃⫄", stack(dot, sub_eq, gap=66))
    pair("⫇⫈", stack(subset, wave, gap=58))
    pair("⫉⫊", stack(subset, approx, gap=58))
    # variants.py handles ⫋ and ⫌ with the other long AMS negations.
    pair("⫍⫎", pen("M640 246 L-556 251 Q-563 0 -555 -248 L-130 -244", 82), None)
    xr = subset.box[2] - 41
    closed_sub = merge(
        subset, pen(f"M{xr} {subset.box[3] - 41} Q{xr + 9} 0 {xr - 3} {subset.box[1] + 41}", 82)
    )
    pair("⫏⫐", closed_sub)
    pair("⫑⫒", stack(closed_sub, minus, gap=71))
    sup = small.xf(a=-1)
    put("⫓", stack(small, sup, gap=74))
    put("⫔", stack(sup, small, gap=74))
    put("⫕", stack(small, small, gap=74))
    put("⫖", stack(sup, sup, gap=74))
    # Forks on the ∩ ∪ bowls of ⋔; ⫙ is ∈ turned to open downwards.
    capb, cupb = mark("∩"), mark("∪")
    put("⫙", mark("∈").rotate(-90), 770)
    lo, hi = capb.box[1], capb.box[3]
    put(
        "⫚",
        merge(capb, pen(f"M0 {lo - 120} L2 {hi + 110} M-150 {hi + 110} L150 {hi + 112}", 76)),
        770,
    )
    put("⫛", merge(capb, pen(f"M0 {lo - 120} L2 {hi + 120}", 76)), 770)
    fork = merge(cupb, pen(f"M0 {cupb.box[3] + 110} L1 {cupb.box[1] + 30}", 76))
    put("⫝", fork, 770)
    h = fork.height / 2 + 40
    # Offset so the slash meets the stem without pinching a sliver counter.
    put("\u2adc", merge(fork, pen(f"M{60 - h * 0.42} {-h} Q38 -13 {60 + h * 0.42} {h}", 69)), 770)
    put("⫗", beside(subset.xf(a=-1), subset, gap=70), None)
    put("⫘", merge(beside(subset.xf(a=-1), subset, gap=70), wipe(330, 76)), None)

    # Union and intersection family, from operators.cup.
    def cupd(w=524, h=539, t=83, kind="round"):
        return cup(w, h, t, kind).center(0, 0)

    U, N = cupd(), cupd().xf(d=-1)
    Us, Ns = cupd(400, 330, 80), cupd(400, 330, 80).xf(d=-1)
    put("⩀", N + dot.move(0, -54), 770)
    put("⩁", merge(U, wipe(250, 74).move(y=44)), 770)
    put("⩂", stack(wipe(560, 76), U, gap=70), 770)
    put("⩃", stack(wipe(560, 76), N, gap=70), 770)
    put("⩄", merge(N, cupd(230, 250, 70, "vee").xf(d=-1).move(0, -98)), 770)
    put("⩅", merge(U, cupd(230, 250, 70, "vee").move(0, 98)), 770)
    put("⩆", stack(Us, Ns, gap=80), 770)
    put("⩇", stack(Ns, Us, gap=80), 770)
    put("⩈", stack(Us, wipe(470, 74), Ns, gap=60), 770)
    put("⩉", stack(Ns, wipe(470, 74), Us, gap=60), 770)
    pairU = merge(cupd(440, 470, 80).move(-220), cupd(440, 470, 80).move(220))
    put("⩊", pairU, None)
    put("⩋", pairU.xf(d=-1), None)
    top = U.box[3] - 38
    serif = pen(f"M-345 {top} Q0 {top + 8} 345 {top}", 80)
    put("⩌", merge(U, serif), 830)
    put("⩍", merge(U, serif).xf(d=-1), 830)
    a, o = 100, 42
    smash = pen(
        "".join(
            f"M{x - a} {x + a} L{x + a} {x - a} M{-x - a} {x - a} L{a - x} {x + a} "
            for x in (-o, o)
        ),
        48,
    )
    put("⩐", merge(U, serif) + smash.move(0, 40), 830)
    sq = cupd(kind="square")
    put("⩎", merge(sq.xf(d=-1), cupd(330, 400, 76, "square").xf(d=-1).move(0, -70)), 770)
    put("⩏", merge(sq, cupd(330, 400, 76, "square").move(0, 70)), 770)

    # And and or family.
    V, A = cupd(kind="vee"), cupd(kind="vee").xf(d=-1)
    put("⩑", stack(dot, A, gap=70), 770)
    put("⩒", stack(dot, V, gap=70), 770)
    innerA = cupd(524 * 0.48, 539 * 0.48, 66, "vee").xf(d=-1)
    dbl = merge(A, innerA.move(0, A.box[1] - innerA.box[1]))
    put("⩓", dbl, 770)
    put("⩔", dbl.xf(d=-1), 770)
    twin = merge(A.move(-125), A.move(125))
    put("⩕", twin, None)
    put("⩖", twin.xf(d=-1), None)
    put("⩗", pen("M-225 270 Q-218 0 -226 -268 L238 266", 83), 770)
    put("⩘", pen("M-238 -266 L226 268 Q218 0 225 -270", 83), 770)
    put("⩙", merge(V, A), 770)
    stemA = merge(A, pen(f"M0 {A.box[3] - 40} L2 {A.box[1] + 4}", 76))
    put("⩚", stemA, 770)
    put("⩛", stemA.xf(d=-1), 770)
    put("⩜", merge(A, wipe(470, 74).move(y=-40)), 770)
    put("⩝", merge(V, wipe(470, 74).move(y=40)), 770)
    bars = repeat(wipe(520, 72), 2, dy=150).center(0, 0)
    put("⩞", stack(bars, A, gap=66), 770)
    put("⩟", stack(A, wipe(560, 76), gap=66), 770)
    put("⩠", stack(A, bars, gap=66), 770)
    # A reduced vee standing on the baseline, as STIX and the Unicode chart place it.
    put("⩡", stack(cupd(330, 320, 78, "vee"), wipe(400, 74), gap=60), 770, y=245)
    put("⩢", stack(bars, V, gap=66), 770)
    put("⩣", stack(V, bars, gap=66), 770)

    # Z notation and large relations.
    tri = pen("M-500 2 L470 -540 Q478 0 470 540 Z", 94)
    pair("⩤⩥", merge(tri, pen("M-480 2 L460 2", 86)), None)
    put("⨞", pen("M-470 2 L440 -520 Q448 0 440 520 Z", 100), None)
    put("⨝", pen("M-520 520 L520 -505 Q533 0 518 515 L-520 -505 Q-532 0 -520 520", 98), None)
    ring = circle(66, 66, 50)
    comma = merge(pen("M30 30 C42 -40 6 -120 -60 -170", 74), dab(26, 12, 56))
    put("⨾", stack(ring, comma, gap=52), None, y=165)  # a fat semicolon
    big_comma = merge(pen("M52 52 C76 -80 10 -230 -116 -320", 94), dab(46, 30, 96))
    put("⨟", stack(circle(112, 112, 70), big_comma, gap=78), None, y=140)
    zv = chevron(700, 700, 90).xf(a=-1)
    put("⨠", merge(zv.move(-215), zv.move(215)), None)
    # y=None keeps the drawn depth: the projection stem descends like a large operator.
    put("⨡", pen("M-60 -300 Q-70 250 -58 820 L150 610", 92), None, y=None)
    put("⫾", pen("M-70 -360 L70 -360 Q66 0 70 360 L-70 360 Q-66 0 -70 -360 Z", 70), None)

    # Supplemental arithmetic signs.
    circled = mark("⊗")
    hat = pen(strokes.SHORT_HAT, 68)
    put("⨶", stack(hat, circled, gap=60), 862)
    put("⨷", merge(circled, circle(470, 470, 72)), None)
    obelus = wipe(380, 75) + dab(0, 152, 52) + dab(0, -152, 52)
    put("⨸", merge(circle(316, 316, 75), obelus), 862)
    big_tri = pen(strokes.TRIANGLE, 76, scale=1.5).center(0, 0)
    for ch, inner in [("⨹", plus_sign(0.42)), ("⨺", wipe(230, 76)), ("⨻", times_sign(0.4))]:
        put(ch, big_tri + inner.move(0, -100), None)
    corner = pen("M-240 -2 Q0 4 238 0 L236 250", 80)
    pair("⨼⨽", corner, 614)
    tall = pen("M150 400 Q144 0 152 -390 L-150 -386", 80)
    for ch, s in [("⨼", 1), ("⨽", -1)]:
        put(b.n(ch) + ".var", tall.xf(a=s), 474)
    put(
        "⨿",
        pen("M-232 678 Q-224 340 -230 52 M232 678 Q226 360 230 52 M-336 0 Q0 10 336 -2", 86),
        None,
        y=339,
    )

    # Equals family.
    eqv = mark("≡")
    put("⩦", stack(eq, dot, gap=66))
    put("⩧", stack(dot, eqv, gap=66))
    put("⩨", merge(eqv, pen("M-80 -300 L-80 300 M80 -300 L80 300", 74)))
    put("⩩", merge(eqv, pen("M-140 -300 L-140 300 M0 -300 L0 300 M140 -300 L140 300", 70)))
    put("⩪", stack(dot, wave, gap=50))
    put("⩫", wave + dot.move(-160, -150) + dot.move(160, 150))
    put("⩬", stack(wave, minus, wave, gap=50))
    put("⩭", stack(dot, mark("≅"), gap=60))
    put("⩮", stack(mark("∗").fit(290, 290), eq, gap=50))
    put("⩯", stack(hat, approx, gap=46))
    put("⩰", stack(approx, eq, gap=50))
    put("⩱", stack(eq, plus_sign(0.66), gap=50))
    put("⩲", stack(plus_sign(0.66), eq, gap=50))
    put("⩳", stack(eq, wave, gap=50))
    colons = repeat(dot, 2, dy=214).center(0, 0)
    put("⩴", beside(colons, colons, eq.fit(470), gap=60), None)
    put("⩵", beside(eq.fit(440), eq.fit(440), gap=80), None)
    put("⩶", beside(eq.fit(440), eq.fit(440), eq.fit(440), gap=80), None)
    two = beside(dot, dot, gap=110)
    put("⩷", stack(two, eq, two, gap=56))
    put("⩸", stack(beside(dot, dot, dot, dot, gap=50), eqv, gap=60))

    # Tacks and turnstiles.
    put("⫞", pen("M90 -300 Q80 0 92 300 M-150 2 L80 0", 80), None)
    down = pen("M-200 150 L200 152 M0 150 L2 -150", 80)
    put("⫟", down, 640)
    put("⫠", down.xf(d=-1), 640)
    s = b[b.feats["ssty"][b.n("s")][1]].outline
    up = mark("⊥")
    s = s.xf(a=0.5, d=0.5)
    put("⫡", up + s.center(191, up.box[1] + s.height / 2 + 137), None, y=322)
    put(
        "⫢",
        pen(
            "M-240 -300 Q-248 0 -240 300 M-230 170 L240 170 M-230 0 L240 0 M-230 -170 L240 -170", 76
        ),
        None,
    )
    put("⫣", mark("⊩").xf(a=-1), 860)
    put("⫤", mark("⊨").xf(a=-1), 805)
    put("⫥", mark("⊫").xf(a=-1), 860)
    put("⫦", pen("M-120 -300 Q-128 0 -120 300 M100 -300 Q92 0 100 300 M-115 0 L330 0", 76), None)
    put("⫧", stack(wipe(400, 76), down, gap=56), 640)
    put("⫨", stack(down.xf(d=-1), wipe(400, 76), gap=56), 640)
    put("⫩", stack(down.xf(d=-1), down, gap=60), 640)
    put("⫪", pen("M-250 300 L250 302 M-110 300 L-108 -300 M110 300 L112 -300", 78))
    put("⫫", pen("M-250 300 L250 302 M-110 300 L-108 -300 M110 300 L112 -300", 78).xf(d=-1))
    notsign = pen("M-240 100 L230 100 L230 -200 M-240 -60 L230 -60", 78)
    put("⫬", notsign, 614)
    put("⫭", notsign.xf(a=-1), 614)
    put("⫮", mark("∤").xf(a=-1), 567)
    stick = pen("M0 -330 L2 190", 76)
    put("⫯", merge(stick, circle(70, 70, 54).move(0, 260)), 514)
    put("⫰", merge(stick.xf(d=-1), circle(70, 70, 54).move(0, -260)), 514)
    put(
        "⫱",
        merge(pen("M-150 330 L150 332 M0 330 L2 -190", 76), circle(70, 70, 54).move(0, -260)),
        514,
    )
    rails = pen("M-90 -460 Q-96 0 -90 460 M90 -460 Q84 0 90 460", 76)
    put("⫲", merge(rails, wipe(420, 74)), 560)
    put("⫳", merge(rails, wave.fit(598, 217)), 760)
    rails3 = pen("M-160 -460 Q-166 0 -160 460 M0 -460 Q-6 0 0 460 M160 -460 Q154 0 160 460", 76)
    put("⫴", rails3, 720)
    put("⫵", merge(rails3, wipe(560, 74)), 760)
    put("⫶", repeat(dot, 3, dy=290).center(0, 0), 320)
    slash = pen("M-194 -460 Q20 10 182 470", 78)
    put("⫻", repeat(slash, 3, 190), None)
    put("⫽", repeat(slash, 2, 190), None)

    _large(b)
    _integrals(b)


def _large(b):
    """Sized n-ary operators: text and display drawings by a common pen."""
    sizes = [(774, 910, 102), (1062, 1303, 113)]

    def rounds(f):
        return [f(w, h, t) for w, h, t in sizes]

    big(
        b,
        "⨃",
        rounds(lambda w, h, t: cup(w, h, t, "round").center(0, 0) + dab(0, h * 0.02, t * 0.72)),
        (1045, 1397),
    )
    for ch, d in [("⨇", -1), ("⨈", 1)]:

        def twin(w, h, t, d=d):
            return merge(
                *(cup(w, h, t, "vee").xf(d=d).center(x, 0) for x in (-w * 0.147, w * 0.147))
            )

        rows = rounds(twin)
        big(b, ch, rows, [round(p.width + 166) for p in rows])
    rows = []
    for a, t in [(430, 102), (640, 113)]:
        down = f"M{-a} {a} C{-a * 0.4} {a * 0.45} {a * 0.5} {-a * 0.5} {a} {-a}"
        rows.append(pen(f"{down} M{a} {a} Q{a * 0.3} {a * 0.25} {-a} {-a}", t))
    big(b, "⨉", rows, [round(p.width + 166) for p in rows])
    rows = []
    for i, (v, r) in enumerate([((547, 463), 150), ((745, 709), 214)]):
        s = sigma(i)
        rows.append(merge(s, circle(r, r, (92, 104)[i]).move(v[0] - r * 0.92, v[1])))
    big(b, "⨊", rows, (991, 1370))
    rows = []
    for i, k in enumerate((0.72, 1.0)):
        # The text Σ is reduced so the text ∫ stays under DisplayOperatorMinHeight.
        s = sigma(i).xf(a=k, d=k).center(0, 0)
        rows.append(merge(s, integral(i).center(s.width * 0.04, 0)))
    big(b, "⨋", rows, [round(p.width + 140) for p in rows], (217, 348))
    # Bars and white bars at the three operator sizes.
    for ch, num in [("⫼", 3), ("⫿", 0)]:
        n = b.n(ch)
        rows = []
        for i, h in enumerate([1040, 1420, 1850]):
            if num:
                p = repeat(pen(f"M0 0 C8 {h * 0.29} -11 {h * 0.6} 0 {h}", 84, 0.014), 3, 186)
                w = 640
            else:
                p = pen(f"M-80 0 L80 0 Q76 {h / 2} 80 {h} L-80 {h} Q-76 {h / 2} -80 0 Z", 78)
                w = 420
            name = b.set(n if not i else f"{n}.v{i}", p.center(w / 2, AXIS), w, "Marker / display")
            rows.append((name, p.height))
        parts = None
        if num:
            ext = b.set(
                n + ".ext",
                repeat(rect(0, 0, 84, 708), 3, 186).center(w / 2),
                w,
                "Marker / rule piece",
            )
            parts = [(ext, 0, 0, 700, 708), (ext, 1, 700, 700, 708)]
        b.variants(n, rows, parts=parts)
        b.feats["ssty"].pop(n, None)


def _integrals(b):
    """Integrals decorated as ∮ ⨍ are, around the operators.integral stem."""
    for ch in "⨐⨑⨒⨓⨔⨕⨖⨗⨙⨚":
        rows, widths = [], []
        for i in range(2):
            p = integral(i).center(0, 0)
            r, t = (224, 318)[i], (71, 81)[i]
            x0, xt, xb = slice_x(p, 0), slice_x(p, r), slice_x(p, -r)
            if ch == "⨐":
                p = merge(p, pen(arc(x0, 0, r, 40, 320), t))
            if ch == "⨑":
                end = arc(x0, 0, r, 200, 355)
                # A lower arc run anticlockwise, its head pointing up the right side.
                x, y = x0 + r * math.cos(math.radians(355)), r * math.sin(math.radians(355))
                head = pen(
                    lines((x - r * 0.42, y + r * 0.06), (x, y), (x + r * 0.1, y - r * 0.42)),
                    t * 0.9,
                )
                p = merge(p, pen(end, t), head)
            if ch in "⨒⨓":
                # The stem detours around the pole, which sits where the stem would pass.
                p = hollow(p, rect(-2000, -r + t / 2, 2000, r - t / 2))
                if ch == "⨒":
                    q = pen(lines((xt, r), (x0 + 1.25 * r, r), (x0 + 1.25 * r, -r), (xb, -r)), t)
                else:
                    q = pen(arc(x0, 0, r, 90, -90), t)
                    q = merge(q, pen(f"M{xt} {r} L{x0} {r} M{xb} {-r} L{x0} {-r}", t))
                p = merge(p, q) + dab(x0, 0, t * 0.95)
            if ch == "⨔":
                c = x0 + r * 0.78
                p = merge(p, circle(r * 0.78, r * 0.78, t).move(c)) + dab(c, 0, t * 0.9)
            if ch == "⨕":
                p = hollow(p, oval(x0, 0, r - t / 2))
                p = merge(p, circle(r, r, t).move(x0)) + dab(x0, 0, t * 1.05)
            if ch == "⨖":
                q = r * 0.82
                box = [(x0 - q, q), (x0 + q, q), (x0 + q, -q), (x0 - q, -q)]
                p = merge(p, pen(lines(*box, closed=True), t))
            if ch == "⨗":
                a0, a1 = x0 - 1.45 * r, x0 + 1.1 * r
                q = pen(lines((a1, 0), (a0, 0)), t)
                u, v, k = a0 + r * 0.5, a0 + r * 0.2, r * 0.48
                head = pen(f"M{u} {k} Q{v} {k / 4} {a0} 0 Q{v} {-k / 4} {u} {-k}", t)
                e = a1 + r * 0.55
                hook = pen(f"M{a1 - 10} 0 C{e} 0 {e} {-r * 0.62} {a1 - r * 0.05} {-r * 0.6}", t)
                p = merge(p, q, head, hook)
            if ch in "⨙⨚":
                q = cup(1.62 * r, 1.9 * r, t, "round").center(x0, 0)
                p = merge(p, q.xf(d=-1) if ch == "⨙" else q)
            rows.append(p)
            widths.append(max(p.width + 103, (767, 1094)[i]))
        big(b, ch, rows, widths, (217, 348))
