#import "monograph.typ": *

#chapter("Derived Functors")

We keep the conventions of Chapter I. The functors $Hom_R (M, -)$ and
#box($M times.o_R -$) fail to be exact, and this chapter measures the failure. The
method is to replace a module by a complex of modules on which the functor in
question is exact, to apply the functor, and to take homology.

#section("Projective and Injective Modules")

#definition(lab: "projective")[
  A module $P$ is #dfn("projective", key: "projective module") if for every
  surjective homomorphism $g: A -> A''$ and every homomorphism $h: P -> A''$
  there is a homomorphism $tilde(h): P -> A$ with $g tilde(h) = h$. A module $I$
  is #dfn("injective", key: "injective module") if for every injective
  homomorphism $f: A' -> A$ and every homomorphism $h: A' -> I$ there is a
  homomorphism $tilde(h): A -> I$ with $tilde(h) f = h$.
]

In view of #rf("hom-left-exact"), a module $P$ is projective if and only if
the functor $Hom_R (P, -)$ is exact, and a module $I$ is injective if and only
if $Hom_R (-, I)$ is exact.

#proposition(lab: "projectives")[
  + Every free module is projective.
  + A module is projective if and only if it is a direct summand of a free
    module.
  + Every module is a quotient of a free module.
]
#proof[
  (a) Let $F$ be free on a basis $(e_i)$. Given $g$ and $h$ as in the
  definition, choose $a_i in A$ with $g(a_i) = h(e_i)$ and let $tilde(h)$ be
  the homomorphism with $tilde(h)(e_i) = a_i$.

  (c) Let $M$ be a module and let $F$ be the free module on the underlying set
  of $M$. The homomorphism $F -> M$ which sends each basis element to itself is
  surjective.

  (b) Let $P$ be projective and choose a surjection $g: F -> P$ with $F$ free.
  The identity of $P$ lifts to $s: P -> F$ with $g s = 1_P$, and
  $F iso ker g plus.o P$ by #rf("splitting"). Conversely, let
  $F = P plus.o Q$ be free, and let $g$ and $h$ be given. Extend $h$ to $F$ by
  zero on $Q$, lift the extension to a homomorphism $F -> A$ by (a), and
  restrict the lift to $P$.
]

A right $R$-module $M$ is #dfn("flat", key: "flat module") if the functor
$M times.o_R -$ is exact. By #rf("tensor-right-exact") this means that
$M times.o_R A' -> M times.o_R A$ is injective whenever $A' -> A$ is.

#proposition(lab: "projective-flat")[
  Every projective right module is flat.
]
#proof[
  The module $R$ is flat because $R times.o_R A = A$. The tensor product
  commutes with direct sums, and a direct sum of injective maps is injective.
  Hence free modules are flat. If $P plus.o Q = F$ is free and $A' -> A$ is
  injective, then
  $(P times.o_R A') plus.o (Q times.o_R A') -> (P times.o_R A) plus.o (Q times.o_R A)$
  is injective, and so is its restriction to the first summand.
]

#theorem(name: "Baer's Criterion", lab: "baer")[
  A module $I$ is injective if and only if for every left ideal
  $frak(a) subset R$, every homomorphism $frak(a) -> I$ extends to a
  homomorphism $R -> I$.
]
#proof[
  The condition is a special case of the definition. Suppose that it holds,
  let $A' subset A$ be modules and let $h: A' -> I$ be a homomorphism. Consider
  the set of pairs $(B, h_B)$, where $A' subset B subset A$ is a submodule and
  $h_B: B -> I$ extends $h$. It is partially ordered by extension, and every
  chain has an upper bound, defined on the union. By Zorn's Lemma there is a
  maximal pair $(B, h_B)$. Suppose that $B != A$ and choose $a in A$ not in
  $B$. Then
  $ frak(a) = {r in R : r a in B} $
  is a left ideal, and $r |-> h_B (r a)$ is a homomorphism $frak(a) -> I$. Let
  $phi: R -> I$ be an extension of it. If $b + r a = b_1 + r_1 a$ with
  $b, b_1 in B$, then $r - r_1 in frak(a)$ and
  $ h_B (b_1) - h_B (b) = h_B ((r - r_1) a) = phi(r) - phi(r_1). $
  Hence $b + r a |-> h_B (b) + phi(r)$ is a well defined homomorphism
  $B + R a -> I$ extending $h_B$. This contradicts the maximality of
  $(B, h_B)$. Therefore #box($B = A$).
]

