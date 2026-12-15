"""Spacing controls, invisible math operators and the missing-glyph flag."""

from ink import Ink
from marker import dab, pen


def install(b):
    widths = {
        0x00A0: b[" "].width,
        0x2000: 500,
        0x2001: 1000,
        0x2002: 500,
        0x2003: 1000,
        0x2004: 1000 / 3,
        0x2005: 250,
        0x2006: 1000 / 6,
        0x2007: b["0"].width,
        0x2008: b["."].width,
        0x2009: 125,
        0x200A: 62.5,
        0x202F: 125,
        0x205F: 2000 / 9,
    }
    for u, width in widths.items():
        b.set(chr(u), Ink(), width, "Marker / space")
    for u in (0x200B, 0x200C, 0x200D, 0x2061, 0x2062, 0x2063, 0x2064):
        b.set(chr(u), Ink(), 0, "Marker / invisible control")

    frame = pen("M76 679 Q284 696 547 687 L553 12 Q314 2 72 8 Z", 57)
    hook = pen("M203 462 C207 623 471 567 410 447 C377 386 302 402 305 292", 65)
    b.set(".notdef", frame + hook + dab(305, 162, 46), 626, "Marker / missing glyph")
