"""Miscellaneous Symbols, U+2600-267F, and the script forms of the natural and sharp.

Every sign is drawn here with the marker nib. Families share one master: the ring of
the astronomical signs and faces, the ballot frame, the right-pointing hand, the
chess plinth, the card-suit outlines, the note head and the triangle of chasing
arrows. The star pair ★☆ belongs to classroom.py and scribbles.py and is left alone.
Only the handwriting digits are read from the book, for the numbered plastics.
"""

import math
import re

import strokes
from fences import crop
from ink import oval, poly
from marker import dab, hollow, merge, pen
from operators import circle
from technical import arc, at

SRC = "Marker / miscellaneous symbols"
T = 70  # main nib
F = 56  # detail nib
CY = 310  # centre of a full-size sign, about 680 units tall


# ----- Helpers -----


def solid(p):
    """Fill the outer contour of an outline drawing."""
    return max(p.parts(), key=lambda z: abs(z.area())).orient()


def fill(d, t=40):
    """A solid shape for each closed subpath of d; the nib softens the corners."""
    return merge(*(solid(pen(s, t)) for s in re.split(r"(?=M)", d) if s.strip()))


def engrave(p, d, t=F):
    """White lines through a solid drawing."""
    return hollow(p, pen(d, t))


def counter(p):
    """The paper inside a closed pen outline."""
    return hollow(solid(p), p)


def polar(r, deg):
    a = math.radians(deg)
    return r * math.cos(a), r * math.sin(a)


def path(*points, close=False):
    """A polyline through complex points, as an SVG path."""
    d = "M" + " L".join(f"{z.real:.1f} {z.imag:.1f}" for z in points)
    return d + (" Z" if close else "")


def tip(x, y, deg, s=120, spread=27):
    """A solid triangular arrowhead with its point at (x, y)."""
    a, b = at(x, y, s, deg + 180 - spread), at(x, y, s, deg + 180 + spread)
    return fill(f"M{x:.1f} {y:.1f} L{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f} Z", 26)


def rays(r0, r1, n=8, t=T, start=90):
    """n spokes from radius r0 to r1."""
    angles = [start + i * 360 / n for i in range(n)]
    return merge(*(pen(path(complex(*polar(r0, a)), complex(*polar(r1, a))), t) for a in angles))


# ----- Masters -----

HEART = (
    "M0 -330 C-80 -215 -330 -60 -330 120 C-330 270 -120 335 0 190 "
    "C120 335 330 270 330 120 C330 -60 80 -215 0 -330 Z"
)
SPADE = (
    "M0 345 C-90 225 -335 90 -335 -80 C-335 -235 -120 -270 -28 -150 "
    "C-38 -235 -95 -300 -165 -330 L165 -330 C95 -300 38 -235 28 -150 "
    "C120 -270 335 -235 335 -80 C335 90 90 225 0 345 Z"
)
DIAMOND = (
    "M0 345 C-80 215 -170 100 -250 0 C-170 -100 -80 -215 0 -345 "
    "C80 -215 170 -100 250 0 C170 100 80 215 0 345 Z"
)
LEAF = (  # a heart-shaped leaf, point at the origin, lobes up
    "M0 0 C-50 50 -175 110 -168 215 C-160 310 -45 320 0 245 "
    "C45 320 160 310 168 215 C175 110 50 50 0 0 Z"
)
# Right-pointing hand: the index finger on top, the thumb folded beneath it, then
# three curled fingers. The cuff shares the wrist line.
HAND = (
    "M-300 125 C-235 165 -160 178 -70 178 L370 178 C440 178 440 68 370 68 L75 68 "
    "C140 68 140 -10 75 -10 C148 -10 148 -88 72 -88 C142 -88 142 -165 66 -165 "
    "C130 -165 128 -240 55 -240 L-110 -240 C-190 -240 -255 -205 -300 -160 Z"
)
CUFF = "M-440 -180 L-300 -180 L-300 150 L-440 150 Z"
KNUCKLES = " M75 -10 L-150 -10 M72 -88 L-10 -88 M66 -165 L0 -165"