The criterion is due to Baer #cit("baer"). An abelian group $D$ is
#dfn("divisible", key: "divisible group") if $n D = D$ for every integer
$n != 0$.

#corollary(lab: "divisible")[
  An abelian group is injective as a $ZZ$-module if and only if it is
  divisible. In particular $QQ$ and $QQ slash ZZ$ are injective.
]
#proof[
  The ideals of $ZZ$ are the groups $n ZZ$. A homomorphism $n ZZ -> D$ with
  $n != 0$ is determined by the image $x$ of $n$, and it extends to $ZZ$ if and
  only if $x = n y$ for some $y in D$.
]

#theorem(lab: "enough-injectives")[
  Every module is a submodule of an #happy[injective] module.
]
#proof[
  Let first $R = ZZ$, and let $A$ be an abelian group. Write $A = F slash K$
  with $F$ free. Then $F$ is a subgroup of the rational vector space
  $V = F times.o_ZZ QQ$, and $A$ is a subgroup of $V slash K$. A quotient of a
  divisible group is divisible, so $V slash K$ is injective by
  #rf("divisible").

  Let $R$ be arbitrary. For an abelian group $D$, the group $Hom_ZZ (R, D)$ is
  a left $R$-module by $(r phi)(x) = phi(x r)$, and for every module $A$ there
  is a natural isomorphism
  $ Hom_R (A, Hom_ZZ (R, D)) iso Hom_ZZ (A, D), quad psi |-> (a |-> psi(a)(1)). $
  If $D$ is divisible, the right hand side is an exact functor of $A$, and so
  $Hom_ZZ (R, D)$ is an injective $R$-module. Now let $A$ be a module and
  choose an embedding of abelian groups $A subset D$ with $D$ divisible. The
  map
  $ A -> Hom_ZZ (R, A) subset Hom_ZZ (R, D), quad a |-> (x |-> x a), $
  is an injective homomorphism of $R$-modules.
]

#rf("projectives");(c) and #rf("enough-injectives") are expressed by saying that
the category $Mod_R$ has #dfn("enough projectives") and
#dfn("enough injectives").

#section("Resolutions")

#definition(lab: "resolution")[
  Let $M$ be a module. A #dfn("projective resolution") of $M$ is a complex $P$
  of projective modules with $P_n = 0$ for $n < 0$, together with a
  homomorphism $epsilon: P_0 -> M$, the
  #dfn("augmentation"), such that the sequence
  $ dots.c -> P_2 ar(d_2) P_1 ar(d_1) P_0 ar(epsilon) M -> 0 $
  is exact. An #dfn("injective resolution") of $M$ is a cochain complex $I$ of
  injective modules with $I^n = 0$ for $n < 0$, together with a homomorphism
  $eta: M -> I^0$ such that
  $ 0 -> M ar(eta) I^0 ar(d^0) I^1 ar(d^1) I^2 -> dots.c $
  is exact.
]

We write $P -> M$ and $M -> I$ for such resolutions. Every module $M$ has a
projective resolution. Indeed, choose a surjection $epsilon: P_0 -> M$ with
$P_0$ free, then a surjection $P_1 -> ker epsilon$ with $P_1$ free, and
continue. In the same way #rf("enough-injectives") shows that every module has
an injective resolution.

