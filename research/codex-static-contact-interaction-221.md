# R221 interaction on the actual minimizing contact

This follows the [independent review](gpt-independent-audit-221.md) of [the signed-defect derivation](codex-static-signed-defect-221.md). The sole question remains cand:static-signed-defect. Use the real even spectra, actual uncapped endpoint \(r=r_\sigma\), \(a_d=r-d/\sqrt T\), \(T=\lceil n^{1/3}\rceil\), and counting norms of that derivation.

For a minimizing row \(v_d\) let \(b_d=(v_{d,\mathrm{bulk}})_-\) with root zero. Let \(u_d\) be its mass-\(\sqrt n\) contact in \(U_\sigma\). Write
\[
x_d=u_{d,0},\qquad E_d=\|u_{d,\mathrm{bulk}}\|^2,\qquad
b_d=m_d u_{d,\mathrm{bulk}},\qquad g_d=x_d-a_d=m_d E_d.
\]
Thus \(F(d)=\sqrt n\,m_d g_d\). At every fixed positive offset under consideration, \(g_d>0\) for all sufficiently large primes, because \(a_d<r\).

## Exact slope at the true endpoint

Take \(z\in U_{-\sigma}\) with \(z_0=0\) and \(\sqrt n\,\operatorname{mean}(z)=-1/\sqrt T\). Such a direction comes from a constant and \(P_{-\sigma}e_0\). The row \(v_d+h z\) is admissible at \(d+h\). The squared negative part is continuously differentiable with Lipschitz derivative, so
\[
F(d+h)\le F(d)-2\sqrt n\,h\langle b_d,z\rangle
             +\sqrt n\,h^2\|z\|^2.
\]
Since \(b_d+m_dx_de_0=m_du_d\) and \(z_0=0\), complementary pairing gives \(\langle b_d,z\rangle=-m_d/\sqrt T\). Apply the upper bound for both signs of \(h\) and use convexity. The left and right derivatives agree and
\[
F'(d)=2\sqrt{n/T}\,m_d,\qquad
\frac{F'(d)}{F(d)}=\frac{2}{\sqrt T\,g_d}.
\tag{3}
\]

Suppose \(F(D)\le M^2\) for a fixed \(D>0\) along a prime subsequence. All the estimates below are on closed subintervals of \((0,D)\). Pair \(u_d\) with the true minimizing row \(v_D\), using \(x_d>a_d\) and \(\|b_D\|\le M n^{-1/4}\). Independently, bound the forward slope of \(F\) by the secant to \(D\). These give
\[
E_d\ge \frac{(D-d)^2\sqrt n}{TM^2}\gg\sqrt T,\qquad
m_d\le\frac{M^2}{2(D-d)\sqrt{n/T}}=O(T^{-1}).
\tag{4}
\]
If a fixed \(d\in(0,D)\) has \(F(d)\ge f_*>0\) along a further subsequence, (3) and (4) imply \(g_d\asymp T^{-1/2}\). Its upper bound is \(g_d\le d/\sqrt T\) since \(x_d\le r\). Combining \(F=\sqrt n\,m_dg_d\) with (4) gives \(m_d\asymp T^{-1}\) and \(E_d\asymp\sqrt T\).

If the defects vanish at every fixed inner offset, use a fixed \(D'\) with \(d<D'<D\) and replace \(M^2\) in (4) by \(F(D')\). Then \(E_d/\sqrt T\to\infty\) and \(m_d=o(T^{-1})\) at each fixed inner \(d\).

For any bounded-defect subsequence, an actual endpoint optimizer \(u^\star\) gives \(\langle u^\star_{\mathrm{bulk}},b_d\rangle\ge d/\sqrt T\). Every coordinate of \(u^\star\) is at most \(r\) by opposite-translate averaging, and its mass is \(\sqrt n\). Hence \(F(d)\ge d^2/(rT)\). Apply the mean-value theorem to \(\log F\) on \([D/3,2D/3]\), with upper bound \(F(D)\le M^2\). At some field-dependent \(d_p\) in this interval,
\[
g_{d_p}\gg_D\frac{1}{\sqrt T\log(2+n)}.
\tag{5}
\]
This gives a possibly logarithmically smaller margin in the branch where the defects vanish at every fixed inner offset.

## Matched cuts and signed interaction

Take \(\ell_n=1/\log(2+n)\), and on the bulk set
\[
w=(u_{d,\mathrm{bulk}}-\ell_n n^{-1/3})_+,\qquad c=m_dw.
\]
Both have root zero. The second row is the clip of the same \(b_d\), at height \(m_d\ell_n n^{-1/3}\). Their common support has size \(O(n^{5/6}\log(2+n))\) by the mass bound. By (4),
\[
\|u_d-w\|^2\le x_d^2+\ell_n n^{1/6}=o(E_d),\quad
\|w\|^2=(1+o(1))E_d,\quad
\|P_{-\sigma}w\|^2=o(E_d).
\]
Also \(\|Jw\|\le1\). In the exact sector identity the removed root and clipped entries therefore cost \(o(E_d)\), giving
\[
m_d\langle \sigma K w,w\rangle
=m_d\big(\|w\|^2-\|Jw\|^2-2\|P_{-\sigma}w\|^2\big)
=(1+o(1))g_d.
\tag{6}
\]
The cut interaction survives deletion of any pairs of maximum row and column degree \(L=o(\sqrt n)\). Indeed the masked operator has norm \(O(L/\sqrt n)\) and the norm product for these matched weights is \(m_d\|w\|^2=(1+o(1))g_d\). This improves the deletion scale for these actual contacts from \(o(n^{1/3})\) in the separate-weight test.

To test cancellation on disjoint sets, randomly color the inversion orbits of \(w\) with independent signs and write \(z=\sum_j\epsilon_j w_j\), where \(w_j\) is the part on orbit \(j\). Let \(w_A=(w+z)/2\) and \(w_B=(w-z)/2\). Symmetry gives
\[
\langle \sigma K w_A,m_dw_B\rangle
=\tfrac{m_d}4\big(\langle \sigma Kw,w\rangle-\langle \sigma K z,z\rangle\big).
\]
For the orbit matrix \(A_{ij}=\langle \sigma K w_i,w_j\rangle\),
\(\left|A_{ij}\right|\ll n^{-1/2}\|w_i\|\|w_j\|\), since an orbit has at most two elements. Thus \(\sum_i A_{ii}=O(\|w\|^2/\sqrt n)\), and the variance of \(\sum_{i,j}\epsilon_i\epsilon_jA_{ij}\) is \(O(\|w\|^4/n)\). Consequently the signed interaction on the disjoint even supports, divided by \(g_d\), tends to \(1/4\) in probability. The preceding mask error bound transfers this to the same sparse deletions.

In the branch with \(F(d)\ge f_*>0\) at a fixed inner offset, this also gives a lower bound of order \(n^{-1/6}\) at the fixed cut heights used in (2). Use \(w_\lambda=(u_{d,\mathrm{bulk}}-\lambda n^{-1/3})_+\) and \(c_\beta=(b_d-\beta n^{-2/3})_+\). The total negative mass is \(m_d(\sqrt n-x_d)=O(n^{1/6})\). Hence \(\|c_\beta-b_d\|\ll\sqrt\beta\,n^{-1/4}\). Likewise \(\|w_\lambda-u_{d,\mathrm{bulk}}\|\ll\sqrt\lambda\,n^{1/12}\). On each of the two selected supports, relative to the matched cuts the error in the bilinear is \(O((\sqrt\lambda+\sqrt\beta+o(1))n^{-1/6})\), using \(\|K\|\le1\), \(\|w\|=O(n^{1/12})\), and \(\|b_d\|=O(n^{-1/4})\). Small fixed \(\lambda,\beta\) preserve positive critical interaction. This comparison uses the cut heights of (2). Applying (2) itself at the same offset would require its separate root-shortfall hypothesis. The field-dependent offset in (5) uses the matched thresholds and gives a lower bound at the logarithmically weaker scale.

## Residual on the zeros of the complementary row

Let \(q_d=(v_{d,\mathrm{bulk}})_+\), extended by zero at the root. From \(v_d=(1+m_dx_d)e_0+q_d-m_du_d\), the exact sectors give \(\sigma Kv_d=Jv_d-v_d\) and \(\sigma Ku_d=u_d-Ju_d\). Substitution on the bulk gives
\[
q_{d,i}+(\sigma Kq_d)_i
=2b_{d,i}+\frac{a_d-m_d}{\sqrt n}
 -(1+m_dx_d)(\sigma Ke_0)_i.
\tag{7}
\]
Let \(Z_d=\{i\ne0:q_{d,i}=0\}\). It contains the support of \(b_d\). On this set the residual after subtracting the mark and mean terms satisfies
\[
\left\|\mathbf1_{Z_d}\left(\sigma Kq_d
  -\frac{a_d}{\sqrt n}\mathbf1+\sigma Ke_0\right)\right\|
=2m_d\sqrt{E_d}+O(m_d).
\tag{8}
\]
The error follows from \(\|\mathbf1/\sqrt n\|=1\), \(\|Ke_0\|\le1\) and \(x_d=O(1)\). An \(o(m_d T^{1/4})\) estimate on this exact residual at an inner offset would contradict (4). The scale is relative to \(m_d\), including when \(m_d=o(T^{-1})\). It is a test on the actual positive part at its own zeros.

## The remaining estimate

The signed phase average is exactly \(\sum_{a\in Q}\sigma s(a)|\widehat w(a)|^2\), with the unitary transform to positional coordinates. Dropping the root, deleting sparse relations, and averaging disjoint cuts retain the leading term in (6). Under the bounded-defect assumption the true clipped row puts \(1-o(1)\) of its centered squared Fourier mass in the allowed sign, and almost all random disjoint splits retain one quarter of the leading term. One exact requirement for excluding the obstruction is to rule out \(E_d\gg\sqrt T\) for the true contact at an inner offset under \(F(D)\le M^2\). Conversely a genuine minimizing contact with \(E_d\gg\sqrt T\) at one fixed \(d>0\) on a prime subsequence has bounded defect, using \(F(d)=\sqrt n\,g_d^2/E_d\) and \(g_d\le d/\sqrt T\). This converse uses the contact energy. Equation (8) provides a way to express the missing prime-specific estimate in terms of the complementary row. Both outcomes of the direct static question remain open.

## Verification

The independent reviewer checked (3)–(6), the probability and sparse deletion bounds, and the fixed-height comparison. Equations (7)–(8) are a direct substitution into the two sector equations by the coordinator.

Using the existing signed-defect solver at \(p=997,22769\) for both signs and \(d=1/2\), a centered difference with step \(10^{-4}\) agreed with the slope in (3) within \(8.1\cdot10^{-8}\). For 32 inversion-orbit splits in each case, the largest absolute discrepancy in the exact split identity was \(8.7\cdot10^{-18}\). These checks used floating-point approximate contacts and the midpoints of the saved certified endpoint intervals.

The same four cases gave a maximum bulk discrepancy of \(2.2\cdot10^{-10}\) in (7). The measured zero-set correction norms divided by \(m_d\) ranged from 1.339 to 1.364. This is a numerical check of the sector substitution.
