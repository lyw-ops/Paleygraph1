# R222 mixed-contact review: actual opposite Gram and low-amplitude donors

This report concerns the single shared criterion \(\texttt{cand:static-signed-defect}\). Let \(p\equiv1\bmod 4\) run through primes, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and fix a sign \(\sigma\). All vector norms count coordinates. Write \(j=\mathbf1/\sqrt n\) and \(a_t=r_\sigma-t/\sqrt T\) for the mean in mass-\(\sqrt n\) units, always at the actual uncapped endpoint. The actual minimizing opposite row and its normalized contact are
\[
 v_t=e_0+q_t-b_t=(1+\tau_t)e_0+q_t-m_tu_t,\quad
 u_t=x_te_0+f_t,\quad E_t=\|f_t\|^2,\quad
 b_t=m_tf_t,\quad \tau_t=m_tx_t,
\]
where \(q_t,b_t\) are nonnegative and zero at the mark, and \(\langle q_t,u_t\rangle=0\). In particular
\[
 g_t:=x_t-a_t=m_tE_t\le t/\sqrt T,\qquad
 F(t):=\sqrt n\|b_t\|^2=\sqrt n\,m_t^2E_t .
\]
All transforms below are unitary from the cyclic row group to \(Q\); \(*\) on rows is counting convolution. Write \(\Phi_t=\widehat u_t\). At \(t=0\) take any true opposite endpoint row \(v_0=e_0+q_0\) of marked value one and mean \(a_0=r_\sigma\), with \(b_0=m_0=\tau_0=0\).

## Audit of the quantitative integral and the two-offset test

