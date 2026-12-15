#set page(width: 520pt, height: auto, margin: 28pt, fill: rgb("#fffdf8"))
#set text(font: "Comic Sans Math", size: 13pt, fallback: false, fill: rgb("#191832"))
#show math.equation: set text(font: "Comic Sans Math", fallback: false)
#let heading(label) = {
  v(5pt)
  line(length: 100%, stroke: 0.6pt + rgb("#b4cde8"))
  text(size: 12pt, fill: rgb("#187863"), label)
  v(4pt)
}
#text(size: 23pt)[Letters and sounds]
#h(1fr)
#text(size: 11pt, fill: rgb("#475785"))[Math club / Languages]
#heading[Phonetic contrasts]
#for size in (26pt, 14pt, 10pt) {
  text(size: size)[a ɑ ɐ ɒ o ɔ e ə ɛ ɜ ɚ ɝ i ɪ ɩ ɨ g ɡ ɢ ɣ]
  parbreak()
}
#v(2pt)
#text(size: 16pt)[
  /fəˈnɛtɪks/ #h(14pt) /bɹaʊn/ #h(14pt) /ˈtʃɪldɹən/ #h(14pt) /ˈʃʊɡə/ #h(14pt) /dʒʌmp/
]
#heading[Latin letters and stacked accents]
#text(size: 18pt)[
  Ǻ Æ Ĳ Œ Ð Đ Ŋ Ữ Ħ ǂ Ḿ Ė Ẹ Ị Ḍ Ḷ Ṛ Ṭ Ụ \
  Á À Â Ả Ấ Ầ Ẩ Ẫ Ậ Ắ Ằ Ẳ Ẵ Ặ Ỳ Ỵ Ỷ Ỹ \
  á à â ả ấ ầ ẩ ẫ ậ ắ ằ ẳ ẵ ặ ỳ ỵ ỷ ỹ
]
#v(4pt)
Tiếng Việt · Người Việt viết chữ quốc ngữ. Hà Nội, Đà Nẵng, Huế.
#heading[Greek letters and mathematical variables]
#text(size: 18pt)[Ά Έ Ή Ί Ό Ύ Ώ ΐ ΰ ά έ ή ί ό ύ ώ]
#v(4pt)
Αθήνα · Άνοιξη, Ελλάδα, Ήλιος, Ίριδα, Όλυμπος, Ύδρα, Ώρα.
#v(3pt)
#text(size: 18pt)[$ Γ(α) = integral_0^infinity t^(α-1) e^(-t) dif t quad (α > 0) $]
