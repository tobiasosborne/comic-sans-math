"""Miscellaneous Technical: drafting, keyboard, dentistry, metrical, clock and media signs."""

import math

from apl import quad
from fences import crop
from ink import AXIS, RULE, Ink, oval, poly, rect
from marker import dab, hollow, merge, pen
from operators import circle

T, F = 70, 60  # main and detail nibs


def at(cx, cy, r, deg, ry=None):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + (r if ry is None else ry) * math.sin(a)


def arc(cx, cy, r, a0, a1, ry=None, lead="M"):
    """Centre line of an elliptic arc from a0 to a1 degrees, as SVG cubics."""
    ry = r if ry is None else ry
    n = max(1, math.ceil(abs(a1 - a0) / 90 - 1e-9))
    step = math.radians(a1 - a0) / n
    k = 4 / 3 * math.tan(step / 4)
    t = math.radians(a0)
    x, y = at(cx, cy, r, a0, ry)
    d = f"{lead}{x:.1f} {y:.1f}" if lead else ""
    for _ in range(n):
        u = t + step
        c1 = cx + r * (math.cos(t) - k * math.sin(t)), cy + ry * (math.sin(t) + k * math.cos(t))
        c2 = cx + r * (math.cos(u) + k * math.sin(u)), cy + ry * (math.sin(u) - k * math.cos(u))
        x, y = cx + r * math.cos(u), cy + ry * math.sin(u)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {x:.1f} {y:.1f}"
        t = u
    return d


def head(x, y, deg, s=135, spread=36):
    """Open arrowhead with its tip at (x, y), pointing along deg."""
    a = at(x, y, s, deg + 180 - spread)
    b = at(x, y, s, deg + 180 + spread)
    return f" M{a[0]:.1f} {a[1]:.1f} L{x:.1f} {y:.1f} L{b[0]:.1f} {b[1]:.1f}"


def white(x0, x1, y=0, half=52, wing=145, neck=165):
    """Outline of a hollow horizontal arrow from x0 to its tip at x1."""
    k = x1 - math.copysign(neck, x1 - x0)
    a, b, c, d = y + half, y + wing, y - wing, y - half
    return f"M{x0} {a} L{k} {a} L{k} {b} L{x1} {y} L{k} {c} L{k} {d} L{x0} {d} Z"


def over(p, d, t=F):
    """Draw the closed centre line d on top of p, hiding the strokes of p beneath it."""
    q = pen(d, t)
    return merge(hollow(p, solid(q)), q)


def dashes(pts, dash=70, gap=105):
    """Dashed closed polygon, each side divided into whole dashes."""
    d = ""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        L = math.hypot(x1 - x0, y1 - y0)
        n = max(1, round((L + gap) / (dash + gap)))
        step = (L + gap) / n
        for i in range(n):
            s, e = i * step / L, min(1, (i * step + step - gap) / L)
            d += f" M{x0 + (x1 - x0) * s:.1f} {y0 + (y1 - y0) * s:.1f} L{x0 + (x1 - x0) * e:.1f} {y0 + (y1 - y0) * e:.1f}"
    return d


def solid(p):
    return max(p.parts(), key=lambda z: abs(z.area())).orient()


def polygon(n, r, rot=90):
    return "M" + " L".join("%.1f %.1f" % at(0, 0, r, rot + i * 360 / n) for i in range(n)) + " Z"


