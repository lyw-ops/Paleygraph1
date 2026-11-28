# A four-shift cutoff for the persistent clipped pairing

The fourth-moment comparison permits deleting input pairs according to their total weight. An arbitrary band of \(o(T)\) differences can be removed, and a suitable direction permits a longer Fejér band. The corresponding average of the clipped pairing is small on a short arc of dilations throughout the same terminal block. The deductions await independent review.

## A weighted bound for an input-pair deletion

Use the original positive-floor orbit, window and credited receiver from the [persistent output calculation](delayed-window-persistent-affine-output.md#a-single-negative-output-set-for-the-entire-terminal-block). Thus \(M=O(\sqrt T)\), \(F\le B_\eta\), \(R=\|F\|\asymp T^{1/4}\), \(u=F/R\), and \(m=\|u\|_1=O_\eta(T^{3/4})\). Write \(k_i(h)=\sqrt nK_{hi}\), and let \(\|\cdot\|_{2,n}\) use the uniform probability on the output indices. For a complex coefficient matrix \(B=(b_{ij})\) put \(Q_B(h)=\sum_{i,j}b_{ij}k_i(h)k_j(h)\). There is an absolute constant such that
\[
 \boxed{\quad
 \|Q_B\|_{2,n}\ll\sum_i|b_{ii}|+\|B_{\mathrm{off}}\|_{\mathrm F}
       +p^{-1/4}\sum_{i\ne j}|b_{ij}| .\quad}                     \tag{1}
\]
For the diagonal, the kernel entry bound gives \(\|k_i^2\|_{2,n}=O(1)\). For the off-diagonal part square the norm and use the termwise [four-shift comparison](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) of \(\mathbb E_n k_i k_j k_r k_s\) with its independent-angle moment. When \(i\ne j\) and \(r\ne s\), the independent moment vanishes unless \(\{i,j\}=\{r,s\}\). Its entire contribution is \(O(\|B_{\mathrm{off}}\|_{\mathrm F}^2)\), counting both orders. The remaining contribution is \(O(p^{-1/2}(\sum_{i\ne j}|b_{ij}|)^2)\). This proves (1), including when the two pairs share just one index.

Let \(\mu\) be a probability on \(Q\), with multiplier \(\theta(\ell)=\mathbb E_\mu\ell(z)\) on the character group. The exact positive dilation average is
\[
 \mathcal X_\mu(h)=\mathbb E_\mu|X_z(h)|^2
  =\sum_{i,j}u_i u_j\theta(i-j)k_i(h)k_j(h),
 \qquad X_z(h)=\sum_i u_i i(z) k_i(h).
\]
Here \(i(z)\) is the character indexed by \(i\), and the sign of the difference can be swapped by swapping the dummy indices. Set \(r_\ell=\sum_i u_i u_{i+\ell}\), so \(0\le r_\ell\le1\) and \(\sum_\ell r_\ell=m^2\). In (1) the diagonal mass is one, the Frobenius norm is at most one, and the off-diagonal mass is \(A_\mu=\sum_{\ell\ne0}|\theta(\ell)|r_\ell\). Hence
\[
 \|\mathcal X_\mu\|_{2,n}\ll 1+p^{-1/4} A_\mu.                  \tag{2}
\]
In particular \(A_\mu=o(T)\) is sufficient for the discarded term to be \(o(R)\) in this norm. The same estimate applies to any entrywise pair deletion of magnitude at most \(u_i u_j\) with off-diagonal mass \(o(T)\), including a set of \(o(T)\) distinct differences chosen from the data. The clipping still multiplies the whole deleted expression by \(0\le \mathbf1_{S_{\rm out}}H_\Lambda(Y)/Y^2\le1\). Pairing it with \(V_t\) costs \(o(R^2)\) uniformly, since \(\|V_t\|=O(R)\). A positive dilation average also preserves the two positive matrices and all trace bounds of the [affine expansion](delayed-window-clipped-affine-groups.md#a-positive-matrix-and-a-difference-cutoff-that-preserves-its-trace-bound). The estimates (1)–(2) hold without the amplitude bound on \(u\).

## A long band and a short arc of dilations

Let \(\operatorname{div}(n)\) be the number of positive divisors of \(n\). For integers \(L\) with \(L\operatorname{div}(n)=o(T^{5/2})\), one can choose \(g\in\widehat Q\) of order exceeding \(8L\) and erase the Fejér band \(\{kg:|k|<L\}\) in the same pairing. The multiplier and its probability are
\[
 \theta_g(kg)=(1-|k|/L)_+,
 \qquad \mu_g(z)=\frac1{nL}\left|\sum_{j=0}^{L-1}g(z)^j\right|^2,
\]
with the formula for \(\theta_g\) used on the band and value zero off the band. The order restriction makes the band indexing injective and the probability normalized.

Indeed, for uniform \(g\in\widehat Q\) and \(k\ge1\), the probability of \(kg=\ell\) is at most \(\gcd(k,n)/n\). The expected value of \(\sum_{1\le |k|<L}(1-|k|/L)r_{kg}\mathbf1_{kg\ne0}\) is at most
\[
 \frac{2m^2}{n}\sum_{1\le k<L}\gcd(k,n)
 \le\frac{2Lm^2\operatorname{div}(n)}n .                          \tag{3}
\]
The last inequality follows by writing \(\gcd(k,n)=\sum_{e\mid k,\,e\mid n}\varphi(e)\) and using \(\varphi(e)\le e\). There are at most \(8L\operatorname{div}(n)=o(n)\) directions of order at most \(8L\), since the number of elements of each order \(e\) is \(\varphi(e)\). Some good direction then has \(A_{\mu_g}=O(Lm^2\operatorname{div}(n)/n)=o(T)\). In fact (3) and Markov's inequality give \(A_{\mu_g}\le T\epsilon_T\) for all but \(o(n)\) directions of order greater than \(8L\), with \(\epsilon_T\to0\) sufficiently slowly. These choices depend only on the original normalized receiver. In particular \(L=\lfloor T^{5/2-\epsilon}\rfloor\) works for any fixed \(0<\epsilon<3/2\), using \(\operatorname{div}(n)=n^{o(1)}\).

On the short arc \(\mathcal A_g=\{z:\|g(z)\|_{\rm angle}\le1/(4L)\}\), where \(\|e^{2\pi i x}\|_{\rm angle}\) is the distance from \(x\) to the nearest integer, the Fejér kernel is bounded below by a fixed multiple of \(L/n\). The order bound gives \(|\mathcal A_g|\asymp n/L\), by counting its allowed roots of unity and their equal fibers. For the unchanged persistent output mask put
\[
 B_t(z)=n^{-1/2}\langle W_t,|X_z|^2\rangle\ge0,
 \qquad W_t=\mathbf1_{S_{\rm out}} V_t H_\Lambda(Y)/Y^2.
\]
Equation (2) gives \(\mathbb E_{\mu_g} B_t(z)=o(R^2)\). The same bound holds for \(B_{\min}\) defined using \(V_{\min}\) in place of \(V_t\). On the fixed mask \(V_{\min}\le V_t\le2V_{\min}\), so \(\max_{r\le t\le b}B_t(z)\le2B_{\min}(z)\). Consequently
\[
 \frac1{|\mathcal A_g|}\sum_{z\in\mathcal A_g}\max_{r\le t\le b}B_t(z)
     =o(\sqrt T),\qquad \min_{r\le t\le b}B_t(1)\gg\sqrt T .    \tag{4}
\]
Multiplicatively translating \(\mu_g\) by any \(z_0\) only changes the phases of the multipliers, so its bound (2) is uniform in \(z_0\). Thus the small average of \(\max_t B_t(z)\) in (4) holds on **every** translate \(z_0\mathcal A_g\) for the same direction. A band \(L=\lfloor T^{5/2-\epsilon}\rfloor\) places this test in arcs of order \(T^{1/2+\epsilon}\) dilations. The second part of (4) concerns the actual pairing at \(1\).

For the same \(g\), there is also a constraint purely on the modulation of the actual receiver. Set
\[
 d_u(z)=\inf_{|\omega|=1}\|(u_i(i(z)-\omega))_i\|
       =\sqrt{2-2|\textstyle\sum_i u_i^2 i(z)|}.
\]
The weight cap \(\|W_t\|_\infty=O(q)\), the triangle inequality in the weighted norm and \(\|K\|\le1\) give, uniformly in \(t\),
\[
 |\sqrt{B_t(z)}-\sqrt{B_t(1)}|
 \le n^{1/4}\sqrt{\|W_t\|_\infty}\,d_u(z)\ll\sqrt T\,d_u(z).
\]
By (4), for a sufficiently small fixed \(c>0\) there are only \(o(n/L)\) dilations in \(\mathcal A_g\) with \(d_u(z)\le c T^{-1/4}\). Each of those dilations would have \(B_t(z)\gg\sqrt T\) throughout the terminal block. This is a necessary restriction on a critical failure. The uniform signed upper bound at \(z=1\) and control outside the critical energy regime remain open.

## The larger-output part

If the fixed subset \(S_{\rm out}\cap\{Y>HR\}\), with \(H\ge1\), itself supplies a pairing \(\gg R^2\) against \(V_{\min}\), one can use this subset for the entire argument. Its cap and counting norm improve to \(\|W_t\|_\infty=O(q/H)\) and \(\|W_t\|=O(R/H)\) by \(H_\Lambda(Y)/Y^2\le2\gamma/H\). Applying (2) to \(W_t\) directly, the discarded pairing is \(O((R/H)(1+p^{-1/4} A_\mu))\), uniformly in \(t\) and in translates of the averaging probability. Thus the pair-mass budget becomes \(A_\mu=o(HT)\), and the selected direction may use \(L\operatorname{div}(n)=o(\min(n,HT^{5/2}))\). The modulation threshold in the short arc improves to \(d_u(z)\le c\sqrt H\,T^{-1/4}\). All these gains concern the chosen larger-output subset when its own pairing remains critical.

## Finite replay

The [checker](../../research/paley-delayed-four-shift-dilation-check.py) constructs the original credited receiver and its persistent mask, chooses a direction by the measured pair masses, and evaluates the blurred square by grouped input pairs. It independently computes selected output entries by averaging the squared modulations against the Fejér probability. The maximum residual was below \(2.4\cdot10^{-14}\) over five primes through \(100049\) and both orientations of two squares. At \(100049\) the band length was \(1369\), the arc had 19 dilations, and its mean maximum clipped value was about \(0.0319\), compared with an undilated minimum of \(0.00943\). At the reverse \(313^2\) the corresponding numbers were 17 dilations, \(0.185\) and \(3.08\). These are finite floating-point diagnostics. The four-shift estimate in (1) uses the prime-field moment comparison.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-four-shift-dilation-check.py \
  --primes 29 61 997 12553 100049 --square-roots 31 313
~~~
