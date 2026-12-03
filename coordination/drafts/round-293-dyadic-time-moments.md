# Dyadic time resolution for the actual high-to-low transfer

Use the genuine R292 decision family, original shared window tests and single complete receiver price, with the prime limit at fixed sufficiently large \(M\). This is a separate refinement of the affine moment estimate in the ongoing R293 report, and awaits independent review. [R292 independent audit](../../research/gpt-independent-audit-292.md) · [R293 affine approximation](../../research/gpt-signed-cross-order-chord-transfer-293.md)

Write \(N=N_T=T^{1/4}\), \(B=\sqrt T\), and \(G=\log(2+T)\). Let \(\delta_s=x_{s+1}-x_s\) in the actual cold orbit. It is enough to use two true-orbit estimates already derived in R276 and R293:
\[
 \|\delta_s\|\ll(1+s)^{-1/4},\qquad
 \sum_{s\ge t}\|\delta_{s+j}-\delta_s\|^2
 \le\|x_{t+j}-x_t\|^2\le j^2\|\delta_t\|^2                       \tag{1}
\]
for any valid finite end to the sum. The second estimate follows from the firmly nonexpansive midpoint applied across a lag and monotonicity of the speed. No sign of the cold energy difference is required. [Cold speed](../../research/gpt-independent-audit-276.md)

## A bound on a dyadic slab

Let \(I=[t,2t)\cap\mathbb Z\) with \(t\ge1\), truncated as needed, and partition it into disjoint consecutive blocks of length at most \(h\). Let \(A\) be least-squares projection in time onto affine fields on each block, with a single value on a singleton. For a block of length \(l\ge2\), use its first state and the average of the \(l-1\) internal increments as a comparison line. The sum of squared state errors is bounded by \(l^2\) times the sum of squared deviations of those increments from their mean, by Cauchy–Schwarz on their partial sums. The increment variance equals the sum of squared pair differences over unordered pairs divided by \(l-1\). Hence the total slab error satisfies
\[
 \|(I-A)x\|^2_{\ell^2(I)}\ll h\sum_{j=1}^{h-1}\sum_{s\ge t}
                  \|\delta_{s+j}-\delta_s\|^2
 \ll h^4 t^{-1/2}.                                                    \tag{2}
\]
For each fixed positive lag, a pair of increments internal to a block is used once at most. The outer sums can be stopped wherever the differences cease to exist. Singletons have exactly zero error. Formula (2) also holds on every physical spatial projection that contracts the state differences.

## Choose the time resolution by actual speed

First stop the state-test representation at \(m=b-q\) if using the common-time comparison, with its inherited \(O_M(N/G)\) drift error. Otherwise use the full horizon \(b\). Write \(L\) for a positive length at most the chosen horizon. On \([0,L)\) use a singleton at zero and dyadic slabs starting at \(t=2^j\), truncating the last. On each slab set the block length to
\[
 h(t)=\max\left(1,\left\lfloor B^{1/4}L^{-1/8}t^{1/4}G^{-1/2}\right\rfloor\right).
\]
One may also split blocks at any prescribed \(J\) time boundaries. The squared approximation error on a slab whose block length exceeds one is at most \(O(BL^{-1/2}t^{1/2}/G^2)\) by (2), with zero cost when the block length is one. Summing the geometric series gives \(O(B/G^2)\). The number of blocks is at most
\[
 O\left(1+J+\log(2L)+\sqrt G\,B^{-1/4}L^{7/8}\right),                \tag{3}
\]
since the count in one slab is at most \(1+O(\sqrt G B^{-1/4}L^{1/8}t^{3/4})\). Splitting at prescribed boundaries only decreases the best-fit error and adds at most \(J\) blocks.

For the entire horizon \(L\asymp T\) this uses \(O(T^{3/4}\sqrt G)\) moments with error \(O(N/G)\) in space-time norm. The two fixed-length regimes in the R293 construction use up to \(O(T^{5/6}G^{2/3})\) moments. One can also budget the prefix and the rest separately: apply this construction with \(L=a_0\asymp B\) before \(a_0\), and the full-scale construction on the remaining dyadic slabs with an extra cut at \(a_0\). The prefix then uses \(O(T^{5/16}\sqrt G+J+\log T)\) moments at the same absolute error, while the full combined error remains \(O(N/G)\). This layout can keep the exact original lag-window and comparator times as prescribed boundaries. [Common time m](round-293-common-time-window-and-comparator.md)

## Return to the same signed scalar

Use R292's original physical multiplier, low-order projection and projected bank adjoint for the chosen state-test sequence, including both window signs. Its actual high field is \(h_s=(I-\mathcal P)D_s K\lambda_{s+1}/2\) and \(\|h\|_{\ell^2_s\ell^2_i}=O_M(1)\). Write \(A\) for the time projection above. Then
\[
 \left|\sum_s\langle x_s,h_s\rangle-\sum_s\langle x_s,(Ah)_s\rangle\right|
 =|\langle (I-A)x,h\rangle|\ll_M N/G.                                \tag{4}
\]
Equivalently only the pair of signed spatial fields \(\sum_{s\in I'}h_s\) and \(\sum_{s\in I'}(s-\bar s)h_s\) for each block \(I'\) is needed. Their coefficients are the corresponding time mean and slope of \(x\). The projection applies to the whole actual product. There is no independent replacement of the two multiplier factors and no factor in the number of exact orders. Everything in the original marked comparator, spatial error and donor residual remains as in the selected R292 or common-time ledger. The size and sign of the retained moments against that credit still require a bound on the qualifying family.

## Finite replay

At \(p=181\), the nonzero enlarged R292 control admits an explicit 1024-bit Arb check on blocks with cuts \(0,2,6,10,14,18,20\). The checker reconstructs the entire physical high field before fitting it, checks orthogonality to the two moments in every block and verifies the comparison-line error bound. The exact ledger reproduces total high transfer \(+0.003392609632\); the blockwise affine moments give \(+0.003393333332\), with signed discarded part \(-0.000000723700\). The absolute product bound in (4) is \(0.001689054491\) on this finite control. Equalities are tested with outward residuals of absolute bound below \(10^{-50}\). The illustrative block sizes test the algebra, while the growing-rank estimate (3) is analytic. [Replay script](round-293-dyadic-time-moments-check.py)
