// Press marks for the invented imprint Marker-Verlag. Each emblem-x(u) is u tall.
// They are built from the font's chess knight and Typst drawing primitives.

#let cover-yellow = rgb("f9c60d")
#let bow = ("e4322b", "f28a1c", "ffe03a", "2e9e4f", "2a6fdb", "7a3fb8").map(rgb)
#let gold = rgb("f2b705")

// ---------------------------------------------------------------- helpers
// All geometry is in fractions of u; `pt2(u, p)` turns a float pair into lengths.
#let L(u, p) = (p.at(0) * u, p.at(1) * u)
#let path(u, pts, stroke: none, fill: none, closed: false) = place(top + left, curve(
  stroke: stroke, fill: fill,
  curve.move(L(u, pts.first())),
  ..pts.slice(1).map(p => curve.line(L(u, p))),
  ..if closed { (curve.close(),) } else { () },
))
// Points on a circular arc; angles counterclockwise from east, y grows downward.
#let arc(c, r, a0, a1, n: 64) = range(n + 1).map(i => {
  let a = a0 + (a1 - a0) * i / n
  (c.at(0) + r * calc.cos(a), c.at(1) - r * calc.sin(a))
})
#let earc(c, rx, ry, a0, a1, n: 64) = range(n + 1).map(i => {
  let a = a0 + (a1 - a0) * i / n
  (c.at(0) + rx * calc.cos(a), c.at(1) - ry * calc.sin(a))
})
#let bez(p0, p1, p2, p3, n: 24) = range(n + 1).map(i => {
  let t = i / n
  let s = 1 - t
  range(2).map(k => s * s * s * p0.at(k) + 3 * s * s * t * p1.at(k) + 3 * s * t * t * p2.at(k) + t * t * t * p3.at(k))
})
// Keep the part of a polygon with a x + b y <= c.
#let cut(poly, a, b, c) = {
  let out = ()
  let n = poly.len()
  for i in range(n) {
    let p = poly.at(i)
    let q = poly.at(calc.rem(i + 1, n))
    let fp = a * p.at(0) + b * p.at(1) - c
    let fq = a * q.at(0) + b * q.at(1) - c
    if fp <= 0 { out.push(p) }
    if (fp < 0 and fq > 0) or (fp > 0 and fq < 0) {
      let t = fp / (fp - fq)
      out.push((p.at(0) + t * (q.at(0) - p.at(0)), p.at(1) + t * (q.at(1) - p.at(1))))
    }
  }
  out
}
#let ink(u, k) = (thickness: k * u, cap: "round", join: "round", paint: black)

// The knight: (x, y) is the top left of its ink, s its font size, all in u.
// Its ink is KW s wide and KH s tall; it faces left.
#let KW = 1193 / 2000
#let KH = 1489 / 2000
#let KL = 141 / 2000
#let knight(u, x, y, s, glyph: "♞", fill: black, holes: none) = {
  // Fill the eye and the collar slot of the solid knight, which are cut through.
  if holes != none {
    for (x0, y0, x1, y1) in ((.34, .29, .485, .35), (.17, .775, .93, .83)) {
      place(top + left, dx: (x + x0 * KW * s) * u, dy: (y + y0 * KH * s) * u,
        rect(width: (x1 - x0) * KW * s * u, height: (y1 - y0) * KH * s * u, fill: holes, radius: .02 * s * u))
    }
  }
  place(top + left, dx: (x - KL * s) * u, dy: y * u,
    text(size: s * u, fill: fill, top-edge: "bounds", bottom-edge: "bounds", glyph))
}
// A knight with a coloured body inside the outline glyph.
#let pale-knight(u, x, y, s, body: white) = {
  knight(u, x, y, s, fill: body)
  knight(u, x, y, s, glyph: "♘")
}
// A point on the knight, in fractions of its ink box.
#let kp(x, y, s, fx, fy) = (x + fx * KW * s, y + fy * KH * s)

