# Warm sign mixing reduces to affine endpoint masses and one possible switch per class

Use the genuine R294 decision family, both zero-start orbits, original bank orders, original gathered injections and both lag windows, with the same spatial Gram and complete pooled price. Write \(N=T^{1/4}\), \(G=\log(2+T)\), \(m=b-q\), \(k=|\mathscr D_\sharp|\), and \(E=\max\mathscr D_\sharp\) for a nonempty bank. As in the preceding two-sided sign-run test, put \(\ell=\lfloor N^2/(kG^2)\rfloor\), use the genuine dyadic starts \(D=2^j\ell<m\), and take its span \(J_D\). The shallow height is \(\tau=N/(G\sqrt{k n T})\). All norms count physical sites, and qualifying primes are taken at fixed sufficiently large \(M\) first. This draft awaits independent review. [Original joint test](../../research/gpt-independent-audit-294.md) · [Two-sided sign-run bound and span](round-295-warm-quotient-long-two-sided-sign-runs.md)

## Fix the signs on short time blocks

Partition each slab \([D,2D)\cap[\ell,m)\) into consecutive blocks \(B=[l,r]\) with at most \(L_D=\max(1,\lfloor J_D/3\rfloor)\) times. Split at the original receiver boundary \(a_0+1\) if needed, so the rule for removing receiver positives is constant inside a block. For signs \(\sigma=\pm1\), retain the actual sites with \(\sigma y_t(i)>0\) at **every** time \(t\in[l-L_D,r+L_D]\), and exclude receiver positives when the original rule applies. Denote the resulting fixed sets by \(S_{B,\sigma}\). All sampled times exist on the actual orbit. At any \(s\in B\), a nonzero site removed by the guard belongs to \(X_{D,J_D}(s)\) from the two-sided sign-run test, since every guard time is at distance at most \(2L_D-1\le J_D\) from \(s\). Therefore, for every order, the squared lift norm summed on the slab of the actual raw sign-run decrement divided by \(n/e\) is \(O(J_D^4D^{-1/2})\). This also follows for each sign mass before taking a minimum. The two signs stay fixed throughout the block.

