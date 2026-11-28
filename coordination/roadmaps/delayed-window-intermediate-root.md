# The intermediate rooted response on high opposite-sign sites

A single inverse at width \(T^{-1/2}\) tests the intermediate obstruction. The stationary support identities restrict a failure at that width to a negative pairing on the high opposite activations. A fourth-moment estimate on the observed inverse vector would rule out this pairing. The deductions await independent review.

## A two-width inequality

Use the stationary sign set, \(P=P_s\), \(Q=Q_s^\perp\), \(q=P_se_0\), \(\mathcal A=PQP\), and \(h,\kappa,\delta,\rho\) from the [root band draft](delayed-window-root-band.md). In particular \(E=\|w\|^2\) is the stationary energy. Select \(s=s_*\) from the [paired root test](delayed-window-paired-root-observation.md#coupling-the-two-constant-responses), which retains its full constant-factor energy comparison. Set

\[
r=T^{-1/2},\qquad v_r=r(rI+4\kappa\mathcal A)^{-1}q,\qquad
m_r=\langle q,v_r\rangle=v_r(0).
\]

These use the exact stationary mask at the original damping, including when the inverse is evaluated at the wider width \(r\). Let \(\mu\) be the spectral measure at \(q\) and write \(\mathcal Z=\int(h^2+4\kappa\lambda)^{-1}\,d\mu(\lambda)\), \(\mathcal D=h^2\|(h^2+4\kappa\mathcal A)^{-1}q\|^2\). The two-width inequality is

\[
m_r\le r\mathcal Z,\qquad
\mathcal Z\le m_r/r + h^{-1}\sqrt{m_r\mathcal D}.
\tag{1}
\]

For the upper bound split the integrand for \(\mathcal Z\) by the factors \(r/(r+4\kappa\lambda)\) and \(4\kappa\lambda/(r+4\kappa\lambda)\). The second term is at most \(m_r/r\). In the first use Cauchy–Schwarz and \((r/(r+4\kappa\lambda))^2\le r/(r+4\kappa\lambda)\). The lower comparison uses \(r\ge h^2\). Thus, **conditional on \(\mathcal D=O(T^{-1})\)**, \(m_r=o(1)\) is equivalent to the whole-window energy test \(\mathcal Z=o(\sqrt T)\). It can be checked without spectral projection or eigenvalue counting.

## Locating the relevant part of the observation

Let \(a=A_{-s}=(\Phi(w)-s w)/2\), \(a_0=a(0)\), \(a_C=Q a\), and \(x=P_s A_s\). For \(\epsilon>0\) let \(H_\epsilon\) consist of the observed sites on which \(a_C(i)>\epsilon/(r\sqrt n)\). These are bulk coordinates in \(C\); the exact mass bound \(\sum_{i\in C}a_C(i)\le g\sqrt n\), \(g\le1\), gives \(|H_\epsilon|\le nr/\epsilon\). Define

\[
L_\epsilon=r^{-1/2}\|\mathbf1_{H_\epsilon}(v_r)_-\|,\qquad
(v_r)_-=\max(-v_r,0)\quad\text{coordinatewise}.
\]

The inverse equation gives \(\|v_r\|\le\|q\|\le1\) and

\[
r\|v_r\|^2+4\kappa\|Qv_r\|^2=r m_r .
\tag{2}
\]

The stationary identity \(a_0q=\delta x-P_sa_C\) also gives the signed equality

\[
a_0m_r=\delta\langle x,v_r\rangle-\langle a_C,Qv_r\rangle .
\tag{3}
\]

The part of \(a_C\) off \(H_\epsilon\) has squared norm at most \(\epsilon/r\). Its contribution to (3) is bounded by \(\sqrt{\epsilon m_r/(4\kappa)}\) by (2); the high part contributes at most \(\sqrt E\,\sqrt r\,L_\epsilon\), since \(a_C=|w|\) on \(C\). The term \(\delta|\langle x,v_r\rangle|\) is \(O(\delta\sqrt E)\). Using the uniform lower bound on \(a_0\) and absorbing the square-root term yields

\[
m_r\ll \epsilon+\sqrt{r E}\, L_\epsilon+\delta\sqrt E .
\tag{4}
\]

Under \(\mathcal D=O(T^{-1})\), Cauchy–Schwarz first gives \(\mathcal Z=O(\sqrt T)\) and hence \(E=O(\sqrt T)\) on the selected sign. Therefore for every fixed \(\epsilon>0\) the condition \(L_\epsilon=o(1)\), followed by \(\epsilon\downarrow0\) in (4), suffices for \(m_r=o(1)\). Conversely \(m_r=o(1)\) forces \(L_\epsilon=o(1)\) for every \(\epsilon>0\) by (2).

If the energy criterion fails under this damping bound, a subsequence has \(m_r\gg1\) by (1). For sufficiently small fixed \(\epsilon\), (3) then gives a negative pairing of fixed magnitude on \(H_\epsilon\). In particular

\[
\|\mathbf1_{H_\epsilon}(v_r)_-\|\gg \sqrt r,\qquad
\|\mathbf1_{H_\epsilon}a_C\|^2\gg r^{-1}.
\]

The vectors here are the actual inverse column and opposite activation. The observed vector \(Q v_r/\sqrt r\) has bounded norm and forbidden projection of norm \(O(\sqrt r)\), since \(P_sQv_r=r(q-v_r)/(4\kappa)\). Its negative component must carry fixed squared mass on the specified high sites of size \(O(nr)=O(n/\sqrt T)\).

## A fourth-moment sufficient condition

The same high-site condition follows from a negative fourth-moment bound. Define

\[
F_s(r)=\frac nr\sum_{i\in C} ((v_r(i))_-)^4 .
\]

In fact \(\|a_C\|_{4/3}\le\|a_C\|_1^{1/2}\|a_C\|_2^{1/2}\ll n^{1/4}E^{1/4}\); then (3) gives

\[
m_r\ll \delta\sqrt E+(r E F_s(r))^{1/4}.
\tag{5}
\]

Thus \(\mathcal D=O(T^{-1})\) and \(F_{s_*}(T^{-1/2})=o(1)\) suffice together for the first credited tail. If the energy criterion fails under the damping bound, \(F_{s_*}(T^{-1/2})\gg1\) on the offending subsequence.

This fourth moment is on the solution of an equation on the observed sites alone. With \(z=Q v_r\),

\[
(rI_C+4\kappa Q P_s Q)z=rQq,\qquad
Qq=\tfrac12 Q(sK e_0-\mathbf1/n).
\tag{6}
\]

The source is a known Jacobi column restricted to the actual stationary opposite signs. No support replacement is used in (6). The uniform damping and fourth-moment estimates remain open.

## A two-sign obstruction to a balanced failure

Use \(m_{r,+},m_{r,-}\) and \(v_{r,+},v_{r,-}\) for both signs at the same width. The two favorable vectors are orthogonal. Their observations are on disjoint sets which partition the bulk, so

\[
m_{r,+}m_{r,-}
\le \|Q_+^\perp v_{r,+}\|\|v_{r,-}\|
+\|Q_-^\perp v_{r,-}\|\|v_{r,+}\|
\le \sqrt{r/\kappa}\,\sqrt{m_{r,+}m_{r,-}}.
\]

The second inequality uses (2) for both signs. Thus

\[
m_{r,+}m_{r,-}\le r/\kappa .
\tag{7}
\]

Assume both \(\mathcal D_+\) and \(\mathcal D_-\) are \(O(T^{-1})\), and suppose \(E\ge c\sqrt T\) on a subsequence for some fixed \(c>0\). The selected-sign bound gives \(E=O(\sqrt T)\) there. For \(s=s_*\) we have \(m_{r,s}\gg1\) by (1), so \(m_{r,-s}=O(r)\) by (7). Applying (1) to the other sign gives \(\mathcal Z_{-s}=O(T^{1/4})\). Write \(\xi_\sigma=\rho((h g_\sigma)^{-1}-1)\) for the two scalar energy terms in the [paired formula](delayed-window-paired-root-observation.md#coupling-the-two-constant-responses). Since \(\xi_{-s}\ge E/2\), that formula implies \(U_{-s}\gg \xi_s\) and hence \(\xi_s=O(T^{1/4})\).

This bounds the actual Fourier sector energy. Let \(v_{\rm const}\) be the constant fit from the [damping band identity](delayed-window-root-band.md#the-exact-input-in-each-observation-band). With the notation of the paired root observation, write \(J_0=\langle j_I,(D_s^{\rm obs})^{-1}j_I\rangle\). Its rank-one formula gives \(1-4\kappa J_0=1/(4J_s)\). Its complement inverse formula also gives

\[
1-4\kappa J_0
=\delta^2+\min_{v\in V_s}\big[\delta^2\|v\|^2+\kappa\|Q(v-j)\|^2\big].
\]

Indeed if \(N=\delta^2 I+\kappa P_s QP_s\) and \(t=P_sQj\), the minimum is \(\kappa\|Qj\|^2-\kappa^2\langle t,N^{-1}t\rangle\). Rescale this fit by \(-\rho g/\kappa\) to recover \(v_{\rm const}\). It follows that

\[
\|v_{\rm const}\|^2\le (\rho g/\kappa)^2[(h^2J_s)^{-1}-1].
\]

Here \(h^2J_s=\alpha/(1+\xi_s/\rho)-h/2\), so the bracket is \(O(\xi_s)\) when \(hE=o(1)\), as on the critical subsequence. The exact damping identity bounds \(\|P_s A_s-v_{\rm const}\|\) by \(2a_0\sqrt{\mathcal D_s}\). Since \(P_s A_s=sP_s w/\rho\), we get \(\|P_s w\|^2=O(T^{1/4})\).

The bulk energy on the physical sign \(s\) is also \(O(T^{1/4})\). This follows on equating \(s\langle w,Kw\rangle=2\|P_sw\|^2-E\) with \((\rho/\alpha)s\langle w,\Phi(w)\rangle\). The root contributes \(O(1)\), and off the root the latter pairing counts same-sign squares positively and opposite-sign squares negatively. Consequently a failure under both damping estimates must place all but \(O(T^{1/4})\) of the stationary energy on the other sign in both bases. In particular, a fixed positive share of energy in each Fourier sector on the critical prime sequences would exclude the failure under those damping assumptions.

## Outward finite checks at the wider width

The [checker](../../research/paley-delayed-intermediate-root-check.py) verifies the stationary bulk signs and encloses the ridge column from its residual using the coercivity lower bound \(r\). The same norm error bounds the negative part on the high sets and its fourth norm. When threshold membership is uncertain, the high set is enclosed between a guaranteed subset and a possible superset.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-intermediate-root-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-intermediate-root-check.py \
  --primes 1000033 --square-roots
```

The following are outward upper bounds at \(r=T^{-1/2}\).

| Field order | \(m_{r,+}\) | \(m_{r,-}\) | \(F_+(r)\) | \(F_-(r)\) |
| ---: | ---: | ---: | ---: | ---: |
| 997 | 0.142211905 | 0.139785124 | 0.000665689 | 0.000676009 |
| 8209 | 0.110935519 | 0.112470929 | 0.000335965 | 0.000352743 |
| 22769 | 0.103324910 | 0.101814233 | 0.000277973 | 0.000272138 |
| 100049 | 0.084956842 | 0.084925067 | 0.000160992 | 0.000163490 |
| 1000033 | 0.062401972 | 0.062275879 | 0.000068632 | 0.000068479 |
| \(313^2\) | 0.084794060 | 0.085839902 | 0.000159039 | 0.000168499 |

At \(p=1000033\) \(H_1\) is empty for both signs. For \(\epsilon=1/2\), the two \(L_\epsilon\) values are at most \(0.039701020\) and \(0.039751469\). The wider-width statistics at \(313^2\) are comparable to the prime at the same \(T\); the earlier damping-width contribution on its positive side still exceeds \(2.85\). This underlines the independent role of the small-width damping assumption.
