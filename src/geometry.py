"""Tiling line work and geometric shapes. The joins of box rules are exact."""

from unicodedata import name

import strokes
from fences import crop
from ink import AXIS, Ink, poly, rect, repeat
from marker import dab, hollow, merge, pen
from operators import circle


def boxes(b):
    # Match the pitch and height of the existing shaded blocks.
    x, y = 468, 585

    def cell(ch, p):
        b.set(ch, p.move(x, AXIS), 2 * x, "Marker / box drawing")

    for ch, spans in zip(
        "▀▄█▌▐", [(-x, 0, x, y), (-x, -y, x, 0), (-x, -y, x, y), (-x, -y, 0, y), (0, -y, x, y)]
    ):
        cell(ch, rect(*spans))
    for ch, vertical, n in [("┆", True, 3), ("┈", False, 4), ("┊", True, 4)]:
        half = y if vertical else x
        step = 2 * half / n
        q = repeat(rect(-half + 31, -33, -half + step - 31, 33), n, step)
        cell(ch, q.rotate(90) if vertical else q)
    slant = poly((-x, -y), (-x + 43, -y), (x, y - 54), (x, y), (x - 43, y), (-x, -y + 54))
    cell("╱", slant)
    cell("╲", slant.xf(a=-1))
    for ch in "─│┌┐└┘├┤┬┴┼═║╒╓╔╕╖╗╘╙╚╛╜╝╞╟╠╡╢╣╤╥╦╧╨╩╪╫╬":
        desc = (
            name(ch)
            .removeprefix("BOX DRAWINGS ")
            .replace("HORIZONTAL", "LEFT RIGHT")
            .replace("VERTICAL", "DOWN UP")
        )
        dirs = {}
        for arm in desc.split(" AND "):
            for d in arm.split():
                if d in ("LEFT", "RIGHT", "UP", "DOWN"):
                    dirs[d] = "DOUBLE" in arm or desc.startswith("DOUBLE")
        l, r, d, u = (k in dirs for k in ("LEFT", "RIGHT", "DOWN", "UP"))

        def block(t):
            p = []
            if l or r:
                p.append(rect(-x if l else -t, -t, x if r else t, t))
            if d or u:
                p.append(rect(-t, -y if d else -t, t, y if u else t))
            return merge(*p)

        if all(dirs.values()):
            q = hollow(block(110), block(47))
        elif any(dirs.values()):
            # Stop the single rail at the nearest edge of a through double rail.
            hd = dirs.get("LEFT", dirs.get("RIGHT", False))
            a, z = (110, 33) if hd else (33, 110)
            h = rect(-x if l else -z, -a, x if r else z, a)
            v = rect(-z, -y if d else -a, z, y if u else a)
            if hd:
                h = hollow(h, rect(-x, -47, x, 47))
                if l and r and d != u:
                    v = crop(v, -x, 47 if u else -y, x, y if u else -47)
            else:
                v = hollow(v, rect(-47, -y, 47, y))
                if d and u and l != r:
                    h = crop(h, 47 if r else -x, -y, x if r else -47, y)
            q = merge(h, v)
        else:
            q = block(33)
        cell(ch, q)


