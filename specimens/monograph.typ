// A graduate monograph layout set entirely in Comic Sans Math.
// The font has one upright text style, so italic and bold text borrow the
// mathematical italic and bold alphabets.

#let face = "Comic Sans Math"
#let cover-yellow = rgb("f9c60d")
#let series-lines = ("Graduate Lectures", "in Mathematics")
#let series = series-lines.join(" ")

#let shift(s, up, lo, dg: none) = s.clusters().map(c => {
  let u = c.to-unicode()
  if c == "h" and lo == 0x1D44E { "\u{210E}" }
  else if u >= 65 and u <= 90 { str.from-unicode(up + u - 65) }
  else if u >= 97 and u <= 122 { str.from-unicode(lo + u - 97) }
  else if dg != none and u >= 48 and u <= 57 { str.from-unicode(dg + u - 48) }
  else { c }
}).join()
#let in-math = state("in-math", false)
#let slant(body) = {
  show regex("[A-Za-z]+"): w => context {
    if in-math.get() { w } else { shift(w.text, 0x1D434, 0x1D44E) }
  }
  set text(spacing: 122%)
  body
}
#let heavy(body) = {
  show regex("[A-Za-z0-9]+"): w => context {
    if in-math.get() { w } else { shift(w.text, 0x1D400, 0x1D41A, dg: 0x1D7CE) }
  }
  body
}
#let roman(n) = numbering("I", n)
// Stylistic set 4: a heart on i and j and a pair of faces in the infinity sign.
#let happy(body) = text(stylistic-set: 4, body)

// Index entries and bibliography keys.
#let ix(key) = [#metadata(key)<ix>]
#let dfn(s, key: none) = [#ix(if key == none { s } else { key })#slant(s)]
#let sources = state("sources", ())
#let cit(key, at: none) = context {
  let n = sources.final().position(k => k == key)
  [[#(if n == none { "?" } else { str(n + 1) })#if at != none [, #at]]]
}

// Numbered statements. Numbers run as section.item within a chapter.
#let item-counter = counter("item")
#let statement(kind, body, name: none, lab: none, italic: true) = block(above: 1.05em, below: 1.05em, {
  item-counter.step()
  context {
    let s = counter(heading).get()
    let k = item-counter.get().first()
    heavy[#kind #s.at(1, default: 0).#k]
    if name != none [ (#heavy(name))]
    heavy[.]
  }
  if lab != none [#metadata(kind)#label(lab)]
  h(.45em)
  if italic { slant(body) } else { body }
})
#let theorem = statement.with("Theorem")
#let lemma = statement.with("Lemma")
#let proposition = statement.with("Proposition")
#let corollary = statement.with("Corollary")
#let definition = statement.with("Definition", italic: false)
#let example = statement.with("Example", italic: false)
#let remark = statement.with("Remark", italic: false)
#let rf(lab) = context {
  let m = query(label(lab)).first()
  let loc = m.location()
  let h = counter(heading).at(loc)
  let k = item-counter.at(loc).first()
  let pre = if h.first() != counter(heading).get().first() { roman(h.first()) + "." } else { "" }
  [#m.value~#pre#h.at(1).#k]
}
#let proof(body, of: none, qed: true) = block(above: 1.05em, below: 1.05em, {
  slant[Proof#if of != none [ of #of].]
  h(.45em)
  body
  if qed { h(1fr); sym.wj; sym.space.nobreak; box($square$) }
})
#let numbered(lab, eq) = [#math.equation(block: true, numbering: "(1)", eq.body)#label(lab)]
#let exercises(body) = {
  v(1.6em, weak: true)
  block(below: .9em, sticky: true, text(size: 11pt, heavy[Exercises]))
  set text(size: 8.6pt)
  set par(leading: .58em, spacing: .7em)
  set enum(numbering: n => heavy(str(n) + "."), spacing: .75em, indent: 0pt, body-indent: .6em)
  body
}

// Commutative diagrams are grids of formulas joined by the font's own arrows.
#let to(t: none, b: none, len: 2.1em, s: sym.arrow.r) = math.attach(math.limits(math.stretch(s, size: len)), t: t, b: b)
// Inside a diagram the label hangs outside the cell, so the shaft stays on the axis.
#let over(t: none, b: none, len: 2.1em, s: sym.arrow.r) = box({
  $stretch(#s, size: #len)$
  if t != none { place(bottom + center, dy: -100% + .12em, text(size: .78em, t)) }
  if b != none { place(top + center, dy: 100% - .12em, text(size: .78em, b)) }
})
#let from = to.with(s: sym.arrow.l)
#let down(l: none, r: none, len: 1.75em, s: sym.arrow.b) = box({
  $stretch(#s, size: #len)$
  if r != none { place(left + horizon, dx: 100% + .25em, text(size: .78em, r)) }
  if l != none { place(right + horizon, dx: -100% - .25em, text(size: .78em, l)) }
})
#let up = down.with(s: sym.arrow.t)
#let same = down.with(s: sym.bar.v.double)
#let diagram(cols, ..cells, cg: .55em, rg: .85em) = align(center, block(
  breakable: false, above: 1.15em, below: 1.15em,
  grid(columns: cols, align: center + horizon, column-gutter: cg, row-gutter: rg, ..cells)))
