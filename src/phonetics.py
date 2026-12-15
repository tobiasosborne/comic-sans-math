"""IPA letters, small capitals and spacing modifiers, U+0250..U+02FF and U+1D00..U+1DFF.

Every letter is a centre line for the round marker, mostly the hand's own
letters from hands.py turned, mirrored, extended or given a hook. Turning,
mirroring and small capitals act on the centre line before the nib, so the
stroke weight never changes with the transformation.
"""

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.svgLib.path import parse_path

from hands import ALPHA, FIG, FIT, GREEK, SHAPE
from ink import Ink, rect
from marker import dab, hollow, merge, pen

NIB = 96  # the lower case nib of hands.sketch at text size
SOURCE = "Marker / phonetics"
SUP = 0.61, 323  # the scale and baseline of textmarks' literal superscripts


# --- centre-line algebra ---------------------------------------------------


def _ink(d):
    p = Ink()
    parse_path(d, p)
    return p


def _d(p):
    s = SVGPathPen(None, ntos=lambda v: f"{round(v, 1):g}")
    p.replay(s)
    return s.getCommands()


def tf(d, a=1, b=0, c=0, e=1, x=0, y=0):
    """Affine map of a centre line."""
    return _d(_ink(d).xf(a, b, c, e, x, y))


def mirror(d):
    return tf(d, a=-1)


def flip(d, h=470):
    """Upside down about the middle of the band 0..h, stem sides unchanged."""
    return tf(d, e=-1, y=h)


def turn(d, h=470):
    """Rotated through 180 degrees. x-height bodies keep the x-height band,
    ascenders become descenders and the reverse."""
    return tf(d, a=-1, e=-1, y=h)


def sub(d, old, new):
    """Replace one piece of a centre line, failing loudly if it is absent."""
    assert d.count(old) == 1, (old, d)
    return d.replace(old, new)


def letter(ch):
    return (ALPHA | FIG | GREEK)[ch]


def nib(ch=""):
    return NIB * (0.956 if ch and ch in "eεξβωϑΦΘϖgB8" else 1)


def draw(d, w=NIB, sx=1):
    """Stroke a centre line; sx is the hands' slight horizontal proportion."""
    return pen(d, w).xf(a=sx)


def small_cap(d, sx=0.8, sy=0.646):
    """Capital centre lines reduced to the x-height, weight unchanged."""
    return tf(d, a=sx, e=sy, y=3)


def solid(shape):
    return max(shape.parts(), key=lambda z: abs(z.area())).orient()


# --- shared hooks, written as continuations of a centre line ----------------


def retroflex(x, y=0):
    """A stem foot that continues below the baseline and curls to the right."""
    return f"C{x} {y - 120} {x + 40} {y - 175} {x + 132} {y - 158}"


# --- local letters, at text size ---------------------------------------------

EZH = "M88 456 C196 449 332 455 432 463 C356 382 278 311 203 247 C364 251 458 152 441 21 C416 -170 182 -262 58 -152"
ESH = "M392 670 C352 760 222 742 221 604 C219 404 238 96 224 -114 C216 -226 128 -262 84 -186"
GLOTTAL = "M70 585 C112 790 499 750 439 559 C405 452 247 430 241 300 C238 200 241 104 240 12"
OPEN_E = GREEK["ε"]


