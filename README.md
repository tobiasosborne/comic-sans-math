# Comic Sans Math

![A smiling star beside a Gaussian integral, an exponential series and Euler’s identity, with heart-shaped dots and smiling zeros](proofs/Comic-Sans-Math.png)

An OpenType math font for **Typst, LuaLaTeX and XeLaTeX**. It works without Comic Sans MS.

[Download the font](https://raw.githubusercontent.com/tobiasosborne/comic-sans-math/main/fonts/ComicSansMath-Regular.otf) · [Browse the specimen](proofs/Comic-Sans-Math.pdf) · [Get the complete project](https://github.com/tobiasosborne/comic-sans-math/archive/refs/heads/main.zip)

The faces are optional. Switch on **stylistic set 4** for heart-shaped dots on *i* and *j*, a smiling zero and two faces inside infinity. The zero still takes up exactly as much space. We have standards.

The same marker draws the variables, sums, integrals and stretchy brackets. Version 2 also brings that handwriting to the phonetic alphabet, chess pieces and musical signs. **Every glyph now comes from the project’s own drawings.**

## Serious math, just happier

You can do serious math with Comic Sans, just happier! [Homological Algebra](proofs/Homological-Algebra.pdf) is a 41-page graduate text set entirely in Comic Sans Math. Its three chapters run from the Snake Lemma to the Grothendieck spectral sequence, with exercises, a bibliography and an index. The italic of the theorems, the bold of the headings and every arrow in the diagrams come from the one font.

| [![The yellow cover of Homological Algebra, with a spectral sequence and a unicorn press mark](proofs/Homological-Algebra-cover.png)](proofs/Homological-Algebra.pdf) | [![A page on double complexes, with stacked fractions, a direct sum and a diagram](proofs/Homological-Algebra-page.png)](proofs/Homological-Algebra.pdf) |
| --- | --- |

[Read the book](proofs/Homological-Algebra.pdf) · [Typst source](specimens/Homology.typ)

The author, the series and the publisher are invented. The mathematics is real but unrefereed. A smiling infinity and a few heart-dotted letters are hidden inside.

## Use it

The one file to install is [ComicSansMath-Regular.otf](fonts/ComicSansMath-Regular.otf). Alternatively, keep the folder structure of this kit. Compile the examples from the root of the extracted project.

~~~sh
typst compile --font-path fonts examples/start.typ
lualatex examples/start.tex
xelatex examples/start.tex
~~~

For [Typst](examples/start.typ), the equation rule selects the math font. The text font is a separate choice. You can use Comic Sans MS for prose if you have it.

~~~typst
#set text(font: "Comic Sans Math", size: 12pt)
#show math.equation: set text(font: "Comic Sans Math", fallback: false)

$ sum_(j=0)^infinity i^j/(j!) = e^i $

#text(stylistic-set: 4)[$ e^(i pi) + 1 = 0 $]
~~~

For [LaTeX](examples/start.tex), keep [comicsans-ams.sty](comicsans-ams.sty) beside the main document for legacy AMS names. It loads amsmath and unicode-math and assigns those names to the main math family, including 23 private codes. If you already use unicode-math and only need standard Unicode commands, selecting the OTF directly is sufficient.

~~~tex
\documentclass{article}
\usepackage{comicsans-ams}
\setmathfont{ComicSansMath-Regular.otf}[Path=fonts/]
\setmathfont{ComicSansMath-Regular.otf}[Path=fonts/,version=party,StylisticSet=4]
\begin{document}
\(\displaystyle \sum_{j=0}^\infty \frac{i^j}{j!}=e^i\)
{\mathversion{party}\[e^{i\pi}+1=0\]}
\end{document}
~~~

Inside mathematics use `\symbf` and `\symbfit` for bold variables. The [full example](specimens/Comic.tex) also separates the cursive and roundhand alphabets via ss01. The first script level is 71% and the second is 55%. Accents have compact variants and letter-specific attachment points. The upright figures have equal advances, including 1.

## Glyph coverage

Version 2.000 contains **7,641 glyphs**, counting script sizes, larger variants and the pieces used to assemble tall or wide symbols.

| Source | Glyphs | Examples |
| --- | ---: | --- |
| Marker drawings | 7,624 | Latin and Greek variables, chancery and roundhand, double-struck letters, regular and bold Fraktur, and both the Mathematical Operators and Supplemental Mathematical Operators blocks |
| Supplementary AMS variants | 17 | Legacy LaTeX signs such as `\smallsmile` and `\varpropto` |

To check a particular glyph, look in the **source** column of the [glyph ledger](glyphs.tsv). The [symbol index](proofs/Symbol-index.pdf) shows the repertoire in print. The font supports short passages of text. It has no separate text italic, full bold math version or pdfLaTeX encoding.

## Specimens and tools

[Letters and sounds](proofs/Letters.pdf) · [Compare the calligraphic capitals](proofs/Capitals.pdf) · [Inspect the curves at 4×](proofs/Loupe.html) · [LuaLaTeX specimen](proofs/LuaLaTeX.pdf) · [XeLaTeX specimen](proofs/XeLaTeX.pdf)

Open the [outline microscope](proofs/Microscope.html) in a browser after extracting the project. Select a glyph, enable **Nodes** to inspect the Bézier handles, then drag with **Ruler** to measure ink or space. **Other forms** includes larger variants, scripts and assembly pieces.

### Typesetting demo · Which primes can skip class?

This [seven-page sample](proofs/Shtuka.pdf) shows the regular font in a research note, from the labels on a branching diagram to nested subscripts and long displayed equations. The mathematics comes from the separate [Absolute Shtuka Gauntlet](https://github.com/tobiasosborne/absolute-shtuka-gauntlet) project. The note is included here as a font demo. Its argument is unrefereed.

[Page 1](proofs/Shtuka-1.png) · [Page 2](proofs/Shtuka-2.png) · [Typst source](specimens/Shtuka.typ)

## Rebuild

The [development notebook](WORKFLOW.md) covers drawing, spacing and testing. The [audit](proofs/Audit.txt) records the checks for the shipped font.

Run **make setup** followed by **make archive** on Linux or WSL. The default setup uses uv and Python 3.11. For a font-only build after setup, use **make font**. The font builds from the Python drawings and [Unicode repertoire](src/repertoire.py) without any input font. Full checks use Typst, TeX Live with unicode-math and amssymb, Poppler, Cairo, DejaVu Sans Mono, MuPDF, and the system Python FontForge module. No Microsoft font files are needed.

## Provenance and licences

Comic Sans Math is an independent mathematical companion inspired by Comic Sans MS. It is unaffiliated with Microsoft. The name describes the intended pairing. No endorsement or clearance of the name is claimed.

Earlier releases used outlines from [STIX Two Math](https://github.com/stipub/stixfonts). The repository keeps the reference font for historical comparisons. The build and release archive are independent of it.

**The fonts are under the [SIL Open Font License 1.1](LICENSE).** Keep the [project and STIX notices](licences/OFL.txt) with the fonts. Documents you typeset can use your choice of licence.

The OFL also covers this project’s font sources, drawings, metrics, font-specific scripts and supporting materials, except for the standalone tools listed below. Third-party materials retain their own copyright and licence notices.

**The standalone tools are under the [GNU Affero General Public License, version 3 or later](licences/AGPL-3.0.txt).** These are the Makefile, the Python programs in `specimens/`, and `tests/archive.py`, `tests/check.py`, `tests/outline.py` and `tests/proofs.sh`. Each has an `AGPL-3.0-or-later` header. You can use the prebuilt font without running any of these tools.
