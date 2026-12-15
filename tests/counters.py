"""Count actual counters, including those preserved in dotless and script output."""

import string
import sys
import unicodedata as ud
from pathlib import Path

from fontTools.ttLib import TTFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ink import read

font = TTFont("fonts/ComicSansMath-Regular.otf")
s = font.getGlyphSet()
cmap = font.getBestCmap()
features = font["GSUB"].table


def lookup(tag):
    entry = next(r for r in features.FeatureList.FeatureRecord if r.FeatureTag == tag)
    return features.LookupList.Lookup[entry.Feature.LookupListIndex[0]].SubTable[0]


scripts = lookup("ssty").alternates
dots = lookup("dtls").mapping


def check(n, expected):
    shapes = list(read(s, n).parts())
    actual = sum(q.area() < 0 for q in shapes)
    if actual != expected:
        errors.append((n, expected, actual))
    checked.add(n)


checked = set()
errors = []
for u, n in cmap.items():
    ch = ud.normalize("NFKC", chr(u))
    if len(ch) != 1 or ch not in string.ascii_letters + string.digits:
        continue
    if "FRAKTUR" in ud.name(chr(u), "") or chr(u) in "ℭℌℑℜℨ":
        count = 2 if ch in "BDQ" else int(ch in "AOPRabdegkopq")
        assert len(scripts[n]) == 2
        for gn in [n] + scripts[n]:
            check(gn, count)
            if ch in "ij":
                check(dots[gn], 0)
        continue
    if not (
        u < 128
        or 0x1D400 <= u < 0x1D49C
        or u == 0x210E
        or 0x1D5A0 <= u <= 0x1D6A3
        or 0x1D7CE <= u <= 0x1D7FF
        or (0x1D538 <= u <= 0x1D59F and "DOUBLE-STRUCK" in ud.name(chr(u), ""))
        or chr(u) in "ℂℍℕℙℚℝℤ"
    ):
        continue
    count = 2 if ch in "B8" else int(ch in "ADOPQRabdegopq0469")
    bb = "DOUBLE-STRUCK" in ud.name(chr(u), "")
    for gn in [n] + scripts.get(n, []):
        check(gn, count + 1 + int(ch in "ij") if bb else count)
        if ch in "ij":
            check(dots[gn], int(bb))
check(cmap[0x221E], 2)
print(
    f"Counter topology checked for {len(checked)} drawings in the text, script and scriptscript sizes."
)
assert not errors, errors[:40]
