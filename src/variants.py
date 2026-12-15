"""Private AMS slots and Unicode variation sequences sharing the same drawing."""

from ink import AXIS, repeat
from marker import merge, pen
from operators import circle, cup, inside
from scribbles import wipe
from supplemental import stack


def install(b):
    selectors = {chr(u): n for u, v, n in b.uvs if v == 0xFE00 and n}

    def alternate(ch, p, w=None):
        w = w or b[ch].width
        b.set(selectors[ch], p.center(w / 2, AXIS), w, "Marker / variation " + ch)

    alternate("∅", merge(circle(201, 328, 78), pen("M-169 -385 L175 384", 66)), 593)
    for chars, kind in [("∪∩", "round"), ("⊔⊓", "square")]:
        ends = repeat(wipe(135, 66), 2, dx=524).center(0, 539)
        form = merge(cup(524, 539, 83, kind), ends)
        alternate(chars[0], form, 866)
        alternate(chars[1], form.xf(d=-1), 866)
    for ch in "⊕⊗":
        alternate(
            ch,
            circle(316, 316, 75)
            + (b["+"].outline.fit(401, 401) if ch == "⊕" else b["×"].outline.fit(337, 337)).center(
                0, 0
            ),
        )
    alternate("⊜", merge(circle(341, 348, 74), repeat(wipe(629, 69), 2, dy=172).center(0, 0)))

    # The long negations cut both the bowl and the rule. In the vertical
    # not-equals forms the denial stroke crosses the rules alone.
    for ch, parent in zip("≨≩⊊⊋⫋⫌", "≦≧⊆⊇⫅⫆"):
        g = b[parent].outline.center(0, 0)
        low = g.box[1] - 61
        if ch in "≨≩":
            slash = pen(f"M-3 {low} l7 405", 65)
        else:
            h = 515 if ch in "⫋⫌" else 353
            slash = pen(f"M-91 {low} l182 {h}", 64)
        alternate(ch, merge(g, slash))

    for i, flip in enumerate((1, -1)):
        rel = b["<>"[i]].outline.fit(h=430)
        wave = pen("M-272 11 C-67 331 46 -309 272 5", 72).xf(a=flip)
        alternate("≲≳"[i], stack(rel, wave, 15))
        slant = pen("M-264 107 Q-55 27 271 -95", 67).xf(a=flip)
        # One sloping rule between the two opposing angles.
        p = rel.center(0, 239) + slant + rel.rotate(180).center(0, -239)
        alternate("⋚⋛"[i], p)

    # Keep two optical sizes of the mathematical letterlike symbols.
    for ch in "ℏℓ⊕⊗":
        g = b[ch]
        for level, n in enumerate(b.feats["ssty"][b.n(ch)], 1):
            factor = 1 + 0.06 * level
            w = g.width * factor
            if ch in "⊕⊗":
                p = inside(ch, 708 + 32 * level, 75 + 7 * level).center(w / 2, AXIS)
            else:
                p = g.outline.xf(a=factor, d=1 + 0.016 * level)
            b.set(
                n,
                p,
                w,
                "Marker / script " + ch,
                g.ic * factor,
                None if g.accent is None else g.accent * factor,
            )
