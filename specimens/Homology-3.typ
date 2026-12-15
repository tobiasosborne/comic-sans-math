#import "monograph.typ": *
#let EI = math.attach(math.italic("E"), tl: math.upright("I"))
#let EII = math.attach(math.italic("E"), tl: math.upright("II"))
#let HI = $H_upright("I")$
#let HII = $H_upright("II")$
#let ZI = $Z_upright("I")$
#let BI = $B_upright("I")$

#chapter("Spectral Sequences")

Spectral sequences were introduced by Leray #cit("leray"), in work begun
while he was a prisoner of war, in order to compute the cohomology of the
source of a continuous map from the cohomology of its target and its fibres. Their use in topology was established by
Serre #cit("serre"). The algebraic formulation followed here is that of
Cartan and Eilenberg #cit("cartan-eilenberg"). An alternative, by means of
exact couples, is due to Massey #cit("massey") and is outlined in Exercise 8.

A spectral sequence is a procedure of successive approximation. It begins with
objects which can be computed, and it ends, after infinitely many passages to
homology, with the graded pieces of a filtration on the object of interest.
Throughout the chapter $cal(A)$ denotes an abelian category. The reader may
take $cal(A) = Mod_R$, which by #rf("embedding") is no loss of generality in
the proofs. Complexes are cochain complexes, and they are indexed by upper
indices.

#section("Definitions")

#definition(lab: "spectral-sequence")[
  Let $a >= 0$ be an integer. A #dfn("spectral sequence") in $cal(A)$
  starting at $E_a$ consists of
  + objects $E_r^(p,q)$ of $cal(A)$, for all integers $p$ and $q$ and all
    $r >= a$,
  + morphisms $d_r^(p,q): E_r^(p,q) -> E_r^(p+r, q-r+1)$, the
    #dfn("differentials", key: "differential!of a spectral sequence"), such that
    $d_r^(p+r, q-r+1) d_r^(p,q) = 0$, and
  + isomorphisms
    $ E_(r+1)^(p,q) iso ker d_r^(p,q) slash im d_r^(p-r, q+r-1). $
]

For fixed $r$ the objects $E_r^(p,q)$ form the $r$-th
#dfn("page", key: "page of a spectral sequence") of the spectral sequence. The
integer $p + q$ is the #dfn("total degree") of $E_r^(p,q)$. The differential
$d_r$ raises the total degree by $1$ and the index $p$ by $r$. Thus $d_0$
points upwards, $d_1$ points to the right, and $d_r$ for $r >= 2$ points to the
right and downwards, as in Figure 1. Each page is the homology of the one
before it.

#align(center, block(above: 1.3em, below: .4em, breakable: false, {
  set text(size: 8.4pt)
  for r in (1, 2, 3) {
    page-of(r, cols: 4, rows: 4, u: 1.95, caption: $r = #r$)
    if r < 3 { h(3mm) }
  }
}))
#figure-caption[The differentials $d_r: E_r^(p,q) -> E_r^(p+r, q-r+1)$ on the
  pages $E_1$, $E_2$ and $E_3$.]

A spectral sequence is #dfn("bounded", key: "bounded spectral sequence") if
for each $n$ there are only finitely many nonzero objects of total degree $n$
on the page $E_a$, and hence on every page. It is a
#dfn("first quadrant spectral sequence") if $E_a^(p,q) = 0$ unless $p >= 0$ and
$q >= 0$. Let the spectral sequence be bounded and fix $p$ and $q$. For large
$r$ the differential $d_r$ which starts at $E_r^(p,q)$ has target zero, and
the differential which ends at $E_r^(p,q)$ has source zero. Hence
$ E_r^(p,q) iso E_(r+1)^(p,q) iso E_(r+2)^(p,q) iso dots.c $
for large $r$, and this object is denoted by $E_infinity^(p,q)$. In a first
quadrant spectral sequence $E_r^(p,q) = E_infinity^(p,q)$ as soon as
$r > max(p, q + 1)$.

