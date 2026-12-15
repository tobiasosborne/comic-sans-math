"""Round flexible marker. The centre lines are cubic drawings, in font coordinates.
Each edge is an adaptive Hermite approximation of the moving pen envelope.
"""

import cmath
import math
from functools import lru_cache

import pathops
from fontTools.svgLib.path import parse_path

from ink import Ink, oval


def xy(z):
    return z.real, z.imag


def cubic(z, t):
    a, b, c, d = z
    s = 1 - t
    return (
        s**3 * a + 3 * s * s * t * b + 3 * s * t * t * c + t**3 * d,
        3 * (s * s * (b - a) + 2 * s * t * (c - b) + t * t * (d - c)),
        6 * (s * (c - 2 * b + a) + t * (d - 2 * c + b)),
    )


def line(a, b):
    return a, (2 * a + b) / 3, (a + 2 * b) / 3, b


def runs(d, scale=1):
    src = Ink()
    parse_path(d, src)
    group = []

    def subdivide(group, closed):
        if not group:
            return

        def corner(a, b):
            return abs(cmath.phase((b[1] - b[0]) / (a[3] - a[2]))) > 0.042

        if closed:
            for i, g in enumerate(group):
                if corner(group[i - 1], g):
                    group = group[i:] + group[:i]
                    closed = False
                    break
        segs = []
        for g in group:
            if segs and corner(segs[-1], g):
                yield segs, False
                segs = []
            segs.append(g)
        if segs:
            yield segs, closed

    for op, pts in src.value:
        pts = [complex(*p) * scale for p in pts]
        if op == "moveTo":
            here = start = pts[0]
        elif op == "lineTo":
            if here != pts[0]:
                group.append(line(here, pts[0]))
            here = pts[0]
        elif op == "curveTo":
            u, v, t = pts
            if here == u:
                u = here + (v - here) * 0.01
            if t == v:
                v = t + (u - t) * 0.01
            group.append((here, u, v, t))
            here = t
        elif op == "qCurveTo":
            b, t = pts
            group.append((here, (here + 2 * b) / 3, (t + 2 * b) / 3, t))
            here = t
        else:
            if op == "closePath" and here != start:
                group.append(line(here, start))
            yield from subdivide(group, here == start or op == "closePath")
            group = []
    yield from subdivide(group, here == start)


