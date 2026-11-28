# Spatial correlations of the actual signed receiver sources

The original signed short-block test gives a nonnegative source law at each retained start. One squared Jacobi transport dominates all these laws pointwise. The complete two-shift estimate bounds the spatial correlations of the laws at any two retained times. In the thinnest receiver range the same argument gives a fixed plateau of an actual negative block mean whose additive energy is of the uniform order. The deductions await independent review.

## A common majorant for the signed contributions

Use the [short-block source band](delayed-window-passage-receiver-static-diagonals.md#a-nonnegative-inverse-probe-and-a-sharper-source-band) on the original positive-floor orbit at critical energy. Keep the actual receiver \(0\le f\le B_\eta\), its support \(G\), its inverse probe \(g=(I_G+K_{GG})^{-1}f_G\) extended by zero, the synchronized lag \(H\), and the two actual blocks of length \(L\asymp\sqrt T\). Write \(R=T^{1/4}\), \(\|f\|_1=\beta T\), and \(h=Kg\). In particular \(g\) is nonnegative, \(\|g\|\ll R\), \(\|g\|_1\ll\beta T\), and the receiver restriction gives \(T^{-1/4}\ll\beta=O(1)\).

At each retained start \(t\), write \(Y_t=V_{t+H}-V_t\). The actual band \(M_t\), off \(G\) and the mark, has \(-hY_t>0\), \(|h|\asymp |Y_t|\asymp\max(V_t,V_{t+H})\), and \(c/T\le |h|\le C\beta^2 T^{-1/2}\). Its instantaneous and block-mean positive heights are \(O(\beta/T)\). For the original signed score \(S_t=-\langle h,\mathbf1_{M_t}Y_t\rangle\gg R^2\), define
\[
 \nu_t(x)=\frac{-h(x)Y_t(x)\mathbf1_{M_t}(x)}{S_t},\qquad W(x)=|h(x)|^2 .
\]
Thus \(\nu_t\) is a probability, and the same \(W\) gives
\[
 0\le\nu_t\ll W/R^2,\qquad
 \|\nu_t\|_\infty\ll\beta^4 T^{-3/2}.                              \tag{1}
\]
If one restricts a law to any subpart carrying at least a fixed fraction of its signed score and normalizes again, both bounds hold with constants depending on that fraction. The sign choice is already part of \(M_t\).

## Correlation across actual times

Use counting convolution on the physical character group \(X=\widehat Q\), and put \(\check b(x)=b(-x)\). For any nonnegative row \(b\), pointwise domination gives \((\nu_t*b)(s)\ll R^{-2}(W*b)(s)\). The [two-shift calculation for the squared transport](delayed-window-passage-receiver-mask-translations.md#transfer-to-translated-masks) applies with \(h=Kg\), using the sign zero at unity. In the nonunitary transform \(\mathcal F u(z)=\sum_x u(x)\overline{x(z)}\),
\[
 \mathcal F W(1)=\|h\|^2\ll R^2,qquad
 \sup_{z\ne1}|\mathcal F W(z)|\ll p^{-1/2}\|g\|_1^2\ll\beta^2R^2 .
\]
The nonconstant estimate follows by expanding the two transported columns and using the [complete multiplicative character-sum bound](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf#page=4). Plancherel, separating the constant frequency, therefore gives
\[
 \boxed{\ \|\nu_t*b\|^2,\ \|\nu_t*\check b\|^2
         \ll \frac{\|b\|_1^2}{n}+\beta^4\|b\|^2 .\ }              \tag{2}
\]
Here each physical squared norm is a counting sum. The bound is uniform over the same actual starts and over all nonnegative \(b\). In particular, using (1) for another retained start \(t'\),
\[
 \|\nu_t*\nu_{t'}\|^2+\|\nu_t*\check\nu_{t'}\|^2
       \ll n^{-1}+\beta^8 T^{-3/2}.                                 \tag{3}
\]
This holds for any pair of retained times, including equal times and independently retained fixed fractions of the two scores. When \(\beta=O(T^{-3/16})\), any set carrying a fixed positive mass of either convolution must have cardinality \(\gg n\), by Cauchy–Schwarz. In particular the sum and difference sets of the corresponding positive-contribution supports are macroscopic. For either selected actual negative row \(V_s\) of normalized mass bounded above and below, take \(b=V_s/\|V_s\|_1\). The second term in (2) is then \(O(\beta^4 T^{-5/2})\), and any set carrying a fixed positive fraction of this mixed convolution again has \(\gg n\) points when \(\beta=O(T^{-1/8})\). The upper mass bound is the one in the short-block test. The lower mass bound at these ages follows from the root product, the opposite-sector velocity errors \(o(1)\), and flatness as in the [terminal mass argument](delayed-window-negative-parity-convolution.md#two-opposite-parity-cosets), which uses only these three bounds.

## A fixed plateau at first norm of order \(T^{3/4}\)

Suppose \(\beta\asymp T^{-1/4}\). Each retained \(M_t\) has size \(\asymp T^{5/2}\), and every element has \(|h|\asymp T^{-1}\). All masks lie in the one set \(P=\{|h|\ge c/T\}\) of size \(O(T^{5/2})\) by \(\|h\|^2\ll R^2\). Split each \(M_t\) according to which actual negative row is larger. At \(\gg L\) starts, the same endpoint index \(j\in\{0,1\}\) has a submask of size \(\gg T^{5/2}\), by choosing the larger part at each start and then using pigeonhole. Every incidence of a site with such a submask has \(V_{t+jH}(x)\gg 1/T\). The number of incidences is \(\gg L T^{5/2}\). Since the universe has size \(O(T^{5/2})\), at least \(\gg T^{5/2}\) sites occur at least \(c_1 L\) times for sufficiently small fixed \(c_1>0\). These sites have \(\bar V_j\gg1/T\) and both \(\bar U_i=O(\beta/T)\). The first norm bounds of the two negative means allow deletion of sites where either exceeds \(C_1/T\), which removes at most \(O(T^{5/2}/C_1)\) sites. The remaining set \(D\) has size \(\asymp T^{5/2}\), \(\bar V_j\asymp1/T\), and carries \(\gg\sqrt n\) first mass of this actual block mean.

The uniform probability \(\pi_D=\mathbf1_D/|D|\) also satisfies \(\pi_D\ll W/R^2\), since \(W\gg T^{-2}\) on \(P\). Hence (2) applies to \(\pi_D\) as its first argument. With \(b=\pi_D\) it gives
\[
 \left\|\mathbf1_D*\mathbf1_{-D}\right\|^2\ll |D|^4/n,                 \tag{4}
\]
and the same bound for the sum convolution. The lower bound with factor one follows from the counting first norm \(|D|^2\) and Cauchy–Schwarz on all \(n\) sites. Both bounds hold for subsets of \(D\) of any fixed positive relative size, with constants depending on that fraction. Thus the whole critical contribution in this first-norm range cannot be located on a collection of favorable sources with sublinear sum or difference set at any retained start. It also forces a fixed high-mass plateau with (4) in one of the original block means. The available trajectory estimates leave the existence of such a plateau open. The prime-uniform signed score bound and the first credited tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-source-correlations-check.py) uses two actual pairs of three-time blocks per prime. It forms the same inverse probe across each pair of blocks and checks the pointwise majorant, mixed correlations with the actual negative rows, sampled direct convolutions and the variance identity. Two settings passed at \(p=997,12553,100049\). At \(p=1000033\) those finite cutoffs left too few retained starts in at least one block. The wider finite cutoffs in the third command gave three sources per block and passed. The largest direct discrepancy across the successful runs was below \(1.3\times10^{-17}\), and the largest variance discrepancy relative to the larger of the computed variance and one was below \(1.4\times10^{-15}\). The plateau argument uses the hypothetical critical margin and is separate from these floating-point identity checks.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-source-correlations-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-source-correlations-check.py --primes 997 12553 100049 \
  --height-factor .04 --relative-change .012 --block 2 --credit-cap 1
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-source-correlations-check.py --primes 1000033 \
  --height-factor .5 --relative-change .0003 --minimum-transport 1e-9
~~~