#definition(lab: "convergence")[
  Let $(H^n)_(n in ZZ)$ be a family of objects of $cal(A)$. A bounded spectral
  sequence #dfn("converges", key: "convergence") to $H^*$, in symbols
  $ E_a^(p,q) => H^(p+q), $
  if each $H^n$ has a finite decreasing filtration
  $ H^n = F^s H^n supset F^(s+1) H^n supset dots.c supset F^t H^n = 0 $
  and there are isomorphisms
  $E_infinity^(p,q) iso F^p H^(p+q) slash F^(p+1) H^(p+q)$ for all $p$ and $q$.
]

A convergent spectral sequence therefore determines the graded pieces of
$H^n$, and not $H^n$ itself. The passage from the graded pieces to $H^n$ is
an extension problem in the sense of Section II.4. In the two simplest
situations there is nothing to solve.

#proposition(lab: "collapse")[
  Let $E_2^(p,q) => H^(p+q)$ be a bounded convergent spectral sequence.
  + If $E_2^(p,q) = 0$ for all $q != 0$, then $H^n iso E_2^(n,0)$ for all $n$.
  + If $E_2^(p,q) = 0$ for all $p != 0$, then $H^n iso E_2^(0,n)$ for all $n$.
]
#proof[
  For $r >= 2$ the differential $d_r$ changes $q$ by $1 - r != 0$ and $p$ by
  $r != 0$. In either case every $d_r$ has source zero or target zero, so that
  $E_infinity^(p,q) = E_2^(p,q)$. The filtration of $H^n$ has at most one
  nonzero graded piece, and $H^n$ is isomorphic to it.
]

In this situation the spectral sequence is said to
#dfn("collapse", key: "collapse of a spectral sequence") at $E_2$.

#proposition(name: "Exact Sequence of Low Degree", lab: "five-term")[
  Let $E_2^(p,q) => H^(p+q)$ be a convergent first quadrant spectral sequence.
  There is an exact sequence
  $ 0 -> E_2^(1,0) -> H^1 -> E_2^(0,1) ar(d_2) E_2^(2,0) -> H^2. $
]
#proof[
  No nonzero differential starts or ends at $E_r^(1,0)$ for $r >= 2$, so
  $E_infinity^(1,0) = E_2^(1,0)$. The only possibly nonzero differential at
  $E_r^(0,1)$ or at $E_r^(2,0)$ is $d_2: E_2^(0,1) -> E_2^(2,0)$. Hence
  $ E_happy(infinity)^(0,1) = ker d_2, quad E_infinity^(2,0) = coker d_2. $
  The filtration of $H^1$ gives an exact sequence
  $0 -> E_infinity^(1,0) -> H^1 -> E_infinity^(0,1) -> 0$, and
  $E_infinity^(2,0) = F^2 H^2$ is a subobject of $H^2$. The assertion follows by
  combining these statements.
]

#section("The Spectral Sequence of a Filtered Complex")

A #dfn("filtered complex") is a complex $C$ with a family of subcomplexes
$ dots.c supset F^p C supset F^(p+1) C supset dots.c, quad p in ZZ. $
The filtration is #dfn("bounded", key: "bounded filtration") if for each $n$
there are integers $s <= t$ with $F^s C^n = C^n$ and $F^t C^n = 0$. We put
$gr^p C = F^p C slash F^(p+1) C$. The cohomology of $C$ is filtered by the
subobjects
$ F^p H^n (C) = im(H^n (F^p C) -> H^n (C)). $
We write $Z^n = ker d^n$ and $B^n = im d^(n-1)$, both subobjects of $C^n$.

#theorem(lab: "filtered")[
  Let $C$ be a complex with a bounded filtration. There is a bounded spectral
  sequence, starting at $E_0$, with
  $ E_0^(p,q) = gr^p C^(p+q), quad E_1^(p,q) = H^(p+q) (gr^p C), $
  which converges to the cohomology of $C$ with the filtration defined above:
  $ E_1^(p,q) => H^(p+q) (C). $
]

