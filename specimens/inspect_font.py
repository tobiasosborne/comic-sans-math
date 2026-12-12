# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Comic Sans Math contributors.

"""Generate a self-contained, read-only outline viewer from the exported CFF."""

import argparse
import csv
import json
from pathlib import Path
import unicodedata as ud
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.boundsPen import BoundsPen


def write(fontpath, index, output, preview=False):
    f = TTFont(fontpath)
    gs = f.getGlyphSet()
    cm = f.getBestCmap()
    ledger = {r["glyph"]: r for r in csv.DictReader(open(index, encoding="utf8"), delimiter="\t")}
    m = f["MATH"].table
    family = f["name"].getDebugName(1)
    groups = {}

    def add(src, label, n):
        if src in gs and n in gs and src != n:
            groups.setdefault(src, []).append((label, n))

    for direction in ("Vert", "Horiz"):
        v = m.MathVariants
        for n, r in zip(
            getattr(v, direction + "GlyphCoverage").glyphs,
            getattr(v, direction + "GlyphConstruction"),
        ):
            for j, a in enumerate(r.MathGlyphVariantRecord):
                add(
                    n,
                    ("H" if direction == "Vert" else "W") + " " + str(a.AdvanceMeasurement),
                    a.VariantGlyph,
                )
            if r.GlyphAssembly:
                for j, a in enumerate(r.GlyphAssembly.PartRecords):
                    add(n, ("Repeat " if a.PartFlags else "Part ") + str(j + 1), a.glyph)
    t = f["GSUB"].table
    for fr in t.FeatureList.FeatureRecord:
        for i in fr.Feature.LookupListIndex:
            for sub in t.LookupList.Lookup[i].SubTable:
                for n, d in getattr(sub, "mapping", getattr(sub, "alternates", {})).items():
                    if isinstance(d, str):
                        add(n, fr.FeatureTag, d)
                    else:
                        for j, z in enumerate(d):
                            add(n, fr.FeatureTag + " " + str(j + 1), z)
    for n in list(groups):
        # Show sibling designs on each unencoded glyph.
        cluster = [("Base", n), *groups[n]]
        for _, s in cluster[1:]:
            if s not in groups:
                groups[s] = [item for item in cluster if item[1] != s]
    samples = "𝔹𝔻ℍ𝕄ℚ𝕓𝕩𝕘𝕚𝕪𝟚𝟛⅀∫∑∏∮√∞(){}[]→⇔≠≤⊆⏞𝑓𝑗𝑥𝑦𝑄𝑇𝛼𝛽𝜃𝜋𝜙𝜑𝜓𝒜0𝑖𝟠"
    if family == "Comic Sans Math":
        samples = "0𝑖∞𝟠𝕘𝑥𝒜𝒞∫∑∏√∮∈⊗⏞𝑓𝜉𝜋𝔹ℚ𝕩𝕪→↦⟨⟩{}"
    if "Symbols" in family:
        samples = "∫∑∏√∞⊆∮∈⊗⏞→↦⟨⟩{}[]"
    shortlist = list(dict.fromkeys(cm[ord(ch)] for ch in samples if ord(ch) in cm))
    if family == "Comic Sans Math":
        shortlist.insert(0, dict(groups.get(cm[48], [])).get("ss04", cm[48]))
    keep = set(gs)
    if preview:
        keep = set(shortlist)
        for g in shortlist:
            keep.update(n for _, n in groups.get(g, []))
    rev = {n: chr(i) for i, n in cm.items()}
    encoded = {}
    for i, g in enumerate(f.getGlyphOrder()):
        if g not in keep:
            continue
        row = ledger[g]
        a = RecordingPen()
        gs[g].draw(a)
        bound = BoundsPen(None)
        a.replay(bound)
        s = []
        for op, pts in a.value:
            assert op in ("moveTo", "lineTo", "curveTo", "closePath")
            if op == "closePath":
                s.append([])
            else:
                s.append([int(num) for xy in pts for num in xy])
        cp = rev.get(g, "")
        encoded[g] = [
            i,
            cp,
            ud.name(cp, "") if cp else "",
            int(row["advance"]),
            int(row["italic correction"]),
            int(row["accent x"]) if row["accent x"] else None,
            row["source"],
            [round(x, 2) for x in (bound.bounds or [0] * 4)],
            s,
            [(l, n) for l, n in groups.get(g, []) if n in keep],
        ]
    data = dict(
        family=family,
        upm=f["head"].unitsPerEm,
        axis=m.MathConstants.AxisHeight.Value,
        cap=f["OS/2"].sCapHeight,
        xh=f["OS/2"].sxHeight,
        short=shortlist,
        g=encoded,
    )
    template = Path(__file__).with_name("inspect_font.html").read_text()
    output.write_text(
        template.replace(
            "%%FONT%%",
            json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c"),
        ),
        encoding="utf8",
    )
    print(output, len(encoded), "outlines")


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("font", type=Path)
    args.add_argument("--index", type=Path, default=Path("glyphs.tsv"))
    args.add_argument("--output", type=Path, default=Path("proofs/Microscope.html"))
    args.add_argument("--preview", action="store_true")
    ns = args.parse_args()
    write(ns.font, ns.index, ns.output, ns.preview)
