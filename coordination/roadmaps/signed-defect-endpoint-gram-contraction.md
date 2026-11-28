# A weighted Gram contraction from the exact opposite endpoint

An exact opposite endpoint is nonnegative and has disjoint nonconstant Fourier support from each actual contact of the first sign. This gives a contraction on the frequencies sampled by a contact. It bounds the endpoint mass on every translate of the phase concentration sets of a [joint overlap mask](signed-defect-joint-overlap-mask.md). In particular it excludes a coset-supported mask from carrying critical overlap if the endpoint retains enough mass on any corresponding coset in the row group. The deductions await independent review.

## Complementary positive Gram matrices

Fix a sign \(\sigma\). Use the exact opposite endpoint \(v_0\ge0\) of mark one and normalized mass \(r=r_\sigma\), and write

\[
 \mu_t=u_t/\sqrt n,qquad \nu=v_0/(r\sqrt n),qquad
 \Phi_t=\widehat u_t,qquad \Psi=\widehat v_0/r .
\]

Here \(\mu_t,\nu\) are probability rows on the character group \(\widehat Q\). Their ordinary characteristic functions on \(Q\) are \(\Phi_t,\Psi\). In particular both are one at the identity. Write \(G_t=(\Phi_t(\xi/\eta))_{\xi,\eta\in Q}\) and \(H=(\Psi(\xi/\eta))_{\xi,\eta\in Q}\). These are positive semidefinite as character Gram matrices. Their entrywise product is \(I\), since the exact opposite support condition makes \(\Phi_t(\gamma)\Psi(\gamma)=0\) for every \(\gamma\ne1\).

The covariance bound \(G_t\succeq\Phi_t\Phi_t^*\) follows by taking the character mean under \(\mu_t\). Taking the entrywise product with \(H\) gives

\[
 D_{\Phi_t} H D_{\Phi_t}^*\preceq I.                     \tag{1}
\]

Thus for any subset \(B\subset Q\), if \(E_{t,B}=\sum_{\xi\in B}|\Phi_t(\xi)|^2\), the matrix

\[
 S_{t,B}=H^{1/2}D_{\mathbf1_B|\Phi_t|^2}H^{1/2}
\]

is a positive contraction of trace \(E_{t,B}\). Indeed its operator norm equals that in (1) with the diagonal weights restricted to \(B\), by the norms of a matrix and its adjoint. Applying \(\operatorname{tr}(S_{s,B}S_{d,C})\le\min(E_{s,B},E_{d,C})\) gives the mixed ratio estimate

\[
 \sum_{\xi\in B,\eta\in C}
 |Phi_s(\xi)|^2|\Phi_d(\eta)|^2|\Psi(\xi/\eta)|^2
 \le \min(E_{s,B},E_{d,C}).                             \tag{2}
\]

The diagonal contribution is \(\sum_{B\cap C}|\Phi_s|^2|\Phi_d|^2\). The remaining terms only use opposite-sign ratios, since \(\Psi\) vanishes on \(D_\sigma\). The probability of \(|\Psi(\xi/\eta)|\ge\lambda\), for independent energy-weighted draws from \(B,C\), is at most \(1/[\lambda^2\max(E_{s,B},E_{d,C})]\).

## Endpoint mass on phase concentration sets

For \(E_{d,B}>0\), put

\[
 K_B(h)=\frac1{E_{d,B}}\sum_{\xi\in B}|\Phi_d(\xi)|^2\xi(h),
 \qquad h\in\widehat Q .
\]

Test (1) against the unit vector with coefficients \(\mathbf1_B\Phi_d(\xi)\overline{\xi(h_0)}/\sqrt{E_{d,B}}\). This gives the following estimate at every translate:

\[
 \mathbb E_{h\sim\nu}|K_B(h-h_0)|^2\le 1/E_{d,B}.      \tag{3}
\]

If \(B\subset\gamma L\) for a subgroup \(L\le Q\), then for any \(h-h_0\in L^\perp\) all characters \(\xi\in B\) agree up to the common factor \(\gamma(h-h_0)\), so \(|K_B(h-h_0)|=1\). Consequently

\[
 E_{d,B}\sup_{C\in\widehat Q/L^\perp}\nu(C)\le1.       \tag{4}
\]

