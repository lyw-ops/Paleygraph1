# Root forcing of the remaining delayed modes

The linearization along the exact positive-floor trajectory represents the original delayed state average by a contraction applied to time-coordinate forcing. All bulk forcing contributes \(O(1)\) in counting norm. The remaining forcing is confined to the root, and its time coefficients must be summed with their signs. The deductions await independent review.

## An exact input representation along the trajectory

Use \(T,a,b,d,z_t,\phi_t\) and \(w_i\) from the [absolute-height test](delayed-window-absolute-height-observation.md). Set \(H=K^2=I-J\) and work on the centered state space. Write

\[
m_t(i)=z_t(i)/\phi_t(i),\qquad M_t=\operatorname{diag}(m_t),
\qquad B_t=(I+K M_t)/2,\qquad e_t(i)=\sqrt{1-m_t(i)^2}.
\]

Here \(e_t(i)=2\sqrt{w_i}/\phi_t(i)\). The exact update, by \(\phi_t(i)^2-z_t(i)^2=4w_i\), takes the form

\[
z_{t+1}=B_tz_t+K(e_t\sqrt w).
\tag{1}
\]

Products such as \(e_t\sqrt w\) are coordinatewise. These are the actual derivative matrices with respect to the state. The added vector is the derivative in the floor radii \(\sqrt w\) along their common scaling. In (1) the matrices and coefficients are evaluated on the original orbit.

More generally let \(\alpha_j\ge0\) for \(1\le j\le b\), with \(\sum_j\alpha_j=1\). For a centered test vector \(v\), define the backward rows

\[
r_b=\alpha_b v,\qquad
r_j=\alpha_j v+B_j^*r_{j+1}\quad(1\le j<b),\qquad
B_j^*=(I+H M_j K)/2 .
\]

The adjoint is taken on the centered space. By substituting (1) and using \(z_0=0\),

\[
\left\langle v,\sum_{j=1}^b\alpha_j z_j\right\rangle
=\sum_{t=0}^{b-1}\sum_i \sqrt{w_i}\,e_t(i)(K r_{t+1})_i .
\tag{2}
\]

The weights of the original rectangular window are \(\alpha_j=d^{-1}\mathbf1_{a+1\le j\le b}\).

## Control of every time-coordinate input

For a centered row \(u\), the squared norm loss in an adjoint step obeys

\[
\|u\|^2-\|B_t^*u\|^2
=\|(I-B_t^*)u\|^2+
\frac12\left(\|J M_t K u\|^2+
              \sum_i e_t(i)^2 |(K u)_i|^2\right).
\tag{3}
\]

Indeed the parallelogram identity for \(u,H M_t K u\), followed by \(\|K u\|=\|u\|\), gives (3). First start an adjoint history with terminal value \(v\) at one time \(j\), let \(u_{t+1}^{(j)}=B_{t+1}^*\cdots B_{j-1}^*v\) for \(t<j\), and put \(u_{t+1}^{(j)}=0\) for \(t\ge j\). The weighted observation loss for that history sums to at most \(2\|v\|^2\) by telescoping (3). Set \(\beta_t=\sum_{j>t}\alpha_j\). Since \(r_{t+1}=\sum_{j>t}\alpha_j u_{t+1}^{(j)}\), apply convexity to \(r_{t+1}/\beta_t\) and sum to get

\[
\sum_{t:\beta_t>0}\frac{\|e_t K r_{t+1}\|^2}{\beta_t}\le 2\|v\|^2.
\tag{4}
\]

Consequently the part of the averaged state in (2) attributed to any set \(S\) of input pairs \((t,i)\) has squared norm at most \(2\sum_{(t,i)\in S}\beta_t w_i\), by Cauchy–Schwarz and duality. This is an additive decomposition using the fixed matrices from the actual orbit. It is valid for arbitrary sets of times and coordinates. For the original rectangular window, \(\beta_t=1\) up to \(t=a\), then \(\beta_t=(b-t)/d\). In particular:

