# A single signed difference test for the two activation windows

The [matching-sector covariance](delayed-window-filtered-prefix-contact.md#retaining-only-products-in-the-matching-paley-sectors) can be tested by one Jacobi pairing of bulk difference profiles. The test permits deleting selected shifts and does not require a critical-energy upper bound. A positive-definite model with vanishing positional amplitudes explains why the two profiles need to enter with opposite signs. The arithmetic upper bound on the actual profiles remains open and these deductions await independent review.

## Exact normalization and sector exchange

Retain the filtered prefix through \(T\) and the original window \([a,b)\), with \(b=4T\) and \(\tau=1/T\). Use the actual nonnegative rows \(f_\sigma,g_\sigma\) from [the filtered-prefix test](delayed-window-filtered-prefix-contact.md). Let \(M=1+E(b)\), and normalize the rows to probabilities \(\nu_{f,\sigma},\nu_{g,\sigma}\) with the common mass scalars \(\mu_f=\|f_\sigma\|_1/\sqrt n\) and \(\mu_g=\|g_\sigma\|_1/\sqrt n\). The mass and residual estimates in [the saturation calculation](delayed-window-sector-saturation.md#the-positive-definite-mixed-product) give \(\mu_f,\mu_g\asymp1\). Use frequency-group shifts \(h\in\widehat Q\) and define

\[
D_\sigma(h)=n\sum_i\nu_{f,\sigma}(i)\nu_{g,\sigma}(i+h),\quad
U=D_++D_--2\mathbf1,\quad X=D_+-D_-,\quad A=U(0).
\]

The mean of each \(D_\sigma\) equals one. Its Fourier representation uses \(m_\sigma(x)=\overline{\widehat f_\sigma(x)}\widehat g_\sigma(x)/(\mu_f\mu_g)\), with \(D_\sigma(h)=\sum_{x\in Q}m_\sigma(x)\overline{h(x)}\). The leakage onto the wrong sign has \(\ell^1\) norm \(\varepsilon_\sigma=\sum_{s(x)=-\sigma}|m_\sigma(x)|\ll M/T^2\), by multiplying the two forbidden projection bounds. Since \(K\) has multiplier \(s(x)=\chi(1-x)\) and kills constants, termwise inversion gives

\[
\|KX-U\|_\infty+\|KU-X\|_\infty\le4(\varepsilon_++\varepsilon_-)=O(M/T^2).
\tag{1}
\]

The full covariance is \(\mu_f\mu_g A+O(1)\) by the matching-sector test, and is comparable to \(E(b)\). Thus \(cM-C\le A\le CM\) for some absolute constants. In particular the Jacobi column \(k=Ke_0\) gives the single complete sum

\[
A=\sum_h k_h X(h)+O(M/T^2),\qquad
k_h=n^{-1}\sum_{x\in Q}\chi(1-x)\overline{h(x)} .
\tag{2}
\]

The two signs of the activation enter (2) as a difference. The bound to be proved is an upper bound on this pairing, retaining the correlation between the two actual windows.

## Removing the mark and selected shifts

Write \(D_\sigma^{\rm bulk}\) for the same profile with \(i=0\) and \(i+h=0\) excluded and put \(X^{\rm bulk}=D_+^{\rm bulk}-D_-^{\rm bulk}\). The Paley entry bound and the forbidden projections give \(f_\sigma(0),g_\sigma(0)=O(1)\). The removed terms are translates of an entire probability row times \(n\) times the other marked atom, with the overlap at shift zero counted once. Their total absolute sum is at most \(n(\nu_{f,\sigma}(0)+\nu_{g,\sigma}(0))=O(\sqrt n)\), so their pairing with any restriction of \(k\) is \(O(1)\). Also \(\|D_\sigma^{\rm bulk}\|_\infty\le\|D_\sigma\|_\infty\ll M\) by Cauchy–Schwarz and \(\|\nu_{f,\sigma}\|_2,\|\nu_{g,\sigma}\|_2\ll\sqrt{M/n}\).

Let \(H\) be any set of shifts, including sets selected after seeing the trajectories. The column has norm at most one and entries of absolute value at most \(\sqrt p/n\). Equation (2) therefore gives

\[
\left|A-\sum_{h\notin H}k_h X^{\rm bulk}(h)\right|
\ll 1+\frac{M}{T^2}+\frac{|H|M}{\sqrt n} .
\tag{3}
\]

For a sufficiently small absolute \(c_0>0\) and \(|H|\le c_0\sqrt n\), combine (3) with the lower bound on \(A\) and absorb the terms proportional to \(M\). This gives

\[
E(b)\ll 1+\left(\sum_{h\notin H}k_h X^{\rm bulk}(h)\right)_+ .
\tag{4}
\]

Consequently either \(\|X^{\rm bulk}\mathbf1_{H^c}\|_2=o(\sqrt T)\) or \(\sum_{h\notin H}|X^{\rm bulk}(h)|=o(\sqrt{nT})\), uniformly over target primes for a choice of such \(H\), suffices for the first credited tail. These tests may center the retained profile at its empirical median. In fact the full absolute sum is at most \(2n\), so the median is \(O(1)\), and changing the center in (3) costs at most \(O(|H|/\sqrt n)\) since \(\sum_h k_h=0\). Conversely, along any sequence with a critical credited hinge, the signed sum in (4) must be positive at the \(\sqrt T\) scale even after this trimming. This uses no \(E(b)=O(\sqrt T)\) hypothesis.

The untrimmed variance statement takes a simple form. If \(V=\sum_{\sigma}\sum_{s(x)=\sigma}|m_\sigma(x)|^2\), then Parseval and the forbidden \(\ell^1\) estimate give

\[
\frac1n\|X\|^2=V+O\!\left(\max_{x\ne1,\sigma}|m_\sigma(x)|\,\frac{M}{T^2}\right).
\]

Independently, Cauchy–Schwarz on the allowed positions gives a sufficient test \(V=o(T/n)\) directly in the same-sign sums. The trimmed signed version (4) retains information about which shifts and which signs contribute.

## A diffuse difference-law model in the prime field

For either sign and each target prime, set \(\beta=\sqrt T/n\). Define \(m_\sigma^{\rm mod}(1)=1\), \(m_\sigma^{\rm mod}(x)=\beta\) on \(s(x)=\sigma\), and zero on the other sign. Its unnormalized inverse is exactly

\[
D_\sigma^{\rm mod}(h)=1+\tfrac\beta2\big(n\mathbf1_{h=0}-1+\sigma n k_h\big) .
\]

It has mean one and is nonnegative for all sufficiently large primes, by \(|k_h|\le\sqrt p/n\) at \(h\ne0\) and direct evaluation at zero. Thus both are characteristic functions of probabilities. The wrong sector is empty and all nonidentity positional coefficients are \(O(n^{-5/6})\), yet the sum across the two sectors is \(\beta(n-1)\sim\sqrt T\). The pooled profile is perfectly flat off the identity shift, while

\[
D_+^{\rm mod}-D_-^{\rm mod}=\sqrt T\,k .
\]

This saturates the signed Jacobi test at the critical scale. The construction is a difference-law model. It makes no claim of a factorization into the two nonnegative activation histories, and supplies no obstruction to the actual orbit estimate. It excludes using just low amplitudes, scalar positive definiteness, sector support and flatness of the pooled profile to close the covariance bound.

## A constraint on the individual factors at low amplitudes

Put \(F=\widehat f_\sigma/\mu_f\), \(G=\widehat g_\sigma/\mu_g\), so \(m_\sigma=FG\) since the actual rows are real and invariant under frequency inversion. The marked bounds and inversion give \(\sum_x F(x),\sum_x G(x)=O(\sqrt n)\). The forbidden \(\ell^2\) estimates imply that each sum over just the matching sign is \(O(\sqrt n)\) as well, by Cauchy–Schwarz on the discarded positions. Let \(N_\sigma=\sum_{s(x)=\sigma}((-F(x))_++(-G(x))_+)\). For any \(u>0\),

\[
\sum_{\substack{s(x)=\sigma\\0<m_\sigma(x)\le u}}m_\sigma(x)
\le \frac{\sqrt u}{2}\sum_{s(x)=\sigma}(|F(x)|+|G(x)|)
\ll \sqrt u\,(\sqrt n+N_\sigma).
\tag{5}
\]

In fact \(m_\sigma/\sqrt u\le\sqrt{m_\sigma}\le (|F|+|G|)/2\) on the retained positions. Thus an upper bound \(N_\sigma=O(\sqrt n)\) would control every cutoff \(u=o(T/n)\) at cost \(o(\sqrt T)\). Conversely a critical contribution from such low amplitudes requires \(N_\sigma/\sqrt n\to\infty\). In particular any real factorization of the diffuse model into nonnegative frequency rows with bounded marked entries and the same forbidden-projection bounds must have this large cancellation in its individual positional coefficients. This makes the factor signs relevant in a range where the scalar difference law alone cannot distinguish the model. Neither the bound on \(N_\sigma\) nor the estimate on contributions above the cutoff is proved here.

## Finite replay

```bash
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-signed-window-differences-check.py
```

The [replay](../../research/paley-delayed-signed-window-differences-check.py) checks sector exchange, Jacobi pairing, and the trimmed comparison for the full profiles on six primes and four prime squares. It separately checks nonnegativity and the exact cancellation of the pooled profile in the diffuse model. At \(p=1000033\), the actual \(A/\sqrt T\) was about \(0.60676\), and after deleting the identity shift and 34 other shifts selected by absolute size, the pairing divided by \(\sqrt T\) was \(0.60648\). The full allowed variance \(nV/T\) was about \(0.71317\) at that prime and \(12.18174\) at \(997^2\). These are floating-point diagnostics on the stated fields.