#example(lab: "resolutions")[
  (a) A subgroup of a free abelian group is free. Every abelian group $A$
  therefore has a resolution $0 -> K -> F -> A -> 0$ with $F$ and $K$ free. For
  $A = ZZ slash m$ with $m != 0$ one may take
  $ 0 -> ZZ ar(m) ZZ -> ZZ slash m -> 0. $

  (b) Let $R$ be commutative and let $x in R$ be a non-zero-divisor. Then
  $ 0 -> R ar(x) R -> R slash x R -> 0 $
  is a free resolution of $R slash x R$.

  (c) Let $k$ be a field and $R = k[x] slash (x^2)$. The module $k = R slash x R$
  has the free resolution
  $ dots.c -> R ar(x) R ar(x) R ar(x) R -> k -> 0, $
  which does not terminate. It will be seen in Section 4 that no resolution of
  $k$ by projective $R$-modules terminates.
]

#theorem(name: "Comparison Theorem", lab: "comparison")[
  Let $P$ be a complex of projective modules with $P_n = 0$ for $n < 0$, and let
  $epsilon: P_0 -> M$ be a homomorphism with $epsilon d_1 = 0$. Let $Q -> N$ be
  an exact augmented complex of arbitrary modules, with augmentation
  $epsilon': Q_0 -> N$. Then every homomorphism $phi: M -> N$ lifts to a chain
  map $f: P -> Q$ with $epsilon' f_0 = phi epsilon$, and any two such lifts are
  homotopic.
]
#proof[
  Put $P_(-1) = M$, $Q_(-1) = N$, $d_0 = epsilon$, $d'_0 = epsilon'$ and
  $f_(-1) = phi$. Let $n >= 0$ and suppose that $f_i$ has been constructed for
  $happy(i) < n$, with $d'_i f_i = f_(i-1) d_i$. Then
  $ d'_(n-1) f_(n-1) d_n = f_(n-2) d_(n-1) d_n = 0, $
  so $f_(n-1) d_n$ maps $P_n$ into $ker d'_(n-1) = im d'_n$. Since $P_n$ is
  projective, there is $f_n: P_n -> Q_n$ with $d'_n f_n = f_(n-1) d_n$.

  Let $f$ and $f'$ be two lifts and put $g = f - f'$. We construct
  $s_n: P_n -> Q_(n+1)$ with $g_n = d'_(n+1) s_n + s_(n-1) d_n$, starting from
  $s_(-1) = 0$. Suppose that $s_i$ has been constructed for $i < n$. Then
  $ d'_n (g_n - s_(n-1) d_n) = g_(n-1) d_n - (g_(n-1) - s_(n-2) d_(n-1)) d_n = 0, $
  where for $n = 0$ one uses $epsilon' g_0 = 0$. Hence $g_n - s_(n-1) d_n$ maps
  $P_n$ into $ker d'_n = im d'_(n+1)$, and $s_n$ exists because $P_n$ is
  projective.
]

#corollary(lab: "unique-resolution")[
  Any two projective resolutions of a module $M$ are homotopy equivalent, by a
  homotopy equivalence which lifts $1_M$ and is unique up to homotopy.
]
#proof[
  Let $P$ and $P'$ be projective resolutions of $M$. Lift $1_M$ to
  $f: P -> P'$ and to $g: P' -> P$. Then $g f$ and $1_P$ both lift $1_M$, so
  $g f tilde.eq 1_P$. Similarly $f g tilde.eq 1_(P')$.
]

