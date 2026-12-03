# Independent mathematical audit of Paley R289

**Verdict.** Both reports give subscale estimates on the genuine R288 decision class. The receiver report bounds the total absolute bulk affine work by \(O(1)\) and localizes the remaining charged complementary score to signed work at the common mark. The window report pays an explicit union of residual exact-order blocks at \(O(N_T/G)\), uniformly in \(M\), without spending any receiver price. These gains combine into a narrower equivalent assertion. **The sign of that assertion remains open.**

One conclusion of my preliminary packet assessment requires correction. Proposition 11 of the window report starts from a decision-size **actual signed debit**. Failure of the proposed unsigned displacement test does not establish that premise.

## Scope and remaining assertion

Fix \(\eta,\varepsilon>0\) and \(0<c_*\le C_*<\infty\). Use primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(G=\log(2+T)\), \(N_T=T^{1/4}\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), and counting norms. Both real midpoint trajectories start at zero with the genuine symmetric Paley \(K\), common unit mark, and cold and warm bulk weights \(0\) and \(1/(nT)\). Qualification requires
\[
c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T,\qquad
H=\|[-x_b-|x_{a_0}|-\textstyle\sum_{s\in I}c_s-\theta]_+\|_2
\ge\varepsilon N_T,
\]
with the hinge zeroed at the mark, \(I=[a_0+1,b)\cap\mathbb Z\), and \(\theta=\eta(b-a_0)/\sqrt n\).

In the notation verified below, with no optional time deletion, the remaining assertion is
\[
\boxed{\displaystyle
\limsup_{M\to\infty}\;
\limsup_{\substack{p\to\infty\\p\ {\rm qualifying}}}
\frac{\big[S_\sharp+W_{\rm pre}+W_{\rm int}-V-\Theta\big]_+}{N_T}=0 .}
\]
Here \(V\) is the entire original timed warm payment and \(\Theta=\theta\|v\|_1\). The clipped prefix, deep terminal field and signed rectangle already enter the marked work. The scalar inside the brackets differs from \(J_{\rm tail}+S_{\rm bad}-P_M^*\) by \(O_{\eta,\varepsilon}(1+N_T/\sqrt G)+O_M(N_T/G)\), with the fixed energy constants understood. Positive part is 1-Lipschitz, so this is equivalent to audited R288 (A), hence to R287 (7), taking the qualifying-prime limsup first at each sufficiently large fixed \(M\).

## 1. Divided difference, adjoints and receiver price

**Scalar signs and floor forcing.** Write \(d=y-x\), \(E=\sqrt{x^2+4u}\), \(F=\sqrt{y^2+4w}\), and \(F_0=\sqrt{y^2+4u}\). The fixed-cold-floor slope is \(m^0=(x+y)/(E+F_0)\), with value zero at its sole undefined bulk case \(x=y=0\). The split actually used in the recurrence is
\[
m=\frac{x+y}{E+F},\qquad \rho=\frac{4(w-u)}{E+F},\qquad
F-E=md+\rho,\qquad r=E-mx.
\]
The denominator is positive even at a double zero. There the bulk values are \(m=r=0\) and \(\rho=2\sqrt w\). At equal nonzero states the entire activation difference is again \(\rho\). For a bulk sign crossing, multiplication by \(|x|+|y|\) gives the fixed-floor secant directly, including \(y=-x\ne0\), where its slope is zero and its cold intercept is \(|x|\). The conversion \((m-m^0)d=(F-F_0)-\rho\) accounts for the change of split in all cases. At the mark \(m=m^0\) and \(\rho=0\).

With \(h=1-m^2\) and \(\delta=d^2+4(w-u)-(F-E)^2\), the bulk identities are
\[
\delta=2(|x|F-xy)\ge0,\qquad
h(E+F)^2=4w+\delta,\qquad r(E+F)=\delta/2 .
\]
At the mark, common-floor Lipschitz continuity gives \(\delta\ge0\), \(h(E+F)^2=16+\delta\), and \(r^2/h=4+\delta/4\). In particular the common mark drives the cold recurrence even though its floor forcing is exactly zero.

**Absolute work and both lag endpoints.** With \(L_s=(I+K\operatorname{diag}m_s)/2\), the actual forward sources are \(K\rho_s/2\) for \(d_{s+1}-L_sd_s\) and \(Kr_s/2\) for \(x_{s+1}-L_sx_s\). The cross-floor midpoint identity gives \(\sum_{s,i}\delta_{si}\le4b/T\), hence
\[
\sum_{s,i\ne0}r_{si}^2/h_{si}\le b/T,\qquad
\sum_{s,i}\rho_{si}^2/h_{si}\le4b/T .
\]
For a terminal probe \(u\), propagate \(\lambda_s=(I+\operatorname{diag}m_s K)\lambda_{s+1}/2\), and put \(k_s=K\lambda_{s+1}\) before its terminal time. The exact backward loss includes both \(|j^*\lambda_{s+1}|^2/2\) and \(\|\sqrt{h_s}k_s\|^2/2\). Thus \(\sum_s\|\sqrt{h_s}k_s\|^2\le2\|u\|^2\) on the full space. Weighted Cauchy–Schwarz pays the absolute bulk \(r/2\) work and the absolute full \(\rho/2\) work at \(O(\|u\|)\).

