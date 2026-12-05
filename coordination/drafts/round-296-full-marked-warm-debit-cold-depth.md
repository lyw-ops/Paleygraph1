# The physical budgets pay warm debit on persistent cold receiver heights

Use the genuine cold and warm zero starts \(x_s,y_s\) with their original common unit mark, bulk floors \(0,1/(nT)\), and original receiver \(S=\operatorname{supp}g\). Put \(H=\|g\|\ge\varepsilon N\), \(v=g/H\), \(r_i=-x_b(i)\) on \(S\), \(a=a_0\), \(m=b-q\), and \(h=m-a\). The original \(\beta_i\) is the gated warm debit at the original row. A bar is an arithmetic mean over \([a,m)\). The full price and both original lag blocks are kept in the first-gate comparison. This draft awaits independent review. [Original warm gates and charge](../../research/gpt-physical-sender-squared-receiver-mass-296.md#transfer-back-to-the-first-gate) · [Cold activation alignment](round-296-full-marked-activation-alignment-budget.md)

## The two off-floor time-mean pairings share one budget

For \(f=x,y\), let \(A_s^f,C_s^f\) be its actual nonnegative activation factors, \(\phi_s^f=A_s^f+C_s^f\), \(\mu_s^f=j_*^*A_s^f=j_*^*C_s^f\), \(d_f=f_m-f_a\), and \(w_f=K\bar\phi^f\). Let
\[
 J_f=\|f_a-w_f\|^2-\|f_m-w_f\|^2,\qquad
 W_x=1,\quad W_y=1+\frac{n-1}{nT}.
\]
The exact same-floor pairwise budget applies to each orbit with its own floor sum. In particular
\[
 2h\big(\langle\bar A^f,\bar C^f\rangle-W_f\big)\le J_f .
\]
This follows by averaging all pairwise scalar activation deficits on the interval. The other terms of the exact budget are nonnegative. [Exact pairwise budget](round-296-full-marked-activation-alignment-budget.md#the-exact-budget-separates-kinetic-variation-and-two-time-contact)

Write \(e_s=y_s-x_s\), \(A_\Delta=\bar A^y-\bar A^x\), \(C_\Delta=\bar C^y-\bar C^x\). The same-start cross-floor dissipation bounds \(\sup_s\|e_s\|=O(1)\) and \(\sum_{s<m}|\mu_s^y-\mu_s^x|^2=O(1)\). The two activation differences also have counting norm \(O(1)\) by Lipschitz continuity and the original floor gap. The exact endpoint sector telescopes give
\[
 Q_+^0 A_\Delta=Q_+^0(e_m-e_a)/h,\qquad
 Q_-^0 C_\Delta=-Q_-^0(e_m-e_a)/h .
\]
The constant-sector pairing is \((\bar\mu^y-\bar\mu^x)^2=O(1/h)\). Pair each small sector with the opposite orbit difference, whose norm is \(O(1)\), to obtain \(h|\langle A_\Delta,C_\Delta\rangle|=O(1)\). Consequently
\[
 \begin{aligned}
 h\big(\langle\bar A^x,\bar C^y\rangle+\langle\bar C^x,\bar A^y\rangle-2\big)
 &=h\sum_{f=x,y}\big(\langle\bar A^f,\bar C^f\rangle-W_f\big)
    +h(W_y-1)-h\langle A_\Delta,C_\Delta\rangle\\
 &\le\tfrac12(J_x+J_y)+O(1).
 \end{aligned}                                                       \tag{1}
\]
The small cross term uses both true temporal sector telescopes. A counting-norm comparison of the orbit difference alone would give only an \(O(h)\) bound there. At the common mark the two cross products sum to at least two, by the arithmetic–geometric mean inequality and \(\bar A^f(0)\bar C^f(0)\ge1\). Every off-mark cross product is nonnegative. [Cross-floor losses on the two genuine orbits](round-296-full-marked-common-sign-velocity.md)

## Apply the bound to the same original warm debit

Every \(\beta_i\) is a sum of gated \([y_s(i)]_+\) over clocks in \([a,m)\). Indeed its strict right cutoff is \(b-\lfloor\sqrt T/G\rfloor\le m\), where \(q=\lfloor a/G\rfloor\). Since \(C_s^y\ge[y_s]_+\), the original price obeys \(0\le\beta_i\le h\bar C^y(i)\). Off-mark positivity and (1) give
\[
 \boxed{\quad
 \sum_{i\in S}\bar A^x(i)\beta_i
          \le\tfrac12(J_x+J_y)+O(1).
 \quad}                                                             \tag{2}
\]
This estimates the actual gated warm debit. No price redistribution is used.

## The cold return controls the interior norm and the budget difference

Write \(M_b=\|x_b\|\), \(R=\max_{0\le j\le b}\|x_j\|\), and \(V_b=\sum_{s<b}\|\delta_s\|^2\). The actual cold continuation beyond \(b\) satisfies \(\|x_{b+j}-x_j\|\le M_b\) by same-map contraction from the true zero start. For each lag \(1\le j<b\), the initial lag vector is \(x_j\), and the lag vector at clock \(b\) is within \(2M_b\) of it. Telescoping the same-floor mean loss over \(0\le s<b\) gives
\[
 \sum_{s=0}^{b-1}|\mu_{s+j}^x-\mu_s^x|^2
 \le \tfrac12\big(\|x_j\|^2-\|x_{b+j}-x_b\|^2\big)
 \le 2M_b\|x_j\|.
\]
Divide the sum over unordered time pairs inside \([0,b)\) by \(b\). The resulting sum of squared deviations from the mean, \(V_\mu\), is at most \(2M_bR\). Also \(\sum_{s<b}(\mu_s^x)^2=b-(M_b^2+V_b)/2\) by the zero-start energy equation. The squared gap between the root mean square and the mean is at most \(V_\mu/b\). The gap from the root mean square to one is at most \((M_b^2+V_b)/(2b)\). Thus
\[
 \sum_{s<b}|\mu_s^x-1|^2
       \le 3V_\mu+(M_b^2+V_b)^2/(2b).
\]
Use the energy identity up to any clock \(t\le b\) and bound \(\sum_{s<t}|1-(\mu_s^x)^2|\) by Cauchy–Schwarz. Since \(\sum_{s<b}(1+\mu_s^x)^2\le4b\), this gives
\[
 R^4\le96bM_bR+8(M_b^2+V_b)^2,\qquad
 R\ll (b M_b)^{1/3}+\sqrt{M_b^2+V_b}.
\]
On the genuine critical class \(M_b=O(N)\), and \(\|\delta_s\|=O((s+1)^{-1/4})\) gives \(V_b=O(N^2)\) since \(b=O(N^4)\). Thus
\[
 \boxed{\quad R=O(N^{5/3}),\qquad \|w_x\|=O(N^{5/3}).\quad}           \tag{3}
\]
The second bound uses \(w_x=K\bar\phi^x\) and \(\|\phi_s^x\|^2=\|x_s\|^2+4\). This argument uses the terminal norm through a whole-orbit return comparison. It needs neither an interior energy hypothesis nor a small early-lag premise. [Reviewed cold speed and lag identity](../../research/gpt-independent-audit-276.md)

The difference of the two budgets has a single leading signed correction. Using \(\|w_y-w_x\|=O(1)\), \(\|d_y\|=O(N)\), and the \(O(1)\) endpoint warm–cold gaps,
\[
 J_y-J_x=2\langle e_m-e_a,w_x\rangle+O(N)=O(N^{5/3}).
                                                                    \tag{4}
\]
This follows by expanding \(J_f=\|f_a\|^2-\|f_m\|^2+2\langle d_f,w_f\rangle\) and using (3). Hence the small-budget condition is equivalent for the two actual floors. The same interior estimate also improves the endpoint phase error in the cold radial alignment: \(\|\bar\phi^x\|=O(N^{5/3})\) and the early speed \(O(N^{-1/2})\) give \(O(N^{7/6})\) in place of \(O(N^{3/2})\).

For any fixed \(\rho>0\), define the physical receiver portion
\[
 S_\rho=\{i\in S:\bar A^x(i)\ge\rho r_i\}.
\]
The original hinge gives \(r_i\ge H v_i\). In particular (2) and (4) yield a weighted bound on all original rows and a restriction on persistent rows,
\[
 \sum_{i\in S}v_i\beta_i\frac{\bar A^x(i)}{r_i}
       \le\frac{J_x+O(N^{5/3})}{H},\qquad
 \sum_{i\in S_\rho}v_i\beta_i
       \le \frac{J_x+O(N^{5/3})}{\rho H}.                             \tag{5}
\]
If the cold budget is subcritical, this is \(o_{\rho,\varepsilon}(N)\). A decision-size warm charge on this portion forces a decision-size cold budget. On the remaining rows the original warm debit is still present in the exact score.

## The positively aligned growth rows lie in this receiver portion

Recall the absolute-height alignment \(U_i=|x_m(i)|-|x_a(i)|\) and \(Z_i=\overline{|x|}(i)-(|x_a(i)|+|x_m(i)|)/2\). Consider an original receiver with both \(U_i>0\) and \(Z_i>0\). The warm debit on the exceptional rows with \(|x_m(i)-x_b(i)|>r_i/4\) is at most
\[
 \sum v_i\beta_i\le\sum v_ir_i
          \le4\|x_m-x_b\|=O(N/G)
\]
on that exceptional set, since \(\beta_i\le r_i\) by the original hinge. Else \(|x_m(i)|\ge3r_i/4\). The honest empty cold visits from \(a+1\) to \(m-1\) imply \(\bar A^x(i)=\overline{|x|}(i)-[x_a(i)]_+/h\), and \([x_a(i)]_+\le r_i\). Thus \(Z_i>0\) gives \(\bar A^x(i)\ge r_i/4\) for large \(T\). These positively aligned growth rows are in \(S_{1/4}\) after the stated exceptional charge. The bounded warm-debit portion therefore applies to the actual growth rows that survived the radial alignment cuts as well. [Original alignment cut](round-296-full-marked-activation-alignment-budget.md#pay-small-radial-displacement-and-nearly-balanced-average-height)

This separates the persistent receiver height from the part of the warm price that can remain decision-size under a small cold budget. The cold budget and the uniform upper sign of the full priced score still require proof.

## Finite replay

The 1024-bit Arb replay checks the two exact same-floor budgets, the cross identity, both sector telescopes, the signed endpoint correction and the warm-debit bounds on the genuine \(p=181\) and \(p=2069\) fixtures. At \(p=181\), the continuation to \(2b\) verifies the mean loss for every tested lag and the return bound. Its maximum and terminal cold norms are both approximately \(2.185916\). At \(p=2069\), the actual weighted warm price is approximately \(4.379640\cdot 10^{-5}\), all on the tested persistent portion at \(\rho=1/4\). Its unweighted contact \(\sum_{i\in S}\bar A^x(i)\beta_i\) is approximately \(7.441466\cdot 10^{-5}\). The finite fixtures exercise the contact and return identities. A full first-gate comparison still requires the original lag probes and an asymptotic estimate. [Replay script](round-296-full-marked-warm-debit-cold-depth-check.py)
