"""Supplemental arithmetic operators, U+2A22 through U+2A35."""

import strokes
from ink import AXIS
from marker import dab, merge, pen
from operators import circle
from scribbles import plus_sign, times_sign, wipe

W = 781  # advance of + − × and the stacked siblings ∔ ∸ ≗
SOURCE = "Marker / supplemental operators"


def stack(p, q, g):
    return p.center(0, (p.height + g) / 2) + q.center(0, -(q.height + g) / 2)


def half(r, t, side):
    """Half of the ⊕ ring, open on the right for side=1. The ends turn just past
    the vertical diameter so the cut reads as a deliberate open bracket."""
    k = 0.5523 * r
    e = 0.06 * r
    p = pen(f"M{e} {r} C{-k} {r} {-r} {k} {-r} 0 C{-r} {-k} {-k} {-r} {e} {-r}", t, 0.033)
    return p if side > 0 else p.xf(a=-1)


def install(b):
    def mark(ch):
        return b[ch].outline.center(0, 0)

    def put(ch, p, w=W, y=AXIS):
        n = b.set(ch, p.center(w / 2, y), w, SOURCE)
        b.feats["ssty"].pop(n, None)
        return n

    plus, minus, times = mark("+"), mark("−"), mark("×")
    dot = dab(0, 0, 58)  # the dot of ∔ ∸
    ring = circle(80, 79, 54)  # A little smaller than the ring of ≗.
    tilde = pen(strokes.SHORT_TILDE, 70)

    # Accents above and below the plus. Round or wavy edges sit optically
    # farther than a dot, so they take 66 against ∔'s 74.
    put("⨢", stack(ring, plus, 66))
    put("⨣", stack(pen(strokes.SHORT_HAT, 68), plus, 66))
    put("⨤", stack(tilde, plus, 66))
    put("⨥", stack(plus, dot, 74))
    put("⨦", stack(plus, tilde, 66))

    # A true subscript: the plus stays on the axis and the scriptscript two
    # hangs under its right arm, so the ink is deliberately not centred.
    two = b[b.feats["ssty"][b.n("2")][1]].outline
    two = two.xf(a=0.5, d=0.5)
    sub = plus + two.move(103 - two.box[0], -102 - two.box[3])
    put("⨧", sub, round(sub.width + 138), AXIS + (sub.box[1] + sub.box[3]) / 2)

    # A solid triangle threaded on the lower stem, apex up, with a stem tail below.
    tri = b["▴"].outline.fit(344, 178).center(0, 0)
    put("⨨", merge(plus, tri.move(y=plus.box[1] + 52 + tri.height / 2)))

    # Minus family. The text comma takes a head so it cannot pass for an
    # acute stroke; the dots are those of ∔ ∸.
    comma = merge(b[","].outline, dab(150, 42, 50))
    put("⨩", stack(comma, minus, 74))
    put("⨪", stack(minus, dot, 74))
    lift = 203  # the dot height of ÷; the lateral shift separates ⨫ ⨬ from ÷
    for ch, s in [("⨫", -1), ("⨬", 1)]:
        put(ch, minus + dot.move(166 * s, lift) + dot.move(-166 * s, -lift))

    # Half circles: the ⊕ ring, opened, around a reduced master cross.
    # Both members of a pair share one advance; the cross is never mirrored.
    r, t = 316, 75
    for chars, cross in [("⨭⨮", plus_sign(0.6)), ("⨴⨵", times_sign(0.57))]:
        shapes = [half(r, t, side) + cross for side in (1, -1)]
        w = round(max(p.width for p in shapes) + 138)
        for ch, p in zip(chars, shapes):
            put(ch, p, w)

    # Vector product: a smaller, stiffer and heavier ×, distinct beside ×.
    put("⨯", pen("M-151 147 L153 -149 M-151 -147 L151 149", 100), 634)
    put("⨰", stack(dot, times, 74))
    put("⨱", stack(times, wipe(440, 84), 67))
    # The ⋉ ⋊ ⋈ cross, closed along the bottom instead of a side.
    put("⨲", pen("M-293 259 L296 -246 Q-2 -260 -289 -251 L287 258", 77), 804)
    # Smash product: each diagonal doubled around an open central diamond.
    a = 218
    d = "".join(
        f"M{o - a} {o + a} L{o + a} {o - a} M{-o - a} {o - a} L{a - o} {o + a} " for o in (-54, 54)
    )
    put("⨳", pen(d, 72))