#lemma(name: "Horseshoe Lemma", lab: "horseshoe")[
  Let
  $ 0 -> M' ar(f) M ar(g) M'' -> 0 $
  be exact, and let $P' -> M'$ and
  $P'' -> M''$ be projective resolutions. Then there is a projective resolution
  $P -> M$ with $P_n = P'_n plus.o P''_n$ for all $n$, such that the inclusions
  and projections form a short exact sequence of complexes
  $0 -> P' -> P -> P'' -> 0$ lifting $f$ and $g$.
]
#proof[
  Since $P''_0$ is projective, the augmentation $epsilon'': P''_0 -> M''$ lifts
  to $sigma: P''_0 -> M$ with $g sigma = epsilon''$. Put
  $P_0 = P'_0 plus.o P''_0$ and define $epsilon: P_0 -> M$ by
  $epsilon(x', x'') = f epsilon'(x') + sigma(x'')$. We obtain a commutative
  diagram with exact rows
  #diagram(9,
    $0$, over(), $P'_0$, over(), $P_0$, over(), $P''_0$, over(), $0$,
    [], [], down(r: $epsilon'$), [], down(r: $epsilon$), [], down(r: $epsilon''$), [], [],
    $0$, over(), $M'$, over(t: $f$), $M$, over(t: $g$), $M''$, over(), $0$,
  )
  By the Snake Lemma $epsilon$ is surjective and
  $0 -> ker epsilon' -> ker epsilon -> ker epsilon'' -> 0$ is exact. The
  argument may now be repeated with this sequence and the resolutions
  $P'_(bullet + 1) -> ker epsilon'$ and $P''_(bullet + 1) -> ker epsilon''$.
]

The statements of this section have duals for injective resolutions, obtained
by reversing all arrows. We use them without further proof.

#section("Derived Functors")

Let $F: Mod_R -> Mod_S$ be an additive covariant functor, and suppose that $F$
is right exact. Choose once and for all a projective resolution $P -> M$ of
every module $M$.

#definition(lab: "left-derived")[
  The #dfn("left derived functors", key: "derived functor") of $F$ are defined
  by
  $ L_n F (M) = H_n (F(P)), quad n >= 0, $
  where $P -> M$ is the chosen resolution. If $phi: M -> N$ is a homomorphism
  and $f: P -> Q$ is a lift of $phi$ to the chosen resolutions, then
  $L_n F (phi) = H_n (F(f))$.
]

#theorem(lab: "derived")[
  + The $L_n F$ are additive functors. Up to natural isomorphism they do not
    depend on the choice of the resolutions.
  + There is a natural isomorphism $L_0 F iso F$.
  + If $P$ is projective, then $L_n F (P) = 0$ for $n > 0$.
  + For every short exact sequence $0 -> M' -> M -> M'' -> 0$ there are
    homomorphisms $partial_n: L_n F (M'') -> L_(n-1) F (M')$, natural in the
    sequence, such that the sequence
    $ dots.c -> L_1 F (M) -> L_1 F (M'') ar(partial_1) F(M') -> F(M) -> F(M'') -> 0 $
    is exact.
]
#proof[
  (a) By #rf("comparison") the lift $f$ of $phi$ is unique up to homotopy.
  By #rf("homotopy-invariance") the chain map $F(f)$ is unique up to homotopy
  and $H_n (F(f))$ depends only on $phi$. A lift of a composite is homotopic to
  the composite of the lifts, and a lift of a sum to the sum of the lifts, so
  $L_n F$ is an additive functor. If $tilde(P) -> M$ is a second resolution,
  the homotopy equivalence of #rf("unique-resolution") induces an isomorphism
  $H_n (F(P)) iso H_n (F(tilde(P)))$, and one checks that it is natural.

  (b) The sequence $P_1 -> P_0 -> M -> 0$ is exact. Since $F$ is right exact,
  so is $F(P_1) -> F(P_0) -> F(M) -> 0$, and
  $H_0 (F(P)) = coker(F(P_1) -> F(P_0)) iso F(M)$.

  (c) The module $P$, placed in degree $0$, is a projective resolution of
  itself.

  (d) By #rf("horseshoe") and (a), we may compute with resolutions which
  form a short exact sequence $0 -> P' -> P -> P'' -> 0$. This sequence splits
  in each degree. Since $F$ is additive, $0 -> F(P') -> F(P) -> F(P'') -> 0$ is
  again a short exact sequence of complexes, and #rf("les") applies. For the
  naturality of $partial_n$ we refer to #cit("weibel", at: "2.4").
]

Let now $F$ be additive, covariant and left exact. Its
#dfn("right derived functors", key: "derived functor") are defined by
$R^n F (M) = H^n (F(I))$, where $M -> I$ is an injective resolution. If $F$ is
contravariant and left exact, one puts $R^n F (M) = H^n (F(P))$, where
$P -> M$ is a projective resolution. In both cases the analogue of
#rf("derived") holds. There is a natural isomorphism $R^0 F iso F$, and a short
exact sequence $0 -> M' -> M -> M'' -> 0$ gives rise to a long exact sequence
which begins, in the covariant case,
$ 0 -> F(M') -> F(M) -> F(M'') ar(partial) R^1 F (M') -> R^1 F (M) -> dots.c. $

Let $F$ again be right exact. A module $Q$ is
#dfn($F$ + "-acyclic", key: "acyclic module") if $L_n F (Q) = 0$ for all $n > 0$. Projective modules are $F$-acyclic for every
$F$. Resolutions by acyclic modules are often easier to write down than
projective resolutions, and they serve the same purpose.

#theorem(lab: "acyclic-resolution")[
  Let $Q -> M$ be a resolution of $M$ by $F$-acyclic modules. Then
  $L_n F (M) iso H_n (F(Q))$ for all $n$.
]
#proof[
  For $n = 0$ this follows from the right exactness of $F$, as in
  #rf("derived");(b). Let $K$ be the kernel of the augmentation $Q_0 -> M$. The
  long exact sequence of $0 -> K -> Q_0 -> M -> 0$ gives
  $ L_1 F (M) iso ker(F(K) -> F(Q_0)), quad L_n F (M) iso L_(n-1) F (K) quad (n >= 2). $
  The complex $Q_(bullet + 1)$ is a resolution of $K$ by $F$-acyclic modules.
  In particular $F(K) = coker(F(Q_2) -> F(Q_1))$, and the first isomorphism
  identifies $L_1 F (M)$ with $H_1 (F(Q))$. For $n >= 2$ we argue by induction
  on $n$, the assertion being assumed for all modules and all acyclic
  resolutions. It gives
  $L_(n-1) F (K) iso H_(n-1) (F(Q_(bullet + 1))) = H_n (F(Q))$.
]

