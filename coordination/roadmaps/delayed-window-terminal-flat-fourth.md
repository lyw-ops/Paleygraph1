# Terminal fourth-moment saturation on the high-credit band

At critical total energy the actual terminal negative row forces fourth-moment saturation on every sufficiently large subset of the high-credit band. Four disjoint subsets of order \(\sqrt T\) can retain a positive complete mixed moment and a common negative plateau on that row. Their mixed moment can also omit frequency inversion collisions at a smaller order of error. The deductions await independent review.

## One terminal row tests all large subsets

Keep \(n=(p-1)/2\asymp T^3\), \(R=T^{1/4}\), \(b=4T\), the original floor \(1/T\), and \(B_\eta\) with its full original credit. In the critical regime \(M=O(R^2)\), the [terminal estimates](delayed-window-receiver-fourth-moment.md#bounded-terminal-mass-at-critical-energy) for \(V=A_{-,b}\) give

\[
 \|V\|_1\ll\sqrt n,\qquad \|V\|\ll R,\qquad
 \|P_+V\|\ll R^{-1},\qquad V\ge B_\eta\quad\text{off the mark}.
\]

Fix \(\delta>0\) and put \(E=\{i\ne0:B_\eta(i)\ge\delta/R\}\). For every \(S\subset E\) with \(m=|S|\), use \(K V=-V+JV+2P_+V\) and put \(u=K\mathbf1_S\). Then

\[
 -\langle u,V\rangle
 \ge\delta m/R-O(m/\sqrt n+\sqrt m/R).                           \tag{1}
\]

For \(m\ge T^{3/4}\) this is \(\gg_\delta m/R\) at sufficiently large \(T\). The terminal projection gives this margin for every receiver first norm and either short-block sign.

The [complete four-shift estimate](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) gives \(\|u\|_4^4\ll m^4T^{-9/2}\) for this size range. Set \(L_m=mT^{-7/4}\). In the negative part of (1), outputs with \(-u<cL_m\) cost \(O(c m/R)\) by \(\|V\|_1\). Outputs with \(-u>C L_m\) cost \(O(m/(C R))\) by Cauchy–Schwarz and \(\|\mathbf1_{|u|>CL_m}u\|\le\|u\|_4^2/(CL_m)\). Choose \(c\) small and \(C\) large depending on the fixed margin. The middle band then carries \(\gg_\delta\sqrt n\) first mass of \(V\), since \(|u|\le C L_m\) there. The fourth-moment bound limits the band to \(O_\delta(T^{5/2})\) sites.

The mass of \(V\) above \(B/T\) is \(O(\sqrt n/B)\) by \(\|V\|^2\ll R^2\). Within the middle band, the mass below \(a/T\) is \(O_\delta(a\sqrt n)\) by its cardinality bound. Choosing \(a,B\) once for this margin gives a set \(D\) with

\[
 |D|\asymp_\delta T^{5/2},\qquad
 -u(x)\asymp_\delta L_m,\qquad V(x)\asymp_\delta T^{-1}\quad(x\in D). \tag{2}
\]

In particular \(D\) is outside \(E\) for large \(T\). On this same set the floor product gives \(A_{+,b}(x)=O_\delta(n^{-1})\). Each \(S\) selects its own \(D\) within the fixed terminal band for \(V\).

Let \(m_4(i_1,\ldots,i_4)=n^{-1}\sum_x\prod_{\nu=1}^4\sqrt n K_{x,i_\nu}\) as in the [flat short-block test](delayed-window-passage-receiver-flat-fourth.md#a-plateau-and-a-saturated-fourth-moment). By (2),

\[
 \sum_{S^4}m_4=n\|u\|_4^4\gg_\delta m^4/\sqrt p .
\]

The repeated-center contribution is \(O(m^2+p^{-1/2}m^3)\). Thus, for all \(m\ge C_\delta T^{3/4}\) with \(C_\delta\) sufficiently large, the normalized mean of \(\sqrt p\,m_4\) over the ordered distinct quartets is bounded below by a positive constant depending on the fixed hypotheses. This remains true after omitting every nonzero translation-invariant relation of coefficient bound \(J=o(m^{1/4})\), by the count \(O(J^4m^3)\) and the termwise distinct bound. In particular a uniform little-oh estimate for such flat subsets of \(E\) would give \(|E|=O_\delta(T^{3/4})\). By the [receiver local mass bound](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites), that would make the entire band \(B_\eta\ge\delta/R\) cost \(O_\delta(T^{1/4})\) in squared tail mass. This excludes the smallest-first-norm obstruction and removes the high-credit-height band from the other critical branches as well.

## Four disjoint sparse samples with one common plateau

Suppose \(m\ge C_\delta T^{3/4}\) and choose a uniformly random ordered family \(S_1,\ldots,S_4\subset S\) of four disjoint sets of size \(s=\lceil A\sqrt T\rceil\), for a large fixed \(A\). For a given ordered distinct physical quartet the probability of membership in \(S_1\times\cdots\times S_4\) is \(s^4/(m)_4\). Therefore the normalized mixed sum

\[
 Q_*=\frac{\sqrt p}{s^4}
 \sum_{\substack{i_\nu\in S_\nu\\\text{retained physical quartets}}}m_4(i_1,\ldots,i_4)             \tag{3}
\]

has expectation the normalized positive distinct mean on \(S\), with the same relation cuts if used. The mixed sum is bounded in absolute value by a uniform constant by the fixed-degree bound for distinct centers. It exceeds a fixed positive constant with probability bounded below independently of \(p\).

For \(x\in D\), the mean of \(u_j(x)=K\mathbf1_{S_j}(x)\) is \((s/m)u(x)\), and its variance is at most \(O(s/n)\) by sampling without replacement and \(\|K\|_{\max}\ll n^{-1/2}\). Chebyshev gives probability \(O_\delta(\sqrt T/s)\) that any of the four samples differs from its mean by at least \(c sT^{-7/4}/2\), where \(c\) is the lower height constant in (2). The expected fraction of bad outputs in \(D\) has this same bound. By Markov, the probability of losing more than half of \(D\) is \(O_\delta(1/A)\). Choose \(A\) large enough to make this probability smaller than the lower probability of a fixed positive \(Q_*\). Thus there exist four disjoint sets of size \(\asymp_\delta\sqrt T\) with \(Q_*\gg_\delta1\) and with

\[
 |D'|\asymp_\delta T^{5/2},\qquad
 -K\mathbf1_{S_j}(x)\asymp_\delta sT^{-7/4}\quad(x\in D',\ 1\le j\le4),
 \qquad D'\subset D.                                               \tag{4}
\]

They stay in the same actual band \(E\) and share the same terminal output sites.

## Completing the coincident frequency terms

For four distinct physical centers write \(m_4=n^{-2}\sum\) over \(z_\nu\in Q\) with \(z_1z_2=z_3z_4\). The summand is \(\prod_\nu \kappa(z_\nu)i_\nu(z_\nu)^{-\varepsilon_\nu}\), with \(\kappa(z)=\chi(1-z)\) and \(\varepsilon=(1,1,-1,-1)\). The sum restricted to terms with any common inversion orbit \(\{z,z^{-1}\}\) among the four slots is \(O(n)\) before the \(n^{-2}\) factor.

For one prescribed equality \(z_b=z_a^\sigma\), \(\sigma=\pm1\), the matched sign product is \(1-\mathbf1_{z_a=1}\). The matched group's exponent in the resonance is \(\varepsilon_a+\sigma\varepsilon_b\). If it vanishes, the other two frequencies are forced equal or inverse to each other. Both sign products are then squared, and the two phase characters are nontrivial because they are differences of distinct physical centers. Each sum with the identity omitted is \(-1\). If that exponent is \(\pm2\), put \(r=z_a\) and write the resonance as \(r^2=t=u^{\pm1}v^{\pm1}\) for the other two frequencies \(u,v\). After temporarily including \(r=1\), the weighted root sum for a character \(\vartheta\) of \(Q\) is either zero or

\[
 \sum_{r^2=t}\vartheta(r)=(1+\nu(t))\lambda(t),
\]

where \(\nu\) is the order-two character of \(Q\). It is zero if \(\vartheta\) is nontrivial on the kernel of squaring. Otherwise the character induced on \(Q^2\) extends to \(\lambda\) on \(Q\). Each of the two root-sum terms separates as two complete sums of \(\kappa\) against characters, each \(O(\sqrt p)\) by flatness of \(K\). The correction at \(r=1\) has at most \(n\) terms. This proves \(O(n)\) for every single equality or inverse equality.

For intersections of distinct equalities, a connected component with at least three slots leaves \(O(n)\) terms, since a possible remaining singleton is determined by the resonance. Prescribing both orientations on one slot pair also leaves \(O(n)\) terms, since the pair is fixed to a self-inverse value and the other pair has at most one free variable. The remaining case of two disjoint pairs has \(O(n)\) terms if either pair exponent in the resonance is nonzero, since that exponent is \(\pm2\). If both exponents vanish, the two squared signs give again two independent \(-1\) sums. Inclusion–exclusion over the twelve possible equalities now gives the claimed bound. It applies independently of any physical short-relation cuts.

In particular \(Q_*\) in (3) changes by \(O(p^{-1/2})\) when all common inversion orbits are removed from its complete phase sum. The original high band therefore requires disjoint physical supports, distinct positional inversion orbits, and the common terminal plateau (4) at the same time. The prime-uniform cancellation of this signed remainder and the first credited tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-terminal-flat-fourth-check.py) compares the exact terminal pairing underlying (1) with the direct Paley transport on the full positive credited support for \(p=997,12553,100049\) at \(\eta=0.005\). The largest absolute discrepancy was below \(9.0\times10^{-16}\). For four prescribed quartets at each of \(p=29,37,41,97\), it also enumerates all resonant terms, checks the full mean against the spatial kernel, and compares the twelve individual coincidence sums with their completed formulas. The largest absolute unnormalized coincidence discrepancy was below \(3.2\times10^{-13}\). These floating-point checks exercise the identities at finite sizes.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-terminal-flat-fourth-check.py
~~~
