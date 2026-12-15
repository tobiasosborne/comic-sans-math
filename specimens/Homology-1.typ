#import "monograph.typ": *

#chapter("Complexes and Exact Sequences")

Throughout this chapter $R$ denotes a ring. A module is a left $R$-module and
a homomorphism is a homomorphism of $R$-modules. The category of left
$R$-modules is written $Mod_R$, and $Ab = Mod_ZZ$ is the category of abelian
groups. The zero module is written $0$.

#section("Exact Sequences")

A sequence of modules and homomorphisms
$ dots.c -> A_(n+1) ar(f_(n+1)) A_n ar(f_n) A_(n-1) -> dots.c $
is #dfn("exact", key: "exact sequence") at $A_n$ if $im f_(n+1) = ker f_n$. It
is exact if it is exact at every term that has both an incoming and an
outgoing arrow. An exact sequence of the form
#numbered("ses", $ 0 -> A' ar(f) A ar(g) A'' -> 0 $)
is called a #dfn("short exact sequence"). Exactness of @ses means that $f$ is
injective, that $g$ is surjective, and that $im f = ker g$. Then $g$ induces an
isomorphism $A slash f(A') iso A''$, so that $A''$ is the
#dfn("cokernel") of $f$.

#proposition(lab: "splitting")[
  For a short exact sequence @ses the following conditions are equivalent.
  + There is a homomorphism $s: A'' -> A$ with $g s = 1_(A'')$.
  + There is a homomorphism $t: A -> A'$ with $t f = 1_(A')$.
  + There is an isomorphism $A iso A' plus.o A''$ under which $f$ corresponds
    to the inclusion of the first summand and $g$ to the projection onto the
    second.
]
#proof[
  Assume (a) and define $h: A' plus.o A'' -> A$ by $h(a', a'') = f(a') + s(a'')$.
  If $h(a', a'') = 0$, then applying $g$ gives $a'' = 0$, hence $f(a') = 0$ and
  $a' = 0$. If $a in A$, then $a - s g(a)$ lies in $ker g = im f$, so $a$ lies
  in the image of $h$. Thus $h$ is an isomorphism, and it is compatible with
  $f$ and $g$ by construction. Assume (b) and define $h': A -> A' plus.o A''$ by
  $h'(a) = (t(a), g(a))$. If $h'(a) = 0$, then $a = f(a')$ for some $a'$, and
  $a' = t f(a') = t(a) = 0$. Given $(a', a'')$, choose $a$ with $g(a) = a''$.
  Then $a + f(a' - t(a))$ is mapped to $(a', a'')$, so $h'$ is an
  isomorphism compatible with $f$ and $g$. Finally (c) implies (a) and (b) at once.
]

A short exact sequence satisfying these conditions is said to be
#dfn("split", key: "split exact sequence").

Let $S$ be a second ring and let $F: Mod_R -> Mod_S$ be a covariant functor.
We always assume that $F$ is #dfn("additive", key: "additive functor"), which
means that $F(f + g) = F(f) + F(g)$ for homomorphisms $f, g: A -> B$. An
additive functor preserves finite direct sums and therefore split exact
sequences. The functor $F$ is #dfn("left exact", key: "left exact functor")
if for every exact sequence $0 -> A' -> A -> A''$ the sequence
$ 0 -> F(A') -> F(A) -> F(A'') $
is exact. It is #dfn("right exact", key: "right exact functor") if exactness of
$A' -> A -> A'' -> 0$ implies exactness of $F(A') -> F(A) -> F(A'') -> 0$, and
#dfn("exact", key: "exact functor") if it is both. A contravariant functor $F$
is left exact if exactness of $A' -> A -> A'' -> 0$ implies exactness of
$0 -> F(A'') -> F(A) -> F(A')$.

#proposition(lab: "hom-left-exact")[
  Let $M$ be a module. The functor $Hom_R (M, -)$ is covariant and left exact,
  and the functor $Hom_R (-, M)$ is contravariant and left exact, both with
  values in $Ab$.
]
#proof[
  Let $0 -> A' ar(f) A ar(g) A''$ be exact, and write $f_*$ for the map
  $phi |-> f phi$ from $Hom_R (M, A')$ to $Hom_R (M, A)$. Since $f$ is
  injective, so is $f_*$. Moreover $g_* f_* = (g f)_* = 0$. Let
  $psi: M -> A$ satisfy $g psi = 0$. Then $psi(M) subset ker g = f(A')$, and
  because $f$ is injective there is a unique map $phi: M -> A'$ with
  $psi = f phi$. One checks that $phi$ is a homomorphism. This proves the first
  statement. The second is proved in the same way (Exercise~1).
]

#proposition(lab: "tensor-right-exact")[
  Let $M$ be a right $R$-module. The functor $M times.o_R -$ from $Mod_R$ to
  $Ab$ is right exact.
]
#proof[
  For an abelian group $G$ and a module $A$ there is an isomorphism
  $ Hom_ZZ (M times.o_R A, G) iso Hom_R (A, Hom_ZZ (M, G)), $
  natural in $A$, where $Hom_ZZ (M, G)$ is a left $R$-module by
  $(r phi)(x) = phi(x r)$. A sequence $B' -> B -> B'' -> 0$ of abelian groups
  is exact if and only if the sequence
  $0 -> Hom_ZZ (B'', G) -> Hom_ZZ (B, G) -> Hom_ZZ (B', G)$ is exact for every
  $G$. The assertion therefore follows from #rf("hom-left-exact").
]

#example(lab: "not-exact")[
  Let $R = ZZ$ and let $m > 1$ be an integer. Multiplication by $m$ gives a
  short exact sequence
  $ 0 -> ZZ ar(m) ZZ -> ZZ slash m -> 0. $
  Applying $Hom_ZZ (ZZ slash m, -)$ yields the sequence
  $0 -> 0 -> 0 -> ZZ slash m$, in which the last map is not surjective.
  Applying $ZZ slash m times.o_ZZ -$ yields
  $ ZZ slash m ar(0) ZZ slash m ar(1) ZZ slash m -> 0, $
  in which the first map is not injective. Neither functor is exact. The
  derived functors of Chapter II measure the failure.
]

