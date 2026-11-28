# Cross-block contact on the credited delayed window

This draft uses the original positive-floor orbit and the original delayed window. It bounds the variation in the averaged marked activations and removes the mark and average mass from a mixed block contrast at the scale of the first credited tail. The deductions await independent review.

## The mixed contact identity

Keep \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and \(\tau=1/T\). Use the counting norm and the [original activations](delayed-window-masked-covariance.md). Set \(M=1+\max_{t\le b}\|z_t\|^2\), \(j=\mathbf1/\sqrt n\), and \(P_\pm=(I-jj^\mathsf{T}\pm K)/2\).

For any nonempty interval \(I=[r,s)\subseteq[a,b)\), write \(L_I=s-r\), \(U_I=\overline A_{+,I}\), \(V_I=\overline A_{-,I}\), \(Z_I=\bar z_I\), and \(D_I=(z_s-z_r)/L_I\). Write \(g_I=\langle j,U_I\rangle=\langle j,V_I\rangle\), \(r_I=U_I(0)\), and \(s_I=V_I(0)\). The projection identities for the update give

\[
P_+U_I=P_+(Z_I+D_I),\qquad P_-U_I=-P_-D_I,\qquad
P_+V_I=P_+D_I,\qquad P_-V_I=-P_-(Z_I+D_I).
\]

For \(O_{IJ}=\sum_{i\ne0}U_I(i)V_J(i)\), the resulting exact formula is

\[
O_{IJ}=g_Ig_J-r_Is_J+
\langle P_+Z_I,P_+D_J\rangle+\langle P_-D_I,P_-Z_J\rangle
+\langle D_I,D_J\rangle .
\tag{1}
\]

The energy increment bounds \(g_I^2\le1+\tau+M/(2L_I)\) by Jensen. Using \(\|Z_I\|\le\sqrt M\) and \(\|D_I\|\le2\sqrt M/L_I\), the nonnegativity of \(O_{IJ}\) and (1) give

\[
r_Is_J\le 1+\epsilon_{IJ},\qquad
\epsilon_{IJ}=\tau+\frac{9M}{4}(L_I^{-1}+L_J^{-1})+\frac{4M}{L_IL_J}.
\tag{2}
\]

Here \(g_Ig_J\le(g_I^2+g_J^2)/2\). At the root \(A_{+,t}(0)A_{-,t}(0)=1\), so Cauchy–Schwarz gives \(r_Is_I\ge1\). Applying (2) in both orders shows

\[
(1+\epsilon_{IJ})^{-1}\le r_I/r_J,\ s_I/s_J\le1+\epsilon_{IJ},
\qquad |g_I-1|\le\epsilon_{II}.
\tag{3}
\]

The last inequality uses \(g_I\ge0\) and (1) with \(I=J\) for the lower bound on \(g_I^2\). Both roots for \(I_*=[a,b)\) are bounded above and below by absolute constants. Indeed the entry bound for \(K\) and the root update give \(\sum_{t<b}|z_t(0)|\le 2\sqrt{p/n}\sum_{t<b}g_t=O(b)\) by the energy increment from zero. The upper bound follows since \(A_{\pm,t}(0)\le1+|z_t(0)|\) and \(d\asymp b\), and the lower bound follows from the root product. Thus all macroscopic block roots differ from the corresponding full-window roots by \(O(T^{-1/2})\) when \(M=O(\sqrt T)\). Equation (3) also gives an absolute bound \(O(M+L_I\tau)\) for the discrepancy of each unnormalized root sum from \(L_I\) times its full-window mean.

## A signed block test for the overlap

For any four intervals \(I,J,X,Y\) of length at least \(L\), subtract rows and columns in (1). Set \(Z_{IJ}=Z_I-Z_J\) and \(D_{IJ}=D_I-D_J\). Then

\[
\begin{aligned}
O_{IX}-O_{IY}-O_{JX}+O_{JY}
={}&\langle P_+Z_{IJ},P_+D_{XY}\rangle+\langle P_-D_{IJ},P_-Z_{XY}\rangle
+O\big((\tau+M/L)^2\big).
\end{aligned}
\tag{4}
\]

The remainder is exactly \(\langle D_{IJ},D_{XY}\rangle+(g_I-g_J)(g_X-g_Y)-(r_I-r_J)(s_X-s_Y)\). The root product term is bounded using (3) against \(I_*\), and the displacement product is \(O(M/L^2)\). For macroscopic intervals in the critical regime, the remainder is \(O(T^{-1})\), below the overlap scale \(T^{-1/2}\).

