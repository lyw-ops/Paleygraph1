# An unmarked constant test on the actual positive complement

The marked return correction can be dropped from the R221 prefix criterion. On each interval of constant defect support, the minimum squared norm of a signed mass-one spectrum vanishing on the actual positive complement is comparable to the rooted inverse. Its inverse-sampling data come from the constant vector, and a difference of two normalized minimizing opposite rows supplies the spectral remainder bound. These deductions await independent review.

## Common zeros and the actual positive complement

Fix one sign and a positive-mean offset interval on which \(S=\operatorname{supp}b_d\) is constant. Use the [contact switch notation](signed-defect-contact-switch-law.md#evolution-on-a-fixed-support), including \(a=r-d/\sqrt T\), \(\tau=mx\), and the rooted data \(\mathcal R,B,\mathcal H\) on \(S\). In particular \(b_d\) is affine in \(d\) on this interval.

At each interior offset choose an opposite minimizer whose positive part \(q_d\) has maximal support. This support is the union of the positive supports of all minimizers at that offset, since a finite convex combination retains the common negative part. Call it \(C\), excluding the mark. It is constant on the open interval. Indeed, given two interior offsets \(d,e\), choose a third offset \(f\) in the interval so that \(d\) lies strictly between \(e\) and \(f\). Interpolating minimizing rows at \(e,f\) gives a minimizing row at \(d\), because the negative support is \(S\) and its values interpolate to the actual \(b_d\). Its positive support contains that at \(e\). Maximality and the reverse comparison give equality.

The unmarked zero set \(S^\sharp=G\setminus(C\cup\{0\})\) may contain indices with \(b_d=0\) throughout the interval. The preceding rooted decomposition applies on \(S^\sharp\), since \(y=mu=b+\tau e_0\) is supported on \(\{0\}\cup S^\sharp\) and the opposite positive part vanishes there. In particular \(aB^\sharp+\tau\mathcal R^\sharp=1\) and \(\sqrt T\,\tau'=B^\sharp/\mathcal R^\sharp\). The original support \(S\) gives the same identities with \(B,\mathcal R\). Combining them as \(1/\mathcal R^\sharp=\tau+a\sqrt T\,\tau'\) shows \(\mathcal R^\sharp=\mathcal R\). The marked equation then gives \(B^\sharp=B\), and \(m=\tau B-a\mathcal H\) gives \(\mathcal H^\sharp=\mathcal H\). Thus persistent common zeros do not change the rooted data used below.

## Minimum signed mass on the zero set

Let \(W=\{w\in U_\sigma:w|_C=0\}\), and define the signed mass-one minimum

\[
 \mathscr E_C=\min_{\substack{w\in W\\ \langle j,w\rangle=1}}\|w\|^2 .
\]

The space \(W\) is the orthogonal sum of its rootless part and the line of the minimum-norm rooted extension \(z_\sharp\) with mark one. The squared norm of the projection of \(j\) onto the first part is \(\mathcal H\), and its squared projection onto the rooted line is \(B^2/(1+\mathcal R)\). Hence

\[
 \boxed{\qquad
 \mathscr E_C^{-1}
     =\|P_Wj\|^2=\mathcal H+\frac{B^2}{1+\mathcal R}.
 \qquad}                                                           \tag{1}
\]

For \(g=x-a=mE\), the exact denominator in this formula satisfies

\[
 a^2[B^2+(1+\mathcal R)\mathcal H]
    =1+mg-m\mathcal R(x+a+mx^2).
                                                                         \tag{2}
\]

This follows on substituting \(aB=1-mx\mathcal R\) and \(a^2\mathcal H=m^2(E-x^2\mathcal R)\). Since \(\mathcal R\le E/x^2\), \(m\mathcal R\ll g\) and \(m\ll g\) by the bulk mass bound \(E\gg1\). At bounded offsets \(a,x\asymp1\) and \(g\le d/\sqrt T\). Equation (2) therefore gives

\[
 \mathscr E_C
     =a^2(1+\mathcal R)\bigl(1+O(d/\sqrt T)\bigr).                    \tag{3}
\]

This relative comparison holds also in the vanishing-defect branch. Also \(\mathcal R\ge (P_{-\sigma})_{00}\gg1\), since the bulk of a rooted extension must cancel \(P_{-\sigma}e_0\). Thus the [shrinking-prefix criterion](signed-defect-rooted-prefix-average.md#a-criterion-on-shrinking-prefixes) is equivalent to divergence of

\[
 \frac{\sqrt T}{d_p}\int_0^{d_p}\mathscr E_{C_s}^{-1}\,ds
\]

on both signs for some common \(d_p\to0\). The maximum positive support may be selected independently on each open support interval. Boundaries are finite at each field order and do not affect the integral. This formulation uses no marked sampling direction.

## Two offsets give a constant-data spectral estimate

Choose \(d<e\) inside the same stable support interval, with maximal positive complements \(C\). Put

\[
 Q_t=\frac{q_t}{1+\tau_t},\qquad c_t=\frac{m_t}{1+\tau_t}
 \quad (t=d,e),\qquad p_\sigma=P_\sigma e_0 .
\]

Let \(h_C\in V_\sigma\) be the minimum-norm solution of \(h_C|_C=-j|_C\). It exists because \(u_t-j\) has those samples, and \(\|h_C\|^2=\mathscr E_C-1\). Let \(V_0=\{u\in V_\sigma:u|_C=0\}\) and let \(\Pi\) project from \(V_\sigma\) onto \(V_0^\perp\). Then \(\Pi(u_t-j)=h_C\). The exact affine sector gives \(P_\sigma Q_t=c_t(u_t-j)-p_\sigma\). Its left side is orthogonal to \(V_0\), so

\[
 P_\sigma Q_t=c_t h_C-\Pi p_\sigma,\qquad
 P_\sigma(Q_e-Q_d)=(c_e-c_d)h_C .                                   \tag{4}
\]

The coefficient is strictly positive and explicit. Substituting the fixed-support derivatives of \(\tau\) and \(m\) into the quotient derivative gives

\[
 c'_t=\frac{B^2+(1+\mathcal R)\mathcal H}
              {\sqrt T\,\mathcal R(1+\tau_t)^2},\qquad
 c_e-c_d=\frac{(e-d)[B^2+(1+\mathcal R)\mathcal H]}
                {\sqrt T\,\mathcal R(1+\tau_d)(1+\tau_e)} .          \tag{5}
\]

Pairing (4) with \(h_C\), whose samples are \(-j\), also gives the local mass change
\[
 (c_e-c_d)(\mathscr E_C-1)=\langle j,Q_d-Q_e\rangle .
\]

Take any positive weights \(w\) on \(C\) and zero off \(C\). Let \(A=n^{1/4}\operatorname{diag}(\sqrt w)|_{V_\sigma}\), \(M_0=AA^*\), \(z_0=-n^{1/4}\sqrt w\,j\), and \(Y=n^{-1/4}(Q_e-Q_d)/\sqrt w\) on \(C\), extended by zero. Then (4) gives

\[
 A h_C=z_0,\qquad A^*Y=(c_e-c_d)h_C,\qquad
 M_0Y=(c_e-c_d)z_0 .                                                \tag{6}
\]

Consequently the positive-floor scalar \(R_{C,s}=\langle z_0,(M_0+sI)^{-1}z_0\rangle\) satisfies

\[
 0\le\mathscr E_C-1-R_{C,s}
          \le\frac{s\|Y\|^2}{(c_e-c_d)^2}.
                                                                         \tag{7}
\]

For \(w=Q_d+Q_e\), pointwise \( |Y|\le |z_0|\) and their squared norms are \(O(1)\) at bounded offsets. Uniform weights on \(C\) instead give \(\|M_0\|\le1\) and \(\|Y\|^2=\|Q_e-Q_d\|^2\). The explicit factor in (7) retains the actual separation and actual variation of the two rows.

## One-vector Paley return formula

For a bound \(b\ge\sqrt n\|w\|_\infty\), use the [two-copy sampling construction](signed-defect-fejer-returns.md#alternating-reflections-and-the-two-return-vectors) with \(\mathcal P=P_\sigma\oplus0\), and write \(U_0=(2\mathcal C-I)((J-\sigma K)\oplus I)\). Since \((J-\sigma K)j=j\), the lifted data satisfy \(\tilde z_0=-\sqrt b\,(I+U_0)\tilde j/2\) for \(\tilde j=(j,0)\). The unmarked version of the geometric-return calculation gives, at \(s=b(1-\rho)^2/(4\rho)\),

\[
 R_{C,s}=\frac{2}{1-\rho}
       \left[(1+\rho)\langle\tilde j,(I-\rho U_0)^{-1}\tilde j\rangle-1\right].
                                                                         \tag{8}
\]

Thus only returns of the constant direction under the base Paley step are needed. In the uniform sampling version, the base step is exactly \((2\mathbf1_C-I)(J-\sigma K)\) with the first factor understood as a diagonal reflection. Equations (7) and (8) give the test wholly within one stable interval. Applying it to shrinking prefixes still requires a prime estimate across the visited supports and control of the moving floor when those intervals shrink.

## A derivative test across support changes

Write \(\Phi_t=P_\sigma Q_t=c_t(u_t-j)-p_\sigma\). This is independent of the choice of minimizing opposite row. Both \(c_t\) and \(\Phi_t\) are continuous across support changes by continuity of \(m_t,u_t,\tau_t\). On an open stable interval, (4) gives \(\Phi'_t=c'_t h_C\), hence

\[
 (c'_t)^2+\|\Phi'_t\|^2
    =(c'_t)^2\mathscr E_C
    =\frac{(1+\mathcal R)^2}
           {T\mathcal R^2(1+\tau_t)^4\,\mathscr E_C}.                 \tag{9}
\]

Since \(\mathcal R\gg1\) and \(\tau_t=o(1)\) at bounded offsets, the bilateral prefix criterion is equivalently divergence of

\[
 \frac{T^{3/2}}{d_p}\int_0^{d_p}
       \left((c'_t)^2+\|\Phi'_t\|^2\right)\,dt
\]

on both signs for some common \(d_p\to0\). The integral does not need a minimum length for an individual stable interval. In a differentiable local selection of the normalized positive row \(Q_t\), its signed Paley form is
\(\|\Phi'_t\|^2=(\|Q'_t\|^2-\langle j,Q'_t\rangle^2+\sigma\langle KQ'_t,Q'_t\rangle)/2\). Such a selection exists locally by interpolating minimizing rows on the stable interval and dividing by \(1+\tau_t\). An all-prime lower estimate of the integrated derivative at the specified scale is still needed.

## Finite replay

The [checker](../../research/paley-signed-defect-unmarked-returns-check.py) uses the outward support certificates at \(p=997\) on the plus interval \([0.850,0.860]\) and the minus interval \([0.950,0.960]\). The strict endpoint sign tests and the common support certify stability throughout each interval by interpolation. The outward bounds put the signed affine energies near \(3.01947845\) and \(2.84734046\), respectively. The checker compares (1) with a sampled unmarked eigensolve, checks the normalized opposite-row difference in (6) and evaluates the one-vector return at \(\rho=3/4\). The maximum arithmetic differences in the eigensolve and return replay are below \(5\cdot10^{-15}\) at the chosen midpoints. Those differences are floating-point diagnostics. The input endpoint and affine energy enclosures are wider.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-unmarked-returns-check.py
~~~

The all-prime constant return estimate and the first credited delayed tail remain open.
