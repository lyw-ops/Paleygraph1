# Full-credit sign and threshold-independent directional transport

This draft continues the [single-sign lag estimate](delayed-window-directional-negative-lags.md#both-directions-come-from-the-same-nonnegative-exterior-input). One source array can be used for every receiver threshold. Its whole-window mean has a definite negative margin on the receiver up to a small endpoint error. This gives the desired-size descending bound for cyclic source windows missing \(o(\sqrt T)\) charged times. The kinetic test still needs windows of length comparable to \(\sqrt T\).

## One source for all thresholds

Use \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(\tau=1/T\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(d=b-a\). The orbit starts at zero with root floor one and bulk floor \(\tau/n\). Write \(z_t=z_t^\tau\), \(v_t=z_{t+1}-z_t\), \(A_{\pm,t}=A_{\pm,t}^\tau\), and \(C=\sum_{s=a+1}^{b-1}A_{+,s}\). Set \(x_i=(-z_b(i))_+\), \(q=d/\sqrt n\), and
\[
B_{\eta,i}=(x_i-|z_a(i)|-C_i-\eta q)_+,\qquad S_\eta=\{i\ne0:B_{\eta,i}>0\}.
\]
The weight is \(m_{\eta,i}=B_{\eta,i}/(x_i+z_a(i))\) on \(S_\eta\) and zero elsewhere. Let \(S_0\) use this same formula with threshold zero, so \(S_\eta\subseteq S_0\) and \(C_i\le x_i\) on \(S_0\). Use counting norms, \(J\) for spatial constant projection, and \(P_-=(I-J-K)/2\). Put \(\mathcal M=1+\max_{t\le b}\|z_t\|^2\).

Let \(D=d-1\). Arrange the charged times \(a+1,\ldots,b-1\) on a cycle of length \(D\), and let \(U_{j,h}\) be the sum of the \(h\) consecutive \(A_+\)'s beginning at cyclic position \(j\), with \(0\le j<D\). For \(1\le h\le D\),
\[
0\le U_{j,h}(i)\le C_i,\qquad \sum_{j=0}^{D-1} U_{j,h}=h C.
\tag{1}
\]
For the original nonwrapping starts, \(j=t-a\) and \(U_{j,h}=\sum_{s=t+1}^{t+h}A_{+,s}\). Hence
\[
\sum_j\|\mathbf1_{S_0}U_{j,h}\|^2
\le h\|C\mathbf1_{S_0}\|^2\le h\mathcal M .
\tag{2}
\]
At critical total energy \(\mathcal M=O(\sqrt T)\) and \(h\asymp\sqrt T\), this allows changing the source \(\mathbf1_{S_\eta^c}U_{j,h}\) to either \(U_{j,h}\) or \(\mathbf1_{S_0^c}U_{j,h}\) with \(O(T)\) squared output error for every \(m_\eta\), using \(\|K\|\le1\). This fixes the input before choosing the threshold.

The lag estimate also admits a threshold-uniform version using the full projection. Let \(N_t^0=(-z_t^0)_+\) for the zero-bulk-floor orbit, from the same zero start. On \(S_\eta\), \(N_t^0\) and \(A_{-,t}\) differ by \(O(1)\) in counting norm by the cross-floor comparison. The exact identity \(P_-\Delta_h A_{-,t}=P_-U_{t-a,h}\), and the opposite-sector and constant error bound (2) in the [directional lag draft](delayed-window-directional-negative-lags.md#both-directions-come-from-the-same-nonnegative-exterior-input), therefore give
\[
\sum_{t=a}^{b-h-1}\|\Delta_h N_t^0-P_-U_{t-a,h}\|_{m_\eta}^2=O(T)
\tag{3}
\]
uniformly over \(\eta\ge0\). For a wrapping sum, \(P_-U_{j,h}\) is a sum of two endpoint differences of \(P_-A_-\), so its squared norm is \(O(\mathcal M)\). The \(h-1\) wrapping starts cost \(O(h\mathcal M)=O(T)\) at the kinetic scale.

By the Lipschitz property of positive parts and Cauchy–Schwarz in (3),
\[
D_{h,-}=\sum_{j=0}^{D-1}\|(-P_-U_{j,h})_+\|_{m_\eta}^2+O(T^{5/4})
\tag{4}
\]
under the critical energy hypothesis and \(h\asymp\sqrt T\). Here \(D_{h,-}\) is the actual descending zero-floor lag sum of the directional lag draft. The error in (4) is uniform over all \(\eta\ge0\). If \(\eta\ge\eta_0>0\), one may use \((KU_{j,h}/2)_+\) in (4) at the same error. For nonwrapping starts this follows from (2) and the exterior comparison, whose constant-sector term is uniformly bounded for \(\eta\ge\eta_0\). For wrapping starts use \(KU=U-JU-2P_-U\) on \(S_\eta\), \(U_i\le C_i\), and nonnegativity of \(JU\) to obtain an \(O(h\mathcal M)\) bound on the positive output.

In particular the leading term in (4) has the form \(\sum_i m_{\eta,i}W_i(h)\) with \(W_i(h)=\sum_j(-P_-U_{j,h}(i))_+^2\) independent of \(\eta\). It is a nonnegative decreasing convex piecewise linear function of \(\eta\), since each nonzero mask is a constant times a positive-part affine function of \(\eta\). The descending energies on all higher thresholds are bounded by the frozen-source estimate at any single lower fixed threshold, up to the quoted error.

There are two source deletion bounds using only the actual full credit. For any set \(E\) of input coordinates,
\[
\sum_j\|K(\mathbf1_E U_{j,h})\|_{m_\eta}^2
\le \min\left\{
h\|C\mathbf1_E\|^2,\ 
\frac{p}{n}\frac{|S_\eta|}{n}\,h\left(\sum_{i\in E}C_i\right)^2
\right\}.
\tag{4a}
\]
The first bound follows from (1) coordinatewise, then contraction. For the second, use \(|K_{ki}|\le\sqrt p/n\), the nonnegative scalar values \(\sum_{i\in E}U_{j,h}(i)\le\sum_{i\in E}C_i\), and their exact total \(h\sum_{i\in E}C_i\). At critical energy and \(h\asymp\sqrt T\), one may delete any \(E\) with \(\|C\mathbf1_E\|^2=o(T)\) or \(\sum_{i\in E}C_i=o(T^{5/4})\) at \(o(T^{3/2})\) squared-array cost. The set may be chosen from the full orbit. In particular this permits a cutoff based on cumulative credit instead of the support size at each individual time.

## The exact margin for the complete positive credit

Let \(g_s=n^{-1/2}\sum_i A_{+,s}(i)=n^{-1/2}\sum_i A_{-,s}(i)\). The formula for the complete credit is
\[
KC=C-JC-2(A_{-,b-1}-A_{-,a})
+2P_+(v_{b-1}-v_a)+2(g_{b-1}-g_a)j,\qquad j=\mathbf1/\sqrt n .
\tag{5}
\]
Indeed \(P_-C=P_-(A_{-,b-1}-A_{-,a})\), \(P_+A_{-,t}=P_+v_t\), and \(J A_{-,t}=g_tj\). The constant contribution on the right is nonpositive for all sufficiently large eligible orders. The floor gives \(g_s\ge(1-1/n)/\sqrt T+1/\sqrt n\) at every time, whereas \(\|z_s\|^2\le2(1+\tau)s\) implies \(g_{b-1}\le(\sqrt 2+o(1))\sqrt T\). Thus \(\sum_{s=a+1}^{b-1}g_s-2(g_{b-1}-g_a)\ge(4-2\sqrt 2+o(1))\sqrt T\).

Off the root, \(A_{-,a}\le|z_a|+\sqrt{\tau/n}\) and \(A_{-,b}\ge x\). Also \(|A_{-,b}-A_{-,b-1}|\le|v_{b-1}|\) pointwise. On \(S_\eta\), \(x-|z_a|=C+B_\eta+\eta q\). Applying these facts to (5) gives the quantitative sign bound
\[
\boxed{\quad
(K C)_i\le -2B_{\eta,i}-C_i-2\eta q+e_i\qquad(i\in S_\eta),\qquad
\|e\|=O(T^{-1/8}).
\quad}
\tag{6}
\]
Here one can take \(e_i=2|v_{b-1}(i)|+2|(P_+(v_{b-1}-v_a))(i)|+2\sqrt{\tau/n}\) off the root. The norm estimate follows from the [uniform speed bound](delayed-window-terminal-occupation.md#%E6%9C%AB%E7%AB%AF%E9%80%9F%E5%BA%A6), \(a\asymp\sqrt T\), and \(\tau=1/T\). Neither (5) nor (6) uses the critical total-energy hypothesis.

Thus the constant time component of \(KU_{j,h}\) is \((h/D)KC\), with the one-sided margin (6). Substituting \(KU_{j,h}-hKC/D\) for \(KU_{j,h}\) and retaining the negative baseline \(-(h/D)(2B_\eta+C+2\eta q)\) gives an upper bound for the positive output up to the stated endpoint error. At \(h\asymp\sqrt T\) the unresolved part is the variation about this mean.

## A proved range for almost-full source windows

Let \(h=D-\ell\) where \(\ell=o(\sqrt T)\), including \(\ell=0\). For a fixed \(\eta>0\) and \(\mathcal M=O(\sqrt T)\), the full cyclic sources obey
\[
\sum_{j=0}^{D-1}\|(KU_{j,D-\ell})_+\|_{m_\eta}^2
\ll_\eta T^{3/4}+T\ell+\ell^2T^{-1/2}
=o(T^{3/2}).
\tag{7}
\]
To prove this write the source as \(C-V_j\) for its complementary block of length \(\ell\). By (6) the complete-credit term contributes \(O(DT^{-1/4})\). For \(KV_j\) use \(KV_j=V_j-JV_j-2P_-V_j\) on the receiver. The inside term costs \(O(\ell\mathcal M)\) by (2), and the constant term costs \(O_\eta((|S_\eta|/n)\ell^2 T)=O_\eta(\ell^2T^{-1/2})\). The latter follows from \(\sum g_s^2=O(T)\) and each time occurring exactly \(\ell\) times in the blocks. On a nonwrapping start, \(P_-V_j\) is a negative activation difference at lag \(\ell\). Nonexpansiveness and the scalar Lipschitz bound give its squared norm at most \(\|z_\ell\|^2=O(\ell)\). Each of the at most \(\ell-1\) wrapping starts costs \(O(\mathcal M)\) by splitting at the boundary. These estimates give (7) by the positive-part triangle inequality.

The sign margin, the frozen threshold test, and (7) do not bound the positive fluctuations of the \(\sqrt T\)-length source. That estimate, the signed receiver curvature, and the excess negative occupation remain open. The deductions await independent review.

## A prescribed sequence separating the two lag lengths

The mean margin alone allows a critical short-window output, even for a smooth nonnegative source using the genuine prime Paley \(K\). Take the order-two frequency \(r=n/2\), \(S=\{r\}\), \(k=K e_r\), and prescribe
\[
A_s=\mathbf1_{S^c}\left(j+
\left[-T^{-3/4}+T^{-1/4}\cos(2\pi l s/D)\right]k\right),
\qquad l=\lfloor\sqrt T/8\rfloor,\quad 0\le s<D .
\]
These are even and nonnegative for large \(p\) by \(|k_i|\le\sqrt p/n\). Their normalized mass \(\langle j,A_s\rangle\) tends uniformly to one, and their squared temporal second differences sum to \(O(T^{-3/2})\), since the angular frequency is \(O(T^{-1/2})\). At \(r\), the complete credit has \(K\)-image \(-(1+o(1))D T^{-3/4}\), using \(Kk=e_r-J e_r\) and the negligible correction from erasing \(r\). It has negative size \(\asymp T^{1/4}\).

For fixed \(0<\alpha\le1\) and \(h=2\lfloor\alpha\sqrt T\rfloor+1\), the cyclic \(h\)-term cosine sum has amplitude comparable to \(h\). This follows from the finite geometric sum and \(hl/D\) bounded away from one. The phases at the \(D\) starts have \(D/\gcd(D,l)\to\infty\) distinct equally spaced values, so a positive proportion have cosine at least \(1/2\). The Paley image of the short source is therefore positive of size \(\asymp hT^{-1/4}\) at \(r\) on that proportion of starts. Its squared positive output sums to \(\asymp T^{3/2}\). This prescribed sequence tests the proposed use of a full-credit margin and source smoothness. Its rows are specified without the nonlinear orbit, and the receiver in the construction is fixed.

## Finite replay

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-full-credit-sign-check.py \
  5 997 12553 22769 100049 1000033 --through 10000
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-full-credit-sign-check.py \
  --through 10000 --alpha 0.2
```

The replay checks the complete-credit margin using the actual endpoint and constant terms, and checks the cyclic sum of transported sources against \(hKC\). It evaluated the short full and exterior sources and the almost-full source omitting \(\max(1,\lfloor T^{1/4}\rfloor)\) charged times at six primes through \(1{,}000{,}033\). The five nonempty receivers at \(\eta=0.005\) had zero computed positive energy in all three readings. Their largest cyclic mean identity residual was below \(4.7\cdot10^{-14}\).

The two scans each cover all 609 target primes through 10,000, including 604 with a nonempty zero-threshold receiver. For each prime and original nonwrapping start, they test all distinct positive threshold masks. In decreasing terminal score order, the deleted input is a prefix of the ordered indices. On these receiver indices the computed exterior output is \(KU\) minus the corresponding prefix of the exact cyclic multiplier row applied to \(U\), using the even symmetry in the half-vector representation. The maximal candidate in each case is cross-checked by applying \(K\) to the explicitly masked source.

The largest exterior output over all scanned times and thresholds was approximately \(-0.0347233\) for \(\alpha=1/2\) at \(p=5813\) and \(-0.00637868\) for \(\alpha=1/5\) at \(p=9497\). Both scans are floating point. They narrow the sign test at the measured sizes while leaving the growing-lag prime estimate open.
