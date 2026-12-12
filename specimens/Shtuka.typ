#import "paper.typ": *

#set document(title: "Which primes can skip class?", description: "An illustrated note on the absolute shtuka gauntlet, G0.6 and G6. Comic Sans Math.")
#set page(width: 534pt, height: 456pt,
  margin: (left: 52pt, right: 27pt, top: 21pt, bottom: 23pt),
  fill: paper, background: bg(hh: 456pt, ww: 534pt, mar: 36pt))
#show: setup
#set text(size: 12.5pt, hyphenate: false)
#set par(leading: 5.3pt)
#let repo = "https://github.com/tobiasosborne/absolute-shtuka-gauntlet/blob/072c6d5fe1b45ef032308c5cb1b3fab1833ee1d6/"
#let definition = repo + "gauntlet/DEFINITION.md"
#let report = repo + "gauntlet/G6.md"
#let cite(url, body) = link(url, underline(stroke: .45pt + blue, offset: 2pt, text(fill: blue, body)))
#let heading(num, topic, title) = {
  grid(columns: (1fr, auto), align: horizon,
    text(size: 10pt, fill: blue)[Math club  /  The absolute shtuka gauntlet],
    text(size: 10pt, fill: pink)[#topic #h(8pt) #num])
  v(13pt)
  align(center,paint(title,24pt))
  v(1fr)
}
#let closing(body) = {
  v(1fr)
  text(size: 9.5pt, fill: purple, body)
}
#let pen(body) = text(fill: pink, body)
#let star() = box(width: 148pt, height: 116pt)[
  #let c = (69pt, 57pt)
  #let pt(x,y) = (x*1pt,y*1pt)
  #for (x,y,dx,dy,name) in (
    (19,26,-9,-14,[$z_2$]),(64,13,-6,-16,[$z_3$]),
    (119,21,5,-7,[$z_5$]), (132,63,5,-4,[$z_7$]),
    (99,103,7,-4,[$z_p$]), (8,86,-2,7,[real])) {
      let col = if x == 8 {purple} else {blue}
      let d = pt(x,y)
      let along(t) = (c.at(0)+(d.at(0)-c.at(0))*t,c.at(1)+(d.at(1)-c.at(1))*t)
      place(top+left,line(start:c,end:d,stroke:1.13pt+col))
      let a = calc.atan2(x - 69, y - 57)
      let tip = along(.47)
      for sign in (-1,1) {
        let angle = a+sign*27deg
        place(top+left,line(start:tip,end:(tip.at(0)+6pt*calc.cos(angle),tip.at(1)+6pt*calc.sin(angle)),stroke:1.3pt+col))
      }
      place(top+left,dx:d.at(0)-2.5pt,dy:d.at(1)-2.5pt,circle(radius:2.5pt, fill:col))
      place(top+left,dx:d.at(0)+dx*1pt,dy:d.at(1)+dy*1pt,text(fill:col,size:10pt,name))
  }
  #place(top+left,dx:65.3pt,dy:53.3pt,circle(radius:3.7pt, fill:pink))
  #place(top+left,dx:57pt,dy:62pt,text(size:12pt,fill:pink)[$o$])
  #place(top+left,dx:117pt,dy:77pt,text(size:13pt,fill:blue)[$dots.h$])
]

#heading("01", [Working definition  /  G0.6], "An absolute shtuka")
#pen[The proposal.] Start with a Weil-type space $W$ of normed test rings over
$op("Spec")(bb(Z))$. A shtuka over $S$ is a vector bundle on the proposed
$S times W$, equivariant for the norm-rescaling action of $bb(R)_(>= 1)$,
with zeros and poles allowed along finitely many legs.
#v(1fr)
#pen[At one prime.] On a bounded prism $(A,I)$ with Frobenius $phi$, take a finite
projective $A$-module $M$. Off the leg $I$, specify an isomorphism $F: phi^* M arrow.r M$. For integer bounds $a <= b$, require
#eq(16pt, col:blue)[$ I^b M subset.eq F(phi^* M) subset.eq I^a M quad "in" quad M[1 slash I]. $]
These data must agree under base change on all test prisms and satisfy the
cocycle condition. This is the crystal requirement.
#v(1fr)
#grid(columns:(148pt,1fr),gutter:16pt,align:horizon,
  star(),[
    #pen[The test below.] Pass to the coarse Berkovich star
    $cal(M)(bb(Z))$. The centre $o$ is the trivial norm.
    Each prime has a branch ending at a fixed point $z_p$ over $bb(F)_p$.
    In log time $u >= 0$, the flow is
    #eq(15pt,col:green)[$ T_u(N) = N^(e^(-u)). $]
    Every neighbourhood of $o$ contains all but finitely many branches in full.
  ])
#closing[#cite(definition)[G0.6, §§1.1 and 2.1–2.2]  /  A working proposal. The global space remains conjectural.]

