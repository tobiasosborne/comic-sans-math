#import "monograph.typ": *
#import "emblems.typ": emblem-a, emblem-b, emblem-c, emblem-d, emblem-e, emblem-f
// The press mark on the cover, and its one-colour form inside the book.
#let press-mark = emblem-c
#let press-mark-plain = emblem-c
#show: book
#sources.update((
  "baer", "buchsbaum", "cartan-eilenberg", "freyd", "godement", "grothendieck",
  "hilton-stammbach", "hochschild-serre", "leray", "lyndon", "maclane", "massey",
  "mccleary", "mitchell", "serre", "weibel",
))

// Cover.
#page(margin: 0pt, fill: cover-yellow, header: none, footer: none)[
  #set par(first-line-indent: 0pt, justify: false, leading: .3em)
  #block(width: 100%, height: 30%, fill: white, inset: (left: 9mm, right: 7mm, top: 0mm, bottom: 0mm),
    align(horizon, layout(size => {
      // The longer line of the series title sets the size for both.
      let lines = series-lines.map(heavy)
      let probe = calc.max(..lines.map(l => measure(text(size: 10pt, l)).width))
      let fitted = 10pt * (size.width / probe)
      set text(size: fitted, fill: cover-yellow, hyphenate: false)
      set par(leading: .16em)
      // Drawn tall and narrow, as a condensed display face would be.
      scale(y: 150%, reflow: true, lines.join(linebreak()))
    })))
  #pad(left: 27.5%, right: 8mm, top: 11mm)[
    #text(size: 17pt, heavy[C. S. Marker])
    #v(4.5mm)
    #text(size: 23pt, heavy[Homological Algebra])
  ]
  #v(1fr)
  #pad(left: 27.5%, text(size: 12.5pt, box(fill: white, stroke: (thickness: 1.2pt, join: "round"),
    inset: (x: 6mm, top: 5mm, bottom: 4.5mm), page-of(2, cols: 5, rows: 4, u: 1.8))))
  #v(1fr)
  #pad(left: 15mm, bottom: 12mm, box(baseline: 30%, press-mark(19mm)) + h(3mm) + text(size: 14pt)[Marker-Verlag])
]
#set page(numbering: "i")
#counter(page).update(0)
#pagebreak(to: "odd")

// Half title.
#{
  set par(first-line-indent: 0pt, justify: false)
  v(22mm)
  text(size: 12pt, happy(series))
  h(1fr)
  text(size: 13pt, heavy[2])
  v(-.5mm)
  line(length: 100%, stroke: (thickness: .9pt, cap: "round"))
}
#pagebreak(to: "odd")

// Title page.
#{
  set par(first-line-indent: 0pt, justify: false)
  v(22mm)
  text(size: 13pt)[C. S. Marker]
  v(9mm)
  text(size: 27pt, heavy[Homological Algebra])
  v(7mm)
  text(size: 10pt, context [With #figure-counter.final().first() Figures])
  v(1fr)
  press-mark-plain(17mm)
  v(2.5mm)
  text(size: 11pt)[Marker-Verlag]
}
#pagebreak()
#{
  set par(first-line-indent: 0pt, justify: false, spacing: 1.1em)
  set text(size: 8.6pt)
  v(1fr)
  [
    Mathematics Subject Classification (2020): 18G10, 18G15, 18G40, 13D07, 18E10

    Typeset with Typst in Comic Sans Math 2.000. The text, the italic of the
    statements, the bold of the headings and the arrows of the diagrams are all
    taken from that one font.

    Comic Sans Math is released under the SIL Open Font License, Version 1.1.

    © 2026 Comic Sans Math contributors
  ]
}

#chapter("Preface", numbered: false)

Homological algebra began as a body of technique within algebraic topology.
It has since become part of the working language of algebra, geometry and
number theory, and a student in any of these fields is expected to acquire it,
usually at short notice. This book gives a brief account of the three layers
on which the subject rests: complexes and exact sequences, derived functors,
and spectral sequences.