- The contribution of all bulk inputs to the averaged state has squared norm at most \(2b(n-1)/(Tn)\le8\).
- For any \(m\) root input times, their combined contribution has squared norm at most \(2m\). In particular one can discard \(o(\sqrt T)\) such times at an \(o(T^{1/4})\) cost in norm.
- The last \(L\le d\) root input times have squared contribution at most \(L(L+1)/d\). Thus the entire final segment of \(L=o(T^{3/4})\) root inputs can be discarded at \(o(T^{1/4})\) norm cost.

These bounds also hold after projecting onto any of the observation subspaces. The uniform \(O(1)\) bulk bound includes the positive floor at all times, even times before \(a\).

## The remaining root estimate

Use the original delayed weights in (2). For \(\sigma=\pm1\), let \(\mathcal N_\sigma\) be the portion of the old near-zero space in \(\ker R_{\rm lo}\) from the [pooled comparison](delayed-window-pooled-complement.md#using-the-added-observations-only-on-the-near-zero-space). The argument below works for every subspace of the relevant favorable sector. The projection identity \(P_\sigma A_{\sigma,t}=\sigma P_\sigma z_{t+1}\) and the bulk bound give

\[
\left|\|\Pi_{\mathcal N_\sigma}g_\sigma\|-
\sup_{\substack{v\in\mathcal N_\sigma\\\|v\|=1}}
\left|\sum_{t=0}^{b-1}
      \frac{2}{\phi_t(0)}(K r_{t+1}(v))_0\right|\right|
\le\sqrt{2b(n-1)/(Tn)}.
\tag{5}
\]

For \(\mathcal N_\sigma=\{0\}\) set the supremum to zero. Thus the residual squared norm is \(o(\sqrt T)\) exactly when the signed root response in (5) is \(o(T^{1/4})\). This leaves the separately identified intermediate and observed coefficients to their own estimates.

Define the linear map \(\mathcal R:v\mapsto (2(Kr_{t+1}(v))_0/\phi_t(0))_{t<b}\). A stronger sufficient condition is

\[
\|\mathcal R|_{\mathcal N_\sigma}\|_{\rm op}^2=o(T^{-1/2}),
\tag{6}
\]

by Cauchy–Schwarz over the \(b\) root times. The same condition on the entire centered state space would give the whole-window energy bound by (2), the bulk bound, and the favorable energy comparison. Equation (4) alone gives the uniform bound \(2\) on the squared operator norm; it allows coherent addition over many times. Proving (5) at the target scale, or proving (6), still requires a prime estimate for the actual adjoint histories.

For the larger-height count in the absolute-height test, a uniform mass prefactor directly from the rectangular energy telescope is \(\sqrt{W+E(a)/(2d)}\), with \(W=\sum_i w_i\). Indeed Jensen on \(g_t=\sum_i\phi_t(i)/(2\sqrt n)\) bounds its window mean squared by \(W+(\|z_a\|^2-\|z_b\|^2)/(2d)\). Using this prefactor in place of \(\sqrt W\) preserves the larger-height orders and does not enter (1)–(6).

## Floating replay

The [checker](../../research/paley-delayed-root-response-check.py) forms the old spectral space at cutoff \(T^{-7/4}\), pools the front and back complements with lag \(T\), and computes the adjoint response on the numerical kernel of the resulting additional observation. It checks (2) against the direct projected state mean and the bulk and root norm bounds.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-root-response-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-root-response-check.py \
  --primes 12553 22769 --square-roots 47 67 97
```

At \(\kappa=1\), \(T\|\mathcal R|_{\mathcal N_\sigma}\|_{\rm op}^2\) ran from \(0.561\) to \(0.734\) over the two signs of the seven replayed primes. The root and bulk contributions reconstructed the projected state with a maximum coefficient residual below \(3\cdot10^{-15}\) across both runs. Selected squared norms for the plus sides are below. These are floating-point trajectory and subspace diagnostics.

| Field order | \(T\) | Root response gain squared times \(T\) | Root contribution squared norm | Bulk contribution squared norm |
| ---: | ---: | ---: | ---: | ---: |
| 1597 | 10 | 0.6440 | 2.4692 | 0.02851 |
| 8209 | 17 | 0.7044 | 2.7220 | 0.01576 |
| 22769 | 23 | 0.7337 | 2.8603 | 0.01184 |
| \(97^2\) | 17 | 1.3672 | 5.0889 | 0.04499 |
