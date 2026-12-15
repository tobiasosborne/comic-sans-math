"""Spacing punctuation, currency, fractions and letterlike symbols."""

from unicodedata import normalize

from ink import AXIS, Ink, repeat
from marker import dab, merge, pen
from operators import circle
from scribbles import star, wipe


def install(b):
    def put(ch, p, y=AXIS, w=None):
        w = w or round(p.width + 124)
        b.set(ch, p.center(w / 2, y), w, "Marker / stationery")

    def mark(ch):
        return b[ch].outline.center(0, 0)

    def word(s, gap=66):
        p = Ink()
        for ch in s:
            q = b[ch].outline
            p += q.move((p.box[2] + gap if p.value else 0) - q.box[0])
        return p

    for ch, base in zip("¡¿", "!?"):
        put(ch, mark(base).rotate(180), 171, b[base].width)
    for ch, base in zip("ªº", "ao"):
        put(ch, mark(base).xf(a=0.66, d=0.66), 544)
    for ch, base in zip("^\x60¨¯´", "\u0302\u0300\u0308\u0304\u0301"):
        put(ch, mark(base), 655)
    put("¸", pen("M-12 0 C137 -79 42 -173 -65 -162", 59), -82)
    put("¦", repeat(pen("M4 -173 L-3 173", 78), 2, dy=540), AXIS, 311)
    hook = pen("M165 365 C109 610 -289 412 -65 236 L102 107 C345 -108 35 -216 -75 -121", 69)
    put("§", merge(hook, hook.rotate(180)), AXIS)
    pilcrow = merge(
        pen("M285 355 L-49 353 C-345 346 -331 0 -49 -2 L-46 -370 M136 349 L142 -371", 74),
        dab(-97, 176, 172),
    )
    put("¶", pilcrow)
    put("⁋", pilcrow.xf(a=-1))
    for ch, base in zip("©®℗", "CRP"):
        p = circle(361, 362, 59) + mark(base).fit(347, 422)
        if ch == "®":
            p = p.xf(a=0.65, d=0.65)
        put(ch, p, 535 if ch == "®" else 347)
    angle = pen("M82 171 Q4 88 -86 -3 L78 -172", 68)
    for i, side in enumerate((1, -1)):
        put("‹›"[i], angle.xf(a=side))
        put("«»"[i], repeat(angle.xf(a=side), 2, 210))
    for ch in "\u00ad‐‑":
        put(ch, mark("-"), AXIS, b["-"].width)
    put("‒", wipe(b["0"].width - 159), AXIS, b["0"].width)
    put("―", wipe(968), AXIS, 1080)
    put("‗", repeat(wipe(494, 57), 2, dy=123), -143)
    for ch, count, high in [("‚", 1, False), ("‛", 1, True), ("„", 2, False), ("‟", 2, True)]:
        q = mark(",")
        if high:
            q = q.xf(a=-1)
        put(ch, repeat(q, count, 201), 624 if high else -33)
    put("‥", repeat(mark("."), 2, 313), 41, 621)
    put("‱", word("‰") + circle(114, 120, 67).center(b["‰"].outline.width + 188, 155), 347)
    put("‸", pen("M-168 -54 L0 145 L176 -51", 64), -138)
    put("※", mark("×") + sum((dab(0, 237, 53).rotate(i * 90) for i in range(4)), Ink()))
    for ch, base in zip("‼⁇", "!?"):
        put(ch, repeat(mark(base), 2, mark(base).width + 103), 365)
    arch = pen("M-314 -54 C-219 135 205 149 311 -48", 65)
    put("⁀", arch, 693)
    put("⁐", arch.move(y=239) + arch.rotate(180).move(y=-239))
    put("⁃", wipe(192, 121))
    for i, ch in enumerate("⁌⁍"):
        bullet = pen("M186 96 L-78 93 C-232 94 -232 -101 -76 -99 L186 -99 M55 -99 V91", 49)
        put(ch, merge(bullet, dab(-78, 0, 96)).xf(a=1 - 2 * i))
    put("⁎", mark("*"), 178)
    put("⁏", mark(";").xf(a=-1), 174)
    put("⁑", repeat(star(138, 60, 6), 2, dy=411))
    slash = pen("M-217 -355 Q-9 -4 223 371", 67)
    put("⁄", slash, 353, 300)
    put("⁒", slash + dab(-190, 290, 60) + dab(190, -274, 60), 352)
    for ch in "¼½¾⅓⅔⅕⅖⅗⅘⅙⅚⅛⅜⅝⅞":
        a, _, d = normalize("NFKC", ch)
        put(
            ch,
            mark(a).fit(252, 345).move(-274, 202) + slash + mark(d).fit(252, 345).move(274, -196),
            352,
        )
    for ch, pair in zip("℀℁℅℆⅍", ("ac", "as", "co", "cu", "AS")):
        put(
            ch,
            mark(pair[0]).fit(302, 338).move(-307, 215)
            + slash
            + mark(pair[1]).fit(302, 338).move(307, -201),
            352,
        )

    # Currency strokes are drawn locally to leave space in the bowls.
    stem = pen("M-3 -400 Q6 -39 1 391", 63)
    bars = repeat(wipe(384, 59), 2, dy=144).center(0, 0)
    put("¢", merge(mark("C").fit(470, 557), stem))
    pound = pen(
        "M226 243 C124 446 -146 402 -133 159 C-106 -125 12 -373 -187 -327 C-342 -291 -183 -179 -60 -259 Q137 -394 235 -263",
        80,
    )
    put("£", merge(pound, wipe(417, 69).move(-38, 6)), 353)
    put("₤", merge(pound, bars.move(-32, 36)), 353)
    put(
        "¤",
        merge(
            circle(205, 204, 71), *(pen("M122 143 L248 244", 68).rotate(i * 90) for i in range(4))
        ),
    )
    put("¥", merge(mark("Y"), bars.move(-13, -116)), 353)
    put("₣", merge(mark("F"), wipe(352, 65).move(-138, -151)), 353)
    put("₧", word("Pts").xf(a=0.87), 350)
    put("₫", merge(mark("d"), wipe(280, 62).move(158, 236)) + wipe(403, 60).move(-20, -478), 279)
    put("€", merge(pen("M209 292 C-306 668 -461 -623 225 -298", 86), bars.move(-142)), 353)
    put(
        "₹",
        pen(
            "M-254 346 L257 343 M-259 168 L235 174 M-185 344 C167 359 171 -55 -224 -26 L153 -351",
            77,
        ),
        350,
    )
    put(
        "₺",
        pen("M-125 334 L-134 -333 Q186 -349 265 -34 M-249 85 L112 223 M-241 -88 L121 52", 75),
        345,
    )
    put("₽", merge(mark("P"), wipe(418, 64).move(-151, -157)), 353)

    for ch, base in zip("℃℉", "CF"):
        put(ch, word("°" + base), 366)
    put("℄", merge(mark("C").fit(448, 500), mark("L").move(208)), 353)
    put("ℇ", mark("ε").fit(509, 728), 354)
    put(
        "℈",
        pen(
            "M-239 143 C-362 522 277 447 241 -15 Q193 -499 -226 -278 M-51 -31 L196 -25 M-54 31 L-55 -118",
            67,
        ),
        346,
    )
    put("℔", merge(word("lb").center(0, 0), wipe(532, 64).move(-122, 209)), 355)
    put("№", mark("N") + mark("o").fit(313, 313).move(573, 87) + wipe(271, 62).move(573, -165), 355)
    for ch, base in zip("℞℟℣", "RRV"):
        extra = (
            pen("M31 -313 L308 -47", 66)
            if ch == "℞"
            else pen("M106 415 C316 587 -233 -515 9 -444 Q63 -429 51 -391", 56)
        )
        put(ch, merge(mark(base), extra), 347)
    for ch, text in zip("℠℡™℻", ("SM", "TEL", "TM", "FAX")):
        high = ch in "℠™"
        size = 0.54 if high else 0.69
        put(ch, word(text).xf(a=size, d=size), 559 if high else 309)
    put(
        "℥",
        pen("M-144 443 L115 448 L-85 277 L175 289 L-49 100 C301 144 202 -422 -114 -299", 74),
        299,
    )
    for ch, base in zip("℩Ⅎ⅁⅂⅄⅋ⅎ", "ιFGLY&f"):
        put(ch, mark(base).rotate(180), 341 if ch != "℩" else 255)
    put("⅃", mark("L").xf(a=-1), 341)
    for ch, base in zip("KÅ", "KÅ"):
        g = b[base]
        b.set(ch, g.outline, g.width, "Marker / unit", g.ic, g.accent)
    put("℮", pen("M315 30 L-291 24 C-288 413 301 440 315 30 M-291 24 Q-258 -455 296 -158", 69))
    put("ℹ", mark("i"))
    put("℺", mark("Q").rotate(90), 338)
    put(
        "⅊",
        pen(
            "M-270 53 L-272 198 H61 C329 202 325 -132 81 -129 L-119 -126 M-116 347 L-119 -344 H237",
            72,
        ),
        353,
    )
    put(
        "⅌",
        pen(
            "M-344 134 C-392 485 -104 413 -131 237 L-157 -189 C-176 -513 86 -413 33 37 Q-8 393 160 311 C397 231 280 -3 24 -5 C-351 -4 -205 205 35 132 Q266 61 316 -189",
            65,
        ),
    )
    loop = pen("M-161 -142 C173 -121 58 221 -20 132 C-135 -4 -43 -146 169 -142", 56)
    head = pen("M-574 207 V-163 H-811 M-805 16 H-574", 62)
    put("⅏", head + merge(repeat(loop, 3, 244)))
    put("〒", merge(repeat(wipe(618, 74), 2, dy=192).move(y=136), pen("M0 135 L4 -356", 77)))
    put("〰", pen("M-541 -93 C-341 371 -274 -361 -51 -60 C148 341 218 -353 513 106", 78), 348)
    put(
        "の",
        pen(
            "M45 269 C-56 -346 -302 -356 -347 -107 C-451 391 363 548 369 33 Q381 -184 137 -300", 77
        ),
        343,
    )
    put(
        "𞻰",
        pen(
            "M-543 -116 Q86 -126 204 -53 L500 15 L176 62 L294 178 M256 130 C230 345 480 156 256 130",
            60,
        ),
        171,
    )
    put("𞻱", pen("M-484 -72 Q-283 -163 -329 214 C-338 -163 -232 -172 485 33 L206 99", 64), 183)
