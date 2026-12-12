#let face = "Comic Sans Math"
#let navy = rgb("191950")
#let blue = rgb("194ddd")
#let green = rgb("007c66")
#let pink = rgb("cd1760")
#let red = rgb("d52922")
#let purple = rgb("7135ba")
#let gold = rgb("ffdc37")
#let paper = rgb("fffefa")
#let ruling = rgb("dce9fa")
#let rule-red = rgb("ffb1b2")
#let paint(word,sz) = box({
  set text(size:sz,top-edge:"cap-height",bottom-edge:"baseline")
  let colors=(pink,blue,green,purple,red,navy)
  let ang=(-5deg,4deg,0deg,-4deg,6deg,1deg)
  for (i,c) in word.clusters().enumerate() {
    if c==" " {h(.32em)} else {
      box(rotate(ang.at(calc.rem(i,6)),text(fill:colors.at(calc.rem(i,6)))[#c]))
      h(.014em)
    }
  }
})
#let sun(sz:44pt)=box(width:sz,height:sz)[
  #place(center+horizon,rotate(13deg, polygon(fill:gold, stroke: 1.15pt+navy, ..range(20).map(i=>{
    let radius=if calc.even(i){.497}else{.383}
    (sz*(.5+radius*calc.cos(i*18deg)),sz*(.5+radius*calc.sin(i*18deg)))
  }))))
  #place(center+horizon,dy:sz*.02,rotate(15deg,text(fill:navy,size:sz*.45)[#box(rotate(90deg,[:)]))]))
]
#let bg(hh:660pt,ww:502pt,mar:43pt)={
  for k in range(1,calc.floor(hh/21pt)+1) {
    place(top+left,dy:k*21pt,line(length:ww,stroke:.42pt+ruling))
  }
  place(top+left,dx:mar,line(end:(0pt,hh),stroke:.65pt+rule-red))
  for k in (0.13,0.5,0.87) {
    place(top+left,dx:mar*.33,dy:hh*k,circle(radius:4.7pt,fill:rgb("ece9e1"),stroke:.5pt+rgb("d1cec6")))
  }
}
#let setup(body)={
  set text(font:face,size:12pt,fill:navy,fallback:false)
  set par(leading:.66em)
  show math.equation:set text(font:face,fallback:false)
  show math.equation.where(block:true):set block(above:.58em,below:.58em)
  body
}
#let sheet(n,topic)={
  grid(columns:(1fr,auto),text(size:10pt,fill:blue)[Math club / #topic],text(size:10pt,fill:pink)[#n of 6])
  v(18pt)
}
#let eq(sz,body,col:navy,fun:false)={
  set text(size:sz,fill:col,stylistic-set:if fun {4} else {()})
  align(center,body)
}
#let tag(body,col:pink) = align(center,text(size:10pt,fill:col,body))
#let section(s)={
  align(center,paint(s,25pt))
  v(9pt)
}
#let sticker(t,rot:-3deg)=align(center,rotate(rot,box(inset:(x:10pt,y:4pt),fill:gold,stroke:.8pt+navy,text(size:11pt,fill:navy,t))))
