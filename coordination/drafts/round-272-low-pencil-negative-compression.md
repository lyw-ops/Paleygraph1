# Transferring the low pencil receiver to the terminal negative compression

Post-dispatch derivation pending independent review. Use the genuine R272 critical cold trajectory, centered \(C=KPMP\), \(R=I-C\), \(S_o=(R^2)^*R^2\), and \(K^2=P=I-jj^*\). Let \(N\) be the terminal negative bulk with minus at ties, excluding the mark. Put \(Q_c=(P+K)/2,\ Q_-=(P-K)/2,\ e_c=Pe_0,\ h=PMj,\ C_c=P_NQ_cP_N\) on \(N\). The original hinge receiver \(v\) has norm at most one and is supported on \(N\); \(w=Pv\).

For \(0<r\le1\), let \(P_r=\mathbf1_{[0,r^2]}(S_o)\) on \(j^\perp\), and let \(J_r\) be the orthogonal projector onto \(\operatorname{span}\{P_re_c\}\), zero if this vector vanishes. For \(0<\lambda\le1\) one has the unconditional estimate
\[
 \|(P_r-J_r)w\|\ \ll\
      \|\mathbf1_{[0,\lambda]}(C_c)v\|+\sqrt{r/\lambda}.          \tag{1}
\]
The second projector is on the actual fixed terminal negative compression. The only extra direction in (1) is the projection of the actual root into the true low pencil.

## Exact cancellation of the constant-loss column

Take \(y=(P_r-J_r)w\). It is centered, is in the low pencil and satisfies \(y(0)=0\). Also \(\langle v,y\rangle=\|y\|^2\). Since \(\|R^2y\|\le r\|y\|\), contraction gives \(\|Ry\|\ll\sqrt r\|y\|\). In fact
\[
 dRy-(I-C^d)y=\sum_{k=0}^{d-1}(I-C^k)Ry
\]
has norm at most \(d(d-1)\|R^2y\|/2\); take \(d\asymp r^{-1/2}\).

Write \(a=h^*y\). The centered identity \(Ky=PMPy+KRy=My-aj+KRy\) gives, using \(y(0)=0\) at the mark,
\[
 \begin{aligned}
 P_{N^c}Q_-y &=\tfrac12(a j_{N^c}-P_{N^c}KRy),\\
 P_N Q_c y &=\tfrac12(-a j_N+P_NKRy).
 \end{aligned}
\]
Set \(z=P_NQ_-y-\tfrac12 a j_N\), a vector supported on \(N\). The first identity, \(Q_c j=0\), and \(Q_cQ_-=0\) give
\[
 Q_c z=\tfrac12 Q_cP_{N^c}KRy .
\]
The second identity gives the exact tested value
\[
 \langle v,z\rangle
   =\|y\|^2-\tfrac12\langle v,KRy\rangle.
\]
In particular the \(a j_N\) term cancels even when \(h^*y\) is not small. Since \(\|h\|\le1\), \(\|z\|\le(3/2)\|y\|\), and \(\langle z,C_c z\rangle=\|Q_c z\|^2\ll r\|y\|^2\). Project \(z\) onto \([0,\lambda]\) and its complement in \(C_c\). The high norm of \(z\) is \(O(\sqrt{r/\lambda}\|y\|)\). Bounding the two pairings with \(v\) and dividing by \(\|y\|\) when nonzero proves (1), since \(\lambda\le1\).

## Consequence for the primary comparison

Combine (1) with the [R272 investigator's terminal height bound](../../research/gpt-signed-annulus-defect-pairing-272.md) if accepted. Along a decision-scale failure \(H/T^{1/4}\ge c_0>0\), that bound gives \(\|P_{M/T} w\|\ge c_1>0\) for some fixed \(M,c_1\) depending on the critical subsequence bounds. With \(r=M/T\) and \(\lambda=Lr\) for sufficiently large fixed \(L\), (1) implies that at least one of
\[
 \|J_r w\|,\qquad \|\mathbf1_{[0,Lr]}(C_c)v\|
\]
is bounded away from zero on a subsequence. The low spectrum of \(C_c\) in this conclusion includes its exact kernel. In the other direction, \(\|J_rw\|+\|\mathbf1_{[0,\lambda]}(C_c)v\|=o(1)\) at, for example, \(r=G/T,\ \lambda=G^2/T\) gives \(H=o(T^{1/4})\) by the same terminal height bound and the original nonnegative debit. Neither term requires the separate mass hypothesis. A prime-uniform estimate for either overlap remains open.

An in-memory extension of the [R271 interval replay](../../research/paley-271-schur-terminal-activation-check.py) computed the new projections at \(r=G/T\). At \(p=53,181\) with \(\eta=119/1000\) and \(p=97\) with \(\eta=1/200\), the original low receiver norms were about \(0.030637,0.436516,0.607226\), and the corresponding single root projection norms were about \(0.007198,0.050317,0.141344\). Strictly positive root projection norms and the spectral cuts were checked with Arb. The two witness identities for \(Q_cz\) and \(\langle v,z\rangle\) passed at these three exact inputs. The numbers give no asymptotic estimate.
