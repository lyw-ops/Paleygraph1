**The two lanes leave different prime estimates open.** The clipped-prefix estimate implies \(E_{4T}=o(\sqrt T)\). The full-horizon budget implies that bound **and** controls three accumulated nonnegative terms. The embedded reductions establish neither an implication from one unpaid estimate to the other nor an identity between them.

Both lanes use \(p\to\infty\) through primes \(p\equiv1\pmod4\), with \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and \(b=4T\). Both start at \(x_0=0\) and use the original \(K\) and full soft mark at every update. Reversing \(K\) negates \(x_t\) and preserves both target observables.

### Clipped prime prefix

With \(a=\lceil T^{3/4}\rceil\) and \(\lambda^2=T/n\), the unpaid estimate is
\[
Q_\lambda=\frac n{a+1}\sum_{t=0}^{a}\sum_i
x_t(i)^2\min\{x_t(i)^2,\lambda^2\}=o(\sqrt T).
\]
An equivalent one-sided estimate is \(\limsup B_{\rm keep}/\sqrt T\le0\). Here the deletion acts only on the tested convolution. The receiver remains \(\psi_\lambda(x_{t+1})\) from the full orbit. The direction back to \(Q_\lambda\) follows from \(B_{\rm keep}\ge Q_\lambda/2-O(Q_\lambda^{3/4})\), absorbing the error into \(Q_\lambda/4+O(1)\). The upper bound in (2) gives the forward direction.

A second equivalent estimate is the signed contraction
\[
D_\lambda=\sum_{I\ {\rm ordered,\ distinct}}M_IW_{[0,a)}(I)-A H_t=o(\sqrt T),
\]
with the **exact** high-output subtraction. The \(p^{3/2}\) obstruction is the size of the tuplewise absolute majorant. It gives no lower bound for \(D_\lambda\). The separate lower bound \(Q_\lambda\gg T\) uses the subfield annihilator at square orders \(q=\rho^2\).

### Full-horizon signed marked budget

The unpaid estimate is \(\limsup S_b/\sqrt T\le0\), where \(S_b=\sum_{t=0}^{b-1}(r_t-2\mu_t)\). Writing \(a_{\rm mark}=\langle Ke_0,F^\circ\rangle\) to distinguish this scalar from the prefix length, the equivalent inequality is
\[
W_G+\frac b4a_{\rm mark}^2\le B+o(\sqrt T),
\qquad B=b\sum_{i\ne0}P_iN_i .
\]
Here \(F\) averages all \(b\) activations, \(H\) weights them geometrically toward the endpoint, and \(W_G\) sums \(F_iH_i\) where both exceed \(G/\sqrt n\), with \(G=\log(2+T)\). The credit \(B\) includes **all** off-mark sites. Equivalence follows from the two-sided \(O(G^2)\) error in (3) and the positive upper and lower bounds on \(4/D\).

### Where the implications stop

The prefix lane gives \(E_b\ll1+Q_\lambda+T^{1/3}Q_\lambda^{1/3}\). To see exactly what remains if that lane succeeds, use the full-horizon identity
\[
S_b+J=\frac{E_b+V_b}{2}
+\sum_{t<b}(1-\mu_t)^2+\sum_{t<b}(\phi_t(0)-2),
\qquad J=O(\log(2+T)).
\]
**Conditional on the prefix estimate**, the budget upper limit is therefore equivalent to
\[
\frac{V_b}{2}+\sum_{t<b}(1-\mu_t)^2+\sum_{t<b}(\phi_t(0)-2)
=o(\sqrt T).
\]
The prefix transfer supplies no such bound. In the other direction, nonnegativity makes the budget upper limit sufficient to control each term in the identity, including \(E_b\). The identity supplies no upper bound for the clipped spatial moment on states \(0,\ldots,a\).

### High-risk checks for stage two

- **Prefix endpoints and deletion.** Match states \(1,\ldots,a\) to steps \(0,\ldots,a-1\), keeping denominator \(a+1\). Check the negative terminal potential in the convexity telescope, the \(O(Q_\lambda^{3/4})\) mark cost, and the absolute **mass** cap \(1/2\). The deletion count uses a fixed threshold for each fixed \(L\) before taking \(p\to\infty\). It yields \(|S_p|/\sqrt n\to\infty\) without a specified power gain.
- **Four-column algebra and scaling.** Check the ordered-tuple multiplicity \(24\), the centered entry \(w_t(0)\), the external factor \(n\), and the sign of \(H_t\). The lower witness for \(\sum_I|W_L(I)|\) needs one fixed bounded product after time averaging. The return from \(D_\lambda\) to \(C_\lambda\) needs the \(C_\lambda^{2/3}+(a/T)C_\lambda\) error and \(a/T\to0\).
- **Energy transfer.** Check the choice of a single good \(r\) in the middle of the prefix and uniformity in \(a\le c\le b\) before maximizing. At the claimed scale, \(T^{1/3}Q_\lambda^{1/3}=o(\sqrt T)\) requires little‑\(o\) in the prefix hypothesis.
- **Full-budget algebra.** Check \(KF=X+2x_b/b\), the missing constant mode in \(K^2\), the minus sign on \(B\), and the endpoint \(J\). The exact marked term is \(bX(0)^2/4\), the square of a **signed mean**. Replacing it by \(ba_{\rm mark}^2/4\) incurs an error. The \(O(G^2)\) cutoff error must hold uniformly while retaining the full credit \(B\).

The texts report interval enclosures with \(D_\lambda>0\) at \(p=37\) and \(S_b>0\) at \(p=209953\). Each refutes its respective *every-prime* nonpositivity claim. Neither refutes the corresponding asymptotic estimate. The paired prime/square screens are finite floating-point diagnostics.