def outline(segs, loop, width, pressure, contrast=0, shade=0):
    L = [sum(abs(b - a) for a, b in zip(z, z[1:])) for z in segs]
    total = sum(L)
    phase = segs[0][0].real * 0.0017 + segs[0][0].imag * 0.0031

    def edge(z, sign, off, scale):
        def at(t):
            p, v, a = cubic(z, t)
            m = max(abs(v), 1e-8)
            unit = v / m
            w = (a / unit).imag / m
            n = 1j * unit
            bend = -unit * w
            # A broad felt nib flattens slightly on horizontal strokes.
            u = (off + t * scale) / total * math.tau
            q = u + phase
            r = width * 0.5 * (1 + 0.036 * (unit.imag**2 - 0.5) + pressure * math.sin(q))
            dr = (
                width
                * 0.5
                * (
                    0.072 * unit.imag * n.imag * w
                    + pressure * math.cos(q) * scale / total * math.tau
                )
            )
            if contrast:
                # A flexible nib opens on the downstroke and relaxes on the
                # return. Differentiate the width too so neither edge kinks.
                r -= width * 0.5 * contrast * unit.imag
                dr -= width * 0.5 * contrast * n.imag * w
            if shade and unit.imag < 0:
                # A pointed pen makes a fine hairline through the turn.
                # Quadratic loading keeps the radius and slope continuous.
                r += 0.5 * shade * unit.imag**2
                dr += shade * unit.imag * n.imag * w
            return p + sign * r * n, v + sign * (dr * n + r * bend)

        def rec(l, r, p, v, q, w, depth=0):
            s = (r - l) / 3
            fit = p, p + v * s, q - w * s, q
            if depth < 8 and any(
                abs(cubic(fit, t)[0] - at(l + t * (r - l))[0]) > 0.32 for t in (0.23, 0.5, 0.77)
            ):
                mid = (l + r) / 2
                b, d = at(mid)
                yield from rec(l, mid, p, v, b, d, depth + 1)
                yield from rec(mid, r, b, d, q, w, depth + 1)
            else:
                yield fit

        yield from rec(0.0, 1.0, *at(0.0), *at(1.0))

    sides = []
    for sign in (-1, 1):
        off = 0
        pieces = []
        for z, length in zip(segs, L):
            pieces.extend(edge(z, sign, off, length))
            off += length
        sides.append(pieces)

    def join(group):
        # Share the tangent at a centre-line knot after quantisation of the source.
        rows = [list(r) for r in group]
        for j in range(len(rows)):
            a = rows[j - 1]
            b = rows[j]
            m = (a[3] + b[0]) / 2
            a[2] += m - a[3]
            b[1] += m - b[0]
            a[3] = b[0] = m
        p = Ink()
        p.moveTo(xy(rows[0][0]))
        for _, u, v, t in rows:
            p.curveTo(xy(u), xy(v), xy(t))
        p.closePath()
        return p

    if loop:
        pieces = sorted((join(side) for side in sides), key=lambda p: -abs(p.area()))
        return pieces[0].orient() + pieces[1].orient().reverse()

    def cap(p, q):
        z = (p + q) / 2
        r = p - z
        k = 0.5522847498
        m = z + 1j * r
        return [(p, p + k * 1j * r, m + k * r, m), (m, m - k * r, q + k * 1j * r, q)]

    a, b = sides
    return join(
        a + cap(a[-1][-1], b[-1][-1]) + [row[::-1] for row in b[::-1]] + cap(b[0][0], a[0][0])
    ).orient()


def merge(*paths):
    p = pathops.Path()
    for shape in paths:
        shape.replay(p.getPen())
    p.simplify(fix_winding=True, clockwise=False)
    new = Ink()
    p.draw(new)
    return sum((c for c in new.parts() if abs(c.area()) > 10), Ink())


@lru_cache(maxsize=4000)
def pen(d, w=92, pressure=0.035, *, scale=1, contrast=0, shade=0):
    """Scale the centre line before applying the nib so small signs retain their weight."""
    shape = merge(
        *(outline(segs, loop, w, pressure, contrast, shade) for segs, loop in runs(d, scale))
    )
    if contrast or shade:
        # At tight hairpin turns an offset can fold back on itself. Discard
        # only pinholes far smaller than the narrowest intended loop.
        return sum((c for c in shape.parts() if abs(c.area()) > 205), Ink())
    return shape


def hollow(p, cut):
    a = pathops.Path()
    p.replay(a.getPen())
    b = pathops.Path()
    cut.replay(b.getPen())
    out = Ink()
    pathops.op(a, b, pathops.PathOp.DIFFERENCE, clockwise=False).draw(out)
    return sum((c for c in out.parts() if abs(c.area()) > 10), Ink())


def dab(x, y, r):
    return oval(0, 0, r, r * 0.957).xf(c=0.083, x=x, y=y)


def ruled(x1, x2, y, w):
    return pen(f"M{x1} {y} H{x2}", w, 0)


def grid(p):
    """Output-grid pass. Knock out subpixel return loops created at cusps.
    Snap before extremum splitting, so a rounded tangent cannot turn back."""
    from fontTools.misc.roundTools import otRound

    from ink import with_extrema

    def compact(shape):
        result = Ink()
        for part in shape.parts():
            here = None
            for op, pts in part.value:
                pts = tuple((otRound(x), otRound(y)) for x, y in pts)
                if op == "moveTo":
                    here = pts[0]
                elif op == "closePath":
                    result.closePath()
                    continue
                elif all(math.dist(here, point) < 3.25 for point in pts):
                    continue
                here = pts[-1]
                result.value.append((op, pts))
        return result

    return compact(with_extrema(compact(p)))
