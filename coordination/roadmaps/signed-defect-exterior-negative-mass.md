# Weighted negative mass of the exterior Fourier component

The [internal and external ratio split](signed-defect-internal-external-ratios.md) identifies when the exterior modes must cancel the internal diagonal. The centered external sum can be bounded through the negative part of the exterior projection on the actual positive complement. If the external cancellation is critical, this negative sample exceeds the original root gap by a growing factor. The deductions await independent review.

## An upper bound for the centered external sum

Use the joint contact notation for \(F(D)\le M\) and fixed \(0<d<D\). Let \(B\subset D_\sigma\) be an even high receiver mask with \(|\sqrt n m_d\Phi_d|>\Lambda\ge1\). Put \(w=P_Bu_d\), \(y=u_d-w\), \(E_B=\|w\|^2\), \(g_d=m_dE_d\), and \(\epsilon=\sqrt{F(d)F(D)}/\Lambda\). For an earlier positive complement \(q_s\), including any exact opposite endpoint at \(s=0\), write

\[
 Q_s^- =\langle q_s,y_-\rangle,\qquad
 Q_s^+=\langle q_s,y_+\rangle,qquad
 L_s=\sqrt n\langle q_s,w^2\rangle .
\]

The opposite affine relation and \(w\in V_\sigma\) give

\[
 \langle q_s,w\rangle=m_s\langle u_s,w\rangle-(1+\tau_s)w(0).
 \tag{1}
\]

At \(s=0\) the first term is zero. Since \(\|w\|_\infty\le m_dE_B/\Lambda\), \(E_B\le E_d+O(1)\), and \(m_s\|u_s\|\|w\|\ll g_d\), (1) and the cross-contact bound give

\[
 |Q_s^+-Q_s^-|=|\langle q_s,y\rangle|\ll T^{-1/2},
 \qquad
 \sqrt n|\langle q_s,u_dw\rangle|\ll\epsilon E_B .       \tag{2}
\]

The constants are uniform in \(0\le s\le d\). For the bound involving \(m_s\), use \(\sqrt{F(s)/F(d)}\le1\), \(E_s\gg\sqrt T\), and \(g_d\le d/\sqrt T\). The second estimate uses \(\langle q_s,u_d\rangle\le d/\sqrt T\).

Since \(w^2=u_dw-wy\), positivity of \(q_s\) now gives

\[
 L_s
 \le \sqrt n\|w\|_\infty(Q_s^++Q_s^-)+O(\epsilon E_B)
 \le 2\frac{m_d\sqrt n E_B}{\Lambda}Q_s^-+O(\epsilon E_B).
                                                               \tag{3}
\]

In the last step use \(\sqrt n m_d/\sqrt T\ll\sqrt{F(d)F(D)}\). Let \(C_s=O_s(B)-(1+\tau_s)x_dS_B\) denote the centered external ratio sum of the previous note. There \(C_s=-L_s+O(\epsilon E_B)\), so

\[
 \frac{|C_s|}{E_B}
   \le 2\frac{m_d\sqrt n}{\Lambda}Q_s^-+O(\epsilon).
                                                               \tag{4}
\]

In particular if \(Q_s^-=O(g_d)\), then \(C_s=o(E_B)\) at the growing cutoff. The leading factor in (4) applied to \(g_d\) is \(F(d)/\Lambda\). This criterion uses the actual exterior projection and complement weights.

Together with the internal split, such an upper bound forces \(I_s(B)=-a_sE_B+o(E_B)\). Thus it excludes a high mask with \(I_s(B)=o(E_B)\), or one whose internal ratio sum is nonnegative. The latter condition holds, for example, when the later Fourier coefficients on the mask have one sign and the opposite coefficients on all its internal opposite-sign ratios are nonnegative.

## Consequences of critical external cancellation

Suppose \(\epsilon\to0\) and \(C_s\le-cE_B\) for a fixed \(c>0\), as required when the internal ratio sum is \(o(E_B)\). Equations (2)–(4) give

\[
 Q_s^-,\ Q_s^+\gg \frac{\Lambda}{m_d\sqrt n}
                     =\frac{\Lambda}{F(d)}g_d .           \tag{5}
\]

The signed mean in (2) is negligible at this scale. The negative part obeys \(y_-=(w-u_d)_+\le w_+\), so (5) implies

\[
 \sum_{\{y<0\}}q_s
     \gg\frac{\Lambda^2 E_d}{F(d)E_B},\qquad
 \sqrt n\|y_-\|_2^2
     \gg\frac{\Lambda^2 E_d}{F(d)\|q_s\|_2^2}.           \tag{6}
\]

The first estimate divides by the pointwise height cap. The second uses Cauchy–Schwarz on \(Q_s^-\). The same lower bound for the positive sampling mass is already accounted for by \(w_-\) up to \(O(T^{-1/2})\), because \(w_-\le y_+\le u_d+w_-\). At an exact endpoint \(0\le q_0\le1\) by translation and maximality of the mark. The first bound in (6) is then also a lower bound on the number of negatively sampled sites.

## A restriction on repairs using only nonnegative additions

Take an exact opposite endpoint and assume critical external cancellation at \(s=0\). If a mass-normalized nonnegative same-sector row \(h\) has mark \(h(0)\ge r-C/\sqrt T\) for a fixed constant \(C\), then \(\langle q_0,h\rangle\le C/\sqrt T\) by exact opposite pairing. The change \(\Delta=h-y\) satisfies \(\Delta_+\ge y_-\) and \(\Delta_-\ge y_+-h\), so both \(\langle q_0,\Delta_+\rangle\) and \(\langle q_0,\Delta_-\rangle\) are at least a constant times \(\Lambda/(m_d\sqrt n)\). Here use the separation of scales in (5).

More generally, suppose one adds a nonnegative row \(z\) and \(y+z\) is nonnegative and in the same sector. Its mass in the \(j\)-coordinate is \(1+\delta\), where \(\delta=\langle j,z\rangle\). Pointwise \(y+z\ge y_+\). For the normalized mark \(h_0'=(y(0)+z(0))/(1+\delta)\), exact opposite pairing gives

\[
 r-h_0'
   =\frac{\langle q_0,y+z\rangle}{1+\delta}
   \gg\frac{\Lambda}{m_d\sqrt n(1+\delta)}.
\]

Thus a root shortfall of order at most \(T^{-1/2}\) requires \(1+\delta\gg\Lambda/\sqrt{F(d)F(D)}\). For the possibly smaller shortfall \(O(g_d)\), the bound strengthens to \(1+\delta\gg\Lambda/F(d)\). A bounded added mass cannot repair this exterior projection to either precision in the external cancellation case.

The prime estimate still needed for (4) is a bound on the negative part of the actual exterior component sampled by the actual complement, or an exclusion of the external cancellation by another method. The original first credited tail remains open.

## Finite replay

The [outward checker](../../research/paley-signed-defect-exterior-negative-check.py) uses both exact endpoints at \(p=997\), offsets \(1/16,1/2\), and secondary joint thresholds \((1/50,1/5)\). The endpoint negative samples divided by \(g_d\) are approximately \(0.71478\) and \(0.74468\) on the selected 54- and 38-mode masks. The positive samples, signed mean, and exterior upper bound are checked at both the endpoint and the positive offset. A common positive constant repairs the finite signed projection before normalization and checks the one-sided root-loss inequality. The exact identity residuals are enclosed below \(4.1\cdot10^{-49}\).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-exterior-negative-check.py
~~~
