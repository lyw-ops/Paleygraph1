# Shifted dilation characters of the credited receiver covariance

This draft sums the [additive-frequency product formula](delayed-window-covariance-products.md) on the original delayed window. In the shifted character basis, complete summation isolates one quadratic weight. The covariance debit is the trivial weight up to the variance of the spatially constant component of the orbit. A separate construction on prime fields shows that spread across product values cannot control that weight difference for arbitrary low time modes. The deductions await independent review.

## Complete product summation

Retain \(n,T,a,b,d,\eta,m,\mathcal M,\Phi_j,\lambda_j,D,D^\circ,E,q,N\) from the [product formula](delayed-window-covariance-products.md). Let \(P=p-1\), and for each multiplicative character \(\psi\) of \(\mathbb F_p^\times\) put
\[
e_\psi(x)=P^{-1/2}\psi(x-1)\quad(x\ne1),\qquad e_\psi(1)=0,\qquad
\rho_\psi=e_\psi^*D^\circ e_\psi .
\]
Write \(\mathbf{triv}\) for the trivial character. Positive semidefiniteness gives \(\rho_\psi\ge0\) and \(\sum_\psi\rho_\psi=q\).

For \(c\in\mathbb F_p^\times\), define
\[
B(c)=\sum_{y\ne1}D^\circ(1+c(y-1),y).
\]
Orthogonality of characters gives \(B(c)=\sum_\psi\rho_\psi\psi(c)\), \(B(1)=q\), and \(B(c^{-1})=\overline{B(c)}\). In (6) of the product formula, set \(c=(x-1)/(y-1)\). Then
\[
L_\psi(u)=\sum_{c\ne0,1}\psi(c)e_p\big(u/(1-c)\big),\qquad
\mathcal Z(u)=\sum_{c\ne0,1}B(c)e_p\big(u/(1-c)\big)=\sum_\psi\rho_\psi L_\psi(u).
\tag{1}
\]
The right side also defines \(\mathcal Z(0)=P\rho_{\mathbf{triv}}-q\). For the quadratic character, change variables to \(t=(1-c)^{-1}\). This gives \(L_\chi(u)=\sum_t\chi(t(t-1))e_p(ut)\), so (4) of the product formula with \(h=-1\) yields
\[
L_\chi(u)=e_p(u/2)\mathcal K(u),\qquad \overline{L_\chi(u)}=e_p(-u/2)\mathcal K(u)\quad(u\ne0).
\]
Here \(\mathcal K(u)\) is real because \(v\mapsto-v\) conjugates its terms. Thus the contribution with label \(u\ne0\) is \(w(u)=p^{-1}\Re(\overline{L_\chi(u)}\mathcal Z(u))\).

Completing the additive sum and using injectivity of \(c\mapsto(1-c)^{-1}\) gives the exact Gram matrix
\[
\frac1p\sum_{u\in\mathbb F_p}\overline{L_\theta(u)} L_\psi(u)
=P\mathbf1_{\{\theta=\psi\}}-1,\qquad
L_\psi(0)=P\mathbf1_{\{\psi=\mathbf{triv}\}}-1 .
\tag{2}
\]
In particular,
\[
\sum_{u\ne0}w(u)=P\rho_\chi-q+\mathcal Z(0)/p,\qquad
\frac1p\sum_{u\ne0}|\mathcal Z(u)|^2
=P\sum_\psi\rho_\psi^2-q^2-|\mathcal Z(0)|^2/p .
\tag{3}
\]
The signed sum from characters other than \(\chi\) is exactly
\[
\sum_{u\ne0}\left[w(u)-\frac{\rho_\chi}p|L_\chi(u)|^2\right]
=-(1+p^{-1})(q-\rho_\chi)+(P/p)\rho_{\mathbf{triv}} .
\tag{4}
\]
This is \(O(q)\) for every mask. In particular, the full signed sum from these other characters is negligible at covariance scale on any sequence with \(\mathcal M=o(T^{3/4})\). The exceptional term \(\rho_\chi|L_\chi(u)|^2/p\) is nonnegative for every \(u\).

## Comparison to the trivial shifted weight on the actual orbit

