# A centered Jacobi polynomial for the capped first tail

The marked and nonmarked Schur terms combine into a polynomial filter on the centered principal Jacobi matrix. At the higher critical cap a cubic filter suffices, with a smaller error than the same-threshold endpoint comparison. A two-pass scalar calculation also recovers the squared negative projection up to \(O(1)\) in that regime. The deductions await independent review.

## Centering before removing the source coordinates

Retain the [same-threshold capped first tail](delayed-window-schur-credit-tail.md#the-same-threshold-capped-tail), with original charged row \(C=\sum_{a<s<b}U_s\), high-credit set \(E\) including the mark, \(\Omega=E^c\), and \(C^\circ=\mathbf1_\Omega C\). Let \(N=|E|\), and write \(Q_E\) for the original negative-sector orthogonal projection with the constraint of vanishing on \(E\). The ambient centered space is \({\cal H}=\mathbf1^\perp\). The Jacobi operator is an orthogonal symmetric involution on \({\cal H}\).

Use \(I_E\) for coordinate restriction, and set
\[
 W=I_{E} (I-J) I_E^*,\qquad
 U_E=(I-J) I_E^* W^{-1/2}.
\]
Here \(W=I-J_{EE}\), with least eigenvalue \(1-N/n\). Thus \(U_E\) is an isometry into \({\cal H}\). Its orthogonal complement inside \({\cal H}\) is the space of rows supported on \(\Omega\) that sum to zero. Denote this space by \({\cal V}\) and its projector by \(\Pi\), so on \(\Omega\), \(\Pi=I_\Omega-J_\Omega\). The centered principal compression on \({\cal V}\) is \(A=\Pi K_{\Omega\Omega}\Pi\). The other blocks of \(K\) in \({\cal H}={\cal V}\oplus\operatorname{ran}U_E\) are
\[
 G=\Pi K U_E,\qquad H=U_E^* K U_E=W^{-1/2}K_{EE}W^{-1/2}.
\]
With \(\rho=(1-N/n)^{-1}N\sqrt p/n\), the entry bound gives \(\|H\|\le\rho\). The fixed cap constant can be chosen so that \(\rho\le 1/2\) for all sufficiently large orders, using \(N\ll 1+T^{3/2}/A_0^2\) for that cap constant \(A_0\). For every \(i\in\Omega\) we also have \(\|G_{i\cdot}\|\ll\sqrt{N/n}\), by centering each bounded Jacobi column and using \(\|W^{-1/2}\|\le2\).

The involution identities give
\[
 A^2+GG^*=I_{\cal V},\qquad G^*G=I-H^2,\qquad AG=-GH.
\]
Since \(\rho<1\), \(G\) is injective, \(A\) on \(\operatorname{ran}G\) has spectrum \(-\operatorname{spec}H\), and its orthogonal complement has eigenvalues \(\pm1\). Its \(-1\) eigenspace is exactly the range of \(Q_E\). Indeed \(Av=-v\) forces \(G^*v=0\), so the full \(Kv=-v\); the reverse implication follows by restriction. This identifies the entire intermediate spectrum of the centered principal block.

## A polynomial in the original Jacobi compression

For \(k\ge1\) use \(f_k(\lambda)=\tfrac12(1-\lambda)\lambda^{2k}\). For any \(x\in{\cal V}\),
\[
 \boxed{\quad
    (f_k(A)-Q_E)x
       =G f_k(-H)(I-H^2)^{-1}G^*x .
 \quad}                                                           \tag{1}
\]
This is zero on the \(\pm1\) eigenspaces and is the indicated action on \(\operatorname{ran}G\). In particular the error is positive semidefinite, its operator norm is at most \((1+\rho)\rho^{2k}/2\), and its raw coordinate error satisfies
\[
 \|(f_k(A)-Q_E)x\|_\infty\ll \rho^{2k}\sqrt{N/n}\,\|G^*x\|.
                                                                    \tag{2}
\]
The row bound at both ends of (1) also gives an entrywise matrix error \(O(\rho^{2k}N/n)\). No Schur solve is used when evaluating \(f_k(A)x\).

For the actual input \(x=\Pi C^\circ\), let \(D=V_{b-1}-V_a\). Since \(P_- C=P_- D\), the eliminated block gives
\[
 G^*x=(I-H)U_E^*C-2U_E^*P_-D,\qquad
 \|G^*x\|\ll \|C_E\|+q\sqrt N+\sqrt{\mathcal M}.
                                                                    \tag{3}
\]
The mass term in (3) uses \(\|JC\|_\infty=O(q)\), from the single-step average-of-\(g_t^2\) bound. For the original fixed cap, this gives \(\|G^*x\|\ll T\sqrt{\mathcal M}\). With \(k=\lceil\log_2 T\rceil\), (2) has pointwise size \(O(T^{-5/4})\) in the full range \(\mathcal M=O(T)\). Putting \(f_k(A)x\) in the capped hinge therefore adds at most \(O_\eta(T^{-1/4})\) in counting norm, by localization to the original support bound \(O_\eta(\mathcal M n/T^2)\). The pointwise error is \(o(q)\), as required for that localization. This keeps the original fixed cap and yields the same-threshold first-tail criterion in the full energy range.

At critical energy \(\mathcal M=O(\sqrt T)\), use the [higher critical cap](delayed-window-schur-simple-paths.md#one-intermediate-coordinate-with-the-higher-critical-cap) \(m L T^{-1/4}\) with fixed large \(L\). The actual positive average has squared mass \(O(T^{1/4})\) on the bulk portion of \(E\), so \(N=O(T^{3/4})\) and \(\|C_E\|=O(T^{9/8})\), including the \(O(T)\) mark. Then \(\rho=O(T^{-3/4})\) and \(\|G^*x\|\ll T^{9/8}\). For \(k=1\), (2) is \(O(T^{-3/2})\) pointwise, or \(O_\eta(T^{-3/4})\) in counting norm after localizing the hinge. Thus the cubic \(f_1(A)\) preserves the existing \(O_\eta(T^{-1/8})\) same-threshold comparison with \(B_\eta\).

In particular, if \(0\le F\le B_\eta\) has \(R=\|F\|\asymp T^{1/4}\) and \(u=F/R\), the signed test takes the form
\[
 \tfrac12\langle A\Pi u,Ax-A^2x\rangle
 \ge R+\langle u,C^\circ+(z_a)_++\eta q\rangle-O_\eta(T^{-1/8}).
\]
This follows from the raw same-threshold comparison on the original receiver and self-adjointness of \(A\). It uses just the once- and twice-transported charge, even though the hinge at each coordinate uses the cubic.

The source deletions remain available. For a retained row \(x_{\rm ret}\le C^\circ\), use \(f_k(A)\Pi x_{\rm ret}\) with the nontransport debit
\[
 \tfrac12(C^\circ+x_{\rm ret}+J_\Omega(C^\circ-x_{\rm ret}))
             +(z_a)_++\eta q .
\]
Indeed this is the debit for the exact hinge using \(Q_E x_{\rm ret}\), with \(J_\Omega C^\circ\) unchanged from the [source cut](delayed-window-schur-moments-and-source.md#deleting-sources-with-large-opposite-time-average). For a deleted mass measured in \(\ell^1\), the additional sup norm error in (2) is \(O(\rho^{2k}(N/n)\|x_{\rm ret}-C^\circ\|_1)\) by the row bound on \(G\); for a deletion measured in \(\ell^2\), the operator norm bound following (1) applies. These errors are covered by the original height- and ratio-cut bounds.

## A compensated test using two applications of the compression

For a centered input \(x\) define two scalar readings
\[
 s_k=\tfrac12\big(\|A^k x\|^2-\langle A^k x,A^{k+1}x\rangle\big),\qquad
 d_k=\|A^k x\|^2-\|A^{k+1}x\|^2 .
\]
The block identities give \(d_k=\|H^kG^*x\|^2\). On the intermediate eigenspace, the coefficient of \(s_k\) is that of \(d_k\) multiplied by \(1/(2(1+\lambda))\). The \(-1\) space contributes exactly \(\|Q_E x\|^2\) to \(s_k\), and the \(\pm1\) spaces contribute zero to \(d_k\). Hence
\[
 s_k-\frac{d_k}{2(1-\rho)}
 \ \le\ \|Q_E x\|^2\
 \le\ s_k-\frac{d_k}{2(1+\rho)} .                                  \tag{4}
\]
At the higher critical cap, \(d_1\le \rho^2\|G^*x\|^2=O(T^{3/4})\), so the centered scalar
\[
 {\cal Z}=\tfrac12\big(\|A^2x\|^2-\langle Ax,A^2x\rangle\big)
          =s_1-\tfrac12 d_1
          = \|Q_E x\|^2+O(1)                                       \tag{5}
\]
uses just two applications of the compression. An \(o(\sqrt T)\) upper bound on (5) would suffice for the first tail in this energy regime, since the capped hinge is bounded by \((Q_E x)_+\). The cubic hinge itself keeps the actual local debit and threshold, and is equivalent to the original first tail. The signed estimate at the required prime-uniform rate and the ordered nonzero-frequency Jacobi step remain open.

## Finite replay

The [checker](../../research/paley-delayed-centered-compression-filter-check.py) compares the cubic and two-pass scalar against the exact Schur projection. It checks the eliminated-block equation, the block intertwining, the \(-1\) eigenspace identity, and the bounds in (4). The finite cap is \(m A_0/\sqrt T\), with the support and compressed norm checked directly. At \(A_0=1\), six primes through \(1000033\) and both orientations of three squares passed. The maximum block or cubic identity residual was below \(4.9\cdot10^{-13}\). For the difference of squared norms it was below \(5.9\cdot10^{-11}\). At \(1000033\), the exact energy and the two-pass scalar were both about \(0.24969905\), and the cubic and exact capped hinges differed by about \(9.56\cdot10^{-12}\) in norm. With the tighter finite cap at \(12553\), five coordinates were eliminated and the hinge norm difference was about \(0.00958\). On the forward \(31^2\) at \(A_0=1\), the middle spectral radius was about \(0.524\) and the scalar was about \(44.39\), with exact energy about \(0.172\). This finite case has a substantial allowance in (4). These are floating-point diagnostics at the listed caps.

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-centered-compression-filter-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-centered-compression-filter-check.py \
  --cap 0.3 --primes 12553
~~~
