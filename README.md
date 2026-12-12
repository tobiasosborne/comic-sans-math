# Comic Sans Math

An independent round-marker math font for Typst, LuaLaTeX and XeLaTeX. The regular OTF contains two moods. Stylistic set 4 puts hearts over *i* and *j*, a smile in zero and two faces inside infinity.

[Download the complete project](https://github.com/tobiasosborne/comic-sans-math/archive/refs/heads/main.zip) · [Get the OTF](https://raw.githubusercontent.com/tobiasosborne/comic-sans-math/main/fonts/ComicSansMath-Regular.otf) · [Read the six-page notebook](proofs/Comic-Sans-Math.pdf)

![Comic Sans Math on ruled paper with a Gaussian integral, smiling zeros, heart dots and Euler’s identity](proofs/Comic-Sans-Math.png)

All main letters, Greek, script sizes, cursive, outlined alphabets, everyday signs and stretch assemblies come from pen drawings. This companion works without Comic Sans MS. No Microsoft font files or outlines are included.

[Inspect the curves at 4×](proofs/Loupe.html) or browse the [24-page symbol index](proofs/Symbol-index.pdf). Compare the same typesetting in [LuaLaTeX](proofs/LuaLaTeX.pdf) and [XeLaTeX](proofs/XeLaTeX.pdf).

[**Open the outline microscope**](proofs/Microscope.html) in a browser after extracting the project. Select a glyph, enable Nodes to inspect the Bézier handles, then drag with Ruler on to measure ink or space. Other forms includes large variants, parts and scripts where available.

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

## What is inside

Version 1.000 includes 7,444 glyphs. The [ledger](glyphs.tsv) identifies 4,693 marker glyphs, 17 supplementary signs and 2,734 STIX Two Math components. These include sizes and assembly parts. Fraktur, alternate roundhand and many specialised Unicode signs use STIX. This is a math font with support for short text. It has no separate text italic or full bold math version and no pdfLaTeX encoding.

The supplied [audit](proofs/Audit.txt) records what passed. The blackboard alphabet is drawn as a wider pen minus a narrower one. The two loops of 8 and infinity get separate paths to avoid winding cancellation. The first prototype squeezed the straight stems, so i and l received individual spacing. The [notebook for future agents](WORKFLOW.md) covers drawing, failed experiments and testing.

## Rebuild

Run **make setup** followed by **make archive** on Linux or WSL. The default setup uses uv and Python 3.11. For a font-only build after setup, use **make font**. The project includes the pinned Python requirements and the open [STIX Two Math](https://github.com/stipub/stixfonts) 2.12 b168 source font. Leave `STIX_MATH` unset to use this version. Set it to a different STIX OTF path for local experiments. Full checks use Typst, TeX Live with unicode-math and amssymb, Poppler, Cairo, DejaVu Sans Mono, MuPDF, and the system Python FontForge module. No Microsoft font files are needed.

## Provenance and licences

Comic Sans Math is an independent mathematical companion inspired by Comic Sans MS. It is unaffiliated with Microsoft. The name describes the intended pairing. No endorsement or clearance of the name is claimed.

**The fonts are under the [SIL Open Font License 1.1](LICENSE).** Keep the [project and STIX notices](licences/OFL.txt) with the fonts. Documents you typeset can use your choice of licence.

The OFL also covers this project’s font sources, drawings, metrics, font-specific scripts and supporting materials, except for the standalone tools listed below. Third-party materials retain their own copyright and licence notices.

**The standalone tools are under the [GNU Affero General Public License, version 3 or later](licences/AGPL-3.0.txt).** These are the Makefile, the Python programs in `specimens/`, and `tests/archive.py`, `tests/check.py`, `tests/outline.py` and `tests/proofs.sh`. Each has an `AGPL-3.0-or-later` header. You can use the prebuilt font without running any of these tools.