The passage from $M$ to $K$ in this proof is called
#dfn("dimension shifting").

#section("Tor and Ext")

// Kept in one piece so that the section heading does not end a page.
#block(breakable: false, above: 1.05em, below: 1.05em, definition(lab: "tor-ext")[
  Let $N$ be a module. For a right module $M$ we define
  $ Tor_n^R (M, N) = L_n (- times.o_R N)(M), $
  and for a left module $M$ we define
  $ Ext_R^n (M, N) = R^n Hom_R (M, -)(N). $
])

Thus $Tor_n^R (M, N) = H_n (P times.o_R N)$ for a projective resolution
$P -> M$, and $Ext_R^n (M, N) = H^n (Hom_R (M, I))$ for an injective resolution
$N -> I$. By #rf("derived") there are natural isomorphisms
$ Tor_0^R (M, N) iso M times.o_R N, quad Ext_R^0 (M, N) iso Hom_R (M, N), $
and a short exact sequence in the variable that was resolved gives a long
exact sequence. The definitions treat the two variables differently. The
following theorem shows that the asymmetry is only apparent.

#theorem(name: "Balance", lab: "balance")[
  Let $P -> M$ and $Q -> N$ be projective resolutions. There are natural
  isomorphisms
  $ Tor_n^R (M, N) iso H_n (M times.o_R Q), quad Ext_R^n (M, N) iso H^n (Hom_R (P, N)). $
]

The proof is given in Chapter III, as #rf("balance-proof"). It does not depend
on anything in the rest of this section, and we use the theorem from now on.
It follows that $Tor_n^R (M, N)$ vanishes for $n > 0$ if either $M$ or $N$ is
projective, that $Ext_R^n (M, N)$ vanishes for $n > 0$ if $M$ is projective or
$N$ is injective, and that both functors have long exact sequences in each
variable.

