# The stationary sign overlap of the credited receiver

The original positive-floor orbit has an exact squared-distance identity against the damped zero-floor state. Off the mark, its loss is the overlap of each activation with the opposite stationary sign. This controls terminal overlap and identifies which coordinates can still contribute at critical scale. The deductions await independent review.

## Exact loss and terminal speeds

Use \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), \(\tau=1/T\), and \(c=1/b\). Write \(W_i^\tau\) for the original floors, with \(W_0^\tau=W_0^0=1\) and \(W_i^\tau=\tau/n\), \(W_i^0=0\) off the mark. Let \(\Phi_i^\tau(x)=\sqrt{x_i^2+4W_i^\tau}\), \(G_\tau(x)=(x+K\Phi^\tau(x))/2\), and \(z_{t+1}=G_\tau(z_t)\) with \(z_0=0\). The damped comparison state solves \(w=(1+2c)^{-1}K\Phi^0(w)\), so \(G_0(w)=(1+c)w\). Put \(v_t=z_{t+1}-z_t\), \(E=\|w\|^2\), \(M=1+E\), \(j=\mathbf1/\sqrt n\), \(g_t=\langle j,\Phi^\tau(z_t)\rangle/2\), and \(g_w=\langle j,\Phi^0(w)\rangle/2\).

Define the mixed-floor loss
\[
 L_t=\sum_i\left(\Phi_i^\tau(z_t)\Phi_i^0(w)-z_t(i)w_i-4\sqrt{W_i^\tau W_i^0}\right)\ge0.
\]
Each summand is nonnegative by Cauchy–Schwarz in two dimensions. With \(A_{\pm,t}=(\Phi^\tau(z_t)\pm z_t)/2\), the off-mark contribution is exactly
\[
 2\langle w_+^{\rm bulk},A_{-,t}\rangle+2\langle w_-^{\rm bulk},A_{+,t}\rangle.
\]
Here \(w_\pm^{\rm bulk}\) are the nonnegative positive and negative parts with the marked coordinate set to zero. The two squared norms of the sum and difference of \(z_t-w\) and \(K(\Phi^\tau(z_t)-\Phi^0(w))\), divided by four, give
\[
 \|z_{t+1}-(1+c)w\|^2+\|v_t-cw\|^2+2(g_t-g_w)^2+L_t
 =\|z_t-w\|^2+2\tau(1-1/n).                                      \tag{1}
\]
This uses \(K^2=I-jj^{\mathsf T}\) and the identity \(\|\Phi^\tau(z_t)-\Phi^0(w)\|^2=\|z_t-w\|^2+4\tau(1-1/n)-2L_t\).

By (1) and the triangle inequality, \(\|z_t-w\|\le \sqrt{E+2t\tau}+tc\sqrt E\). The induction uses \(\sqrt{(x+y)^2+s}\le\sqrt{x^2+s}+y\) for \(x,y,s\ge0\). In particular \(\max_{t\le b}\|z_t\|=O(\sqrt M)\). Replacing \((1+c)w\) by \(w\) in (1) costs \(O(cM)\) per step in the squared distance. Telescoping gives
\[
 \sum_{t<b}\big(\|v_t-cw\|^2+2(g_t-g_w)^2+L_t\big)=O(M),\qquad
 \sum_{t<b}\|v_t\|^2=O(M).                                         \tag{2}
\]
The map \(G_\tau\) is nonexpansive, so \(\|v_t\|\) is nonincreasing. Thus \(\|v_t\|=O(\sqrt{M/T})\) for \(b/2\le t<b\).

## A restriction on a positive-dominant subsequence

Both activations are 1-Lipschitz in the state. On a terminal suffix of length \(\ell\le b/2\), where \(1\le\ell\), Cauchy–Schwarz and the speed bound give
\[
 \langle w_+^{\rm bulk},A_{-,b}\rangle
 \le \frac1\ell\sum_{t=b-\ell}^{b-1}\langle w_+^{\rm bulk},A_{-,t}\rangle
     +\frac{\ell+1}{2}\|w_+^{\rm bulk}\|\|v_{b-\ell}\|
 =O(M/\ell+M\ell/\sqrt T).                                         \tag{3}
\]
The same bound holds with the signs exchanged. Taking \(\ell=\lfloor T^{1/4}\rfloor\) bounds both overlaps by \(O(MT^{-1/4})\).

Keep the original credit \(C_i=\sum_{a<t<b}A_{+,t}(i)\) and define, off the mark,
\[
 B_\eta(i)=[(-z_b(i))_+-|z_a(i)|-C_i-\eta d/\sqrt n]_+ .             \tag{4}
\]
Set \(B_\eta(0)=0\). The [tail reduction in the R220 audit](../../research/gpt-isolated-audit-220.md) uses zero-floor endpoints and this same positive-floor credit. Applying (1) with an undamped zero-floor trajectory as the moving comparison gives distance squared at most \(2t\tau\) between equal-time endpoints. Consequently the replacement changes (4) by \(O(1)\) in norm and preserves the \(o(\sqrt T)\) squared-norm target for each fixed \(\eta>0\).

