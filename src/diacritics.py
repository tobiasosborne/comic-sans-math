"""Combining diacritics. Position single marks over the preceding letter and
double marks across the boundary between two letters."""

import strokes
from ink import AXIS, repeat
from marker import dab, merge, pen
from operators import circle
from scribbles import star, wipe
from stretch import arrow


def install(b):
    def put(cp, p, x=-250, y=None):
        # Attached hooks meet the baseline; free accents clear the x-height.
        if y is None:
            if cp in (0x321, 0x322, 0x327, 0x328):
                y = 16 - p.height / 2
            elif (
                0x316 <= cp <= 0x319
                or 0x31C <= cp <= 0x333
                or cp in (0x339, 0x33A, 0x33B, 0x33C, 0x347, 0x34D, 0x359, 0x35C, 0x362)
            ):
                y = -71 - p.height / 2
            else:
                y = 612 + p.height / 2
        b.set(chr(cp), p.center(x, y), 0, "Marker / combining", accent=x)

    hook = pen("M-68 100 C-11 214 170 113 8 -5", 57)
    put(0x309, hook)
    put(0x30B, repeat(pen("M0 4 L66 139", 62), 2, 125))
    stem = pen("M-4 0 L0 174", 57)
    put(0x30D, stem)
    put(0x30E, repeat(stem, 2, 146))
    put(0x30F, repeat(pen("M0 5 L-68 145", 60), 2, 135))
    breve = pen("M-124 93 C-113 -47 116 -46 120 90", 57)
    put(0x310, breve + dab(0, 164, 45))
    put(0x311, breve.rotate(180))
    comma = merge(pen("M25 92 Q44 -1 -26 -54", 55), dab(24, 78, 44))
    put(0x312, comma.rotate(180))
    put(0x313, comma)
    put(0x314, comma.xf(a=-1))
    put(0x315, comma, x=-12)
    put(0x316, pen("M-63 66 L59 -57", 60))
    put(0x317, pen("M63 66 L-59 -57", 60))
    tack = pen("M-90 0 L95 1 M0 3 L2 154", 54)
    put(0x318, tack.rotate(90))
    put(0x319, tack.rotate(-90))
    put(0x31A, pen("M-82 124 L79 126 L79 -13", 57))
    put(0x31B, pen("M-91 0 Q98 5 35 159", 61), x=-14, y=540)
    arc = pen("M54 103 C-112 87 -112 -96 54 -101", 53)
    put(0x31C, arc)
    put(0x31D, tack)
    put(0x31E, tack.rotate(180))
    put(0x31F, merge(wipe(206, 55), stem.center(0, 0)))
    put(0x320, wipe(196, 57))
    turn = pen("M78 4 C86 -201 22 -226 -104 -143", 58)
    put(0x321, turn)
    put(0x322, turn.xf(a=-1))
    put(0x323, dab(0, 0, 57))
    put(0x324, repeat(dab(0, 0, 51), 2, 201))
    put(0x325, circle(78, 75, 53))
    put(0x326, comma)
    put(0x327, pen(strokes.CEDILLA, 66))
    put(0x328, pen(strokes.OGONEK, 66), x=-114)
    put(0x329, stem)
    bridge = pen("M-108 -69 L-110 54 L111 57 L112 -67", 53)
    put(0x32A, bridge)
    put(0x32B, pen("M-155 43 Q-96 -137 0 34 Q89 -137 155 43", 53))
    hat = pen("M-115 -52 L3 63 L111 -54", 58)
    for cp, p in enumerate((hat.rotate(180), hat, breve, breve.rotate(180)), 0x32C):
        put(cp, p)
    put(0x331, wipe(268, 57))
    double = repeat(wipe(476, 53), 2, dy=125)
    put(0x333, double)
    wave = pen("M-154 -41 C-30 129 35 -129 154 42", 52)
    put(0x334, wave.fit(w=506), y=AXIS)
    put(0x335, wipe(340, 57), y=AXIS)
    put(0x336, wipe(667, 57), y=AXIS)
    put(0x337, pen("M-162 -112 L161 109", 60), y=AXIS)
    put(0x338, pen("M-203 -466 Q-19 -13 207 463", 64), y=AXIS)
    put(0x339, arc.xf(a=-1))
    put(0x33A, bridge.rotate(180))
    put(0x33B, pen("M-80 80 L81 82 L82 -79 L-80 -81 Z", 47))
    put(0x33C, pen("M-150 19 Q-32 84 1 -76 Q44 83 152 19", 52))
    put(0x33D, pen("M-78 82 L81 -74 M83 78 L-76 -75", 56))
    put(0x33E, wave.rotate(90))
    put(0x33F, double)
    put(0x346, bridge)
    put(0x347, double.fit(w=324))
    put(0x34C, repeat(wave, 2, dy=147))
    put(0x34D, arrow("head", "head", 1100).fit(499, 183))
    put(0x359, star(133, 51, 6))
    put(0x35C, pen("M-365 97 C-313 -49 284 -53 365 98", 56), x=0)
    put(0x360, pen("M-356 -36 C-157 165 152 -159 355 47", 57), x=0)
    put(0x361, pen("M-365 0 C-308 191 298 189 365 0", 56), x=0)
    put(0x362, arrow("none", "head", 1025).fit(810, 218), x=0)
