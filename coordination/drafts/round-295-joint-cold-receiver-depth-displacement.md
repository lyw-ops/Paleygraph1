# Receiver depth localizes the remaining signed lag correlation

Use the genuine R294 decision family, both zero starts, and the unchanged receiver \(v=g/H\), \(H\ge\varepsilon N\). Here \(N=T^{1/4}\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(\ell=b-a\), \(G=\log(2+T)\), and \(\theta=\eta\ell/\sqrt n\). All norms count sites. The original comparison retains both lag windows and the complete price. The estimate below is a necessary condition on the same qualifying class and awaits independent review. [Original comparison](../../research/gpt-independent-audit-294.md) · [Weighted displacement trial](round-295-joint-cold-receiver-small-displacement-trial.md)

Write \(S=\operatorname{supp}v\) and \(r_j=-x_b(j)\) on \(S\). Then \(r_j>\theta\), \(v_j>0\), \(\|v\|=1\), and \(\sum_{j\in S}r_jv_j\le\|x_b\|=O(N)\). At the actual aligned start \(s\) use \(u_s=x_{s+\ell}-x_s\), \(m_s=P_Z^-u_s\), \(\widehat Q=Q-P_Z^-\), \(z_s=\widehat Q u_s\), and
\[
d_s(i)=\bigl(|u_s(i)|^2+|m_s(i)|^2\bigr)^{1/2}.
\]
In particular \(\|d_s\|\le\sqrt2\|u_s\|=O(N)\) at every start considered. Let \(E_s=\{i:\widehat W_s(i)\ge\lambda G^2\}\) be the usable rows of the weighted displacement trial and \(F_s=E_s^c\). Set \(\lambda=N^{-2}\) on the fixed-fraction auxiliary interval and \(\lambda=\sqrt G/N^2\) on each original block. For large \(T\) this gives \(d_s(i)>1/\sqrt{n\lambda G^2}\) on \(F_s\).

## A cutoff in the product of actual depths and displacements

For \(A>0\) define an operator on the original receiver coordinates by
\[
(\mathcal B_s^{A}v)_i=\mathbf1_{F_s}(i)\sum_{j\in S}
 K_{ij}v_j\left(1-\frac{r_jd_s(i)}{A\theta^2}\right)_+ .                  \tag{1}
\]
The sign of each edge is the original sign of \(K_{ij}\). The entry bound \(L_K=\sqrt n\max_{i,j}|K_{ij}|=O(1)\), the inequality \(1-(1-h)_+\le h\) for \(h\ge0\), and the triangle inequality across columns give
\[
\bigl\|\mathbf1_{F_s}Kv-\mathcal B_s^{A}v\bigr\|
 \le \frac{L_K\|\mathbf1_{F_s}d_s\|}{\sqrt n\,A\theta^2}
       \sum_{j\in S}r_jv_j
 \ll_\eta A^{-1}.                                                       \tag{2}
\]
For the last step, \(N^2/(\sqrt n\,\theta^2)=\sqrt{nT}/(\eta^2\ell^2)=O_\eta(1)\). This bound holds before time averaging and sums the first depth moment once. Replacing the ramp in (1) by \(\mathbf1_{r_jd_s(i)\le A\theta^2}\) has the same error bound. The ramp also has an exact integral formula, with the matrix acting on a positive depth-truncated receiver at each level,
\[
\mathcal B_s^{A}v=\frac1{A\theta^2}\int_0^{A\theta}
 \mathbf1_{F_s\cap\{d_s\le t\}}K\bigl(rv\,\mathbf1_{\{r\le A\theta^2/t\}}\bigr)\,dt .          \tag{3}
\]
The value at \(t=0\) is immaterial. Integrating one entry over \([d_s(i),A\theta^2/r_j]\) proves the formula, since \(r_j>\theta\).

Taking \(A=\sqrt M\) in particular gives error \(O_\eta(M^{-1/2})\). The sum from \(r_j>M\theta\) in (1) is then supported on \(F_s\cap\{d_s<\theta/\sqrt M\}\). The rest of (1) is supported on \(F_s\cap\{d_s<\sqrt M\,\theta\}\). Both use the same original receiver coefficients. These bounds are uniform on the qualifying primes before the outer limit in \(M\). [Paley entry bound and original hinge](../../research/gpt-independent-audit-283.md)

## The remaining correlation has a specified sign

The earlier witness gives \(\langle Kv,z_s\rangle=-\langle v,z_s\rangle\ge\varepsilon N/2\) on the auxiliary interval and on both original aligned blocks, since \(Kz_s=-z_s\). For the weighted energy on each of these ranges \(I\), \(\mathbb E_I\langle z_s,\widehat W_s z_s\rangle=O_\varepsilon(\lambda N^2)\). Since \(\|Kv\|\le1\), weighted Cauchy–Schwarz gives
\[
\mathbb E_I\big|\langle\mathbf1_{E_s}Kv,z_s\rangle\big|
\le \frac{(\mathbb E_I\langle z_s,\widehat W_s z_s\rangle)^{1/2}}{\sqrt\lambda G}
=O_\varepsilon(N/G).
\]
Combining this with (2) leaves a signed necessary estimate on each range,
\[
\frac1N\mathbb E_I\langle\mathcal B_s^{A}v,z_s\rangle
 \ge \frac{\varepsilon}{2}-O_\eta(A^{-1})-O_\varepsilon(G^{-1}).          \tag{4}
\]
The constants also depend on the fixed energy parameters. The comparison with the shifted Gram similarly gives
\[
\sqrt{\widehat\Psi_s(\lambda)}\le
 \|\widehat Q\mathcal B_s^{A}v\|+O_\eta(A^{-1})+G^{-1} .                   \tag{5}
\]
Here the displacement trial on \(E_s\) still supplies the actual coefficient and its penalty. The cutoff changes only the estimate of its residual. An upper bound tending to zero in the prescribed prime-then-\(M\) order for the left side of (4), with \(A=\sqrt M\), would rule out the qualifying family. This estimate still requires control of the signed field on the retained displacement bands. The first-gate inequality against the complete original price remains open. [Base-scale witness on the auxiliary interval and both blocks](round-295-joint-cold-receiver-base-gram-mass.md)

## Finite replay

On the genuine \(p=181\) pair \((2,20)\), with illustrative usable threshold \(1/4\) and \(A=3.11\), the residual contains 10 physical rows. The cutoff keeps 12 of their 20 receiver edges. The omitted hard and ramp norms are \(0.2919386922870\) and \(0.3795266016325\), both below the direct bound \(0.6996413916882\). The 1024-bit Arb replay checks the integral formula and the exact signed pairing decomposition to an absolute enclosure below \(10^{-50}\). This control also inherits the interval certificate that \(P_Z^-=0\) on this fixture. [Replay script](round-295-joint-cold-receiver-depth-displacement-check.py)