In the covariance identity, \(E_{00}=P\rho_{\mathbf{triv}}/p\), and (3) gives \(\Gamma_S=P\rho_\chi-N\). Compare the full debit \(N=\mathbf1^*D\mathbf1\) to \(P\rho_{\mathbf{triv}}=\mathbf1^*D^\circ\mathbf1\). Their difference equals \(2\Re\langle\delta_1,D\mathbf1\rangle-D(1,1)\). By Cauchy–Schwarz for the form of \(D\),
\[
|N-P\rho_{\mathbf{triv}}|\le 2\sqrt{D(1,1)N}+D(1,1).
\tag{5}
\]
At position \(1\), \(F_j(1)\) is the time coefficient of \(2g_t\), where \(g_t=\sum_i\phi_t(i)/(2\sqrt n)\). The [masked covariance estimate for the constant sector](delayed-window-masked-covariance.md#the-opposite-sector-term-at-near-critical-energy) gives \(\mathrm{Var}_{a\le t<b}(g_t)=O(\mathcal M/T)\). The receiver mass satisfies \(\sum_i m_i/n=O_\eta(\mathcal M/T^2)\). Thus \(D(1,1)=O_\eta(\mathcal M^2/T^3)\) by Parseval and \(|\lambda_j|\le1\), while \(N\le O(\mathcal M)\). On the genuine window this proves
\[
\boxed{\quad
\Gamma_S=P(\rho_\chi-\rho_{\mathbf{triv}})
+O_\eta\left(\mathcal M^{3/2}/T^{3/2}+\mathcal M^2/T^3\right),\qquad
P(\rho_\chi-\rho_{\mathbf{triv}})=-2\sum_{\chi(c)=-1}\Re B(c).
\quad}
\tag{6}
\]
In the branch \(\mathcal M=o(T^{2/3})\) the error is \(o(T^{-1/2})\). Within that branch and for any given filter, the remaining covariance bound is equivalent to the one-sided shifted-weight comparison \(P(\rho_\chi-\rho_{\mathbf{triv}})_+=o(T^{-1/2})\). This comparison retains the actual receiver and the actual coefficient columns. The excess negative occupation in (7) of the [masked covariance draft](delayed-window-masked-covariance.md#a-receiver-weight-that-keeps-the-credit-explicit) remains a separate term.

## A dispersed model on prime fields

Take the original Paley reflection \(K\), but supply a prescribed real, even mode \(\Phi=\alpha K\delta_r\), where \(r=n/2\) is the nonzero index of order two. Use \(\lambda=1\) and the fixed mask \(m=\delta_r\). This is an input to the spatial covariance formulas. Its mode column and mask are prescribed independently of the trajectory. Since \(K^2=I-J\) and \(K_{rr}=-1/n\),
\[
\Gamma_S=\alpha^2(1-2/n),\qquad
D^\circ=D=\frac{\alpha^2}{n^2}s_Qs_Q^*,\qquad q=\frac{\alpha^2(n-1)}{n^2},
\tag{7}
\]
where \(s_Q(x)=\chi(1-x)\mathbf1_Q(x)\). Indeed the positional transform of \(\delta_r\) is \(r(x)/\sqrt n\) on \(Q\), and multiplying by \(\overline{r(x)}\) in the mask factor cancels it. The resulting covariance debit is \(N=\alpha^2/n^2\), since \(\sum_{x\in Q}\chi(1-x)=-1\). This complete sum follows by inserting \((1+\chi(x))/2\) on nonzero \(x\). In particular \(\rho_\chi/q=(n-1)/P\) and \(P\rho_{\mathbf{triv}}=N\).

For \(c\ne0,1\) in this model,
\[
B(c)=\frac{\alpha^2}{n^2}\chi(c)M(c),\qquad
M(c)=\#\{y\ne0:1+y\in Q,\ 1+cy\in Q\}.
\]
Insert both quadratic indicators, and remove \(y=0,-1,-1/c\). The two single-character sums are zero. The product-character sum is \(-\chi(c)\), from the complete quadratic character sum with two distinct roots. The three removed terms contribute \(1,\ (1+\chi(1-c))/4,\ (1+\chi(1-c^{-1}))/4\) respectively. This gives
\[
M(c)=\frac p4-\frac32-\frac{\chi(c)+\chi(1-c)+\chi(1-c^{-1})}{4}.
\tag{8}
\]
Consequently with \(q_0=\alpha^2p/(4n^2)\asymp q\),
\[
\mathcal Z(u)=q_0L_\chi(u)+O(q),\qquad
w(u)=q_0\frac{|L_\chi(u)|^2}{p}+O(q/\sqrt p)
\tag{9}
\]
uniformly in \(u\ne0\). The first error follows by summing the bounded discrepancy in (8), and the second by the square-root bound for \(L_\chi\) in the product formula. By (2), \(\sum_{u\ne0}|L_\chi(u)|^2/p=p-2-1/p\), while each summand is at most \(4\). A positive proportion of all nonzero \(u\) therefore have \(|L_\chi(u)|^2/p\ge1/2\) and \(w(u)\gg q\).

With \(\alpha^2=T^{-1/2}\), the positive transfer in (7) is at the critical covariance scale despite \(q=O(T^{-1/2}/p)=o(T^{-1})\). No set of \(o(p)\) product values carries more than \(o(T^{-1/2})\) of the transfer, by (9) and the bound on \(L_\chi\). The column has zero spatial mean, squared norm \(O(T^{-1/2})\), and a one-site receiver. Thus positivity, sparsity of the mask, small trace, and spreading the covariance across product values can hold together with critical positive transfer on prime fields. A proof for the actual receiver must use how its time modes and the mask arise from the same dynamics.

## Finite replay

```sh
.venv/bin/python -B research/paley-delayed-shifted-covariance-check.py 5 29 97 401 997 1597
```

The script uses the original orbit and the same finite time filter as the product replay, with \(\eta=0.005\). It compares the direct filtered covariance to the shifted weights, verifies (3)–(6) numerically and counts \(M(c)\) in (8) using integer pair counts for every \(c\). The largest absolute residual was below \(1.3\cdot10^{-15}\) across the two inputs at all six primes. The integer count identity held exactly on those fields.

For \(p=1597\), the orbit gives \(\sqrt T\,\Gamma_S=-0.002108\), and its quadratic weight is \(4.1751\cdot10^{-7}\) versus the shifted trivial weight \(6.9217\cdot10^{-7}\). The prescribed mode gives \(\sqrt T\,\Gamma_S=0.997494\), with 73.3% of the nonzero products contributing at least \(q/10\). The exact obstruction (7)–(9) concerns the prescribed mode. The orbit readings concern only these finite inputs.

## The aggregate comparison and a certified pointwise obstruction

The two shifted weights have an exact sitewise representation on the orbit. Since the projection erasing position \(1\) in the group transform is \(I-J\), while \(s(1)=0\),
\[
P(\rho_\chi-\rho_{\mathbf{triv}})=\sum_i m_i V(i),\qquad
V(i)=\sum_j\lambda_j^2\bigl(|(K\Phi_j)(i)|^2-|((I-J)\Phi_j)(i)|^2\bigr).
\tag{10}
\]
This gives a matrix-free replay for the full weighted difference.

With the same time kernel and \(\eta=0.005\), a floating-point scan of all 1,372 target primes through 25,000 found 1,367 nonempty receivers. Their largest \(\sqrt T\) times the weighted difference in (10) was \(-4.7485\cdot10^{-6}\) at \(p=101\). A scan through 10,000 also found no positive weighted differences at thresholds \(0.0001,0.015,0.04,0.1\) with 604, 602, 441 and 15 nonempty receivers respectively. At threshold \(0.25\) all receivers in that smaller scan were empty.

The pointwise inequality \(V(i)\le0\) on the genuine receiver fails. At \(p=1597,\ i=252,\ \eta=1/200\), an outward Arb computation on the positive-floor trajectory from the zero start gives
\[
B_\eta(252)\in(0.01239,\,0.01240),\qquad
V(252)\in(9.77\cdot10^{-6},\,9.78\cdot10^{-6}).
\]
Here \(n=798,\ T=10,\ a=3,\ b=40,\ d=37,\ \ell=3\). For the exact filter, the coefficients of \(D_3(u)^3\) from index \(-6\) to \(6\) are \(1,6,21,50,90,126,141,126,90,50,21,6,1\). If these are \(c_k\), the coefficient of \(\cos(ju)\) in \(\Psi_3(u)\) is \(a_j=(c_{j-1}-c_{j+1})/j\). Its constant coefficient is \(197/7\), so the eigenvalues \(\lambda_j=a_j/(2(197/7))\) have numerators \(357,266,161,77,28,7,1\) over \(394\). The enclosure uses these rational weights, the exact Paley positional sign, ball DFTs, and interval square roots at each iterate. This finite obstruction rules out a universal pointwise sign argument. The required weighted asymptotic estimate remains open.

```sh
.venv/bin/python -B research/paley-delayed-shifted-covariance-check.py --scan-through 25000 --certify-pointwise-example
```
