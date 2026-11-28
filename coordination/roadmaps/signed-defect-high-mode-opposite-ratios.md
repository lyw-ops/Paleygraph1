# Opposite-sign ratio transport at each high receiver mode

The [joint Fourier mask](signed-defect-joint-overlap-mask.md) uses a positive early multiplier to test the later energy. The actual pinned equations impose a further condition on every high later mode. After centering by the known mark, the opposite-sign ratio term must track its signed Fourier amplitude with a negative coefficient, uniformly at all earlier offsets including the exact endpoint. The deductions await independent review.

## A pointwise formula with an earlier pinned row

Fix one sign \(\sigma\) and \(0<d<D\). Use \(\Phi_t=\widehat u_t\), \(M_t=\|u_t\|^2=E_t+x_t^2\), and the actual opposite row

\[
 v_s=(1+\tau_s)e_0+q_s-m_su_s,\qquad \tau_s=m_sx_s,
 \qquad 0<s\le d .
\]

Its constant Fourier coefficient is \(a_s=r_\sigma-s/\sqrt T\). At \(s=0\), take any exactly feasible opposite row \(v_0=e_0+q_0\) with mark one and normalized mass \(a_0=r_\sigma\). Set \(m_0=\tau_0=0\). No actual primal contact at offset zero is required.

For \(\xi\in D_\sigma\), define

\[
 \mathcal G_{s,d}(\xi)=
   \sum_{\substack{\eta\in D_\sigma\\
                     \xi/\eta\in D_{-\sigma}}}
      \widehat v_s(\xi/\eta)\Phi_d(\eta).
\]

In the counting convolution on \(Q\), the identity term of
\(\widehat v_s*\Phi_d\) is \(a_s\Phi_d(\xi)\). The term at \(\eta=1\) vanishes because \(v_s\) has the opposite sector. The remaining terms are exactly \(\mathcal G_{s,d}\). On the row group, multiply the displayed expression for \(v_s\) by \(u_d\) and transform. This gives the exact pointwise equality

\[
 \mathcal G_{s,d}(\xi)
  =(1+\tau_s)x_d-a_s\Phi_d(\xi)+e_{s,d}(\xi),\qquad
 e_{s,d}=\sqrt n\,\widehat{q_su_d}
              -m_s\sqrt n\,\widehat{u_su_d}.                \tag{1}
\]