Keep \(t=\nu Kf\), \(Q_c=Q_--P_\Lambda\) for the **full** original bank, \(Y=K(aQ_cU)\), and \(\xi_c=Q_c aKt\), with every R283 mask and Schur cut frozen. For \(l_k=a_0-k,\ e_k=b-k\), the late injections are \(+\xi_c\) at \(l_k\) and \(-\xi_c\) at \(e_k\). Since \(A=C-x\), the correction added to that lag pairing is exactly
\[
D_{\rm lag}=
\left\langle\xi_c,C_b-C_{a_0}
+\mathbb E_h\big[(x_{a_0}-x_{l_k})-(x_b-x_{e_k})\big]\right\rangle .
\]
It costs \(O(1+\sqrt q)\), \(q=\lfloor a_0/G\rfloor\), by the projected \(C\) boundary identity and the genuine lag bound. Both probes run to time zero. Before \(l_k\) their adjoints enter as a difference, and on \([l_k,e_k)\) the right adjoint enters negatively. The last tapered time is \(e_k-1\). Independently, testing the **early** field against \(u\) gives the same left-minus-right construction over \(B_f\) with terminal probe \(aK(\nu u)\). The late calculation uses the exact result \(t\), including its early bulk work.

**The price is charged once on all of \(S\).** Transposing the original R283 row formula gives
\[
P_M^*=\Theta+V-\langle A_{a_0},l_B\rangle+\langle A_b,l_D\rangle ,
\]
where \(l_B=(B/A_{a_0})Kv\), with zero quotient at zero, and
\[
l_D=\mathbf1_{A_b>t_1}
\left(\sum_R(1-\Gamma_R)Kv_R
      -m_0\mathbf1_XK(v\mathbf1_{r_i\le M\theta})\right).
\]
The minus sign inside \(l_D\) is the original signed rectangle. The sum uses every original depth block. The price therefore includes the \(z_i\le0\) rows, deep warm rows, and receivers subsequently discarded in \(J_{\rm tail}\). Clipping gives \(\|l_B\|\le1\). Flatness gives \(\|l_D\|_\infty\ll T^{-3/4}\), and \(t_1\) together with \(\|A_b\|\ge H\) bounds its support by \(O_{\eta,\varepsilon}(T^{3/2})\). Both terminal probes have bounded norm.

Writing \(A_s=-N_sx_s+\alpha_se_0\), \(N_s=\operatorname{diag}\mathbf1_{x_s<0}\), the **score minus price** consequently uses \(-N_{a_0}l_B\) at \(a_0\), \(+N_bl_D\) at \(b\), and \(D_{\rm end}=\alpha_{a_0}l_B(0)-\alpha_bl_D(0)\). On the original warm gate, \(x_s(i)\le0\) and
\[
2[y_s(i)]_+=(1+m_s(i))d_s(i)+\rho_s(i)-(F_s(i)-|y_s(i)|).
\]
The two floor terms together cost \(O_\eta(N_T^{-1})\) in weighted absolute work over that gate. The identity for the score keeps the exact \(V_s\). The bounded-probe estimate for \(\rho\) alone cannot be summed over all the different warm gate probes.

**Scale gain and its limit.** Superposing the late and price probes gives \(W_s=r_s(0)k_s^*(0)/2\) and
\[
\langle t,Y\rangle-P_M^*
=\sum_{s<b}W_s-V-\Theta+D_{\rm lag}+D_{\rm end}+D_{\rm bulk}.
\]
The absolute bulk work is \(O(1)\) and \(\sum_s W_s^2=O(1)\). Any adaptively chosen \(\lfloor\sqrt T/G^2\rfloor\) times cost \(O(N_T/G)\) in absolute marked work, while all of their warm credit survives. A positive contribution \(\kappa N_T\) requires \(\gg\kappa^2\sqrt T\) times. The threshold can also pay up to \(\lfloor\Theta^2/(4\|W\|_2^2)\rfloor\) of the largest warm-adjusted positive debits while retaining half of \(\Theta\), with the zero-work case immediate. None of these estimates controls the distributed signed sum.

