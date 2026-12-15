"""Compile the project drawings and layout data into an OpenType math font."""

import csv
import os
import unicodedata as ud
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.otlLib.builder import buildMathTable
from fontTools.pens.t2CharStringPen import T2CharStringPen

from ink import AXIS, RULE, Ink
from marker import grid
from repertoire import glyph_name, repertoire

ROOT = Path(__file__).resolve().parents[1]


@dataclass
class Glyph:
    outline: Ink
    width: float
    origin: str
    ic: float = 0
    accent: float | None = None
    kern: dict | None = None


def scale(n):
    return round(n * 2)


class Book:
    def __init__(self):
        self.c = {u: glyph_name(u) for u in repertoire()}
        self.g = {}
        self.v, self.h, self.va, self.ha = {}, {}, {}, {}
        self.feats = defaultdict(dict)
        self.uvs = []
        # U+2113 SCRIPT SMALL L is a separate mathematical symbol.
        for u, n in self.c.items():
            title = ud.name(chr(u), "")
            if (
                u != 0x2113
                and title.startswith(
                    ("MATHEMATICAL SCRIPT ", "MATHEMATICAL BOLD SCRIPT ", "SCRIPT ")
                )
                and ud.category(chr(u)) in ("Lu", "Ll")
            ):
                self.feats["ss01"][n] = n + ".ss01"
        for ch in "∅∩∪≨≩≲≳⊊⊋⊓⊔⊕⊗⊜⋚⋛⨼⨽⪝⪞⪬⪭⫋⫌":
            self.uvs.append((ord(ch), 0xFE00, self.n(ch) + ".var"))
        for ch in "ℏℓ⊕⊗♮♯":
            n = self.n(ch)
            self.feats["ssty"][n] = [n + ".ssty", n + ".ssty2"]

    def n(self, key):
        if len(key) > 1:
            return key
        i = ord(key)
        if i not in self.c:
            self.c[i] = glyph_name(i)
        return self.c[i]

    def set(self, key, p, w, origin="Comic Sans", ic=0, accent=None, kern=None):
        n = self.n(key)
        self.g[n] = Glyph(p, w, origin, ic, accent, kern)
        return n

    def __getitem__(self, key):
        return self.g[self.n(key)]

    def variants(self, key, items, vertical=True, parts=None, ic=0):
        n = self.n(key)
        v, a = (self.v, self.va) if vertical else (self.h, self.ha)
        v[n] = [(self.n(g), size) for g, size in items]
        a.pop(n, None)
        if parts:
            a[n] = (parts, ic)

    def export(self):
        # Follow every substitution, variant and assembly from the encoded repertoire.
        live = set(self.c.values()) | {".notdef"} | {n for _, _, n in self.uvs if n}
        while True:
            old = len(live)
            for table in (self.h, self.v, self.va, self.ha):
                for n, lst in table.items():
                    if n in live:
                        live.update(x[0] for x in (lst[0] if isinstance(lst, tuple) else lst))
            for table in self.feats.values():
                for n, targ in table.items():
                    if n in live:
                        live.update(targ if isinstance(targ, list) else [targ])
            if len(live) == old:
                break
        self.g = {n: g for n, g in self.g.items() if n in live}
        missing = live - self.g.keys()
        if missing:
            raise ValueError(f"Missing drawings for {sorted(missing)}")
        self.g = {".notdef": self.g[".notdef"], **self.g}
        fb = FontBuilder(2000, isTTF=False)
        fb.setupGlyphOrder(list(self.g))
        fb.setupCharacterMap(self.c, uvs=self.uvs)
        met = {}
        cs = {}
        for n, g in self.g.items():
            p = grid(g.outline.xf(a=2, d=2))
            # Resolve numerical noise at half-grid ties before encoding deltas.
            p.value = [
                (op, tuple((round(x, 7), round(y, 7)) for x, y in pts)) for op, pts in p.value
            ]
            pen = T2CharStringPen(scale(g.width), None)
            p.replay(pen)
            cs[n] = pen.getCharString()
            met[n] = (scale(g.width), round(p.box[0]))
        fam = "Comic Sans Math"
        ps = "ComicSansMath-Regular"
        version = "2.000"
        credit = (
            "Copyright 2026 Comic Sans Math contributors. "
            "Copyright 2001-2021 The STIX Fonts Project Authors (https://github.com/stipub/stixfonts)"
        )
        note = "Independent mathematical typeface. Licensed under the SIL Open Font License 1.1."
        fb.setupCFF(
            ps,
            dict(
                FullName=fam + " Regular",
                FamilyName=fam,
                Weight="Regular",
                version=version,
                Copyright=credit,
                Notice=note,
                UnderlinePosition=-220,
                UnderlineThickness=96,
            ),
            cs,
            {},
        )
        fb.setupHorizontalMetrics(met)
        fb.setupHorizontalHeader(ascent=1820, descent=-640, lineGap=0)
        fb.setupNameTable(
            {
                0: credit,
                1: fam,
                2: "Regular",
                3: version + ";CSMT;" + ps,
                4: fam + " Regular",
                5: "Version " + version,
                6: ps,
                8: "Comic Sans Math contributors",
                9: "Comic Sans Math contributors",
                10: note,
                13: "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
                14: "https://openfontlicense.org/",
                16: fam,
                17: "Regular",
            },
            mac=False,
        )
        fb.setupOS2(
            version=4,
            sTypoAscender=1820,
            sTypoDescender=-640,
            sTypoLineGap=0,
            usWinAscent=2240,
            usWinDescent=1000,
            sxHeight=1044,
            sCapHeight=1496,
            fsType=0,
            fsSelection=192,
            achVendID="CSMT",
            usWeightClass=400,
            yStrikeoutPosition=516,
            yStrikeoutSize=96,
            ySubscriptXSize=1440,
            ySubscriptYSize=1440,
            ySuperscriptXSize=1440,
            ySuperscriptYSize=1440,
            ySuperscriptYOffset=820,
            ySubscriptYOffset=494,
        )
        fb.setupPost(underlinePosition=-220, underlineThickness=96)
        fb.setupMaxp()
        f = fb.font
        f["head"].fontRevision = float(version)
        f["head"].created = f["head"].modified = (
            int(os.getenv("SOURCE_DATE_EPOCH", "1797033600")) + 2082844800
        )
        f.recalcTimestamp = False
        fea = [
            "languagesystem DFLT dflt;",
            "languagesystem math dflt;",
            "languagesystem latn dflt;",
        ]
        for tag in ("dtls", "flac", "ss01", "ss02", "ss03", "ss04", "ssty"):
            lines = []
            for n, t in self.feats[tag].items():
                if n not in live:
                    continue
                if isinstance(t, list):
                    lines.append(f"sub {n} from [{' '.join(t)}];")
                else:
                    lines.append(f"sub {n} by {t};")
            if lines:
                fea.extend([f"feature {tag} {{", *lines, f"}} {tag};"])
        addOpenTypeFeaturesFromString(f, "\n".join(fea))

        def variants(v):
            return {n: [(z, scale(a)) for z, a in rows] for n, rows in v.items() if n in live}

        def assemblies(a):
            return {
                n: ([(z, b, scale(c), scale(d), scale(e)) for z, b, c, d, e in rows], scale(ic))
                for n, (rows, ic) in a.items()
                if n in live
            }

        ext = set()
        for v in (self.v, self.h):
            for lst in v.values():
                ext.update(n for n, _ in lst)
        buildMathTable(
            f,
            constants={k: (v if "Percent" in k else scale(v)) for k, v in CONSTANTS.items()},
            italicsCorrections={n: scale(g.ic) for n, g in self.g.items() if g.ic},
            topAccentAttachments={
                n: scale(g.accent) for n, g in self.g.items() if g.accent is not None
            },
            extendedShapes=ext & live,
            mathKerns={
                n: {
                    side: ([scale(x) for x in heights], [scale(x) for x in vals])
                    for side, (heights, vals) in g.kern.items()
                }
                for n, g in self.g.items()
                if g.kern
            },
            minConnectorOverlap=40,
            vertGlyphVariants=variants(self.v),
            horizGlyphVariants=variants(self.h),
            vertGlyphAssembly=assemblies(self.va),
            horizGlyphAssembly=assemblies(self.ha),
        )
        out = ROOT / "fonts" / f"{ps}.otf"
        out.parent.mkdir(exist_ok=True)
        f.save(out)
        print(
            out.name,
            len(self.c),
            "characters",
            len(self.g),
            "glyphs",
            out.stat().st_size,
            "bytes",
            flush=True,
        )
        print(Counter(g.origin.split(" /")[0] for g in self.g.values()))
        reverse = defaultdict(list)
        for u, n in sorted(self.c.items()):
            reverse[n].append(f"U+{u:04X}")
        with open(ROOT / "glyphs.tsv", "w", encoding="utf8", newline="") as fp:
            wr = csv.writer(fp, delimiter="\t", lineterminator="\n")
            wr.writerow(
                ("gid", "unicode", "glyph", "source", "advance", "italic correction", "accent x")
            )
            for i, (n, g) in enumerate(self.g.items()):
                wr.writerow(
                    (
                        i,
                        " ".join(reverse[n]),
                        n,
                        g.origin,
                        scale(g.width),
                        scale(g.ic),
                        "" if g.accent is None else scale(g.accent),
                    )
                )