The proof is a verification, and it occupies the rest of the section. No step
of it is difficult. For $r >= -1$ and all $p$ and $q$ we put
$ A_r^(p,q) = {x in F^p C^(p+q) : d x in F^(p+r) C^(p+q+1)}. $
Thus $A_(-1)^(p,q) = A_0^(p,q) = F^p C^(p+q)$, and
$A_r^(p,q) supset A_(r+1)^(p,q)$. An element of $A_r^(p,q)$ is a cycle modulo
terms which lie $r$ steps deeper in the filtration. For $r >= 0$ we define
#numbered("e-r", $ E_r^(p,q) = A_r^(p,q) slash (d A_(r-1)^(p-r+1, q+r-2) + A_(r-1)^(p+1, q-1)). $)
Both terms of the denominator are contained in $A_r^(p,q)$. We use the modular
law: if $X$, $Y$ and $Z$ are subobjects of some object and $X subset Z$, then
#numbered("modular", $ (X + Y) inter Z = X + (Y inter Z). $)

#proof(of: [#rf("filtered")], qed: false)[
  _Step 1. The differentials._ Let $x in A_r^(p,q)$. Then
  $d x in F^(p+r) C^(p+q+1)$ and $d(d x) = 0$, so that
  $d x in A_r^(p+r, q-r+1)$. Moreover $d$ annihilates
  $d A_(r-1)^(p-r+1, q+r-2)$, and it maps $A_(r-1)^(p+1, q-1)$ onto
  $d A_(r-1)^(p+1, q-1)$, which is the first term in the denominator of
  $E_r^(p+r, q-r+1)$. Hence $d$ induces a morphism
  $ d_r^(p,q): E_r^(p,q) -> E_r^(p+r, q-r+1), $
  and $d_r d_r = 0$ because $d d = 0$.

  _Step 2. The homology of a page._ Let $x in A_r^(p,q)$ represent an element
  of $ker d_r^(p,q)$. Then
  $ d x = d y + z, quad y in A_(r-1)^(p+1, q-1), quad z in A_(r-1)^(p+r+1, q-r). $
  The element $x - y$ lies in $F^p C^(p+q)$, and
  $d(x - y) = z$ lies in $F^(p+r+1) C^(p+q+1)$. Hence
  $x - y in A_(r+1)^(p,q)$. Conversely, if $x in A_(r+1)^(p,q)$, then
  $d x in A_(r-1)^(p+r+1, q-r)$, and $x$ represents an element of the kernel.
  The kernel of $d_r^(p,q)$ is therefore the image of
  $A_(r+1)^(p,q) + A_(r-1)^(p+1, q-1)$ in $E_r^(p,q)$. The image of
  $d_r^(p-r, q+r-1)$ is the image of $d A_r^(p-r, q+r-1)$, which contains
  $d A_(r-1)^(p-r+1, q+r-2)$. Consequently
  $ ker d_r^(p,q) slash im d_r^(p-r, q+r-1) iso (A_(r+1)^(p,q) + A_(r-1)^(p+1, q-1)) / (d A_r^(p-r, q+r-1) + A_(r-1)^(p+1, q-1)). $
  The right hand side is isomorphic to the quotient of $A_(r+1)^(p,q)$ by its
  intersection with the denominator. Since
  $d A_r^(p-r, q+r-1) subset A_(r+1)^(p,q)$, the modular law @modular shows that
  this intersection equals
  $ d A_r^(p-r, q+r-1) + (A_(r-1)^(p+1, q-1) inter A_(r+1)^(p,q)) = d A_r^(p-r, q+r-1) + A_r^(p+1, q-1). $
  Comparing with @e-r, we obtain the isomorphism
  $ E_(r+1)^(p,q) iso ker d_r^(p,q) slash im d_r^(p-r, q+r-1). $

  _Step 3. The first two pages._ For $r = 0$ the denominator in @e-r is
  $d F^(p+1) C^(p+q-1) + F^(p+1) C^(p+q) = F^(p+1) C^(p+q)$, so that
  $E_0^(p,q) = gr^p C^(p+q)$, and $d_0$ is the differential of $gr^p C$. By
  Step 2, $E_1^(p,q) = H^(p+q) (gr^p C)$. Since the filtration is bounded, the
  spectral sequence is bounded.

  _Step 4. Convergence._ Fix $p$ and $q$ and put $n = p + q$. Choose $r$ so
  large that
  $ F^(p+r) C^(n+1) = 0 quad "and" quad F^(p-r+1) C^(n-1) = C^(n-1). $
  The first condition gives
  $ A_r^(p,q) = F^p C^n inter Z^n, quad A_(r-1)^(p+1, q-1) = F^(p+1) C^n inter Z^n, $
  and the second gives $d A_(r-1)^(p-r+1, q+r-2) = F^p C^n inter B^n$. Hence
  #numbered("e-infinity", $ E_infinity^(p,q) = (F^p C^n inter Z^n) / ((F^p C^n inter B^n) + (F^(p+1) C^n inter Z^n)). $)
  On the other hand $F^p H^n (C) = ((F^p C^n inter Z^n) + B^n) slash B^n$, so
  that
  $ (F^p H^n (C)) / (F^(p+1) H^n (C)) iso ((F^p C^n inter Z^n) + B^n) / ((F^(p+1) C^n inter Z^n) + B^n). $
  This is the quotient of $F^p C^n inter Z^n$ by its intersection with
  $(F^(p+1) C^n inter Z^n) + B^n$. By @modular the intersection is
  $(F^(p+1) C^n inter Z^n) + (F^p C^n inter B^n)$, which is the denominator of
  @e-infinity. The filtration of $H^n (C)$ is finite since that of $C^n$ is.
  #h(1fr)#sym.wj#sym.space.nobreak#box($square$)
]