For \(m=b-q\), the suffix costs \(O(\sqrt q)\) and has zero gated warm payment. Thus \(W_{\rm pre}=\sum_{s<a_0}W_s\), while \(W_{\rm int}=\sum_{a_0\le s<m}W_s\) comes from the single contrast \(u_m=\lambda_m^{b,u_b}-\mathbb E_h\lambda_m^{e_k,\xi_c}\). Its forward evaluation includes **\(-\langle x_{a_0},\lambda_{a_0}^{m,u_m}\rangle\)**. The estimates allow this prefix contraction to have size \(N_T\). Receiver (12), the proposed upper payment of \(W_{\rm int}\) by \(V\), remains open and would still leave the prefix and bank comparison.

## 2. Simultaneous window on the actual bad bank

The tested orders are \(d\mid n\), \(2\le d\le\max(2,\lfloor\sqrt T\rfloor)\). An exact order \(e\) survives R288 precisely when it divides **no** tested \(d\) satisfying \((1+\Gamma_d)\tau(n)^2G^4\le\sqrt T\). The sum of the surviving negative exact-order projections is exactly \(P_{\Lambda\setminus\Lambda_{\rm good}}\). This split changes only the endpoint pairing.

For a union \(\mathscr O\) of these orders, form the real signed Fourier kernel \(\sigma_{\mathscr O}\) using the complex Fourier phase at each frequency and its genuine finite-field Legendre sign. The identity \(P^-_{\mathscr O}-P^+_{\mathscr O}=-K\Pi_{\mathscr O}\) has kernel **\(-\sigma_{\mathscr O}/n\)**. Thus for \(F\ge0\),
\[
\|P^-_{\mathscr O}F\|^2\le
\|P^+_{\mathscr O}F\|^2+M^-_{\mathscr O}(j^*F)^2,\qquad
M^-_{\mathscr O}=\max_c[-\sigma_{\mathscr O}(c)]_+ .
\]
One squared mean pays the entire union at each endpoint.

