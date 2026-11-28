# Multiple reference frequencies for a joint overlap mask

The [endpoint Gram contraction](signed-defect-endpoint-gram-contraction.md) extends from the identity to a family of reference frequencies. It gives stronger phase bounds when many references preserve the contact coefficients, and an overlap upper bound when a joint mask has repeated multiplicative translates with bounded Gram norm. The deductions await independent review.

## A bound for a weighted reference family

Fix a sign. Write \(\mu_t=u_t/\sqrt n\) and \(\Phi_t=\widehat u_t\) for the actual contact probability and its characteristic function. Let \(\nu\) be any opposite-sector probability, with characteristic function \(\Psi\). In particular \(\nu\) may be the exact endpoint. The character Gram matrices on \(Q\) are \(G_t(\xi,\eta)=\Phi_t(\xi/\eta)\) and \(H(\xi,\eta)=\Psi(\xi/\eta)\). Their entrywise product is \(I\).

Let \(A\subset Q\) be a nonempty set of reference frequencies with nonnegative weights \(\omega_a\), not all zero. Define

\[
 \Omega=\sum_A\omega_a^2,qquad
 \lambda_t(A,\omega)=\|D_\omega G_t(A,A)D_\omega\|_{\mathrm{op}}.
\]

This is the Bessel bound for the family \((\omega_a\chi_a)_{a\in A}\) in \(L^2(\mu_t)\). In particular, for each \(\xi\in Q\),

\[
 \sum_{a\in A}\omega_a^2|\Phi_t(\xi/a)|^2
              \le\lambda_t(A,\omega).                      \tag{1}
\]

For any receiver set \(B\), apply the same bound to arbitrary linear combinations of the characters in \(B\). With \(C(\xi,a)=\omega_a\Phi_t(\xi/a)\) this gives
\(CC^*\preceq\lambda_t(A,\omega)G_t(B,B)\). Taking the entrywise product with \(H(B,B)\) and testing against coefficients \(c\) gives

\[
 \sum_{a\in A}\omega_a^2
  \mathbb E_{h\sim\nu}
       \left|\sum_{\xi\in B}c_\xi\Phi_t(\xi/a)\xi(h)\right|^2
 \le \lambda_t(A,\omega)\sum_{\xi\in B}|c_\xi|^2.          \tag{2}
\]

If every nonidentity ratio in \(A/A\) has sign \(-\sigma\), then \(G_t(A,A)=I\), so unweighted references have \(\lambda_t(A,1)=1\). Another choice, with arbitrary \(A\), is \(\omega_a=|\Psi(a)|\). The covariance of \(H\) and the complementary entrywise identity give \(D_\Psi G_tD_\Psi^*\preceq I\), so these weights also give \(\lambda_t(A,\omega)\le1\). In particular, taking all frequencies in (1) yields

\[
 (|\Psi|^2*|\Phi_t|^2)(\xi)\le1
 \qquad(\xi\in Q),
 \tag{3}
\]

where this convolution is the counting convolution on \(Q\).

## Phase bounds and overlap bounds

Put \(E_B=\sum_B|\Phi_d|^2>0\), \(b=\mathbf1_B|\Phi_d|^2/E_B\), and \(K_B(h)=\sum_{\xi\in B}b_\xi\xi(h)\). Suppose each reference satisfies

\[
 \sum_{\xi\in B}|\Phi_d(\xi/a)-z_a\Phi_d(\xi)|^2
       \le\epsilon^2 E_B\quad\text{for some }|z_a|=1 .
\]

Then the function \(\sum_{\xi\in B}\Phi_d(\xi)\Phi_d(\xi/a)\xi(h)/E_B\) differs from \(z_aK_B(h)\) by at most \(\epsilon\), uniformly in \(h\), by Cauchy–Schwarz. Use (2) at \(t=d\) with the coefficients \(\Phi_d(\xi)\overline{\xi(h_0)}/E_B\). Every translate satisfies

\[
 \nu\bigl(h_0+\{|K_B|\ge2\epsilon\}\bigr)
  \le\frac{\lambda_d(A,\omega)}{\Omega\epsilon^2 E_B}.
                                                               \tag{4}
\]

Compared to the single reference, the mass allowance gains the factor \(\lambda_d(A,\omega)/\Omega\).

There is also an upper bound on the overlap itself. For \(B\) in the joint mask define

\[
 M_a=\sum_{\xi\in B}b_\xi\Phi_s(\xi/a)
     =\mathbb E_{\mu_s} K_B\overline{\chi_a},
 \qquad M_1=J(B)/(m_s\sqrt n E_B)>0.
\]