It follows from Steps 1 and 2 that $d_1^(p,q)$ is the connecting homomorphism of
the short exact sequence of complexes
$0 -> gr^(p+1) C -> F^p C slash F^(p+2) C -> gr^p C -> 0$ (Exercise 7).

#section("Double Complexes")

#definition(lab: "double-complex")[
  A #dfn("double complex") $C$ is a family of objects $C^(p,q)$,
  $p, q in ZZ$, with morphisms
  $ d': C^(p,q) -> C^(p+1, q), quad d'': C^(p,q) -> C^(p, q+1), $
  such that $d' d' = 0$, $d'' d'' = 0$ and $d' d'' + d'' d' = 0$. We assume
  that for each $n$ only finitely many $C^(p,q)$ with $p + q = n$ are nonzero.
  The #dfn("total complex") $Tot(C)$ is defined by
  $ Tot(C)^n = plus.o.big_(p+q=n) C^(p,q), quad d = d' + d''. $
]

#diagram(5,
  [], up(), [], up(), [],
  over(len: 1.6em), $C^(p, q+1)$, over(t: $d'$), $C^(p+1, q+1)$, over(len: 1.6em),
  [], up(r: $d''$), [], up(r: $d''$), [],
  over(len: 1.6em), $C^(p,q)$, over(t: $d'$), $C^(p+1, q)$, over(len: 1.6em),
  [], up(), [], up(), [],
  rg: 1em,
)
#figure-caption[Part of a double complex. Each square anticommutes.]

The three conditions on $d'$ and $d''$ state that $d d = 0$. For each $p$ the
objects $C^(p, bullet)$ form a complex with differential $d''$. Its
cohomology is written $HII^q (C)^p = H^q (C^(p, bullet))$. Since $d'$
anticommutes with $d''$, it induces morphisms
$HII^q (C)^p -> HII^q (C)^(p+1)$, and for each $q$ these form a complex
$HII^q (C)$. Its cohomology is written $HI^p (HII^q (C))$. The objects
$HI^q (C)^p = H^q (C^(bullet, p))$ and $HII^p (HI^q (C))$ are defined in the
same way, with the roles of $d'$ and $d''$ exchanged.

#theorem(lab: "double")[
  Let $C$ be a double complex. There are two bounded spectral sequences
  $ EI_2^(p,q) = HI^p (HII^q (C)) => H^(p+q) (Tot(C)), $
  $ EII_2^(p,q) = HII^p (HI^q (C)) => H^(p+q) (Tot(C)). $
]
#proof[
  Filter the total complex by
  $ F^p Tot(C)^n = plus.o.big_(happy(i) >= p) C^(i, n-i). $
  Since $d'$ raises the first index and $d''$ preserves it, the $F^p Tot(C)$
  are subcomplexes. The filtration is bounded by our assumption on $C$, and
  #rf("filtered") applies. Here $gr^p Tot(C)^(p+q) = C^(p,q)$, and the
  differential of $gr^p Tot(C)$ is induced by $d''$. Hence
  $ EI_1^(p,q) = H^q (C^(p, bullet)) = HII^q (C)^p. $
  Let $x in C^(p,q)$ with $d'' x = 0$. Then $x in A_1^(p,q)$ and
  $d x = d' x$, so that $d_1$ sends the class of $x$ to the class of $d' x$.
  Thus $d_1$ is the differential of the complex $HII^q (C)$, and
  $EI_2^(p,q) = HI^p (HII^q (C))$. The second spectral sequence is obtained in
  the same way from the filtration by the second index.
]

