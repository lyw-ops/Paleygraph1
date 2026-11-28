# A fixed-receiver test at two defect offsets

The mixed-convolution criterion can use two opposite positive rows against a single, later contact. A fixed early offset supplies the modes near the later multiplier zero. The argument applies across support switches and when all interior defects vanish. The deductions await independent review.

## A common receiver and the two multiplier tests

Keep the actual uncapped endpoint \(r_\sigma\), \(a_t=r_\sigma-t/\sqrt T\), and the [actual contact notation](signed-defect-mixed-convolution-action.md#the-mixed-convolution-on-one-sign)

\[
 v_t=e_0+q_t-b_t,\quad b_t=m_t f_t,\quad
 u_t=x_te_0+f_t,\quad E_t=\|f_t\|^2,\quad
 F(t)=\sqrt n\,m_t^2 E_t .
\]

On \(D_\sigma\) let \(z_\xi(t)=\sqrt n\,\widehat b_t(\xi)\). The opposite sector gives \(\sqrt n\,\widehat q_t(\xi)=z_\xi(t)-1\). For any \(A\subset D_\sigma\), use the same receiver \(f_d\) in both tests and define

\[
 \begin{aligned}
 W_{t,d}(A)
 &=\sum_{\xi\in A}|\widehat f_d(\xi)|^2
                         \min\{1,|z_\xi(t)-1|^2\},\\
 W^\Delta_{s,d}(A)
 &=\sum_{\xi\in A}|\widehat f_d(\xi)|^2
                         \min\{1,|z_\xi(d)-z_\xi(s)|^2\}.
 \end{aligned}
\]

With the unitary transform and counting convolution, the unclipped versions are exactly the squared norms of \(q_t*f_d\) and \((q_d-q_s)*f_d\) projected onto \(A\), respectively. These same-sign quantities are independent of the choice of minimizing positive parts.

Put \(E_A=\sum_{\xi\in A}|\widehat f_d(\xi)|^2\). For \(0<s<d\) the following two bounds hold:

\[
 \begin{aligned}
 E_A&\le9W_{d,d}(A)+9W_{s,d}(A)
              +16\frac{F(s)}{F(d)}E_d,\\
 E_A&\le9W_{d,d}(A)+9W^\Delta_{s,d}(A)
              +16\frac{F(s)}{F(d)}E_d .
 \end{aligned}
 \tag{1}
\]

Indeed, on \(|z_\xi(d)-1|\ge1/3\) the later test records at least \(1/9\) of the energy. At the remaining modes, \(2/3<z_\xi(d)<4/3\). If \(|z_\xi(s)|\le1/3\), then \(|1-z_\xi(s)|\ge2/3\) and \(|z_\xi(d)-z_\xi(s)|\ge1/3\), so either test records at least \(1/9\). Otherwise \(|z_\xi(d)|^2\le16|z_\xi(s)|^2\), and the squared norm bound \(\sum_\xi |z_\xi(s)|^2\le\sqrt n F(s)\) proves the last term after dividing by \(n m_d^2\).

The convexity of \(\sqrt F\) and \(F(0)=0\) give \(F(s)/F(d)\le(s/d)^2\). At \(s=d/8\) the last term costs at most \(E_d/4\). On all of \(D_\sigma\), \(E_A=E_d-O(1)\) by the exact sector and the bounded mark. Thus either pair of clipped tests controls \(E_d\) up to an additive constant. The same argument gives a localized lower bound on any fixed mask carrying a positive fraction of the later energy, with \(s/d\) chosen sufficiently small in terms of that fraction.

## Consequence for the first tail

Taking \(d=D/2\) and \(s=d/8\), the [later-offset pairing](../../research/codex-static-contact-interaction-221.md#exact-slope-at-the-true-endpoint) gives

\[
 F(D)\gg_D
 \frac{\sqrt n/T}{1+W_{d,d}(D_\sigma)+W_{s,d}(D_\sigma)} .
 \tag{2}
\]

The same bound holds with \(W^\Delta_{s,d}\) in place of \(W_{s,d}\). Therefore an \(o(\sqrt T)\) bound for the sum in either test, for every fixed \(D>0\) and both signs, proves the bilateral static sufficient criterion \(S^-\). Conversely \(F(d)\to\infty\) gives \(E_d=o(\sqrt T)\) by \(F(d)=\sqrt n(x_d-a_d)^2/E_d\), so each pair of tests is an equivalent criterion. It uses two fixed offsets and a single receiver at each \(D\).

## The marked contribution on diffuse Fourier amplitudes

The completed positive row \(p_t=e_0+q_t\) satisfies \(\widehat p_t=\widehat b_t\) on \(D_\sigma\). For the orthogonal projection \(P_A\) onto \(A\subset D_\sigma\), if \(|\widehat f_d|\le\lambda\) on \(A\), then

\[
 \|P_A(p_t*f_d)\|^2
   =\sum_A |z_\xi(t)|^2|\widehat f_d(\xi)|^2
   \le \lambda^2\sqrt n F(t).
 \tag{3}
\]

On the same modes, \(P_A(q_t*f_d)=P_A(p_t*f_d)-P_A f_d\). In particular, since \(z\mapsto \min(1,|1-z|^2)\) is \(2\)-Lipschitz on the real line,

\[
 0\le E_A-W_{t,d}(A)
      \le 2\lambda\sqrt{\sqrt n F(t)E_A}.
 \tag{4}
\]

At the positive bounded-defect scale \(E_d\asymp\sqrt T\), if \(\lambda=o(n^{-1/6})\) and \(F(D)\) stays bounded, then the projected completed convolution in (3) is \(o(\sqrt T)\) in squared norm, uniformly over \(t\le D\). If the selected modes carry order \(\sqrt T\) of the later contact energy, the original clipped test on the same mask is \((1-o(1))E_A\). Consequently an upper bound on the completed positive convolution alone leaves the diffuse intermediate band untouched. The marked subtraction here has the size of the whole band.

## Exact convolution powers of the positive opposite row

There is a separate strong positivity estimate for the completed row. Write \(p=e_0+q\), \(b=p-v\), \(\beta=\langle j,p\rangle\) and \(\gamma=\langle j,b\rangle\). All rows are real and even. For any even integer \(k\ge2\), define

\[
 c_k=\frac{b^{*k}(0)}{(\sqrt n)^{k-2}},\qquad
 w_k=\frac{p^{*k}-b^{*k}}{(\sqrt n)^{k-1}}+c_k j .
\]

The Fourier transform of \(p^{*k}-b^{*k}\) vanishes on \(D_\sigma\), because \(\widehat p=\widehat b\) there. Also \(b^{*k}\) has its maximum at the root, since its Fourier transform is nonnegative, and \(p^{*k}\ge0\). Thus \(w_k\ge0\) is in the exact opposite sector. Its normalized mass is \(\beta^k-\gamma^k+c_k\), and its marked value is \(p^{*k}(0)/(\sqrt n)^{k-1}\). Young's inequality after the two-factor Cauchy–Schwarz bound gives \(\gamma^k\le c_k\le\|b\|^2\gamma^{k-2}\). Comparing \(w_k\) with the actual opposite endpoint, with \(U=p/\beta\), gives

\[
 \frac1{\sqrt n}\sum_{\xi\in Q}|\widehat U(\xi)|^k
       \le r_{-\sigma}\left(1+\frac{c_k-\gamma^k}{\beta^k}\right).
 \tag{5}
\]

In particular the positive opposite row satisfies

\[
 U_0\sqrt n-\|U\|^2
 \ \ge\ \left(\frac1\beta-\frac1{r_\sigma}\right)\sqrt n
        -r_{-\sigma}\sqrt n\,\frac{\|b\|^2}{\beta^2}.
\]

On a bounded-defect subsequence and at a fixed interior offset \(d\), the first term is of order \(d\sqrt n/\sqrt T\), since \(\beta=r_\sigma-d/\sqrt T+O(n^{-1/4})\). The final term is \(O(1)\). Thus the completed opposite row has a gap of order at least \(n^{1/3}\) below its flat energy cap, without a concentration assumption. Equation (4) identifies the remaining marked contribution when such positivity estimates are used for the mode bands.

An all-prime upper bound for the fixed-receiver tests and the first credited tail remain open.

## Finite verification

The [checker](../../research/paley-signed-defect-two-offset-mixed-check.py) uses outward contacts at \(p=997\) and offsets \(1/16,1/2\) for both signs. The direct convolution and the cross-offset projection identities have maximum residual enclosure below \(1.6\cdot10^{-9}\). The early convolution captures between \(0.9599\) and \(0.9625\) of the later allowed energy, and the difference convolution captures between \(0.0212\) and \(0.0263\). Both versions of (1) pass at these offsets. For degrees \(2,4\), the corrected powers have certified positive entries and the forbidden coefficients enclose zero.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-two-offset-mixed-check.py
~~~