For a class \(C\) of order \(e\) and an endpoint \(u=l,r\), take the **actual** raw mass
\[
 P_{B,C,\sigma}(u)=\sum_{i\in C\cap S_{B,\sigma}} \sigma y_u(i)\mathbf1_{|y_u(i)|>\tau} .
\]
Let \(P^{\rm lin}_{B,C,\sigma}(s)\) be its affine endpoint interpolation, constant on a singleton. Use as the new bank source
\[
 V_{e,s,C}=\min\{P^{\rm lin}_{B,C,+}(s),P^{\rm lin}_{B,C,-}(s)}.           \tag{1}
\]
Both endpoint masses use the original warm orbit, and the profiles are nonnegative. Large-site caps from R294 are accounted for in the transfer from its \(W'\) through the full warm readout. The endpoint profiles themselves use all guarded sites subject to the original receiver rule and the stated shallow cut.

## Pay the signed interpolation change with the same two budgets

Let \(\tilde y_s\) interpolate the actual physical states \(y_l,y_r\). If \(l<r\), put \(\bar\delta=(y_r-y_l)/(r-l)\). Cauchy–Schwarz first bounds the squared error at a time by \((r-l)\sum_{t=l}^{r-1}\|\delta_t-\bar\delta\|^2\). In the variance formula for the latter sum, Cauchy–Schwarz along each intervening second-difference path gives the block estimate
\[
 \sum_{s=l}^r\|y_s-\tilde y_s\|^2
 \ll L_D^4\sum_{t=l}^{r-2}\|\delta_{t+1}-\delta_t\|^2 .                  \tag{2}
\]
Both sides are zero on a singleton and the error is zero on a two-time block. The warm lag-one loss and the genuine speed give an upper bound \(O(J_D^4D^{-1/2})\) on the sum of (2) over disjoint blocks of the slab. [Warm lag loss and speed](../../research/gpt-signed-recent-warm-increments-295.md)

Let \(U_{\rm guard}(s,C)\) denote the true minority of the two guarded masses at \(s\) before applying the shallow cut. If the endpoint interpolation also used untrimmed endpoints, the normalized class error in (1) would be at most \(\mathcal A_e|y_s-\tilde y_s|\). Indeed on each fixed mask its sign sum is linear and the minimum is 1-Lipschitz in the maximum of the two mass errors. Trimming the actual endpoints changes each normalized interpolated mass by at most \(\tau\); this follows from a convex combination of the two endpoint differences. Consequently the normalized signed difference \((e/n)(U_{\rm guard}-V)\) is bounded pointwise by \(\mathcal A_e|y_s-\tilde y_s|+\tau\). Equivalently one can first compare the real guarded mass to the interpolant of the real **untrimmed** endpoints, then compare the two interpolants, with the latter discrepancy at most \(\tau\). Jensen and (2) give the same squared bound \(O(J_D^4D^{-1/2})\) for the first difference as for the sign-run deletion.

For clarity, the exact offset also applies to a signed raw change \(a=(e/n)D_{\rm raw}\). At each order and time take \(c=2\max_C|a(C)|\) and \(t=t_0+2a-c\). The constant disappears under \(K\), and \(t=|z|-B\) with \(0\le B\le2\sqrt f+4\max_C|a(C)|\). Hence \([t^2-z^2]_+\le(2\sqrt f+4\max_C|a(C)|)^2\). The exact scalar split and the recomputed full-grid adjoint again pay the changed residual by the square root of this budget in counting norms. The maximum still costs at most \(e\) times the squared norm of the lift, before taking a square root. [Constant-offset forcing and loss](round-295-warm-quotient-offset-removes-recent-work.md)

Use the original full raw minority as the starting source for one exact recomputation. Pay its receiver-positive deletion in absolute value using R294, which only needs the bound \(\|Q_{e,s}\|\le B_e\) for the new adjoint. On slabs \(D\le E\), the combined guard and untrimmed interpolation changes cost \(O_M(\sqrt k\,J_D^2D^{1/4})\) by Cauchy–Schwarz in time against the same \(B_e\). On slabs \(D>E\), include both changes in the signed offset, costing \(O_M(\sqrt{kE}\,J_D^2D^{-1/4})\). On all slabs include the trimmed-endpoint correction in the offset, costing \(O_M(\sqrt{k n T}\tau)\). The original prefix has no new offset and is estimated from its own true quotient boundary and contracted new adjoint. No additional injection is made. R294 already connects the **old** trimmed work \(W'\) to the same full warm readout via its own prefix, caps and residual estimates. Combining these two exact readouts, (3) of the two-sided draft makes the total change \(O_M(N/G)\). In particular
\[
 W'=\sum_{e,s\in[\ell,m),C}Q^{\rm lin}_{e,s}(C)V_{e,s,C}+O_M(N/G),          \tag{3}
\]
where \(Q^{\rm lin}\) is the single recomputed adjoint. This transfer leaves the original signed comparator and complete price in the first gate. [R294 deletion and prefix estimates](../../research/gpt-warm-class-signed-mixing-294.md)

## A time-moment formula for the signed remainder

For a block with at least two times put \(u_s=(s-l)/(r-l)\). Each class source in (1) is the minimum of two affine functions of \(u_s\). If the two functions keep the same order, it is one affine function. If they cross at \(v\in(0,1)\), write it as \(p_0+p_1u_s-\Delta(u_s-v)_+\), where the affine part is the earlier smaller profile and \(\Delta\) is the absolute difference of the two slopes. This identity also covers ties at tested times. The exact contraction with the original sign of \(Q^{\rm lin}(C)\) consequently uses only the constant and first time moments of that class's propagated probe, and one weighted moment \(\sum_{s\in B}(u_s-v)_+Q^{\rm lin}_{e,s}(C)\) on crossing blocks. A singleton uses its constant moment. No smoothness of the adjoint is needed. The first-gate bound is the signed comparison of these moments against the unchanged \(L-e_J[\tau_{\rm bank}]-\sum_{s<b}w_s\), with the original shallow receiver probe \(\tau_{\rm bank}\) and both lag legs. This moment formula supplies a narrower time dependence. Its signed upper bound and the first gate remain open.

## Finite replay

The exact rational check tests the switch formula on 200 crossing pairs of endpoint profiles in both crossing directions. On the genuine \(p=181\) enlarged parity bank, an illustrative singleton and five three-time blocks use the same actual warm states and original gathered injections. The 1024-bit Arb replay verifies the endpoint trimming and interpolation bounds, the changed centered residual, and the time-moment formula. The new signed endpoint-moment work is \(+0.000156778146945714\). After restoring its own direct debits, prefix, floor and mark, it gives the same full warm readout \(+0.00135200848128930\) with absolute equality residual below \(10^{-50}\). The prescribed bank at this prime is empty. [Replay script](round-295-warm-quotient-block-endpoint-minima-check.py)