The [two-offset pairing identity](../coordination/roadmaps/signed-defect-contact-transport.md#an-identity-between-two-actual-minimizing-rows) follows by expanding \(\langle v_s,u_t\rangle=a_s\) and \(\langle v_t,u_s\rangle=a_t\), multiplying the identities by \(m_t,m_s\), respectively, and adding. Both cross terms are nonnegative. In particular, for \(B(t)=n^{1/4}b_t\) and \(\ell(t)=\sqrt{n/T}\,m_t=F'(t)/2\), it gives \(\|B(t)-B(s)\|^2\le(t-s)(\ell(t)-\ell(s))\). The normalized row is absolutely continuous on compact positive-offset intervals: the sum of its changes on disjoint intervals is at most the square root of the total length times the square root of the total increase of the monotone \(\ell\). At a common differentiability point \(\|B'\|^2\le\ell'\); the integral of \(\ell'\) is bounded by the total increase, so jumps or a singular part of \(\ell\) could not invalidate the estimate.

On \(D_\sigma\), put \(z_\xi(t)=\sqrt n\,\widehat b_t(\xi)\). The exact sector relation is \(\sqrt n\,\widehat q_t(\xi)=z_\xi(t)-1\). For \(\Psi(y)=\int_0^y v\min(1,|1-v|)\,dv\) the inequalities \(y^2/24\le\Psi(y)\le y^2/2\) hold on each of the intervals cut by \(0,1,2\). Thus for the [draft integral test](../coordination/roadmaps/signed-defect-mixed-convolution-action.md) with clipped \(W(t)=\sum_{D_\sigma}|\widehat f_t|^2\min(1,|z(t)-1|^2)\), the chain rule gives
\[
 \left|\frac1{\sqrt n}\sum_{D_\sigma}[\Psi(z_\xi(t))-\Psi(z_\xi(s))]\right|^2
 \le [\ell(t)-\ell(s)]\int_s^t\sqrt n\,m_v^2W(v)\,dv.
\]
Pairing with \(v_D\) gives \(E_d\ge (D-d)^2\sqrt n/(TF(D))\), and \(\|P_\sigma f_d\|^2=E_d-O(1)\) follows from the exact sector and bounded \(x_d\). On \(F(D)\le M\), use \(d\in[D/3,2D/3]\), compare \(s=d/100\) using \(F(s)\le(s/d)F(d)\), then bound \(m_v\le m_d\). This gives \(\int_{d/100}^d W\gg (\sqrt n/T)F(d)^2/\ell(d)^3\). Applying the mean-value theorem to \(F^{1/3}\) on the middle third bounds \(\ell(d)/F(d)^{2/3}\ll F(D)^{1/3}/D\) at a suitable \(d\). Consequently
\[
 \int_{D/300}^{2D/3}W(t)\,dt\gg D^3\frac{\sqrt n}{TF(D)}
\]
on every such subsequence, including \(F(D)\to0\). For sufficiency in the other direction it is not necessary to use monotonicity of \(E_t\): the identity \(F(t)E_t=\sqrt n\,g_t^2\) and \(F(t)\ge F(D/300)>0\) on the band bound \(E_t\) uniformly by \(O_D(\sqrt T/F(D/300))\).

The [fixed-receiver estimate](../coordination/roadmaps/signed-defect-two-offset-mixed-test.md) also passes. On either \(|z_d-1|\ge1/3\) or \(|z_d-1|<1/3,\ |z_s|\le1/3\), the later or earlier clipped multiplier (or the difference in the second case) pays at least \(1/9\) of the receiver energy. On the remaining modes \( |z_d|^2\le16|z_s|^2\), so their energy is at most \(16F(s)E_d/F(d)\), by Plancherel. The ratio is at most \((s/d)^2\) by convexity of \(\sqrt F\) and \(F(0)=0\). This proof does not assume the interior defects are bounded below.

## Exact Gram with an earlier actual affine row

For a real even row \(h\), let \(\mathcal G(h)_{\xi\eta}=\widehat h(\xi/\eta)\) with \(\xi,\eta\in Q\); set \(C_h=\mathcal G(h)/\sqrt n\). Then \(C_h\) is diagonalized by the unitary transform from row coordinates, with eigenvalues \(h(i)\). Set \(G_s=\mathcal G(u_s)\), \(D_s=\operatorname{diag}(\Phi_s)\), and \(\mu_t=\langle j,q_t\rangle=a_t+\langle j,b_t\rangle-1/\sqrt n\). In this notation the probability Gram of the bulk positive row is \(\mathcal G(q_t)/\mu_t\).

Fix \(0\le t\le s\) with \(0<s\le D\). The exact opposite sectors give \(v_t*u_s=a_t\mathbf1\), including \(t=0\), and so
\[
 G_s\circ\mathcal G(q_t)
   =C_{u_s*q_t}
   =a_t I-\frac{G_s}{\sqrt n}+C_{u_s*b_t}.                    \tag{1}
\]
Here \(\circ\) means entrywise product. The last term in (1) is positive semidefinite and has norm at most \(\varepsilon_{t,s}:=\|b_t\|\,\|u_s\|\). Convexity of \(\sqrt F\) gives \(\|b_t\|\le(t/s)\|b_s\|\); Cauchy--Schwarz gives \(E_s\ge(\sqrt n-x_s)^2/(n-1)\) and hence \(E_s\gg1\) uniformly. Consequently
\[
 \varepsilon_{t,s}\le(t/s)g_s\sqrt{1+x_s^2/E_s}
                 =O_D(t/\sqrt T).
\]
There is no bounded-defect requirement or lower bound on \(t,s\) for this estimate. In particular, \(\mu_t\asymp1\), since \(a_t\asymp1\) and \(|\mu_t-a_t|\le\|b_t\|+1/\sqrt n\).

The covariance of the contact probability \(u_s/\sqrt n\) gives \(G_s\succeq\Phi_s\Phi_s^*\). For every nonnegative \(h\), the Schur product theorem gives \(0\preceq D_s\mathcal G(h)D_s^*\preceq G_s\circ\mathcal G(h)\). Applied to (1), this gives the *global one-sided* bound
\[
 0\preceq D_s\mathcal G(q_t)D_s^*\preceq (a_t+\varepsilon_{t,s})I.
                                                                  \tag{2}
\]
There is no compression cost in (2), because the marked term \(-G_s/\sqrt n\) is negative semidefinite. In contrast, the *two-sided* normalized product-Gram comparison, compressed to a set \(A\subset Q\), has error bounded by
\[
 \frac{|\mu_t-a_t|+\varepsilon_{t,s}
       +n^{-1/2}\min\{|A|,\sqrt{|A|(E_s+x_s^2)}\}}{\mu_t}.
\]
The last bound follows from the trace of \(G_s(A,A)\) and the squared Fourier norm on each full row. This error is \(o(1)\) if \(|A|=o(\sqrt n)\), or more generally when \(|A|(E_s+x_s^2)=o(n)\). This conclusion concerns the product Gram, not a two-sided bound for the weighted Gram in (2).

For the *signed* affine row \(v_t\), use \(\mathcal G(v_t)=\mathcal G(e_0+q_t)-\mathcal G(b_t)\). Since \(G_s\circ \mathcal G(e_0+q_t)=a_t I+C_{u_s*b_t}\), and since \(\|G_s\circ\mathcal G(b_t)\|\le\varepsilon_{t,s}\), the same covariance argument yields
\[
 -\varepsilon_{t,s} I\preceq D_s\mathcal G(v_t)D_s^*
                    \preceq (a_t+\varepsilon_{t,s}) I.             \tag{3}
\]
In particular the block between disjoint coordinate sets in (3) has norm at most \(a_t/2+\varepsilon_{t,s}\), by subtracting \(a_t I/2\). This is the same leading bound as at the exact endpoint even though the individual signed Gram is no longer positive semidefinite.

## Localization at every earlier genuine affine row

Fix \(0<d<D\) and a subsequence with \(F(D)\le M\). Allow \(0<s\le d\) to vary with \(p\); choose \(0<\beta\le1\), \(S_\beta=\{\xi\in D_\sigma:|\Phi_s(\xi)|\ge\beta\}\), and an inversion-invariant \(B\subset S_\beta\) on which \(|\sqrt n m_d\Phi_d|>\Lambda\ge1\). No fixed sign is needed until the conclusion below. Write \(w=P_Bu_d\), \(y=u_d-w\), \(E_B=\|w\|^2\), \(M_d=\|u_d\|^2\), \(S_B=\sum_B\Phi_d\), \(L_B^{(1)}=\sum_B|\Phi_d|\), and \(\zeta=\max_B|\Phi_d|\). Assume \(E_B>0\). The norm bounds from (2)--(3) imply for every \(0\le t\le s\)
\[
 \begin{aligned}
 \sqrt n\langle q_t,w^2\rangle
  &\le (a_t+\varepsilon_{t,s})\beta^{-2} E_B,\\
 \left|\sum_{\substack{\xi\in B,\eta\in S_\beta\setminus B\\
                       \xi/\eta\in D_{-\sigma}}}
       \Phi_d(\xi)\Phi_d(\eta)\widehat v_t(\xi/\eta)\right|
  &\le (a_t/2+\varepsilon_{t,s})\beta^{-2}\sqrt{E_B M_d}.
 \end{aligned}                                                     \tag{4}
\]
Indeed, use the vectors with entries \(\Phi_d/\Phi_s\) on the indicated sets. The block in the second inequality is a block of (3); identity ratios are absent, and \(\widehat v_t\) vanishes on \(D_\sigma\). Neither estimate uses a large-amplitude assumption on the *opposite* row.

For comparison, if \(O_t(B)\) denotes the opposite-ratio sum with \(\eta\in D_\sigma\setminus B\), unitary Fourier expansion gives \(O_t(B)=\sqrt n\langle v_t,wy\rangle\): the constant coefficient of \(y\) has zero coefficient in this pairing because \(B\subset D_\sigma\). Substitution of \(v_t=(1+\tau_t)e_0+q_t-m_tu_t\) then gives the exact expansion
\[
 O_t(B)=(1+\tau_t)x_d S_B-\sqrt n\langle q_t,w^2\rangle
     -(1+\tau_t)\sqrt n\,w(0)^2+\sqrt n\langle q_t,u_d w\rangle
     -m_t\sqrt n\langle u_t,wy\rangle .
\]
Here \(\|w\|_\infty\le m_d E_B/\Lambda\) by summing absolute Fourier coefficients on the mask. The last three terms are \(O_D(F(D)E_B/\Lambda)\) on the indicated subsequence, uniformly in \(t\). For the first of those three use \(\sqrt n m_d^2=F(d)/E_d\) and \(E_B\le M_d=O(E_d)\). For the second use
\(\langle q_t,u_d\rangle=a_t-x_d+\langle b_t,u_d\rangle=O_D(T^{-1/2})\)
and \(m_d\sqrt{n/T}=F'(d)/2\le F(D)/(2(D-d))\). For the third use
\(m_t\sqrt n\,m_d\|u_t\|\|u_d\|\ll\sqrt{F(t)F(d)}\), with the term zero at \(t=0\).

Combining the expansion with (4), if
\[
 \zeta\beta^{-2}\sqrt{M_d/E_B}=o(1),                              \tag{5}
\]
the low-early-amplitude donor sum satisfies
\[
 \sum_{\substack{\xi\in B,\ \eta\in D_\sigma\setminus S_\beta\\
                  \xi/\eta\in D_{-\sigma}}}
      \Phi_d(\xi)\Phi_d(\eta)\widehat v_t(\xi/\eta)
      = x_d S_B+o\bigl(L_B^{(1)}\bigr)
      \qquad(0\le t\le s),                                       \tag{6}
\]
with uniform error, since \(L_B^{(1)}\ge E_B/\zeta\), \(E_B\le M_d\), and \(\tau_t=O_D(T^{-1/2})\). This proves the extension of the [endpoint-only donor localization](../coordination/roadmaps/signed-defect-internal-external-ratios.md#locating-the-marked-term-at-the-exact-endpoint) to a continuum of earlier actual rows. It is valid when \(F(d)\) vanishes, provided the explicit mask conditions still hold. If the coefficients on \(B\) have one sign, the magnitude in (6) is \((x_d+o(1))L_B^{(1)}\), since \(x_d\asymp1\).

A concrete arithmetic test is therefore to show that the sum in (6) is \(o(L_B^{(1)})\) for **at least one** genuine earlier row \(v_t\) (with \(t\) allowed to vary in \([0,s]\)), on each putative one-sign overlap mask satisfying the stated cutoffs and (5). This must retain the exact opposite-sign Paley ratios and actual donor weights; an absolute Gram bound on the above-cutoff donor block will not decide it. It would exclude that mask regime, not by itself prove the diffuse fixed-receiver bound or settle \(S^-\).

## Limit of deleting the mark in the vanishing branch

A separate quantitative observation explains why the completed or difference convolutions cannot substitute for the original test in one part of the vanishing branch. If \(F(D)=o(T^{-1/2})\) on an eligible prime subsequence, then for fixed \(0<d<D\) and all \(t\le d\) the slope secant gives \(\sqrt n\,m_t\le \sqrt T F(D)/(2(D-d))=o(1)\). Since \(|\widehat f_t|\le\|f_t\|_1/\sqrt n\le1\), all \(|z_\xi(t)|=o(1)\) uniformly. Thus \(W_{t,d}(D_\sigma)=(1+o(1))E_d\) uniformly, whereas the projected completed convolution and the clipped difference have squared norms \(o(E_d)\). Here \(E_d\gg_D\sqrt T/F(D)\) by later-offset pairing. This is a conditional limitation of those replacements, not evidence that the hypothesized subsequence exists.

No new numerical check is claimed. Both kinds of reduction were audited algebraically; (1)--(6) are new scoped deductions for the actual affine rows. The required prime estimate, bilateral signed-defect divergence, and the first credited delayed tail remain open.
