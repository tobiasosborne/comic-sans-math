# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Comic Sans Math contributors.

"""Font, layout and PDF checks. Run at the root of the local build."""

import csv
import hashlib
import re
import subprocess as sp
import unicodedata as ud
from pathlib import Path

import ots
import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont

path = Path("fonts/ComicSansMath-Regular.otf")
font = TTFont(path)
c = font.getBestCmap()
gs = font.getGlyphSet()
raw = path.read_bytes()
summary = []


def record(s):
    print(s, flush=True)
    summary.append(s)


def run(*argv):
    result = sp.run(argv, stdout=sp.PIPE, stderr=sp.STDOUT, text=True, errors="replace")
    if result.returncode:
        raise RuntimeError(result.stdout[-2000:])
    return result.stdout


def kps(name):
    return Path(run("kpsewhich", name).strip()).read_text()


def has_ink(g):
    pen = BoundsPen(None)
    gs[g].draw(pen)
    return bool(pen.bounds and pen.bounds[2] > pen.bounds[0] and pen.bounds[3] > pen.bounds[1])


record("Comic Sans Math — local audit")
record("SHA-256  " + hashlib.sha256(raw).hexdigest())
r = ots.sanitize(str(path), "work/sanitized.otf", capture_output=True)
assert r.returncode == 0 and not r.stderr, r.stderr
assert "MATH" in TTFont("work/sanitized.otf")
record("OpenType Sanitizer passed and retained MATH.")
ledger = list(csv.DictReader(open("glyphs.tsv", encoding="utf8"), delimiter="\t"))
assert [row["glyph"] for row in ledger] == font.getGlyphOrder()
origins = {row["glyph"]: row["source"] for row in ledger}
assert all(src.startswith(("Marker /", "Comic Sans / AMS ")) for src in origins.values())
assert len(c) == 4079 and set(range(0xE900, 0xE917)) <= c.keys()
blank = {c[u] for u in (0x20, 0xA0, *range(0x2000, 0x200E), 0x202F, 0x205F, *range(0x2061, 0x2065))}
assert {n for n in font.getGlyphOrder() if not has_ink(n)} == blank
record("Every glyph has project provenance. Only spacing and invisible controls are blank.")
for start, stop in ((0x2190, 0x2400), (0x2600, 0x2700), (0x27C0, 0x2800), (0x2900, 0x2B00)):
    for u in range(start, stop):
        assert origins[c[u]].startswith("Marker /"), hex(u)
for legacy, canonical in (("〈", "〈"), ("〉", "〉")):
    assert c[ord(legacy)] == c[ord(canonical)]
record("Arrow, operator, technical and mathematical symbol blocks use marker drawings.")
for u, n in c.items():
    if u >= 0x2000 or not ud.category(chr(u)).startswith("L"):
        continue
    bounds = BoundsPen(None)
    gs[n].draw(bounds)
    assert bounds.bounds, hex(u)
    assert bounds.bounds[3] <= font["OS/2"].usWinAscent, hex(u)
    assert bounds.bounds[1] >= -font["OS/2"].usWinDescent, hex(u)
record("Text letters below U+2000 fit the Windows ascent and descent.")
for left, right in ("⨭⨮", "⨴⨵", "⨫⨬"):
    assert gs[c[ord(left)]].width == gs[c[ord(right)]].width


def outline(gid):
    pen = RecordingPen()
    gs[font.getGlyphName(gid)].draw(pen)
    return pen.value


