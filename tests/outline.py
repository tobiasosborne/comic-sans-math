# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Comic Sans Math contributors.

"""Use the system FontForge Python bindings, independent of the builder."""

import fontforge

font = fontforge.open("fonts/ComicSansMath-Regular.otf")
errors = {}
for glyph in font.glyphs():
    code = glyph.validate(True)
    if code:
        errors[glyph.glyphname] = code
assert not errors, errors
print("FontForge validated every glyph without outline errors.")
