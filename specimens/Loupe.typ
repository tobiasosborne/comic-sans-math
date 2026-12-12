#import "paper.typ": *
#set page(width:520pt,height:296pt, margin:(left:49pt,right:24pt,y:21pt),fill:paper,background:bg(hh:296pt,ww:520pt,mar:34pt))
#show: setup
#let head(label) = {
  grid(columns:(1fr,auto), text(size:11pt,fill:blue)[Math club],text(size:10pt,fill:pink)[#label])
  v(1fr)
}
#head[Extra credit]
#align(center,paint("Comic Sans Math",39pt))
#v(1fr)
#eq(29pt,col:blue,fun:true)[$ integral_0^infinity e^(-x^2) dif x = sqrt(pi)/2 $]
#place(top+right,dx:-23pt,dy:118pt,sun(sz:57pt))
#v(.6fr)
#eq(22pt,col:green,fun:true)[$ sum_(j=0)^infinity i^j/(j!) = e^i quad quad e^(i pi) + 1 = 0 $]
#v(1fr)
#sticker(rot:-2deg)[Please show all your working!]
#pagebreak()
#head[Regular / 01]
#eq(24pt)[$ f(x) = sum_(k=0)^infinity frac(f^((k))(0), k!) x^k $]
#v(1fr)
#eq(18pt,col:purple)[$ integral_(-infinity)^infinity e^(-pi x^2) e^(-2pi i x xi) dif x = e^(-pi xi^2) $]
#v(1fr)
#eq(15pt)[$ bb(N) subset bb(Z) subset bb(Q) subset bb(R) subset bb(C) $]
#pagebreak()
#head[The alphabets]
#eq(21pt)[$ A B C D E F G H I J K L M N O P Q R S T U V W X Y Z $]
#v(1fr)
#eq(24pt,col:blue)[$ a b c d e f g h i j k l m n o p q r s t u v w x y z $]
#v(1fr)
#eq(23pt)[$ alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi psi omega $]
#v(1fr)
#eq(21pt,col:purple)[$ cal(A B C D E F G H I J K L M N O P Q R S T U V W X Y Z) $]
#v(1fr)
#eq(18pt,col:green)[$ bb(B D H M Q R X) quad bb(a b g i j x y) quad bb(0 1 2 3 4 5 6 7 8 9) $]
#pagebreak()
#head[At the end of the marker]
#eq(50pt,col:blue)[$ sum quad integral quad product quad sqrt(pi) $]
#v(1fr)
#eq(46pt,col:purple,fun:true)[$ i j quad 0 quad infinity quad 8 quad bb(g) $]
#v(.5fr)