def install(b):
    boxes(b)

    def put(ch, p, w=None):
        w = w or round(p.width + 136)
        b.set(ch, p.center(w / 2, AXIS), w, "Marker / geometry")

    def solid(p):
        return max(p.parts(), key=lambda z: abs(z.area())).orient()

    def clip(p, mask):
        return hollow(p, hollow(p, mask))

    def pair(chars, p):
        put(chars[0], p)
        put(chars[1], solid(p))

    square = b["□"].outline.center(0, 0).fit(746, 746)
    disk = circle(337, 338, 68)
    block, full = solid(square), solid(disk)
    put(
        "▢",
        pen(
            "M-352 129 Q-355 342 -135 348 H145 Q354 348 353 126 V-140 Q350 -342 142 -345 H-135 Q-347 -344 -352 -115 Z",
            66,
        ),
    )
    put("▣", square + block.fit(372, 372))
    h = repeat(rect(-380, -21, 380, 21), 3, dy=162).center(0, 0)
    diag = repeat(rect(-570, -21, 570, 21), 7, dy=145).center(0, 0).rotate(-45)
    for chars, p in [("▤▥▦", h), ("▧▨▩", diag)]:
        q = p.rotate(90)
        for ch, fill in zip(chars, (p, q, merge(p, q))):
            put(ch, merge(square, clip(block, fill)))
    frame = pen("M-374 168 L365 174 L371 -159 L-366 -168 Z", 66)
    pair("▭▬", frame)
    pair("▯▮", frame.rotate(90))
    pair("▱▰", frame.xf(c=0.28))
    pointer = pen("M-347 239 L350 3 L-346 -229 Z", 62)
    pair("▻►", pointer)
    pair("◅◄", pointer.xf(a=-1))
    diamond = pen(strokes.DIAMOND, 64)
    pair("◇◆", diamond)
    put("◈", diamond + solid(diamond).fit(401, 404))
    put("◉", disk + dab(0, 0, 208))
    put("◌", sum((dab(0, 310, 36).rotate(i * 22.5) for i in range(16)), Ink()))
    put("◍", merge(disk, clip(full, repeat(rect(-22, -400, 22, 400), 5, 129).center(0, 0))))
    put("◎", disk + circle(196, 196, 59))
    for ch, angle in zip("◐◑◒◓", (0, 180, 90, -90)):
        put(ch, merge(disk, crop(full, -500, -500, 0, 500)).rotate(angle))
    put("◔", merge(disk, crop(full, 0, 0, 500, 500)))
    put("◕", merge(disk, hollow(full, rect(-500, 0, 0, 500))))
    put("◖", crop(full, -500, -500, 0, 500))
    put("◗", crop(full, 0, -500, 500, 500))
    put("◘", hollow(block, dab(0, 0, 171)))
    inverse = hollow(block, circle(269, 270, 57))
    put("◙", inverse)
    put("◚", crop(inverse, -500, 0, 500, 500))
    put("◛", crop(inverse, -500, -500, 500, 0))
    arc = pen("M-302 -147 C-302 131 -113 337 188 343", 68)
    for i, ch in enumerate("◜◝◞◟"):
        put(ch, arc.rotate(-90 * i))
    upper = pen("M-332 -18 C-310 436 310 441 332 -18", 68)
    put("◠", upper)
    put("◡", upper.rotate(180))
    corner = pen("M-328 316 L332 319 L-327 -317 Z", 66)
    for i, ch in enumerate("◸◹◿◺"):
        p = corner.rotate(-90 * i)
        put(ch, p)
        put("◤◥◢◣"[i], solid(p))
    put("◦", circle(111, 111, 59))
    for i in range(2):
        put("◧◨"[i], merge(square, crop(block, -500, -500, 0, 500)).rotate(i * 180))
        put(
            "◩◪"[i],
            merge(square, clip(block, poly((-500, 500), (500, 500), (-500, -500)))).rotate(i * 180),
        )
    put("◫", merge(square, pen("M-3 -343 L3 343", 58)))
    tri = b["△"].outline.center(0, 0).fit(844, 775)
    put("◬", tri + dab(0, -91, 89))
    for i, ch in enumerate("◭◮"):
        put(ch, merge(tri, crop(solid(tri), -500, -500, 0, 500)).xf(a=1 - 2 * i))
    put("◯", circle(460, 461, 69))
    elbow = pen("M-347 0 L0 4 L3 340", 54)
    for chars, outline in [("◰◱◲◳", square), ("◴◵◶◷", disk)]:
        for i, ch in enumerate(chars):
            put(ch, merge(outline, elbow.rotate(90 * i)))
    pair("◻◼", square.fit(613, 613))
    pair("◽◾", square.fit(492, 492))