#section("Two Diagram Lemmas")

A diagram of modules is #dfn("commutative", key: "commutative diagram") if any
two composites of homomorphisms in it with the same source and the same target
are equal. The two lemmas of this section are proved by the method known as
#dfn("diagram chasing"), which consists in following an element through the
diagram.

#lemma(name: "Five Lemma", lab: "five")[
  Let
  #diagram(9,
    $A_1$, over(t: $alpha_1$), $A_2$, over(t: $alpha_2$), $A_3$, over(t: $alpha_3$), $A_4$, over(t: $alpha_4$), $A_5$,
    down(r: $f_1$), [], down(r: $f_2$), [], down(r: $f_3$), [], down(r: $f_4$), [], down(r: $f_5$),
    $B_1$, over(t: $beta_1$), $B_2$, over(t: $beta_2$), $B_3$, over(t: $beta_3$), $B_4$, over(t: $beta_4$), $B_5$,
  )
  be a commutative diagram with exact rows.
  + If $f_2$ and $f_4$ are injective and $f_1$ is surjective, then $f_3$ is
    injective.
  + If $f_2$ and $f_4$ are surjective and $f_5$ is injective, then $f_3$ is
    surjective.
  In particular, if $f_1$, $f_2$, $f_4$ and $f_5$ are isomorphisms, then so is $f_3$.
]
#proof[
  We prove (a). Let $a in A_3$ with $f_3(a) = 0$. Then
  $f_4 alpha_3(a) = beta_3 f_3(a) = 0$, so $alpha_3(a) = 0$ because $f_4$ is
  injective. By exactness $a = alpha_2(a')$ with $a' in A_2$. Now
  $beta_2 f_2(a') = f_3 alpha_2(a') = 0$, so $f_2(a') = beta_1(b)$ for some
  $b in B_1$, and $b = f_1(a'')$ for some $a'' in A_1$ because $f_1$ is
  surjective. Then $f_2 alpha_1(a'') = beta_1 f_1(a'') = f_2(a')$, and since
  $f_2$ is injective $a' = alpha_1(a'')$. Therefore
  $a = alpha_2 alpha_1(a'') = 0$. The proof of (b) is Exercise 3.
]

#lemma(name: "Snake Lemma", lab: "snake")[
  Let
  #diagram(9,
    [], [], $A'$, over(t: $f$), $A$, over(t: $g$), $A''$, over(), $0$,
    [], [], down(r: $alpha'$), [], down(r: $alpha$), [], down(r: $alpha''$), [], [],
    $0$, over(), $B'$, over(t: $f'$), $B$, over(t: $g'$), $B''$, [], [],
  )
  be a commutative diagram with exact rows. Then there is a homomorphism
  $delta: ker alpha'' -> coker alpha'$ such that the sequence
  $ ker alpha' -> ker alpha -> ker alpha'' ar(delta) coker alpha' -> coker alpha -> coker alpha'' $
  is exact. If $f$ is injective, then so is $ker alpha' -> ker alpha$. If $g'$
  is surjective, then so is $coker alpha -> coker alpha''$.
]
#proof[
  The maps between the kernels are the restrictions of $f$ and $g$, and the
  maps between the cokernels are induced by $f'$ and $g'$. The last two
  statements are clear.

  We construct $delta$. Let $a'' in ker alpha''$ and choose $a in A$ with
  $g(a) = a''$. Then $g' alpha(a) = alpha'' g(a) = 0$, so there is a unique
  $b' in B'$ with $f'(b') = alpha(a)$. Any other choice of $a$ has the form
  $a + f(a')$ with $a' in A'$ and replaces $b'$ by $b' + alpha'(a')$. The class
  of $b'$ in $coker alpha'$ therefore depends only on $a''$, and we define
  $delta(a'')$ to be this class. It is a homomorphism.

  Exactness at $ker alpha$. Let $a in ker alpha$ with $g(a) = 0$. Then
  $a = f(a')$ for some $a' in A'$, and $f' alpha'(a') = alpha f(a') = 0$, so
  $alpha'(a') = 0$ because $f'$ is injective.

  Exactness at $ker alpha''$. If $a'' = g(a)$ with $a in ker alpha$, then
  $b' = 0$ and $delta(a'') = 0$. Conversely, if $delta(a'') = 0$, then
  $b' = alpha'(a')$ for some $a' in A'$. The element $a - f(a')$ lies in
  $ker alpha$, since $alpha(a - f(a')) = f'(b') - f' alpha'(a') = 0$, and it
  is mapped to $a''$ by $g$.

  Exactness at $coker alpha'$. The image of $delta(a'')$ in $coker alpha$ is
  the class of $f'(b') = alpha(a)$, which is zero. Conversely, let $b' in B'$
  with $f'(b') = alpha(a)$ for some $a in A$. Then
  $alpha'' g(a) = g' f'(b') = 0$, so $g(a) in ker alpha''$, and
  $delta(g(a))$ is the class of $b'$.

  Exactness at $coker alpha$. Let $b in B$ with $g'(b) = alpha''(a'')$, and
  choose $a$ with $g(a) = a''$. Then $g'(b - alpha(a)) = 0$, so
  $b - alpha(a) = f'(b')$, and the class of $b$ is the image of the class of
  $b'$.
]

The homomorphism $delta$ is called the
#dfn("connecting homomorphism"). It is natural: a morphism from one diagram of
the above form to another induces a morphism between the corresponding exact
sequences. This is checked directly from the construction.

#section("Complexes and Homology")

#definition(lab: "complex")[
  A #dfn("complex", key: "complex") $C = C_bullet$ is a family of modules
  $C_n$, $n in ZZ$, together with homomorphisms $d_n: C_n -> C_(n-1)$, called
  #dfn("differentials", key: "differential"), such that $d_(n-1) d_n = 0$ for
  all $n$. The modules
  $ Z_n (C) = ker d_n, quad B_n (C) = im d_(n+1), quad H_n (C) = Z_n (C) slash B_n (C) $
  are the modules of #dfn("cycles", key: "cycle"),
  #dfn("boundaries", key: "boundary") and the $n$-th
  #dfn("homology") module of $C$. The complex $C$ is
  #dfn("acyclic", key: "acyclic complex") if $H_n (C) = 0$ for all $n$.
]

