# R289 · A simultaneous window certificate for the bad bank

**Investigator verdict: inconclusive for the residual bad bank, with a supported narrowing.** One convolution kernel \(\sigma_{\rm bad}\) covers every exact-order block of \(P_{\rm bad}\) at once and is charged against a single endpoint mean. It gives two certificates and one obstruction.

- **Supported, unconditional.** A joint energy certificate (Theorem 2) and a signed certificate tested against the actual pre-projection field \(D_f\) (Theorem 5). Each exact order \(e\) with \(\max_c[-\sigma_e(c)]_+\le\sqrt T/(\tau(n)G^4)\) is paid at \(O(N_T/G)\), uniformly in \(M\), without \(P_M^*\) (Corollary 4). The bad bank narrows to the remaining orders \(\mathscr D_\sharp\).
- **Conditional.** The whole bad bank is paid under one one-sided bound on the summed kernel, \(M^-_\sharp=o(\sqrt T)\), or with a better rate under the two-sided \(\Sigma^*_\sharp=o(\sqrt T)\). Neither carries a divisor-count factor. Neither is proved on qualifying primes.
- **Obstruction to the relaxation.** A certificate that keeps only nonnegativity, one mean and the positive-sector window cannot avoid arithmetic. Its exact value is an invariant of \(\chi_p(1-\zeta)\) on the bad roots of unity, and one order with an all-negative sub-symbol gives it decision size (Proposition 9). This is a static obstruction. It is not an orbit counterexample, and no qualifying family is exhibited.
- **Orbit constraint not captured.** The receiver field \(t=\nu Kf\) lives on \(|S|\ll T^{3/2}\) sites. The static extremiser then pairs to \(O(T^{-1/4+o(1)})\) unless the donor mask varies inside the heavy classes (Proposition 10).

Sole native report for the call `bad-bank-simultaneous-window`, candidate `cand:delayed-window-negative-tail`. It uses the audited split of [R288 audit](gpt-independent-audit-288.md) (A) and the orbit facts of the [R288 quotient study](native-claude-quotient-endpoint-price-288.md). No term of \(P_M^*\) is spent and R288 §5(c) is not used. The sibling R289 report was not read. Independent review is pending; this is not an acceptance.

## 1. Operands and inherited inputs

Genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(G=\log(2+T)\), \(N_T=T^{1/4}\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), counting norms, \(j=\mathbf 1/\sqrt n\). \(K\) is the real even convolution with symbol \(s(\xi)=\chi_p(1-g_*^{2\xi})\), \(Q_\pm=(P\pm K)/2\). The cold orbit starts at zero with unit mark and zero bulk floor, \(A_t,C_t=(\phi(x_t)\mp x_t)/2\ge0\), \(\delta_t=x_{t+1}-x_t\), \(\mu_t=j^*A_t\), \(U=A_b-A_{a_0}\), \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\), \(C_1=\max(C_*,1)\). The remaining operands (\(a=\mathbf 1_Em_0\), \(\nu\), \(f\), \(t=\nu Kf\), \(D_f=aKt\), \(J'\), \(R=R_{J'}\), \(w'=RD_f\)) are those of the audit, unchanged.

**The bad bank.** \(\mathscr D=\{d\mid n:2\le d\le\max(2,\lfloor\sqrt T\rfloor)\}\), \(\mathscr D_{\rm good}=\{d\in\mathscr D:(1+\Gamma_d)\tau(n)^2G^4\le\sqrt T\}\) and
\[
 \mathscr D_{\rm bad}=\{e\in\mathscr D:\ e\nmid d\ \text{for every }d\in\mathscr D_{\rm good}\},\qquad
 P_{\rm bad}=\sum_{e\in\mathscr D_{\rm bad}}P_e^{=},\qquad
 S_{\rm bad}=\langle P_{\rm bad}w',P_{\rm bad}U\rangle .
\]
\(P_e^=\) is the exact-order negative block, so the blocks are disjoint and \(P_{\rm bad}=P_{\Lambda\setminus\Lambda_{\rm good}}\). Since \(\Gamma_e\le e-1\), every \(e\in\mathscr D_{\rm bad}\) exceeds \(\sqrt T/(\tau(n)^2G^4)\). Put \(k=|\mathscr D_{\rm bad}|\le\tau(n)\).

**Inherited inputs used.** (I1) \(A_t\ge0\), \(Q_+A_t=Q_+\delta_t\), \(\mu_t^2=1-\tfrac12(\|x_{t+1}\|^2-\|x_t\|^2)-\tfrac12\|\delta_t\|^2\), \(\|A_{s+r}-A_s\|\le\sqrt{2r}\), \(\|x_{s+r}-x_s\|\le\sqrt{2r}\). (I2) \(\|D_f\|+\|t\|+\|w'\|\ll_{\eta,\varepsilon}1\). (I3) \(\operatorname{supp}D_f\subseteq E\) with \(\epsilon_E:=|E|\sqrt T/n=O_{\eta,M}(1)\). (I4) \(\operatorname{supp}t\subseteq S\), \(|S|\ll T^{3/2}\). (I5) \(\|(I_{J'}^*Q_-I_{J'})^{-1}\|\le4\) eventually and \(|J'|=O(\sqrt n)\). Sections 2–3 use only (I1), (I2) and the energy bound, so they are uniform in \(M\). Sections 4 and 6 use (I3)–(I5) at fixed \(M\); the qualifying-prime limsup is taken first.

**Windows.** For \(t\in\{a_0,b\}\) and \(1\le m\le a_0\) let \(A'_{t,m}=m^{-1}\sum_{u=t-m}^{t-1}A_u\) and \(\mu'=j^*A'_{t,m}\). By (I1),
\[
 A'_{t,m}\ge0,\qquad \|A_t-A'_{t,m}\|\le\sqrt{2m},\qquad \|Q_+A'_{t,m}\|\le\sqrt{2/m},\qquad
 \mu'^2\le1+\frac{\|x_{t-m}\|^2}{2m}\le3+\frac{C_1\sqrt T}{m}.            \tag{W}
\]
The second bound uses the telescope \(\sum_uQ_+A_u=Q_+(x_t-x_{t-m})\). The last uses \(\|x_{b-m}\|^2\le2C_*\sqrt T+4m\) and \(\|x_{a_0-m}\|^2\le2\sqrt T\).

## 2. One kernel for all orders

For a set \(\mathscr O\) of divisors \(e\ge2\) of \(n\) let \(Z_{\mathscr O}\) be the nonzero frequencies of order in \(\mathscr O\), \(P^\mp_{\mathscr O}\) the projections on its negative and positive modes, \(\Pi_{\mathscr O}=P^-_{\mathscr O}+P^+_{\mathscr O}\), and
\[
 \sigma_{\mathscr O}(c)=\sum_{\xi\in Z_{\mathscr O}}s(\xi)e^{2\pi i\xi c/n}=\sum_{e\in\mathscr O}\sigma_e(c),\qquad
 \sigma_e(c)=\sum_{\zeta\ \text{of exact order }e}\chi_p(1-\zeta)\,\zeta^{c}\qquad(c\in\mathbb Z/n).
\]
\(\sigma_{\mathscr O}\) is real and even, \(\sigma_e\) depends on \(c\bmod e\), \(\sigma_{\mathscr O}(0)\) is the number of positive minus negative modes, and \(\sum_c\sigma_{\mathscr O}(c)^2=n|Z_{\mathscr O}|\). Put
\[
 M^\mp_{\mathscr O}=\max_{c\in\mathbb Z/n}[\mp\sigma_{\mathscr O}(c)]_+,\qquad
 \Sigma^*_{\mathscr O}=\max(M^-_{\mathscr O},M^+_{\mathscr O})\le|Z_{\mathscr O}|,\qquad
 M^-_{\mathscr O}\le\sum_{e\in\mathscr O}M^-_e .
\]

**Lemma 1.** \(P^-_{\mathscr O}-P^+_{\mathscr O}=-K\Pi_{\mathscr O}\), a convolution with kernel \(-\sigma_{\mathscr O}(i-j)/n\). Hence for all real \(D,F\)
\[
 \langle D,P^-_{\mathscr O}F\rangle=\langle P^+_{\mathscr O}D,Q_+F\rangle-\frac1n\sum_{i,j}D_iF_j\,\sigma_{\mathscr O}(i-j).  \tag{1}
\]
The Fourier multiplier of \(K\Pi_{\mathscr O}\) is \(s\mathbf 1_{Z_{\mathscr O}}\). \(\square\)

The projection \(P^-_{\mathscr O}\) alone has the positive-definite kernel \((2n)^{-1}\sum_{e}(c_e-\sigma_e)\), with \(c_e\) the Ramanujan sum and peak \(|Z^-_{\mathscr O}|/n\) at zero. The telescope removes \(c_e\): the positive twin costs only \(\|Q_+F\|\). This is the entire mechanism below.

## 3. The joint energy certificate, with one mean

**Theorem 2.** For every \(F\ge0\) with \(\mu=j^*F\) and every \(\mathscr O\),
\[
 \|P^-_{\mathscr O}F\|^2\le\|P^+_{\mathscr O}F\|^2+M^-_{\mathscr O}\,\mu^2 .               \tag{2}
\]
*Proof.* (1) with \(D=F\) gives \(\|P^-F\|^2-\|P^+F\|^2=-n^{-1}\sum_{i,j}F_iF_j\sigma_{\mathscr O}(i-j)\le M^-_{\mathscr O}(\sum_iF_i)^2/n\), since all products are nonnegative. \(\square\)

The mean is used once for all orders. For the divisor closure of one \(d\), \(\sigma_{\mathscr O}=d\kappa_d\) and \(M^-=\max(dL_d,N_d-P_d)\), which is R288 Theorem 1 up to its treatment of the diagonal. Equality holds for \(F=\mathbf 1_{e\mathbb Z}\) when all nonzero modes of order dividing \(e\) are negative.

**Corollary 3 (both endpoints).** In the class with \(T\ge16\), let \(\Lambda=\max(M^-_{\mathscr O},1)\le\sqrt T/4\). For \(t\in\{a_0,b\}\)
\[
 \|P^-_{\mathscr O}A_t\|^2\le(10+2C_1)\sqrt{\Lambda\sqrt T},\qquad
 \frac{|S_{\mathscr O}|}{N_T}\le2\sqrt{10+2C_1}\;\|w'\|\Bigl(\frac{\Lambda}{\sqrt T}\Bigr)^{1/4},\qquad
 S_{\mathscr O}:=\langle P^-_{\mathscr O}w',P^-_{\mathscr O}U\rangle .                                 \tag{3}
\]
*Proof.* Take \(m=\lceil\sqrt{\Lambda\sqrt T}\rceil\le a_0\) in (W) and apply (2) to \(A'_{t,m}\): \(\|P^-A_t\|^2\le4m+4/m+6M^-+2C_1M^-\sqrt T/m\). Each term is at most \(6,1,3,2C_1\) times \(\sqrt{\Lambda\sqrt T}\). Then use the triangle inequality for \(U\) and Cauchy–Schwarz. \(\square\)

**Corollary 4 (narrowing).** Let
\[
 \mathscr D_\sharp=\Bigl\{e\in\mathscr D_{\rm bad}:\ M^-_e=\max_{c}\Bigl[-\!\!\sum_{\zeta\ \text{of order }e}\!\!\chi_p(1-\zeta)\zeta^c\Bigr]_+>\frac{\sqrt T}{\tau(n)G^4}\Bigr\}.
\]
Then \(S_{\rm bad}=S_\sharp+O_{\eta,\varepsilon}(N_T/G)\) for every prime of the class and every \(M\). The split is by disjoint exact-order projections, so (A) is equivalent to the same statement with \(P_\sharp\) in place of \(P_{\Lambda\setminus\Lambda_{\rm good}}\), and \(J_{\rm tail}\) keeps the full \(\Lambda\). *Proof.* \(\mathscr O=\mathscr D_{\rm bad}\setminus\mathscr D_\sharp\) has \(M^-_{\mathscr O}\le\sqrt T/G^4\); apply (3). \(\square\)

**Conditional payment \((\mathrm H^-)\).** If \(M^-_{\mathscr D_\sharp}/\sqrt T\to0\) along qualifying primes, then \(S_{\rm bad}=o_{\eta,\varepsilon}(N_T)\) uniformly in \(M\). The hypothesis is one-sided and concerns the single sum \(\sum_{e\in\mathscr D_\sharp}\sigma_e(c)\) at a common shift \(c\). It is implied by, and weaker than, separate bounds \(\sum_eM^-_e=o(\sqrt T)\).

## 4. A signed certificate against the actual field

\(P_{\rm bad}w'\) lies in the negative sector and has no positive twin. The field before the projection does. For real \(D\) put
\[
 \tau_{\mathscr O}(D)=P^-_{\mathscr O}D-P^+_{\mathscr O}D=-K\Pi_{\mathscr O}D,\qquad
 c_\pm(D)=\sqrt n\,\max_j[\pm\tau_{\mathscr O}(D)_j]_+ .
\]

**Theorem 5.** For every real \(D\), \(t\in\{a_0,b\}\), \(1\le m\le a_0\), with \(\mu'=j^*A'_{t,m}\),
\[
 -\rho_m(D)-c_-(D)\mu'\ \le\ \langle D,P^-_{\mathscr O}A_t\rangle\ \le\ \rho_m(D)+c_+(D)\mu',\qquad
 \rho_m(D)=\|P^-_{\mathscr O}D\|\sqrt{2m}+\|P^+_{\mathscr O}D\|\sqrt{2/m},               \tag{4}
\]
\[
 c_+(D)\le\frac{\|D_+\|_1M^-_{\mathscr O}+\|D_-\|_1M^+_{\mathscr O}}{\sqrt n},\qquad
 c_-(D)\le\frac{\|D_-\|_1M^-_{\mathscr O}+\|D_+\|_1M^+_{\mathscr O}}{\sqrt n},\qquad
 c_\pm(D)\le\frac{\|D\|_1\Sigma^*_{\mathscr O}}{\sqrt n}.                              \tag{5}
\]
*Proof.* Exactly, \(\langle D,P^-A_t\rangle=\langle P^-D,A_t-A'\rangle+\langle P^+D,Q_+A'\rangle+\langle\tau(D),A'\rangle\). Bound the first two terms by (W). Since \(A'\ge0\), \(\langle\tau,A'\rangle\le\max_j\tau_j\,\|A'\|_1=c_+\mu'\). For (5), \(\tau(D)_j=-n^{-1}\sum_iD_i\sigma(i-j)\). \(\square\)

This is a feasible point of the exact dual of §5: \(\omega=P^-_{\mathscr O}D\), \(y=P^+_{\mathscr O}D\), \(c=c_+(D)\). The sign of \(D\) and the sign of \(\sigma\) are both kept.

**Corollary 6 (the actual pairing).** With \(\beta=(I_{J'}^*Q_-I_{J'})^{-1}I_{J'}^*Q_-D_f\),
\[
 S_{\mathscr O}=\langle D_f,P^-_{\mathscr O}A_b\rangle-\langle D_f,P^-_{\mathscr O}A_{a_0}\rangle+e_J,\qquad
 e_J=-\langle I_{J'}\beta,P^-_{\mathscr O}U\rangle,\quad
 |e_J|\le4\|D_f\|\sqrt{\frac{|Z^-_{\mathscr O}||J'|}{n}}\,\|P^-_{\mathscr O}U\| .
\]
Hence for all windows \(m_b,m_a\)
\[
 S_{\mathscr O}\le\rho_{m_b}(D_f)+\rho_{m_a}(D_f)+c_+(D_f)\mu'_b+c_-(D_f)\mu'_{a_0}+|e_J|,
\]
and the lower bound exchanges \(c_+\) and \(c_-\). In the class, \(|e_J|=O(N_TT^{-1/2+o(1)})\).

**Corollary 7 (rate).** Let \(T\ge16\) and \(\Lambda'=\max(\Sigma^*_{\mathscr O},1)\le\sqrt T/2\). By (I3), \(\|D_f\|_1/\sqrt n\le\sqrt{\epsilon_E}\,T^{-1/4}\|D_f\|\), and \(m_b=m_a=\lceil\Lambda'\rceil\) gives
\[
 |S_{\mathscr O}|\le2\|D_f\|\bigl(4+\sqrt{\epsilon_E}(2+\sqrt{C_1})\bigr)\sqrt{\Lambda'}+|e_J|
 =O_{\eta,\varepsilon,M}\Bigl(N_T\Bigl(\frac{\Lambda'}{\sqrt T}\Bigr)^{1/2}\Bigr)+O(N_TT^{-1/2+o(1)}).   \tag{6}
\]
The exponent is \(1/2\) against \(1/4\) in (3). The price is the constant \(\epsilon_E\), which depends on \(M\), and a two-sided kernel bound. Under \((\mathrm H^\pm)\): \(\Sigma^*_{\mathscr D_\sharp}/\sqrt T\to0\), \(S_{\rm bad}=o_M(N_T)\) at each fixed \(M\).

**Corollary 8 (displacement law).** Let \(q_t(c)=\sum_j|D_f(j+c)|A'_t(j)/(\|D_f\|_1\|A'_t\|_1)\), a probability on \(\mathbb Z/n\). For every \(\Lambda_0\ge0\)
\[
 |\langle\tau_{\mathscr O}(D_f),A'_t\rangle|\le\frac{\|D_f\|_1\mu'}{\sqrt n}\sum_c|\sigma_{\mathscr O}(c)|\,q_t(c)
 \le\frac{\|D_f\|_1\mu'}{\sqrt n}\Bigl(\Lambda_0+\sum_c\bigl[|\sigma_{\mathscr O}(c)|-\Lambda_0\bigr]_+q_t(c)\Bigr).
\]
By Parseval the set \(\mathcal X=\{|\sigma_{\mathscr O}|>\Lambda_0\}\) has density at most \(|Z_{\mathscr O}|/\Lambda_0^2\). With \(\mathscr O=\mathscr D_\sharp\), \(\Lambda_0=\sqrt T/G^2\) and \(m_b=m_a=\lceil\sqrt T/G^2\rceil\) this yields, at fixed \(M\),
\[
 \frac{|S_\sharp|}{N_T}\ \ll_{\eta,\varepsilon,M}\ \frac1G+G\max_{t\in\{a_0,b\}}\frac{1}{\sqrt T}\sum_{c\in\mathbb Z/n}\Bigl[\,|\sigma_\sharp(c)|-\frac{\sqrt T}{G^2}\Bigr]_+q_t(c).          \tag{$\star$}
\]
The last sum is nonnegative and unsigned. It vanishes identically under \((\mathrm H^\pm)\). It is also small whenever the \(\ell^1\) displacement law of donors against the endpoint window gives mass \(o(1/(kG))\) to \(\mathcal X\), a set of density at most \(kG^4/\sqrt T\). So \((\star)\) is implied by arithmetic alone or by an orbit anti-concentration alone, and is weaker than either.

## 5. Exactness of the relaxation, and its obstruction

**The relaxation.** Fix \(\omega\in\operatorname{ran}P^-_{\mathscr O}\), \(\mu>0\), \(\varepsilon_+\ge0\). The simultaneous window certificate retains exactly: (S1) \(F\ge0\); (S2) \(j^*F\le\mu\); (S3) \(\|Q_+F\|\le\varepsilon_+\); and the transfer cost \(\|A_t-F\|\le\sqrt{2m}\), which is additive. Conic duality (Slater point \(F=\mu\mathbf 1/(2\sqrt n)\); linear programming duality at \(\varepsilon_+=0\)) gives
\[
 V(\omega;\mu,\varepsilon_+):=\sup_{(S1)\text{–}(S3)}\langle\omega,F\rangle
 =\min\{c\mu+\varepsilon_+\|Q_+y\|:\ c\ge0,\ \omega\le c\,j+Q_+y\ \text{coordinatewise}\}.          \tag{7}
\]
Every certificate of this type is a feasible \((c,y)\). Theorem 5 is one. At \(\mu=1\) the supremum over unit \(\omega\) is \(\Theta_{\mathscr O}(\varepsilon_+)^{1/2}\), with
\(\Theta_{\mathscr O}(\varepsilon_+)=\sup\{\|P^-_{\mathscr O}F\|^2:F\ge0,\ j^*F=1,\ \|Q_+F\|\le\varepsilon_+\}\le M^-_{\mathscr O}+\varepsilon_+^2\).
\(\Theta_{\mathscr O}\) depends only on the signs \(\chi_p(1-\zeta)\) for \(\zeta\) of order dividing \(\operatorname{lcm}\mathscr O\). No use of (S1)–(S3) can beat it.

**Proposition 9 (static obstruction).** Let \(e\mid n\), \(e\ge2\), and suppose \(s(\xi)=-1\) for every \(\xi\ne0\) of order dividing \(e\). Put \(F_0=\mathbf 1_{e\mathbb Z}\), \(\mu=j^*F_0\), \(D_0=F_0/\|F_0\|\) and let \(\mathscr O\) contain the divisors of \(e\). Then
\[
 F_0\ge0,\quad Q_+F_0=0,\quad KF_0=\tfrac1e-F_0,\quad \|P^-_{\mathscr O}F_0\|^2=(e-1)\mu^2=M^-_{\{e'|e\}}\mu^2,\quad
 \langle D_0,P^-_{\mathscr O}F_0\rangle=\frac{e-1}{\sqrt e}\,\mu .
\]
So \(\Theta_{\mathscr O}(0)\ge e-1\), with zero window cost. For \(e\asymp\sqrt T\), after scaling \(F_0\) to mean \(\mu\asymp1\), the value is \(\asymp N_T\). The scaled pair also meets every inherited size bound with equality: \(\|F_0\|^2=e\mu^2\ll\sqrt T\), amplitude \(\mu e/\sqrt n\asymp1/T\) inside the donor cuts, \(|{\operatorname{supp}}F_0|=n/e\asymp T^{5/2}\), and flat coefficients \(|\widehat{D_0}(\xi)|=e^{-1/2}\asymp T^{-1/4}\). *Proof.* \(\widehat{F_0}\) is constant on the frequencies of order dividing \(e\) and zero elsewhere. \(\square\)

**Scope of the obstruction.** It refutes the proposition "nonnegativity, one shared mean and the window alone bound the bad bank". It does so on any prime having such an \(e\) in the top band. Such an \(e\) lies in \(\mathscr D_{\rm bad}\): R288 Theorem 1 applied to \(F_0\) gives \(\Gamma_d\ge e-1\) for every multiple \(d\) of \(e\), so no such \(d\) is good. Whether such primes exist with \(e\asymp p^{1/6}\) is not known. The archive contains only small cases: \((p,e)=(13,3),(51913,21)\) with every mode of order dividing \(e\) negative. The independent-sign heuristic predicts finitely many top-band cases, and is not used. The fields \(F_0,D_0\) are not shown to be an endpoint and an adjoint of a qualifying orbit, and §6 shows that the pair as it stands is not. Jointness does not help here: one order suffices, so the answer to the mission question is that separate cancellation in every top-band sum is not needed, but some arithmetic input is.

## 6. What the orbit adds

**Proposition 10 (the class-mean part of the mask is free).** Let \(U_e=P_e^=U\), which is \(e\)-periodic, and \(\mathcal A_e\) the class average. For every \(\mathscr O\subseteq\mathscr D\),
\[
 S_{\mathscr O}=\sum_{e\in\mathscr O}\langle Kt,(a-\mathcal A_ea)\,U_e\rangle+r+e_J,\qquad
 |r|\le\|t\|_1\Bigl(\frac{\sum_{e\in\mathscr O}e}{n}\Bigr)^{1/2}\|P^-_{\mathscr O}U\|\ll\sqrt k\,T^{-1/4}.     \tag{8}
\]
*Proof.* \(\langle D_f,U_e\rangle=\langle t,K(aU_e)\rangle\). The function \(K((\mathcal A_ea)U_e)\) is \(e\)-periodic with norm at most \(\|U_e\|\), so its sup norm is at most \(\sqrt{e/n}\,\|U_e\|\). Sum over the disjoint blocks, with \(\|t\|_1\le\|t\|\sqrt{|S|}\ll T^{3/4}\) by (I4). \(\square\)

This is the coordinator's R288 draft (3)–(4) restricted to a sub-bank, with the exact receiver \(t\) in place of \(-v\). It therefore carries no \(e_M\) error. Overlap with that draft is acknowledged; the new use is the following.

**The static extremiser is not an orbit configuration as it stands.** In Proposition 9 the mask equals one on the whole heavy class, so \(a-\mathcal A_ea=0\) there and (8) gives \(S=O(\sqrt kT^{-1/4})\). The constraint missed by (S1)–(S3) is the pairing of a sparse receiver field with a mask that is itself cut out by \(|U|\). A decision-size debit needs heavy classes that the donors occupy only partly.

**Proposition 11 (necessary conditions, aggregate).** Suppose \(|S_{\mathscr O}|\ge\delta N_T\) at a prime of the class, \(T\) large. Write \(\operatorname{col}_e(F)=\sum_{c\bmod e}(\|F\mathbf 1_{c+e\mathbb Z}\|_1/\|F\|_1)^2\in[1/e,1]\). Then all of the following hold.

1. *Arithmetic.* \(\max(M^-_{\mathscr O},1)\gg_{\eta,\varepsilon}\delta^4\sqrt T\) and \(\max(\Sigma^*_{\mathscr O},1)\gg_{\eta,\varepsilon,M}\delta^2\sqrt T\), by (3) and (6).
2. *Heavy endpoint classes.* For \(t=b\) or \(t=a_0\): \(\sum_{e\in\mathscr O}\mu_t^2\,(e\operatorname{col}_e(A_t)-1)\ge\|P^-_{\mathscr O}A_t\|^2\ge(\delta N_T/2\|w'\|)^2\). This uses \(\|P_e^=F\|^2\le\|(\mathcal A_e-jj^*)F\|^2=\mu^2(e\operatorname{col}_e(F)-1)\).
3. *Aligned heavy classes on both sides.* For \(t=b\) or \(t=a_0\): \(\sum_{e\in\mathscr O}e\sqrt{\operatorname{col}_e(|D_f|)\operatorname{col}_e(A_t)}\gg\delta\sqrt T/(\sqrt{\epsilon_E}\,\|D_f\|\mu_t)\). This uses \(|\langle D,P_e^=F\rangle|\le\|\mathcal A_eD\|\|\mathcal A_eF\|\le(e/n)\|D\|_1\|F\|_1\sqrt{\operatorname{col}_e(|D|)\operatorname{col}_e(F)}\).
4. *Mask variance on those classes.* With \(u_{e,c}\) the value of \(U_e\) on class \(c\) and \(V_{e,c}\) the within-class variance of \(a\): \(\|t\|\sum_{e\in\mathscr O}\bigl((n/e)\sum_cu_{e,c}^2V_{e,c}\bigr)^{1/2}\ge\delta N_T-O(\sqrt kT^{-1/4})-|e_J|\), by (8).

Items 2–4 are sums over orders. They replace R288 §5(c) by statements that are proved, and none asserts a fixed fraction of mass in one block. Item 2 for \(A_t\) coincides with the orbit-side alternative already recorded in R288 §9.

**Complementarity adds no class-level constraint found here.** The partner \(C_t\ge0\) has \(A_tC_t=\delta_0\), so the supports are disjoint off the mark. Since \(Q_+A_t=Q_+\delta_t\), \(Q_-C_t=-Q_-\delta_t\) and \(j^*C_t=\mu_t\), Parseval gives for the class shares \(\pi^A,\pi^C\) modulo \(e\)
\[
 e\,\mu_t^2\sum_c\pi^A_c\pi^C_c=\mu_t^2+\langle Q_+\mathcal A_eC_t,Q_+\delta_t\rangle-\langle Q_-\mathcal A_eA_t,Q_-\delta_t\rangle .
\]
A heavy class of \(A_t\) therefore carries only its uniform share \(1/e\) of the mass of \(C_t\), up to the speed terms. A scale count for the configuration of Proposition 9 (holes of \(\asymp T^{3/2}\) sites of amplitude \(1/T\), energy \(T^{-1/2}\), against \(\|\delta_b\|^2\ll T^{-1/2}\)) shows no contradiction at this level. That count is heuristic and proves nothing in either direction.

## 7. Ledger and comparison with R288

| Step | Statement | Loss, sign |
|---|---|---|
| Lemma 1 | \(P^-_{\mathscr O}=P^+_{\mathscr O}-K\Pi_{\mathscr O}\) | exact |
| Window (W) | \(A_t\to A'_{t,m}\) | \(\sqrt{2m}\) in norm, two-sided; positive twin \(\sqrt{2/m}\); mean \(\mu'\) once per endpoint |
| Theorem 2 | energy, kernel \(\ge-M^-\) | one-sided; one \(\mu'^2\) for all orders |
| Theorem 5 | signed, actual \(D_f\) | one-sided in each direction; one \(\mu'\) for all orders; \(\lVert D_f\rVert_1\) via \(\lvert E\rvert\) |
| Corollary 6 | \(w'\to D_f\) | \(e_J\), signed, \(O(N_TT^{-1/2+o(1)})\) |
| Corollary 4 | \(\mathscr D_{\rm bad}\to\mathscr D_\sharp\) | absolute, \(O(N_T/G)\), uniform in \(M\) |

No mean is spent twice. R288 Theorem 5 sums \(\Gamma_d\mu^2\) over the \(k_T\) maximal orders, which is where \(k_T^2\) in \((\mathrm H_\Gamma)\) comes from. Here the orders are summed inside the kernel before the maximum is taken. \((\mathrm H^-)\) and \((\mathrm H_\Gamma)\) are not comparable in general: \((\mathrm H^-)\) has no divisor-count factor and no divisor closure, while \(\Gamma_d\) treats shifts \(c\equiv0\) through the diagonal. In the independent-sign model \(M^-_{\mathscr O}\approx(2|Z_{\mathscr O}|\log n)^{1/2}\) against \(\sum_e(2\varphi(e)\log e)^{1/2}\), a gain of order \(\sqrt k\); this is a heuristic. \(P_M^*\), the receiver budget and \(J_{\rm tail}\) are untouched, and \(S_\sharp\) enters (A) with coefficient one and the donor residual with coefficient two, as before.

## 8. Finite evidence and replay

`paley-289-bad-bank-simultaneous-window-verify.py` prints 48 JSON rows. It first checks the SHA-256 of the six exported sources and the checkpoint.

**Certified rows (1024-bit Arb, residual balls contain zero with radius below \(10^{-50}\)).** The three inherited main timings \(p=53,97,181\) are rebuilt through the pinned R279–R285 checkers, with the actual mask, \(\nu\), \(t\), \(D_f\), \(J'\), \(\beta\), \(w'\) and both genuine endpoints. For the prescribed bank, a wider finite-only bank of all orders \(e<n\), and every single order, the script checks Lemma 1, (2) at every \(1\le t\le b\), (W) and the window forms behind (3) and (4) for every window \(1\le m\le t\) at both endpoints, (5), Corollary 6 with the exact \(e_J\), Proposition 10 with its periodicity and bound, and items 2–3 of Proposition 11. No tested order is \(\Gamma\)-good at these sizes, so the finite bad bank is the whole bank.

| Row, bank | modes \(-/+\) | \(M^-,M^+\) | \(S_{\mathscr O}\) | certified interval for \(S_{\mathscr O}\) | \(c_+,c_-\) (twin) | covariance part of (8) |
|---|---:|---:|---:|---:|---:|---:|
| 53, prescribed \(\{2\}\) | 1/0 | 1, 1 | .036104 | \([-.62091,.62091]\) | .11068, .11068 | .0091448 |
| 53, wide \(\{2,13\}\) | 9/4 | 5, 7.8141 | .14604 | \([-2.5173,2.6249]\) | .70825, .38072 | .021134 |
| 97, prescribed \(\{2\}\) | 0/1 | 1, 1 | 0 | \([-.018340,.018340]\) | .0054689 | 0 |
| 97, wide (8 orders) | 20/11 | 11.524, 10.258 | .14371 | \([-5.7946,6.0261]\) | 1.8296, 1.0240 | .053543 |
| 181, prescribed \(\{2\}\) | 1/0 | 1, 1 | −.0030968 | \([-.31782,.31782]\) | .053964, .053964 | −.0023920 |
| 181, wide (10 orders) | 33/32 | 15.061, 14.300 | .026985 | \([-1.7212,1.7339]\) | .48341, .43334 | .0057326 |

At these sizes \(a_0\le2\), so the window terms \(\sqrt{2m}\ge\sqrt2\) dominate and the intervals are far from tight. The class-mean part of (8) is not small here either (e.g. .12733 of .14847 at 53 wide); its smallness is asymptotic in \(\|t\|_1\sqrt{e/n}\). These rows test the algebra and the signs only.

**Float64 linear program (HiGHS, diagnostic).** For the same \(\omega=P^-_{\mathscr O}D_f\) the script solves (7) at \(\varepsilon_+=0\). Retained inputs: \(F\ge0\), \(j^*F=1\), \(Q_+F=0\), and \(\omega\) fixed. It retains no orbit, window, norm, complementarity or mask relation. Values \((+,-)\): 53 wide \((.22514,.22042)\), 97 wide \((.58574,.33143)\), 181 wide \((.12681,.12601)\), against the actual \(\langle\omega,A_b\rangle/\mu_b=.096174,\ .18484,\ .017170\). On the one-mode banks the twin is optimal; on the wide banks it loses a factor between about two and four. Since \(\varepsilon_+=0\) restricts (S3), these are lower bounds for \(V(\omega;1,\varepsilon_+)\).

**Float64 orbit diagnostics (tolerance \(10^{-9}\)).** Genuine cold orbits at \(p=1009,5281,10009,20161,30241,55441\): (2) holds at both endpoints for every single order and for the joint families. For the family of all orders \(e<n\) the joint \(M^-\) is \(39.5,109.8,155.7,254.3,283.8,399.5\) against sums of single-order values \(165.8,542.8,504.2,1552.5,2001.5,3181.9\). For orders \(e\le\sqrt n\) the largest \(e\operatorname{col}_e(A_b)\) is \(1.18,1.04,1.03,1.03,1.03,1.02\): no heavy class at these sizes.

**Float64 arithmetic survey.** All \(p<60000\), \(p\equiv1\bmod4\), divisors \(3\le d\le512\) of \(n\) (29 534 pairs).

| \(d\) range | pairs | median \(M^-_d/\sqrt{\varphi(d)\log d}\) | max of the same | max \(M^-_d/\varphi(d)\) | share with \(M^-_d>\varphi(d)^{3/4}\) |
|---|---:|---:|---:|---:|---:|
| 33–64 | 3877 | 1.040 | 2.293 | 1.000 | .350 |
| 65–128 | 3888 | 1.053 | 2.162 | .778 | .260 |
| 129–256 | 3892 | 1.079 | 2.066 | .600 | .137 |
| 257–512 | 3840 | 1.106 | 2.247 | .600 | .054 |

Over the 2680 primes with at least two such orders, the ratio of the joint \(M^-\) to the sum of single-order values has median .554 and minimum .133. The largest order with every primitive mode negative is \(d=60\) at \(p=28201\) (\(\varphi=16\)).

**Static rows.** \((p,e)=(13,3)\) and \((51913,21)\): an exact integer check that every nonzero mode of order dividing \(e\) is negative, then float checks of Proposition 9 (\(E_-/\mu^2=2\) and \(20\); pairing \((e-1)/\sqrt e\); residual of \(KF_0=1/e-F_0\) below \(3\cdot10^{-16}\)).

None of these rows has \(a_0>5\), a top-band order tending to infinity, or a qualifying prime. The survey and the float orbits are not evidence for \((\mathrm H^-)\), \((\mathrm H^\pm)\) or \((\star)\) on qualifying families.

~~~sh
set -o pipefail
.venv/bin/python -B research/paley-289-bad-bank-simultaneous-window-verify.py \
  | cmp - research/paley-289-bad-bank-simultaneous-window-verify.jsonl
shasum -a 256 research/native-claude-bad-bank-simultaneous-window-289.md \
  research/paley-289-bad-bank-simultaneous-window-verify.py \
  research/paley-289-bad-bank-simultaneous-window-verify.jsonl
~~~

The run takes about 30 seconds. Float rows are rounded to eight significant digits and may differ in last digits on another platform; the Arb assertions are the certified part.

## Verdict

**Inconclusive for (A); the simultaneous certificate is supported as a narrowing and refuted as a complete payment.**

| Claim | Status | Exact scope |
|---|---|---|
| Lemma 1, Theorem 2, Theorem 5, Corollaries 3, 6–8 | proved | every prime \(p\equiv1\bmod4\), every set of orders; Corollaries 3 and 7 in the decision class with \(T\ge16\); (6) and \((\star)\) at fixed \(M\) through \(\epsilon_E\) |
| Corollary 4: \(S_{\rm bad}=S_\sharp+O(N_T/G)\) | proved | decision class, uniform in \(M\), no \(P_M^*\); (A) is equivalent with \(P_\sharp\), \(J_{\rm tail}\) unchanged |
| \((\mathrm H^-)\) or \((\mathrm H^\pm)\) pays the bad bank | conditional | neither hypothesis is proved on qualifying primes; both concern roots of unity of order \(\approx p^{1/6}\), where no bound is known |
| Proposition 9 | exact static obstruction | to any argument using only (S1)–(S3); requires an order with all-negative sub-symbol, known only for small \(e\); not an orbit counterexample and not an obstruction to R287 (7) |
| Propositions 10–11 | proved | decision class at fixed \(M\); they locate the missing constraint and give aggregate necessary conditions |
| Finite rows | evidence only | three Arb timings with \(a_0\le2\); float orbits, survey and LP are diagnostics |

Not established: \(S_\sharp=o(N_T)\), any sign of \(S_{\rm bad}\), the payment of \(J_{\rm tail}\), a qualifying cofinal family, the growing-energy and ordered Jacobi stages, or the ordinary theta limit. The mean is charged once per endpoint window and the full \(P_M^*\) remains available, unspent, for (A).

**One ranked next estimate.** Prove \((\star)\) at fixed \(M\) on the genuine class: for \(t\in\{a_0,b\}\) and windows of length \(\lceil\sqrt T/G^2\rceil\),
\[
 \frac{G}{\sqrt T}\sum_{c\in\mathbb Z/n}\Bigl[\,\Bigl|\sum_{e\in\mathscr D_\sharp}\sigma_e(c)\Bigr|-\frac{\sqrt T}{G^2}\Bigr]_+q_t(c)\ \longrightarrow\ 0
 \quad\text{along qualifying primes.}
\]
It would give \(S_{\rm bad}=o_M(N_T)\) and reduce (A) to \(J_{\rm tail}-P_M^*\) alone. It holds if \(\mathscr D_\sharp\) is empty, if the summed kernel saves any \(G^2\) over the trivial bound, or if the donor field and the endpoint window do not place a \(1/(kG)\) share of their \(\ell^1\) displacement mass on a set of residues of density \(kG^4/\sqrt T\). If it fails on a family, Proposition 11 forces partly occupied heavy classes of a residual order there, and the within-class covariance in (8) is then the object shared with the complementary lane.