#example(lab: "tor-z")[
  Let $R = ZZ$ and let $N$ be an abelian group. For an integer $m != 0$ write
  $N[m] = {x in N : m x = 0}$. Applying $- times.o N$ and $Hom(-, N)$ to the
  resolution of $ZZ slash m$ in #rf("resolutions");(a) gives the complexes
  $ 0 -> N ar(m) N -> 0 quad "and" quad 0 -> N ar(m) N -> 0, $
  the first in degrees $1$ and $0$, the second in degrees $0$ and $1$. Hence
  $ Tor_1^ZZ (ZZ slash m, N) iso N[m], quad Ext_ZZ^1 (ZZ slash m, N) iso N slash m N, $
  and both functors vanish in higher degrees. In particular, for $n != 0$,
  $ Tor_1^ZZ (ZZ slash m, ZZ slash n) iso ZZ slash d iso Ext_ZZ^1 (ZZ slash m, ZZ slash n), quad d = gcd(m, n). $
  The functor $Tor$ takes its name from this example. For every abelian group
  $N$, the group $Tor_1^ZZ (QQ slash ZZ, N)$ is the torsion subgroup of $N$
  (Exercise 5).
]

#example(lab: "dual-numbers")[
  Let $R = k[x] slash (x^2)$ as in #rf("resolutions");(c). Applying
  $- times.o_R k$ to the resolution given there, we obtain a complex with zero
  differentials and $k$ in each degree $n >= 0$, since $x$ acts as zero on
  $k$. Hence $Tor_n^R (k, k) iso k$ for all $n >= 0$. If $k$ had a projective
  resolution with $P_n = 0$ for $n > N$, then $Tor_n^R (k, k)$ would vanish
  for $n > N$. The least $N$ for which a module has such a resolution is
  called its #dfn("projective dimension"). There is none for $k$, and one says
  that the projective dimension of $k$ is $happy(infinity)$.
]

#proposition(lab: "tor-ideals")[
  Let $R$ be commutative and let $frak(a)$ and $frak(b)$ be ideals of $R$. Then
  $ Tor_1^R (R slash frak(a), R slash frak(b)) iso (frak(a) inter frak(b)) slash frak(a) frak(b). $
  If $x in R$ is a non-zero-divisor and $M$ is a module, then
  $ Tor_1^R (R slash x R, M) iso {u in M : x u = 0}, quad Ext_R^1 (R slash x R, M) iso M slash x M. $
]
#proof[
  The sequence $0 -> frak(a) -> R -> R slash frak(a) -> 0$ gives an exact
  sequence
  $ 0 = Tor_1^R (R, R slash frak(b)) -> Tor_1^R (R slash frak(a), R slash frak(b)) -> frak(a) times.o_R R slash frak(b) -> R slash frak(b). $
  Here $frak(a) times.o_R R slash frak(b) = frak(a) slash frak(a) frak(b)$, and
  the kernel of $frak(a) slash frak(a) frak(b) -> R slash frak(b)$ is
  $(frak(a) inter frak(b)) slash frak(a) frak(b)$. The second statement is
  proved as in #rf("tor-z"), with the resolution of #rf("resolutions");(b).
]

The module ${u in M : x u = 0}$ is the #dfn("annihilator") of $x$ in $M$.

We turn to $Ext^1$. An #dfn("extension") of $M$ by $N$ is a short exact
sequence
$ xi: quad 0 -> N -> E -> M -> 0. $
Two extensions $xi$ and $xi'$ are
#dfn("equivalent", key: "extension!equivalence of") if there is a homomorphism
$E -> E'$ which induces the identity on $N$ and on $M$. Such a homomorphism is
an isomorphism by the Five Lemma, so that this is an equivalence relation.

