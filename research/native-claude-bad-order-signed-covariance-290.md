# R290 · Bad-order signed covariance: class loads of the actual adjoint

**Investigator verdict: inconclusive for \(S_\sharp\), with a supported narrowing and an exact static obstruction to the covariance route.** The residual bank debit is written, with its sign, as a sum over residue classes of three actual profiles: the endpoint class value, the within-class oscillation of the mask, and the receiver field \(Kt\) restricted to the class. Four things follow.

- **Supported, unconditional.** A tri-local bound (Theorem 2) and its product with the R289 energy certificate (Corollary 3): \(|S_\sharp|/N_T\) is at most an arithmetic factor \((M^-_\sharp/\sqrt T)^{1/4}\) times an orbit factor \((\sum_e\mathcal V_e)^{1/2}\) that contains no Legendre symbol on roots of unity. Either factor tending to zero pays the bank.
- **Supported, unconditional.** The class loads of the actual receiver are controlled by the inherited complete two-shift sums (Lemma 4). Consequently any \(o(\sqrt n/k_\sharp)\) receivers, and all receivers deeper than \(G\sqrt{k_\sharp}\,\theta\), can be removed from \(S_\sharp\) at \(o(N_T)\) for fixed \(M\), without \(P_M^*\) (Corollary 5).
- **Signed certificate.** A one-sided bound that uses only the two endpoint window means and the class means of the actual \(D_f\) (Theorem 6). Its constants have no input from \(\chi_p(1-\zeta)\) on the bad roots of unity.
- **Obstruction (static model, conditional arithmetic).** Under a product pattern of the symbol on a subgroup of order \(\asymp\sqrt p\), an explicit nonnegative field with \(Q_+F=0\), its own level-set mask, and sparse nonnegative receivers at its deepest sites give a **positive** debit \(\asymp N_T\) (Proposition 8). Every constraint used by the covariance route holds there, including the inherited two-shift bound. Hence within-class mask oscillation and receiver sparsity do not yield a signed bound for \(S_\sharp\) on their own. This is not an orbit, not a qualifying family, and its arithmetic premise is exhibited only at \((d,\ell)=(3,13)\), far from the decision scaling.

Sole native report for the call `bad-order-signed-covariance`, candidate `cand:delayed-window-negative-tail`. It uses the class and operands of the [R289 audit](gpt-independent-audit-289.md), the [R289 window report](native-claude-bad-bank-simultaneous-window-289.md) and the [R288 audit](gpt-independent-audit-288.md). No term of \(P_M^*\) is spent. The complementary field, \(W_{\rm pre}\), \(W_{\rm int}\), \(V\), \(\Theta\) and the full original bank are untouched. The sibling R290 report was not read. Independent review is pending; this is not an acceptance.

## 1. Operands and inherited inputs

Genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(G=\log(2+T)\), \(N_T=T^{1/4}\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d_0=b-a_0\ge3T\), \(\theta=\eta d_0/\sqrt n\), counting norms, \(j=\mathbf 1/\sqrt n\). \(K\) is the real even convolution with symbol \(s(\xi)=\chi_p(1-g_*^{2\xi})\) and kernel \(k(x)=K_{i,i+x}\); \(K^2=P=I-jj^*\), \(Q_\pm=(P\pm K)/2\). The cold orbit, \(A_t\ge0\), \(U=A_b-A_{a_0}\), the mask \(a=\mathbf 1_Em_0\in[0,1]\), \(\nu\), \(f\), the receiver \(t=\nu Kf\) supported on \(S\), \(D_f=aKt\), \(J'\), \(R=R_{J'}\) and \(w'=RD_f\) are those of the audit, unchanged. Fix \(\eta,\varepsilon\), \(0<c_*\le C_*\), \(C_1=\max(C_*,1)\); the class requires \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\) and \(H\ge\varepsilon N_T\). Take qualifying primes first at each sufficiently large fixed \(M\), then \(M\to\infty\).

**The residual bank.** \(\mathscr D_\sharp\subseteq\mathscr D_{\rm bad}\subseteq\mathscr D=\{d\mid n:2\le d\le\max(2,\lfloor\sqrt T\rfloor)\}\) as in R289 Corollary 4, \(k_\sharp=|\mathscr D_\sharp|\le\tau(n)=T^{o(1)}\), \(P_\sharp=\sum_{e\in\mathscr D_\sharp}P_e^=\) and \(S_\sharp=\langle P_\sharp w',P_\sharp U\rangle\). For any set \(\mathscr O\) of exact orders, \(S_{\mathscr O}=\langle P^-_{\mathscr O}w',P^-_{\mathscr O}U\rangle\). By R289 Corollary 6, with \(J'\) frozen,
\[
 S_{\mathscr O}=\sum_{e\in\mathscr O}\langle D_f,P_e^=U\rangle+e_J,\qquad |e_J|=O(N_TT^{-1/2+o(1)}) .
\]

**Class notation.** For \(d\mid n\) and \(c\in\mathbb Z/d\): \(\mathcal A_d\) is the class average, \(\mathscr O_d=\{e\mid d:e\ge2\}\) and \(P^-_{\mathscr O_d}+P^+_{\mathscr O_d}=\mathcal A_d-jj^*\). Put
\[
 \bar a_{d,c}=\frac dn\sum_{i\equiv c}a_i,\qquad
 V_{d,c}=\frac dn\sum_{i\equiv c}(a_i-\bar a_{d,c})^2\le\bar a_{d,c}(1-\bar a_{d,c}),\qquad
 \lambda_{d,c}(\tau)=\|\mathbf 1_{c+d\mathbb Z}K\tau\| ,
\]
\[
 \tilde\omega_{d,c}=\sum_{i\equiv c}(a_i-\bar a_{d,c})(Kt)_i,\qquad
 \mathcal V_d(\tau)=\sum_{c\bmod d}V_{d,c}\,\lambda_{d,c}(\tau)^2\le\tfrac14\|K\tau\|^2 .
\]
\(V_{d,c}\) is the within-class variance of the actual mask, \(\lambda_{d,c}(t)^2\) the energy of the receiver field on the class, \(\tilde\omega_{d,c}\) their signed covariance sum. The letter \(V\) without subscripts remains the audit's timed warm payment. Always \(\sum_c\lambda_{d,c}(\tau)^2=\|K\tau\|^2\le\|\tau\|^2\) and \(\sum_cV_{d,c}\le\sum_c\bar a_{d,c}\le d|E|/n\).

**Inherited inputs used.** (I1)–(I5) of R289 §1: \(A_t\ge0\), the window bounds (W), \(\|D_f\|+\|t\|+\|w'\|\ll_{\eta,\varepsilon}1\), \(\operatorname{supp}D_f\subseteq E\) with \(\epsilon_E=|E|\sqrt T/n=O_{\eta,M}(1)\), \(\operatorname{supp}t\subseteq S\), the \(J'\) Gram bound. In addition:

- (I6) Two-shift sums, R281 and R283 (10). For \(J_x(\kappa)=n^{-1}\sum_\xi s(\xi)s(\xi+\kappa)e_n(-\xi x)\): \(J_x(0)=\mathbf 1_{x=0}-1/n\) and \(|J_x(\kappa)|\le2\sqrt p/n\le3/\sqrt n\) for \(\kappa\ne0\), \(n\ge4\). These are complete sums; no incomplete sum over a subgroup is used.
- (I7) Depth. On \(S\), \(r_i=-x_b(i)>\theta\ge3\eta T/\sqrt n\). Hence \(\#\{i\in S:r_i>R\}\le C_*\sqrt T/R^2\) and \(\#\{i\in S:r_i>\Lambda\theta\}\le C_*\sqrt n/(9\Lambda^2\eta^2)\), using \(n\le T^3\).
- (I8) Orientation only, from R283 (4), (7), (8): \(\langle D_f,U\rangle=Q_\nu(Kf,K(aU))=H+P_M^*+O_{\eta,\varepsilon}(e_MN_T)\) in prime limsup. It enters no bound below.

Also \(\|U\|\le C_UN_T\) with \(C_U=\sqrt{C_*}+\sqrt2\), and a \(d\)-periodic \(g\) has \(\|g\|_\infty\le\sqrt{d/n}\,\|g\|\).

## 2. The signed class-load form

**Lemma 1.** Let \(\Phi\) be \(d\)-periodic with class values \(\varphi_c\). Then
\[
 \langle D_f,\Phi\rangle=\sum_{c\bmod d}\varphi_c\,\tilde\omega_{d,c}+r_\Phi,\qquad
 r_\Phi=\langle t,K((\mathcal A_da)\Phi)\rangle,\qquad |r_\Phi|\le\|t\|_1\sqrt{d/n}\,\|\Phi\| .          \tag{1}
\]
*Proof.* \(\langle aKt,\Phi\rangle=\langle Kt,(a-\mathcal A_da)\Phi\rangle+\langle t,K((\mathcal A_da)\Phi)\rangle\). The second function is \(d\)-periodic with norm at most \(\|\Phi\|\). \(\square\)

This is R289 (8), stated for any periodic \(\Phi\). It applies to \(\Phi=P_e^=U\) with \(d=e\) and to \(\Phi=P^-_{\mathscr O_d}U\). Nothing is taken in absolute value: with \(u_{e,c}\) the class values of \(P_e^=U\),
\[
 S_{\mathscr O}=\sum_{e\in\mathscr O}\sum_{c\bmod e}u_{e,c}\,\tilde\omega_{e,c}+O\bigl(\|t\|_1(\textstyle\sum_{e\in\mathscr O}e/n)^{1/2}\|P^-_{\mathscr O}U\|\bigr)+e_J .
\]
The error is \(O(\sqrt{k}\,T^{-1/4})\) on the prescribed bank. The sign of \(S_{\mathscr O}\) is the sign of a correlation, over classes, between the endpoint profile \(u_{e,\cdot}\) and the covariance profile \(\tilde\omega_{e,\cdot}\).

## 3. A tri-local bound, and its product with R289

**Theorem 2.** For every \(d\mid n\), \(d\ge2\), and every \(d\)-periodic \(\Phi\),
\[
 |\langle D_f,\Phi\rangle|\le\sum_{c\bmod d}|\varphi_c|\sqrt{\frac nd V_{d,c}}\;\lambda_{d,c}(t)+\|t\|_1\sqrt{\frac dn}\|\Phi\|
 \le\|\Phi\|\Bigl(\mathcal V_d(t)^{1/2}+\|t\|_1\sqrt{d/n}\Bigr).                                        \tag{2}
\]
For every set \(\mathscr O\) of exact orders,
\[
 |S_{\mathscr O}-e_J|\le\|P^-_{\mathscr O}U\|\Bigl[\Bigl(\sum_{e\in\mathscr O}\mathcal V_e(t)\Bigr)^{1/2}+\|t\|_1\Bigl(\sum_{e\in\mathscr O}\frac en\Bigr)^{1/2}\Bigr].   \tag{3}
\]
*Proof.* \(|\tilde\omega_{d,c}|\le\|(a-\bar a_{d,c})\mathbf 1_{c+d\mathbb Z}\|\,\lambda_{d,c}(t)\) and (1). Then Cauchy–Schwarz over classes with \(\|\Phi\|^2=(n/d)\sum_c\varphi_c^2\), and over the disjoint exact-order blocks. \(\square\)

The first form of (2) has three factors per class. A class contributes only if the endpoint is heavy there, the mask is partly occupied there, and the receiver field has mass there. The other Cauchy–Schwarz split of the same sum, \(\|Kt\|((n/d)\sum_c\varphi_c^2V_{d,c})^{1/2}\), is R289 Proposition 11 item 4.

**Corollary 3 (product bound).** In the class with \(T\ge16\), let \(\Lambda_\sharp=\max(M^-_{\mathscr D_\sharp},1)\). If \(\Lambda_\sharp\le\sqrt T/4\), R289 (3) gives \(\|P_\sharp U\|\le2\sqrt{10+2C_1}\,(\Lambda_\sharp/\sqrt T)^{1/4}N_T\), so
\[
 \frac{|S_\sharp|}{N_T}\le2\sqrt{10+2C_1}\Bigl(\frac{\Lambda_\sharp}{\sqrt T}\Bigr)^{1/4}\Bigl(\sum_{e\in\mathscr D_\sharp}\mathcal V_e(t)\Bigr)^{1/2}+O(T^{-1/2+o(1)}).   \tag{4}
\]
Otherwise the same holds with \(C_U\) in place of the first two factors. The first factor is arithmetic and is the object of R289. The second is an orbit quantity: the variance of the actual mask, weighted by the class shares of the actual squared receiver field. It involves no value of \(\chi_p(1-\zeta)\) at a root of unity of bad order.

**Sizes.** \(\sum_cV_{e,c}\le\epsilon_Ee/\sqrt T\) and \(\mathcal V_e(t)\le\min\{\max_cV_{e,c}\|t\|^2,\ (\epsilon_Ee/\sqrt T)\max_c\lambda_{e,c}(t)^2\}\). So \(\mathcal V_e(t)\to0\) if the donor set has density \(o(1)\) in every class modulo \(e\), or if the receiver field has energy share \(o(1)\) in every class modulo \(e\). For \(e\le\kappa\sqrt T\) the trivial \(\lambda\le\|t\|\) gives \(\mathcal V_e\le\epsilon_E\kappa\|t\|^2\), which is the coordinator's coefficient estimate at constant level.

## 4. The receiver side: complete two-shift sums

**Lemma 4.** For real \(\tau\), \(d\mid n\), \(d\ge2\) and \(c\in\mathbb Z/d\), with \(\rho_\tau(\kappa)=\sum_ie_n(\kappa i)(K\tau)_i^2\),
\[
 \lambda_{d,c}(\tau)^2=\frac{\|P\tau\|^2}{d}+\frac1d\sum_{k=1}^{d-1}\operatorname{Re}\bigl[e(-kc/d)\,\rho_\tau(kn/d)\bigr],\qquad
 \rho_\tau(\kappa)=\sum_{r,q}\tau_r\tau_q\,e_n(\kappa q)\,J_{r-q}(\kappa),                         \tag{5}
\]
\[
 \lambda_{d,c}(\tau)^2\le\frac{\|\tau\|^2}{d}+\frac{2\sqrt p}{n}\|\tau\|_1^2 .                         \tag{6}
\]
*Proof.* \(\mathbf 1_{c+d\mathbb Z}(i)=d^{-1}\sum_ke(k(i-c)/d)\). Expanding \(k\) in frequencies, \(\sum_ie_n(\kappa i)k(i-r)k(i-q)=e_n(\kappa q)J_{r-q}(\kappa)\). Then (I6). \(\square\)

The columns of \(K\), restricted to one residue class, are orthogonal up to complete sums of Weil size. The bank frequencies enter as the shifts \(\kappa\in(n/d)\mathbb Z\) of R283 (10). Since \(2\sqrt p/n\approx2\sqrt2/\sqrt n\), (6) improves on the trivial \(\lambda\le\|\tau\|\) only when the effective receiver number \(N_{\rm eff}(\tau)=\|\tau\|_1^2/\|\tau\|^2\) is below about \(\sqrt n/(2\sqrt2)\). For the full receiver, (I7) gives \((2\sqrt p/n)\|t\|_1^2\le(C_*/3\eta^2)\|t\|^2\): a constant. The class is at the scale \(|S|\asymp\sqrt p\) where this bound is critical.

**Corollary 5 (light and deep receivers).** Let \(\tau\) be supported on \(S\), \(D_\tau=aK\tau\), \(S_{\mathscr O}[\tau]=\langle P^-_{\mathscr O}RD_\tau,P^-_{\mathscr O}U\rangle\) with the same frozen \(J'\), and \(k=|\mathscr O|\), \(\mathscr O\subseteq\mathscr D\). Then \(S_{\mathscr O}[\cdot]\) is linear, \(S_{\mathscr O}[t]=S_{\mathscr O}\), and
\[
 |S_{\mathscr O}[\tau]|\le\|P^-_{\mathscr O}U\|\Bigl[\sqrt{k\epsilon_E}\Bigl(\frac{\|\tau\|}{T^{1/4}}+\frac{\sqrt3\,\|\tau\|_1}{n^{1/4}}\Bigr)+\|\tau\|_1\Bigl(\frac{k\sqrt T}{n}\Bigr)^{1/2}\Bigr]+|e_J[\tau]| .   \tag{7}
\]
*Proof.* (3) for \(\tau\), with \(\mathcal V_e(\tau)\le(\sum_cV_{e,c})\max_c\lambda_{e,c}(\tau)^2\), (6), \(\sum_cV_{e,c}\le\epsilon_Ee/\sqrt T\) and \(e\le\sqrt T\). The term \(e_J[\tau]\) is bounded as in R289 Corollary 6. \(\square\)

Two consequences at fixed \(M\), both without \(P_M^*\):

- *(a) Adaptive receiver deletion.* For any \(S'\subseteq S\), chosen with knowledge of the orbit, \(|S_\sharp[t\mathbf 1_{S'}]|\le C_U\|t\|\sqrt{3k_\sharp\epsilon_E|S'|/\sqrt n}\;N_T+o(N_T)\). Any \(o(\sqrt n/k_\sharp)\) receivers cost \(o(N_T)\). The \(\ell^2\) mass of \(t\) on \(S'\) need not be small.
- *(b) Depth localisation.* For \(\Lambda\ge1\), by (I7), \(|S_\sharp[t\mathbf 1_{r>\Lambda\theta}]|\le C_U\|t\|\sqrt{k_\sharp\epsilon_EC_*/3}\,N_T/(\Lambda\eta)+o(N_T)\). With \(\Lambda=G\sqrt{k_\sharp}\),
\[
 S_\sharp=S_\sharp\bigl[t\,\mathbf 1_{\theta<r\le G\sqrt{k_\sharp}\,\theta}\bigr]+O_{\eta,\varepsilon,M}(N_T/G).            \tag{8}
\]

So the residual bank debit is carried by receivers within a factor \(G\sqrt{k_\sharp}\) of the hinge threshold. On those rows \(g_i\le r_i-\theta\) and \(\pi_i\ge\theta/4\) (R283), so \(g_i\le4(\Lambda-1)\pi_i\): their hinge mass is dominated by their own price. That remark is recorded and not used. The positive part is 1-Lipschitz, so the boxed assertion of the audit is equivalent to the same statement with the truncated \(S_\sharp\) of (8).

## 5. A signed certificate on the two endpoint window means

**Theorem 6.** Let \(d\mid n\), \(d\ge2\), \(D\) real, \(t\in\{a_0,b\}\), \(1\le m\le a_0\), \(A'=A'_{t,m}\), \(\mu'=j^*A'\). Then
\[
 \langle D,P^-_{\mathscr O_d}A_t\rangle=\langle P^-_{\mathscr O_d}D,A_t-A'\rangle+\langle(\mathcal A_d-jj^*)D,A'\rangle-\langle P^+_{\mathscr O_d}D,Q_+A'\rangle ,
\]
\[
 -\rho_m(D)-c^-_d(D)\mu'\le\langle D,P^-_{\mathscr O_d}A_t\rangle\le\rho_m(D)+c^+_d(D)\mu',\qquad
 c^\pm_d(D)=\sqrt n\max_c\Bigl[\pm\Bigl((\mathcal A_dD)_c-\frac1n\sum_iD_i\Bigr)\Bigr]_+ ,          \tag{9}
\]
with \(\rho_m(D)=\|P^-_{\mathscr O_d}D\|\sqrt{2m}+\|P^+_{\mathscr O_d}D\|\sqrt{2/m}\) as in R289 (4). For the actual field,
\[
 c^\pm_d(D_f)\le\max_c\sqrt{d\,V_{d,c}}\;\lambda_{d,c}(t)+\frac{d\|t\|_1}{\sqrt n}+\sqrt{\frac{|E|}{n}}\,\|t\| .                         \tag{10}
\]
*Proof.* \(P^-_{\mathscr O_d}=(\mathcal A_d-jj^*)-P^+_{\mathscr O_d}\), (W), and \(A'\ge0\) with \(\|A'\|_1=\sqrt n\mu'\). For (10), \(\sqrt n(\mathcal A_dD_f)_c=(d/\sqrt n)(\tilde\omega_{d,c}+\bar a_{d,c}\langle t,K\mathbf 1_{c+d\mathbb Z}\rangle)\) and \(|j^*D_f|=|\langle a,Kt\rangle|/\sqrt n\). \(\square\)

Hence \(S_{\mathscr O_d}\le\rho_{m_b}+\rho_{m_a}+c^+_d(D_f)\mu'_b+c^-_d(D_f)\mu'_{a_0}+|e_J|\). This is a feasible point of the dual (7) of R289 with \(y=-P^+_{\mathscr O_d}D\); R289 Theorem 5 is the point \(y=+P^+_{\mathscr O_d}D\). The two coincide when one sector of \(\mathscr O_d\) is empty. Neither dominates the other in general (§9). The difference is in what bounds the constant: \(c_\pm\) of R289 needs \(M^\mp\), while \(c^\pm_d(D_f)\) needs the class means of \(D_f\) only.

**The sign test.** At the endpoint \(b\) only classes where the class mean of \(D_f\) exceeds its global mean can produce a debit; at \(a_0\) only classes where it falls below. Up to the two negligible terms of (10), these are classes with positive, respectively negative, covariance \(\tilde\omega_{d,c}\) of the mask with \(Kt\). No retained structural fact forbids that sign. By (I8) the full pairing \(\langle D_f,U\rangle\) is positive at decision size, so the debit sign is the sign of the dominant alignment. Proposition 8 shows a positive bank debit with equality in (9). The finite rows of §9 show both signs on the prescribed bank.

## 6. What a decision-size debit forces

**Proposition 7.** Let \(e\in\mathscr D\), \(\Phi=P_e^=U\), \(|\langle D_f,\Phi\rangle|\ge\delta N_T\), and \(T\) so large that \(\|t\|_1\sqrt{e/n}\,\|\Phi\|\le\delta N_T/2\). Put \(\delta_1=\delta/(2C_U\|t\|)\), \(p_c=(n/e)u_{e,c}^2/\|\Phi\|^2\), \(q_c=\lambda_{e,c}(t)^2/\|Kt\|^2\) and \(\mathscr H=\{c:V_{e,c}\ge\delta_1^2/4\}\). Then

1. \(e\ge\delta_1^2\sqrt T/(4\epsilon_E)\) and \(|\mathscr H|\le4\epsilon_E/\delta_1^2\);
2. every \(c\in\mathscr H\) has mask density \(\delta_1^2/4\le\bar a_{e,c}\le1-\delta_1^2/4\);
3. \(\sum_{c\in\mathscr H}\sqrt{p_cq_c}\ge\delta_1\), so \(\sum_{\mathscr H}p_c\ge\delta_1^2\) and \(\sum_{\mathscr H}q_c\ge\delta_1^2\);
4. \(\dfrac1e\displaystyle\sum_{k=1}^{e-1}|\rho_t(kn/e)|\ge\frac{\delta_1^4\|Kt\|^2}{4\epsilon_E}-\frac{\|t\|^2}{e}\), hence \(\|t\|_1^2\ge\dfrac{n}{2\sqrt p}\Bigl(\dfrac{\delta_1^4\|Kt\|^2}{4\epsilon_E}-\dfrac{\|t\|^2}{e}\Bigr)\).

*Proof.* (2) gives \(\sum_c\sqrt{p_cq_cV_{e,c}}\ge\delta_1\). Off \(\mathscr H\) the sum is below \(\delta_1/2\) since \(\sum_c\sqrt{p_cq_c}\le1\); on \(\mathscr H\), \(\sqrt{V}\le1/2\). Then \(|\mathscr H|\delta_1^2/4\le\sum_cV_{e,c}\le\epsilon_Ee/\sqrt T\), \(V\le\bar a(1-\bar a)\), Cauchy–Schwarz, and (5)–(6) on the class of \(\mathscr H\) with the largest \(q_c\). \(\square\)

So, for one exact order, a bounded number of residue classes are heavy in three ways at once: a fixed share of the endpoint's block energy, a partly occupied mask, and a fixed share of the receiver field's energy. Item 4 states the last as a rotation correlation of the actual squared receiver field at the bank frequencies. For a union of orders only the aggregate \(\sum_{e\in\mathscr D_\sharp}\mathcal V_e(t)\ge(\delta/2C_U)^2\) follows from (3), in line with the R288 audit: no fixed fraction in one exact order is claimed.

## 7. Static obstruction to the covariance route

**Arithmetic premise \((\mathrm H_\times)(d,\ell,\iota)\).** \(d\ge3\) odd, \(\ell\equiv1\bmod4\) prime, \(\ell\nmid d\), \(L=d\ell\mid n\), \(\iota=\pm1\), and for \(k\not\equiv0\bmod L\)
\[
 s\bigl(\tfrac nLk\bigr)=-1\ \ (\ell\mid k),\qquad s\bigl(\tfrac nLk\bigr)=\iota\Bigl(\frac k\ell\Bigr)\ \ (\ell\nmid k).
\]
The symbol on \(\mu_L\) is all negative on \(\mu_d\) and constant on the other cosets of \(\mu_d\) inside \(\mu_L\). Let \(\eta_\ell(i)=\bigl(\tfrac{i/d}{\ell}\bigr)\) on \(d\mathbb Z\) and zero elsewhere.

**Proposition 8.** Assume \((\mathrm H_\times)\) and \(0<\lambda\le1\). Then, exactly,
\[
 K\mathbf 1_{d\mathbb Z}=\tfrac1d-\mathbf 1_{d\mathbb Z},\qquad
 K\mathbf 1_{L\mathbb Z}=\frac{\iota\,\eta_\ell}{\sqrt\ell}-\frac{\mathbf 1_{d\mathbb Z}}{\ell}+\frac1L ,
\]
and the following static triple satisfies:

1. *Endpoint.* \(F=(1+\lambda/\sqrt\ell)\mathbf 1_{d\mathbb Z}-\lambda\iota\eta_\ell+\lambda\sqrt\ell\,\mathbf 1_{L\mathbb Z}\ge0\), \(Q_+F=0\), \(\mu=j^*F=(\sqrt n/d)(1+2\lambda/\sqrt\ell)\), \(\|F\|^2/\mu^2=d(1+2\lambda^2)(1+O(\ell^{-1/2}))\), \(\|P^-_{\mathscr O_d}F\|^2=(d-1)\mu^2=M^-_{\mathscr O_d}\mu^2\).
2. *Mask.* \(F\) takes the values \(1+\lambda/\sqrt\ell\mp\lambda\) on \(d\mathbb Z\setminus L\mathbb Z\), a larger value on \(L\mathbb Z\) and zero elsewhere. Any level cut \(a=\mathbf 1\{q_0<F\le q_1\}\) between them is \(\mathbf 1_B\), \(B=\{i\in d\mathbb Z:\iota\eta_\ell(i)=-1\}\). It has density \((\ell-1)/2\ell\) and variance \(\to1/4\) on the heavy class and vanishes on the other classes.
3. *Receivers.* \(t=-\mathbf 1_{L\mathbb Z}/\|\mathbf 1_{L\mathbb Z}\|\le0\) on the \(n/L\) deepest sites of \(F\); \(D=aKt=\mathbf 1_B(\ell^{-1/2}+\ell^{-1}-L^{-1})/\sqrt{n/L}\ge0\), \(\|D\|^2\to1/2\), and \(\lambda_{d,0}(t)^2/\|Kt\|^2\to1\).
4. *Debit.* \(\langle D,P^-_{\mathscr O_d}F\rangle=\mu\,c^+_d(D)=\mu\,\dfrac{d-1}{2\sqrt d}\,(1+O(\ell^{-1/2}))>0\), with equality in (9) at zero window cost, and the class-mean part \(r_\Phi\) is \(O(\ell^{-1/2})\) of it.
5. *Scales.* With \(\mu\asymp1\), \(d\asymp\sqrt T\), \(\ell\asymp T\): energy \(\asymp\sqrt T\); heavy-class level \(\asymp1/T\) inside the donor cuts; \(|B|\asymp T^{5/2}\); \(n/L\asymp\sqrt n\) receivers at depth \(\asymp T^{-1/2}\asymp\theta\); \(\|t\|_1\asymp T^{3/4}\); debit \(\asymp N_T\).
6. *Consistency with the inherited arithmetic.* \((\mathrm H_\times)\) gives \(\sum_{\xi\in(n/L)\mathbb Z}s(\xi)s(\xi+jn/d)=L-2\) for \(d\nmid j\), while (I6) bounds this sum by \(2\sqrt p\). So \((\mathrm H_\times)\) requires \(L\le2\sqrt p+2\), i.e. at least \(\approx0.354\sqrt n\) receivers; (I7) allows \(C_*\sqrt n/(16\eta^2)\) asymptotically. The norm relations \(s(mk)=\prod_{j\bmod m}s(k+jL/m)\), forced by \(\prod_j(1-\zeta\omega_m^j)=1-\zeta^m\), hold when every prime factor of \(d\) is a square modulo \(\ell\); that condition is necessary.

*Proof.* \(\widehat{\mathbf 1_{L\mathbb Z}}\) is \(n/L\) on \((n/L)\mathbb Z\), so \(K\mathbf 1_{L\mathbb Z}(i)=L^{-1}\sum_{k\ne0}s(\tfrac nLk)e(ki/L)\). The part \(\ell\mid k\) is \(-(d\mathbf 1_{d\mathbb Z}-1)/L\). By the Chinese remainder theorem and the Gauss sum for \(\ell\equiv1\bmod4\) the other part is \(\iota d\sqrt\ell\,\eta_\ell/L\). Then \(F=\mathbf 1_{d\mathbb Z}+\lambda\sqrt\ell(I-K)\mathbf 1_{L\mathbb Z}+\text{const}\), and \((P+K)(I-K)=0\), \(Q_+\mathbf 1_{d\mathbb Z}=0\). Item 4: \(P^-_{\mathscr O_d}F=(1+2\lambda/\sqrt\ell)(\mathbf 1_{d\mathbb Z}-1/d)\) and \(|B|=(n/L)(\ell-1)/2\). Item 6: \(\mathbf 1_{(n/L)\mathbb Z}(\xi)=(L/n)\sum_{x\in L\mathbb Z}e_n(-\xi x)\), so the sum equals \(L\sum_{x\in L\mathbb Z}J_x(\kappa)\). \(\square\)

**What the model satisfies.** Positivity; exact vanishing of the positive sector; one mean; the endpoint energy scale; the R289 energy certificate with equality; R289 Proposition 10, since the mask is not class-constant and its class-mean part is negligible; the necessary conditions of R289 Proposition 11 and of Proposition 7 above, namely a heavy endpoint class, a partly occupied mask and a receiver field concentrated on that class; receivers that are sparse, nonnegative in \(-t\), and located at the deepest sites; a mask that is a level set of the endpoint; the adjoint \(D=aKt\); the two-shift bound (I6) when \(L\le2\sqrt p+2\); the norm relations. The pairing is positive, which is the debit sign.

**What it is not.** There are no times, no second endpoint (\(A_{a_0}\) is set to zero), no warm orbit, no \(\nu\), \(f\), \(W\)-cut, clipping, \(J'\), hinge threshold or price. It is not shown to be reachable by the midpoint recurrence. It is not a counterexample to (A) or to the boxed assertion, and no qualifying family is exhibited. Its premise fixes \(\asymp\sqrt p\) Legendre signs. Genuine primes with \((\mathrm H_\times)(3,13,\pm)\) exist (§9), with \(\ell=13\ll T\) and \(n/L\gg\sqrt n\), so outside the scaling of item 5. Whether \((\mathrm H_\times)\) holds with \(\ell\to\infty\) along any primes is unknown; no heuristic is used.

**What it decides.** The proposition "positivity, one mean per endpoint window, the positive-sector bound, receiver sparsity, a level-set mask with within-class oscillation, and complete two-shift sums bound \(S_\sharp\) by \(o(N_T)\) or give it a sign" is false as an implication. The missing input is exactly item 4 of Proposition 7: the rotation correlation of the squared receiver field at bank frequencies. In the model it is maximal; (I6) bounds it only by a constant at \(|S|\asymp\sqrt p\).

## 8. Ledger, overlap, and what remains of the score

| Step | Statement | Loss, sign |
|---|---|---|
| Lemma 1 | class-load form | exact, signed; class-mean remainder \(O(\sqrt kT^{-1/4})\) |
| Theorem 2, (3) | three profiles per class | absolute; Cauchy–Schwarz within a class and over disjoint blocks |
| Corollary 3 | product with R289 (3) | absolute; needs \(\Lambda_\sharp\le\sqrt T/4\) for the arithmetic factor |
| Lemma 4 | class loads by complete sums | exact identity (5); (6) uses (I6) |
| Corollary 5 | light and deep receivers | absolute, fixed \(M\) through \(\epsilon_E\); factor \(\sqrt{k_\sharp}\) |
| Theorem 6 | class-mean certificate | one-sided in each direction; one mean per endpoint window |

No mean is charged twice and no part of \(P_M^*\), \(V\) or \(\Theta\) is used. \(J_{\rm tail}\) keeps the full bank \(\Lambda\). After (8) the score terms that remain are all of them: the truncated \(S_\sharp\), \(W_{\rm pre}\), \(W_{\rm int}\), \(-V\) and \(-\Theta\).

**Overlap.** Lemma 1 is R289 (8) and the coordinator's R288 draft (3). The low-variance cut and the count of irregular classes are the coordinator's R288 draft (4), and the short-order consequence of §3 is its coefficient estimate. The second Cauchy–Schwarz split is R289 Proposition 11 item 4. New here: the receiver class load as the third factor, its identity with the two-shift sums and the resulting bound (6); the product bound (4); the receiver deletion and depth localisation (7)–(8); the class-mean certificate with (10); Proposition 7 items 3–4; and the static model with its consistency window.

**Relation to \((\star)\).** \((\star)\) of R289 is unsigned and holds under arithmetic on \(\sigma_\sharp\) or under anti-concentration of the endpoint displacement law. The factor \(\sum_e\mathcal V_e(t)\) is a different quantity: it holds under anti-concentration of the donor set or of the receiver field in residue classes, and has no kernel \(\sigma\). It does not repeat the global kernel bound. Failure of either sufficient test is not a debit.

## 9. Finite evidence and replay

`paley-290-bad-order-signed-covariance-verify.py` prints 65 JSON rows after checking the SHA-256 of the five exported sources, the checkpoint and the R289 verifier it imports.

**Certified rows (1024-bit Arb; equalities enclosed below \(10^{-50}\), inequalities up to a tie at that tolerance).** The three inherited main timings \(p=53,97,181\) are rebuilt through the pinned R279–R285 constructors with the actual mask, \(\nu\), \(t\), \(D_f\), \(J'\), \(w'\) and both endpoints. For the prescribed bank, a wider finite-only bank of all orders \(e<n\), and every single order, the script checks: the convolution form of \(K\); (I6) for every \(x\) and every \(\kappa\); identity (5) for \(\rho_t\) at every \(\kappa\) and for every class load; (6); Lemma 1 with the exact covariance sums; both forms of (2) and the R289 split; (3); the exact projection Cauchy–Schwarz; the split of \(S\) over the two receivers with \(J'\) frozen and (7) for each part; and, for every divisor-closed bank \(\mathscr O_d\), the three-term identity and (9) on every window at both endpoints, (10), and the resulting interval for \(S_{\mathscr O_d}\) next to the R289 twin interval.

| Row, bank | \(S_{\mathscr O}\) | exact \(\|P^-D_f\|\|P^-U\|\) | tri-local (2) | \(\sum_e\mathcal V_e(t)\) | cap from (6) | largest class-load share |
|---|---:|---:|---:|---:|---:|---:|
| 53, prescribed \(\{2\}\) | .036104 | .038496 | .18773 | .085749 | .29807 | .70775 |
| 53, wide \(\{2,13\}\) | .14604 | .15919 | .64649 | .11739 | .86994 | .70775 |
| 97, prescribed \(\{2\}\) | 0 | 0 | 0 | .22013 | .59203 | .56250 |
| 97, wide (8 orders) | .14371 | .27934 | 1.3287 | 1.5443 | 12.422 | .56250 |
| 181, prescribed \(\{2\}\) | −.0030968 | .0030489 | .010389 | .014926 | .033820 | .53134 |
| 181, wide (10 orders) | .026985 | .083599 | .46605 | .13269 | 1.0295 | .53134 |

Each timing has two receivers at one depth, so \(N_{\rm eff}=2\); \((2\sqrt p/n)\|t\|_1^2/\|t\|^2\) is \(1.12,\ .821,\ .598\) and the largest \(n|J_x(\kappa)|/2\sqrt p\) is \(.936,\ .925,\ .993\). The sign of \(S\) on the prescribed bank is positive at 53 and negative at 181. On the 20 wide closures the class-mean interval is narrower than the twin interval at \(p=97\), \(d=8,12,16,24\) (for \(d=8\): \([-2.304,2.307]\) against \([-2.684,2.735]\)) and at \(p=181\), \(d=10,15,30\); it is wider at \(p=53\), \(d=13\) and \(p=181\), \(d=6,9,18,45\); the two agree on the other eight, which include every closure with an empty sector. At these sizes \(a_0\le2\), the window term dominates, and the tri-local bound is far above the exact projection bound. These rows test algebra and signs only.

**Float64 survey of (I6).** For \(p=13,53,97,181,401,1009,2017,5281\) the largest \(n|J_x(\kappa)|/\sqrt p\) over all \(x\) and \(\kappa\ne0\) is \(1.109,1.872,1.850,1.987,1.964,1.968,1.992,1.994\), below the inherited \(2\).

**Static model, synthetic symbol (float64, a model, not a prime).** On \(\mathbb Z/L\) with the product pattern, \(\lambda=1/2\): the integer norm relations, the two kernel identities, \(F\ge0\), \(Q_+F=0\), the level-set mask, \(D\ge0\), the closed form of the debit and equality in (9) are asserted with residuals below \(10^{-9}\).

| \((d,\ell)\) | \(L\) | debit\(/(\mu\sqrt d)\) | \(\|P^-F\|^2/\mu^2\) | cosine of \(D\) with \(P^-F\) | mask density on heavy class | receiver load share | class-mean part / debit |
|---|---:|---:|---:|---:|---:|---:|---:|
| (3,13) | 39 | .36458 | 2 | .55470 | .46154 | .98246 | .156 |
| (7,29) | 203 | .47966 | 6 | .64327 | .48276 | .99576 | .137 |
| (15,61) | 915 | .51387 | 14 | .67751 | .49180 | .99898 | .107 |
| (27,13) | 351 | .56315 | 26 | .66667 | .46154 | .99725 | .211 |
| (33,37) | 1221 | .54695 | 32 | .68684 | .48649 | .99921 | .138 |
| (3,1009) | 3027 | .33999 | 2 | .57706 | .49950 | .99978 | .021 |
| (45,181) | 8145 | .52152 | 44 | .69727 | .49724 | .99988 | .068 |

**Genuine primes with the pattern (exact integers, then float64).** Among the 338 506 primes \(p\equiv1\bmod156\) below \(3\cdot10^8\), 83 satisfy \((\mathrm H_\times)(3,13,\pm)\); the smallest is \(p=472057\) with \(\iota=-1\) in the repository's labelling. There \(n=236028\), \(T=62\), \(d=3\) is a tested order, and the sub-symbol on \(\mu_{39}\) and its norm relations are checked in integers. The static identities of Proposition 8 are then checked on the genuine \(K\) of that prime in float64 (residuals below \(10^{-9}\)): debit\(/(\mu\sqrt d)=.36458\), \(\|P^-F\|^2/\mu^2=2\), receiver load share \(.98246\). This instance has \(6052\) receivers against \(\sqrt n\approx486\) and \(\ell=13\) against \(T=62\). It shows that the pattern is not excluded algebraically. It is a static configuration on a genuine kernel, not an orbit, and it is outside the decision scaling.

None of these rows has \(a_0>2\) with the actual receiver, a top-band order tending to infinity, or a qualifying prime. They are not evidence for or against the estimate proposed below on qualifying families.

~~~sh
set -o pipefail
.venv/bin/python -B research/paley-290-bad-order-signed-covariance-verify.py \
  | cmp - research/paley-290-bad-order-signed-covariance-verify.jsonl
pandoc -f markdown+tex_math_single_backslash -t json \
  research/native-claude-bad-order-signed-covariance-290.md > /dev/null
shasum -a 256 research/native-claude-bad-order-signed-covariance-290.md \
  research/paley-290-bad-order-signed-covariance-verify.py \
  research/paley-290-bad-order-signed-covariance-verify.jsonl
~~~

The run takes about six seconds. Checker SHA-256 `3baa97ea33946c1f40c0bd78aeb6b13888721d9b566950d07b03d060eba855b2`; archive SHA-256 `45a46edbcc399657e7abce5177b02efebf0468e9f2762c427b2ec3c54c936ea6`. Float rows are rounded to eight significant digits and may differ in last digits on another platform; the Arb assertions are the certified part.

## Verdict

**Inconclusive for \(S_\sharp\). The covariance route is supported as a narrowing and refuted as a complete or signed payment.**

| Claim | Status | Exact scope |
|---|---|---|
| Lemma 1, Theorem 2, (3), Lemma 4, Theorem 6 with (9)–(10) | proved | every prime \(p\equiv1\bmod4\), every \(d\mid n\), the actual \(a,t,D_f\); (6) uses the inherited \(\lvert J_x(\kappa)\rvert\le2\sqrt p/n\) |
| Corollary 3: \(\lvert S_\sharp\rvert/N_T\lesssim(\Lambda_\sharp/\sqrt T)^{1/4}(\sum_{e\in\mathscr D_\sharp}\mathcal V_e(t))^{1/2}\) | proved | decision class, \(T\ge16\), \(\Lambda_\sharp\le\sqrt T/4\); no \(P_M^*\) |
| Corollary 5 and (8): light and deep receivers removed from \(S_\sharp\) | proved | decision class at fixed \(M\) through \(\epsilon_E\); loss \(\sqrt{k_\sharp}\); no \(P_M^*\); the boxed assertion is equivalent with the truncated \(S_\sharp\) |
| Proposition 7 | proved | one exact order at fixed \(M\); for unions only the aggregate \(\sum_e\mathcal V_e\) |
| \(\sum_{e\in\mathscr D_\sharp}\mathcal V_e(t)\to0\) pays the bank | conditional | not proved on qualifying primes; (I6) gives only a constant at \(\lvert S\rvert\asymp\sqrt p\) |
| Proposition 8 | exact static model | conditional on \((\mathrm H_\times)\); a model with a synthetic symbol, plus finite genuine instances at \((3,13)\) outside the scaling; not cofinal, not an orbit, not an obstruction to R287 (7) |
| Finite rows | evidence only | three Arb timings with \(a_0\le2\) and two receivers; float survey, model and pattern rows are diagnostics |

Not established: \(S_\sharp=o(N_T)\), any sign of \(S_\sharp\), the payment of \(W_{\rm pre}+W_{\rm int}\) by \(V+\Theta\), a qualifying cofinal family, the growing-energy and ordered Jacobi stages, or the ordinary theta limit. The hypotheses of the class are unchanged: genuine primes, fixed \(\eta,\varepsilon\) and energy constants, \(H\ge\varepsilon N_T\), both zero starts with the common unit mark and the original floors, the actual masks and receiver, the full bank in the complementary field, prime limsup first at fixed \(M\), and the whole \(P_M^*\) charged once.

**Mechanism retired.** "Within-class mask oscillation plus receiver sparsity gives a signed bound for \(S_\sharp\)" is retired as stated. The exact reason is criticality: the receiver enters through complete two-shift sums of size \(2\sqrt p/n\) weighted by \(\|t\|_1^2\), and (I7) allows \(\|t\|_1^2\) up to \(\asymp\sqrt n\,\|t\|^2\) in the class, so the bound is a constant; the static model attains it with the debit sign.

**One ranked next estimate.** Prove, at fixed \(M\) along qualifying primes, the variance-weighted receiver load estimate
\[
 \sum_{e\in\mathscr D_\sharp}\ \sum_{c\bmod e}V_{e,c}\,\bigl\|\mathbf 1_{c+e\mathbb Z}\,K\bigl(t\,\mathbf 1_{r\le G\sqrt{k_\sharp}\theta}\bigr)\bigr\|^2\ \longrightarrow\ 0 .
\]
By (8), and (3) applied to the truncated receiver, it gives \(S_\sharp=o_M(N_T)\) and removes the bank from the boxed assertion, with no estimate on \(\chi_p(1-\zeta)\) at roots of unity of bad order. It holds if \(\mathscr D_\sharp\) is empty, if the donor set \(E\) has density \(o(1/k_\sharp)\) in every residue class of each residual order, or if the squared field of the shallow receivers has share \(o(1/k_\sharp)\) in every such class; by (5) the last is a bound on \(e^{-1}\sum_{k\ne0}|\rho_\tau(kn/e)|\) for the truncated receiver \(\tau\), a bilinear form with the complete sums \(J_{r-q}(\kappa)\). It fails in the static model. Conversely, by (3) and (8), a debit \(|S_\sharp|\ge\delta N_T\) keeps the left side above \((\delta/2C_U)^2\) eventually, so the estimate is the exact orbit-side alternative to the arithmetic factor of (4). The quantity is computable in every finite replay (column \(\sum_e\mathcal V_e\) above, there with the full receiver).