Since \(0\le B_\eta\le A_{-,b}\) off the mark, (3) gives
\[
 \langle B_\eta,w_+^{\rm bulk}\rangle=O(MT^{-1/4}).                 \tag{5}
\]
In particular, consider the critical positive-dominant branch of the [two-sign reduction](delayed-window-intermediate-root.md#a-two-sign-obstruction-to-a-balanced-failure) under both damping estimates \(\mathcal D_\pm=O(T^{-1})\). This branch has \(E=O(\sqrt T)\) and \(\|w_-^{\rm bulk}\|^2=O(T^{1/4})\). On the stationary positive sites use \(\min(B_\eta,w_+)^2\le B_\eta w_+\), and on the negative sites use \(\min(B_\eta,w_-)^2\le w_-^2\). Then
\[
 \big\|B_\eta-[B_\eta-|w|]_+\big\|^2=O(T^{1/4}).                    \tag{6}
\]
Thus a critical tail in this branch is equivalent to a critical excess above the local stationary amplitude. Its squared norm changes by at most \(O(T^{3/8})\). Also, for every fixed \(\epsilon>0\), the part of its squared mass on \(\{|w|\ge\epsilon B_\eta,\ B_\eta>0\}\) is \(O_\epsilon(T^{1/4})\), by (6).

## Negative occupation on the actual receiver

Write \(S=\{B_\eta>0\}\). For fixed \(\eta>0\), \(|S|=O_\eta(Mn/T^2)\) since \((-z_b)_+>\eta d/\sqrt n\) there. The same pointwise condition gives \(\|\mathbf1_S C\|^2=O(M)\) and hence \(\sum_{a<t<b}\|\mathbf1_S A_{+,t}\|^2=O(M)\). Suppose \(M=O(\sqrt T)\) and \(\|B_\eta\|^2\ge c_0\sqrt T\). The suffix speed bound implies
\[
 \|\mathbf1_S A_{-,b-h}\|\ge\|B_\eta\|-O(h\sqrt{M/T})
 \qquad (0\le h\le b/2).
\]
For a sufficiently small constant \(c_1>0\) depending on \(c_0\) and the energy bound, the squared negative occupation over \(1\le h\le c_1\sqrt T\) is \(\gg T\). This uses times in the charged interval for large \(T\). In the positive-dominant branch, the same lower bound holds upon restricting to \(S\cap\{|w|<\epsilon B_\eta\}\) for any fixed \(\epsilon>0\), by (6). The squared positive occupation over the full charged interval on this smaller receiver is still \(O(\sqrt T)\).

## A negative-sector test on that receiver

In the positive-dominant branch let \(F=B_\eta\mathbf1_{\{|w|<\epsilon B_\eta\}}\) and put \(L=\lfloor c_1\sqrt T\rfloor\). Use the suffix average \(N=L^{-1}\sum_{h=1}^L A_{-,b-h}\). The same speed argument now tests every term against the **same** receiver. It gives
\[
 \langle F,N\rangle\ge\|F\|^2-\frac{L+1}{2}\|F\|\|v_{b-L}\|\gg\sqrt T .  \tag{7}
\]
Also \(\langle w_+^{\rm bulk},N\rangle=O(M/L)=O(1)\) by (2). Let \(P_\pm=(I-J\pm K)/2\). Since \(P_+v_t=P_+A_{-,t}\),
\[
 \|P_+ N\|\le\frac{\|z_b-z_{b-L}\|}{L}\le\|v_{b-L}\|=O(T^{-1/4}).
\]
The suffix average of \(g_t\) is \(O(1)\), by (2) and \(g_w^2=1-(c+c^2)E\le1\). Since \(\langle N,j\rangle\) is this average and \(\langle F,j\rangle\le\|F\|\sqrt{|S|/n}=O_\eta(T^{-1/2})\), it follows that
\[
 \langle F,-K N\rangle=\langle F,N\rangle+O(1)\gg\sqrt T .           \tag{8}
\]
The stationary negative activation \(N_w=(\Phi^0(w)-w)/2\) has norm \(O(T^{1/8})\) in this branch, including the bounded marked coordinate. Its entire pairing with \(F\) through \(K\) is \(O(T^{3/8})\). Thus (8) also holds with the signed input \(N-N_w\). This identifies a necessary negative-sector pairing for a critical failure in the positive-dominant branch. The receiver is selected by the original credit, and the test uses the actual suffix on which it persists.

The prime-uniform exclusion of (8) remains open. On the negative-dominant stationary branch, (5) still holds and the stationary negative activation may contribute at the critical scale. The uniform damping estimates and the ordered nonzero-frequency Jacobi step also remain open.

## Finite replay

The [checker](../../research/paley-delayed-stationary-phase-credit-check.py) tests (1), (3), the finite min inequality used in (6), and the signed pairing identity in (8) with \(F=B_\eta\) and \(L=\lfloor\sqrt T\rfloor\). At \(\eta=0.005\) the maximum residual in (1) was below \(4.6\cdot10^{-12}\) on four primes through \(1000033\) and both signs of the three squares \(31^2,127^2,313^2\). The credited energy at \(313^2\) was about \(0.00081\) in the forward sign and \(9.50\) in the reverse sign. These comparisons are floating-point diagnostics.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-stationary-phase-credit-check.py \
  --primes 997 12553 100049 1000033 --square-roots 31 127 313
```
