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
roundhand = lookup("ss01").mapping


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
    if n in roundhand and ch.isupper():
        # Both weights retain their loops, without pinholes at tight turns.
        count = 2 if ch == "B" else int(ch in "ADJLOPQRY")
        check(n, count)
        check(roundhand[n], count + int(ch in "AGLQVW"))
        for gn in (n, roundhand[n]):
            parts = list(read(s, gn).parts())
            assert sum(t.area() > 0 for t in parts) == 1, gn
            assert all(abs(t.area()) > 4 * 1500 for t in parts), gn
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
# The IPA has multiple turned letters and small loops. Count the holes
# after export, including the two optical sizes of each modifier tack.
one = "ɐɑɒɓɕɖɗɘəɚɞɠɡɣɤɬɶɷʀʁʆʉʑʓʘʚʝʠʣʤʨᴀᶁᶛʶˠ˚"
two = "ɵɸʙʥ"
for u, n in cmap.items():
    if 0x250 <= u <= 0x2FF or 0x1D00 <= u <= 0x1DFF:
        check(n, 2 if chr(u) in two else int(chr(u) in one))
        assert all(-p.area() >= 6000 for p in read(s, n).parts() if p.area() < 0), n
for ch in "˔˕":
    assert len(scripts[cmap[ord(ch)]]) == 2
    for n in scripts[cmap[ord(ch)]]:
        check(n, 0)
check(cmap[0x221E], 2)
# The two joined squares must retain a visible opening at their overlap.
joined = cmap[0x29C9]
check(joined, 3)
assert all(min(part.width, part.height) > 200 for part in read(s, joined).parts())
for ch in "⨢⨲⨳":
    check(cmap[ord(ch)], 1)
print(
    f"Counter topology checked for {len(checked)} drawings in the text, script and scriptscript sizes."
)
assert not errors, errors[:40]
