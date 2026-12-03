# The retained bank is driven by cancellation of opposite signs within quotient classes

Use the genuine decision family, complete receiver price, maximal comparator and retained signed paired windows of R291 and R292. The qualifying-prime limit comes first at each fixed sufficiently large \(M\), then \(M\to\infty\). The calculation below changes the representation of the bank. Its arithmetic and dynamical reductions await independent review. [R291 audit](../../research/gpt-independent-audit-291.md) · [R292 state tests and signed transport](../../research/gpt-joint-pooled-window-credit-292.md)

## The actual orbit projected onto a complete residue grid

For a divisor \(e\mid n\) let \(\mathcal A_e\) average over the physical residue classes modulo \(e\), and \(z_{e,s}=\mathcal A_e x_s\). This projection commutes with the genuine \(K\) and preserves positivity. Write \(x_{s,+}=(x_s)_+\), \(x_{s,-}=(-x_s)_+\), and define the nonnegative periodic vector
\[
 J_{e,s}=\mathcal A_e|x_s|-|z_{e,s}|
       =2\min\{\mathcal A_e x_{s,+},\mathcal A_e x_{s,-}\}.           \tag{1}
\]
The minimum is coordinatewise. It uses the two counting class means at the actual time, rather than a freely chosen class density. It vanishes on every class with only one sign of the cold state. It also satisfies
\[
 J_{e,s}(c)^2\le (\mathcal A_e x_s^2)(c)-z_{e,s}(c)^2
\]
by Cauchy–Schwarz and \((\sqrt a-\sqrt b)^2\le a-b\) for \(a\ge b\ge0\).

Set \(D_{e,s}=\operatorname{diag}(\operatorname{sgn}z_{e,s})\), with zero at a tie, and \(L_{e,s}=(I+KD_{e,s})/2\) on the periodic space. Write \(\kappa_s=\sqrt{x_s(0)^2+4}-|x_s(0)|\in[0,2]\) and let \(e_0\) be the coordinate vector at the actual mark. The genuine cold recurrence, after averaging, is exactly
\[
 z_{e,s+1}=L_{e,s}z_{e,s}
       +\tfrac12K\big(J_{e,s}+\kappa_s\mathcal A_e e_0\big).          \tag{2}
\]
Indeed \(\phi^0(x_s)=|x_s|+\kappa_s e_0\) and \(D_{e,s}z_{e,s}=|z_{e,s}|\). The diagonal in (2) is chosen on the quotient using the actual class mean. The true marked comparator in the rest of the score still uses its cold–warm secant. All of the quotient propagation is contractive because \(\|K\|\le1\), \(\|D_{e,s}\|\le1\), and the periodic space is invariant under both.

If one keeps the mark in the source, it is exactly \(J_{e,s}+\kappa_s\mathcal A_e e_0=2\min(\mathcal A_e A_s,\mathcal A_e C_s)\), using the original cold factors. On classes with \(z_{e,s}\le0\) this is twice the original cold positive activation mean, and on classes with \(z_{e,s}\ge0\) it is twice the original cold negative activation mean. Thus the classwise forcing is tied to the actual occupancy, including at sign ties.

## Transport each exact-order state test using its whole quotient

Use the R292 state tests \(b_j\) in (3), whose negative branch samples successors and whose positive branch uses the two signed window boundary differences. Let \(b_{e,j}=\Pi_e b_j\), with \(\Pi_e=P_e^-+P_e^+\) for the original bank orders only. They are \(e\)-periodic, so \(\langle b_{e,j},x_j\rangle=\langle b_{e,j},z_{e,j}\rangle\). For clarity let \(d_w\) be the R292 backward window length. If \(g_{e,\pm}=P_e^\pm h_e\) are its projected class-lift tests, put
\[
 B_e=2\|g_{e,-}\|+\frac4{d_w}\|g_{e,+}\|.
\]
Then \(\sum_j\|b_{e,j}\|\le B_e\) by the window coefficients. By exact-order orthogonality and the triangle inequality for the vector indexed by \(e\), \((\sum_e B_e^2)^{1/2}\le 2\|g_-\|+4\|g_+\|/d_w=O_M(1)\) by R292 (2).

