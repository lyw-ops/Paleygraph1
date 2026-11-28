# An unaveraged cubic comparison on the original spatial positions

The critical short-block receiver comparison yields a signed cubic test against the difference of the two actual block means. The fixed mask uses activation and transport heights and keeps the displacement with its original sign. The cubic can retain only distinct, unrelated receiver triples and small source Fourier coefficients. The deductions await independent review.

## A signed cubic from the linear comparison

Use the [short-block exterior comparison](delayed-window-passage-receiver-static-diagonals.md#a-nonnegative-inverse-probe-and-a-sharper-source-band) at critical energy on the original positive-floor orbit. Keep its receiver \(0\le f\le B_\eta\), support \(G\), actual lag \(H\), two actual blocks of length \(L\asymp\sqrt T\), and inverse probe \(g=(I_G+K_{GG})^{-1}f_G\) extended by zero. Write \(R=T^{1/4}\), \(h=Kg\), \(\|f\|_1=\beta T\), \(Y=\bar V_1-\bar V_0\), and \(A=\max(\bar V_0,\bar V_1)\). These averages are over the two actual blocks. The [full exterior estimate before time-dependent cuts](delayed-window-passage-receiver-short-block-resolvent.md#the-fixed-receiver-and-its-synchronized-comparisons), averaged over its starts, gives \(-\langle h,\mathbf1_{G^c}Y\rangle\gg R^2\). The mark costs \(o(R^2)\). Both means have first mass \(O(\sqrt n)\), by the local energy budget at this block length. Their second norms are \(O(R)\).

Discard sites where either \(\bar U_i>\lambda=C_1\beta/T\), for sufficiently large fixed \(C_1\). Each \(\langle\bar U_i,\bar V_j\rangle_{\rm bulk}=O(1)\) by the two-block switching budget. Since \(\|h\|_\infty\ll\beta/\sqrt T\), the absolute deleted score is \(O(R^2/C_1)\). Also discard \(|h|>B\beta^2 T^{-1/2}\) at cost \(O(R^2/B)\) by the prime fourth moment, and discard \(|h|<c/T\) at cost \(O(cR^2)\) by \(\|Y\|_1=O(\sqrt n)\). The two cuts \(|h|<\epsilon A\) and \(A<\epsilon |h|\) each cost \(O(\epsilon R^2)\), using \(|Y|\le A\). Choose \(C_1,B\) large and \(c,\epsilon\) small so that the remaining linear score is \(\gg R^2\).

Let \(N\) be the remaining mask, put \(D=B\beta^2\sqrt T\), and for \(c\le s\le D\) set
\[
 Z(s)=-\sum_{x\in N,\ T|h(x)|\le s} h(x)^3Y(x).
\]
Integrating the identity \(r^{-2}=D^{-2}+\int_r^D2s^{-3}\,ds\) at \(r=T|h(x)|\) gives
\[
 -\langle h,\mathbf1_NY\rangle
   = T^2\left[D^{-2}Z(D)+2\int_c^D Z(s)s^{-3}\,ds\right].        \tag{1}
\]
All the height weights in brackets are nonnegative and their sum is \(c^{-2}\). Hence some fixed cutoff \(s_*\) has \(Z(s_*)\gg T^{-3/2}\). Put \(b=\mathbf1_{N\cap\{T|h|\le s_*\}}Y\) and \(\omega=b/\sqrt n\). The complete same-position pairing satisfies
\[
 -\langle h^3,\omega\rangle\gg T^{-3}.                           \tag{2}
\]
In particular, when \(\beta\asymp T^{-1/4}\), one has \(\|b\|_1\gg\sqrt n\): here \(|h|=O(T^{-1})\) on this mask. The mass concerns the displacement of the block means themselves. Both the cubic mask and the probe are fixed across the two time blocks, and the actual full credit used in selecting \(f\) is retained.

## Distinct triples and short relations

Expand \(h^3\) as the sum of \(g_i g_j g_k K_{x,i}K_{x,j}K_{x,k}\) over ordered triples. The repeated-center part is
\[
 3h\sum_i g_i^2K_{\cdot,i}^2-2\sum_i g_i^3K_{\cdot,i}^3.
\]
Its pairing with \(b\) is \(O(R^4/n+R/n)=O(T^{-2})\). The first bound is flatness, \(\|g\|=O(R)\) and Cauchy–Schwarz with \(h,b\). The second uses \(\|g\|_\infty=O(R^{-1})\), \(\|g\|^2=O(R^2)\) and \(\|b\|_1=O(\sqrt n)\).

For an integer \(J\ge1\), also omit all triples with a relation \(a i+b'j+c' k=0\) in the physical cyclic group, with \(a+b'+c'=0\) and \(0<\max(|a|,|b'|,|c'|)\le J\). At least two coefficients are nonzero. Holding the remaining center fixed, the convolution in those two variables is bounded by \(J\|g\|^2\), by Cauchy–Schwarz on the pushforwards under multiplication by the two coefficients. Each pushforward costs the square root of its fiber size, at most the square root of the absolute coefficient. There are \(O(J^2)\) relations, so their total absolute receiver weight is \(O(J^3\|g\|^2\|g\|_1)\). Flatness of the three columns and the first norm of the actual source cost \(O(n^{-1})\) per unit of this weight in the pairing with \(b\). Thus the contribution removed is \(O(J^3\beta T^{-3/2})\). Take \(J^3\beta=o(1)\). In particular at \(\beta\asymp T^{-1/4}\) one may remove all such relations with \(J=o(T^{1/12})\).

Call the remaining cubic row \(X_3\). Then (2) holds with \(X_3\), and the [twisted three-column estimate](delayed-window-passage-receiver-cubic-twists.md#twisted-moments-of-the-complete-jacobi-columns) gives \(\|\mathcal F X_3\|_\infty\ll\beta^3\). The termwise bound includes the identity mode and works on any fixed set of triples. The signs of the remaining triples are preserved throughout.

## Removing the largest source modes from the same-position score

On the mask, \(|Y|\le A\ll |h|\) and \(|h|\ge c/T\). Hence \(|\omega|\ll |h|^2/R^2\), while \(\|\omega\|_1=O(1)\) and \(\|\omega\|=O(T^{-5/4})\). Set \(W=h^2\) and use counting convolution and the nonunitary spatial transform. Pointwise,
\[
 |\omega*\check\omega|\ll R^{-2}W*|\check\omega|.
\]
Using \(\mathcal F W(1)=O(R^2)\), \(|\mathcal F W(z)|\ll\beta^2R^2\) at nonconstant modes, and Plancherel yields
\[
 \sum_{z\in Q}|\mathcal F\omega(z)|^4
 = n\|\omega*\check\omega\|^2\ll 1+\beta^4 T^{1/2}.             \tag{3}
\]
This applies to the signed actual block contrast. In the range \(\beta=O(T^{-1/8})\), erase all modes \(|\mathcal F\omega|>B_T\beta\) for any \(B_T\to\infty\) with \(B_T\beta=o(1)\). By (3), their total absolute Fourier contribution to the pairing with \(X_3\) is at most
\[
 \frac{C\beta^3}{n}\,(B_T\beta)^{-3}=o(T^{-3}).                   \tag{4}
\]
On the remaining modes each product \(|\mathcal F X_3\cdot\overline{\mathcal F\omega}|\) is \(O(B_T\beta^4)\). Thus one can additionally remove any \(o(\beta^{-4}/B_T)\) prescribed modes at subcritical cost, or all modes on which that product has nonnegative real part when estimating the negative pairing. The necessary signed upper bound now concerns the distinct-triple cubic against this fixed masked difference of genuine block means, with the large individual source modes already removed. A prime-uniform upper bound on that remaining sum would exclude this small-first-norm receiver branch. The other receiver ranges and the original first credited tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-unaveraged-cubic-check.py) uses two actual blocks of three times and one inverse probe. It compares the finite height integral to the direct linear score, checks the repeated-center decomposition on small receiver supports, and omits the distinct triples that form a three-term progression. It also checks the signed autocorrelation identity and the signed score split across Fourier modes. Both settings passed at \(p=997,12553,100049,1000033\). The largest height-integral discrepancy was below \(2.8\times10^{-18}\), and the largest autocorrelation discrepancy was below \(4\times10^{-20}\).

The complete cubic score was positive in these eight finite runs. At \(p=100049\) the default distinct-triple score after removing progressions was about \(-6.83\times10^{-13}\). The finite runs validate identities at the specified cutoffs. The signed lower bound after deletion depends on the asymptotic critical margin.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-unaveraged-cubic-check.py --primes 997 12553 100049 1000033
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-unaveraged-cubic-check.py --primes 997 12553 100049 1000033 \
  --height-factor .04 --relative-factor .0005 --block 2 --credit-cap 1
~~~