CONSTANTS = dict(
    ScriptPercentScaleDown=71,
    ScriptScriptPercentScaleDown=55,
    DelimitedSubFormulaMinHeight=1430,
    DisplayOperatorMinHeight=1380,
    MathLeading=160,
    AxisHeight=AXIS,
    AccentBaseHeight=523,
    FlattenedAccentBaseHeight=701,
    SubscriptShiftDown=259,
    SubscriptTopMax=365,
    SubscriptBaselineDropMin=165,
    SuperscriptShiftUp=440,
    SuperscriptShiftUpCramped=353,
    SuperscriptBottomMin=128,
    SuperscriptBaselineDropMax=258,
    SubSuperscriptGapMin=162,
    SuperscriptBottomMaxWithSubscript=382,
    SpaceAfterScript=41,
    UpperLimitGapMin=132,
    UpperLimitBaselineRiseMin=345,
    LowerLimitGapMin=139,
    LowerLimitBaselineDropMin=652,
    StackTopShiftUp=474,
    StackTopDisplayStyleShiftUp=757,
    StackBottomShiftDown=393,
    StackBottomDisplayStyleShiftDown=713,
    StackGapMin=162,
    StackDisplayStyleGapMin=293,
    StretchStackTopShiftUp=799,
    StretchStackBottomShiftDown=590,
    StretchStackGapAboveMin=88,
    StretchStackGapBelowMin=88,
    FractionNumeratorShiftUp=510,
    FractionNumeratorDisplayStyleShiftUp=706,
    FractionDenominatorShiftDown=434,
    FractionDenominatorDisplayStyleShiftDown=697,
    FractionNumeratorGapMin=84,
    FractionNumDisplayStyleGapMin=159,
    FractionRuleThickness=RULE,
    FractionDenominatorGapMin=84,
    FractionDenomDisplayStyleGapMin=159,
    SkewedFractionHorizontalGap=341,
    SkewedFractionVerticalGap=65,
    OverbarVerticalGap=133,
    OverbarRuleThickness=RULE,
    OverbarExtraAscender=50,
    UnderbarVerticalGap=133,
    UnderbarRuleThickness=RULE,
    UnderbarExtraDescender=50,
    RadicalVerticalGap=89,
    RadicalDisplayStyleVerticalGap=143,
    RadicalRuleThickness=RULE,
    RadicalExtraAscender=56,
    RadicalKernBeforeDegree=59,
    RadicalKernAfterDegree=-330,
    RadicalDegreeBottomRaisePercent=58,
)
