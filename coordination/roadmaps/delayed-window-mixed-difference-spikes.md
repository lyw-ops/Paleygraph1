# Removing exceptional shifts from the credited mixed difference profile

The original mixed difference law tests an alignment with one centered Jacobi column. This draft varies that test over a weighted combination of columns selected from the same difference profile. It gives a necessary lower moment on the remaining shifts, even when exceptional shifts carry large variance. The deductions await independent review.

## Exact transfer from the exceptional shifts

Use the actual positive-floor delayed orbit, \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and \(q=d/\sqrt n\). Use counting norms outside expressions with \(\mathbb E_n\) or a subscript \(2,n\). Let

\[
B=B_\eta=\big((-z_b)_+-|z_a|-C-\eta q\big)_+,
\qquad C=\sum_{a<t<b}A_{+,t},
\qquad f=A_{-,b} .
\]

Set \(B_0=0\). Here \(f\) is the full terminal row with its marked entry. The full row keeps the absolute forbidden-sector estimate

\[
\epsilon=\|P_+f\|\le\|v_b\|=O(T^{-1/4}),\qquad v_t=z_{t+1}-z_t .
\tag{1}
\]

This follows from \(P_+A_{-,t}=P_+v_t\) and the [terminal speed bound](delayed-window-terminal-occupation.md#末端速度). Write

\[
D_h=\sum_i B_i f_{i+h},\qquad U=D-\bar D\mathbf1,
\qquad A=U_0=D_0-\bar D,
\qquad \bar D=\|B\|_1\|f\|_1/n .
\]

On the support of \(B\), \(f\ge(-z_b)_+=B+|z_a|+C+\eta q\). Therefore \(D_0\ge\|B\|^2+\langle B,|z_a|+C\rangle+\eta q\|B\|_1\). The [instantaneous mass bound](../../research/astra-iterate-8.md#a-logarithmic-bound-for-instantaneous-mass) gives \(\|f\|_1/\sqrt n=O(\log(2+T))\), so \(\bar D/D_0=O_\eta(\log(2+T)/T)\) when \(D_0>0\). On a failing subsequence with \(\|B\|^2\ge c\sqrt T\) for fixed \(c>0\), this gives \(A\ge(1-o(1))\|B\|^2\).

The projection \(P_+=(I-J+K)/2\) commutes with spatial translation and annihilates constants. Hence

\[
(I+K)U=2P_+U,qquad
(P_+U)_h=\sum_i B_i(P_+f)_{i+h},
\qquad \|P_+U\|_\infty\le\|B\|\epsilon .
\tag{2}
\]

Take any set of shifts \(H\) containing zero, possibly selected using the entire profile. Let \(\beta=\|\mathbf1_H U\|>0\), \(u=\mathbf1_H U/\beta\), and put

\[
X_h=-\sqrt n\,(Ku)_h,
\qquad Y_h=\frac{\sqrt n}{\beta}\,U_h\mathbf1_{H^c}(h).
\]

Pair (2) with \(\mathbf1_HU\) and split \(KU\) according to \(H\). The resulting exact identity and elementary bound are

\[
\begin{aligned}
\mathbb E_n XY
&=1+\langle u,Ku\rangle-\frac{2}{\beta}\langle u,P_+U\rangle,\\
\big|\mathbb E_n XY-1\big|
&\le \frac{\sqrt p}{n}\|u\|_1^2 +\frac{2\|u\|_1\|B\|\epsilon}{\beta} .
\end{aligned}
\tag{3}
\]

The first term uses the Jacobi entry bound, and the second uses (2). Thus on a failing subsequence the error is \(o(1)\) uniformly when \(\|u\|_1=o(\sqrt T)\), since \(\beta\ge A\ge(1-o(1))\|B\|^2\). Excluding \(H\) from \(Y\) removes the exceptional shifts including the original zero-shift contact. A larger \(\beta\) increases the required scale of the outside profile.

## A lower moment outside the exceptional shifts

For any real vector \(u\) with \(\|u\|=1\), compare the \(2r\)-th moment of \(X=-\sqrt n Ku\), for a fixed integer \(r\ge2\), to that of \(\sqrt{p/n}\sum_i u_i\cos\Theta_i\) for independent uniform angles \(\Theta_i\). The difference is bounded by \(O_r(\|u\|_1^{2r}/\sqrt p)\) in absolute value. Indeed expand the moment over the \(2r\) shifts. For each list of distinct centers their two quadratic-twisted lifts form disjoint pairs of full-field characters. In the two-lift Jacobi formula, expand each real part of a normalized Gauss quotient. The terms with zero exponents at all twists give the corresponding independent angular moment. Every other term has a uniform \(O_r(p^{-1/2})\) bound by [Katz's Gauss moment theorem](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf), Theorem 9.6. There are at most \(2r\) exceptional positions where a lift is trivial, with \(O_r(1/p)\) cost. These bounds are for each ordered tuple, including collisions, and summing absolute weights costs \(\|u\|_1^{2r}\). See the [two-shift calculation](../../research/parallel-arithmetic-2.md#two-widths-in-the-triangle-count) for the same lift convention.

For \(r=2\), the finite moment comparison reads

\[
\mathbb E_n X^4
=\frac{p^2}{4n^2}\left(3-\frac32\sum_i u_i^4\right)
+O\left(\frac{\|u\|_1^4}{\sqrt p}\right).
\tag{4}
\]

In general the even moments of \(\sqrt2\cos\Theta\) are \((2j)!/(2^j(j!)^2)\), at most the corresponding Gaussian moments. After expansion of the independent sum the surviving coefficients are nonnegative because all exponents are even. Thus the independent comparison is at most \((p/(2n))^r(2r-1)!!\).

Along any failing prime sequence, take \(H\) with \(\|u\|_1=o(p^{1/(4r)})\). In particular one may use any \(|H|=o(p^{1/(2r)})\), by Cauchy–Schwarz. This entails the small error in (3). Let \(s=2r/(2r-1)\). Hölder in (3) and the moment comparison give

\[
\boxed{\qquad
\frac{\sqrt n}{\beta}\left(\frac1n\sum_{h\notin H}|U_h|^s\right)^{1/s}
\ge \big((2r-1)!!\big)^{-1/(2r)}-o(1) .
\qquad}
\tag{5}
\]

For \(r=2\) and \(|H|=o(p^{1/4})\), the right side can be sharpened to \((3-\tfrac32\sum_i u_i^4)^{-1/4}-o(1)\). Equivalently the outside counting \(L^{4/3}\) norm must be at least \((3^{-1/4}-o(1))n^{1/4}\beta\). For \(H=\{0\}\) the sharper constant is \((3/2)^{-1/4}\). The new comparison allows \(H\) to include the largest nonzero shifts, and takes its scale from their entire energy together with the zero-shift contact. In particular a failing sequence cannot have both \(\beta/A\to\infty\) and bounded normalized \(L^{4/3}\) norm of \(\sqrt n\,U\mathbf1_{H^c}/A\). For fixed \(r>2\), (5) asks for a lower moment on the outside at the cost of fewer deletable shifts.

## Separate control of the two signs

When \(\|u\|_1=p^{o(1)}\), the same moment comparison applies at every fixed degree, including the odd moments, which have zero independent comparison. The laws of \(X\) are tight and have uniformly bounded moments of every fixed order. For any subsequential limit, the odd moments vanish and the even moments are bounded by Gaussian moments. In particular the limit has a finite exponential square moment at every constant below \(1/2\). Its moments determine its distribution, so it is symmetric. Uniform integrability from the sixth moment gives \(\mathbb E_n X_+^4-\mathbb E_n X_-^4=o(1)\), where \(X_- = (-X)_+\). Together with (3)–(4), the sign-separated Hölder inequality gives

\[
\|Y_+\|_{4/3,n}+\|Y_-\|_{4/3,n}
\ge \left(\frac{2}{3-\tfrac32\sum_i u_i^4}\right)^{1/4}-o(1),
\tag{6}
\]

with normalized counting norms. Since \(D_h\ge0\), \(Y_-\le\sqrt n\,\bar D/\beta\). If this baseline is \(o(1)\), (6) forces the full lower bound on the positive outside profile. Without a baseline estimate, either sign may supply it. This separates the directions of the residual comparison while retaining the same exceptional shifts and the same receiver.

The estimate leaves open whether the remaining part of the actual mixed profile can supply the signed transfer. It does not assume a small sumset, bounded support of the source, or an upper bound on the total relative variance. The full original credit stays in \(B\).

## Finite replay

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-mixed-spikes-check.py \
  --primes 5 53 997 12553 22769 100049 1000033 --square-roots 31 151 313
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-mixed-spikes-check.py \
  --primes 53 997 22769 --eta 0.05
```

The [replay](../../research/paley-delayed-mixed-spikes-check.py) takes the largest absolute nonzero shifts together with zero. It checks (2)–(3), the finite Hölder bounds in both forms, and reports the fourth moment and its independent-angle comparison separately. These are floating-point diagnostics. At \(p=1000033\) and \(\eta=0.005\), deleting 31 shifts gives \(\beta/A\approx17.434\), \(\mathbb E_n XY\approx0.99371\), and \(\|Y\|_{4/3,n}\approx1.30888\). The fourth moment is about \(2.90998\) and its positive-side fraction about \(0.49445\). The exterior at this order supplies the normalized transfer even though the deleted portion has much more energy than the single zero shift.