def install(b):
    def put(cp, p, w=None, y=CY):
        w = round(w or p.width + 140)
        n = b.set(chr(cp), p.center(w / 2, y), w, SRC)
        b.feats["ssty"].pop(n, None)
        return n

    def base(cp, p, w=None, bottom=-10):
        return put(cp, p, w, bottom + p.height / 2)

    def pair(cps, white, black):
        put(cps[0], white)
        put(cps[1], black)

    ring = circle(330, 330, T)  # the astronomical ring and the face
    disk = solid(ring)

    # ----- Weather, U+2600-2604, 2607, 2608, 2614 -----

    put(0x2600, merge(dab(0, 0, 150), rays(222, 338)))
    put(0x263C, merge(circle(150, 150, T), rays(232, 345)))
    put(
        0x2601,
        fill(
            "M-300 -150 L300 -150 C400 -150 420 40 300 50 C320 190 160 235 95 150 "
            "C60 300 -170 300 -185 155 C-280 200 -370 115 -315 30 "
            "C-410 5 -405 -150 -300 -150 Z"
        ),
    )
    canopy = fill(
        "M-345 60 C-335 330 335 330 345 60 C290 105 175 110 115 60 "
        "C55 110 -55 110 -115 60 C-175 110 -290 105 -345 60 Z"
    )
    umbrella = merge(canopy, pen("M0 300 L0 330 M0 90 L0 -250 C0 -345 -130 -345 -135 -250", T))
    put(0x2602, umbrella)
    drop = fill(
        "M0 55 C-20 20 -42 -5 -42 -30 C-42 -55 -22 -68 0 -68 "
        "C22 -68 42 -55 42 -30 C42 -5 20 20 0 55 Z",
        24,
    )
    put(
        0x2614, merge(umbrella, *(drop.move(x, y) for x, y in ((-230, 470), (10, 520), (250, 470))))
    )
    put(
        0x2603,
        merge(
            circle(195, 180, T).move(0, -150),
            circle(118, 115, T).move(0, 155),
            pen("M-150 265 L150 265", F),  # hat brim
            fill("M-85 265 L-75 395 L75 395 L85 265 Z", 30),
            *(dab(x, y, 22) for x, y in ((-42, 175), (42, 175), (0, -95), (0, -185))),
            pen("M-185 -70 L-330 40 M-285 5 L-320 -30 M185 -70 L330 40 M285 5 L320 -30", F),
        ),
    )
    put(
        0x2604,
        merge(
            dab(-205, -205, 118), pen("M-120 -90 L250 330 M-90 -160 L330 160 M-185 -60 L45 345", F)
        ),
    )
    put(0x2607, merge(pen("M130 330 L-190 40 L170 -230", T), tip(250, -315, -46, 150)))
    put(
        0x2608,
        merge(pen("M-210 -320 L-210 320 L220 320 L-30 40 L200 -230", T), tip(270, -315, -50, 140)),
    )

    # ----- Astronomical aspects, U+2609-260D -----

    put(0x2609, merge(ring, dab(0, 0, 80)))
    node = merge(
        pen("M-215 -110 C-265 130 -190 300 0 300 C190 300 265 130 215 -110", T),
        circle(85, 85, T).move(-225, -185),
        circle(85, 85, T).move(225, -185),
    )
    put(0x260A, node)
    put(0x260B, node.rotate(180))
    put(
        0x260C,
        merge(circle(175, 175, T).move(-90, -150), pen("M35 -25 L260 330", T)),
        y=CY - 30,
    )
    put(
        0x260D,
        merge(
            circle(95, 95, T).move(-215, -170),
            circle(95, 95, T).move(215, 170),
            pen("M-140 -110 L140 110", T),
        ),
    )

    # ----- Telephones: a handset on a body with a dial -----

    handset = "M-430 120 C-440 360 440 360 430 120 L300 120 C285 245 -285 245 -300 120 Z"
    body = "M-200 150 L200 150 L330 -230 L-330 -230 Z"
    posts = pen("M-180 140 L-180 250 M180 140 L180 250", T)
    hub = dab(0, -45, 30)
    dial = circle(112, 112, F).move(0, -45)
    put(0x260F, merge(pen(handset, T), pen(body, T), posts, dial, hub))
    put(0x260E, merge(fill(handset), hollow(fill(body), dial), posts, hub))

    # ----- Ballot boxes and saltire -----

    box = pen(strokes.SQUARE, 66, scale=1.08)
    put(0x2610, box)
    put(0x2611, merge(box, pen("M-185 35 L-50 -150 C20 0 120 180 300 400", 80)), y=CY + 20)
    put(0x2612, merge(box, pen("M-205 210 L205 -205 M-205 -205 L205 210", 74)))
    put(0x2613, pen("M-245 330 Q-10 20 255 -330 M-250 -330 Q10 -20 245 330", 80))

    # ----- Hot beverage, shogi pieces, plants -----

    put(
        0x2615,
        merge(
            pen("M-235 90 L235 90 C235 -80 150 -210 0 -210 C-150 -210 -235 -80 -235 90 Z", T),
            pen("M225 40 C350 55 345 -125 190 -125", T),  # handle
            pen("M-330 -290 Q0 -325 330 -290", T),  # saucer
            pen("M-80 165 C-140 225 -20 280 -80 345 M60 165 C0 225 120 280 60 345", F),
        ),
    )
    shogi = "M0 330 L215 245 L285 -320 L-285 -320 L-215 245 Z"
    pair((0x2616, 0x2617), pen(shogi, T), fill(shogi, T))
    leaf = fill(LEAF)
    put(
        0x2618,
        merge(*(leaf.rotate(a) for a in (0, 122, -122)), pen("M0 -10 C5 -140 50 -250 150 -335", T)),
    )
    # The reversed rotated floral heart: the leaf points left, its stem curls right.
    floral = merge(
        leaf.xf(a=1.3, d=1.3).rotate(-90).move(-318, 0),
        pen("M-30 0 C60 -10 150 -110 240 -40 C310 20 265 130 185 105 C125 85 145 20 200 35", T),
    )
    put(0x2619, floral, y=CY - 10)

    # ----- Pointing hands from one right-pointing master -----

    white = merge(pen(HAND, F), pen(CUFF, F), pen(KNUCKLES, 44))
    black = engrave(merge(fill(HAND, 50), fill(CUFF, 50)), "M-300 -200 L-300 170" + KNUCKLES, 34)
    put(0x261E, white)
    put(0x261C, white.xf(a=-1))
    put(0x261B, black)
    put(0x261A, black.xf(a=-1))
    put(0x261D, white.rotate(90))
    put(0x261F, white.rotate(-90))

    # ----- Warnings -----

    skull = fill(
        "M-105 -20 C-215 60 -230 345 0 350 C230 345 215 60 105 -20 L105 -80 L-105 -80 Z", T
    )
    skull = engrave(skull, "M-45 -80 L-45 -20 M0 -80 L0 -20 M45 -80 L45 -20", 30)  # teeth
    skull = hollow(
        skull, merge(dab(-70, 140, 52), dab(70, 140, 52), fill("M0 70 L-28 20 L28 20 Z", 20))
    )
    knobs = ((-280, -310), (-240, -360), (280, -60), (240, -10))
    bone = merge(pen("M-250 -330 L250 -40", T), *(dab(x, y, 36) for x, y in knobs))
    put(0x2620, merge(skull, bone, bone.xf(a=-1)))
    put(0x2621, pen("M-215 150 C-225 280 -175 320 -100 320 L190 320 L-195 -300 L210 -300", T))
    blades = merge(
        *(
            fill(
                arc(0, 0, 268, a - 30, a + 30) + arc(0, 0, 100, a + 30, a - 30, lead=" L") + " Z",
                30,
            )
            for a in (90, 210, 330)
        )
    )
    put(0x2622, merge(ring, dab(0, 0, 58), blades))
    # Biohazard: three crescents, each cut by a circle further out, and a broken ring
    # that shows only inside those cuts.
    arms = (90, 210, 330)
    cuts = merge(*(oval(*polar(212, a), 140) for a in arms))
    crescents = hollow(
        merge(*(oval(*polar(148, a), 182) for a in arms)), merge(cuts, oval(0, 0, 60))
    )
    band = hollow(oval(0, 0, 222), oval(0, 0, 168))
    windows = merge(*(oval(*polar(212, a), 108) for a in arms))
    put(0x2623, merge(crescents, hollow(band, hollow(band, windows))).xf(a=1.3, d=1.3))

    # ----- Staff and crosses -----

    wing = fill(
        "M-10 265 C-100 335 -250 355 -355 315 C-310 295 -290 280 -280 262 "
        "C-240 262 -205 252 -185 238 C-145 240 -105 232 -75 218 C-50 222 -25 215 -10 200 Z",
        30,
    )
    snake = pen(
        "M0 190 C-150 170 -150 70 0 50 C150 30 150 -70 0 -90 C-150 -110 -150 -210 0 -230", F
    )
    put(
        0x2624,
        merge(
            pen("M0 -340 L0 330", T),
            dab(0, 345, 42),
            wing,
            wing.xf(a=-1),
            snake,
            snake.xf(a=-1),
            dab(-95, 205, 32),
            dab(95, 205, 32),
        ),
    )
    ankh = "M0 50 C-170 210 -125 355 0 355 C125 355 170 210 0 50 Z M-215 50 L215 50 M0 50 L0 -330"
    put(0x2625, pen(ankh, T))
    # The orthodox footrest rises to the viewer's left.
    put(0x2626, pen("M0 -330 L0 345 M-110 250 L110 250 M-215 120 L215 120 M-140 -110 L140 -200", T))
    put(0x2627, pen("M0 -330 L0 330 C225 330 225 80 0 80 M-215 60 L215 -355 M-215 -355 L215 60", T))
    put(0x2628, pen("M0 -330 L0 345 M-125 230 L125 230 M-205 85 L205 85", T))
    put(
        0x2629,
        pen(
            "M0 -300 L0 300 M-300 0 L300 0 M-95 300 L95 300 M-95 -300 L95 -300 "
            "M-300 -95 L-300 95 M300 -95 L300 95",
            T,
        ),
    )
    # Syriac crosses: the west with flared ends and a pointed foot, the east budded.
    flare = fill("M0 205 L-80 315 L80 315 Z", 30)
    put(
        0x2670,
        merge(
            pen("M0 -300 L0 250 M-250 120 L250 120", T),
            flare,
            flare.rotate(90).move(-75, 120),
            flare.rotate(-90).move(75, 120),
            fill("M-55 -230 L0 -345 L55 -230 Z", 30),
        ),
    )
    bud = merge(dab(0, 0, 50), dab(-62, -62, 40), dab(62, -62, 40))
    ends = ((0, (0, 325)), (90, (-305, 120)), (-90, (305, 120)), (180, (0, -335)))
    put(
        0x2671,
        merge(
            pen("M0 -290 L0 280 M-260 120 L260 120", T),
            *(bud.rotate(a).move(*xy) for a, xy in ends),
        ),
    )

    # ----- Emblems -----

    crescent = hollow(dab(-60, 0, 320), dab(55, 40, 270))
    star = fill(strokes.STAR, 30).fit(230, 225)
    put(0x262A, merge(crescent, star.move(225, -5)))
    put(
        0x262B,
        merge(
            pen(
                "M0 -300 L0 230 M-75 300 C-65 355 -20 360 -10 300 M10 300 C20 360 65 355 75 300", T
            ),
            pen("M-110 330 C-360 230 -360 -170 -30 -300 M-120 220 C-240 140 -240 -80 -70 -180", F),
            pen("M110 330 C360 230 360 -170 30 -300 M120 220 C240 140 240 -80 70 -180", F),
        ),
    )
    # Khanda: a double-edged sword through a ring between two curved swords.
    put(
        0x262C,
        merge(
            fill("M0 360 C55 270 60 0 35 -170 L-35 -170 C-60 0 -55 270 0 360 Z", 24),
            pen("M-85 -170 L85 -170", T),
            circle(170, 170, F).move(0, -5),
            pen("M-120 -330 C40 -230 300 -170 330 230 M120 -330 C-40 -230 -300 -170 -330 230", F),
        ),
    )
    sickle = merge(hollow(oval(10, 30, 300), oval(65, 75, 262)), pen("M-200 -200 L-310 -330", 84))
    sickle = hollow(sickle, poly((10, 30), (400, 120), (400, 400), (120, 400)))  # open blade
    hammer = merge(pen("M250 -320 L-60 20", 84), fill("M-255 60 L-95 220 L25 100 L-135 -60 Z", 30))
    put(0x262D, merge(sickle, hammer))
    put(0x262E, merge(ring, pen("M0 330 L0 -330 M0 0 L-235 -235 M0 0 L235 -235", T)))
    r = 330 - T / 2 + 14  # the dark half runs into the ring, leaving no sliver
    dark = merge(crop(oval(0, 0, r), -400, -400, 0, 400), oval(0, -r / 2, r / 2))
    dark = hollow(dark, merge(oval(0, r / 2, r / 2), oval(0, -r / 2, 58)))
    put(0x262F, merge(ring, dark, oval(0, r / 2, 58)))

    # ----- Trigrams: bit k of the offset breaks line k, counted from the top -----

    for k in range(8):
        d = ""
        for row, y in enumerate((230, 0, -230)):
            whole = f" M-270 {y} L270 {y}"
            d += f" M-270 {y} L-65 {y} M65 {y} L270 {y}" if k >> row & 1 else whole
        put(0x2630 + k, pen(d, 104))

    # ----- Wheel and faces -----

    put(
        0x2638,
        merge(
            circle(252, 252, T),
            circle(70, 70, F),
            rays(70, 252, 8, F, 22.5),
            rays(252, 315, 8, T, 22.5),
            *(dab(*polar(330, 22.5 + 45 * i), 38) for i in range(8)),
        ),
    )
    eyes = merge(oval(-110, 95, 38, 55), oval(110, 95, 38, 55))
    smile = pen("M-185 -70 C-110 -210 110 -210 185 -70", T)
    put(0x263A, merge(ring, eyes, smile))
    put(0x2639, merge(ring, eyes, pen("M-170 -195 C-95 -80 95 -80 170 -195", T)))
    put(0x263B, hollow(disk, merge(eyes, smile)))

    # ----- Moon and planets -----

    moon = pen(arc(0, 0, 330, 118, -118) + " C70 -175 70 175 -155 291", T)
    put(0x263D, moon)
    put(0x263E, moon.xf(a=-1))
    cross = "M0 -20 L0 -330 M-140 -190 L140 -190"
    venus = merge(circle(175, 175, T).move(0, 155), pen(cross, T))
    put(0x2640, venus)
    put(0x2641, venus.rotate(180))
    put(
        0x263F,
        merge(
            circle(158, 158, T).move(0, 140),
            pen("M0 -18 L0 -297 M-126 -171 L126 -171 M-160 455 C-110 330 110 330 160 455", T),
        ),
    )
    put(
        0x2642,
        merge(
            circle(180, 180, T).move(-90, -90),
            pen("M38 38 L265 265 M105 270 L270 270 L270 105", T),
        ),
    )
    put(
        0x2643,
        pen(
            "M-300 225 C-270 360 -40 360 -75 180 C-100 60 -200 -20 -305 -40 L300 -40 M150 330 L150 -330",
            T,
        ),
    )
    put(
        0x2644,
        pen(
            "M-130 400 L-130 -60 M-260 275 L10 275 "
            "M-130 70 C-40 175 175 165 175 40 C175 -60 55 -115 55 -215 C55 -300 140 -330 205 -285",
            T,
        ),
    )
    put(
        0x2645,
        merge(
            pen(
                "M-270 330 C-200 220 -200 40 -270 -60 M270 330 C200 220 200 40 270 -60 "
                "M-230 140 L230 140 M0 330 L0 -70",
                T,
            ),
            circle(95, 95, T).move(0, -165),
        ),
    )
    put(
        0x2646,
        merge(
            pen(
                "M0 335 L0 -330 M-160 -185 L160 -185 "
                "M-245 300 C-245 80 -120 40 0 40 C120 40 245 80 245 300",
                T,
            ),
            pen(
                "M-305 240 L-245 335 L-185 240 M-60 270 L0 360 L60 270 M185 240 L245 335 L305 240",
                F,
            ),
        ),
    )
    put(0x2647, pen("M-170 -330 L-170 330 C190 330 190 30 -170 30 M-170 -330 L220 -330", T))

    # ----- Zodiac -----

    horn = pen(
        "M0 -330 C0 90 -40 330 -185 330 C-290 330 -335 235 -310 150 C-295 95 -255 75 -225 80", T
    )
    put(0x2648, merge(horn, horn.xf(a=-1)))
    put(
        0x2649,
        merge(
            circle(185, 185, T).move(0, -140),
            pen("M-320 330 C-300 160 -180 50 0 50 C180 50 300 160 320 330", T),
        ),
    )
    put(
        0x264A,
        pen(
            "M-280 330 C-100 255 100 255 280 330 M-280 -330 C-100 -255 100 -255 280 -330 "
            "M-125 285 L-125 -285 M125 285 L125 -285",
            T,
        ),
    )
    claw = merge(circle(92, 92, T).move(-200, 105), pen("M-205 197 C0 290 200 270 330 160", T))
    put(0x264B, merge(claw, claw.rotate(180)))
    put(
        0x264C,
        merge(
            circle(105, 105, T).move(-215, -170),
            pen(
                "M-130 -110 C-50 40 -170 170 -80 280 C10 380 230 340 210 170 "
                "C190 20 60 -60 110 -230 C140 -320 240 -335 300 -275",
                T,
            ),
        ),
    )
    legs = (
        "M-330 230 C-300 260 -260 260 -260 200 L-260 -270 "
        "M-260 150 C-260 300 -90 300 -90 150 L-90 -270 M-90 150 C-90 300 80 300 80 150"
    )
    put(
        0x264D, pen(legs + " L80 -330 M80 -20 C150 180 330 140 300 0 C275 -120 140 -170 20 -230", T)
    )
    put(
        0x264F,
        merge(pen(legs + " L80 -150 C80 -310 210 -320 300 -215", T), tip(330, -150, 60, 135)),
    )
    put(
        0x264E,
        pen(
            "M-330 -235 L330 -235 "
            "M-330 -70 L-140 -70 C-270 100 -170 280 0 280 C170 280 270 100 140 -70 L330 -70",
            T,
        ),
    )
    put(0x2650, pen("M-310 -310 L270 270 M80 290 L290 290 L290 80 M-220 20 L20 -220", T))
    put(
        0x2651,
        pen(
            "M-330 230 C-270 300 -200 260 -180 180 L-70 -300 L80 220 C110 315 290 315 290 170 "
            "C290 20 90 -50 70 -170 C55 -270 160 -330 240 -290",
            T,
        ),
    )
    zig = pen("M-330 0 L-220 120 L-110 0 L0 120 L110 0 L220 120 L330 0", T)
    put(0x2652, merge(zig.move(0, 60), zig.move(0, -170)))
    put(
        0x2653,
        pen(
            "M-290 330 C-120 200 -120 -200 -290 -330 M290 330 C120 200 120 -200 290 -330 M-240 0 L240 0",
            T,
        ),
    )

    # ----- Chess: one plinth, white in outline, black filled with white details -----

    plinth = "M-235 0 L235 0 L235 115 L-235 115 Z"
    P = 62  # nib of the white pieces

    def piece(cps, shape, lines="", ink="", dots=(), head=None):
        """shape: closed body above the plinth; lines: details, white on the black piece;
        ink: strokes common to both; dots: (x, y, r) balls; head: (x, y, r) round head."""
        common = [pen(ink, P)] if ink else []
        common += [dab(x, y, r) for x, y, r in dots]
        white = merge(pen(plinth + shape, P), *([pen(lines, 46)] if lines else []), *common)
        black = merge(fill(plinth, P), fill(shape, P), *common)
        black = hollow(black, pen("M-205 115 L205 115" + lines, 34))
        if head:
            x, y, r = head
            white = merge(white, circle(r - P / 2, r - P / 2, P).move(x, y))
            black = merge(black, dab(x, y, r))
        base(cps[0], white)
        base(cps[1], black)

    piece(
        (0x2654, 0x265A),
        " M-150 115 C-135 190 -140 245 -175 300 C-300 400 -235 545 -100 505 L0 450 L100 505 "
        "C235 545 300 400 175 300 C140 245 135 190 150 115 Z",
        " M-175 300 L175 300",
        " M0 455 L0 700 M-85 615 L85 615",
    )
    piece(
        (0x2655, 0x265B),
        " M-150 115 C-130 190 -135 245 -170 300 L-245 570 L-115 410 L0 610 L115 410 L245 570 "
        "L170 300 C135 245 130 190 150 115 Z",
        " M-170 300 L170 300",
        dots=((-252, 595, 44), (0, 650, 44), (252, 595, 44)),
    )
    piece(
        (0x2656, 0x265C),
        " M-165 115 L-145 455 L-235 465 L-235 650 L-155 650 L-155 560 L-40 560 L-40 650 L40 650 "
        "L40 560 L155 560 L155 650 L235 650 L235 465 L145 455 L165 115 Z",
        " M-145 455 L145 455",
    )
    piece(
        (0x2657, 0x265D),
        " M-165 115 C-95 160 -80 230 -100 300 C-190 385 -150 500 0 590 C150 500 190 385 100 300 "
        "C80 230 95 160 165 115 Z",
        " M-100 300 L100 300 M50 505 L-55 405",
        dots=((0, 642, 44),),
    )
    piece(  # the knight faces left
        (0x2658, 0x265E),
        " M-165 115 C-175 215 -95 285 -45 335 C-115 325 -175 295 -235 255 C-295 240 -315 295 -285 340 "
        "C-235 445 -125 575 -10 595 L35 680 L75 590 C195 525 235 335 195 115 Z",
        " M-105 475 L-60 475",
    )
    piece(
        (0x2659, 0x265F),
        " M-160 115 C-100 165 -72 265 -62 345 L62 345 C72 265 100 165 160 115 Z",
        " M-125 345 L125 345",
        head=(0, 462, 108),
    )

    # ----- Card suits -----

    pair((0x2661, 0x2665), pen(HEART, T), fill(HEART, T))
    pair((0x2664, 0x2660), pen(SPADE, T), fill(SPADE, T))
    pair((0x2662, 0x2666), pen(DIAMOND, T), fill(DIAMOND, T))
    lobes = ((0, 165), (-160, -40), (160, -40))
    foot = "M-20 -20 C-30 -200 -90 -290 -160 -330 L160 -330 C90 -290 30 -200 20 -20 Z"
    # The white club is the black one less the same shape eroded by the nib.
    centre = complex(0, sum(y for _, y in lobes) / 3)
    middle = [complex(*xy) for xy in lobes]
    black = merge(
        *(oval(*xy, 140) for xy in lobes), fill(path(*middle, close=True), 20), fill(foot, T)
    )
    hub = poly(*((q.real, q.imag) for q in (centre + (z - centre) * 0.97 for z in middle)))
    inner = merge(*(oval(*xy, 140 - T) for xy in lobes), hub, counter(pen(foot, T)))
    pair((0x2667, 0x2663), hollow(black, inner), black)

    # ----- Hot springs -----

    steam = "M{x} -120 C{a} -40 {a} 40 {x} 110 C{b} 180 {b} 260 {x} 330"
    put(
        0x2668,
        merge(
            pen(arc(0, -200, 330, 160, 380, 115), T),
            *(pen(steam.format(x=x, a=x - 75, b=x + 75), T) for x in (-160, 0, 160)),
        ),
    )

    # ----- Music -----

    notehead = oval(0, 0, 132, 92).rotate(24)

    def note(x=0):
        return merge(notehead.move(x, 0), pen(f"M{x + 112} 40 L{x + 112} 640", 62))

    beam = fill("M112 600 L492 640 L492 730 L112 690 Z", 24)
    base(0x2669, note(), bottom=-128)
    base(0x266A, merge(note(), pen("M112 640 C130 520 330 470 250 230", 62)), bottom=-128)
    base(0x266B, merge(note(), note(380), beam), bottom=-128)
    base(0x266C, merge(note(), note(380), beam, beam.move(0, -150)), bottom=-128)
    base(0x266D, pen("M-80 790 L-80 -10 C60 60 200 140 175 255 C150 360 0 330 -80 245", T))

    # The natural and sharp keep two script sizes: heavier nibs, a little more room.
    def natural(level):
        s, t, bar = 1 + 0.05 * level, 62 + 8 * level, 96 + 12 * level
        x = 105 * s
        return merge(
            pen(f"M{-x} 790 L{-x} 30 M{x} 460 L{x} -180", t),
            pen(f"M{-x} 380 L{x} 460 M{-x} 30 L{x} 110", bar),
        )

    def sharp(level):
        s, t, bar = 1 + 0.06 * level, 60 + 8 * level, 96 + 12 * level
        x, w = 80 * s, 158 * s
        return merge(
            pen(f"M{-x} 760 L{-x} -180 M{x} 790 L{x} -150", t),
            pen(f"M{-w} 180 L{w} 260 M{-w} 430 L{w} 510", bar),
        )

    for cp, draw in ((0x266E, natural), (0x266F, sharp)):
        n = b.n(chr(cp))
        p = draw(0)
        w = round(p.width + 130)
        b.set(n, p.center(w / 2, CY), w, SRC)
        for level, alt in enumerate(b.feats["ssty"][n], 1):
            q = draw(level).xf(d=1 + 0.03 * level)
            w = round(q.width + 130 + 14 * level)
            b.set(alt, q.center(w / 2, CY + 14 * level), w, SRC + " / script")

    # ----- Recycling: three arrows chase clockwise round a triangle -----
    # Each leaves the middle of one side, turns a corner and stops short of the
    # middle of the next side, so the gaps fall at the middles of the sides.

    def chase(R, gap=0.1, bend=0.24, back=0.0):
        """For each arrow: centre line, tip and direction. The line stops back from the tip."""
        v = [complex(*polar(R, 90 - 120 * i)) for i in range(3)]
        out = []
        for i in range(3):
            a, c, d = v[i - 1], v[i], v[(i + 1) % 3]
            u = (d - c) / abs(d - c)
            point = c + (d - c) * (0.5 - gap)
            k0, k1 = c + (a - c) * bend, c + (d - c) * bend
            line = (
                path(a + (c - a) * (0.5 + gap), k0)
                + f" Q{c.real:.1f} {c.imag:.1f} {k1.real:.1f} {k1.imag:.1f}"
                + " L"
                + path(point - u * back)[1:]
            )
            out.append((line, point, math.degrees(math.atan2(u.imag, u.real))))
        return out

    def head(point, deg, s, spread, inset=0):
        """Corners of a triangular arrowhead; inset shrinks it about its incentre."""
        p = [point] + [point - s * complex(*polar(1, deg + e)) for e in (-spread, spread)]
        sides = [abs(p[1] - p[2]), abs(p[2] - p[0]), abs(p[0] - p[1])]
        centre = sum(q * side for q, side in zip(p, sides)) / sum(sides)
        area = abs(((p[1] - p[0]).conjugate() * (p[2] - p[0])).imag) / 2
        k = 1 - inset / (2 * area / sum(sides))
        return [centre + (q - centre) * k for q in p]

    thin = merge(
        *(merge(pen(d, F), tip(p.real, p.imag, deg, 125, 30)) for d, p, deg in chase(415, back=90))
    )
    put(0x267A, thin)
    for k in range(7):
        key = str(k + 1)
        glyph = b[b.feats["ssty"][b.n(key)][1]]  # the bolder scriptscript digit
        assert glyph.origin.startswith("Marker /"), key
        digit = glyph.outline.fit(235 * glyph.outline.width / glyph.outline.height, 235)
        put(0x2673 + k, merge(thin, digit.center(0, -10)))

    W, t, S, A = 124, 40, 160, 40  # band, outline nib, head length and half angle
    bands, paper = [], []
    for d, p, deg in chase(420, 0.08, 0.16, S * 0.7):
        bands.append(merge(pen(d, W), fill(path(*head(p, deg, S, A), close=True), 24)))
        inner = head(p - t * 0.6 * complex(*polar(1, deg)), deg, S, A, t * 1.15)
        paper.append(merge(pen(d, W - 2 * t), poly(*((z.real, z.imag) for z in inner))))
    wide = merge(*bands)
    put(0x267B, wide)
    put(0x2672, merge(*(hollow(o, g) for o, g in zip(bands, paper))))
    small = wide.xf(a=0.58, d=0.58).center(0, 10)
    put(0x267C, hollow(disk, small))
    put(0x267D, merge(ring, small.xf(a=0.93, d=0.93)))

    loop = pen(strokes.LOOP, F, scale=0.62)  # two separate bowls, as for ∞
    put(0x267E, merge(ring, loop, loop.xf(a=-1)))
    k = 1.18  # the wheelchair is drawn small and enlarged with the nib kept
    put(
        0x267F,
        merge(
            dab(-30 * k, 300 * k, 62 * k),
            pen("M-55 195 L-55 10 L130 10 L175 -170 L280 -170 M-55 135 L110 135", T, scale=k),
            pen(arc(-70, -120, 195, 40, 290), T, scale=k),
        ),
    )
