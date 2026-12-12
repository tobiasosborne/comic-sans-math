# Comic Sans Math

An OpenType math font for **Typst, LuaLaTeX and XeLaTeX**. It has 7,444 glyphs. To test the minus sign, we gave one to every prime.

[Download the font](https://raw.githubusercontent.com/tobiasosborne/comic-sans-math/main/fonts/ComicSansMath-Regular.otf) · [Get the complete project](https://github.com/tobiasosborne/comic-sans-math/archive/refs/heads/main.zip) · [Read the proof](proofs/Shtuka.pdf) · [Browse the font specimen](proofs/Comic-Sans-Math.pdf)

## Which primes can skip class?

Imagine a star with a branch for every prime. Put a clock at the tip of each branch. The clock at *p* rings at time log *p*. When it rings, a pair of complex coordinates either stays put or changes sign.

The primes may decide independently. Even if infinitely many of them choose each sign, can all those clocks belong to one continuous system whose centre stands still?

This is a test from the [Absolute Shtuka Gauntlet](https://github.com/tobiasosborne/absolute-shtuka-gauntlet). Start with its [working definition G0.6](https://github.com/tobiasosborne/absolute-shtuka-gauntlet/blob/072c6d5fe1b45ef032308c5cb1b3fab1833ee1d6/gauntlet/DEFINITION.md), then keep just the flow and the bundle on the coarse star. Here are the first two pages, set entirely in Comic Sans Math.

![Working definition G0.6. A bundle on the proposed S × W is equivariant for rescaling norms, with zeros and poles allowed along finitely many legs. At one prime the return obeys a lattice bound and crystal descent. A diagram shows the coarse star.](proofs/Shtuka-1.png)

![Rank-two criterion at fixed ends. For semisimple returns with determinant of modulus one and central generator diag(ν, −ν), a continuous interpolation exists exactly when the logarithm of the larger eigenvalue modulus divided by log p tends to the absolute value of the real part of ν.](proofs/Shtuka-2.png)

**Yes.** A prime that wants a minus sign just turns through half a circle. It has log *p* units of time, so it only needs angular speed π/log *p*. As the primes get larger, that speed tends to zero. At any fixed time the large primes look increasingly well behaved. By the time their own bells ring, the entire class can be facing backwards.

**Now try the same trick with growth.** Ask infinitely many primes to stretch one coordinate by *p* and shrink the other by 1/*p*. Their growth exponent is 1. The stationary centre has exponent 0. No choice of phases can rescue that report card.

### Where Selberg enters

The [seven-page note](proofs/Shtuka.pdf) proves the criterion in both directions. The useful trick on page 3 is to read **every clock at time one**. Pages 5–7 apply it to a weight-zero Hecke–Maass cusp form of congruence level. For that eigensystem Selberg’s bound says the Laplace eigenvalue is at least **1/4**. Which primes can we excuse before the interpolation question gives exactly this bound?

| What a neighbourhood of the centre must contain | When the prescribed data can be interpolated |
| --- | --- |
| All but finitely many prime branches in full | Selberg’s bound for this eigensystem **and** growth exponents tending to zero along all good primes |
| All branches in full except for a set whose prime reciprocals have finite sum, with a tail towards the centre on every excused branch | Selberg’s bound for this eigensystem |

The last page gives the smallest exception rule justified by the numerical prime estimate alone. It also explains why the counterexample there comes with no actual cusp form attached.

**Research status.** The gauntlet’s [G6 report, §§1 and 4](https://github.com/tobiasosborne/absolute-shtuka-gauntlet/blob/072c6d5fe1b45ef032308c5cb1b3fab1833ee1d6/gauntlet/G6.md) is model-generated and unrefereed. This exposition specialises its comparison to fixed endpoints and uses [Rankin–Selberg absolute convergence](https://arxiv.org/pdf/1906.07717#page=5). A proof of Selberg by this route would still have to construct the required object independently of the bound.

[Read the Typst source](specimens/Shtuka.typ) or reproduce the note from the project root.

~~~sh
typst compile --root . --font-path fonts specimens/Shtuka.typ shtuka.pdf
~~~

## Back to the stationery cupboard

The proof uses the regular mathematical alphabet. Turn on stylistic set 4 for heart dots on *i* and *j*, a smiling zero and two faces inside infinity. The zero still has the same advance. We have standards.

![The optional fourth stylistic set on a Gaussian integral, an exponential series and Euler’s identity](proofs/Comic-Sans-Math.png)

The Latin and Greek variables, script sizes, cursive, double-struck alphabet, everyday signs and stretch assemblies come from pen drawings. The font works without Comic Sans MS.

[Inspect the curves at 4×](proofs/Loupe.html) · [Browse the 24-page symbol index](proofs/Symbol-index.pdf) · [LuaLaTeX proof](proofs/LuaLaTeX.pdf) · [XeLaTeX proof](proofs/XeLaTeX.pdf)

Open the [outline microscope](proofs/Microscope.html) in a browser after extracting the project. Select a glyph, enable **Nodes** to inspect the Bézier handles, then drag with **Ruler** to measure ink or space. **Other forms** includes larger variants, scripts and assembly pieces.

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
