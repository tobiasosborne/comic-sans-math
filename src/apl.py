"""APL operators on a common cell, with a narrower quad for stacked marks."""

from ink import AXIS, repeat
from marker import dab, merge, pen
from operators import circle
from scribbles import wipe
from supplemental import stack


def quad(w):
    return pen(f"M{-w} 397 Q0 390 {w} 401 L{w - 4} -397 L{-w} -393 Z", 57)


def install(b):
    def put(ch, p, y=AXIS):
        b.set(ch, p.center(416, y), 832, "Marker / APL")

    def mark(ch):
        return b[ch].outline.center(0, 0)

    frame = quad(222)
    bar = wipe(437, 57)
    stile = pen("M2 -398 Q-6 34 3 398", 61)
    jot = circle(118, 119, 53)
    ring = circle(318, 318, 63)
    delta = pen("M-272 -265 L1 266 L274 -264 Z", 61)
    tick = pen("M18 98 L-17 -57", 59)
    colon = repeat(dab(0, 0, 52), 2, dy=212).center(0, -89)
    put("⌶", merge(stile, repeat(wipe(486, 61), 2, dy=788).center(0, 0)))
    put("⌷", quad(135))
    put("⌸", merge(frame, bar, bar.move(y=-179)))
    put("⌹", merge(frame, bar, repeat(dab(0, 0, 57), 2, dy=397).center(0, 0)))
    put("⌺", merge(frame, mark("⋄").fit(445, 409)))
    put("⌻", frame + jot)
    put("⌼", merge(frame, circle(218, 210, 54)))
    put("⌽", merge(ring, stile))
    put("⌾", ring + circle(151, 148, 57))
    for j, d in enumerate((1, -1)):
        diagonal = pen("M-215 -394 L222 397", 60).xf(a=d)
        put("⌿⍀"[j], merge(diagonal, bar))
        put("⍁⍂"[j], merge(diagonal, frame))
        put("⍃⍄"[j], merge(frame, pen("M219 232 L-104 0 L217 -224", 57).xf(a=d)))
    put("⍉", merge(ring, diagonal))
    vane = merge(stile, pen("M-299 0 L308 2 M-177 106 L-299 0 L-179 -102", 61))
    for ch, angle in zip("⍅⍆⍏⍖", (0, 180, -90, 90)):
        put(ch, vane.rotate(angle))
    short = pen("M210 0 H-170 M-70 94 L-170 0 L-67 -94", 56)
    tall = pen("M1 -393 L0 320 M-96 198 L0 320 L99 197", 56)
    for ch, p in zip("⍇⍈⍐⍗", (short, short.rotate(180), tall, tall.rotate(180))):
        put(ch, merge(frame, p))
    for i, d in enumerate((1, -1)):
        tack = mark("⊥").fit(522, 668)
        put("⍊⍑"[i], stack(tack, bar, 64).xf(d=d))
        put("⍋⍒"[i], merge(delta, stile).xf(d=d))
        put("⍌⍓"[i], (frame + mark("∨").fit(283, 334)).xf(d=d))
        put("⍍⍔"[i], (frame + delta.fit(279, 339)).xf(d=d))
        put("⍎⍕"[i], merge(tack, jot).xf(d=d))
    for ch, p in zip("⍘⍙⍚⍛⍜⍮", (tick, delta, mark("⋄"), jot, ring.fit(507, 507), mark(";"))):
        put(ch, stack(p, bar, 78))
    put("⍝", mark("∩") + jot.move(y=29))
    put("⍞", frame + tick.move(y=167))
    put("⍟", ring + mark("★").fit(418, 412))
    put("⍠", frame + colon)
    dia = repeat(dab(0, 0, 49), 2, 195)
    for ch, p in zip(
        "⍡⍢⍣⍤⍥⍨⍩",
        (
            mark("⊤"),
            delta.rotate(180),
            mark("★").fit(479, 459),
            circle(166, 169, 61),
            ring,
            mark("∼"),
            mark(">"),
        ),
    ):
        put(ch, stack(dia, p, 66))
    for ch, src in zip("⍦⍧", "∪⊂"):
        put(ch, merge(mark(src), stile))
    put("⍪", stack(wipe(179, 61), mark(","), 56))
    for ch, p in zip(
        "⍫⍬⍭⍱⍲", (delta.rotate(180), circle(163, 287, 61), stile, mark("∨"), mark("∧"))
    ):
        put(ch, merge(p, mark("∼").fit(717, 148)))
    put("⍯", frame + mark("≠").fit(292, 423))
    put("⍰", frame + mark("?").fit(246, 561))
    iota = pen("M-127 249 L-21 245 L-19 -137 Q-18 -267 116 -184", 74)
    for ch, p in zip("⍳⍴⍵⍺", (iota, mark("ρ"), mark("ω"), mark("α"))):
        put(ch, p, 185 if ch == "⍴" else 255)
    for ch, src in zip("⍶⍷⍸⍹", "α∈⍳ω"):
        p = mark(src)
        put(ch, stack(p, wipe(max(241, p.width - 45), 58), 62), 193)
