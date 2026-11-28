# Absolute-height supports on the original delayed window

The average activations on the original window admit a direct gap test at one horizon. The cost of discarding their low values is at most \(\kappa/T\) in squared norm, independently of the energy. Centered observation on the discarded coordinates also gives an exact formula for the actual low-mode coefficients. The deductions await independent review.

## A sufficient gap on the actual delayed supports

Use the trajectory \(z_0=0,\ z_{t+1}=(z_t+K\phi_t)/2\), where \(\phi_t(i)=\sqrt{z_t(i)^2+4w_i}\), \(w_0=1\), and \(w_i=1/(Tn)\) off the mark. All state norms use counting measure. Write \(T=\lceil n^{1/3}\rceil,\ a=\lfloor\sqrt T\rfloor,\ b=4T,\ d=b-a\), \(H=K^2=I-J\), \(P_\sigma=(H+\sigma K)/2\), and \(E=E(b)=\max_{t\le b}\|z_t\|^2\). Let

\[
A_{\sigma,t}=(\phi_t+\sigma z_t)/2,\qquad
g_\sigma=d^{-1}\sum_{t=a}^{b-1}A_{\sigma,t},\qquad D=(z_b-z_a)/d.
\]

Projection of the update gives \(P_{-\sigma}A_{\sigma,t}=-\sigma P_{-\sigma}(z_{t+1}-z_t)\). Thus \(P_{-\sigma}g_\sigma=-\sigma P_{-\sigma}D\) and \(\|D\|^2\le 4E/d^2\). By [(4) of the filtered-prefix comparison](delayed-window-filtered-prefix-contact.md#an-equivalent-whole-prefix-energy-test-within-the-original-horizon), \(E\ll\langle H\widetilde\Psi_0,H(g_++g_-)\rangle\) and \(\|H\widetilde\Psi_0\|\le\sqrt E\). The reverse norm bound follows by telescoping \(H(g_++g_-)=K(d^{-1}\sum_{t=a}^{b-1}z_t+2D)\). In particular

\[
E\asymp\|H(g_++g_-)\|^2,\qquad
E\asymp\sum_{\sigma=\pm1}\|P_\sigma g_\sigma\|^2\quad\text{for sufficiently large }T.
\tag{1}
\]

For the second comparison, each \(\|Hg_\sigma\|\ll\sqrt E\) by \(g_\sigma=(g_++g_-+\sigma d^{-1}\sum_t z_t)/2\). The two favorable projections are orthogonal, and their sum differs from \(H(g_++g_-)\) by a row of norm at most \(\sqrt2\|D\|\).

For any \(\kappa>0\) set

\[
h=\sqrt{\frac{\kappa}{Tn}},\quad
S_\sigma=\{0\}\cup\{i\ne0:g_\sigma(i)\ge h\},\quad
C_\sigma=S_\sigma^c,\quad u_\sigma=\mathbf1_{S_\sigma}g_\sigma.
\]

These are even supports. In particular \(\|g_\sigma-u_\sigma\|^2\le |C_\sigma| h^2\le\kappa/T\). Put

\[
\gamma_\sigma=\inf_{\substack{u\ge0,\ u\text{ even}\\
                    \operatorname{supp}u\subset S_\sigma,\ \|Hu\|>0}}
           \frac{\|P_{-\sigma}u\|^2}{\|Hu\|^2},\qquad
\gamma=\min_\sigma\gamma_\sigma .
\]

For \(\gamma>0\), apply this bound to \(u_\sigma\) and use the norm of the discarded part on each projection. Together with (1) this yields

\[
E\ll\frac{E/T^2+\kappa/T}{\gamma}+\frac{\kappa}{T}.
\tag{2}
\]

For fixed \(\kappa>0\), \(T^{3/2}\gamma\to\infty\) uniformly through the primes suffices for \(E=o(\sqrt T)\), hence for the original first credited tail \(\|B_\eta\|^2=o(\sqrt T)\) at each fixed \(\eta>0\). In particular \(\gamma\gg T^{-1-\epsilon}\) for any fixed \(0\le\epsilon<1/2\) gives \(E=O(T^\epsilon)\). If \(\kappa\) varies with \(T\), the sufficient conditions from (2) are \(T^2\gamma\to\infty\) and \(\kappa/(T\gamma)=o(\sqrt T)\). The same implications hold with the signed even gaps, obtained by allowing all even trial rows.

At larger heights write \(\theta=h\sqrt n=\sqrt{\kappa/T}\) and \(W=\sum_iw_i\). The [mass bound](delayed-window-cross-scale-activation.md) gives \(\sum_i g_\sigma(i)\le\sqrt{nW}\), hence

\[
\|g_\sigma-u_\sigma\|^2\le\min(\theta^2,\sqrt W\,\theta),\qquad
|S_\sigma\setminus\{0\}|\le \sqrt W\,n/\theta .
\]

Indeed \(g_\sigma^2\le h g_\sigma\) on \(C_\sigma\), and \(g_\sigma\ge h\) on the retained bulk. Thus at height \(\theta=T^\beta\) with \(0<\beta<1/2\), it is sufficient to prove \(T^{1/2-\beta}\gamma\to\infty\) on these particular supports of size \(O(nT^{-\beta})\). This version uses only the same delayed rows.

## How the actual low modes are excited

For a fixed sign \(\sigma\), let \(Q_C\) be the orthogonal projection onto even rows supported on \(C=C_\sigma\) with sum zero. Thus \((Q_C x)_i=x_i-\bar x_C\) on \(C\), and \(Q_C=0\) if \(C\) is empty. Let \(v_j\) be an orthonormal eigenbasis of \(P_\sigma Q_C P_\sigma\) on the even favorable space, with eigenvalues \(\lambda_j\in[0,1]\). Its smallest eigenvalue gives the signed even gap by the [complement formula](delayed-window-complement-observation.md#exact-complement-formulas). For \(\lambda_j>0\) put \(q_j=Q_Cv_j/\sqrt{\lambda_j}\). The \(q_j\) are orthonormal, supported on \(C\), and centered. Their favorable projections satisfy \(P_\sigma q_j=\sqrt{\lambda_j}v_j\). The actual coefficients \(\alpha_j=\langle v_j,P_\sigma g_\sigma\rangle\) then obey

\[
\sqrt{\lambda_j}\,\alpha_j
=\langle q_j,g_\sigma+\sigma P_{-\sigma}D\rangle,\qquad
g_\sigma(i)=\frac{1}{Tn\,d}\sum_{t=a}^{b-1}\frac{1}{A_{-\sigma,t}(i)}
\quad(i\in C).
\tag{3}
\]

The first identity uses the forbidden projection telescope and centering by \(q_j\). The second uses the instantaneous identity \(A_{\sigma,t}(i)A_{-\sigma,t}(i)=w_i\) before averaging. In particular the height bound and centering give \(|\langle q_j,g_\sigma\rangle|\le (h/2)\|q_j\|_1\). The positive-eigenvalue formula does not determine coefficients in the kernel.

Here is a three-range test that restricts the use of the endpoint velocity. Fix \(\kappa>0,\ 0\le\epsilon<1/2,\ 0<\delta<1-\epsilon\) and let

\[
\lambda_* = T^{-1-\epsilon},\qquad \lambda_0=T^{-2+\delta}.
\]

In the high range \(\lambda_j\ge\lambda_*\), Bessel's inequality and (3) give

\[
\sum_{\lambda_j\ge\lambda_*}|\alpha_j|^2
\le\frac{\|Q_C(g_\sigma+\sigma P_{-\sigma}D)\|^2}{\lambda_*}
\ll\kappa T^\epsilon + E T^{-1+\epsilon}.
\tag{4}
\]

For \(\lambda_0\le\lambda_j<\lambda_*\), the squared norm of the contribution of the velocity in (3) is at most \(\|D\|^2/\lambda_0\ll E T^{-\delta}\). Therefore the following condition is equivalent to \(E=o(\sqrt T)\):

\[
\boxed{\quad
\sum_{\sigma=\pm1}\left[
  \sum_{\lambda_j<\lambda_0}|\alpha_j|^2
 +\sum_{\lambda_0\le\lambda_j<\lambda_*}
     \frac{\left|\left\langle q_j,\,
           (Tn\,d)^{-1}\displaystyle\sum_{t=a}^{b-1}A_{-\sigma,t}^{-1}\right\rangle\right|^2}{\lambda_j}
\right]=o(\sqrt T).\quad}
\tag{5}
\]

In the second sum the inverse is coordinatewise and need only be evaluated on \(C_\sigma\). For sufficiency use (3)–(4), absorb \(O(E(T^{-\delta}+T^{-1+\epsilon}))\) in (1), and use \(\kappa T^\epsilon=o(\sqrt T)\). For necessity the first sum is bounded by the corresponding favorable energy in (1), and (3) bounds the second by twice the favorable energy plus \(O(E T^{-\delta})\). Thus a failure of the whole-window energy criterion must place energy at the \(\sqrt T\) scale in the near-zero projection or in the weighted reciprocal coefficients. Uniform bounds for these two quantities are open. The equivalence is for the energy criterion, which suffices for the original credited tail.

If \(C_\sigma\ne\varnothing\), let \(s_\sigma\) be the number of inversion orbits in \(S_\sigma\), including the mark, and \(m_{-\sigma}\) the even dimension of the opposite Paley sector. The rank of \(Q_C\) is \(n/2-s_\sigma\), since the full even space has dimension \(n/2+1\) and observation removes one mean. The favorable dimension is \(n/2-m_{-\sigma}\). Hence the nullity of \(P_\sigma Q_C P_\sigma\) on its favorable space is at least \((s_\sigma-m_{-\sigma})_+\). This allows a signed zero to be certified by support membership and a sign count.

## Finite replay

Run the [replay](../../research/paley-delayed-absolute-height-observation-check.py) in the existing environment.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-absolute-height-observation-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-absolute-height-observation-check.py \
  --kappa 1 --primes 53 97 401 997 --square-roots
```

At \(\kappa=8\), Arb determines every support membership and certifies both signed even gaps above \(1/(200T)\) at \(p=53,97,401,997,1597,4093,8209\). The square plus supports at \(19^2\) and \(31^2\) contain exact annihilator witnesses of zero nonnegative gap, from positional subgroups of orders \(18\) and \(30\). At \(\kappa=1\), the centered complement has rank too small to observe all favorable directions on five of the eight replayed prime sign supports, proving signed nullity there. The largest lower bound on nullity is six at \(p=997\) on the minus side. The floating replay reports squared actual favorable coefficients totaling about \(1.821\) in its numerical near-zero subspace, out of a total \(2.184\). Across both runs the largest floating residual of \(\lambda_j\alpha_j=\langle Q_C v_j,g_\sigma+\sigma P_{-\sigma}D\rangle\) is below \(2.9\cdot10^{-14}\). The gap and dimension certificates are finite; the reported coefficient energies are numerical diagnostics.
