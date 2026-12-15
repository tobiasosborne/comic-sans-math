"""Large operators, with separate pen paths for displays and text."""
# Display nibs are optically lightened by about 8%. Keep inline widths independent.

from ink import AXIS, repeat
from marker import dab, hollow, merge, pen


def big(b, ch, drawings, widths, ic=(0, 0)):
    n = b.n(ch)
    sizes = []
    for i, (p, w) in enumerate(zip(drawings, widths)):
        name = n if not i else n + ".large"
        b.set(name, p.center(w / 2, AXIS), w, "Marker / display", ic[i])
        sizes.append((name, p.height))
    b.variants(n, sizes)
    b.feats["ssty"].pop(n, None)


def sigma(i, bb=False):
    d = [
        "M766 907 C535 903 349 936 106 923 C228 785 401 601 547 463 C411 379 249 162 95 14 C323 23 568 15 803 -1",
        "M1069 1353 C745 1355 403 1401 117 1379 C290 1191 524 921 745 709 C543 533 311 212 79 15 C418 40 803 19 1116 7",
    ][i]
    t = [111, 128][i]
    if bb:
        return hollow(pen(d, t * 1.65), pen(d, t * 0.72))
    return pen(d, t)


def product(i):
    return pen(
        [
            "M51 949 C282 919 712 930 984 951 M255 924 C228 625 291 371 252 8 M791 921 C771 629 769 259 806 19",
            "M56 1344 C437 1310 1049 1336 1347 1356 M315 1327 C339 936 304 333 321 -5 M1078 1331 C1040 906 1105 510 1091 23",
        ][i],
        [111, 126][i],
    )


def integral(i):
    return pen(
        [
            "M37 106 C68 -34 224 -34 272 72 C348 237 225 653 340 906 C393 1023 541 1004 578 905",
            "M58 144 C116 -54 344 -73 420 150 C573 600 406 1393 546 1819 C615 2028 806 2013 876 1868",
        ][i],
        [104, 122][i],
        0.075,
    )


def circle(rx, ry, t):
    return pen(
        f"M{-rx} 0 C{-rx} {ry * 0.61} {-rx * 0.51} {ry} 0 {ry} C{rx * 0.57} {ry} {rx} {ry * 0.596} {rx} 0 C{rx} {-ry * 0.59} {rx * 0.56} {-ry} 0 {-ry} C{-rx * 0.53} {-ry} {-rx} {-ry * 0.574} {-rx} 0 Z",
        t,
        0.033,
    )


def inside(ch, d, t):
    r = d / 2 - t / 2
    shape = circle(r, r, t)
    if ch in "⊕⊗⊖⨁⨂⊘":
        x = pen(f"M{-r} 4 Q0 -5 {r} 4", t)
        if ch not in "⊖⊘":
            x = merge(x, x.rotate(90))
        if ch in "⊗⨂":
            x = x.rotate(44)
        if ch == "⊘":
            x = x.rotate(53)
        return merge(shape, x)
    if ch in "⊙⨀":
        shape += dab(0, 0, t * 1.15)
    if ch == "⊚":
        shape += circle(0.41 * r, 0.42 * r, 0.84 * t)
    return shape


def cup(w, h, t, k):
    r = w / 2
    if k == "round":
        return pen(
            f"M{-r} {h} C{-r * 1.02} {h * 0.57} {-r * 1.15} 0 0 0 C{r * 1.06} 0 {r * 1.04} {h * 0.43} {r} {h + 5}",
            t,
        )
    if k == "square":
        return pen(
            f"M{-r} {h} Q{-r * 0.95} {h * 0.36} {-r} 0 Q0 14 {r} 6 Q{r * 0.97} {h * 0.73} {r * 1.01} {h + 6}",
            t,
        )
    return pen(
        f"M{-r} {h} C{-r * 0.72} {h * 0.76} {-r * 0.32} {h * 0.27} 0 0 Q{r * 0.6} {h * 0.62} {r} {h + 7}",
        t,
    )


def install(b):
    for ch in "∑⅀":
        big(
            b, ch, [sigma(i, ch == "⅀") for i in [0, 1]], (1090, 1471) if ch == "⅀" else (991, 1370)
        )
    prods = [product(i) for i in [0, 1]]
    big(b, "∏", prods, (1188, 1595))
    big(b, "∐", [p.rotate(180) for p in prods], (1188, 1595))
    for ch, num in zip("∫∬∭⨌∮∯∰⨍⨎⨏∱∲∳⨘⨛⨜", [1, 2, 3, 4, 1, 2, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1]):
        rows = []
        widths = []
        for i in range(2):
            dx = (394, 552)[i]
            p = repeat(integral(i), num, dx).center(0, 0)
            r = (224, 318)[i]
            t = (71, 81)[i]
            if ch in "∮∯∰∲∳":
                p = merge(p, circle(r + dx * (num - 1) / 2, r, t))
            if ch in "∱∲∳":
                tip = pen(
                    f"M{-r * 0.48} {r * 1.36} L{r * 0.15} {r} L{-r * 0.33} {r * 0.52}", t * 0.82
                )
                if ch == "∳":
                    tip = tip.xf(a=-1)
                if ch == "∱":
                    tip = merge(
                        tip, pen(f"M{-r} 8 C{-r} {r * 1.27} {r * 0.92} {r * 1.3} {r} 100", t * 0.81)
                    )
                p = merge(p, tip)
            if ch in "⨍⨎⨏⨘⨛⨜":
                q = pen(f"M{-r} -6 Q0 7 {r} 0", t)
                if ch == "⨎":
                    q = repeat(q, 2, dy=t * 2.35).center(0, 0)
                if ch == "⨏":
                    q = q.rotate(36)
                if ch == "⨘":
                    q = merge(q, q.rotate(90)).rotate(45)
                if ch in "⨛⨜":
                    q = q.move(y=(p.height / 2 + 117) * (1 if ch == "⨛" else -1))
                p = merge(p, q)
            rows.append(p)
            widths.append(max(p.width + 103, (767, 1094)[i] + (num - 1) * dx))
        big(b, ch, rows, widths, (217, 348))
    for ch in "⊕⊖⊗⊙⊘⊚":
        b.set(ch, inside(ch, 708, 75).center(431, AXIS), 862, "Marker / circled")
    for ch in "⨀⨁⨂":
        big(b, ch, [inside(ch, 1000, 90), inside(ch, 1414, 99)], (1158, 1591))
    for k, l, r, a, d in [
        ("round", "∪", "∩", "⋃", "⋂"),
        ("square", "⊔", "⊓", "⨆", "⨅"),
        ("vee", "∨", "∧", "⋁", "⋀"),
    ]:
        forms = [cup(524, 539, 83, k), cup(774, 910, 102, k), cup(1062, 1303, 113, k)]
        for s, lg, dy in [(l, a, 1), (r, d, -1)]:
            p = forms[0].xf(d=dy)
            b.set(s, p.center(385, AXIS), 770, "Marker / sets")
            big(b, lg, [p.xf(d=dy) for p in forms[1:]], (1045, 1397))
        if k == "round":
            adds = []
            for p, size, t in zip(forms, [126, 185, 276], [71, 82, 86]):
                q = pen(f"M{-size} -3 L{size} 3", t)
                adds.append(merge(p.center(0, 0), q.move(y=23), q.rotate(90).move(y=23)))
            b.set("⊎", adds[0].center(385, AXIS), 770, "Marker / sets")
            big(b, "⨄", adds[1:], (1045, 1397))
