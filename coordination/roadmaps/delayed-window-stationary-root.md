# Centered root resolvent at the damped zero-floor sign partition

The sign partition of the damped zero-floor fixed point gives an exact static root equation. The comparison with the original window uses nonexpansiveness and the zero-to-positive-floor bound. It has no time-dependent freezing defect. Centering the resulting root resolvent is essential: the uncentered squared root response is at least order \(T\) on both sign supports. The deductions await independent review.

## Selecting the sign diagonal

Use \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ a=\lfloor\sqrt T\rfloor,\ b=4T\), the original positive bulk floor \(1/(Tn)\), and \(K^2=H=I-J\). Write \(j=\mathbf1/\sqrt n\), \(J=jj^{\mathsf T}\), \(q=He_0\), \(\rho=b/(b+1)\), \(\alpha=2-\rho\), and \(h=\alpha-\rho=2/(b+1)\). Let \(w\) be the [damped zero-floor fixed point](delayed-window-damped-energy.md#comparison-at-the-prescribed-horizon), so

\[
\alpha w=\rho K\Phi(w),\qquad
\Phi(w)_i=|w_i|\ (i\ne0),\qquad \Phi(w)_0=\sqrt{w_0^2+4}.
\]

For either \(s\in\{1,-1\}\), let \(D_s\) be diagonal with entry \(\operatorname{sgn}(w_i)\) at \(i\ne0\) and \(s\) at the root. At a zero bulk entry either sign works. For the even representation choose the signs at a zero orbit identically. Set \(c_s=\rho(\Phi(w)_0-s w_0)\). On the centered space the self-adjoint operator \(A_s=\alpha K-\rho HD_sH\) satisfies

\[
A_s w=c_s q,\qquad \|A_s v\|\ge h\|v\|\quad(Hv=v).
\tag{1}
\]

Indeed \(\alpha K w=\rho H\Phi(w)\), and \(\Phi(w)-D_s w\) is zero at every bulk site. This is an exact substitution at the fixed point. For the root factor, put \(m=\langle j,\Phi(w)\rangle\). The energy identity is \(1-m^2/4=(1-\rho)\|w\|^2/\rho^2\), so \(0<m\le2\). The Paley entry bound and \(\alpha w=\rho K\Phi(w)\) then give \(|w_0|=O(1)\) and hence \(c_s\asymp1\) for both signs. By the original window comparison, \(\|A_s^{-1}q\|^2=o(\sqrt T)\) is equivalent to the whole-window energy criterion and suffices for \(\|B_\eta\|^2=o(\sqrt T)\) at each fixed \(\eta>0\). The damping and the time window are those of the existing energy comparison.

## The exact constant-direction correction

Extend \(K\) to the full space by \(\widetilde K_s=K+sJ\), and put \(L_s=\alpha\widetilde K_s-\rho D_s\). Both \(\widetilde K_s\) and \(D_s\) are orthogonal symmetric involutions. Thus \(L_s\) is self-adjoint, \(\|L_s v\|\ge h\|v\|\), and

\[
L_s^2=h^2 I+\alpha\rho(\widetilde K_s-D_s)^2 .
\tag{2}
\]

The square commutes with \(D_s\). Define three scalar entries of \(R_s=L_s^{-2}\) by

\[
r_s=\langle e_0,R_s e_0\rangle,\qquad
J_s=\langle j,R_s j\rangle,\qquad B_s=\langle j,R_s e_0\rangle .
\]

Let \(g_s=s\langle j,L_s^{-1}j\rangle\). To compute it, let \(U=\widetilde K_s D_s\) and \(N=(\alpha I-\rho U)^{-1}\). The identity \(\alpha(N+N^{\mathsf T})=I+(\alpha^2-\rho^2)N^{\mathsf T}N\) follows by expanding \(N^{-{\mathsf T}}N^{-1}\) and using \(U^{\mathsf T}U=I\). Also \(L_s^{-1}=N\widetilde K_s\) and \(\widetilde K_s j=sj\); hence

\[
g_s=\frac{1+2hJ_s}{2\alpha}>0 .
\]

Since \(D_s R_s e_0=s R_s e_0\) and \(L_s j=\alpha s j-\rho D_s j\), we also have \(\langle j,L_s^{-1}e_0\rangle=s h B_s\). Thus the centered solution of \(H L_s H u=q\) is \(L_s^{-1}(e_0-\eta_s j)\) with \(\eta_s=h B_s/g_s\). Its squared norm has the positive decomposition

\[
\boxed{\qquad
\frac{\|w\|^2}{c_s^2}
=\left(r_s-\frac{B_s^2}{J_s}\right)
+\left(\frac{1-h^2J_s}{1+2hJ_s}\right)^2\frac{B_s^2}{J_s}.
\qquad}
\tag{3}
\]

In fact expand \(r_s-2\eta_s B_s+\eta_s^2 J_s\) by completing the square in the \(R_s\)-inner product. The first term is the minimum over real \(c\) of \(\|L_s^{-1}(e_0-c j)\|^2\). The second is the price of using the coefficient which makes the solution centered, instead of the coefficient which minimizes its Euclidean norm. Also \(L_s w=c_s e_0-\rho m j\), so \(\eta_s=\rho m/c_s=O(1)\). The second term in (3) can therefore be written as

\[
\frac{\eta_s^2(1-h^2J_s)^2}{4\alpha^2 h^2 J_s}\ll\frac1{h^2 J_s}.
\tag{4}
\]

An equivalent pair of static estimates for the whole-window energy criterion on one sign is
\(r_s-B_s^2/J_s=o(\sqrt T)\) and \(J_s/T^{3/2}\to\infty\) uniformly through the primes. Sufficiency follows from (3)–(4). For necessity, if \(\|w\|^2=o(\sqrt T)\), the energy identity gives \(m\to2\) and hence \(\eta_s\asymp1\). If \(h^2J_s\ge1/2\), the needed growth of \(J_s\) follows immediately. If \(h^2J_s<1/2\), the explicit nonnegative term in (4) is bounded below by a constant times \(1/(h^2J_s)\), giving the same conclusion.

## Positive compressions and the uncentered obstruction

Let \(Q_s\) be the coordinate projection onto \(S_s=\{0\}\cup\{i\ne0:(D_s)_{ii}=s\}\), and \(Q_s^\perp=I-Q_s\). With \(P_\sigma=(H+\sigma K)/2\), the two blocks of \(R_s\) are

\[
\begin{aligned}
R_s|_{\operatorname{ran}Q_s}
&=(h^2 I_{S_s}+4\alpha\rho\,Q_s P_{-s}Q_s)^{-1},\\
R_s|_{\operatorname{ran}Q_s^\perp}
&=(h^2 I_{S_s^c}+4\alpha\rho\,Q_s^\perp(P_s+J)Q_s^\perp)^{-1}.
\end{aligned}
\tag{5}
\]

These formulas come from (2) and \((I-s\widetilde K_s)/2=P_{-s}\). In particular \(B_s\) uses the root support block, whereas \(J_s\) includes both. The Gram determinant in (3) permits cancellation of the response in a direction carried by the constant vector.

In fact the whole energy criterion can be put on the root support alone. Write \(j_I=Q_s j\), \(j_C=Q_s^\perp j\), and \(J_I=\langle j_I,R_s j_I\rangle,\ J_C=\langle j_C,R_s j_C\rangle\). Since \(g_s=s\langle L_s j,R_s j\rangle=h J_s+2\rho J_C\), comparing with the earlier value of \(g_s\) gives

\[
J_C=\frac{1-h^2J_s}{4\alpha\rho},\qquad
J_s=\alpha\rho J_I+\frac14,\qquad
\eta_s=\frac{hB_s}{1/2+h\rho J_I}.
\]

The cross-support terms vanish in the \(R_s\)-inner product, so, with \(F_s=h^2 I_{S_s}+4\alpha\rho Q_s P_{-s}Q_s\),

\[
\frac{\|w\|^2}{c_s^2}
=\langle e_0-\eta_s j_I,F_s^{-1}(e_0-\eta_s j_I)\rangle+\eta_s^2 J_C .
\tag{5a}
\]

Here \(0\le J_C\le1/(4\alpha\rho)\), and the last term is \(O(1)\). Thus one positive compression and the corrected probe \(f_s=e_0-\eta_s j_I\) suffice. A form that makes the required arithmetic explicit is

\[
\langle f_s,F_s^{-1}f_s\rangle
=\min_{\substack{y\in\mathbb R^n\\P_{-s}y=y}}
  \left[
       \|y\|^2+h^{-2}\|f_s-2\sqrt{\alpha\rho}\,Q_s y\|^2
  \right].
\tag{5b}
\]

This is the least squared norm of a vector \((u,y)\) mapped to \(f_s\) by \((u,y)\mapsto h u+2\sqrt{\alpha\rho}\,Q_s y\). In particular, a trial in the opposite Paley sector of norm \(o(T^{1/4})\) whose restriction fits this probe up to \(o(T^{-3/4})\) in counting norm would suffice. The fitted probe uses the actual stationary mass and root factor.

The uncentered root diagonal is too large to use on its own. Since \(R_s e_0\) is supported on \(S_s\), (5) gives

\[
s\langle e_0,L_s^{-1}e_0\rangle
=\frac h\rho r_s-\frac1{2\rho}.
\]

To check this, multiply \(R_s|_{S_s}\) by \(s Q_s L_s Q_s=h I_{S_s}-2\alpha Q_s P_{-s}Q_s\), using \(h+h^2/(2\rho)=h/\rho\). The root of the centered solution in (3) then gives

\[
\frac h\rho r_s
=\frac{\Phi(w)_0+s w_0}{2\rho(\Phi(w)_0-s w_0)}
+\frac{h^2B_s^2}{g_s}.
\tag{6}
\]

The first term is bounded below by a positive constant and the second is nonnegative. Hence \(r_s\gg T\) for each sign at all orders with the Paley entry bound. Dropping the constant correction from the upper test would therefore fail even through the prime orders. This obstruction concerns the uncentered replacement of (3). The prime-uniform estimate for (3) remains open.

## Finite replay

The [checker](../../research/paley-delayed-stationary-root-check.py) encloses the stationary state and its bulk signs using the contraction residual. It then encloses the two inverse vectors \(L_s^{-1}e_0,L_s^{-1}j\) by checking spatial residuals in Arb and using the singular value lower bound \(h\). Its scalar bounds use these vector enclosures on the exact stationary sign partition.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-stationary-root-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-stationary-root-check.py \
  --primes 100049 --square-roots 313
```

Both root signs were checked on eight primes through \(100049\) and four square controls. Every bulk sign was certified. Selected plus-side outward bounds are:

| Field order | Lower bound for \(r_+\) | Upper bound for the centered square in (3) | Upper bound for the outside term in (5a) |
| ---: | ---: | ---: | ---: |
| 997 | 77.763279099 | 1.209920614 | 0.158394553 |
| 22769 | 569.204116869 | 1.385365479 | 0.176037570 |
| 100049 | 1464.744552042 | 1.377935394 | 0.178411535 |
| \(313^2\) | 1439.123379203 | 4.397475176 | 0.178412799 |

These are enclosures for the exact finite fixed points and inverse vectors. They show the scale of the constant-direction correction. The remaining uniform problem is the opposite-sector approximation in (5b), or the equivalent joint estimates in (3).
