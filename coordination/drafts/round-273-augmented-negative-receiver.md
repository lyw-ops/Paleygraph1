# A single compression test for the low pencil receiver

Post-dispatch calculation pending independent review. This is a second form of the [low pencil transfer](round-272-low-pencil-negative-compression.md). Use the same actual \(K,C=KPMP,R=I-C,S_o=(R^2)^*R^2,N,v,w,h\). Include the actual marked site in the compression domain by taking \(\widetilde N=N\cup\{0\}\) and \(\widetilde C_c=P_{\widetilde N}Q_cP_{\widetilde N}\) with \(Q_c=(P+K)/2\). The receiver \(v\) keeps its original zero value at the mark. This operator is used for a sufficient test on \(v\) while the mean and the Schur solve retain their actual definitions.

With \(P_r=\mathbf1_{[0,r^2]}(S_o)\) on \(j^\perp\), the estimate for \(0<r,\lambda\le1\) is
\[
 \|P_rw\|\ll\|\mathbf1_{[0,\lambda]}(\widetilde C_c)v\|
                           +\sqrt{r/\lambda}.            \tag{1}
\]
In particular the marked direction need not be estimated separately when the compression includes that coordinate.

Take \(y=P_rw\) and \(a=h^*y\), \(\ell=1-M(0)\). The centered identity \(Ky=My-aj+KRy\) gives the exact complement of the terminal negative set,
\[
 P_{N^c}Q_-y
  =\tfrac12\left(\ell y(0)e_0+a j_{N^c}-P_{N^c}KRy\right),
 \qquad Q_-=(P-K)/2.
\]
Set
\[
 z=P_NQ_-y-\tfrac12 a j_N+\tfrac12\ell y(0)e_0 .
\]
The marked correction cancels its counterpart under \(Q_c\). The constant correction cancels by \(Q_cj=0\). Thus \(z\) is supported on \(\widetilde N\), and the following two identities hold with the actual \(v\).
\[
 Q_cz=\tfrac12 Q_cP_{N^c}KRy,\qquad
 \langle v,z\rangle=\|y\|^2-\tfrac12\langle v,KRy\rangle .
\]
For the second identity, the added root evaluates to zero, \(\langle v,y\rangle=\|y\|^2\), and the bulk relation \(P_NQ_cy=(-a j_N+P_NKRy)/2\) cancels \(-a j_N/2\) in the witness. Since \(0\le\ell\le2\), \(\|z\|\le(5/2)\|y\|\). The original contraction interpolation gives \(\|Ry\|\ll\sqrt r\|y\|\), so the quadratic form \(\langle z,\widetilde C_c z\rangle=\|Q_c z\|^2\) is \(O(r\|y\|^2)\). The norm of the witness above \(\lambda\) is \(O(\sqrt{r/\lambda}\|y\|)\). Projecting the tested identity onto the two bands and dividing by \(\|y\|\) proves (1).

Using the true terminal height estimate in [R272](../../research/gpt-signed-annulus-defect-pairing-272.md), any decision-scale failure forces \(\|\mathbf1_{[0,M_1/T]}(\widetilde C_c)v\|\) to be bounded away from zero for some fixed \(M_1\) along a subsequence. Indeed, first use the R272 necessary low mass at \(r=M_0/T\), then take \(\lambda=Lr\) with a sufficiently large fixed \(L\). Conversely a sufficient condition for \(H=o(T^{1/4})\) is \(\|\mathbf1_{[0,G^2/T]}(\widetilde C_c)v\|=o(1)\), by choosing \(r=G/T\) and keeping the full original nonnegative debit. This uses no centered constant mass premise. It is a new sufficient test and a necessary concentration on a failing sequence. A prime-uniform bound for the indicated receiver mass is open.

An in-memory extension of the [R271 interval replay](../../research/paley-271-schur-terminal-activation-check.py) checked both exact witness identities at \(r=G/T\) on \(p=53,181\) at \(\eta=119/1000\) and \(p=97\) at \(\eta=1/200\), using the original cold and warm trajectories. The added root coordinates were enclosed near \(0.0000351632,0.00654515,0.00297745\), respectively, all strictly nonzero. This finite test exercises the marked correction without estimating the asymptotic receiver mass.