A #dfn("chain map") $f: C -> D$ is a family of homomorphisms
$f_n: C_n -> D_n$ with $d_n f_n = f_(n-1) d_n$ for all $n$. A chain map carries
cycles to cycles and boundaries to boundaries, and so induces homomorphisms
$H_n (f): H_n (C) -> H_n (D)$. Complexes and chain maps form a category
$Ch(R)$, and each $H_n$ is an additive functor from $Ch(R)$ to $Mod_R$. A chain
map $f$ is a #dfn("quasi-isomorphism") if $H_n (f)$ is an isomorphism for
every $n$.

It is often convenient to write $C^n = C_(-n)$ and $d^n = d_(-n)$, so that
$d^n$ maps $C^n$ to $C^(n+1)$. One then speaks of a
#dfn("cochain complex"), of cocycles and coboundaries, and of the
#dfn("cohomology") modules $H^n (C) = ker d^n slash im d^(n-1)$. Nothing but
the notation has changed.

A sequence $0 -> C' -> C -> C'' -> 0$ of complexes and chain maps is exact if
$0 -> C'_n -> C_n -> C''_n -> 0$ is exact for every $n$.

#theorem(name: "Long Exact Sequence", lab: "les")[
  Let $0 -> C' ar(f) C ar(g) C'' -> 0$ be a short exact sequence of complexes.
  There are homomorphisms #box($partial_n: H_n (C'') -> H_(n-1) (C')$), natural in
  the sequence, such that
  $ dots.c -> H_n (C') ar(f_*) H_n (C) ar(g_*) H_n (C'') ar(partial_n) H_(n-1) (C') ar(f_*) H_(n-1) (C) -> dots.c $
  #happy[is] exact.
]
#proof[
  Apply the Snake Lemma to the diagram with rows
  $0 -> C'_n -> C_n -> C''_n -> 0$ and $0 -> C'_(n-1) -> C_(n-1) -> C''_(n-1) -> 0$
  and vertical maps $d_n$. It shows that the sequences
  $ 0 -> Z_n (C') -> Z_n (C) -> Z_n (C''), $
  $ C'_(n-1) slash B_(n-1) (C') -> C_(n-1) slash B_(n-1) (C) -> C''_(n-1) slash B_(n-1) (C'') -> 0 $
  are exact for every $n$. Since $d_n$ vanishes on $B_n (C)$, it induces a
  homomorphism $overline(d)_n: C_n slash B_n (C) -> Z_(n-1) (C)$, with kernel
  $H_n (C)$ and cokernel $H_(n-1) (C)$. We thus have a commutative diagram with
  exact rows
  #diagram(9,
    [], [], $C'_n slash B_n (C')$, over(), $C_n slash B_n (C)$, over(), $C''_n slash B_n (C'')$, over(), $0$,
    [], [], down(r: $overline(d)_n$), [], down(r: $overline(d)_n$), [], down(r: $overline(d)_n$), [], [],
    $0$, over(), $Z_(n-1) (C')$, over(), $Z_(n-1) (C)$, over(), $Z_(n-1) (C'')$, [], [],
  )
  and the Snake Lemma gives an exact sequence
  $ H_n (C') -> H_n (C) -> H_n (C'') ar(partial_n) H_(n-1) (C') -> H_(n-1) (C) -> H_(n-1) (C''). $
  These sequences, for all $n$, fit together to give the long exact sequence.
  Naturality follows from the naturality of $delta$.
]