The admissible \(F\) is the actual cold backward mean \(A'_{t,m}=m^{-1}\sum_{u=t-m}^{t-1}A_u\), separately at \(t=a_0,b\). It is nonnegative. Genuine lag growth, the telescope \(Q_+A_u=Q_+(x_{u+1}-x_u)\), and the cold energy identity give respectively
\[
\|A_t-A'\|\le\sqrt{2m},\qquad
\|Q_+A'\|\le\sqrt{2/m},\qquad
(j^*A')^2\le3+C_1\sqrt T/m .
\]
The endpoint difference \(U=A_b-A_{a_0}\) enters after these estimates. With \(L=\max(1,M^-_{\mathscr O})\le\sqrt T/4\), choosing \(m=\lceil\sqrt{L\sqrt T}\rceil\) gives
\[
|S_{\mathscr O}|/N_T\ll\|w'\|(L/\sqrt T)^{1/4}.
\]
Consequently all surviving orders with \(M^-_e\le\sqrt T/(\tau(n)G^4)\) are paid **together** at \(O(N_T/G)\), uniformly in \(M\). Calling the remaining set \(\mathscr D_\sharp\) gives \(S_{\rm bad}=S_\sharp+O(N_T/G)\). How many orders this removes on a cofinal family remains unknown.

The signed estimate uses the actual field \(D_f=aKt\) before spatial projection. Its exact correction is
\[
S_{\mathscr O}=\langle D_f,P^-_{\mathscr O}A_b\rangle
-\langle D_f,P^-_{\mathscr O}A_{a_0}\rangle
-\langle I_{J'}\beta,P^-_{\mathscr O}U\rangle .
\]
The last term is \(O(N_TT^{-1/2+o(1)})\) on the prescribed bank. For the upper bound the positive cap of \(-K\Pi_{\mathscr O}D_f\) multiplies the \(b\)-window mean and the negative cap multiplies the \(a_0\)-window mean. Using \(\operatorname{supp}D_f\subseteq E\) gives the exponent \(1/2\) in window (6), with a fixed-\(M\) constant. Either \(M^-_\sharp=o(\sqrt T)\), or the stronger two-sided \(\Sigma^*_\sharp=o(\sqrt T)\), would pay the residual bank. Neither premise is established.

**Two qualifications affect the proposed next test.**

- Window \((\star)\) is a valid upper bound. At \(m=\lceil\sqrt T/G^2\rceil\), it suffices that the \(q_t\)-weighted excess of \(|\sigma_\sharp|\) over \(\sqrt T/G^2\), multiplied by \(G/\sqrt T\), tends to zero at both endpoints. If \(D_f=0\), the pairing is zero and the normalized displacement law is unnecessary. The report’s claim that the excess vanishes identically under \(\Sigma^*_\sharp=o(\sqrt T)\) does not follow. That premise has no prescribed \(G^2\) saving. Its valid route to payment is the independently optimized window (6).
- A large unsigned excess can coexist with cancellation in the actual pairing. Proposition 11 gives aggregate arithmetic, endpoint-mass and mask-variance necessities **if \(|S_{\mathscr O}|\ge\delta N_T\)**. Failure of the sufficient displacement test alone therefore does not force partly occupied heavy classes. Even under the proposition’s premise there is no fixed-fraction conclusion for one exact order. The complementary report supplies no inequality converting this covariance into signed marked work.

**Static obstruction.** For an all-negative divisor closure of \(e\), \(F_0=\mathbf1_{e\mathbb Z}\) has \(Q_+F_0=0\), \(KF_0=1/e-F_0\), and projected energy \((e-1)(j^*F_0)^2\) on the closure. Its pairing with the aligned unit vector is \((e-1)j^*F_0/\sqrt e\). This checks Proposition 9 for the relaxation retaining positivity, one mean and the positive-sector bound. The exact \(e-1\) is a **closure** calculation. For a hypothetical tested \(e\asymp\sqrt T\), the static scale survives the actual good-bank deletion: if \(h\mid e\) divides a good \(d\), testing the R288 certificate with \(\mathbf1_{h\mathbb Z}\) gives \(\Gamma_d\ge h-1\). Such discarded divisors account for at most \(\sqrt T/(\tau(n)G^4)=o(e)\) modes in total. The further R289 cutoff can remove at most \(\sqrt T/G^4\) more, since \(M^-_h=\varphi(h)\) on these all-negative blocks.

This obstruction needs both the top-band arithmetic premise and a relaxation that permits a freely aligned probe. The finite examples establish small all-negative symbols. They realize neither the two qualifying endpoints nor the constrained field \(aK(\nu Kf)\). On the genuine bank the class-mean mask contribution is subscale by periodicity and receiver sparsity; a decision-size signed pairing would require aggregate within-class variation. The static example supplies no counterexample to (A).

## 3. Transfer of signs and replay evidence

Set \(D_\Delta=\langle t,Y\rangle-J_{\rm tail}\), including both signed receiver and trimming errors. In the joint score it enters as **\(-D_\Delta\)**. If times are omitted, \(D_{\rm omit}=\sum_{\rm omitted}W_s\) enters as **\(+D_{\rm omit}\)**. In R288 (B), \(e_c=I_\perp-\langle t,Y\rangle\) contains \(-e_0-e_L\), cancelling the two auxiliary gate errors. The original crossings retain \(+1,-1\), the signed quotient retains \(+1\), and only whole signed scores transfer. In the ordered-donor residual the coefficient of the score is \(-2\), so passing to \(Z_{287}\) contributes \(+2E_{\rm few}+2E_{287}\). The full donor slack, including the \(z_i\le0\) rows, remains present. This accounting gives the boxed assertion with one \(P_M^*\).

| Check performed | Result and scope |
|---|---|
| Frozen-input integrity | All 435 manifest entries matched SHA-256 before and after replay. The ten receiver source pins also matched. Manifest SHA-256 `dc32f76a0b0147aaa6e25fcd2f7e5a69a8bbb23abd8d4d23bbab4d08a0edca61`. |
| Archived exact-rational scalar checker | Passed 200 bulk and 25 common-mark substitutions, including zero, equal-state and sign-changing cases. These test scalar identities. |
| Archived simultaneous-window checker | Exited zero and reproduced all 48 JSONL rows byte for byte, SHA-256 `c3f41b49d38dbcb1b58618d787b668e5ff6bed557053bf94578cd0a9d915320a`. Its 26 Arb rows use 1024-bit arithmetic at \(p=53,97,181\), with \(a_0\le2\), inherited illustrative lags, and separately labelled wider banks. Equality checks require a zero-containing residual below \(10^{-50}\); inequality checks allow a tolerance-level unresolved tie. The five LP rows, six larger cold-orbit rows and arithmetic survey are floating-point diagnostics. The two static rows check symbol signs by integer arithmetic and the displayed energies by floating point. |
| Additional independent adjoint diagnostic | Using float64 on fields rebuilt by the frozen constructors, I checked both forward sources against backward propagation, the early lag functional, the late lag correction, and the full price and charged balance at \((p,M)=(53,4),(97,2),(97,4),(181,2)\). The largest absolute residual was \(2.53\times10^{-16}\). At \((97,4)\) both original receivers remained in the price and neither passed \(z>0\). All four rectangles were empty, so the nonempty-rectangle conclusion rests on the analytic transpose identity. |

No qualifying cofinal family, joint upper payment, growing-energy estimate, ordered Jacobi conclusion or ordinary prime theta limit follows. The inherited activity, drift, first-rectangle and Schur hypotheses remain necessary for the stated downstream implications. This is an independent agent audit. No sources or acceptance records were edited.
