import apl
import ams
import arrows
import classroom
import cursive
import diacritics
import enclosed
import extensions
import extras
import fences
import fraktur
import geometry
import hands
import letters
import mathshapes
import operators
import phonetics
import pictograms
import relations
import roundhand
import scribbles
import spacing
import stationery
import stretch
import supplemental
import symbols
import technical
import textmarks
import variants
from book import Book

b = Book()
hands.install(b)
operators.install(b)
scribbles.install(b)
fences.install(b)
stretch.install(b)
cursive.install(b)
roundhand.install(b)
fraktur.install(b)
extras.install(b)
classroom.install(b)
textmarks.install(b)
supplemental.install(b)
relations.install(b)
arrows.install(b)
enclosed.install(b)
extensions.install(b)
diacritics.install(b)
letters.install(b)
spacing.install(b)
stationery.install(b)
variants.install(b)
apl.install(b)
phonetics.install(b)
technical.install(b)
geometry.install(b)
mathshapes.install(b)
symbols.install(b)
pictograms.install(b)
ams.install(b)
b.export()