The second term in \(e_{s,d}\) is defined as zero at \(s=0\). By the [actual cross-offset identity](signed-defect-contact-transport.md#an-identity-between-two-actual-minimizing-rows),

\[
 0\le\langle q_s,u_d\rangle
    \le(1-m_s/m_d)(d-s)/\sqrt T
    \quad(0<s\le d).
\]

At \(s=0\), exact opposite pairing gives
\(\langle q_0,u_d\rangle=r_\sigma-x_d\le d/\sqrt T\). Thus for \(0<s\le d\),

\[
 \|e_{s,d}\|_\infty
 \le(1-m_s/m_d)(d-s)/\sqrt T +m_s\sqrt{M_sM_d}.
 \tag{2}
\]

At zero use the endpoint bound just given. The norm estimate uses the pointwise nonnegativity of the product rows and ordinary Cauchy–Schwarz. It holds for each permitted choice of the positive part of the minimizing row.

Suppose \(F(D)\le M\) on a prime subsequence. The [later-offset pairing](../../research/codex-static-contact-interaction-221.md#exact-slope-at-the-true-endpoint) gives \(E_s,E_d\gg_{D,d}\sqrt T/F(D)\) for \(0<s\le d\), and the marks stay bounded. Since \(F(t)=\sqrt n m_t^2 E_t\), the uniform bound in the scale of the later multiplier is

\[
 \sqrt n\,m_d\|e_{s,d}\|_\infty
  \ll_{D,d,M}\sqrt{F(d)F(D)}.
 \tag{3}
\]

For the first term use \(\sqrt n m_d/\sqrt T\ll_{D,d}\sqrt{F(d)F(D)}\). For the second, \(\sqrt n m_dm_s\sqrt{M_d M_s}=(1+o(1))\sqrt{F(d)F(s)}\). These also give (3) at \(s=0\). Consequently for every \(\xi\) with \(\sqrt n m_d|\Phi_d(\xi)|>\Lambda\),

\[
 \frac{\mathcal G_{s,d}(\xi)-(1+\tau_s)x_d}{\Phi_d(\xi)}
   =-a_s+O_{D,d,M}\bigl(\sqrt{F(d)F(D)}/\Lambda\bigr).
 \tag{4}
\]

The relative error tends to zero at the growing cutoff from the joint mask. If \(F(d)F(D)\to0\), the formula also gives a vanishing relative error for a fixed positive cutoff, or a decreasing cutoff satisfying \(\sqrt{F(d)F(D)}=o(\Lambda)\).

## A comparison supported on two small sets of modes

Let \(B\subset D_\sigma\) be an inversion-invariant set above the later threshold in (4) and let \(E_B=\sum_B|\Phi_d|^2\). For each fixed \(0<\epsilon<1\) we can choose an inversion-invariant comparison set \(U\), disjoint from \(B\), with \(|B|\le |U|\le |B|+1\) and

\[
 |\Phi_d(\xi)|\le\epsilon\Lambda/(\sqrt n m_d)
                     \qquad(\xi\in U).
\]

Indeed Parseval gives at most \((1+o(1))\sqrt n F(d)/(\epsilon^2\Lambda^2)\) modes of greater amplitude. In the growing-cutoff case this is \(o(n)\). A decreasing cutoff with \(\sqrt{F(d)F(D)}=o(\Lambda)\) also suffices because \(F(D)\ge F(d)>0\) and \(F(D)\gg_D 1/T\) from the endpoint trial. Then \(\sqrt n F(d)/\Lambda^2=o(\sqrt n/F(D))=o(n)\). There are order \(n\) points of the correct sign, and the comparison set can be chosen from the inverse pairs, rounding its size up if needed.

Take the real even coefficients

\[
 c=\mathbf1_B\Phi_d
       -\frac{\sum_B\Phi_d}{|U|}\mathbf1_U .
\]

They have sum zero. Their inverse transform \(w\) is centered, has mark zero, and is supported in Fourier space on at most \(2|B|+1\) modes. Fourier inversion and the high-amplitude bound give

\[
 |\langle u_d,w\rangle-E_B|\le\epsilon E_B,qquad
 \|w\|^2\le 2E_B,qquad
 \|w\|_\infty\le 2m_d E_B/\Lambda .
 \tag{5}
\]

For the first and third inequalities use \(\sum_B|\Phi_d|\le\sqrt n m_d E_B/\Lambda\). The middle one uses \(|U|\ge|B|\) and Cauchy–Schwarz on the sum over \(B\).

Multiply (1) by \(c\) and sum over \(B\cup U\). The constant term cancels, so

\[
 \sum_{\substack{\xi\in B\cup U,\ \eta\in D_\sigma\\
                     \xi/\eta\in D_{-\sigma}}}
  c(\xi)\Phi_d(\eta)\widehat v_s(\xi/\eta)
  =-a_s\langle u_d,w\rangle
     +O_{D,d,M}\bigl(E_B\sqrt{F(d)F(D)}/\Lambda\bigr).
 \tag{6}
\]

Thus when the error tends to zero relative to \(E_B\), this weighted ratio sum is negative of order \(E_B\) for every such comparison set, including at \(s=0\) with a nonnegative exact opposite row. The statement concerns a small receiver set and keeps the full actual donor. It applies to either sign of the later amplitudes and allows them all to be equal on \(B\).

For an endpoint-only form, choose one exact \(v_0\) and write \(\overline{\mathcal G}_{0,d;U}=|U|^{-1}\sum_{\xi\in U}\mathcal G_{0,d}(\xi)\). The left side in (6) is \(\sum_{\xi\in B}\Phi_d(\xi)(\mathcal G_{0,d}(\xi)-\overline{\mathcal G}_{0,d;U})\). Cauchy–Schwarz gives

\[
 \|\mathcal G_{0,d}-\overline{\mathcal G}_{0,d;U}\|_{\ell^2(B)}
    \gg E_B^{1/2}.
\]

Consequently a uniform little-oh bound in this endpoint-only test, on the actual high receiver masks with an admissible comparison set, would exclude those masks. The earlier optimizing trajectory can be omitted from this particular arithmetic estimate.

The [same-sign ratio test](signed-defect-mask-product-relations.md#an-additional-restriction-from-the-paley-ratio-signs) requires a large weighted norm over allowed ratios within a contributing mask. Equations (4)–(6) require opposite-sign transport into its high receiver modes from the full contact. A prime-uniform upper bound on these combined actual patterns and the first credited tail remain open.

## Finite replay

The [outward checker](../../research/paley-signed-defect-high-mode-ratios-check.py) uses both signs at \(p=997\) and the positive offsets \(1/16,1/2\). It checks the pointwise opposite-ratio sums in (1), the cross-contact mass allowance in (2), and the balanced weighted identity in (6). The secondary joint thresholds \((1/50,1/5)\) give receiver sets of sizes 54 and 38 and comparison sets of the same sizes. The weighted sums divided by \(E_B\) are enclosed near \(-0.8441640\) and \(-0.7932461\), and the maximum identity residual is below \(1.9\cdot10^{-8}\). The endpoint case above follows from the exact opposite pairing and the mathematical bounds.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-high-mode-ratios-check.py
~~~