The two spectral sequences have the same limit. Most applications of double
complexes consist in computing one of them completely and reading off
information about the other. The first application is the theorem that was
stated without proof in Chapter II.

#theorem(name: "Balance of Tor and Ext", lab: "balance-proof")[
  Let $M$ be a right module and $N$ a left module, with projective resolutions
  $P -> M$ and $Q -> N$. Then
  $ H_n (P times.o_R N) iso H_n (Tot(P times.o_R Q)) iso H_n (M times.o_R Q). $
  Let $M$ and $N$ be left modules, $P -> M$ a projective resolution and
  $N -> I$ an injective resolution. Then
  $ H^n (Hom_R (P, N)) iso H^n (Tot(Hom_R (P, I))) iso H^n (Hom_R (M, I)). $
]
#proof[
  For the first statement let $C^(p,q) = P_(-p) times.o_R Q_(-q)$, with
  $d' = d times.o 1$ and $d'' = (-1)^p times.o d$. This is a double complex
  concentrated in the range $p, q <= 0$, and $Tot(C)^n$ is the term of degree
  $-n$ of the total tensor product #box($P times.o_R Q$). The module $P_(-p)$ is
  flat by #rf("projective-flat"). Tensoring with it commutes with homology,
  and $Q$ is a resolution of $N$. Therefore
  $ EI_1^(p,q) = H^q (P_(-p) times.o_R Q_(-bullet)) = cases(P_(-p) times.o_R N quad & "if" q = 0",", 0 & "if" q != 0",") $
  and $EI_2^(p,0) = H_(-p) (P times.o_R N)$. By #rf("collapse") the spectral
  sequence collapses and $H^n (Tot(C)) iso H_(-n) (P times.o_R N)$. The modules
  $Q_(-p)$ are flat as well, and the second spectral sequence gives
  $H^n (Tot(C)) iso H_(-n) (M times.o_R Q)$ in the same way.

  For the second statement let $C^(p,q) = Hom_R (P_p, I^q)$, a first quadrant
  double complex. The functor $Hom_R (P_p, -)$ is exact, so that
  $EI_1^(p,q) = Hom_R (P_p, H^q (I))$, which is $Hom_R (P_p, N)$ for $q = 0$
  and zero otherwise. The functor $Hom_R (-, I^p)$ is exact, so that
  $EII_1^(p,q) = Hom_R (H_q (P), I^p)$, which is $Hom_R (M, I^p)$ for $q = 0$
  and zero otherwise. Both spectral sequences collapse, and the assertion
  follows from #rf("collapse").
]

