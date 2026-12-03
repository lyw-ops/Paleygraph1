# Time localization of the single physical marked readout

Use the genuine decision family, the actual combined tests ending at \(m=b-q\), and the original single price. Take qualifying primes first at each sufficiently large fixed \(M\). This calculation extends the unweighted marked loss and awaits independent review. [Unified clamped ledger](round-294-one-clamped-mark-readout.md) · [Actual marked direction variation](round-293-mark-direction-variation.md) · [R294 warm class report](../../research/gpt-warm-class-signed-mixing-294.md)

Write \(N=T^{1/4}\), \(B=\sqrt T\), \(\chi_s=x_s(0)\), \(g_s=\sqrt{\chi_s^2+4}/2\) and \(k_s=(K\lambda_{s+1})(0)\) for the *one* original combined adjoint on the clamped subspace. Thus \(\|k\|_{\ell^2_{s<m}}=O_M(1)\), and the only marked scalar in the ledger is \(\sum_{s<m} g_s k_s\). All statements below use this same adjoint.

## A growing prefix and late strip in the combined representation

Let \(\mu_s=j^*A_s\) be the actual mean, and \(E_s=\|x_s\|^2\). At each step the genuine flat kernel gives
\[
 |\chi_{s+1}|\le\tfrac12|\chi_s|+L_K\mu_s.
\]
The cold identity summed over an interval \([t,u)\) yields \(\sum_{t\le s<u}\mu_s^2\le u-t+(E_t-E_u)/2\). Solving the stable scalar inequality for \(|\chi_s|\) and using the bounded \(\ell^1\) norm of the geometric kernel gives
\[
 \sum_{t\le s<u}g_s^2\ll (u-t)+[E_t-E_u]_++\chi_t^2 .               \tag{1}
\]
In particular \(\sum_{s<L}g_s^2=O(L)\) from the true zero start, so the absolute work on any subset of the first \(L=\lfloor B/G^2\rfloor\) times is \(O_M(N/G)\). This removes part of the **combined** work in the clamped representation and does not divide the original bank or receiver charge by the number of retained orders. It is separate from the orderwise prefix deletion in the warm class formula.

Also \(\sup_{b-2B\le s\le b}g_s=O(1)\). In fact on a slightly larger window \([b-3B,b]\) the true terminal speed and endpoint energy imply \(\|x_s\|=O(N)\), whence \(\mu_s^2=O(1)\) by the pointwise energy identity. The scalar recurrence suppresses its initial value geometrically before the smaller window begins, using the global \(O(T^{1/8})\) height bound. Thus arbitrary selected subsets of at most \(B/G^2\) times of this late window contribute \(O_M(N/G)\) in the absolute sum as well. More generally (1) applies to any interval with its actual energy drop. None of these deletions modifies the full warm gate or the original threshold.

## Uses of the actual marked speed inside the surviving interval

Write \(a_s=\operatorname{arsinh}(\chi_s/2)\), so \(g_s=\cosh a_s\). The marked same-orbit secant identity and midpoint loss give \(\sum_{s\ge t}|a_{s+1}-a_s|^2\ll(1+t)^{-1/2}\). On \([t,2t]\) for \(t\ge1\), the marked height bound improves locally to \(|\chi_s|\ll t^{1/8}\), using its scalar recursion and the actual cold speed. Therefore
\[
 \sum_{t\le s<2t}|g_{s+1}-g_s|^2\ll t^{-1/4}.                      \tag{2}
\]
Indeed the derivative of \(\cosh\) between the two hyperbolic mark heights is bounded by the larger of their absolute sinh values, at most \(O(t^{1/8})\). The time tail in (2) is always cut at the last genuine step used.

Use dyadic slabs \([t,2t)\) with \(t=1,2,4,\ldots\) and a singleton at zero. On each slab, use consecutive blocks of length at most
\[
 h(t)=\max(1,\lfloor t^{3/8}/G\rfloor).
\]
Their squared error in approximating \(g_s\) by its arithmetic mean per block is \(O(h(t)^2t^{-1/4})\) on the whole slab: compare with the first entry on each block and bound its partial sums of increments by Cauchy–Schwarz. Singletons have exactly zero error. When \(h(t)>1\), the slab error is \(O(t^{1/2}/G^2)\). The geometric sum gives \(\|g-A g\|_{\ell^2_{s<m}}=O(N/G)\), where \(A\) is this piecewise constant projection. The number of blocks is \(O(T^{5/8}G)\), because a slab needs at most \(1+O(Gt^{5/8})\). Extra cuts at the two deletion boundaries, at original window endpoints, or at \(m\), add only their count and improve best-fit error.

By the unweighted marked loss the error is \(O_M(N/G)\) even as an absolute sum of products with \(k_s\). Consequently the whole signed mark term depends, up to that two-sided error, on the **one scalar sum** \(\sum_{s\in I}k_s\) on each retained block \(I\), with the actual coefficient \(|I|^{-1}\sum_{s\in I}g_s\). One can drop the early and late subsets just paid above, then choose the blocks on the survivors. The two signed tests still use their combined physical adjoint. The unpaid step is to bound these signed block readings jointly against the original \(\Theta+V\) and spatial term, on the genuine family.

## Finite replay

On the original \(p=181\), \(m=18\) physical fixture, five illustrative blocks with endpoints \(0,2,6,10,14,18\) give a signed approximation error of \(1.499118323284\times10^{-7}\). The absolute sum of the product errors is \(5.667091768900\times10^{-7}\), below the direct Cauchy–Schwarz bound \(1.130441536993\times10^{-6}\). At 1024-bit Arb precision the checker verifies the exact residual decomposition and each block's squared increment estimate. This replay checks the finite block reduction. The dyadic scale and the signed comparison concern the qualifying-prime limit. [Replay script](round-294-clamped-mark-time-localization-check.py)