def install(b):
    def put(u, p, w=None, y=AXIS, src="Marker / technical"):
        w = w or round(p.width + 140)
        n = b.set(chr(u), p.center(w / 2, y), w, src)
        b.feats["ssty"].pop(n, None)

    def mark(ch):
        g = b[ch]
        assert g.origin.startswith("Marker /"), ch
        return g.outline.center(0, 0)

    # Drafting and geometry.
    put(0x2300, merge(circle(205, 205, T), pen("M-262 -262 L266 270", T)), y=262)
    put(0x2301, pen("M-300 130 L-50 -45 L35 100 L265 -95" + head(265, -95, -40), T))
    put(0x2302, pen("M-300 -330 L-302 110 L0 360 L303 108 L298 -333 Z", T), y=362)
    caret = pen("M-235 -140 L0 140 L235 -140", T)
    put(0x2303, caret, y=508)
    put(0x2304, caret.rotate(180), y=146)
    put(0x2324, merge(caret, pen("M-420 140 L-280 140 M280 140 L420 140", T)), y=508)
    wedge = "M-235 -300 L0 200 L235 -300"
    put(0x2305, pen(wedge + " M-250 330 L250 330", T), y=296)
    put(0x2306, pen(wedge + " M-250 330 L250 330 M-250 460 L250 460", T), y=372)
    put(
        0x2307,
        pen("M0 -460 C90 -400 90 -290 0 -230 S-90 -60 0 0 S90 170 0 230 S-90 400 0 460", T),
        y=270,
    )
    put(0x2310, mark("¬").xf(a=-1), 721, 204)
    put(0x2319, mark("¬").rotate(180), 721, 204)
    put(
        0x2311,
        pen("M-200 200 Q0 140 200 200 Q140 0 200 -200 Q0 -140 -200 -200 Q-140 0 -200 200 Z", T),
        y=258,
    )
    put(0x2312, pen(arc(0, 0, 320, 180, 0), T), y=180)
    put(0x2313, pen(arc(0, 0, 320, 180, 0) + " Z", T), y=180)
    put(0x2314, pen("M0 0" + arc(0, 0, 400, 138, 42, lead=" L") + " Z", T), y=358)
    put(0x2315, merge(circle(230, 230, T).move(70, 90), pen("M-93 -73 L-300 -300", T)), y=200)
    put(0x2316, merge(circle(320, 320, T), pen("M-480 0 L480 0 M0 -480 L0 480", T)), y=257)
    put(
        0x2317,
        pen("M-170 -470 L-170 470 M170 -470 L170 470 M-470 170 L470 170 M-470 -170 L470 -170", T),
        y=258,
    )
    a, r = 135, 130
    loop = pen(
        f"M{a} {-a} L{a} {a + r}" + arc(a + r, a + r, r, 180, -90, lead=" L") + f" L{-a} {a}", T
    )
    put(0x2318, merge(*(loop.rotate(90 * i) for i in range(4))), y=259)
    for i, u in enumerate(range(0x231C, 0x2320)):
        corner = pen("M-140 -160 L-140 160 L160 160", T).xf(a=1 - 2 * (i % 2), d=1 - 2 * (i // 2))
        put(u, corner, 474, 482 if i < 2 else -27)
    put(0x232D, merge(circle(210, 210, T), pen("M-375 -330 L-25 330 M25 -330 L375 330", T)), y=258)
    put(
        0x232E,
        merge(
            circle(190, 190, T).move(90, 80),
            pen("M280 80 L90 80 L-290 -300" + head(-290, -300, 225), T),
        ),
        y=158,
    )
    put(0x232F, pen("M-170 140 L170 140 M-290 0 L290 0 M-170 -140 L170 -140", T), y=259)
    put(
        0x2330,
        pen(
            "M-330 -310 L-20 -310 M-320 -310 L-80 300"
            + head(-80, 300, 68)
            + " M-20 -310 L220 300"
            + head(220, 300, 68),
            T,
        ),
        y=332,
    )
    put(
        0x2331,
        merge(
            circle(150, 150, T).move(-170),
            pen("M-170 -320 L-170 320 M-170 0 L330 0" + head(330, 0, 0), T),
        ),
        y=328,
    )
    put(0x2332, pen("M-330 300 L330 0 L-330 -300 Z M-330 0 L330 0", T), y=258)
    put(0x2333, pen("M-330 150 L330 -150 L-330 -150 Z", T), y=278)
    put(0x2334, pen("M-220 170 L-220 -170 L220 -170 L220 170", T), y=236)
    put(0x2335, pen("M-230 180 L0 -180 L230 180", T), y=227)
    put(
        0x237C,
        pen(
            "M-90 330 L-90 -170 L330 -170 M170 330 L-250 60 L40 -50 L-300 -400"
            + head(-300, -400, 233),
            T,
        ),
        y=186,
    )
    put(
        0x23DA,
        pen("M0 300 L0 90 M-330 90 L330 90 M-230 -70 L230 -70 M-120 -230 L120 -230", T),
        y=336,
    )
    put(0x23DB, pen("M-260 130 L260 130 L260 -130 L-260 -130 Z M-520 0 L520 0", T), y=318)
    put(0x23E2, pen("M-520 -280 L-300 280 L300 280 L520 -280 Z", T), y=258)
    put(0x23E4, pen("M-480 0 L480 0", T), y=259)
    put(0x23E5, pen("M-480 -250 L230 -250 L480 250 L-230 250 Z", T), y=259)
    put(
        0x23E6,
        pen("M-430 0 L430 0 M-400 0 C-290 260 -110 260 0 0 C110 -260 290 -260 400 0", T),
        y=258,
    )
    spokes = "M0 0 L-78 342 M0 0 L321 149 M0 0 L-173 -326 M0 0 L185 -331 M-231 305 L-177 49"
    put(0x23E7, merge(dab(0, 0, 62), pen(spokes + head(-177, 49, -78, 94), T)), y=260)
    hexagon = pen(polygon(6, 420), T)
    bonds = ""
    for k in (0, 2, 4):
        (x0, y0), (x1, y1) = at(0, 0, 295, 90 + 60 * k), at(0, 0, 295, 150 + 60 * k)
        mx, my, s = (x0 + x1) / 2, (y0 + y1) / 2, 0.74
        bonds += f" M{mx + (x0 - mx) * s:.1f} {my + (y0 - my) * s:.1f} L{mx + (x1 - mx) * s:.1f} {my + (y1 - my) * s:.1f}"
    put(0x232C, merge(hexagon, pen(bonds, F)), y=258)
    put(0x23E3, merge(hexagon, circle(225, 225, F)), y=256)
    put(0x2394, pen(polygon(6, 420, 0), T), y=259)

    # Not signs, checks and boxes.
    put(0x237B, pen("M-250 40 L-110 -320 L240 340 M-95 110 L225 -60", T), y=328)
    put(0x237D, pen("M-330 110 L-180 110 L-180 -110 L180 -110 L180 110 L330 110", T), y=122)
    put(
        0x237E,
        pen(
            arc(0, 40, 250, 180, 0) + " Z M-90 40 L-90 -250 L-320 -250 M90 40 L90 -250 L320 -250", T
        ),
        y=334,
    )
    put(0x237F, merge(pen("M0 -330 L0 330", T), dab(0, 0, 78)), y=328)
    put(
        0x2384,
        merge(
            circle(300, 300, T).move(120),
            pen("M120 300 L-330 300 L-330 -300 L120 -300 M120 300 L120 -300", T),
        ),
        y=328,
    )
    put(
        0x2385, pen("M-130 275 H-308 V-273 H-134 M131 275 H308 V-273 H135 M0 360 L0 -359", T), y=328
    )
    put(
        0x2393,
        pen("M-370 100 L370 100 M-370 -100 L-190 -100 M-90 -100 L90 -100 M190 -100 L370 -100", T),
        y=259,
    )
    put(0x2395, quad(222), 832, src="Marker / APL")
    put(0x2396, solid(pen("M-170 320 L190 320 L-170 -330 Z", T)), y=328)
    put(
        0x23CD,
        pen("M-60 330 L-280 330 L-280 -330 L280 -330 L280 330 L60 330 M15 390 L-15 215", T),
        y=350,
    )

    # Keyboard and screen symbols.
    rubout = pen(
        "M-330 300 L150 300 L330 0 L150 -300 L-330 -300 Z M-205 150 L35 -150 M-205 -150 L35 150", T
    )
    put(0x2326, rubout, y=330)
    put(0x232B, rubout.xf(a=-1), y=330)
    put(
        0x2327,
        pen("M-250 300 L250 300 L250 -300 L-250 -300 Z M-290 -420 L290 420 M-290 420 L290 -420", T),
        y=330,
    )
    case = "M-400 280 L400 280 Q450 280 450 230 L450 -230 Q450 -280 400 -280 L-400 -280"
    case += " Q-450 -280 -450 -230 L-450 230 Q-450 280 -400 280 Z"
    keys = [dab(x, y, 30) for y in (110, 0, -110) for x in range(-300 + 38 * (y == 0), 301, 75)]
    put(0x2328, merge(pen(case, T), pen("M-180 -210 L180 -210", F), *keys), y=322)
    put(0x2325, pen("M-320 300 L-140 300 L150 -300 L320 -300 M60 300 L320 300", T), y=330)
    put(
        0x2387,
        pen(
            "M-420 -175 H-204 L-48 109 L109 110 M109 261 L352 111 L109 -38 Z M-51 -175 L359 -175", T
        ),
        y=330,
    )
    put(0x2386, over(pen("M90 360 L450 0 L90 -360 L-270 0 Z", T), white(-450, 310)), y=350)
    put(
        0x23CE,
        pen(
            "M230 330 L330 330 L330 -110 L-120 -110 L-120 -210 L-330 -60 L-120 90 L-120 -10 L230 -10 Z",
            F,
        ),
        y=258,
    )
    front = "M-150 110 L320 110 L320 -350 L-150 -350 Z"
    back = hollow(
        pen(dashes([(-320, 350), (150, 350), (150, -110), (-320, -110)]), F),
        rect(-190, -390, 360, 150),
    )
    pages = over(over(back, front), white(220, -270, -120, 44, 112, 125))
    put(0x2397, pages, y=357)
    put(0x2398, pages.rotate(180), y=357)
    screen = "M-360 230 Q0 270 360 230 Q395 0 360 -230 Q0 -270 -360 -230 Q-395 0 -360 230 Z"
    put(0x239A, pen(screen, T), y=334)
    sheet = over(pen(screen, T), "M-90 360 L150 360 L150 -40 L-150 -40 L-150 300 Z")
    put(0x2399, merge(sheet, pen("M-90 360 L-90 300 L-150 300", F)), y=374)

    # Circled and electronic symbols.
    ring = circle(300, 300, T)
    put(
        0x2388,
        merge(circle(260, 260, T), *(pen("M0 -470 L0 470", T).rotate(a) for a in (0, 60, -60))),
        y=320,
    )
    put(0x2389, merge(ring, pen("M-300 60 L-95 60 L0 -70 L95 60 L300 60", F)), y=328)
    put(0x238A, ring + solid(pen("M-170 100 L170 100 L0 -190 Z", F)), y=328)
    put(
        0x238B,
        merge(
            pen(arc(0, 0, 300, 170, 460), T),
            pen("M60 -60 L-262 262" + head(-262, 262, 135, 110), T),
        ),
        y=322,
    )
    undo = pen(arc(0, 0, 215, 0, 165) + head(*at(0, 0, 215, 165), 255, 120), T)
    feet = (circle(78, 78, F).move(x, -190) for x in (-200, 200))
    put(0x238C, merge(undo, *feet), y=316)
    put(0x238D, pen("M-380 -300 L-170 -300 L-170 300 L170 300 L170 -300 L380 -300", T), y=328)
    put(0x238E, pen("M-330 -300 L60 -300 L60 300 L330 300 M-130 -300 L-130 300 L60 300", T), y=328)
    diamond = "M0 260 L260 0 L0 -260 L-260 0 Z"
    high, low, mid = " M-300 380 L300 380", " M-300 -380 L300 -380", " M-260 0 L260 0"
    for u, extra in zip(range(0x238F, 0x2393), (high, low, mid + low, mid + high)):
        put(u, pen(diamond + extra, T), y=300)

    # Integral, summation and radical pieces join the flat extenders.
    top = crop(pen("M350 -100 L350 560 C350 870 560 920 650 800", 120, 0), 0, 0, 800, 1100)
    b.set(chr(0x2320), top, 700, "Marker / integral piece")
    b.set(chr(0x2321), top.xf(a=-1, d=-1, x=700, y=950), 700, "Marker / integral piece")
    sigma = pen(
        "M1330 1300 Q1345 1440 1290 1470 L130 1470 L770 0 L120 -1480 L1370 -1480 Q1420 -1430 1405 -1290",
        130,
        0,
    )
    b.set(chr(0x23B2), crop(sigma, 0, 0, 1600, 1700), 1517, "Marker / summation piece")
    b.set(
        chr(0x23B3), crop(sigma, 0, -1700, 1600, 0).move(y=1540), 1517, "Marker / summation piece"
    )
    root = pen("M80 430 L180 485 L330 -30 L345 1000", 82, 0)
    b.set(chr(0x23B7), crop(root, 0, -200, 700, 932), 725, "Marker / radical piece")

    # Box lines and scan lines tile with flat ends.
    b.set(chr(0x23B8), rect(0, -363, RULE, 887), 495, "Marker / box line")
    b.set(chr(0x23B9), rect(495 - RULE, -363, 495, 887), 495, "Marker / box line")
    for u, y in zip(range(0x23BA, 0x23BE), (620, 470, 170, 20)):
        b.set(chr(u), rect(-12, y - RULE / 2, 737, y + RULE / 2), 725, "Marker / scan line")
    put(0x23D0, pen("M0 -160 L0 160", T), y=258)
    put(
        0x23B6,
        pen("M-410 500 L-410 320 L410 320 L410 500 M-410 0 L-410 190 L410 190 L410 0", 68),
        y=259,
    )

    # Dentistry: a full-height stem, a tee or corner, and an optional mark.
    stem = "M0 -35 L0 692"
    for u, x, y in [
        (0x23BE, 330, 692),
        (0x23BF, 330, -35),
        (0x23CB, -330, 692),
        (0x23CC, -330, -35),
    ]:
        put(u, pen(f"{stem} M0 {y} L{x} {y}", T), y=328)
    marks = {
        "circle": lambda y: circle(200, 200, T).move(y=y),
        "triangle": lambda y: pen(f"M-220 {y - 170} L220 {y - 170} L0 {y + 190} Z", T),
        "wave": lambda y: pen(f"M-310 {y - 20} C-180 {y + 190} 160 {y - 210} 310 {y + 20}", T),
    }
    bars = {"": "", "down": " M-330 692 L330 692", "up": " M-330 -35 L330 -35"}
    kinds = [(m, k) for m in marks for k in bars] + [("", "down"), ("", "up")]
    for u, (m, kind) in zip(range(0x23C0, 0x23CB), kinds):
        y = {"": 328, "down": 300, "up": 356}[kind]
        p = pen(stem + bars[kind], T)
        if m:
            p = merge(p, marks[m](y))
        put(u, p, y=328)

    # Metrical marks on a common breve and macron.
    def breve(x=0, y=320, r=200, lead="M"):
        return arc(x, y, r, 180, 360, 118, lead)

    for u, d in [
        (0x23D1, breve()),
        (0x23D2, breve() + " M-200 420 L200 420"),
        (0x23D3, breve() + " M-200 105 L200 105"),
        (0x23D4, breve(-225) + breve(225) + " M-425 420 L425 420"),
        (0x23D5, breve(-225) + breve(225) + " M-425 105 L425 105"),
        (0x23D6, breve(-220, r=220) + breve(220, r=220, lead=" L")),
        (0x23D7, "M-450 250 L450 250 L450 480"),
        (0x23D8, "M-450 480 L-450 250 L450 250 L450 480"),
        (0x23D9, "M-450 480 L-450 250 L450 250 L450 480 M0 250 L0 480"),
    ]:
        put(u, pen(d, F), y=None)

    # Clocks.
    def hands(d):
        return pen(d, F)

    def dots(n, r):
        return sum((dab(*at(0, 0, r, 90 - i * 360 / n), 24) for i in range(n)), Ink())

    straps = "M-115 215 L-115 380 L115 380 L115 215 M-115 -215 L-115 -380 L115 -380 L115 -215"
    put(
        0x231A,
        merge(
            circle(220, 220, T), pen(straps + " M222 0 L275 0", T), hands("M-110 60 L0 -5 L125 85")
        ),
        y=310,
    )
    bells = solid(pen(arc(-210, 230, 115, 20, 200) + " Z", F)) + solid(
        pen(arc(210, 230, 115, -20, 160) + " Z", F)
    )
    put(
        0x23F0,
        merge(
            circle(260, 260, T),
            bells,
            pen("M-160 -205 L-235 -330 M160 -205 L235 -330", T),
            hands("M0 160 L0 0 L120 -60"),
        ),
        y=328,
    )
    crown = pen("M0 285 L0 345 M-80 350 L80 350 M200 200 L245 245", T)
    put(0x23F1, merge(circle(280, 280, T), crown, hands("M0 -20 L0 175"), dots(8, 205)), y=356)
    put(0x23F2, merge(circle(290, 290, T), hands("M-20 0 L180 0"), dots(12, 215)), y=328)
    side = "M-175 330 C-175 140 -35 70 -30 0 C-35 -70 -175 -140 -175 -330"
    glass = pen(side, T).union(
        pen(side, T).xf(a=-1), pen("M-235 330 L235 330 M-235 -330 L235 -330", T)
    )
    put(0x231B, glass, y=350)
    put(
        0x23F3,
        merge(glass, solid(pen("M-125 -300 Q0 -160 125 -300 Z", F)), pen("M0 -15 L0 -200", 42)),
        y=350,
    )

    # Media controls share the geometry of the existing transport family.
    tri = poly((0, -226), (326, 0), (0, 226))
    for u, deg in zip(range(0x23F4, 0x23F8), (180, 0, 90, -90)):
        p = tri.rotate(deg)
        put(u, p, round(p.width + 122))
    put(0x23F8, rect(-148, -226, -39, 226) + rect(39, -226, 148, 226), 418)
    put(0x23F9, rect(-226, -226, 226, 226), 574)
    put(0x23FA, oval(0, 0, 240), 602)
    put(0x23CF, tri.rotate(90).move(y=-30) + rect(-226, -226, 226, -116).move(y=-60), 574)

    # Power symbols.
    put(0x23FB, merge(pen(arc(0, 0, 280, 58, -238), T), pen("M0 40 L0 330", T)), y=328)
    put(0x23FC, merge(circle(280, 280, T), pen("M0 -150 L0 160", T)), y=328)
    put(0x23FD, pen("M0 -310 L0 310", T), 304, 328)
    put(0x23FE, hollow(solid(circle(330, 330, T)), oval(150, 120, 285)), y=326)
    put(
        0x23FF,
        merge(
            pen("M-340 0 C-200 230 200 230 340 0 C200 -230 -200 -230 -340 0 Z", T),
            circle(125, 125, F).move(25, 10),
        )
        + dab(25, 10, 52),
        y=324,
    )

    # Letters with editorial marks.
    a = mark("a")
    small = a.xf(a=0.62, d=0.62)
    dot = dab(0, 0, 32)
    put(
        0x2380, merge(a.xf(a=0.72, d=0.72).move(y=175), pen("M-330 110 L0 -230 L330 110", T)), y=234
    )
    ellipsis = [dot.move(x, -110) for x in (-110, 0, 110)]
    put(
        0x2381,
        merge(small.move(-330), small.move(330), *ellipsis, pen("M-470 -230 L470 -230", F)),
        y=316,
    )
    put(
        0x2382,
        merge(
            small.move(-190) + small.move(190), pen("M-350 -230 L-40 -230 M40 -230 L350 -230", F)
        ),
        y=316,
    )
    rays = pen("M330 0 L480 0 M300 210 L380 290 M300 -210 L380 -290", F)
    put(0x2383, merge(a, rays, rays.xf(a=-1)), y=368)
    one, zero = mark("1").xf(a=0.62, d=0.62), mark("0").xf(a=0.62, d=0.62)
    put(0x23E8, one.move(-one.width / 2 - 25) + zero.move(zero.width / 2 + 25), y=8)

    # Use the same stretch ladder after Unicode normalisation of U+2329/232A.
    for legacy, normalized, angle in zip("〈〉", "〈〉", "⟨⟩"):
        g = b[angle]
        key = b.set(legacy, g.outline, g.width, "Marker / angle bracket")
        b.c[ord(normalized)] = key
        b.variants(key, [(key, b.v[b.n(angle)][0][1]), *b.v[b.n(angle)][1:]])