All the isomorphisms in this proof are induced by the augmentations
$P -> M$, $Q -> N$ and $N -> I$, and are therefore natural. This proves
#rf("balance").

#section("The Grothendieck Spectral Sequence")

Let $cal(A)$ be an abelian category with enough injectives, which means that
every object is a subobject of an injective object. Every object of $cal(A)$
then has an injective resolution. The right derived functors $R^n F$ of a left
exact additive functor $F: cal(A) -> cal(B)$ between abelian categories are
defined as in Section II.3, and the results of that section hold with the same
proofs. An object $A$ is #dfn($F$ + "-acyclic", key: "acyclic object") if
$R^n F (A) = 0$ for all $n > 0$.

Let $C$ be a complex in $cal(A)$ with $C^p = 0$ for $p < 0$. For a double
complex $I$ we write $ZI^p (I)$, $BI^p (I)$ and $HI^p (I)$ for the complexes,
in the second index, formed by the kernels, images and cohomology of $d'$.

#definition(lab: "cartan-eilenberg")[
  A #dfn("Cartan–Eilenberg resolution") of $C$ is a first quadrant double
  complex $I$ of injective objects, together with a morphism of complexes
  $C^bullet -> I^(bullet, 0)$, such that for every $p$ the induced morphisms
  $ C^p -> I^(p, bullet), quad Z^p (C) -> ZI^p (I), quad B^p (C) -> BI^p (I), quad H^p (C) -> HI^p (I) $
  are injective resolutions.
]

#lemma(lab: "ce-exists")[
  Every complex $C$ in $cal(A)$ with $C^p = 0$ for $p < 0$ has a
  Cartan–Eilenberg resolution.
]
#proof[
  Choose injective resolutions of $B^p (C)$ and of $H^p (C)$ for every $p$.
  The dual of #rf("horseshoe"), applied to
  $0 -> B^p (C) -> Z^p (C) -> H^p (C) -> 0$, gives an injective resolution of
  $Z^p (C)$. Applied to $0 -> Z^p (C) -> C^p -> B^(p+1) (C) -> 0$, it gives an
  injective resolution $I^(p, bullet)$ of $C^p$. Let $d'$ be the composite of
  the morphisms of resolutions which lie over
  $C^p -> B^(p+1) (C) -> Z^(p+1) (C) -> C^(p+1)$, and let $d''$ be $(-1)^p$
  times the differential of $I^(p, bullet)$.
]

#theorem(name: "Grothendieck", lab: "grothendieck")[
  Let $cal(A)$, $cal(B)$ and $cal(C)$ be abelian categories, and suppose that
  $cal(A)$ and $cal(B)$ have enough injectives. Let $G: cal(A) -> cal(B)$ and
  #box($F: cal(B) -> cal(C)$) be left exact additive functors such that $G$ maps
  injective objects to $F$-acyclic objects. Then for every object $A$ of
  $cal(A)$ there is a first quadrant spectral sequence
  $ E_2^(p,q) = (R^p F)(R^q G)(A) => R^(p+q) (F G)(A). $
]
#proof[
  Let $A -> J$ be an injective resolution and put $C = G(J)$, so that
  $H^q (C) = R^q G (A)$. Let $I$ be a Cartan–Eilenberg resolution of $C$, and
  consider the double complex $F(I)$.

  The complex $I^(p, bullet)$ is an injective resolution of $G(J^p)$, and
  $G(J^p)$ is $F$-acyclic. Hence
  $ EI_1^(p,q) = H^q (F(I^(p, bullet))) = R^q F (G(J^p)) = cases(F G (J^p) quad & "if" q = 0",", 0 & "if" q != 0",") $
  and $EI_2^(p,0) = H^p (F G (J)) = R^p (F G)(A)$. By #rf("collapse"),
  $ H^n (Tot(F(I))) iso R^n (F G)(A). $

  For the second spectral sequence we need the cohomology of the complexes
  $F(I^(bullet, p))$. By the definition of a Cartan–Eilenberg resolution, the
  exact sequences
  $ 0 -> ZI^q (I) -> I^(q, bullet) -> BI^(q+1) (I) -> 0, quad 0 -> BI^q (I) -> ZI^q (I) -> HI^q (I) -> 0 $
  consist of injective objects in each degree. They split, and the additive
  functor $F$ preserves them. It follows that $F$ commutes with the formation
  of $HI$, that is,
  $ EII_1^(p,q) = HI^q (F(I))^p = F(HI^q (I)^p). $
  For fixed $q$ the complex $HI^q (I)$ is an injective resolution of
  #box($H^q (C) = R^q G (A)$). Therefore
  $ EII_2^(p,q) = H^p (F(HI^q (I))) = (R^p F)(R^q G)(A), $
  and by #rf("double") it converges to $H^(p+q) (Tot(F(I)))$.
]