Start \(\lambda_{e,b}=b_{e,b}\), iterate \(\lambda_{e,s}=b_{e,s}+L_{e,s}^*\lambda_{e,s+1}\) on the full periodic space, and write \(k_{e,s}=K\lambda_{e,s+1}\). This adjoint is allowed to generate all orders dividing \(e\); the test at its entrance remains the requested exact-order component. Its norm is at most \(B_e\). Summing (2) against the adjoint from the same zero start gives
\[
 B_{\mathcal H}=\sum_{e,j}\langle b_{e,j},x_j\rangle
   =\tfrac12\sum_{e,s<b}\langle J_{e,s},k_{e,s}\rangle
     +\tfrac12\sum_{e,s<b}\kappa_s k_{e,s}(0).                        \tag{3}
\]
The second sum is uniformly \(O_M(\sqrt{k}\,T^{-1/4})\) in absolute work, where \(k\) is the number of original bank orders. In fact \(|k_{e,s}(0)|\le\sqrt{e/n}B_e\). Summing with Cauchy–Schwarz gives \(b(\sum_e e/n)^{1/2}(\sum_e B_e^2)^{1/2}=O_M(\sqrt{k}\,T^{-1/4})\), since \(e\le\sqrt T\) and \(n\asymp T^3\). The bound works over an arbitrary union, without requiring its least common multiple to be small.

One may alternatively group disjoint sets of tested exact orders into periods \(d_j\mid n\) each divisible by the orders assigned to it. Run the same computation using \(\mathcal A_{d_j}\) and all those state tests together. The direct marked cost is then \(O_M(b\sqrt{\sum_j d_j/n})\) by the same orthogonality. This permits retaining forward and backward mixing within a larger quotient when that gives a better signed test.

## Return to the original joint comparison

Apply the sign and scale of the original retained windows. Equations (3) and R292 (1) give the two-sided substitution
\[
 S_\sharp[\tau]+D_{\rm sep}
 =e_J[\tau]+D_{\rm sep}+
   \tfrac12\sum_{e,s<b}\langle J_{e,s},k_{e,s}\rangle
   +O_M(N_T/G+\sqrt{k}\,T^{-1/4}).                                  \tag{4}
\]
All original warm charges and the threshold remain in \(D_{\rm sep}\). On the bank side, the only remaining source is the unsigned minority sign mass on the genuine quotient classes, tested against the signed class values of the transported window adjoints. For example, the contribution from any set of class-time pairs with \(k_{e,s}(c)\le0\) is nonpositive, and equality holds on every class-time pair of one cold sign. The actual bound needed in (4) retains negative contributions and their cancellation with the pooled marked work. Neither the sign nor the asymptotic size of this sum on qualifying primes follows from (1) alone.

## Finite physical replay

The 1024-bit Arb checker takes the exact nonzero window tests from the existing enlarged R292 control at \(p=181\), order list \(\{2,3,5,6,9,10\}\), and retained pair \((2,1)\). It checks the genuine quotient recurrence, both formulas for \(J\), the variance bound, and the signed summation identity (3). The only nonzero quotient test is at order 2. Of its 40 class-time pairs, 38 strictly mix cold signs. The paired window is \(+0.000595971837\), the signed minority forcing is \(-0.001680399429\), and direct cold-mark work on this quotient is \(+0.002276371266\). Equality residuals enclose zero with absolute bound below \(10^{-50}\). The absolute bound on the direct work in (3) is asymptotic; this finite split can have a larger direct contribution than the signed minority term. The finite signs supply no bound on the genuine growing family. [Replay script](round-292-quotient-sign-cancellation-check.py)