fraktur = [u for u in c if "FRAKTUR" in ud.name(chr(u), "") or chr(u) in "ℭℌℑℜℨ"]
assert len(fraktur) == 104
assert all(origins[c[u]].startswith("Marker / Fraktur") for u in fraktur)
record("All 256 Mathematical Operators and 104 Fraktur letters use marker drawings.")
pua = sum(ud.category(chr(k)) == "Co" for k in c)
record(f"{len(gs):,} glyphs. {len(c) - pua:,} standard code points and {pua} private AMS slots.")
syms = {
    int(k, 16)
    for k in re.findall(r'UnicodeMathSymbol\{"([0-9A-Fa-f]+)\}', kps("unicode-math-table.tex"))
}
assert len(syms) > 2400
missed = [hex(u) for u in syms if u not in c or not has_ink(c[u])]
assert not missed, missed
record(f"All {len(syms):,} distinct unicode-math-table.tex code points have ink.")
for a, z in [(0x2190, 0x2300), (0x27C0, 0x2800), (0x2900, 0x2B00), (0x1D400, 0x1D800)]:
    assert all(i in c for i in range(a, z) if ud.category(chr(i)) != "Cn")
math = font["MATH"].table
v = math.MathVariants
for direct in ("Vert", "Horiz"):
    vs = getattr(v, direct + "GlyphConstruction")
    count = 0
    for r in vs:
        widths = [q.AdvanceMeasurement for q in r.MathGlyphVariantRecord]
        assert widths == sorted(set(widths)) and all(widths)
        assert all(has_ink(q.VariantGlyph) for q in r.MathGlyphVariantRecord)
        if not r.GlyphAssembly:
            continue
        count += 1
        parts = r.GlyphAssembly.PartRecords
        assert any(p.PartFlags & 1 for p in parts)
        for p in parts:
            assert has_ink(p.glyph)
            assert max(p.StartConnectorLength, p.EndConnectorLength) <= p.FullAdvance
            if p.PartFlags & 1:
                assert min(p.StartConnectorLength, p.EndConnectorLength) >= v.MinConnectorOverlap
        for repeats in (0, 1, 2):
            expanded = [p for p in parts for _ in range(repeats if p.PartFlags & 1 else 1)]
            for p, q in zip(expanded, expanded[1:]):
                assert min(p.EndConnectorLength, q.StartConnectorLength) >= v.MinConnectorOverlap, (
                    p.glyph,
                    q.glyph,
                )
    record(
        f"{len(vs)} {dict(Vert='vertical', Horiz='horizontal')[direct]} constructions, including {count} assemblies. Variant order and connector lengths passed."
    )
assert (
    math.MathConstants.FractionRuleThickness.Value
    == math.MathConstants.RadicalRuleThickness.Value
    == 144
)
hbfont = hb.Font(hb.Face(raw))


def glyph(string, **features):
    buf = hb.Buffer()
    buf.add_str(string)
    buf.script = "math"
    buf.direction = "ltr"
    hb.shape(hbfont, buf, features)
    info = buf.glyph_infos
    assert len(info) == 1 and info[0].codepoint
    return info[0].codepoint


for first, second in ("≼⪯", "≽⪰", "⋚⪋", "⋛⪌", "⋜⪙", "⋝⪚"):
    assert outline(glyph(first)) != outline(glyph(second)), (first, second)
for char in "∅∩∪≨≩≲≳⊊⊋⊓⊔⊕⊗⊜⋚⋛⨼⨽⪝⪞⪬⪭⫋⫌":
    alternate = glyph(char + "\ufe00")
    assert has_ink(font.getGlyphName(alternate))
    assert outline(glyph(char)) != outline(alternate), char
record("Six related sign pairs and all 24 math variation sequences have distinct outlines.")
for char in "♮♯˔˕02az𝑥𝑓𝑖ℎ𝜋𝛽𝐶𝑋𝐼𝐓𝐳𝑭𝒘ℭ𝔤𝕬𝖌":
    assert len(set(glyph(char, ssty=i) for i in range(3))) == 3, char
for char in "ij𝑖𝑗𝔦𝔧𝖎𝖏":
    assert glyph(char) != glyph(char, dtls=1)