The theorem is due to Grothendieck #cit("grothendieck"). The hypothesis on $G$
is usually verified by means of the following remark.

#lemma(lab: "adjoint")[
  Let $G: cal(A) -> cal(B)$ be an additive functor which has an exact left
  adjoint $L: cal(B) -> cal(A)$. Then $G$ maps injective objects to injective
  objects.
]
#proof[
  Let $I$ be injective in $cal(A)$. The functor $Hom_(cal(B)) (-, G(I))$ is
  isomorphic to $Hom_(cal(A)) (L(-), I)$, which is the composite of two exact
  functors.
]

#example(name: "Change of Rings", lab: "change-of-rings")[
  Let $R -> S$ be a homomorphism of rings, $M$ an $S$-module and $N$ an
  $R$-module. Then $Hom_R (S, N)$ is an $S$-module and
  $Hom_S (M, Hom_R (S, N)) iso Hom_R (M, N)$. The functor $Hom_R (S, -)$ is
  right adjoint to the restriction of scalars from $S$ to $R$, which is
  exact. Hence there is a spectral sequence
  $ E_2^(p,q) = Ext_S^p (M, Ext_R^q (S, N)) => Ext_R^(p+q) (M, N). $
]

#example(name: "Group Cohomology", lab: "lhs")[
  Let $G$ be a group. A $G$-module is a module over the group ring $ZZ[G]$.
  The cohomology groups $H^n (G, M)$ are the right derived functors of the
  functor $M |-> M^G$, where $M^G$ is the subgroup of elements fixed by $G$. Let $N$ be a normal
  subgroup of $G$. Then $M^N$ is a $G slash N$-module and
  #box($M^G = (M^N)^(G slash N)$). The functor $M |-> M^N$ is right adjoint to the
  exact functor which regards a $G slash N$-module as a $G$-module. We obtain
  the spectral sequence of Lyndon #cit("lyndon") and Hochschild and Serre
  #cit("hochschild-serre"),
  $ E_2^(p,q) = H^p (G slash N, H^q (N, M)) => H^(p+q) (G, M). $
  Its exact sequence of low degree, given by #rf("five-term"), is
  $ & 0 -> H^1 (G slash N, M^N) -> H^1 (G, M) -> H^1 (N, M)^(G slash N) \
    & #h(4em) -> H^2 (G slash N, M^N) -> H^2 (G, M). $
]