Partition the full window into intervals with lengths in \([L,2L]\) and set \(\lambda_I=L_I/d\). Use \(Z=Z_{I_*}\), \(D=D_{I_*}\) and the signed contrast

\[
\mathcal L=-\sum_I\lambda_I\langle Z_I-Z,D_I-D\rangle .
\]

Apply the exact version of (4) to the two differences from \(I_*\) with the same \(I\) on each side, and average. The signed sector terms combine because \(P_++P_-\) acts as the identity on the states and displacements. Write \(r_*=r_{I_*}\), \(s_*=s_{I_*}\) and use \(\operatorname{Var}_\lambda\) for the mean square of deviations from the weighted mean. Bilinearity and \(\sum_I\lambda_I U_I=U_{I_*}\), \(\sum_I\lambda_I V_I=V_{I_*}\) give the exact collective identity

\[
O_{I_*I_*}+(r_*s_*-1)+\operatorname{Var}_\lambda(g_I)+\operatorname{Var}_\lambda(D_I)
=\mathcal L+\sum_I\lambda_I(\langle U_I,V_I\rangle-1).
\tag{5}
\]

The root covariance has been included in the diagonal term on the right. The root excess and both variances on the left are nonnegative, so this step needs no estimate of the block root spread. The full diagonal term has an exact short-lag budget. Put \(\tau_{\rm bulk}=\tau(1-1/n)\). For \(h>0\), the nonnegative loss in the same-floor form of [the lag budget](delayed-window-zero-floor-transport.md#1-charging-the-actual-positive-occupation-to-the-zero-floor-orbit) is

\[
Q_{t,h}=2\sum_i[A_{+,t}(i)A_{-,t+h}(i)+A_{+,t+h}(i)A_{-,t}(i)-2w_i],
\qquad \sum_{t=0}^{b-1-h} Q_{t,h}\le\|z_h\|^2 .
\]

Each summand is nonnegative. In \(\lambda_I\langle U_I,V_I\rangle\), an unordered distinct pair of times from \(I\) has coefficient \(1/(dL_I)\) for the sum of its two mixed occupations. Above twice the same-time pairing \(1+\tau_{\rm bulk}\), its contribution is at most \(Q_{t,h}/(2dL)\). Equal-time pairs contribute only the same-time pairing. Summing over the intervals yields

\[
0\le\sum_I\lambda_I(\langle U_I,V_I\rangle-1)-\tau_{\rm bulk}
\le\frac1{2dL}\sum_{h=1}^{\min(2L-1,d-1)}\|z_h\|^2 .
\tag{6}
\]

In particular (5)–(6) give a common upper bound for every weighted bulk overlap in the [original covariance balance](delayed-window-zero-floor-curvature.md#transport-to-zero-floor-with-the-actual-credit), including the actual receiver weight \(m_\eta\):

\[
0\le\sum_{i\ne0}m_\eta(i)U_{I_*}(i)V_{I_*}(i)
\le\mathcal L+\tau_{\rm bulk}+\frac{1}{2dL}\sum_{h=1}^{\min(2L-1,d-1)}\|z_h\|^2.
\tag{7}
\]

For example, take \(L=\lfloor a/2\rfloor\) for large \(T\) and group a final short interval with the preceding one. Then the early-energy premise \(\max_{h\le a}\|z_h\|^2=o(\sqrt T)\), which also removes the kinetic charge, makes the entire short-lag error in (7) \(o(T^{-1/2})\). Under that premise any critical masked overlap forces the quantifiable sign \(\mathcal L\gg T^{-1/2}\) along the offending subsequence. The reverse implication uses the bulk in (5), so this collective sign can include overlap outside the receiver, root excess or block variances. The early-energy premise, the local curvature and the excess negative occupation remain open.

## Finite replay

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-block-contact-check.py \
  --primes 5 997 12553 22769 100049 1000033 --square-roots 31 151 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-block-contact-check.py \
  --early-blocks --primes 997 12553 22769 --square-roots 31 151
```

The [checker](../../research/paley-delayed-block-contact-check.py) used \(\eta=0.005\), six primes and both orientations of three square orders. The second run used blocks of length near \(a/2\) for three primes and both orientations of two of the squares. Both runs checked (2)–(3) and the combined upper bound on the genuine receiver. The largest absolute identity residual across (1), (4) and (5) in the two runs was below \(4.4\cdot10^{-15}\). In the macroscopic partition at \(p=1000033\), the scaled signed contrast was \(\sqrt T\mathcal L=5.38\cdot10^{-4}\) and the scaled overlap on the actual receiver was \(2.29\cdot10^{-6}\). These are floating-point checks at finite orders.