// The horn: base centre b (buried in the brow), tip t, base width w.
// Draw it before the knight so the head covers its root.
#let horn(u, b, t, w, fill: white, th: .014, turns: 3, groove: black) = {
  let (dx, dy) = (t.at(0) - b.at(0), t.at(1) - b.at(1))
  let len = calc.sqrt(dx * dx + dy * dy)
  let (ex, ey) = (dx / len, dy / len)
  let (nx, ny) = (-ey, ex)
  let side(t, k) = {
    let half = w / 2 * (1 - t)
    (b.at(0) + ex * len * t + k * nx * half, b.at(1) + ey * len * t + k * ny * half)
  }
  let pts = range(13).map(i => side(i / 12, 1)) + range(13).rev().map(i => side(i / 12, -1))
  path(u, pts, fill: fill, stroke: ink(u, th), closed: true)
  for i in range(turns) {
    let t0 = .2 + i * .62 / turns
    path(u, (side(t0, 1), side(t0 + .1, -1)), stroke: (ink(u, th * .8) + (paint: groove)))
  }
}
// A horn from the knight's brow, at angle `lean` from the vertical, length `len` (in s).
#let unicorn-horn(u, x, y, s, lean: 32deg, len: .5, w: .13, fill: white, th: .014, turns: 3) = {
  let b = kp(x, y, s, .47, .17)
  let t = (b.at(0) - len * s * calc.sin(lean), b.at(1) - len * s * calc.cos(lean))
  horn(u, b, t, w * s, fill: fill, th: th, turns: turns)
}
// Concentric rainbow arcs between radii r0 (inner) and r1 (outer), red outside.
#let rainbow-arc(u, c, r0, r1, a0, a1, cols: bow, cap: "butt") = {
  let k = (r1 - r0) / cols.len()
  for (i, col) in cols.enumerate() {
    let r = r1 - k * (i + .5)
    path(u, arc(c, r, a0, a1), stroke: (paint: col, thickness: k * u * 1.04, cap: cap))
  }
}

// ---------------------------------------------------------------- A: oval medallion
// Alternative zero, cleaned up: a double-ringed oval, a rainbow over a black unicorn, 1994.
#let emblem-a(u) = box(width: .8 * u, height: u, {
  let (cx, cy) = (.4, .5)
  path(u, earc((cx, cy), .385, .485, 0deg, 360deg), fill: white, stroke: ink(u, .03), closed: true)
  path(u, earc((cx, cy), .33, .43, 0deg, 360deg), stroke: ink(u, .012), closed: true)
  // Rainbow standing on the ground line.
  let g = .62
  rainbow-arc(u, (cx, g), .17, .305, 0deg, 180deg)
  path(u, ((cx - .3, g), (cx + .3, g)), stroke: ink(u, .014))
  let s = .4
  let (x, y) = (cx - .4 * KW * s, g - KH * s + .01)
  unicorn-horn(u, x, y, s, fill: gold)
  knight(u, x, y, s, holes: white)
  place(top + left, dx: 0pt, dy: (g + .06) * u, box(width: .8 * u,
    align(center, text(size: .1 * u, top-edge: "bounds", bottom-edge: "bounds")[𝟏𝟗𝟗𝟒])))
})

// ---------------------------------------------------------------- B: shield
// A heraldic shield, bendy of the six colours (one rainbow, laid on the bend), charged with a white unicorn.
#let emblem-b(u) = box(width: .8 * u, height: u, {
  let (w, h) = (.76, .96)
  let (x0, y0) = (.02, .02)
  let shield = ((x0, y0), (x0 + w, y0)) + bez((x0 + w, y0), (x0 + w, y0 + .55 * h), (x0 + .8 * w, y0 + .85 * h), (x0 + w / 2, y0 + h)) + bez((x0 + w / 2, y0 + h), (x0 + .2 * w, y0 + .85 * h), (x0, y0 + .55 * h), (x0, y0)).slice(1)
  // Bands of constant x - y run from upper left to lower right; red takes the upper right corner.
  let vals = shield.map(p => p.at(0) - p.at(1))
  let (lo, hi) = (calc.min(..vals) + .05, calc.max(..vals) - .1)
  let n = bow.len()
  for (i, col) in bow.enumerate() {
    let a = if i == n - 1 { -9.0 } else { hi - (hi - lo) * (i + 1) / n }
    let b = if i == 0 { 9.0 } else { hi - (hi - lo) * i / n }
    let band = cut(cut(shield, -1, 1, -a), 1, -1, b)
    if band.len() > 2 { path(u, band, fill: col, stroke: (paint: col, thickness: .002 * u)) }
  }
  path(u, shield, stroke: ink(u, .03), closed: true)
  let s = .56
  let (x, y) = (.41 - .45 * KW * s, .55 - KH * s / 2)
  unicorn-horn(u, x, y, s, fill: white)
  pale-knight(u, x, y, s)
})