#example(name: "Sheaf Cohomology", lab: "leray")[
  Let $f: X -> Y$ be a continuous map of topological spaces and let
  $cal(F)$ be a sheaf of abelian groups on $X$. The cohomology groups
  $H^n (X, cal(F))$ are the right derived functors of the functor
  $Gamma(X, -)$ of global sections, and the sheaves $R^q f_* cal(F)$ on $Y$
  are the right derived functors of the direct image $f_*$. One has
  $Gamma(Y, f_* cal(F)) = Gamma(X, cal(F))$, and $f_*$ is right adjoint to the
  exact functor $f^(-1)$. The resulting spectral sequence
  $ E_2^(p,q) = H^p (Y, R^q f_* cal(F)) => H^(p+q) (X, cal(F)) $
  is the spectral sequence of Leray. Similarly, let $cal(F)$ and $cal(G)$ be
  sheaves of modules over a sheaf of rings $cal(O)_X$. The sheaf
  $cal(H) italic("om")_(cal(O)_X) (cal(F), cal(I))$ is $Gamma(X, -)$-acyclic
  for every injective $cal(O)_X$-module $cal(I)$, and there is a spectral
  sequence
  $ E_2^(p,q) = H^p (X, cal(E) italic("xt")_(cal(O)_X)^q (cal(F), cal(G))) => Ext_(cal(O)_X)^(p+q) (cal(F), cal(G)), $
  which relates the local and the global $Ext$ functors
  #cit("grothendieck").
]

#exercises[
  + Let $E_2^(p,q) => H^(p+q)$ be a convergent first quadrant spectral sequence
    with $E_2^(p,q) = 0$ unless $p = 0$ or $p = 1$. Show that there are exact
    sequences $0 -> E_2^(1, n-1) -> H^n -> E_2^(0,n) -> 0$.
  + Let $E_2^(p,q) => H^(p+q)$ be a convergent first quadrant spectral sequence
    with $E_2^(p,q) = 0$ unless $q = 0$ or $q = 1$. Show that there is a long
    exact sequence
    $ dots.c -> E_2^(n,0) -> H^n -> E_2^(n-1, 1) ar(d_2) E_2^(n+1, 0) -> H^(n+1) -> dots.c. $
  + Let $E_r^(p,q)$ be a bounded spectral sequence of finite-dimensional
    vector spaces, with only finitely many nonzero terms on each page, which
    converges to $H^*$. Show that
    $sum_(p,q) (-1)^(p+q) dim E_r^(p,q) = sum_n (-1)^n dim H^n$ for every $r$.
  + Let $C$ be a first quadrant double complex whose rows $C^(bullet, q)$ are
    exact. Show that $Tot(C)$ is acyclic.
  + Let $P$ be a complex of flat right $R$-modules with $P_n = 0$ for
    $n < 0$, and let $M$ be a module. Construct a spectral sequence
    $ E_(p,q)^2 = Tor_p^R (H_q (P), M) => H_(p+q) (P times.o_R M), $
    with differentials $d^r: E_(p,q)^r -> E_(p-r, q+r-1)^r$. Deduce that for
    $R = ZZ$ there are exact sequences
    $ 0 -> H_n (P) times.o M -> H_n (P times.o M) -> Tor_1^ZZ (H_(n-1) (P), M) -> 0. $
  + Let $R -> S$ be a homomorphism of rings, $M$ a right $S$-module and $N$ a
    left $R$-module. Construct a spectral sequence
    $ E_(p,q)^2 = Tor_p^S (M, Tor_q^R (S, N)) => Tor_(p+q)^R (M, N). $
  + Show that the differential $d_1$ of the spectral sequence of a filtered
    complex $C$ is the connecting homomorphism of the short exact sequence
    $0 -> gr^(p+1) C -> F^p C slash F^(p+2) C -> gr^p C -> 0$.
  + An #dfn("exact couple") consists of objects $D$ and $E$ and morphisms
    $i: D -> D$, #box($j: D -> E$) and #box($k: E -> D$) such that $im i = ker j$,
    $im j = ker k$ and $im k = ker i$. Put $d = j k$. Show that $d d = 0$.
    Let $D' = i(D)$ and $E' = ker d slash im d$. Define $i'$, $j'$ and $k'$
    so that $(D', E', i', j', k')$ is again an exact couple. Explain how a
    filtered complex gives rise to an exact couple, and compare the result of
    iterating the construction with #rf("filtered").
]