Chapter I treats exact sequences of modules, the Five Lemma and the Snake
Lemma, and the long exact sequence in homology. It closes with the definition
of an abelian category and the embedding theorem that allows arguments with
elements to be used in that generality. Chapter II constructs projective and
injective resolutions and the derived functors of an additive functor. The
functors $Tor$ and $Ext$ are computed in the first cases of interest, and
$Ext^1$ is identified with the group of extensions. Chapter III defines
spectral sequences, constructs the spectral sequence of a filtered complex with
all indices displayed, and applies it to double complexes. The balance of
$Tor$ and $Ext$, left open in Chapter II, is proved there, as is the theorem
of Grothendieck on the derived functors of a composite.

The reader is assumed to know the definitions of a ring and a module, the
tensor product, and Zorn's Lemma. Rings are associative and have an identity
element. Modules are left modules unless the contrary is stated. Statements
are numbered within each section, and a reference such as Theorem II.3.2 is to
Section 3 of Chapter II. The chapter number is omitted inside the chapter
concerned.

The exercises are part of the text. Several of them are used later, and none
of them is difficult once the definitions have been written out.

No originality is claimed. The exposition owes most to the books of Cartan
and Eilenberg #cit("cartan-eilenberg"), Mac Lane #cit("maclane") and Weibel
#cit("weibel"), and to the paper of Grothendieck #cit("grothendieck").

#chapter("Contents", numbered: false)
#contents()

#chapter-end()
#pagebreak(to: "odd")
#set page(numbering: "1")
#counter(page).update(1)

#include "Homology-1.typ"
#include "Homology-2.typ"
#include "Homology-3.typ"
// Tailpiece at the end of the text.
#v(1fr)
#align(center, emblem-d(21mm))
#v(1fr)

#chapter("Bibliography", numbered: false)
#{
  set par(first-line-indent: 0pt, hanging-indent: 2.5em, justify: false, spacing: .8em)
  set text(size: 8.6pt, hyphenate: false)
  let entry(body) = context {
    let n = counter("source").get().first() + 1
    counter("source").step()
    [#box(width: 2.5em)[[#n]]#body]
    parbreak()
  }
  entry[R. Baer, Abelian groups that are direct summands of every containing abelian group, _Bull. Amer. Math. Soc._ 46 (1940), 800–806.]
  entry[D. A. Buchsbaum, Exact categories and duality, _Trans. Amer. Math. Soc._ 80 (1955), 1–34.]
  entry[H. Cartan and S. Eilenberg, _Homological Algebra_, Princeton University Press, Princeton, 1956.]
  entry[P. Freyd, _Abelian Categories_, Harper & Row, New York, 1964.]
  entry[R. Godement, _Topologie algébrique et théorie des faisceaux_, Hermann, Paris, 1958.]
  entry[A. Grothendieck, Sur quelques points d'algèbre homologique, _Tôhoku Math. J._ (2) 9 (1957), 119–221.]
  entry[P. J. Hilton and U. Stammbach, _A Course in Homological Algebra_, Springer-Verlag, New York, 1971.]
  entry[G. Hochschild and J.-P. Serre, Cohomology of group extensions, _Trans. Amer. Math. Soc._ 74 (1953), 110–134.]
  entry[J. Leray, L'anneau d'homologie d'une représentation, _C. R. Acad. Sci. Paris_ 222 (1946), 1366–1368.]
  entry[R. C. Lyndon, The cohomology theory of group extensions, _Duke Math. J._ 15 (1948), 271–292.]
  entry[S. Mac Lane, _Homology_, Springer-Verlag, Berlin, 1963.]
  entry[W. S. Massey, Exact couples in algebraic topology, _Ann. of Math._ (2) 56 (1952), 363–396.]
  entry[J. McCleary, _A User's Guide to Spectral Sequences_, 2nd ed., Cambridge University Press, Cambridge, 2001.]
  entry[B. Mitchell, The full imbedding theorem, _Amer. J. Math._ 86 (1964), 619–637.]
  entry[J.-P. Serre, Homologie singulière des espaces fibrés, _Ann. of Math._ (2) 54 (1951), 425–505.]
  entry[C. A. Weibel, _An Introduction to Homological Algebra_, Cambridge University Press, Cambridge, 1994.]
}

#chapter("Index", numbered: false)
#index()