// ---------------------------------------------------------------- C: no frame
// A black unicorn with a rainbow mane, saying the smiling infinity.
#let emblem-c(u) = box(width: 1.18 * u, height: u, {
  let s = .9
  let (x, y) = (.44, 1 - KH * s)
  // Mane: coloured copies shifted back, clipped to the neck above the collar.
  let d = .026
  for (i, col) in bow.enumerate().rev() {
    let k = i + 1
    place(top + left, dx: (x + .55 * KW * s) * u, dy: (y - .03) * u, box(width: .6 * u, height: (.74 * KH * s + .03) * u, clip: true,
      knight(u, -.55 * KW * s + k * d, .03 - k * d * .25, s, fill: col)))
  }
  unicorn-horn(u, x, y, s, lean: 24deg, len: .44, fill: white)
  knight(u, x, y, s, holes: white)
  // Speech balloon, its tail at the muzzle.
  let (bx, by) = (.2, .27)
  let tail = ((bx + .05, by + .11), (bx + .21, by + .33), (bx + .14, by + .07))
  path(u, tail, fill: white, stroke: ink(u, .02), closed: true)
  path(u, earc((bx, by), .19, .14, 0deg, 360deg), fill: white, stroke: ink(u, .02), closed: true)
  path(u, tail, fill: white, closed: true)
  place(top + left, dx: (bx - .16) * u, dy: (by - .1) * u, box(width: .32 * u, height: .2 * u,
    align(center + horizon, text(size: .22 * u, stylistic-set: 4, top-edge: "bounds", bottom-edge: "bounds")[∞])))
})

// ---------------------------------------------------------------- D: rainbow wreath
// Two tapering rainbow sprays in place of laurel, tied with a heart; the horn rises through the gap.
#let emblem-d(u) = box(width: u, height: u, {
  let c = (.5, .5)
  let R = .38
  let spray(dir) = {
    // dir = 1 for the right branch, -1 for the left; from the bottom (270deg) up to the tip.
    let n = 48
    let reach = 132deg
    let width(t) = .15 * (1 - .8 * t * t)
    let edge(t, f) = {
      let r = R + width(t) * (f - .5)
      let a = 270deg + dir * reach * t
      (c.at(0) + r * calc.cos(a), c.at(1) - r * calc.sin(a))
    }
    let m = bow.len()
    for (i, col) in bow.enumerate() {
      let (fo, fi) = (1 - i / m, 1 - (i + 1) / m)
      let pts = range(n + 1).map(j => edge(j / n, fo)) + range(n + 1).rev().map(j => edge(j / n, fi))
      path(u, pts, fill: col, stroke: (paint: col, thickness: .002 * u))
    }
    let outline = range(n + 1).map(j => edge(j / n, 1)) + range(n + 1).rev().map(j => edge(j / n, 0))
    path(u, outline, stroke: ink(u, .014), closed: true)
  }
  spray(1)
  spray(-1)
  // Heart tying the branches.
  let hs = .22
  let (hx, hy) = (c.at(0) - hs * 1464 / 2000 / 2 - hs * 140 / 2000, c.at(1) + R - .09)
  place(top + left, dx: hx * u, dy: hy * u, text(size: hs * u, fill: bow.at(0), top-edge: "bounds", bottom-edge: "bounds")[♥])
  place(top + left, dx: hx * u, dy: hy * u, text(size: hs * u, top-edge: "bounds", bottom-edge: "bounds")[♡])
  let s = .6
  let (x, y) = (c.at(0) - .42 * KW * s, c.at(1) + .26 - KH * s)
  unicorn-horn(u, x, y, s, lean: 28deg, len: .55, fill: white)
  knight(u, x, y, s, holes: white)
})

