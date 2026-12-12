#import "paper.typ": *
#set document(title:"Comic Sans Math",description:"Math club notebook. Six type specimens.")
#set page(width:502pt,height:660pt,margin:(left:61pt,right:35pt,top:32pt,bottom:32pt),fill:paper,background:bg())
#show: setup
#let ket(x) = $lr(∣ #x ⟩)$
#let braket(x,y) = $lr(⟨ #x ∣ #y ⟩)$
#sheet(1,[After school])
#v(6pt)
#align(center,paint("Comic Sans",55pt))
#v(9pt)
#align(center,paint("Math",67pt))
#place(top+right,dx:-16pt,dy:119pt,sun(sz:65pt))
#v(1fr)
#sticker[Please show all your working!]
#v(1fr)
#eq(29pt,col:blue,fun:true)[$ integral_0^infinity e^(-x^2) dif x = sqrt(pi)/2 $]
#v(.25fr)
#eq(22pt,col:green)[$ sum_(n=0)^infinity (i theta)^n/(n!) = cos theta + i sin theta $]
#v(.5fr)
#eq(29pt,col:purple,fun:true)[$ e^(i pi) + 1 = 0 $]
#v(1fr)
#align(center,rotate(-3deg,text(size:18pt,fill:red)[#underline(stroke:1.2pt+red)[10/10]   Excellent use of imaginary numbers!]))
#v(1fr)
#tag(col:navy)[OpenType math / Typst / LuaLaTeX / XeLaTeX]
#pagebreak()
#sheet(2,[Quantum mechanics])
#section("No photocopying!")
#v(8pt)
Suppose a machine could copy every pure quantum state.
It takes a state $ket(psi)$ and a blank register $ket(0)$ and
uses a fixed unitary operator $U$. For any two normalised
inputs it must do both jobs below.
#v(4pt)
#eq(16pt,col:blue)[$
 U (ket(psi) ⊗ ket(0)) &= ket(psi) ⊗ ket(psi), \
 U (ket(phi) ⊗ ket(0)) &= ket(phi) ⊗ ket(phi).
$]
#v(1fr)
A unitary preserves inner products. Let $c = braket(psi,phi)$.
Taking the inner product of the two lines gives
#eq(19pt,col:green)[$ c = c^2. $]
So the inputs have to be identical or orthogonal.
Try the two states
#eq(17pt,col:purple)[$ ket(0) quad "and" quad ket(+) = frac(ket(0)+ket(1),sqrt(2)). $]
Their overlap is $1/sqrt(2)$, which is neither zero nor one.
The machine cannot copy both.
#v(1fr)
#sticker[One counterexample is enough.]
#v(1fr)
#tag[The no-cloning theorem / twelve-point text]
#pagebreak()
#sheet(3,[Handwriting])
#section("All the letters")
#let caps=$A B C D E F G H I J K L M N O P Q R S T U V W X Y Z$
#let lower=$a b c d e f g h i j k l m n o p q r s t u v w x y z$
#tag[Upright and sloping]
#eq(18pt)[$ upright(#caps) $ $ #lower $]
#v(1fr)
#tag[Greek and friends]
#eq(18pt,col:blue)[$ Alpha Beta Gamma Delta Epsilon Zeta Eta Theta Iota Kappa Lambda Mu Nu Xi Omicron Pi Rho Sigma Tau Upsilon Phi Chi Psi Omega $
$ alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi psi omega $
$ epsilon.alt quad theta.alt quad kappa.alt quad pi.alt quad rho.alt quad sigma.alt quad phi.alt $]
#v(1fr)
#tag[Fat marker]
#eq(19pt)[$ bold(upright(A B C D X Y Z)) quad bold(a b f g x y z alpha beta pi) $]
#v(1fr)
#tag[Outline marker]
#eq(16pt,col:green)[$ bb(#caps) $ $ bb(#lower) $ $ bb(0 1 2 3 4 5 6 7 8 9) quad ℼ ℽ ℾ ℿ ⅀ ⅅ ⅆ ⅇ ⅈ ⅉ $]
#v(1fr)
#tag[Best cursive]
#eq(17pt,col:purple)[$ cal(#caps) $ $ cal(#lower) $]
#pagebreak()
#sheet(4,[The stretchy stuff])
#section("Room to grow")
#v(5pt)
#eq(17pt,col:blue)[$
 sqrt(2+sqrt(2+sqrt(2))) = 2 cos(pi/16) $]
#v(1fr)
#eq(16pt)[$
 abs(det mat(a,b;c,d)) = abs(a d-b c)
 quad |x|=cases(x &"if " x >= 0,-x &"if " x<0) $]
#v(1fr)
#eq(16pt,col:green)[$
 cal(H) = limits(⊕)_(j=1)^n V_j quad quad
 norm(v)_2 = (sum_(j=1)^n abs(v_j)^2)^(1/2) $]
#v(1fr)
#eq(15pt,col:purple)[$
 hat(f) quad tilde(g) quad arrow(v) quad dot(x) quad dot.double(q) quad hat(A B C) quad tilde(V+W) $
$ underbrace(V ⊗ dots.h.c ⊗ V,n " factors") quad overbrace(x_1 + dots.h.c + x_n,n " terms") $]
#v(1fr)
#eq(16pt)[$
 lr({ mat(a_1;a_2;a_3;a_4;a_5) })
 quad quad sqrt(1 + 1/(1+1/(1+1/(1+x^2)))) quad quad
 lr([mat(1,0,0;0,1,0;0,0,1)]) $]
#pagebreak()
#sheet(5,[Tiny writing])
#section("Squint test")
#for sz in (7,8,9,10,11,12,14,16,18) {
  grid(columns:(38pt,1fr,auto),align:(left+horizon,left+horizon,right+horizon),
    text(fill:pink,size:9pt)[#sz pt], text(size:sz*1pt)[$f(x_i) = a_i x_i^2 + b_i x_i + c_i$],
    text(size:sz*1pt,fill:blue)[$e^(i theta) = cos theta + i sin theta$])
  v(1fr)
}
#eq(16pt)[$ a_(i_j)^(n+1) quad T_i^j quad P(A ∣ B) quad x_i^2+y_i^2 quad bb(R)^(n times m) $]
#v(1fr)
#eq(20pt,col:green)[$ (1+x)^n = sum_(k=0)^n binom(n,k) x^k $]
#v(1fr)
#tag[Try printing this sheet at actual size.]
#pagebreak()
#sheet(6,[Extra credit])
#section("Sticker day")
#v(8pt)
#tag[Regular]
#eq(38pt)[$ i j quad 0 quad infinity quad e^(i pi) = -1 $]
#v(1fr)
#tag[Stylistic set 04]
#eq(38pt,col:purple,fun:true)[$ i j quad 0 quad infinity quad e^(i pi) = -1 $]
#v(1fr)
#eq(19pt,col:blue,fun:true)[$
 integral_0^infinity x^n e^(-x) dif x = n!, quad n in bb(Z)_(>=0)
$]
#v(1fr)
#eq(25pt,col:green,fun:true)[$ sum_(j=0)^infinity i^j/(j!) = e^i $]
#v(1fr)
#align(center,sun(sz:60pt))
#v(1fr)
#sticker(rot:3deg)[Gold star for finishing the problem set.]
