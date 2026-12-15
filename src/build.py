import ams
import classroom
import cursive
import extras
import fences
import fraktur
import hands
import operators
import scribbles
import stretch
import textmarks
from book import Book

b = Book()
hands.install(b)
operators.install(b)
scribbles.install(b)
fences.install(b)
stretch.install(b)
cursive.install(b)
fraktur.install(b)
extras.install(b)
classroom.install(b)
textmarks.install(b)
ams.install(b)
b.export()
