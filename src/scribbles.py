"""Small marks, elementary operators and relation families."""

from ink import AXIS, Ink, repeat
from marker import dab, merge, pen
from operators import circle


def wipe(w=560, t=84):
    return pen(f"M{-w / 2} -2 C{-w * 0.32} -13 {w * 0.16} 10 {w / 2} 2", t, 0.012)


def star(r, t, arms):
    p = pen(f"M0 0 L-4 {r}", t)
    return merge(*(p.rotate(i * 360 / arms) for i in range(arms)))


def install(b):
    def put(ch, p, w=781, y=AXIS, source="Marker / signs"):
        n = b.set(ch, p.center(w / 2, y), w, source)
        b.feats["ssty"].pop(n, None)
        return n

    def stack(p, q, gap=79):
        return p.center(0, (p.height + gap) / 2) + q.center(0, -(q.height + gap) / 2)

    def neg(ch, orig):
        g = b[orig]
        p = g.outline
        h = max(330, p.height / 2 + 57)
        q = pen(f"M{-h * 0.44} {-h} Q-17 -33 {h * 0.44} {h}", 69)
        put(ch, merge(p, q.center(g.width / 2, AXIS)), g.width)

    for ch in " .,:;!?":
        if ch == " ":
            b.set(ch, Ink(), 304, "Marker / space")
    dot = dab(0, 0, 66)
    comma = pen("M96 35 C102 -16 70 -87 19 -125", 86)
    put(".", dot, 269, 41)
    put(",", comma, 295, -34)
    put(":", dot + dot.move(2, 285), 308, AXIS)
    put(";", dot.move(102, 336) + comma, 301, 174)
    put("!", pen("M130 722 Q145 427 133 224", 99) + dot.move(132, 25), 277, 376)
    put(
        "?",
        pen("M46 573 C94 799 509 747 434 545 C397 443 207 428 214 228", 93) + dot.move(212, 21),
        560,
        367,
    )
    put("…", repeat(dot, 3, 308), 921, 41)
    for ch, dx, dy in [("⋯", 297, 0), ("⋮", 0, 313), ("⋱", 310, -298), ("⋰", 310, 298)]:
        put(ch, repeat(dot, 3, dx, dy), 284 + 2 * dx)
    for ch, count in zip("′″‴⁗‵‶‷", [1, 2, 3, 4, -1, -2, -3]):
        q = pen("M-25 16 C8 80 37 168 39 252", 83, 0.095)
        orig = repeat(q, abs(count), 158).xf(a=1 if count > 0 else -1)
        w = 223 + (abs(count) - 1) * 161
        n = put(ch, orig, w, 604)
        b.feats["ssty"][n] = [
            b.set(
                n + ".ps" + str(j), orig.fit(h=430).center(w * 0.6, 363), w * 1.2, "Marker / prime"
            )
            for j in range(2)
        ]
    put("⋅", dot, 295)
    put("·", dot, 295)
    put("∙", dab(0, 0, 103), 329)
    put("•", dab(0, 0, 154), 447)
    put("∘", circle(157, 157, 63), 481)
    put("∗", star(182, 73, 6), 541)
    put("*", star(161, 72, 5), 511, 549)
    put(
        "⋆",
        pen(
            "M0 271 L64 75 L263 63 L104 -68 L151 -236 L0 -132 L-164 -243 L-111 -59 L-255 68 L-60 72 Z",
            62,
        ),
        681,
    )
    put("☆", b["⋆"].outline.fit(739, 754), 855)
    minus = wipe()
    plus = merge(minus, pen("M3 -277 C11 -88 -13 94 0 277", 87))
    pair = repeat(minus, 2, dy=214).center(0, 0)
    put("+", plus)
    put("−", minus)
    put("=", pair)
    put(
        "×",
        merge(
            pen("M-212 203 C-128 170 130 -162 215 -206", 91), pen("M207 211 Q135 177 -215 -214", 91)
        ),
    )
    put("÷", minus + dot.move(8, 203) + dot.move(-6, -201))
    pm = stack(plus.fit(521, 468), wipe(452, 80), 59)
    put("±", pm)
    put("∓", pm.rotate(180))
    put("≡", repeat(minus, 3, dy=180))
    put("≔", pair.move(99) + repeat(dot, 2, dy=204).center(-325, 0), 945)
    put("≕", pair.move(-99) + repeat(dot, 2, dy=204).center(325, 0), 945)
    put("∶", repeat(dot, 2, dy=281), 322)
    put("∷", repeat(repeat(dot, 2, dy=281), 2, 273), 611)
    put("≐", stack(dot, pair))
    put("≑", stack(stack(dot, pair), dot))
    tri = dot.move(0, 198) + dot.move(211, -174) + dot.move(-211, -171)
    put("∴", tri)
    put("∵", tri.rotate(180))
    # Each lobe has its own direction, giving a narrow crossing and two counters.
    left = pen("M0 0 C-157 253 -373 198 -377 9 C-381 -214 -144 -231 0 0 Z", 81)
    put("∞", merge(left, left.rotate(180)), 963)
    put("∝", merge(left, pen("M247 152 C113 199 27 38 -2 -1 C50 -73 143 -186 238 -151", 77)), 860)
    wave = pen("M-277 -53 C-148 174 104 -174 277 52", 81)
    put("∼", wave)
    put("~", wave, 775, 352)
    put("∽", wave.xf(a=-1))
    put("≈", repeat(wave, 2, dy=210))
    put("≋", repeat(wave, 3, dy=193))
    put("≃", stack(wave, minus, 61))
    put("≅", stack(wave, pair, 57))
    put("≂", stack(minus, wave, 55))
    put("≊", stack(repeat(wave, 2, dy=210), minus, 45))
    lt = pen("M280 257 C112 179 -124 88 -269 3 Q-122 -60 274 -244", 82)
    prec = pen("M256 284 C149 155 -151 33 -271 0 C-112 -31 136 -138 268 -264", 79)
    for i, flip in enumerate([1, -1]):

        def two(chars, p, w=781):
            put(chars[i], p.xf(a=flip), w)

        two("<>", lt)
        two("≺≻", prec)
        rel = lt.fit(h=455)
        pre = prec.fit(h=466)
        two("≤≥", stack(rel, minus, 67))
        two("⩽⩾", stack(rel, pen("M-271 92 L268 -105", 75), -31))
        for chars, p in [("≲≳", wave), ("≦≧", pair), ("≶≷", rel.xf(a=-1)), ("⪅⪆", b["≈"].outline)]:
            two(chars, stack(rel, p, 63))
        two("≼≽", stack(pre, minus, 65))
        two("≾≿", stack(pre, wave, 65))
        two("⋚⋛", stack(stack(rel, pair, 61), rel.xf(a=-1), 61))
        two("≪≫", repeat(lt.fit(521, 546), 2, 359), 1014)
        two("⋘⋙", repeat(lt.fit(478, 521), 3, 321), 1273)
        subset = pen("M263 244 C-67 274 -275 258 -269 -13 C-265 -249 -76 -259 259 -230", 82)
        square = pen("M260 244 Q-5 245 -254 247 Q-269 -11 -260 -248 L265 -242", 82)
        for chars, p in [("⊂⊃", subset), ("⊏⊐", square)]:
            two(chars, p)
        for chars, p in [("⊆⊇", subset), ("⊑⊒", square)]:
            two(chars, stack(p, minus, 71))
        two("⫅⫆", stack(subset, pair, 72))
        elem = merge(subset, pen("M-250 9 Q-52 -7 219 8", 78))
        two("∈∋", elem, 752)
        two("∊∍", elem.fit(472, 439), 605)
    put("∅", merge(circle(287, 295, 83), pen("M-238 -336 L268 352", 73)), 783)
    put(
        "∀",
        pen(
            "M73 699 C143 478 254 259 359 21 C449 225 547 504 626 714 M184 449 Q338 462 523 452", 86
        ),
        737,
        353,
    )
    put(
        "∃",
        pen("M-231 351 Q8 336 232 340 L224 -342 Q-24 -320 -232 -346 M-199 3 L221 8", 88),
        670,
        358,
    )
    put("¬", pen("M-254 82 L253 89 L250 -146", 85), 721, 204)
    put("∖", pen("M-163 226 L161 -222", 79), 512)
    put("⊥", pen("M-281 16 Q-21 26 274 18 M-6 622 L3 29", 81), 770, 322)
    put("⊤", b["⊥"].outline.rotate(180), 770, 322)
    put("⊢", b["⊥"].outline.rotate(-90), 796)
    put("⊣", b["⊥"].outline.rotate(90), 796)
    put("⊨", pen("M-291 -307 Q-299 9 -290 310 M-278 104 L274 96 M-285 -91 L264 -104", 80), 805)
    for ch, orig in zip("≠≢≁≄≇≉≮≯≰≱⊄⊅⊈⊉∉∌∄⊀⊁⋠⋡↚↛", " =≡∼≃≅≈<>≤≥⊂⊃⊆⊇∈∋∃≺≻≼≽←→".strip()):
        neg(ch, orig)
    sq = pen(
        "M-299 292 Q74 313 310 295 Q300 54 303 -306 Q-5 -291 -301 -302 Q-311 -44 -299 292 Z", 76
    )
    for ch, p in [
        ("□", Ink()),
        ("⊡", dot),
        ("⊞", plus),
        ("⊠", pen("M-283 279 L287 -280 M-288 -277 L280 282", 75)),
        ("⊟", minus),
    ]:
        put(ch, merge(sq, p), 812)
    put("⎯", wipe(485, 84), 540)
    for c in "+−=×÷≠≤≥∞∈∉≈∼⋅±∗∪∩∧∨":
        g = b[c]
        n = b.n(c)
        b.feats["ssty"][n] = [
            b.set(
                n + f".sx{i}",
                g.outline.xf(a=1 + i * 0.047, d=1 + i * 0.045).center(
                    g.width * (0.5 + 0.026 * i), AXIS
                ),
                g.width * (1 + 0.052 * i),
                "Marker / script",
            )
            for i in [1, 2]
        ]