For a joint mask \(B\subset A_{s,d}(\Lambda)\) write \(\rho=s/d\) and assume \(F(D)\) stays bounded at the fixed outer offset \(D>d\). The energy bounds give \(m_s\sqrt n/E_d\ll\rho\). Since \(|\Phi_s|\le1\),

\[
 \frac{J(B)}{E_d}
   \le\frac{m_s\sqrt n}{E_d}E_{d,B}
   \ll\frac{\rho}{\sup_C\nu(C)}
 \quad\text{if }B\subset\gamma L.                    \tag{5}
\]

Thus at a growing cutoff, a coset-supported mask contributes \(o(E_d)\) whenever the endpoint mass on a corresponding row coset exceeds \(\rho\) by a factor tending to infinity. This applies with any choice of the exact endpoint. More generally, if a translate of \(\{|K_B|\ge\lambda\}\) has endpoint mass \(\gamma_0\), the bound is \(J(B)/E_d\ll\rho/(\gamma_0\lambda^2)\) by (3).

## Comparison with the early contact

Suppose an inversion-invariant \(B\) carries \(J(B)\ge c E_d\) at a growing cutoff, with \(c>0\) fixed. Then \(E_{d,B}\gg\rho^{-1}\). Applying (2) with \(s=d\) and \(C=B\) shows that the endpoint coefficients above modulus \(\rho^{1/4}\) can occupy at most \(O(\rho^{1/2})\) of the energy-weighted pairs from \(B\). This bound uses the square of the endpoint coefficient. The [signed transport into \(B\)](signed-defect-high-mode-opposite-ratios.md) still uses a linear weight and donors from the full contact.

In this case \(K_B\) is real, bounded by one, and \(\mathbb E_{\mu_s}K_B=J(B)/(m_s\sqrt n E_{d,B})\). Set \(\alpha=J(B)/(2m_s\sqrt n E_{d,B})\). Splitting at height \(\alpha\) and using (3) gives

\[
 \mu_s(\{K_B\ge\alpha\})\ge\alpha,qquad
 \sup_{h_0}\nu(h_0+\{K_B\ge\alpha\})
 \le\frac{1}{E_{d,B}\alpha^2}\ll\rho^2 E_{d,B}.        \tag{6}
\]

In particular, if \(E_{d,B}=O(\rho^{-1})\), the early contact assigns a positive fraction of its mass to this phase set and every translate has endpoint mass \(O(\rho)\). These estimates give a condition on the actual early contact and an exact endpoint in the small-energy case. A prime-uniform upper bound for the remaining masks and the first credited tail remain open.

## Certified endpoint replay

The [checker](../../research/paley-signed-defect-endpoint-gram-check.py) reconstructs the two exact opposite endpoints at \(p=997\) using the stable support proposal of the [endpoint prefix certificate](../../research/paley-signed-defect-endpoint-prefix-certificate.py). In even coordinates, let \(C\) be the complement of the proposed bulk support, including the root, and let \(R=I-P_{-\sigma}\). The checker certifies an invertible compression \(R_{CC}\) with \(|C|=\dim U_\sigma\). Let \(g,z\) be supported on \(C\) and solve \((Rg)|_C=j|_C\), \((Rz)|_C=e_0|_C\). Restriction to \(C\) is an isomorphism on \(U_\sigma\), so \(Rg=j\). The nonnegative row \(v_0=g/g_0\) therefore has mark one and normalized mass \(1/g_0\) in the opposite sector. The other nonnegative row \(Rz\) has mark one and vanishes on \(C\setminus\{0\}\). Their pairing is one and hence \(\langle j,Rz\rangle=g_0\). Normalizing \(Rz\) to mass one in the \(j\)-coordinate certifies the matching same-sector mark \(1/g_0\), so both rows certify the exact endpoint.

At offsets \(1/16,1/2\) and secondary joint thresholds \((1/50,1/5)\), the two masks contain 54 and 38 frequencies. The left side of (2) divided by its bound is about \(0.03574\) and \(0.05242\). At every cyclic translate the left side of (3) times \(E_{d,B}\) is below \(0.07217\) and \(0.06118\), respectively. The exact endpoint also replays the previous pointwise opposite-ratio formula at offset zero. The Fourier identity residual enclosures are below \(8\cdot10^{-50}\).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-endpoint-gram-check.py
~~~