#pagebreak()
#heading("02", [Theorem  /  G6], "What the centre hears")
On the star take a rank-two complex bundle without legs. Require jointly
continuous linear isomorphisms $P(u,y): E_y arrow.r E_(T_u y)$ with
$P(0,y)=1$ and the transport law
#eq(16pt,col:blue)[$ P(u+v,y) = P(v,T_u y) P(u,y). $]
#v(1fr)
Prescribe $P(u,o)=e^(u A)$ with $A=op("diag")(nu,-nu)$ in a central frame.
At each good prime prescribe a semisimple return class
$R_p=P(log p,z_p)$ with eigenvalues $alpha_p,beta_p$ and $abs(alpha_p beta_p)=1$.
Only finitely many primes may be left unspecified.
#v(1fr)
#eq(17pt,col:purple)[$ theta_p = (log max(abs(alpha_p),abs(beta_p)))/(log p), quad d = abs(Re nu). $]
#v(1fr)
#align(center,box(fill:rgb("fff0a7"),inset:(x:11pt,y:7pt),radius:3pt)[
  #text(size:16pt)[$ "Such a bundle exists" quad arrow.l.r.double.long quad theta_p limits(arrow.r)_(p -> infinity) d. $]
])
#v(1fr)
#pen[Try to break it.] Set $A=0$ and let each prime choose $R_p=+I$ or
$-I$ independently. Every choice passes. Continuity detects growth,
yet even infinitely many unruly minus signs get full marks.
#closing[#cite(report)[G6, §1]  /  Fixed ends, rank two. The test decides existence for return classes up to conjugacy.]

#pagebreak()
#heading("03", [Proof  /  Necessity], "One clock for every prime")
#pen[The trap.] The points $z_p$ converge to $o$, but the times $L_p=log p$
grow without bound. Continuity alone cannot compare the transports at
those moving times. Instead, read every clock at time one.
#v(1fr)
Let $rho$ denote spectral radius. At any fixed point $y$, put $C(t)=P(t,y)$.
The transport law gives a semigroup. For integers $m >= 0$ and $n >= 1$,
#eq(16pt,col:blue)[$ C(m slash n)^n = C(1)^m quad arrow.r.double quad
  rho(C(m slash n)) = rho(C(1))^(m slash n). $]
The equality on the right extends to every real $t >= 0$ by continuity.
Apply this at the fixed point $z_p$ and time $L_p$. The return has spectral radius $max(abs(alpha_p),abs(beta_p))$, so
#v(.6fr)
#eq(17pt,col:green)[$ theta_p = (log rho(R_p))/L_p = log rho(P(1,z_p)). $]
#v(.6fr)
In a local frame near $o$, the time-one matrices converge. Their spectral
radii converge too, independently of the choice of frame. Thus
#eq(17pt,col:purple)[$ theta_p arrow.r log rho(P(1,o)) = log rho(e^A) = abs(Re nu). $]
#closing[#cite(report)[G6, §1]  /  This short proof uses fixed endpoints. It need not work on a moving end circle.]

#pagebreak()
#heading("04", [Proof  /  Sufficiency], "Where the phases went")
#set text(size: 11.8pt)
#set par(leading: 4.5pt)
Let $theta_p -> d$. Order the entries $a_j$ of $A$ by decreasing real part,
the roots $mu_(p,j)$ by decreasing modulus. With the principal log, set
#eq(15pt,col:blue)[$ b_(p,j) = a_j + frac(op("Log")(mu_(p,j) e^(-L_p a_j)), L_p),
 quad B_p = op("diag")(b_(p,1), b_(p,2)). $]
The real errors are $plus.minus (theta_p-d)$ and the arguments lie in $(-pi,pi]$. Thus
#eq(15pt,col:green)[$ e^(L_p B_p) tilde.op R_p, quad
  norm(B_p-A) <= abs(theta_p-d) + pi/L_p arrow.r 0. $]
#v(1fr)
#pen[Glue the rays.] Use $B_p=A$ at omitted primes. On the trivial bundle
put $H=A$ at $o$ and on the real branch. On each finite branch set
#eq(14.5pt,col:blue)[$ H(abs(dot.op)_p^t)= A+min(t,1)(B_p-A), quad H(z_p)=B_p. $]
On each ray $H -> A$ as $t -> 0$. The bound $norm(H-A) <= norm(B_p-A)$ holds on the entire branch, so $H$ is continuous at $o$. Put
#eq(14pt,col:purple)[$ P(u,y)=exp lr((integral_0^u H(T_s y) dif s)). $]
This varies continuously. Diagonal matrices commute, so splitting the integral gives the transport law. The fixed points give the prescribed data.
#closing[#cite(report)[G6, §1]  /  With $A=0$, a speed of $pi slash log p$ buys the whole half-turn to $-I$.]
