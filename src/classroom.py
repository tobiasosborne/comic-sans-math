"""Small geometric families, logic, proof marks and alternative symbols."""

from ink import AXIS, Ink, repeat
from marker import dab, merge, pen
from operators import circle
from scribbles import star, wipe
from stretch import arrow


def install(b):
    def put(ch, p, w=None, y=AXIS):
        w = w or round(p.width + 138)
        n = b.set(ch, p.center(w / 2, y), w, "Marker / supporting signs")
        b.feats["ssty"].pop(n, None)
        return n

    def stack(p, q, g=74):
        return p.center(0, (p.height + g) / 2) + q.center(0, -(q.height + g) / 2)

    def neg(ch, src):
        g = b[src]
        h = max(g.outline.height / 2 + 68, 313)
        p = merge(g.outline.center(0, 0), pen(f"M{-h * 0.42} {-h} Q-22 -13 {h * 0.42} {h}", 69))
        put(ch, p, g.width)

    def solid(shape):
        return max(shape.parts(), key=lambda z: abs(z.area())).orient()

    def side(pair, p, w=None):
        for ch, d in zip(pair, [1, -1]):
            put(ch, p.xf(a=d), w)

    put("…", repeat(dab(0, 0, 66), 3, 313), 932, 50)
    for ch, path in {
        "#": "M210 648 L72 30 M460 653 L333 28 M38 225 L542 232 M70 440 L594 444",
        "$": "M464 588 C235 769 -133 419 238 354 C695 274 328 -117 58 112 M318 763 L232 -56",
        "%": "M586 681 L91 30 M162 686 C-8 682 2 403 154 419 C321 437 316 676 162 686 Z M549 277 C410 282 364 -1 533 3 C701 7 725 269 549 277 Z",
        "&": "M641 16 C498 67 113 443 148 607 C176 742 413 737 394 581 C382 465 66 326 76 172 C86 -114 531 8 576 313",
        "@": "M572 330 C405 617 193 96 454 184 C558 218 624 438 586 348 C427 17 866 124 787 425 C639 999 -244 560 118 92 C257 -87 529 -5 639 22",
        "℘": "M115 0 C-14 451 558 599 522 230 C505 56 334 -17 286 62 C230 152 387 349 302 404 M301 402 C215 359 227 24 113 -168",
        "†": "M237 712 Q214 386 234 -5 M55 452 L419 439",
        "‡": "M237 712 Q214 386 234 -5 M55 492 L419 478 M67 184 L422 196",
        "℧": "M53 678 L249 663 C-299 -180 1122 -181 561 662 L762 673",
        "ϝ": "M91 -206 C123 102 89 331 98 539 L462 524 M108 258 L361 277",
        "Ϝ": "M99 2 L109 716 L545 692 M106 391 L417 407",
        "∠": "M474 567 L28 36 Q316 49 652 41",
        "∟": "M66 635 L55 49 L665 41",
        "∡": "M488 594 L46 52 L673 49 M154 474 C362 420 476 227 403 -45",
        "∝": "M598 440 C363 558 311 9 151 37 C-60 73 38 563 214 408 C321 314 396 45 608 43",
        "∁": "M58 720 L623 704 M357 702 Q294 328 364 57 Q465 2 604 83",
    }.items():
        y = {"∠": 305, "∟": 317, "∡": 289, "∝": AXIS, "ϝ": 170}.get(ch, 348)
        put(ch, pen(path, 81 if ch not in "#$%@" else 72), y=y)
    put("°", circle(112, 114, 64), 342, 627)
    put("‰", b["%"].outline + circle(114, 120, 67).center(956, 155), 1150, 348)
    # Triangle and lozenge sizes retain the same angle and centre.
    tri = pen("M-300 -246 C-163 -32 -90 132 1 270 C98 89 244 -149 301 -257 Q0 -236 -300 -246 Z", 72)
    for k, (white, black) in enumerate(zip(["△▽◁▷", "▵▿◃▹"], ["▲▼◀▶", "▴▾◂▸"])):
        for i, degs in enumerate([0, 180, 90, -90]):
            p = tri.rotate(degs)
            if not k:
                p = p.xf(a=1.46, d=1.46)
            put(white[i], p)
            put(black[i], solid(p))
    for ch, shape in [("■", b["□"].outline), ("▪", b["□"].outline.fit(412, 412))]:
        put(ch, solid(shape))
    put("▫", b["□"].outline.fit(424, 424))
    p = pen(
        "M0 413 C-72 259 -181 108 -292 -1 Q-163 -158 2 -417 Q121 -225 293 -4 Q164 162 0 413 Z", 78
    )
    put("◊", p)
    put("⧫", solid(p))
    put("⋄", p.fit(483, 491))
    put("★", solid(b["☆"].outline))
    put("○", circle(317, 321, 78))
    put("●", dab(0, 0, 353))
    put("⊛", circle(341, 348, 74) + star(184, 57, 6).rotate(6), 846)
    put("⊝", circle(344, 346, 75) + wipe(280, 76), 849)
    put("≜", stack(tri.fit(426, 381), b["="].outline), 781)
    smile = pen("M-294 41 C-194 -154 189 -169 294 50", 79)
    put("⌣", smile, 781)
    put("⌢", smile.rotate(180), 781)
    put("∅", merge(circle(294, 301, 82), pen("M-227 -338 L263 356", 78)), 792)
    put("∤", pen("M0 452 L5 -452 M-207 -233 L218 256", 76), 567)
    put("∦", pen("M-102 462 L-96 -462 M106 456 L102 -469 M-286 -240 L310 291", 76), 812)
    put("∎", solid(b["□"].outline).fit(540, 720), 690, 355)
    # Relations with a separate denial stroke belong to the same parent family.
    for pairs, src in [("⊊⊋", "⊆⊇"), ("⫋⫌", "⫅⫆"), ("≨≩", "≦≧"), ("⪇⪈", "≤≥")]:
        for ch, c in zip(pairs, src):
            p = b[c].outline.center(0, 0)
            h = p.height / 2
            hi = 316 if c in "⫅⫆≦≧" else 135
            q = pen(f"M-84 {-h - 62} L85 {-h + hi}", 60)
            put(ch, merge(p, q), 781)
    for pair, src in [("⋦⋧", "≲≳"), ("⋨⋩", "≾≿"), ("⪉⪊", "⪅⪆"), ("⋢⋣", "⊑⊒")]:
        for ch, c in zip(pair, src):
            neg(ch, c)
    # Inset and outer sets share the open end. Centre the insets explicitly.
    for c, src, dx, dy in [
        ("⋐", "⊂", 119, 0),
        ("⋑", "⊃", -119, 0),
        ("⋒", "∩", 0, -119),
        ("⋓", "∪", 0, 119),
    ]:
        p = b[src].outline.center(0, 0)
        q = p.fit(
            p.width - abs(dx) * 1.97 - abs(dy) * 2.95, p.height - abs(dy) * 1.97 - abs(dx) * 2.95
        )
        put(c, p + q.center(dx, dy))
    side("⊲⊳", tri.rotate(90), 781)
    side("⊴⊵", stack(tri.rotate(90).fit(547, 477), wipe(), 62), 781)
    for ch, orig in zip("⋪⋫⋬⋭", "⊲⊳⊴⊵"):
        neg(ch, orig)
    for ch, orig in zip("⊻⊼", "∨∧"):
        a = b[orig].outline.fit(578, 523)
        put(ch, stack(a, wipe(528, 77)) if ch == "⊻" else stack(wipe(528, 77), a), 781)
    for ch, count, rails in [("⊩", 2, 1), ("⊪", 3, 1), ("⊫", 2, 2)]:
        stem = pen("M0 -302 Q-14 -12 1 307", 74)
        p = repeat(stem, count, 158)
        q = repeat(wipe(483, 75), rails, dy=186).center(158 * (count - 1) + 240, 0)
        put(ch, merge(p, q))
    for ch, orig in zip("⊬⊭⊮⊯", "⊢⊨⊩⊫"):
        neg(ch, orig)
    for i, angle in enumerate([0, 180, 90, -90]):
        put("⇉⇇⇈⇊"[i], repeat(arrow("none", "head", 1026).fit(h=355), 2, dy=375).rotate(angle))
    for i, ang in enumerate([0, 180]):
        p = arrow("none", "head", 1040).fit(h=325)
        put(
            "⇄⇆"[i], (p.center(0, 172) + p.xf(a=-1).center(0, -172)).xf(a=1 if i == 0 else -1), 1121
        )
        p = arrow("none", "head", 1240)
        put("↣↢"[i], merge(p, pen("M-86 233 L97 3 L-83 -214", 75)).rotate(ang))
        p = arrow("none", "head", 1140)
        put("⇥⇤"[i], (p + pen("M1220 -260 V260", 78)).rotate(ang))
        p = repeat(wipe(43, 72), 3, 165)
        put("⇢⇠"[i], (p + arrow("none", "head", 545).move(433)).rotate(ang))
    for ch, src, ang in [("↾", "↼", -90), ("↿", "↽", -90), ("⇂", "↽", 90), ("⇃", "↼", 90)]:
        put(ch, b[src].outline.rotate(ang))
    for pair, d in [
        (
            "↻↺",
            "M233 -166 C491 409 -294 545 -296 28 C-298 -156 -155 -289 17 -269 M123 -18 L230 -183 L403 -95",
        ),
        ("↷↶", "M-377 -105 C-247 304 257 325 325 -98 M131 31 L330 -98 L439 82"),
        ("⇝⇜", "M-520 -79 C-390 316 -46 -333 67 38 L441 38 M260 195 L465 35 L270 -126"),
    ]:
        side(pair, pen(d, 75))
    put(
        "↭",
        merge(
            pen("M-535 0 H-297 C-128 314 152 -340 276 0 H537", 77),
            pen("M-342 162 L-535 0 L-341 -167 M340 161 L537 0 L343 -164", 77),
        ),
    )
    p = b["∞"].outline
    wink = Ink()
    for x in (259, 699):
        wink += (
            dab(x - 41, 335, 19)
            + dab(x + 43, 337, 20)
            + pen(f"M{x - 65} 262 Q{x} 171 {x + 65} 265", 29)
        )
    b.feats["ss04"][b.n("∞")] = b.set(
        "infiniteGrin", p + wink, b["∞"].width, "Marker / two happy loops"
    )