#let figure-counter = counter("figure")
#let figure-caption(body) = align(center, block(width: 86%, above: 1em, below: 1.4em, {
  figure-counter.step()
  text(size: 8.6pt)[#context heavy[Figure #figure-counter.display().] #body]
}))

// One page of a spectral sequence: a lattice of terms with the differential
// drawn from each position, using the font's stretched arrow.
#let page-of(r, cols: 5, rows: 4, u: 2.05, caption: none) = box(
  width: (cols + .9) * u * 1em, height: (rows + .95) * u * 1em, {
  let at(p, q) = ((p + .9) * u, (rows - q - .45) * u)
  let rule = (thickness: .075em, cap: "round")
  place(top + left, dx: .5 * u * 1em, line(start: (0pt, .25 * u * 1em), end: (0pt, (rows + .1) * u * 1em), stroke: rule))
  place(top + left, dx: .5 * u * 1em, dy: (rows + .1) * u * 1em, line(length: (cols + .15) * u * 1em, stroke: rule))
  place(top + left, dx: (cols + .55) * u * 1em, dy: (rows + .2) * u * 1em, text(size: .8em, $p$))
  place(top + left, dx: .08 * u * 1em, dy: .02 * u * 1em, text(size: .8em, $q$))
  for p in range(cols) { for q in range(rows) {
    let (x, y) = at(p, q)
    place(top + left, dx: (x - .16) * 1em, dy: (y - .34) * 1em, $bullet$)
    let (p2, q2) = (p + r, q - r + 1)
    if p2 < cols and q2 >= 0 and q2 < rows {
      let (x2, y2) = at(p2, q2)
      let (dx, dy) = (x2 - x, y2 - y)
      let len = calc.sqrt(dx * dx + dy * dy) - .78
      let angle = calc.atan2(dx, dy)
      place(top + left, dx: ((x + x2) / 2 - len / 2) * 1em, dy: ((y + y2) / 2 - .33) * 1em,
        rotate(angle, origin: center + horizon, box(width: len * 1em, height: .66em,
          align(center + horizon, $stretch(->, size: #(len * 1em))$))))
    }
  }}
  if caption != none {
    place(bottom + center, dy: .15 * u * 1em, text(size: .8em, caption))
  }
})

#let chapter-end() = [#metadata(none)<chapter-end>]
#let chapter(title, numbered: true) = {
  chapter-end()
  pagebreak(to: "odd", weak: true)
  heading(level: 1, numbering: if numbered { "I" } else { none }, title)
}
#let section(title) = heading(level: 2, title)

#let book(body) = {
  set document(title: "Homological Algebra", author: "C. S. Marker")
  set text(font: face, size: 9.6pt, fallback: false, lang: "en", hyphenate: true)
  show math.equation: set text(font: face, fallback: false)
  show math.equation: it => in-math.update(true) + it + in-math.update(false)
  show math.equation.where(block: true): set block(above: .95em, below: .95em)
  show ref: it => {
    let el = it.element
    if el != none and el.func() == math.equation {
      link(el.location(), numbering("(1)", ..counter(math.equation).at(el.location())))
    } else { it }
  }
  set par(justify: true, leading: .6em, spacing: .6em, first-line-indent: 1.25em)
  set enum(numbering: "(a)", indent: .4em, body-indent: .5em, spacing: .7em)
  set list(indent: .4em, marker: [–])
  show emph: it => slant(it.body)
  show strong: it => heavy(it.body)
  set heading(numbering: (..n) => if n.pos().len() == 1 { roman(n.pos().first()) } else { "§" + str(n.pos().last()) + "." })
  show heading.where(level: 1): it => {
    item-counter.update(0)
    counter(math.equation).update(0)
    set par(first-line-indent: 0pt, justify: false)
    v(15mm)
    if it.numbering != none {
      block(below: 1.1em, text(size: 9.6pt, tracking: .12em, weight: "regular", [CHAPTER #counter(heading).display("I")]))
    }
    block(below: .75em, text(size: 21pt, weight: "regular", hyphenate: false, heavy(it.body)))
    line(length: 100%, stroke: (thickness: .9pt, cap: "round"))
    v(11mm)
  }
  show heading.where(level: 2): it => {
    item-counter.update(0)
    set par(first-line-indent: 0pt, justify: false)
    block(above: 1.9em, below: 1.05em, text(size: 12pt, weight: "regular", hyphenate: false, {
      if it.numbering != none { heavy(counter(heading).display(it.numbering)); h(.5em) }
      heavy(it.body)
    }))
  }
  set page(
    width: 155mm, height: 235mm,
    margin: (inside: 20mm, outside: 17mm, top: 24mm, bottom: 20mm),
    header-ascent: 5.5mm, footer-descent: 6mm,
    header: context {
      let p = here().page()
      let chapters = query(heading.where(level: 1))
      if chapters.any(h => h.location().page() == p) { return }
      let started = chapters.filter(h => h.location().page() <= p)
      if started.len() == 0 { return }
      let ch = started.last()
      // A chapter that has already ended leaves only a blank verso behind it.
      let ended = query(selector(<chapter-end>).after(ch.location()))
      if ended.any(m => m.location().page() < p) { return }
      let num = counter(page).display()
      set text(size: 8.6pt)
      let chapter-title = {
        if ch.numbering != none [#roman(counter(heading).at(ch.location()).first()). ]
        ch.body
      }
      if calc.even(p) {
        grid(columns: (3em, 1fr, 3em), align: (left, center, right), num, chapter-title, [])
      } else {
        let secs = query(heading.where(level: 2)).filter(h =>
          h.location().page() <= p and h.location().page() >= ch.location().page())
        let title = if secs.len() > 0 {
          let s = secs.last()
          [#numbering(s.numbering, ..counter(heading).at(s.location())) #s.body]
        } else { chapter-title }
        grid(columns: (3em, 1fr, 3em), align: (left, center, right), [], title, num)
      }
    },
    footer: context {
      let p = here().page()
      if query(heading.where(level: 1)).any(h => h.location().page() == p) {
        align(center, text(size: 8.6pt, counter(page).display()))
      }
    },
  )
  body
}

#let contents() = context {
  set par(first-line-indent: 0pt, justify: false)
  let row(body, page, indent: 0pt) = block(above: .62em, below: 0pt,
    grid(columns: (indent, 1fr, 2.4em), align: (left, left, right), [],
      [#body #box(width: 1fr, inset: (x: .4em), repeat(gap: .32em)[.])], page))
  for h in query(heading) {
    if h.level > 2 or h.body == [Contents] { continue }
    let loc = h.location()
    let page = numbering(loc.page-numbering(), ..counter(page).at(loc))
    if h.level == 1 {
      v(.8em)
      if h.numbering != none {
        block(below: .25em, text(size: 8.6pt, tracking: .1em, [CHAPTER #roman(counter(heading).at(loc).first())]))
      }
      row(heavy(h.body), page)
    } else {
      row([§#counter(heading).at(loc).last(). #h.body], page, indent: 1.25em)
    }
  }
}

#let index() = context {
  let entries = (:)
  for m in query(<ix>) {
    let loc = m.location()
    let page = numbering(loc.page-numbering(), ..counter(page).at(loc))
    let pages = entries.at(m.value, default: ())
    if page not in pages { pages.push(page) }
    entries.insert(m.value, pages)
  }
  set par(first-line-indent: 0pt, hanging-indent: 1.2em, justify: false, leading: .5em, spacing: .5em)
  set text(size: 8.6pt, hyphenate: false)
  columns(2, gutter: 7mm, {
    let last = ""
    for key in entries.keys().sorted(key: k => lower(k)) {
      let initial = upper(key.first())
      if initial != last and last != "" { v(.75em) }
      last = initial
      let parts = key.split("!")
      if parts.len() == 2 [#h(1.2em)#parts.at(1), ] else [#key, ]
      entries.at(key).join(", ")
      parbreak()
    }
  })
}

// Notation shared by the chapters.
#let Hom = math.op("Hom")
#let Ext = math.op("Ext")
#let Tor = math.op("Tor")
#let Tot = math.op("Tot")
#let coker = math.op("coker")
#let im = math.op("im")
#let gr = math.op("gr")
#let cone = math.op("cone")
#let Mod = math.bold("Mod")
#let Ab = math.bold("Ab")
#let Ch = math.bold("Ch")
#let Sh = math.bold("Sh")
#let ar(l) = to(t: l, len: 1.9em)
#let iso = sym.tilde.equiv
