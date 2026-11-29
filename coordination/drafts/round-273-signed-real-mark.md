# A signed real-shift mark in the unaugmented compression

Post-dispatch calculation pending independent review. Use the original critical prime comparison and the cold endpoint \(x_b\), outgoing velocity \(\delta_b\), actual negative bulk \(N\), and original hinge \(v\). Keep the entire nonnegative debit
\[
 B=\theta\|v\|_1+\sum_{k\in I}\langle c_k,v\rangle+\langle |x_a|,v\rangle .
\]
Write \(f_N=P_N\phi^0(x_b)\), \(c_-=(\phi^0(x_b)(0)-x_b(0))/2\), \(q=Q_ce_0\), \(A_n=P_N|_{\operatorname{ran}Q_c}\), \(C_c=A_nA_n^*\), \(F_c=A_n^*A_n\), \(b_e=A_nq\). The inherited actual prime mark bound gives \(c_-\asymp1\), and \(\|f_N\|\ll T^{1/4}\), \(\|\delta_b\|\ll T^{-1/4}\).

For the real shift \(\lambda=G^2/T\), put \(R_\lambda=(C_c+\lambda I)^{-1}\) on \(N\), and
\[
 \beta_\lambda=\langle b_e,R_\lambda v\rangle,\qquad
 d_\lambda=\langle q,(F_c+\lambda I)^{-1}q\rangle.
\]
The *whole* signed decision can be scored by
\[
 H=\lambda\langle f_N,R_\lambda v\rangle
        -c_-\beta_\lambda-B+O(T^{1/4}/G).                \tag{1}
\]
This representation uses the true unaugmented compression and a single signed real term with the actual mark. The original mark coefficient is positive.

In fact the genuine negative terminal activation is \(u_-=f_N+c_-e_0\), and \(Q_cu_-=Q_c\delta_b\) from the cold midpoint identity. Thus \(A_n^*f_N=Q_c\delta_b-c_-q\). Since \(v\) is zero at the mark and supported on \(N\), \(H+B=\langle f_N,v\rangle\). Apply \(I=\lambda R_\lambda+C_c R_\lambda\) to \(v\) and use the last activation identity to obtain the two displayed terms and the exact remainder \(\langle Q_c\delta_b,A_n^*R_\lambda v\rangle\). The norm of the transfer \(A_n^* R_\lambda\) is at most \(1/(2\sqrt\lambda)\).

## Separate frequency intervals

For a spectral interval \(J\subset[0,1]\) use \(P_J=\mathbf1_J(C_c)\). In (1), keep just \(P_{[0,G^3/T)}v\) in the first term. Its upper complement costs \(O(T^{1/4}/G)\) since \(\lambda/(\lambda+s)\le G^{-1}\) for \(s\ge G^3/T\). In the marked term, keep
\[
      \beta_{\rm mid}
      =\langle b_e,R_\lambda P_{(T^{-3/2}G^2,\,T^{-1/2}G^2)}v\rangle .
\]
Below or at the lower endpoint, \(\|A_n^* R_\lambda P_J\|\le\sqrt{\sup J}/\lambda\); above or at the upper endpoint it is at most \(1/\sqrt{\inf J}\). Both tails therefore cost \(O(T^{1/4}/G)\). In particular the marked term has no exact zero atom. The ordinary term retains its exact zero contribution. These are cuts on one real-shift diagnostic, and \(\lambda\) is distinct from all shifts in the unchanged R272 Schur solve.

## The actual normalization in the mark test

The positive resolvent of \(\widetilde C_c=P_{N\cup\{0\}}Q_cP_{N\cup\{0\}}\), tested with the original \(v(0)=0\), obeys the exact block identity
\[
 \lambda\langle v,(\widetilde C_c+\lambda I)^{-1}v\rangle
  =\lambda\langle v,R_\lambda v\rangle+\frac{\beta_\lambda^2}{1+d_\lambda}.
\]
The real mark denominator is \(\lambda(1+d_\lambda)\) before multiplication by \(\lambda\), by the singular-value identity \(I-A_n^*R_\lambda A_n=\lambda(F_c+\lambda I)^{-1}\). From \(c_-q=Q_c\delta_b-A_n^*f_N\),
\[
 \sqrt{d_\lambda}\le c_-^{-1}
      \left(\lambda^{-1/2}\|\delta_b\|+\|f_N\|\right)\ll T^{1/4}.
\]
Also \(|\beta_\lambda|\le\sqrt{d_\lambda}\), by the spectral multiplier \(\sqrt{s}/(s+\lambda)\le1/\sqrt{s+\lambda}\) on \(F_c\).

Define \(a_\lambda=(\lambda\langle v,R_\lambda v\rangle)^{1/2}\). The first term of (1) is bounded by \(\|f_N\|a_\lambda\). Thus it suffices to prove \(a_\lambda\to0\) and \([-\beta_\lambda]_+/\sqrt{1+d_\lambda}\to0\) for the genuine critical class, or a signed joint bound in (1) with the full debit. More generally the first of these two hypotheses can be replaced by \([\lambda\langle f_N,R_\lambda v\rangle-B]_+=o(T^{1/4})\). On a decision-scale failing sequence with this latter bulk payment, (1) forces \(-\beta_\lambda\gg T^{1/4}\) and consequently \(d_\lambda\asymp\sqrt T\). This identifies the sign of the mark contribution on that branch of a failure. A prime-uniform estimate for either condition remains open.

An in-memory augmentation of the [R271 outward replay](../../research/paley-271-schur-terminal-activation-check.py) tested the real-shift block formula, the exact signed remainder before bounding it, and the transfer norm bound at \(p=53,181\) with \(\eta=119/1000\), and \(p=97,389\) with \(\eta=1/200\). The normalized signed overlaps \(\beta_\lambda/\sqrt{1+d_\lambda}\) are enclosed near \(-0.1780311,-0.0901193,-0.1008479,-0.1139959\), respectively. Each has strictly negative sign at its finite input. Both new equalities were checked using the actual cold and warm trajectories. No limiting claim follows from these samples.