Explicitly, let $z'' in Z_n (C'')$ and choose $c in C_n$ with $g(c) = z''$.
Then $d c = f(z')$ for a unique $z' in Z_(n-1) (C')$, and $partial_n$ sends the
class of $z''$ to the class of $z'$.

#section("Homotopy")

#definition(lab: "homotopy")[
  Let $f, g: C -> D$ be chain maps. A #dfn("homotopy") from $f$ to $g$ is a
  family of homomorphisms $s_n: C_n -> D_(n+1)$ such that
  $ f_n - g_n = d_(n+1) s_n + s_(n-1) d_n $
  for all $n$. If a homotopy exists, $f$ and $g$ are
  #dfn("homotopic", key: "homotopic chain maps"), and we write #box($f tilde.eq g$). A
  chain map $f: C -> D$ is a #dfn("homotopy equivalence") if there is a chain
  map #box($g: D -> C$) with $g f tilde.eq 1_C$ and $f g tilde.eq 1_D$. A complex $C$
  is #dfn("contractible", key: "contractible complex") if $1_C tilde.eq 0$.
]

#proposition(lab: "homotopy-invariance")[
  Let $f, g: C -> D$ be homotopic chain maps.
  + $H_n (f) = H_n (g)$ for all $n$.
  + If $F$ is an additive functor, then $F(f)$ and $F(g)$ are homotopic.
]
#proof[
  If $z in Z_n (C)$, then $f(z) - g(z) = d s(z) + s d(z) = d s(z)$ is a
  boundary. This proves (a). For (b), apply $F$ to the equations defining a
  homotopy.
]

Part (b) is trivial. It is nevertheless the reason why the derived functors of
Chapter II are well defined. A homotopy equivalence is a quasi-isomorphism by
(a), and a contractible complex is acyclic. The converse statements are false
in general (Exercise 7).

#definition(lab: "cone")[
  Let $f: C -> D$ be a chain map. The #dfn("mapping cone") of $f$ is the
  complex $cone(f)$ with
  $ cone(f)_n = C_(n-1) plus.o D_n, quad d(c, x) = (-d c, d x + f(c)). $
]

One verifies that $d d = 0$. Let $C[-1]$ be the complex with
#box($C[-1]_n = C_(n-1)$) and differential $-d$. The inclusion of $D$ and the
projection onto $C[-1]$ form a short exact sequence of complexes
#numbered("cone-sequence", $ 0 -> D -> cone(f) -> C[-1] -> 0. $)