Bessel and \(|K_B|\le1\) give \(\sum_A\omega_a^2|M_a|^2\le\lambda_s(A,\omega)\). For example, if each translate satisfies \(\|b(a\cdot)-b\|_1\le M_1/2\), then \(|M_a|\ge M_1/2\) by \(|\Phi_s|\le1\). If \(F(D)\) is bounded and \(\rho=s/d\), it follows that

\[
 \frac{J(B)}{E_d}
  \ll_{D,d,M}\rho E_B\sqrt{\lambda_s(A,\omega)/\Omega}.
                                                               \tag{5}
\]

In particular, when \(E_B=O(\rho^{-1})\), arbitrarily many such translates with \(\Omega/\lambda_s\to\infty\) exclude this mask from carrying critical overlap.

## Product growth and a bound for repeated translates

Summing (1), restricted to the part \(\xi/a\in B\), over \(\xi\in AB\) gives

\[
 |AB|\ge\frac{\Omega E_B}{\lambda_d(A,\omega)}.              \tag{6}
\]

Thus a joint mask with \(|AB|=o(\Omega/(\rho\lambda_d))\) contributes \(o(E_d)\), using \(J(B)\le m_s\sqrt n E_B\). For example, if \(B\subset\gamma L\) and \(A\subset L\) has all nonidentity ratios of sign \(-\sigma\), unweighted references give \(E_B\le |L|/|A|\) and \(J(B)/E_d\ll\rho |L|/|A|\). This criterion depends on the subgroup signs. It is independent of the mass of the exact opposite endpoint in row cosets.

In that example, the explicit probability \(|\sum_{a\in A}\chi_a(h)|^2/(n|A|)\) has opposite support and mass \(|A|/|L|\) on \(L^\perp\). Thus the product bound can also be seen as the [single-coset phase estimate](signed-defect-endpoint-gram-contraction.md#endpoint-mass-on-phase-concentration-sets) applied to this positive row.

For a set \(C\) where \(|\Phi_s|\ge\beta>0\), put
\(P_C(a)=\sum_{\xi\in B,\ \xi/a\in C} b_\xi\).
Apply (1) at \(t=s\), restrict to \(\xi/a\in C\), and average in \(b\). This gives

\[
 \sum_{a\in A}\omega_a^2 P_C(a)
              \le\lambda_s(A,\omega)/\beta^2.               \tag{7}
\]

In particular the same bound holds with \(P_C(a)^2\) since \(P_C(a)\le1\). Suppose \(C=B\) and the late absolute amplitudes on \(B\) belong to \([l,2l]\) for \(l>0\). With \(a_d(\xi)=\mathbf1_B|\Phi_d(\xi)|\), the normalized contribution of these shift values to the [fourth product count](signed-defect-mask-product-relations.md#consequence-at-polynomially-small-amplitudes) satisfies

\[
 \sum_{a\in A}\omega_a^2
   \left(\frac{\sum_\xi a_d(\xi)a_d(\xi/a)}{E_B}\right)^2
 \le 4\lambda_s(A,\omega)/\beta^2 .                       \tag{8}
\]

The comparability of the late amplitudes bounds the inner ratio by \(2P_B(a)\). Hence, for a contributing band with a fixed positive early amplitude lower bound and later amplitudes \(O(n^{-1/12})\), any fixed number of shift sets with opposite-sign pairwise ratios carries only a bounded amount of the required growing fourth product count. For all shifts with the choice \(\omega_a=|\Psi(a)|\), the bound in (8) is \(4/\beta^2\). The weights in this version record the actual opposite coefficients of the shifts.

Prime estimates on the effective Gram norms and on which reference families carry the actual multiplicative relations remain open, as does the first credited tail.

## Finite replay

The [checker](../../research/paley-signed-defect-frequency-references-check.py) uses the exact endpoints at \(p=997\) and the offsets \(1/16,1/2\). It selects 10 and 9 reference frequencies with opposite-sign pairwise ratios and uses joint bands of 54 and 36 frequencies. The endpoint phase sum in (2), evaluated both as a Gram sum and from the physical rows, has residual enclosures below \(1.1\cdot10^{-49}\). Its values divided by the respective bounds are about \(0.12762\) and \(0.09728\). The product, repeated-translate, and reference-mean bounds pass on both signs. The all-frequency convolution in (3) certifies equality at the identity and strict inequality at every other frequency in these two cases.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-frequency-references-check.py
~~~
