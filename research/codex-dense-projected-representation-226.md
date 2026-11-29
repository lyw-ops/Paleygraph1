# Matching the dense coefficient scale without constructing a new competitor

Use the actual R226 projected source \(Pq=m(u-j)-cPe_0\), with \(c=1+mx\), \(j=\mathbf1/\sqrt n\), and counting convolution on the row group. Set \(\mu=u/\sqrt n\), a probability row, and suppose \(\rho=m\sqrt n/c<1\). For every already feasible same-sector \(w\ge0\) of mass \(\sqrt n\), define
\[
 t=c^{-1}\sum_{k\ge0}\rho^k\,\mu^{*k}*w .
\]
The geometric series converges in counting first norm, is nonnegative, preserves the sector, and is even if \(w\) is even. Its mass is \(\sqrt n/(c-m\sqrt n)\) and \(Jt=j/(c-m\sqrt n)\). Counting convolution gives \(t*Pe_0=Pt=t-Jt\) and \(t*j=\sqrt n Jt\). Hence
\[
 t*Pq=-(cI-m\sqrt n C_\mu)t+(c-m\sqrt n)Jt=j-w
\]
where \(C_\mu z=\mu*z\). This is a representation with no sparsity constraint, not a claim that every coefficient is nonzero.

If \(F(D)=o(T^{-1/2})\) at a later fixed \(D>d\), then \(m\sqrt n=o(1)\) by the exact slope and secant. The representation has total variation \((1+o(1))\sqrt n\). For a feasible high-mark row this matches the order of the R226 lower bound. Thus controlling only the total variation of an unrestricted representation cannot obstruct existence. The formula assumes a feasible row already exists and gives no low-leakage or low-energy competitor. The isolated reviewer checked the normalization independently.
