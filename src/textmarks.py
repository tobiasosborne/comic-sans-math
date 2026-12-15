"""Use the same handwriting in short words, labels and accented variable names."""

import unicodedata as ud

from ink import repeat
from marker import merge, pen
from operators import circle


def install(b):
    def put(ch, p, w=None):
        w = w or p.width + 102
        b.set(ch, p.center(w / 2), w, "Marker / text", accent=w / 2)
        b.feats["ssty"].pop(b.n(ch), None)

    for ch in "‘’“”":
        p = pen("M54 711 Q-7 653 13 570" if ch in "‘“" else "M65 720 Q74 621 14 574", 77)
        put(ch, repeat(p, 2, 146) if ch in "“”" else p)
    put("'", pen("M109 694 L91 523", 77), 224)
    put('"', repeat(pen("M109 694 L91 523", 77), 2, 160))
    for ch, l in zip("-–—", (281, 529, 805)):
        put(ch, pen(f"M0 273 C110 260 {l - 85} 291 {l} 273", 80))
    put(
        "ß",
        pen("M98 8 C121 321 36 702 286 692 C452 685 452 491 296 413 C554 348 552 -54 242 47", 90),
    )
    put("Ł", merge(b["L"].outline, pen("M40 266 L342 457", 75)))
    put("ł", merge(b["l"].outline, pen("M21 288 L237 447", 78)))
    put("ø", merge(b["o"].outline, pen("M72 -29 L415 499", 71)))
    put("Ø", merge(b["O"].outline, pen("M61 -29 L689 760", 73)))
    put(
        "ð",
        pen(
            "M68 607 C431 794 513 229 393 83 C252 -88 32 40 95 264 C134 403 286 501 427 393 M148 520 L356 735",
            82,
        ),
    )
    put("þ", merge(b["p"].outline, pen("M117 379 L106 739", 93)))
    put("∆", b["Δ"].outline)
    put("Ш", pen("M0 697 L3 5 Q341 32 729 7 L709 709 M357 696 L368 21", 96))
    put("ш", pen("M0 463 L2 21 Q273 0 534 31 L529 460 M263 451 L262 35", 95))
    p = circle(349, 351, 65)
    put("Ⓢ", (p + b["S"].outline.fit(330, 408).center(0, 0)).move(y=289))

    # Literal Unicode scripts in prose use the same masters as math scripts.
    for chars, baseline in [("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁱⁿ", 323), ("₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎", -167)]:
        for ch in chars:
            base = ud.normalize("NFKC", ch)
            n = b.n(base)
            master = b[b.feats["ssty"].get(n, [n])[0]]
            p = master.outline.xf(a=0.61, d=0.61).move(y=baseline)
            put(ch, p, master.width * 0.61)
