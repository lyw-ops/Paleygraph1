# Near-unit products in the actual activation windows

This analysis uses the filtered prefix and the original delayed window in [the matching-sector covariance sum](delayed-window-filtered-prefix-contact.md#retaining-only-products-in-the-matching-paley-sectors). A large family of positive products near their mass bound must generate one sign-constant subgroup. Both windows then concentrate on the same coset of its annihilator. The deduction concerns this top amplitude range and awaits independent review.

## The positive-definite mixed product

Keep \(T,a,b,d,\tau\) and \(f_\sigma,g_\sigma\) from the matching-sector sum, and write \(M=1+E(4T)\). Let

\[
\mu_f=\frac{\|f_\sigma\|_1}{\sqrt n},\quad
\mu_g=\frac{\|g_\sigma\|_1}{\sqrt n},\quad
\nu_{f,\sigma}=\frac{f_\sigma}{\sqrt n\mu_f},\quad
\nu_{g,\sigma}=\frac{g_\sigma}{\sqrt n\mu_g},\quad
m_\sigma(x)=\frac{\overline{\widehat f_\sigma(x)}\widehat g_\sigma(x)}{\mu_f\mu_g} .
\]

Both masses are independent of the sign since each \(z_t\) has mean zero. The upper bounds follow from the respective weighted mean of \(g_t\) and \(\sum_{t<N}g_t^2\le WN\). They are also bounded below uniformly for large \(T\). To see this, the total prefix weight is \(\alpha=1-(1-2^{-T})/T\ge1/2\). Weighted Cauchy–Schwarz gives \(f_+(0)f_-(0)\ge\alpha^2\) and \(g_+(0)g_-(0)\ge1\). For either row \(u\) with its nominal sign \(\sigma\), the decomposition \(u=Ju+\sigma Ku+2P_{-\sigma}u\) and the Paley entry bound give

\[
u(0)\le (n^{-1/2}+\sqrt{p/n})\,\|u\|_1/\sqrt n+2\|P_{-\sigma}u\| .
\]

The last term is \(O(\sqrt M/T)=O(T^{-1/2})\) by (5) of the filtered-prefix calculation. Thus \(\mu_f,\mu_g\asymp1\).

The function \(m_\sigma\) on \(Q\) is the characteristic function of the difference \(v-u\) of independent samples \(u\sim\nu_{f,\sigma}\) and \(v\sim\nu_{g,\sigma}\) on \(\widehat Q\). In particular \(m_\sigma(1)=1\) and \(|m_\sigma|\le1\). With \(s(x)=\chi(1-x)\), Parseval, the energy bound on the activation norms, and the two forbidden projection bounds give

\[
\sum_{x\in Q}|m_\sigma(x)|^2\le C M,\qquad
\sum_{s(x)=-\sigma}|m_\sigma(x)|\le C M/T^2=O(T^{-1}) .
\tag{1}
\]

The second estimate uses the product of the two forbidden norms. The retained covariance in this sector is \(\mu_f\mu_g\sum_{s(x)=\sigma}\Re m_\sigma(x)\).

## A finite restriction on the near-unit count

For \(0<\delta<1/8\) let \(A_\delta=\{x\in Q:\Re m_\sigma(x)\ge1-\delta\}\). This set contains \(1\) and is invariant under inversion. The word-product argument is adapted from [Round 158](../../research/ordinary-prime-near-unit-slope-spread-158.md#from-the-near-unit-set-to-a-large-genuine-subgroup), applied here to a characteristic function of *differences* so it retains the phase alignment of the two windows.

If \(\lambda_\sigma\) is the difference law, the seminorm \(\|i(x)-1\|_{L^2(i\sim\lambda_\sigma)}\) is subadditive under multiplication of positions, by the triangle inequality and \(|i(x)|=1\). Its square is \(2(1-\Re m_\sigma(x))\). Every product of at most \(k\) points of \(A_\delta\) therefore has real coefficient at least \(1-k^2\delta\). For \(k\le(2\delta)^{-1/2}\), (1) gives \(|A_\delta^k|\le4CM\).

Let \(B=\langle A_\delta\rangle\). If its Cayley graph for \(A_\delta\) has diameter at least \(k\), a length-\(k\) geodesic starting at the identity has one-step neighborhoods centered at every third vertex up through distance \(k-1\). They are disjoint and lie in \(A_\delta^k\). Each has size \(|A_\delta|\). Otherwise all of \(B\) is in \(A_\delta^k\) and has coefficients with real part at least \(1/2\). By (1), for large \(T\) that subgroup has sign \(\sigma\) at every point other than \(1\). With \(k=\lfloor(2\delta)^{-1/2}\rfloor\), this proves

\[
|A_\delta|-1\le C'\sqrt\delta\,M +
\max\{|D|-1:D\le Q,\ |D|\le4CM,\ s(x)=\sigma\ \text{on }D\setminus\{1\}\} .
\tag{2}
\]

The trivial subgroup is included in the maximum. In particular on a prime subsequence where this maximum is \(o(\sqrt T)\), the near-unit part is \(o(\sqrt T)\) provided \(\sqrt\delta\,M=o(\sqrt T)\). At critical energy \(M=O(\sqrt T)\) this holds for every \(\delta\to0\). The sufficient hypothesis concerns sign-constant subgroups of the specified size and is absent from the definition of the orbit.

## Common coset and opposite-sign balance

Suppose \(|A_\delta|-1\ge cM\) for fixed \(c>0\), along a sequence with \(M\to\infty\) and \(\delta\to0\). The same packing argument uses a fixed \(k=k(c)\) and forces \(B=A_\delta^k\), \(|B|\asymp_c M\). On \(B\) the phase-aligned bound is \(\Re m_\sigma\ge1-O_c(\delta)\). Averaging over \(B\) yields

\[
\frac1{|B|}\sum_{x\in B} m_\sigma(x)=
\sum_D\nu_{f,\sigma}(D)\nu_{g,\sigma}(D)\ge1-O_c(\delta),
\tag{3}
\]

where \(D\) runs over the frequency cosets of \(B^\perp\). A coset maximizing the first probability has first mass at least the sum in (3). The second mass on that same coset is at least the sum minus the first mass outside it. Thus both windows assign at least \(1-O_c(\delta)\) mass to a **common** coset. Because the original reflection and the zero initial condition are invariant under frequency inversion, both probabilities are even. The common coset is therefore self-inverse when \(\delta\) is small. If \(|B|\) is odd, this is the marked coset \(B^\perp\).

The opposite sign is spread across this quotient. For the same two windows and every frequency coset \(D\) of \(B^\perp\), Fourier inversion over \(B\) and the forbidden projections give

\[
\left|\nu_{f,-\sigma}(D)-\frac1{|B|}\right|+
\left|\nu_{g,-\sigma}(D)-\frac1{|B|}\right|
\ll \frac{\sqrt M}{T\sqrt{|B|}} .
\tag{4}
\]

At critical energy with \(|B|\asymp M\), this is \(O(T^{-1/2})\) relative error uniformly over quotient cosets. If both signs have fixed-share near-unit families, their two subgroups have trivial intersection because their exact signs disagree. Their orders are then coprime, since \(Q\) is cyclic.

For \(p\equiv5\pmod8\) the plus subgroup must have odd order, since \(s(-1)=-1\). Any negative subgroup of order greater than two must have odd order for either prime class. An even subgroup otherwise contains some \(x\notin\{1,-1\}\), and \(s(x)=s(-x)=-1\) forces \(s(x^2)=+1\) by \(s(x^2)=s(x)s(-x)\). These sign conditions and the divisor restriction in (2) constrain the top amplitude range. They leave the positive covariance at amplitudes bounded away from one open.

For a negative subgroup of growing order at \(p\equiv1\pmod8\), the whole coset \(-B\) has positive sign. For \(x\ne1\) in \(B\), both \(x\) and \(x^2\) have negative sign, and at \(x=1\) one uses \(s(-1)=+1\). If \(D\) is any frequency coset of \(B^\perp\), weighting its indicator by the parity \(i(-1)\) shows that the difference of its two parity masses in either negative row is \(O(\sqrt M/(T\sqrt{|B|}))\). Indeed its Fourier formula averages the negative row's coefficients on \(-B\) against unit phases, so it has this bound by Cauchy–Schwarz. The common marked coset in (3) then has nearly equal masses in the two parities.

## Finite replay

```bash
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-sector-saturation-check.py --subgroups-through 25000
```

The [replay](../../research/paley-delayed-sector-saturation-check.py) checks the coset identity in (3) and the Fourier bound underlying (4) on the largest exact sign-constant subgroups at six primes and three square controls. The largest normalized positive product at a nonidentity position was below \(0.123\) across these tests. At \(p=1000033\) the two sector maxima were \(0.00011768\) and \(0.00011340\), so all the observed positive contribution there was at low amplitudes. The separate exact sign census on 1,372 primes through \(25,000\) found largest subgroup orders 30 at \(p=19441\) in the plus sign and 15 at \(p=4861\) in the minus sign. The trajectories and products are floating point, and the finite census gives no uniform estimate on the largest sign-constant subgroup.