script_caps = "𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐ𝒥𝒦ℒℳ𝒩𝒪𝒫𝒬ℛ𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵𝓐𝓑𝓒𝓓𝓔𝓕𝓖𝓗𝓘𝓙𝓚𝓛𝓜𝓝𝓞𝓟𝓠𝓡𝓢𝓣𝓤𝓥𝓦𝓧𝓨𝓩"
for char in script_caps:
    assert glyph(char) == glyph(char + "\ufe00") != glyph(char + "\ufe01") == glyph(char, ss01=1), (
        char
    )
    assert origins[font.getGlyphName(glyph(char, ss01=1))].startswith("Marker / roundhand")
assert glyph("𝑖") != glyph("𝑖", ss04=1)
assert glyph("0") != glyph("0", ss04=1) and glyph("∞") != glyph("∞", ss04=1)
assert len({gs[font.getGlyphName(glyph("0", ss04=i))].width for i in (0, 1)}) == 1
record(
    "HarfBuzz selected both script levels, dotless i and j, roundhand, heart dots, smiling zeros and infinity."
)
for pdf, expected in [
    ("Comic-Sans-Math", 6),
    ("Capitals", 1),
    ("Letters", 1),
    ("Shtuka", 7),
    ("LuaLaTeX", 2),
    ("XeLaTeX", 2),
    ("Start-Typst", 1),
    ("Start-LuaLaTeX", 1),
    ("Start-XeLaTeX", 1),
]:
    file = f"proofs/{pdf}.pdf"
    assert re.search(rf"Pages:\s*{expected}\b", run("pdfinfo", file)), file
    names = run("pdffonts", file).splitlines()[2:]
    assert any("ComicSansMath-Regular" in s for s in names)
    assert all("ComicSansMath-Regular" in s for s in names), names
record("All nine specimen and example PDFs use only Comic Sans Math.")
links = run("pdfinfo", "-url", "proofs/Shtuka.pdf")
for source in ("gauntlet/DEFINITION.md", "gauntlet/G6.md", "arxiv.org/pdf/1906.07717"):
    assert source in links, source
for page in (1, 2):
    image = Path(f"proofs/Shtuka-{page}.png")
    assert image.read_bytes().startswith(bytes.fromhex("89504e470d0a1a0a")), image
    assert f"]({image})" in Path("README.md").read_text(), image
record("Shtuka note passed page count, font, reference and README image checks.")
src = re.sub(r"%.*", "", kps("amssymb.sty"))
names = list(dict.fromkeys(re.findall(r"\\DeclareMathSymbol\s*\{?\\([A-Za-z]+)", src)))
assert len(names) >= 200
extras = "restriction Doteq doublecup doublecap llless gggtr ulcorner urcorner llcorner lrcorner dasharrow dashrightarrow dashleftarrow Box Diamond leadsto lhd rhd unlhd unrhd".split()
commands = names + extras
tex = r"""\documentclass{article}
\usepackage{comicsans-ams}
\setmathfont{ComicSansMath-Regular.otf}[Path=fonts/]
\pagestyle{empty}
\begin{document}
\setlength\parindent{0pt}
"""
for i in range(0, len(commands), 16):
    tex += "".join(r"\makebox[19pt]{$" + "\\" + n + "$}" for n in commands[i : i + 16]) + "\\par\n"
Path("work/ams.tex").write_text(tex + r"\end{document}")
for engine in ("lualatex", "xelatex"):
    out = run(
        engine,
        "-interaction=nonstopmode",
        "-halt-on-error",
        "-output-directory=work",
        "-jobname=ams-" + engine,
        "work/ams.tex",
    )
    assert not re.search("Missing character|Overfull|Undefined control", out), out[-800:]
    names_used = run("pdffonts", f"work/ams-{engine}.pdf").splitlines()[2:]
    assert names_used and all("ComicSansMath-Regular" in s for s in names_used), names_used
    record(
        f"{engine} passed {len(names)} amssymb declarations and {len(extras)} companion commands without fallback."
    )
record(run("typst", "--version").strip())
for cmd in ["lualatex", "xelatex"]:
    record(run(cmd, "--version").splitlines()[0])
Path("work/audit.txt").write_text("\n".join(summary) + "\n")
