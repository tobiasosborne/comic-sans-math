"""Cross-engine mappings and auxiliary symbols."""

from ink import AXIS, bar, poly, rect, repeat, stroke
from marker import pen


def white_arrow(end):
    p = poly((-275, 154), (0, 513), (275, 154), (136, 154), (136, -167), (-136, -167), (-136, 154))
    q = poly((-174, 201), (0, 427), (174, 201), (84, 201), (84, -117), (-84, -117), (-84, 201))
    a = p + q.reverse()
    if end == "⇳":
        a = poly(
            (-275, 154),
            (0, 513),
            (275, 154),
            (136, 154),
            (136, -154),
            (275, -154),
            (0, -513),
            (-275, -154),
            (-136, -154),
            (-136, 154),
        )
        return (
            a
            + poly(
                (-174, 201),
                (0, 427),
                (174, 201),
                (84, 201),
                (84, -201),
                (174, -201),
                (0, -427),
                (-174, -201),
                (-84, -201),
                (-84, 201),
            ).reverse()
        )
    if end in "⇮⇯":
        a += poly((-273, 350), (0, 707), (273, 350), (212, 350), (0, 622), (-212, 350))
    if end in "⇫⇬⇭⇯":
        a += rect(-242, -293, 242, -205) + rect(-205, -264, 205, -235).reverse()
    if end == "⇬":
        a = a.union(rect(-115, 5, 115, 55))
    if end == "⇭":
        a = a.union(rect(-24, -128, 24, 181))
    return a


def install(b):
    # Typst also uses the Hebrew code points for these four cardinal numbers.
    for sym, letter, path in [
        (
            "ℵ",
            "א",
            "M56 690 Q307 403 570 15 M115 18 C24 218 74 361 226 484 M413 233 Q596 405 519 681",
        ),
        ("ℶ", "ב", "M53 654 Q292 698 408 633 Q517 555 463 46 M31 28 Q256 44 572 26"),
        ("ℷ", "ג", "M102 654 Q335 736 321 500 Q297 212 399 19 M336 245 Q141 236 35 21"),
        ("ℸ", "ד", "M43 665 Q301 676 574 655 M443 656 Q421 388 452 19"),
    ]:
        p = pen(path, 94)
        w = p.width + 126
        for ch in (sym, letter):
            n = b.set(ch, p.center(w / 2), w, "Marker / Hebrew", accent=w / 2)
            b.feats["ssty"].pop(n, None)
    for cp, n in sorted(b.c.items()):
        alt = b.feats["ss01"].get(n)
        if alt:
            b.uvs.extend([(cp, 0xFE00, None), (cp, 0xFE01, alt)])
            if b[n].outline.height > 530:
                g = b[alt]
                g.outline = g.outline.xf(a=1.023, d=1.045)
                g.width *= 1.023
                if g.accent is not None:
                    g.accent *= 1.023
    zero = b["0"]
    alt = b.set(
        "zero.slashed",
        zero.outline.union(stroke(103, 14, 435, 681, 41)),
        zero.width,
        "Marker / slashed zero",
    )
    b.uvs.append((48, 0xFE00, alt))

    def put(ch, p, w):
        b.set(ch, p.center(w / 2, AXIS), w, "Marker / auxiliary")

    put("⟊", stroke(0, -510, 0, 510, 55).union(bar(-185, 185, 0, 53)), 501)
    for c, src in zip("⟎⟏", "∧∨"):
        frame = rect(-334, -334, 334, 334) + rect(-285, -285, 285, 285).reverse()
        put(c, frame + b[src].outline.fit(429, 434).center(0, 0), 795)
    for c in "⇫⇬⇭⇮⇯⇳":
        put(c, white_arrow(c), 712)
    put("⇰", b["⇨"].outline + rect(-39, -150, 8, 661), 1050)
    for i, c in enumerate("⇱⇲"):
        p = b["↖"].outline.center(0, 0).move(47, -47)
        p += rect(-379, 330, 43, 379).union(rect(-379, -42, -330, 379))
        put(c, p.rotate(180 * i), 912)
    # The donor's media triangles and crop marks touch at single points.
    for i, c in enumerate("⌌⌍⌎⌏"):
        p = rect(-18, -301, 39, -26) + rect(63, 0, 341, 56)
        p = p.xf(a=-1 if i % 2 else 1, d=-1 if i >= 2 else 1)
        b.set(c, p.center(232, 677 if i > 1 else -14), 464, "Marker / crop marks")
    tri = poly((0, -226), (326, 0), (0, 226))
    for c in "⏩⏪⏫⏬⏭⏮⏯":
        p = tri + tri.move(366)
        if c in "⏭⏮":
            p += rect(735, -226, 848, 226)
        if c == "⏯":
            p = tri + rect(382, -226, 491, 226) + rect(569, -226, 678, 226)
        p = p.rotate({"⏪": 180, "⏮": 180, "⏫": 90, "⏬": -90}.get(c, 0))
        put(c, p, p.width + 122)
    for i, c in enumerate("░▒▓", 1):
        a = 78 * (i * 0.25) ** 0.5 / 2
        p = repeat(repeat(rect(-a, -a, a, a), 12, 78), 15, dy=78)
        put(c, p, 936)
