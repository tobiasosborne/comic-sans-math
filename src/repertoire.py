"""Unicode coverage and stable glyph names for the project.

The ranges specify a coverage contract. Every entry needs an explicit drawing
or a spacing definition before export. AMS assigns its private slots separately.
"""

from fontTools.agl import UV2AGL


RANGES = """
0020-007E 00A0-0180 0188 0190 0192 0195 0199-019B 019E 01A0-01A1 01A5 01AA-01AB 01AD 01AF-01B0
01B5 01BA-01BB 01BE 01C0-01C3 01DE-01DF 01F0 01FA-01FF 0218-021B 0221 0228-0229 0234-0237
0250-02E9 02EC-02ED 02F7 0300-033F 0346-0347 034C-034D 0359 035C 0360-0362 037E 0384-038A 038C
038E-03A1 03A3-03CE 03D0-03D2 03D5-03D6 03D8-03E1 03F0-03F1 03F4-03F6 0428 0448 05D0-05D3 1D00
1D07 1D1C 1D81 1D84-1D85 1D8A 1D8D-1D8E 1D98 1D9B 1DA3 1E00-1EF9 2000-200D 2010-2022 2025-2026
202F-203C 203E 2040 2043-2044 2047 204B-2052 2057 205F 2061-2064 2070-2071 2074-208E 20A3-20A4
20A7 20AB-20AC 20B9-20BA 20BD 20D0-20DF 20E1 20E4-20F0 2100-214F 2153-215E 2190-23FF 2422-2423
2460-2500 2502 2506 2508 250A 250C 2510 2514 2518 251C 2524 252C 2534 253C 2550-256C 2571-2572
2580 2584 2588 258C 2590-2593 25A0-26FF 2702 2709 2713 2720 272A 2736 273D 2772-2773 2776-2793
279B 27C0-27FF 2900-2AFF 2B12-2B4C 2B50-2B54 3008-3009 3012 3030 306E 1D400-1D454 1D456-1D49C 1D49E-1D49F
1D4A2 1D4A5-1D4A6 1D4A9-1D4AC 1D4AE-1D4B9 1D4BB 1D4BD-1D4C3 1D4C5-1D505 1D507-1D50A 1D50D-1D514
1D516-1D51C 1D51E-1D539 1D53B-1D53E 1D540-1D544 1D546 1D54A-1D550 1D552-1D6A5 1D6A8-1D7CB
1D7CE-1D7FF 1EEF0-1EEF1
"""

# Most text names follow the Adobe Glyph List. Use Unicode names for math
# symbols, including Delta, Omega and mu where legacy aliases are ambiguous.
AGL = """
0020-007E 00A1-00AC 00AE-00B1 00B4 00B6-00B8 00BA-0121 0124-0135 0138-013A 013D-0144 0147-0155
0158-015D 0160-0161 0164-017F 01A0-01A1 01AF-01B0 01FA-01FF 02C6-02C7 02D8-02DD 0384-038A 038C
038E-0393 0395-03A1 03A3-03A8 03AA-03BB 03BD-03C1 03C3-03CE 1E80-1E85 1EF2-1EF3 2012-2014
2017-201E 2020-2022 2025-2026 2030 2032-2033 2039-203A 203C 2044 20AC 2122 212E 2153-2154
215B-215E 2202
"""


def codepoints(spec):
    for item in spec.split():
        first, _, last = item.partition("-")
        yield from range(int(first, 16), int(last or first, 16) + 1)


def repertoire():
    return codepoints(RANGES)


NAMES = {u: UV2AGL[u] for u in codepoints(AGL)}
NAMES.update(
    {
        0x00B2: "twosuperior",
        0x00B3: "threesuperior",
        0x00B9: "onesuperior",
        0x0122: "Gcommaaccent",
        0x0123: "gcommaaccent",
        0x0136: "Kcommaaccent",
        0x0137: "kcommaaccent",
        0x013B: "Lcommaaccent",
        0x013C: "lcommaaccent",
        0x0145: "Ncommaaccent",
        0x0146: "ncommaaccent",
        0x0156: "Rcommaaccent",
        0x0157: "rcommaaccent",
        0x2070: "zerosuperior",
        0x2074: "foursuperior",
        0x2075: "fivesuperior",
        0x2076: "sixsuperior",
        0x2077: "sevensuperior",
        0x2078: "eightsuperior",
        0x2079: "ninesuperior",
        0x207D: "parenleftsuperior",
        0x207E: "parenrightsuperior",
        0x207F: "nsuperior",
        0x2080: "zeroinferior",
        0x2081: "oneinferior",
        0x2082: "twoinferior",
        0x2083: "threeinferior",
        0x2084: "fourinferior",
        0x2085: "fiveinferior",
        0x2086: "sixinferior",
        0x2087: "seveninferior",
        0x2088: "eightinferior",
        0x2089: "nineinferior",
        0x208D: "parenleftinferior",
        0x208E: "parenrightinferior",
        0x2673: "recyclingtype1plastics",
        0x2674: "recyclingtype2plastics",
        0x2675: "recyclingtype3plastics",
        0x2676: "recyclingtype4plastics",
        0x2677: "recyclingtype5plastics",
        0x2678: "recyclingtype6plastics",
        0x2679: "recyclingtype7plastics",
        0x267F: "car",
        0x26BF: "key",
    }
)


def glyph_name(i):
    return NAMES.get(i, f"uni{i:04X}" if i <= 65535 else f"u{i:05X}")