def install(b):
    def place(u, p, l=55, r=52, source=SOURCE, accent=None):
        p = p.move(l - p.box[0])
        w = round(p.width + l + r)
        if accent is None:
            # Centre accents on the x-height body, not on hooks and tails.
            body = p
            if "superscript" not in source:
                body = hollow(p, rect(-3000, 515, 5000, 3000) + rect(-3000, -3000, 5000, -15))
            x0, _, x1, _ = (body if body.value else p).box
            accent = (x0 + x1) / 2
        n = b.set(chr(u), p, w, source, accent=accent)
        b.feats["ssty"].pop(n, None)
        return n

    def mark(u, p, w=None, x=None, y=None, side=48):
        """Spacing marks: centred in their advance; y centres the ink."""
        w = w or round(p.width + 2 * side)
        p = p.center(w / 2 if x is None else x, y)
        n = b.set(chr(u), p, w, SOURCE + " modifier", accent=w / 2)
        b.feats["ssty"].pop(n, None)
        return n

    def ours(d, ch=""):
        return draw(d, nib(ch), SHAPE.get(ch, 1))

    def dot_of(ch):
        x, y = (146, 666) if ch == "i" else (241, 668)
        return dab(x * SHAPE.get(ch, 1), y, 59)

    # The superscript masters follow hands.sketch at level 1, then textmarks.
    def sup_ink(d, ch=""):
        p = pen(d, nib(ch) + 7).xf(a=SHAPE.get(ch, 1) * 1.045, d=1.016)
        s, y = SUP
        return p.xf(a=s, d=s).move(y=y)

    def sup(u, d, ch="", l=38, r=38):
        place(u, sup_ink(d, ch), l, r, SOURCE + " superscript")

    T = {}  # centre lines of full size letters, kept for the superscripts

    # 1. Turned, reversed and inverted hand letters.
    # The hand's a is single storey, so ɐ is drawn as a turned double storey
    # a: a straight stem on the left, the bowl hung from its top, the old
    # top hook below. Turning the hand's own a would only repeat ɒ.
    T[0x250] = (
        "M36 468 C78 476 104 446 104 380 L104 62 C132 -2 300 -24 386 62"
        " M104 212 C200 188 404 200 404 332 C404 442 300 472 226 470 C166 468 126 450 104 420"
    )
    # Latin alpha: the stem rises past the bowl and stands without a tail.
    alpha = "M474 330 C370 558 68 471 68 223 C68 -34 358 -65 474 114 M478 489 Q468 239 479 4"
    T[0x251] = alpha
    T[0x252] = turn(alpha)
    T[0x254] = mirror(letter("c"))
    T[0x258] = mirror(letter("e"))
    T[0x259] = turn(letter("e"))
    T[0x25B] = OPEN_E
    T[0x25C] = mirror(OPEN_E)
    closing = "M392 411 C482 331 487 134 412 49"
    T[0x25E] = mirror(OPEN_E + " " + closing)
    T[0x29A] = OPEN_E + " " + closing
    T[0x265] = turn(letter("h"))
    T[0x26F] = turn(letter("m"))
    T[0x270] = turn(sub(letter("m"), "M100 453", "M100 703"))
    T[0x279] = turn(letter("r"))
    T[0x27A] = turn(sub(letter("r"), "C118 307 105 156 113 13", "C118 307 105 0 111 -270"))
    T[0x27B] = turn(
        "M8 742 C72 778 107 718 107 620 C107 450 110 156 113 13 M115 298 C183 469 385 550 388 326"
    )
    T[0x287] = turn(letter("t"))
    T[0x28C] = turn(letter("v"))
    T[0x28D] = turn(letter("w"))
    T[0x28E] = turn(letter("y"))
    T[0x29E] = turn(letter("k"))
    T[0x294] = GLOTTAL
    T[0x295] = mirror(GLOTTAL)
    T[0x296] = flip(GLOTTAL, 600)
    T[0x2A1] = GLOTTAL + " M138 190 L343 196"
    T[0x2A2] = mirror(T[0x2A1])
    T[0x27E] = "M112 6 C110 190 106 330 140 398 C186 488 330 494 382 404"
    T[0x27F] = mirror(T[0x27E])

    # 2. Hooks, tails, curls and bars on hand letters.
    bowl_b = "M118 369 C251 488 466 500 480 266 C494 41 294 -17 118 63"
    bowl_d = "M417 394 C313 537 86 431 78 206 C73 17 299 -59 427 104"
    bowl_g = "M433 406 C292 561 65 344 75 172 C84 13 276 -28 395 162"
    bowl_q = "M418 432 C238 547 52 319 76 124 C91 7 241 -30 381 52"
    arch_h = "M102 251 C149 379 285 531 380 441"
    top_hook = "M106 18 C104 250 102 480 121 590 C140 696 232 752 336 698"
    T[0x253] = bowl_b + " " + top_hook
    T[0x256] = bowl_d + " M452 753 C445 500 438 200 444 20 " + retroflex(444, 20)
    T[0x257] = bowl_d + " M451 15 C440 250 444 512 468 612 C492 712 590 758 660 700"
    T[0x260] = (
        bowl_g
        + " M580 640 C486 694 446 586 446 420 C402 217 439 7 367 -151 C318 -257 198 -248 81 -217"
    )
    T[0x261] = letter("g")
    T[0x266] = sub(top_hook, "M106 18", "M98 16") + " " + arch_h + " C434 391 390 168 458 12"
    T[0x267] = (
        sub(top_hook, "M106 18", "M98 16")
        + " "
        + arch_h
        + " C434 391 426 150 428 -64 C430 -206 356 -262 252 -212"
    )
    T[0x268] = letter("i") + " M30 256 L250 258"
    T[0x26B] = letter("l") + " M-34 322 C4 462 78 462 118 392 C158 322 232 322 270 462"
    T[0x26C] = letter("l") + " M276 380 L40 384 C-66 386 -68 566 40 566 C124 566 128 470 122 384"
    T[0x26D] = "M125 751 C129 503 117 245 117 30 " + retroflex(117, 30)
    T[0x26E] = (
        "M100 751 C104 503 96 245 100 20 M100 458 L454 462 C380 382 302 312 232 248 C392 254 484 152 466 22 C442 -168 214 -260 80 -150"
    )
    T[0x271] = sub(
        letter("m"),
        "C639 397 641 151 679 2",
        "C639 397 652 160 652 -60 C652 -196 580 -254 496 -208",
    )
    T[0x272] = sub(
        letter("n"),
        "M98 464 C91 332 104 154 92 20",
        "M98 464 C95 300 98 100 96 -84 C94 -196 34 -250 -40 -192",
    )
    T[0x273] = sub(
        letter("n"), "C443 406 373 219 444 17", "C443 406 430 220 432 30 " + retroflex(432, 30)
    )
    T[0x275] = letter("o") + " M88 244 L420 248"
    T[0x277] = GREEK["ω"] + " M129 462 C248 532 472 532 591 463"
    T[0x27C] = sub(letter("r"), "C118 307 105 156 113 13", "C118 307 105 60 110 -242")
    T[0x27D] = sub(
        letter("r"), "C118 307 105 156 113 13", "C118 307 110 150 112 20 " + retroflex(112, 20)
    )
    T[0x282] = (
        "M397 383 L382 475 C234 445 92 392 112 291 C123 237 352 270 363 126 C370 10 186 -16 108 22"
        " C46 -26 46 -150 126 -180 C186 -202 244 -180 276 -146"
    )
    T[0x283] = ESH
    T[0x284] = (
        "M414 604 C358 690 262 664 257 548 C252 330 300 -40 257 -177 C220 -270 109 -272 53 -103 M124 242 L396 250"
    )
    T[0x285] = "M56 398 C96 482 202 474 211 362 C220 200 212 0 220 -118 C228 -230 332 -252 404 -168"
    T[0x286] = (
        "M392 670 C352 760 222 742 221 604 C219 404 236 96 226 -40"
        " C224 -200 170 -290 90 -290 C-10 -290 -10 -110 110 -110 C220 -110 310 -170 410 -260"
    )
    T[0x288] = sub(
        letter("t"), "C208 438 239 206 221 34", "C208 438 225 206 221 26 " + retroflex(221, 26)
    )
    T[0x289] = letter("u") + " M14 244 L496 250"
    T[0x28A] = (
        "M36 448 C96 470 150 444 136 392 C70 300 60 140 144 58 C222 -18 362 -12 424 76 C484 160 462 304 400 392 C388 444 440 470 500 448"
    )
    T[0x28B] = "M92 462 C86 300 80 100 220 22 C362 -42 444 122 432 300 C426 420 380 474 324 446"
    T[0x290] = sub(
        letter("z"), "C237 29 331 40 447 14", "C237 29 331 40 420 24 C452 10 470 -110 552 -142"
    )
    T[0x291] = sub(
        letter("z"),
        "C237 29 331 40 447 14",
        "C200 20 300 20 350 0 C430 -40 410 -180 310 -180 C210 -180 230 -40 320 10 C380 40 430 30 480 20",
    )
    T[0x292] = EZH
    T[0x293] = sub(
        EZH,
        "C416 -170 182 -262 58 -152",
        "C424 -110 330 -190 230 -190 C110 -190 100 -40 210 -40 C310 -40 330 -200 420 -300",
    )
    T[0x255] = (
        "M414 416 C265 515 158 429 100 252 C56 112 128 6 250 4"
        " C400 2 474 132 382 204 C290 266 204 120 288 8 C330 -48 390 -92 452 -118"
    )
    T[0x297] = tf(letter("c"), e=1.34, y=-152)
    T[0x298] = letter("O")
    T[0x29D] = (
        "M250 448 C252 250 262 0 256 -104 C250 -260 60 -310 40 -206 C24 -110 210 -90 396 -172"
    )
    T[0x2A0] = bowl_q + " M580 690 C470 740 432 620 430 455 C400 223 371 58 358 -240"
    # Turned h with a fishhook on the short arm; ʯ also hooks the long stem.
    fishhook = sub(
        letter("h"), "C434 391 390 168 458 12", "C434 391 420 160 440 90 C460 10 540 -40 610 40"
    )
    T[0x2AE] = turn(fishhook)
    T[0x2AF] = turn(sub(fishhook, "M98 737 C128 523", "M-34 720 C-18 790 98 800 99 690 C110 523"))
    T[0x278] = GREEK["ϕ"]
    T[0x263] = (
        "M64 458 C140 340 220 150 256 -20 C290 -100 374 -172 348 -240 C324 -298 188 -298 164 -240 C138 -172 222 -100 256 -20 C300 120 380 300 452 458"
    )
    T[0x264] = (
        "M40 432 C72 474 124 470 152 420 C190 350 222 262 250 196 C290 112 366 70 342 18 C320 -22 180 -22 158 18 C134 70 210 112 250 196 C280 262 316 350 350 420 C376 474 424 474 456 432"
    )
    T[0x269] = GREEK["ι"]
    T[0x25F] = letter("j") + " M150 242 L376 250"

    # The hand letter behind each drawing lends its nib, proportion and
    # sidebearings; turned and mirrored drawings exchange the sidebearings.
    SRC = dict(
        zip(
            [0x253, 0x254, 0x256, 0x257, 0x258, 0x259, 0x25B, 0x25C, 0x25E, 0x25F, 0x260, 0x261],
            "bcddeeεεεjgg",
        )
    )
    SRC.update(
        zip(
            [0x265, 0x266, 0x267, 0x268, 0x269, 0x26B, 0x26C, 0x26D, 0x26F, 0x270, 0x271, 0x272],
            "hhhiιlllmmmn",
        )
    )
    SRC.update(
        zip(
            [0x273, 0x275, 0x277, 0x278, 0x279, 0x27A, 0x27B, 0x27C, 0x27D, 0x282, 0x287, 0x288],
            "noωϕrrrrrstt",
        )
    )
    SRC.update(
        zip(
            [
                0x289,
                0x28C,
                0x28D,
                0x28E,
                0x290,
                0x291,
                0x298,
                0x29A,
                0x29D,
                0x29E,
                0x2A0,
                0x2AE,
                0x2AF,
            ],
            "uvwyzzOεjkqhh",
        )
    )
    swapped = {0x254, 0x258, 0x25C, 0x25E, 0x265, 0x26F, 0x270, 0x279, 0x27A, 0x27B, 0x287, 0x28C}
    swapped |= {0x28D, 0x28E, 0x29E, 0x2AE, 0x2AF}
    sides = {
        0x268: (50, 48),
        0x26B: (50, 48),
        0x26C: (50, 48),
        0x272: (40, 52),
        0x283: (24, 24),
        0x284: (24, 24),
        0x285: (24, 24),
        0x286: (24, 24),
        0x29D: (24, 30),
    }

    def fit(u):
        if u in sides:
            return sides[u]
        l, r = FIT.get(SRC.get(u), (55, 52))
        return (r, l) if u in swapped else (l, r)

    for u, d in T.items():
        p = ours(d, SRC.get(u, ""))
        if u == 0x268:
            p += dot_of("i")
        if u == 0x29D:
            p += dot_of("j")
        if u == 0x298:
            p += dab(400, 352, 64)
        place(u, p, *fit(u))

    # Rhotic hook: a short rising flick off the right shoulder of the vowel.
    hook = "M0 0 C62 -6 112 30 132 104 C148 160 176 194 226 184"

    def rhotic(u, src):
        d = T[src]
        p = ours(d, SRC[src])
        x, y = p.box[2] - 40, 262
        q = merge(p, draw(tf(hook, x=x, y=y), 82))
        place(u, q)

    rhotic(0x25A, 0x259)
    rhotic(0x25D, 0x25C)

    # 3. Small capitals from the hand capitals.
    caps = {
        0x262: "G",
        0x26A: "I",
        0x274: "N",
        0x280: "R",
        0x299: "B",
        0x29C: "H",
        0x29F: "L",
        0x1D00: "A",
        0x1D07: "E",
        0x1D1C: "U",
    }
    # The hand's Y is a y without its tail; the small capital takes a stem.
    T[0x28F] = "M58 462 C126 384 190 304 250 232 M442 462 C374 384 310 304 250 232 L252 6"
    place(0x28F, ours(T[0x28F]))
    for u, ch in caps.items():
        T[u] = small_cap(letter(ch), (0.62 if ch == "I" else 0.8) * SHAPE.get(ch, 1))
        place(u, ours(T[u]))
    T[0x281] = flip(T[0x280])
    place(0x281, ours(T[0x281]))
    g_hook = "M556 640 C548 840 640 990 770 940"
    T[0x29B] = small_cap(letter("G") + " " + g_hook, 0.8 * SHAPE["G"])
    place(0x29B, ours(T[0x29B]))
    T[0x276] = (
        "M332 456 C162 470 62 360 62 230 C62 92 162 2 332 8 M332 462 L332 2 M332 458 L562 462 M332 240 L520 244 M332 4 L576 0"
    )
    place(0x276, ours(T[0x276]))

    # 4. Digraphs and ligatures: the second letter joins the first.
    def pair(u, a, b2, gap=-12, sa="", sb=""):
        p = ours(a, sa)
        q = ours(b2, sb)
        place(u, merge(p, q.move(p.box[2] + gap - q.box[0])))

    # Z and ezh reach back with their top bar alone, so the join with the
    # stem of d closes no new counter.
    def reach(d):
        return d.replace("M84 449", "M10 452", 1).replace("M88 456", "M14 456", 1)

    eng = sub(
        letter("n"),
        "C443 406 373 219 444 17",
        "C443 406 428 160 430 -60 C432 -200 360 -256 256 -210",
    )
    pair(0x2A3, letter("d"), reach(letter("z")), -40, "d", "z")
    pair(0x2A4, letter("d"), reach(EZH), -40, "d")
    pair(0x2A5, letter("d"), reach(T[0x291]), -40, "d")
    pair(0x2A6, letter("t"), letter("s"), -64, "t", "s")
    pair(0x2A7, letter("t"), ESH, -84, "t")
    pair(0x2A8, letter("t"), T[0x255], -64, "t")
    pair(0x2A9, letter("f"), eng, -62, "f")
    pair(0x2AA, letter("l"), letter("s"), -10, "l", "s")
    pair(0x2AB, letter("l"), letter("z"), -10, "l", "z")

    # 5. Percussives.
    w_small = ours(tf(letter("w"), 0.6, 0, 0, 0.58))
    place(0x2AC, w_small + w_small.move(0, 404))
    cup = "M66 0 L66 236 L384 236 L384 0"
    place(0x2AD, ours(cup + " " + tf(cup, y=410)))

    # 6. Palatal hooks: a small j tail hung from the foot of the last stroke.
    def palatal(x, y=0):
        return f"M{x} {y} C{x + 6} {y - 70} {x + 2} {y - 150} {x - 60} {y - 176} C{x - 104} {y - 194} {x - 140} {y - 170} {x - 150} {y - 136}"

    for u, ch, (x, y) in [
        (0x1D81, "d", (451, 15)),
        (0x1D84, "k", (450, 12)),
        (0x1D85, "l", (117, 28)),
        (0x1D8A, "s", (312, 4)),
        (0x1D8D, "x", (478, 20)),
        (0x1D8E, "z", (447, 14)),
    ]:
        T[u] = letter(ch) + " " + palatal(x, y)
        place(u, ours(T[u], ch), *FIT[ch])
    T[0x1D98] = sub(
        ESH,
        "C219 404 238 96 224 -114 C216 -226 128 -262 84 -186",
        "C219 404 236 96 226 -40 " + retroflex(226, -40),
    )
    place(0x1D98, ours(T[0x1D98]), 24, 24)

    # 7. Superscript modifier letters.
    # Hand letters, as textmarks raises ⁱ and ⁿ: the level 1 master at 61%.
    s, rise = SUP
    for u, src in [
        (0x2B0, "h"),
        (0x2B2, "j"),
        (0x2B3, "r"),
        (0x2B7, "w"),
        (0x2B8, "y"),
        (0x2E1, "l"),
        (0x2E2, "s"),
        (0x2E3, "x"),
    ]:
        l, r = FIT[src]
        if src == "j":
            # Its dot, placed and sized as hands.sketch does at level 1.
            dot = dab(241 * 1.045 * s, 668 * 1.016 * s + rise, 63 * s)
            place(u, sup_ink(letter(src), src) + dot, l * s + 8, r * s + 8, SOURCE + " superscript")
            continue
        sup(u, letter(src), src, l * s + 8, r * s + 8)
    # Drawings of this module, raised the same way.
    for u, src in [
        (0x2B1, 0x266),
        (0x2B4, 0x279),
        (0x2B5, 0x27B),
        (0x2B6, 0x281),
        (0x2E0, 0x263),
        (0x1D9B, 0x252),
        (0x1DA3, 0x265),
        (0x2C0, 0x294),
        (0x2C1, 0x295),
    ]:
        sup(u, T[src], SRC.get(src, ""))
    # Small reversed glottal stop: a lower case sized ʕ, then raised.
    sup(0x2E4, tf(T[0x295], 0.74, 0, 0, 0.68))

    # 8. Spacing marks, the textmarks accents at the lower case accent height.
    ACC = 545  # bottom of an accent over the x-height

    def accent(u, p, y0=ACC, w=None):
        p = p.move(y=y0 - p.box[1])
        mark(u, p, w, y=(p.box[1] + p.box[3]) / 2)

    accent(0x2C6, pen("M-116 5 L-3 123 L116 7", 64))
    accent(0x2C7, pen("M-119 106 L-6 -5 L126 112", 64))
    accent(0x2C9, pen("M-121 71 Q-4 64 128 78", 65), 580)
    accent(0x2CA, pen("M-66 -5 L81 119", 68))
    accent(0x2CB, pen("M-65 108 L71 -10", 68))
    accent(0x2D8, pen("M-112 113 C-100 -23 92 -21 123 119", 61))
    accent(0x2D9, dab(0, 45, 57), 570)
    accent(
        0x2DA,
        merge(
            pen(
                "M0 75 C-43 75 -78 42 -78 0 C-78 -42 -43 -75 0 -75 C43 -75 78 -42 78 0 C78 42 43 75 0 75 Z",
                53,
            )
        ),
    )
    accent(0x2DC, pen("M-143 22 C-65 164 64 -19 142 86", 62))
    accent(0x2DD, merge(pen("M-62 4 L4 139", 62), pen("M63 4 L129 139", 62)))
    accent(0x2DF, pen("M-82 -82 L82 82 M-82 82 L82 -82", 60), 540)
    low = -60  # top of a mark below the baseline
    for u, p in [
        (0x2CE, pen("M-65 108 L71 -10", 68)),
        (0x2CF, pen("M-66 -5 L81 119", 68)),
        (0x2CD, pen("M-121 71 Q-4 64 128 78", 65)),
        (0x2F7, pen("M-143 22 C-65 164 64 -19 142 86", 62)),
        (0x2EC, pen("M-112 106 L-4 -16 L112 108", 64)),
    ]:
        accent(u, p, low - p.height)
    accent(0x2DB, pen("M51 0 C-51 -63 -51 -204 106 -145", 66), -205)
    stem = pen("M0 0 Q-6 120 2 250", 70)
    mark(0x2C8, stem, y=600, side=92)
    mark(0x2CC, stem, y=-82, side=92)
    mark(0x2ED, pen("M-122 0 Q0 -6 124 2 M-122 150 Q0 144 124 152", 64), y=622)
    quote = pen("M65 720 Q74 621 14 574", 77)
    mark(0x2BC, quote, 244, y=640)
    mark(0x2BB, pen("M54 711 Q-7 653 13 570", 77), 244, y=640)
    mark(0x2BD, quote.xf(a=-1), 244, y=640)
    prime = pen("M-25 16 C8 80 37 168 39 252", 83, 0.095)
    mark(0x2B9, prime, 296, y=560)
    mark(0x2BA, prime + prime.move(158), 456, y=560)
    half = pen("M0 106 C78 104 112 52 112 0 C112 -52 78 -104 0 -106", 66)
    mark(0x2BE, half, y=600, side=40)
    mark(0x2BF, half.xf(a=-1), y=600, side=40)
    mark(0x2D2, half, y=225, side=56)
    mark(0x2D3, half.xf(a=-1), y=225, side=56)
    # Arrowheads are narrower and deeper than the circumflex and caron.
    for u, ang in [(0x2C2, 0), (0x2C3, 180), (0x2C4, -90), (0x2C5, 90)]:
        mark(u, pen("M92 116 L-92 0 L92 -116", 66).rotate(ang), y=600, side=42)
    tri = solid(pen("M-64 46 L64 46 L0 -58 Z", 62))
    mark(0x2D0, tri.move(y=380) + tri.xf(d=-1).move(y=60), y=232)
    mark(0x2D1, tri, y=392)  # the upper triangle of ː
    mark(0x2D6, pen("M-98 0 L98 0 M0 -98 L0 98", 66), y=258)
    mark(0x2D7, pen("M-98 0 L98 0", 66), y=258)
    mark(0x2DE, pen(hook, 72), y=330, side=20)

    # Up and down tacks; the script forms are broad and low as in STIX, so
    # that they keep their reading at 71% and 55%.
    tack = pen("M-112 0 Q0 -5 112 1 M0 -2 L-1 178", 68)
    mark(0x2D4, tack, y=258)
    mark(0x2D5, tack.xf(d=-1), y=258)
    for u, name in [(0x2D4, "tackup"), (0x2D5, "tackdown")]:
        n = b.n(chr(u))
        alts = []
        for k, (half_w, h, t) in enumerate([(310, 322, 88), (318, 330, 96)]):
            q = pen(f"M{-half_w} 0 Q0 -6 {half_w} 2 M0 -2 L-2 {h}", t)
            if u == 0x2D5:
                q = q.xf(d=-1)
            q = q.center(386 + 14 * k, 195 + 4 * k)
            alt = f"{name}.ssty" + ("2" if k else "")
            b.set(alt, q, 772 + 28 * k, SOURCE + " script tack")
            alts.append(alt)
        b.feats["ssty"][n] = alts

    # 9. Tone letters: a stem with a level tick, Chao's five heights.
    for k, u in enumerate(range(0x2E5, 0x2EA)):
        y = 668 - k * 160
        stem = "M300 4 L300 672"
        tick = f"M64 {y} L300 {y}"
        mark(u, pen(stem + " " + tick, 70), 414, y=338)
