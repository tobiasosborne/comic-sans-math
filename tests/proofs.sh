#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Comic Sans Math contributors.

set -euo pipefail
mkdir -p proofs work
typeset_math() {
    typst compile --root . --no-pdf-tags --font-path fonts "$1" "$2" 2> work/typst.log || { cat work/typst.log; exit 1; }
    if [[ -s work/typst.log ]]; then cat work/typst.log; exit 1; fi
}
typeset_latex() {
    "$1" -interaction=nonstopmode -halt-on-error -jobname="$2" -output-directory=work "$3" > "work/$2.txt" || { tail -40 "work/$2.txt"; exit 1; }
    if grep -Ei 'Missing character|Overfull|Font Warning|undefined control sequence' "work/$2.txt"; then exit 1; fi
    cp "work/$2.pdf" "proofs/$2.pdf"
}
typeset_math specimens/Comic.typ proofs/Comic-Sans-Math.pdf
typeset_math specimens/Capitals.typ proofs/Capitals.pdf
typeset_math specimens/Letters.typ proofs/Letters.pdf
typeset_math specimens/Shtuka.typ proofs/Shtuka.pdf
for page in 1 2; do
    pdftoppm -f "$page" -l "$page" -r 216 -singlefile -png proofs/Shtuka.pdf "proofs/Shtuka-$page"
done
typeset_math specimens/Homology.typ proofs/Homological-Algebra.pdf
pdftoppm -f 1 -l 1 -r 160 -singlefile -png proofs/Homological-Algebra.pdf proofs/Homological-Algebra-cover
pdftoppm -f 33 -l 33 -r 160 -singlefile -png proofs/Homological-Algebra.pdf proofs/Homological-Algebra-page
typeset_math examples/start.typ proofs/Start-Typst.pdf
typeset_math specimens/Loupe.typ work/Loupe.pdf
pdftoppm -f 1 -l 1 -r 216 -singlefile -png work/Loupe.pdf proofs/Comic-Sans-Math
for engine in lualatex xelatex; do
    if [[ $engine = lualatex ]]; then name=LuaLaTeX; else name=XeLaTeX; fi
    typeset_latex "$engine" "$name" specimens/Comic.tex
    typeset_latex "$engine" "Start-$name" examples/start.tex
done