#theorem(lab: "extensions")[
  There is a bijection between the set of equivalence classes of extensions of
  $M$ by $N$ and $Ext_R^1 (M, N)$. The class of the split extension corresponds
  to $0$.
]
#proof[
  Let $xi$ be an extension. The long exact sequence for $Hom_R (M, -)$ contains
  $ Hom_R (M, E) -> Hom_R (M, M) ar(partial) Ext_R^1 (M, N), $
  and we put $Theta(xi) = partial(1_M)$. Equivalent extensions have the same
  image, by the naturality of $partial$. By exactness $Theta(xi) = 0$ if and
  only if $1_M$ lifts to a homomorphism $M -> E$, that is, if and only if $xi$
  splits.

  To define the inverse, choose a surjection $P -> M$ with $P$ projective,
  and let $j: K -> P$ be the inclusion of its kernel. Since $Ext_R^1 (P, N) = 0$,
  the sequence
  $ Hom_R (P, N) -> Hom_R (K, N) -> Ext_R^1 (M, N) -> 0 $
  is exact. Let $beta: K -> N$ represent a given class, and let $E$ be the
  quotient of $N plus.o P$ by the submodule of all elements
  $(beta(u), -j(u))$ with $u in K$. The maps $N -> E$ and $E -> M$ induced by
  the inclusion of $N$ and the map $P -> M$ form an extension of $M$ by $N$.
  Its equivalence class depends only on the class of $beta$, and the two
  constructions are inverse to each other. The verification is given in
  #cit("maclane", at: "Chapter III").
]

#example(lab: "ext-zp")[
  Let $p$ be a prime. By #rf("tor-z") the group
  $Ext_ZZ^1 (ZZ slash p, ZZ slash p)$ has $p$ elements. There are therefore $p$
  classes of extensions of $ZZ slash p$ by $ZZ slash p$. One of them is split,
  with middle term $ZZ slash p plus.o ZZ slash p$. In the remaining $p - 1$
  classes the middle term is $ZZ slash p^2$. For $p > 2$ these $p - 1$ extensions have
  isomorphic middle terms but are pairwise inequivalent.
]

#exercises[
  + Show that $ZZ slash 2$ is a projective $ZZ slash 6$-module which is not
    free.
  + Show that a direct sum of projective modules is projective and that a
    direct product of injective modules is injective.
  + Let $R$ be a principal ideal domain. Show that an $R$-module $I$ is
    injective if and only if $x I = I$ for every $x != 0$ in $R$.
  + (Schanuel's Lemma.) Let $0 -> K -> P -> M -> 0$ and
    $0 -> K' -> P' -> M -> 0$ be exact with $P$ and $P'$ projective. Show that
    $K plus.o P' iso K' plus.o P$.
  + Show that $Tor_1^ZZ (QQ slash ZZ, N)$ is isomorphic to the torsion subgroup
    of $N$, for every abelian group $N$.
  + Show that $Tor_n^R (M, -)$ commutes with arbitrary direct sums.
  + Let $k$ be a field, $R = k[x, y]$ and $frak(m) = (x, y)$, so that
    $k = R slash frak(m)$. Show that
    $ 0 -> R ar(alpha) R^2 ar(beta) R -> k -> 0, quad alpha(r) = (-y r, x r), quad beta(r, s) = x r + y s, $
    is a free resolution of $k$. Deduce that $Tor_n^R (k, k)$ has dimension
    $1$, $2$, $1$ for $n = 0, 1, 2$ and vanishes for $n > 2$.
  + Let $R$ be commutative. Show that a module $M$ is flat if and only if
    $Tor_1^R (R slash frak(a), M) = 0$ for every finitely generated ideal
    $frak(a)$ of $R$.
  + Show that $Ext_ZZ^1 (QQ, ZZ) != 0$. (Apply $Hom(QQ, -)$ to
    $0 -> ZZ -> QQ -> QQ slash ZZ -> 0$ and compare cardinalities.)
  + Show that the following conditions on a ring $R$ are equivalent: every
    submodule of a projective module is projective; every quotient of an
    injective module is injective; $Ext_R^2 (M, N) = 0$ for all modules $M$
    and $N$.
  + Show that a module $M$ is projective if and only if $Ext_R^1 (M, N) = 0$
    for every module $N$, and that a module $N$ is injective if and only if
    $Ext_R^1 (M, N) = 0$ for every module $M$.
]
