// The same words, joins and scripts in both mathematical writing hands.
#set page(width: 556pt, height: auto, margin: 28pt, fill: rgb("#fffdf8"))
#set text(font: "Comic Sans Math", size: 12pt, fill: rgb("#181b36"), fallback: false)
#show math.equation: set text(font: "Comic Sans Math", fallback: false)
#text(size: 23pt)[Calligraphic capitals]
#h(1fr)
#text(size: 11pt, fill: rgb("#475785"))[Math club / Handwriting]
#v(13pt)
#for alt in (false, true) {
  for wt in (false, true) {
    line(length: 100%, stroke: 0.6pt + rgb("#b4cde8"))
    let hand = if alt { "Roundhand · ss01" } else { "Chancery · default" }
    let weight = if wt { "Bold" } else { "Regular" }
    text(fill: rgb("#187863"))[#hand #h(1fr) #weight]
    let chars = if wt { "𝓐𝓑𝓒𝓓𝓔𝓕𝓖𝓗𝓘𝓙𝓚𝓛𝓜𝓝𝓞𝓟𝓠𝓡𝓢𝓣𝓤𝓥𝓦𝓧𝓨𝓩" } else { "𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐ𝒥𝒦ℒℳ𝒩𝒪𝒫𝒬ℛ𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵" }
    let style = if alt { 1 } else { none }
    v(6pt)
    grid(columns: (1fr,) * 13, align: center, row-gutter: 13pt,
      ..chars.clusters().map(c => text(size: 30pt, stylistic-set: style, c)))
    v(7pt)
    text(size: 15pt, stylistic-set: style)[
      #if wt {
        $ 𝓗 = 𝓗_A ⊗ 𝓗_B quad 𝓛(𝓗) quad 𝓕(x) quad 𝓝(0,1) quad 𝓐 subset 𝓑 $
      } else {
        $ cal(H) = cal(H)_A ⊗ cal(H)_B quad cal(L)(cal(H)) quad cal(F)(x) quad cal(N)(0,1) quad cal(A) subset cal(B) $
      }
    ]
    v(6pt)
  }
}
