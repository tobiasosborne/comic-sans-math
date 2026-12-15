"""Sample the left and right ink profiles on a 5-unit grid."""

import sys

sys.path.insert(0, "src")
from itertools import product

import numpy as np
from fontTools.misc.bezierTools import cubicPointAtT
from fontTools.ttLib import TTFont

from ink import read

f = TTFont("fonts/ComicSansMath-Regular.otf")
c = f.getBestCmap()
gs = f.getGlyphSet()
it = f["MATH"].table.MathGlyphInfo.MathItalicsCorrectionInfo
ic = dict(zip(it.Coverage.glyphs, [r.Value / 2 for r in it.ItalicsCorrection]))


def profile(g):
    p = read(gs, g).xf(a=0.5, d=0.5)
    l = np.ones(260) * 1e5
    r = -l
    for c in p.parts():
        for op, pts in c.value:
            if op == "moveTo":
                a = b = pts[0]
                continue
            if op == "closePath":
                pts = (b,)
            if op == "curveTo":
                positions = [cubicPointAtT(a, *pts, j / 80) for j in range(81)]
            else:
                positions = [
                    (a[0] + (pts[0][0] - a[0]) * j / 100, a[1] + (pts[0][1] - a[1]) * j / 100)
                    for j in range(101)
                ]
            for x, y in positions:
                z = round(y / 5) + 70
                if 0 <= z < 260:
                    l[z] = min(l[z], x)
                    r[z] = max(r[z], x)
            a = pts[-1]
    return l, r, gs[g].width / 2 + ic.get(g, 0)


for start in (0x1D434, 0x1D468, 0):
    names = (
        [chr(i) for i in range(start, start + 52)]
        if start
        else list("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz")
    )
    if start == 0x1D434:
        names[33] = "ℎ"
    names += (
        list("()[]01234") + list("αβγδεζηθικλμνξοπρςστυφχψω")
        if not start
        else list("()[]01234")
        + [
            chr(i)
            for i in range(
                0x1D6FC + (0 if start == 0x1D434 else 58), 0x1D71C + (0 if start == 0x1D434 else 58)
            )
        ]
    )
    prof = {i: profile(c[ord(i)]) for i in names}
    pairs = sorted(
        (round(np.min(prof[j][0] - prof[i][1]) + prof[i][2]), i + j)
        for i, j in product(names, names)
    )
    print(
        f"{len(pairs):,} sampled pairs in { {0: 'upright', 0x1D434: 'italic', 0x1D468: 'bold italic'}[start] }. Narrowest horizontal gap {pairs[0][0]} per mille at {pairs[0][1]}."
    )
    assert pairs[0][0] >= 15, pairs[:5]

# Compare both script hands at each weight, including the historical capitals
# in Letterlike Symbols. Resolve the alternate from GSUB as a typesetter does.
features = f["GSUB"].table
ss01 = next(r.Feature for r in features.FeatureList.FeatureRecord if r.FeatureTag == "ss01")
alternate = features.LookupList.Lookup[ss01.LookupListIndex[0]].SubTable[0].mapping
for style, letters in (
    ("regular", "𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐ𝒥𝒦ℒℳ𝒩𝒪𝒫𝒬ℛ𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵"),
    ("bold", "𝓐𝓑𝓒𝓓𝓔𝓕𝓖𝓗𝓘𝓙𝓚𝓛𝓜𝓝𝓞𝓟𝓠𝓡𝓢𝓣𝓤𝓥𝓦𝓧𝓨𝓩"),
):
    for hand in ("chancery", "roundhand"):
        names = {ch: c[ord(ch)] for ch in letters}
        if hand == "roundhand":
            names = {ch: alternate[n] for ch, n in names.items()}
        prof = {ch: profile(n) for ch, n in names.items()}
        gap, pair = min(
            (round(np.min(prof[j][0] - prof[i][1]) + prof[i][2]), i + j)
            for i, j in product(letters, repeat=2)
        )
        print(
            f"{len(letters) ** 2} sampled pairs in {style} {hand}. Narrowest horizontal gap {gap} per mille at {pair}."
        )
        assert gap >= 15, (hand, style, gap, pair)