#proposition(lab: "cone-acyclic")[
  A chain map $f$ is a quasi-isomorphism if and only if $cone(f)$ is acyclic.
]
#proof[
  The long exact sequence of @cone-sequence reads
  $ dots.c -> H_n (D) -> H_n (cone(f)) -> H_(n-1) (C) ar(partial) H_(n-1) (D) -> dots.c. $
  Let $c in Z_(n-1) (C)$. The element $(c, 0)$ of $cone(f)_n$ lifts $c$, and
  $d(c, 0) = (0, f(c))$. By the explicit description of the connecting
  homomorphism, $partial = H_(n-1) (f)$. The sequence shows that all
  $H_n (cone(f))$ vanish if and only if all $H_n (f)$ are isomorphisms.
]

#section("Abelian Categories")

The proofs above use elements. The results hold in greater generality, and the
generality is needed in Chapter III.

#definition(lab: "abelian")[
  A category $cal(A)$ is #dfn("additive", key: "additive category") if every
  set $Hom_(cal(A)) (A, B)$ is an abelian group, composition is bilinear, and
  $cal(A)$ has a zero object and finite direct sums. An additive category is
  #dfn("abelian", key: "abelian category") if
  + every morphism has a kernel and a cokernel,
  + every monomorphism is the kernel of its cokernel, and
  + every epimorphism is the cokernel of its kernel.
]

The category $Mod_R$ is abelian. So is the category $Sh(X)$ of sheaves of
abelian groups on a topological space $X$, and so is the category of functors
from a small category to an abelian category. In an abelian category one
defines the image of a morphism $f$ as the kernel of its cokernel. Exact
sequences, complexes, homology and additive functors are then defined as
before.

#theorem(name: "Freyd, Mitchell", lab: "embedding")[
  Let $cal(A)$ be a small abelian category. There exist a ring $R$ and an
  exact, full and faithful functor $cal(A) -> Mod_R$.
]

For the proof we refer to #cit("freyd") and #cit("mitchell"). The theorem has
the following consequence. Any statement about a finite diagram in an abelian
category which asserts that certain sequences are exact, or that certain
morphisms exist, may be proved by chasing elements, as in Section 2. In
particular the Five Lemma, the Snake Lemma and #rf("les") hold in every abelian
category. We use this from now on without comment. The notion of an abelian
category is due to Buchsbaum #cit("buchsbaum") and Grothendieck
#cit("grothendieck").

#exercises[
  + Let $A' -> A -> A'' -> 0$ be an exact sequence of modules and let $M$ be a
    module. Show that $0 -> Hom_R (A'', M) -> Hom_R (A, M) -> Hom_R (A', M)$
    is exact.
  + Show that a short exact sequence $0 -> A' -> A -> A'' -> 0$ splits if
    $A''$ is free. Give an example of a short exact sequence of abelian
    groups that does not split.
  + Prove part (b) of the Five Lemma.
  + Consider a commutative diagram of modules with three rows and three
    columns, each of the form $0 -> X' -> X -> X'' -> 0$. Suppose that the
    columns are exact. Show that if the two lower rows are exact, then so is
    the top row. Show that if the top and bottom rows are exact and the
    composite in the middle row is zero, then the middle row is exact.
  + Let $0 -> C' -> C -> C'' -> 0$ be a short exact sequence of complexes.
    Show that if two of the three complexes are acyclic, then so is the third.
  + Let $C$ be a bounded complex of finite-dimensional vector spaces over a
    field $k$. Show that
    $sum_n (-1)^n dim_k C_n = sum_n (-1)^n dim_k H_n (C)$.
  + Let $C$ be the complex of $ZZ slash 4$-modules with $C_n = ZZ slash 4$ and
    $d_n$ multiplication by $2$, for all $n$. Show that $C$ is acyclic but not
    contractible.
  + Let $C$ be an acyclic complex of free abelian groups. Show that $C$ is
    contractible. (A subgroup of a free abelian group is free.)
  + Let $f: C -> D$ be a chain map. Show that $f$ is homotopic to zero if and
    only if $f$ extends to a chain map $cone(1_C) -> D$ along the inclusion
    $C -> cone(1_C)$ of @cone-sequence.
  + Show that in an abelian category a morphism which is both a monomorphism
    and an epimorphism is an isomorphism. Deduce that the category of
    torsion-free abelian groups, which is additive and has kernels and
    cokernels, is not abelian.
]