// ---------------------------------------------------------------- E: marker roundel
// A roundel; the unicorn's horn is a felt-tip marker that has just drawn the rainbow.
#let emblem-e(u) = box(width: u, height: u, {
  place(top + left, box(width: u, height: u, radius: 50%, clip: true, fill: white, {
    let s = .66
    let (x, y) = (.37, .865 - KH * s)
    let b = kp(x, y, s, .47, .17)
    let lean = 42deg
    let (ex, ey) = (-calc.sin(lean), -calc.cos(lean))
    let (nx, ny) = (-ey, ex)
    let at(t, k) = (b.at(0) + ex * t + nx * k, b.at(1) + ey * t + ny * k)
    // The rainbow ribbon leaves the nib and runs out through the right of the ring.
    let nib = at(.35, 0)
    let rc = (.66, .62)
    let (dxn, dyn) = (nib.at(0) - rc.at(0), rc.at(1) - nib.at(1))
    let r = calc.sqrt(dxn * dxn + dyn * dyn)
    let a0 = calc.atan2(dxn, dyn)
    rainbow-arc(u, rc, r - .055, r + .055, a0, -30deg)
    // Marker: barrel, a red band, the shoulder and a black felt nib.
    let bw = .05
    let th = .013
    path(u, (at(0, bw), at(.22, bw), at(.22, -bw), at(0, -bw)), fill: white, stroke: ink(u, th), closed: true)
    path(u, (at(.16, bw), at(.22, bw), at(.22, -bw), at(.16, -bw)), fill: bow.at(0), stroke: ink(u, th), closed: true)
    path(u, (at(.22, bw), at(.3, bw * .5), at(.3, -bw * .5), at(.22, -bw)), fill: white, stroke: ink(u, th), closed: true)
    path(u, (at(.3, bw * .4), at(.35, bw * .25), at(.35, -bw * .25), at(.3, -bw * .4)), fill: black, stroke: ink(u, th), closed: true)
    knight(u, x, y, s, holes: white)
  }))
  path(u, arc((.5, .5), .485, 0deg, 360deg), stroke: ink(u, .03), closed: true)
})

// ---------------------------------------------------------------- F: one colour
// A single-ink device: a cartouche with cut corners, a line rainbow between two clouds, an outline unicorn.
#let emblem-f(u) = box(width: .78 * u, height: u, {
  let (x0, y0, x1, y1) = (.015, .015, .765, .985)
  let r = .09
  let frame = ((x0 + r, y0), (x1 - r, y0)) + arc((x1, y0), r, 180deg, 270deg) + ((x1, y1 - r),) + arc((x1, y1), r, 90deg, 180deg) + ((x0 + r, y1),) + arc((x0, y1), r, 0deg, 90deg) + ((x0, y0 + r),) + arc((x0, y0), r, 270deg, 360deg)
  path(u, frame, stroke: ink(u, .03), closed: true)
  place(top + left, dx: (x0 + .05) * u, dy: (y0 + .05) * u, rect(width: (x1 - x0 - .1) * u, height: (y1 - y0 - .1) * u, radius: .04 * u, stroke: ink(u, .01)))
  let cx = (x0 + x1) / 2
  let g = .47
  for i in range(5) {
    path(u, arc((cx, g), .3 - i * .03, 0deg, 180deg), stroke: ink(u, .012))
  }
  let cs = .19
  for dxc in (-.24, .24) {
    place(top + left, dx: (cx + dxc - cs * 946 / 2000) * u, dy: (g - .06) * u, text(size: cs * u, top-edge: "bounds", bottom-edge: "bounds")[☁])
  }
  let s = .4
  let (x, y) = (cx - .42 * KW * s, .79 - KH * s)
  unicorn-horn(u, x, y, s, lean: 30deg, len: .48, fill: none)
  knight(u, x, y, s, glyph: "♘")
  place(top + left, dx: x0 * u, dy: .83 * u, box(width: (x1 - x0) * u, align(center, text(size: .1 * u, top-edge: "bounds", bottom-edge: "bounds")[𝟏𝟗𝟗𝟒])))
})

