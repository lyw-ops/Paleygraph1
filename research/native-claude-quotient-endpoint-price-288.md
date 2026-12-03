# R288 · The signed quotient endpoint price \(S_\Lambda\)

**Investigator verdict: inconclusive for the full bank; supported for an explicit arithmetic sub-bank.** The endpoint price is controlled in absolute value by a new invariant \(\Gamma_d\) of the prime, computed from the Legendre symbol \(\chi_p(1-\zeta)\) on the roots of unity \(\zeta\in\mu_d\), \(d\mid n\). The proof uses only the nonnegativity of the genuine endpoint factors \(A_b,A_{a_0}\) and the exact relation \(Q_+A_t=Q_+\delta_t\); it uses neither \(P_M^*\), nor the mask, nor the complementary heights.

- **Unconditional.** For the sub-bank of orders \(d\) with \((1+\Gamma_d)\tau(n)^2G^4\le\sqrt T\) (it contains every \(d\le\sqrt T/(\tau(n)^2G^4)\)), the whole endpoint debit is \(O_{\eta,\varepsilon}(N_T/G)\) in absolute value, uniformly in \(M\).
- **Conditional.** The full R288 bank is paid, \(S_\Lambda=o(N_T)\), under the single arithmetic estimate \((\mathrm H_\Gamma)\) in §5 on the divisors \(d\in(\sqrt T/(\tau(n)^2G^4),\sqrt T]\). Random-symbol size is \(\Gamma_d\asymp\sqrt{d\log d}\); the trivial bound is \(\Gamma_d\le d-1\); any saving beyond divisor-count factors suffices.
- **Not proved.** \((\mathrm H_\Gamma)\) for every qualifying prime. Its extreme failure is a multiplicative subgroup of order \(\approx p^{1/6}\) that is a coclique of the Paley graph, which known bounds do not exclude. Neither a qualifying family nor a counterexample is exhibited.

The remaining estimate concerns an **absolute** bound only. No sign information about \(S_\Lambda\) is obtained or needed. This does not settle R287 (7), the auxiliary height integral, or the ordinary theta limit.

Sole native report for the call `quotient-endpoint-price`, candidate `cand:delayed-window-negative-tail`. Sources: [R287](gpt-signed-high-component-crossings-287.md), [R284](gpt-signed-lag-two-shift-284.md), and the pending coordinator draft [R288 bank](../coordination/drafts/round-288-simultaneous-quotient-bank.md) (SHA-256 `482314d5…6921`), whose steps used here are rederived in §2. Independent review is pending; this is not an acceptance.

## 1. Operands and what is used

Genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(G=\log(2+T)\), \(N_T=T^{1/4}\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), counting norms, \(j=\mathbf1/\sqrt n\). The real even convolution \(K\) has symbol \(s(\xi)=\chi_p(1-g_*^{2\xi})\), \(K^2=P=I-jj^*\), \(Q_\pm=(P\pm K)/2\). The cold orbit starts at zero and iterates \(x_{t+1}=(x_t+K\phi(x_t))/2\), \(\phi_i(x)=\sqrt{x_i^2+4w_i}\), \(w=\delta_0\) (unit mark, zero bulk floor). \(A_t,C_t=(\phi(x_t)\mp x_t)/2\ge0\), \(\delta_t=x_{t+1}-x_t\), \(\mu_t=j^*A_t\), \(U=A_b-A_{a_0}\).

For \(d\mid n\) let \(\mathcal A_d\) be the average over translations by \(d\) (class average), \(\mathscr D=\{d\mid n:2\le d\le\max(2,\lfloor\sqrt T\rfloor)\}\), \(\Lambda\) the negative frequencies of order in \(\mathscr D\), \(P_\Lambda=\sum_{d\in\mathscr D}P_d^=\), \(w'=R_{J'}D_f\), and
\[
 S_\Lambda=\langle P_\Lambda w',P_\Lambda U\rangle .
\]

**Hypotheses actually used below.** (i) the exact cold orbit above; (ii) \(\|x_b\|^2\le C_*\sqrt T\); (iii) the inherited \(\|w'\|\ll_{\eta,\varepsilon}1\) (R284: \(\|D_f\|\ll_{\eta,\varepsilon}1\), \(R_{J'}\) a projection). Nothing else from the decision class enters §3–§5: not \(H\ge\varepsilon N_T\), \(\eta\), \(M\), the warm orbit, \(a\), \(\nu\), \(f\), \(J'\), the taper or \(P_M^*\). All bounds are therefore uniform in \(M\), so the order "prime limsup first at fixed \(M\)" is respected trivially.

## 2. Audit of the transfer to \(S_\Lambda\)

I rederived R288 (1) and the reductions of its §II. They are correct at the stated scales, with two simplifications.

*Compensation.* With \(V\) the orthonormal inclusion of \(\Lambda\), \(B=V^*RV\), \(h=RVB^{-1}V^*w'\): \(R\) is a symmetric projection and \(Rw'=w'\), so \(h\) is the orthogonal projection of \(w'\) on \(\operatorname{ran}RV\), and \(\langle h,O_h\rangle=\langle V^*w',B^{-1}V^*RQ_-O_h\rangle\). Since \(V^*Q_-I_{J'}=V^*I_{J'}\) has squared Frobenius norm \(m|J'|/n\), both \(\|I-B\|\le4m|J'|/n\) and
\(\|V^*\Pi_{J'}Q_-O_h\|\le4\sqrt{m|J'|/n}\,\|Q_-O_h\|\). The second bound makes the R285 whole-occupation compensation unnecessary for this particular scalar. The R284 telescope \(Q_-O_h=Q_-\mathbb E_h(A_{b-k}-A_{a_0}-C_{b-k})\), \(Q_-C_t=-Q_-\delta_t\), and the 1-Lipschitz bound \(\|A_{b-k}-A_b\|\le\sqrt{2k}\le\sqrt{2q}\) give \(\|Q_-O_h-Q_-U\|\ll N_T/\sqrt G\) without the terminal speed. Hence
\[
 \langle h,O_h\rangle=S_\Lambda+e_1,\qquad |e_1|\ll_{\eta,\varepsilon}N_T/\sqrt G+N_T\sqrt{m|J'|/n},
 \tag{0}
\]
with \(m|J'|/n\le T^{-1+o(1)}\). This agrees with R288 (1).

*Section II of the draft.* The replacement \(D_f\to-aKv\), the column correction \(O(N_T\sqrt{m|J'|/n})\), the class-mean bound (3) (\(\|v\|_1\le\sqrt{|S|}\le\|x_b\|/\theta\ll T^{3/4}\), sup norm \(\sqrt{d/n}\|U_d\|\) of a \(d\)-periodic field, disjoint exact-order blocks) and the variance cut (4) all check. I found no boundary or scale error. One remark on scale: every one of those estimates is exactly critical on the top band \(d\asymp\sqrt T\) (see §6), so (4) is a relocation of the price, not a reduction of its size. Nothing below depends on §II of the draft.

*Scope of a sub-bank.* For \(\mathscr D'\subseteq\mathscr D\) let \(\Lambda'\) be the negative frequencies whose order divides some \(d\in\mathscr D'\). Then (0) holds verbatim for \(\Lambda'\). In §I of the draft the tested class averages must then be restricted to orders dividing an element of \(\mathscr D'\); the residual \(\mathcal R_\perp\) is defined with those orders only. I did not re-audit the height side.

## 3. A certificate for nonnegative fields

Fix \(d\mid n\), \(d\ge2\). Put \(s_d(l)=s(ln/d)\) for \(l\bmod d\) (so \(s_d(l)=\chi_p(1-\zeta^l)\), \(\zeta=g_*^{2n/d}\) of order \(d\)), \(N_d,P_d\) the numbers of \(l\ne0\) with \(s_d(l)=\mp1\), and
\[
 \kappa_d(c)=\frac1d\sum_{l\bmod d}s_d(l)e^{2\pi ilc/d}=\sum_{i\equiv c\ (d)}K(i),\qquad
 \kappa_d(0)=\frac{P_d-N_d}{d},\qquad L_d=\max_{c\ne0}[-\kappa_d(c)]_+ .
\]
The second expression for \(\kappa_d\) is the sum of the kernel of \(K\) over a residue class (complete geometric sums). Define
\[
 \Gamma_d=\frac{(d-1)L_d-\kappa_d(0)}{1+\kappa_d(0)+L_d},\qquad
 \rho_d=\frac{1-\kappa_d(0)-L_d}{1+\kappa_d(0)+L_d},\qquad 1+\kappa_d(0)+L_d=\frac{2P_d+1}{d}+L_d>0 .
\]

**Theorem 1.** For every \(F\in\mathbb R^n\) with \(F\ge0\) coordinatewise and \(\mu=j^*F\),
\[
 \|Q_-\mathcal A_dF\|^2\le\rho_d\,\|Q_+\mathcal A_dF\|^2+\Gamma_d\,\mu^2 .          \tag{1}
\]
Moreover \(0\le\Gamma_d\le d-1\) and \(\rho_d\le2N_d+1\).

*Proof.* \(\mathcal A_dF\) is the lift of the class means \(\bar a\in\mathbb R^{\mathbb Z/d}_{\ge0}\), has the same mean, norm \(\|\mathcal A_dF\|^2=(n/d)\sum_c\bar a_c^2\), and \(\sum_c\bar a_c=d\mu/\sqrt n\). Since \(K=Q_+-Q_-\) and \(Kj=0\),
\[
 \|Q_+\mathcal A_dF\|^2-\|Q_-\mathcal A_dF\|^2=\langle\mathcal A_dF,K\mathcal A_dF\rangle
 =\frac nd\sum_{c,c'}\bar a_c\bar a_{c'}\kappa_d(c-c') .
\]
All products \(\bar a_c\bar a_{c'}\) are nonnegative, so the right side is at least
\((n/d)[\kappa_d(0)\sum\bar a_c^2-L_d((\sum\bar a_c)^2-\sum\bar a_c^2)]\).
Insert \((n/d)\sum\bar a_c^2=\mu^2+\|Q_+\mathcal A_dF\|^2+\|Q_-\mathcal A_dF\|^2\) and \((n/d)(\sum\bar a_c)^2=d\mu^2\) and rearrange. For the bounds: \(\sum_c\kappa_d(c)=s_d(0)=0\) gives \(-\kappa_d(0)\ge-(d-1)L_d\); \(\Gamma_d\) is increasing in \(L_d\) with derivative numerator \(2P_d\ge0\), and \(\Gamma_d\le d-1\) reduces to \(N_d-P_d\le(d-1)(2P_d+1)\). \(\square\)

In normalized form: if \(\pi=\bar a/\sum\bar a\) is the vector of class \(L^1\)-shares of \(F\) and \(E_\mp(\pi)=\sum_{l:\,s_d(l)=\mp1}|\widehat\pi(l)|^2\), then \(\|Q_\mp\mathcal A_dF\|^2=\mu^2E_\mp(\pi)\) and (1) reads \(E_-\le\Gamma_d+\rho_dE_+\).

**General certificate.** The same computation with any real even \(w\) on \(\mathbb Z/d\) such that \(\widehat w\ge1\) on the negative modes, \(B=\max_{s_d(l)=1}[-\widehat w(l)]_+\), \(\lambda\ge\max_{c\ne0}w(c)-w(0)\), \(1+\lambda>0\), gives
\[
 E_-\le\frac{B-\lambda}{1+\lambda}E_++\frac{(d-1)\lambda+\sum_{l\ne0}\widehat w(l)}{1+\lambda}.   \tag{1a}
\]
Theorem 1 is \(w=-\kappa_d\). Minimizing (1a) is a linear program of Delsarte type on the sub-symbol \(s_d\); it is the Lovász/Delsarte number of the quotient structure on \(\mu_d\). Only (1) is used in the theorems below.

**Sharpness.** If \(s_d\equiv-1\) off zero, then \(\Gamma_d=d-1\) and \(F=\mathbf1_{\{i\equiv0\ (d)\}}\) gives equality with \(Q_+F=0\). If \(d=2e\), \(e\) odd, and \(s\equiv-1\) on \(\mu_e\setminus\{1\}\), the identity \(\chi_p(1+\zeta)=\chi_p(1-\zeta^2)\chi_p(1-\zeta)\) forces \(s\equiv+1\) on the other coset except possibly at \(\zeta=-1\), where \(s=\chi_p(2)\); then \(\kappa_d(e)\le-(d-3)/d\), and the two-class share vector \((\delta_0+\delta_e)/2\) has \(E_+=0\), \(E_-=e-1\) (when \(\chi_p(2)=1\) this equals \(\Gamma_d\)). So (1) cannot be improved without arithmetic input on \(s_d\).

## 4. The genuine endpoints

**Lemma 2 (exact orbit facts).** For every \(t\ge0\): (a) \(Q_+A_t=Q_+\delta_t\); (b) \(\mu_t^2=1-\tfrac12(\|x_{t+1}\|^2-\|x_t\|^2)-\tfrac12\|\delta_t\|^2\), hence \(\|x_t\|^2\le2t\); (c) \(\|x_{s+r}-x_s\|\le\|x_r\|\le\sqrt{2r}\) and \(\|A_{s+r}-A_s\|\le\sqrt{2r}\).

*Proof.* The states are centered. \(Q_+x_{t+1}=\tfrac12Q_+(x_t+\phi)=Q_+C_t\), so \(Q_+\delta_t=Q_+(C_t-x_t)=Q_+A_t\). For (b), \(\|K\phi\|^2=\|\phi\|^2-(j^*\phi)^2=\|x_t\|^2+4-4\mu_t^2\) and \(\delta_t=(K\phi-x_t)/2\) give \(\langle x_t,\delta_t\rangle+\|\delta_t\|^2=1-\mu_t^2\). For (c), the update is 1-Lipschitz (\(|\partial\phi_i|\le1\), \(\|K\|\le1\)), \(x_0=0\), and \(x\mapsto(\phi(x)-x)/2\) has coordinate derivative in \([-1,0]\). \(\square\)

**Theorem 3.** For every \(d\mid n\), \(d\ge2\), every \(t\ge1\) and \(1\le m\le t\), with \(\rho_d^+=\max(\rho_d,0)\),
\[
 \|Q_-\mathcal A_dA_t\|^2\le\rho_d^+\|Q_+\delta_t\|^2+\Gamma_d\mu_t^2,                 \tag{2}
\]
\[
 \|Q_-\mathcal A_dA_t\|\le\sqrt{2m}+\Bigl(\Gamma_d\Bigl(1+\frac{\|x_{t-m}\|^2}{2m}\Bigr)+\frac{2\rho_d^+}{m}\Bigr)^{1/2}.   \tag{3}
\]

*Proof.* (2) is Theorem 1 with Lemma 2(a), since \(\mathcal A_d\) commutes with \(Q_+\) and is a contraction. For (3) let \(A'=m^{-1}\sum_{u=t-m}^{t-1}A_u\ge0\). By Lemma 2: \(\|A_t-A'\|\le\sqrt{2m}\); \(\|Q_+A'\|=\|Q_+(x_t-x_{t-m})\|/m\le\sqrt{2/m}\); \((j^*A')^2\le m^{-1}\sum_u\mu_u^2\le1+\|x_{t-m}\|^2/(2m)\). Apply Theorem 1 to \(A'\). \(\square\)

**Corollary 4 (both endpoints in the class).** Assume \(\|x_b\|^2\le C_*\sqrt T\), \(T\ge16\), \(C_1=\max(C_*,1)\), and \(1+\Gamma_d\le\sqrt T/4\), \(d\le\sqrt T\). Then for \(t\in\{a_0,b\}\)
\[
 \|Q_-\mathcal A_dA_t\|^2\le(19+2C_1)\sqrt{(1+\Gamma_d)\sqrt T},\qquad
 \|Q_-\mathcal A_dU\|^2\le4(19+2C_1)\sqrt{(1+\Gamma_d)\sqrt T}.                    \tag{4}
\]

*Proof.* Take \(m=\lceil\sqrt{(1+\Gamma_d)\sqrt T}\rceil\le a_0\) in (3). At \(t=b\), \(\|x_{b-m}\|^2\le2C_*\sqrt T+4m\); at \(t=a_0\), \(\|x_{a_0-m}\|^2\le2\sqrt T\); and \(\rho_d^+\le2d-1<2\sqrt T\). Then \(\|\cdot\|^2\le4m+6\Gamma_d+2C_1\Gamma_d\sqrt T/m+8\sqrt T/m\), and each term is at most a multiple of \(\sqrt{(1+\Gamma_d)\sqrt T}\) (use \(6\Gamma_d\le3\sqrt{\Gamma_d\sqrt T}\)). \(\square\)

Without the window, (2) with the inherited \(\mu_b\ll1\), \(\|\delta_b\|\ll1/N_T\), \(\mu_{a_0}\ll1+T^{1/16}\), \(\|\delta_{a_0}\|\ll T^{-1/8}\) gives \(\Gamma_d(\mu_b^2+\mu_{a_0}^2)+O(T^{1/4})\). The window form (3) is self-contained and avoids the \(T^{1/8}\) loss at \(a_0\).

## 5. The endpoint price

Let \(\mathscr D'\subseteq\mathscr D\), \(\mathscr D'_{\max}\) its elements maximal under divisibility, \(\Lambda'\) its bank and \(\Gamma'=\max_{d\in\mathscr D'_{\max}}\Gamma_d\). Every frequency of \(\Lambda'\) is a negative mode of \(\mathcal A_d\) for some \(d\in\mathscr D'_{\max}\), so \(\|P_{\Lambda'}U\|^2\le\sum_{d\in\mathscr D'_{\max}}\|Q_-\mathcal A_dU\|^2\).

**Theorem 5.** In the decision class, if \(1+\Gamma'\le\sqrt T/4\),
\[
 \frac{|S_{\Lambda'}|}{N_T}\le\|w'\|\frac{\|P_{\Lambda'}U\|}{N_T}
 \le\|w'\|\,\bigl(4(19+2C_1)\bigr)^{1/2}\,|\mathscr D'_{\max}|^{1/2}\Bigl(\frac{1+\Gamma'}{\sqrt T}\Bigr)^{1/4}.   \tag{5}
\]

Three consequences.

**(a) Unconditional sub-bank.** Let \(\mathscr D_{\rm good}=\{d\in\mathscr D:(1+\Gamma_d)\tau(n)^2G^4\le\sqrt T\}\). Since \(|\mathscr D'_{\max}|\le\tau(n)\), (5) gives \(|S_{\Lambda_{\rm good}}|\ll_{\eta,\varepsilon}N_T/G\) for every prime of the class and every \(M\). By \(\Gamma_d\le d-1\), \(\mathscr D_{\rm good}\) contains every \(d\le\sqrt T/(\tau(n)^2G^4)\). For this bank R288 (2) becomes
\[
 Z_{287}-P_M^*=\int_{\mathcal R_\perp^{\rm good}}\sigma^\perp(y)\,dy-P_M^*+O_{\eta,\varepsilon}(N_T/\sqrt G),
\]
with the auxiliary adjoint and the tested orders taken from the divisor closure of \(\mathscr D_{\rm good}\). The debit is removed; the complementary heights are still to be paid, now with possibly fewer tested orders.

**(b) Full bank, conditional.** Let \(\mathscr D_{\rm top}=\mathscr D_{\max}\cap(\sqrt T/(\tau(n)^2G^4),\sqrt T]\) and \(k_T=|\mathscr D_{\rm top}|\).
\[
 (\mathrm H_\Gamma)\qquad \lim_{p\ {\rm qualifying}}\ k_T^{\,2}\,\max_{d\in\mathscr D_{\rm top}}\frac{1+\Gamma_d}{\sqrt T}=0 .
\]
Under \((\mathrm H_\Gamma)\), \(S_\Lambda=o_{\eta,\varepsilon}(N_T)\) in absolute value, uniformly in \(M\) (split \(\mathscr D_{\max}\) into \(\mathscr D_{\rm top}\) and the rest and apply (5) to each). If \(n\) has no divisor in that band, \((\mathrm H_\Gamma)\) is vacuous. A sufficient form: for some fixed \(c_0>0\) and all \(d\in\mathscr D_{\rm top}\),
\[
 \sum_{\zeta\in\mu_d}\chi_p(1-\zeta)\ge-(1-c_0)d,\qquad
 \operatorname{Re}\sum_{\zeta\in\mu_d}\chi_p(1-\zeta)\psi(\zeta)\ge-\frac{d}{k_T^{2}\,\omega(T)}\quad(\psi\ne1\ \text{a character of }\mu_d),
\]
with \(\omega\to\infty\); then \(\Gamma_d\le(dL_d+1)/c_0\). This is a one-sided saving, by more than the divisor count, in mixed character sums over the subgroup \(\mu_d\), \(d\le\sqrt T\approx(p/2)^{1/6}\).

**(c) Two-sided necessary condition.** Since the exact-order blocks are orthogonal, \(|S_\Lambda|\le\sum_{d\in\mathscr D}\|P_d^=w'\|\,\|U_d\|\) and \(\|U_d\|\le\|Q_-\mathcal A_dU\|\). A decision-size price \(S_\Lambda\ge\varepsilon'N_T\) therefore requires, on divisors \(d\) with \(\Gamma_d\gg\sqrt T/(k_T^2)\) only, simultaneously: a positive fraction of \(\|w'\|^2\) in the order-\(d\) negative block; and class shares \(\pi\) of \(A_b\) or of a window mean of \(A_{a_0}\) with \(\mu^2E_-(\pi)\gg\sqrt T/k_T\), which by the identity behind (1) forces \(\sum_{c\ne c'}\pi_c\pi_{c'}[-\kappa_d(c-c')]\ge(1+\kappa_d(0))\|\pi\|^2-1/d-2E_+(\pi)/d\), i.e. heavy classes whose pairwise differences sit where \(\kappa_d\) is negative of unit size.

**What is known about \((\mathrm H_\Gamma)\).** For a fixed \(d\) every sign pattern consistent with evenness and the norm relations \(\prod_{\omega\in\mu_\ell}s(\omega\zeta)=s(\zeta^\ell)\) occurs for a positive density of primes (the archive lists \(s_d\equiv-1\) at \(d=3,5,7,9,11,13,15,21\)). The question is the range \(d\approx p^{1/6}\). There \(s_d\equiv-1\) means that \(\mu_d\) is a coclique of the Paley graph (\(\zeta-\zeta'=\zeta(1-\zeta'/\zeta)\), \(\chi_p(\zeta)=1\)). The best general clique bound is of order \(\sqrt{p/2}\) ([Hanson–Petridis](https://arxiv.org/abs/1905.09134)), and nontrivial bounds for \(\sum_{h\in H}\chi(h+a)\) over subgroups are available only for \(|H|\) near \(p^{1/2}\) and above ([Gong](https://arxiv.org/abs/1401.4618), [Chang–Shparlinski](https://arxiv.org/abs/1401.6611)). I know of no result at \(|H|\approx p^{1/6}\). I record this from a literature search, not from a proof of impossibility. Heuristically (independent even signs), \(L_d\approx\sqrt{2\log d/d}\) and \(\Gamma_d\approx\sqrt{d\log d}\), which would give \(|S_\Lambda|\le T^{3/16+o(1)}\). This heuristic is not evidence about qualifying primes.

## 6. Discriminating failed estimates

These record why the gain had to come from positivity of the endpoint, and what cannot be concluded.

1. **Coefficient bounds are exactly critical on both sides.** \(|\widehat U(\xi)|\le\|U\|_1/\sqrt n\le\mu_b+\mu_{a_0}\) and \(|\widehat{w'}(\xi)|\ll_M T^{-1/4}\) with \(m\le\sqrt T\,T^{o(1)}\) modes give \(\|P_\Lambda U\|^2\le m(\mu_b+\mu_{a_0})^2\) and \(\|P_\Lambda w'\|^2\ll_M mT^{-1/2}\): both are of the full size \(N_T^2\) and \(1\) at \(m\asymp\sqrt T\). The first is Theorem 1 with the trivial \(\Gamma_d\le d-1\).
2. **The within-class covariance R288 (4) is not small by flatness.** \(|L_\Lambda|\le\tfrac12\sum_d\|U_d\|\,\|\mathbf1_{B_d}(Kv-\mathcal A_dKv)\|\). For one class, \(K\mathbf1_cK=d^{-1}\sum_{l}e^{-2\pi ilc/d}M_lT_l\), where \(M_l\) is modulation and \(T_l\) is the convolution with symbol \(\chi_p((1-x)(1-\zeta^{-l}x))\). Weil's bound for mixed sums gives kernel entries \(O(n^{-1/2})\) for \(l\ne0\) (quoted, not rederived), so \(|\langle M_{-l}v,T_lv\rangle|\ll\|v\|_1^2/\sqrt n\asymp(C_*/(\eta\varepsilon))^2\): bounded, with no decay, because \(\|v\|_1^2\asymp|S|\asymp\sqrt n\). Excluding \(\|\mathbf1_cKv\|\asymp1\) for an arbitrary nonnegative unit \(v\) on \(\asymp\sqrt n\) sites is a restricted-isometry statement for the Jacobi-sum matrix beyond the Gershgorin range (\(|S|\le\sqrt n/d\)). I did not find such a bound, and it is not needed once \(\|P_\Lambda U\|\) is small.
3. **Scale of a surviving configuration.** A \(d\)-periodic component of \(U\) of energy \(\asymp N_T^2\), \(d\asymp\sqrt T\), has amplitude \(\asymp1/T\) on \(O(1)\) classes of \(n/d\asymp T^{5/2}\) sites: the lower donor cut \(M^{-3}/T\), the size \(|E|\ll_MT^{5/2}\), \(\|A_b\|_1\asymp\sqrt n\) and \(|S|\ll\sqrt n\) are all met at equality. No inherited size, support or flatness bound separates this configuration; only the sector constraint \(Q_+A_t\approx0\) with \(A_t\ge0\) does, and it does so exactly through \(\Gamma_d\).
4. **Parseval alone does not bound \(\Gamma_d\).** \(\sum_c\kappa_d(c)^2=(d-1)/d\) gives \((1+\kappa_d(0))E_-\le(1-\kappa_d(0))E_+-\kappa_d(0)+d(\sum_{t\ne0}\rho(t)^2)^{1/2}\), \(\rho=\pi\star\tilde\pi\). This limits a single heavy class unless \(P_d=o(d)\), but not two heavy classes at a difference \(t\) with \(\kappa_d(t)\approx-1\) (the \(d=2e\) example of §3).
5. **Sign.** Nothing here orients \(S_\Lambda\). In the mutually supporting picture \(A_b\approx-HKv+\dots\) on donors the block pairing is of the positive-semidefinite type \(\langle P_\Lambda(aU),P_\Lambda U\rangle/H\), so a favorable sign should not be expected on a divisor where \((\mathrm H_\Gamma)\) fails. This sentence is a heuristic.

## 7. Signed error ledger

| Step | Statement | Error, sign |
|---|---|---|
| R288 (1), rederived as (0) | \(\langle h,O_h\rangle=S_\Lambda+e_1\) | two-sided, \(\lvert e_1\rvert\ll_{\eta,\varepsilon}N_T/\sqrt G+N_T\sqrt{m\lvert J'\rvert/n}\) |
| Cauchy–Schwarz | \(\lvert S_{\Lambda'}\rvert\le\lVert w'\rVert\,\lVert P_{\Lambda'}U\rVert\) | absolute; sign of \(S\) discarded |
| Cover by maximal orders | \(\lVert P_{\Lambda'}U\rVert^2\le\sum_{\mathscr D'_{\max}}\lVert Q_-\mathcal A_dU\rVert^2\) | one-sided overcount \(\ge0\) (shared divisors) |
| Triangle | \(\lVert Q_-\mathcal A_dU\rVert\le\lVert Q_-\mathcal A_dA_b\rVert+\lVert Q_-\mathcal A_dA_{a_0}\rVert\) | one-sided; cancellation between endpoints discarded |
| Theorem 1 | \(E_-\le\Gamma_d+\rho_dE_+\) | one-sided, exact inequality, equality cases in §3 |
| Window | (3) | one-sided; costs \(\sqrt{2m}\) and \(2\rho_d^+/m\), both \(\ll((1+\Gamma_d)\sqrt T)^{1/4}\) in norm |
| Result (5) | \(\lvert S_{\Lambda'}\rvert\ll_{\eta,\varepsilon}N_T\lvert\mathscr D'_{\max}\rvert^{1/2}((1+\Gamma')/\sqrt T)^{1/4}\) | absolute, uniform in \(M\) |

No term of \(P_M^*\), of the receiver budget or of the height study is spent. The coefficient with which \(S_\Lambda\) enters is one in the score and two in the donor residual (R287), unchanged.

## 8. Finite evidence and replay

`paley-288-quotient-endpoint-price-verify.py` prints 30 JSON rows.

- **512-bit Arb, genuine cold orbits** at \(p=53,97,181,241,421\): Lemma 2(a),(b) at every \(t\le b\) (residual balls contain zero, radius \(<10^{-50}\)); (1)–(2) for every divisor \(d\ge2\) of \(n\) and every \(1\le t\le b\); every step of (3) for both endpoints and every window \(1\le m\le t\); and the bank inequalities for the prescribed bank (only \(d=2\) at these sizes) and a wider **finite-only** bank of all proper divisors. Ties (e.g. \(p\equiv1\bmod8\), \(d=2\), where \(\Gamma_2=0\) and the bank is empty) are enclosed ties.
- **float64 diagnostics** (tolerance \(10^{-9}\), not certificates) at \(p=1009,5281,10009,20161,30241,55441\) for all proper divisors: the same inequalities hold; \(Q_+\) identity residual \(\le2.2\cdot10^{-16}\).
- **Arithmetic survey** (float64) of \(\Gamma_d\) over all \(p<60000\), \(p\equiv1\bmod4\), \(3\le d\le512\), \(d\mid n\) (29 534 pairs), and the linear-programming value of (1a) with \(B=1\) on six pairs.

| \(d\) range | pairs | median \(\Gamma_d/\sqrt{d\log d}\) | max \(\Gamma_d/\sqrt{d\log d}\) | max \(\Gamma_d/(d-1)\) | share with \(\Gamma_d>d^{3/4}\) |
|---|---:|---:|---:|---:|---:|
| 17–32 | 3800 | .682 | 2.50 | 1.000 | .0042 |
| 33–64 | 3877 | .775 | 1.60 | .488 | .0093 |
| 65–128 | 3888 | .841 | 1.63 | .380 | .0041 |
| 129–256 | 3892 | .910 | 1.72 | .311 | .0010 |
| 257–512 | 3840 | .955 | 1.73 | .235 | 0 |

The worst pair with \(d\ge33\) is \(p=51913,\ d=42\): \(L_{42}=.976\), \(\Gamma_{42}=20\), which is exactly the \(d=2e\) structure of §3 with \(\mu_{21}\) a Paley coclique. On the genuine orbits the realized \(E_-(\pi_b^{(d)})\) stays between 1.2 and 1.42 even at \(d=n/2\), against \(\Gamma_d\) from 27 to 230. The LP values are about half of \(\Gamma_d\) on the larger samples (e.g. \(p=10009,d=139\): \(6.57\) against \(22.3\); \(\sqrt d=11.8\)).

At these sizes \(a_0\le5\), so no row probes the asymptotic band \(d\approx\sqrt T\to\infty\), the qualification of any prime, or \(S_\Lambda\) itself (the adjoint \(w'\) is not constructed here; only \(\|P_\Lambda U\|\) is). The survey describes small primes and is not evidence for \((\mathrm H_\Gamma)\) on qualifying families.

~~~sh
set -o pipefail
.venv/bin/python -B research/paley-288-quotient-endpoint-price-verify.py \
  | cmp - research/paley-288-quotient-endpoint-price-verify.jsonl
shasum -a 256 research/native-claude-quotient-endpoint-price-288.md \
  research/paley-288-quotient-endpoint-price-verify.py \
  research/paley-288-quotient-endpoint-price-verify.jsonl
~~~

The float rows are rounded to eight significant digits; a byte comparison on another platform may differ in last digits of those rows. The Arb assertions are the certified part.

## 9. What remains, and the decision it feeds

- **Supported part.** The endpoint debit can be removed in the iterated upper test for the bank \(\mathscr D_{\rm good}\), unconditionally and without \(P_M^*\). The complementary-height obligation is then stated with tested orders in the divisor closure of \(\mathscr D_{\rm good}\).
- **Inconclusive part.** For top-band orders with \(1+\Gamma_d>\sqrt T/(\tau(n)^2G^4)\) the debit is retained with its sign. The precise remaining estimate is \((\mathrm H_\Gamma)\): a one-sided bound on \(\kappa_d(c)=d^{-1}\sum_{\zeta\in\mu_d}\chi_p(1-\zeta)\psi_c(\zeta)\) for divisors \(d\mid n\) near \(\sqrt T\). It is genuinely prime arithmetic, it affects only the absolute bound, and it is independent of the orbit. An orbit-side alternative is to show directly that the class shares of \(A_b\) and of window means of \(A_{a_0}\) have \(E_-(\pi)=o(\sqrt T/k_T^2)\); the diagnostics show \(E_-\approx1.3\) but prove nothing asymptotic.
- **Not refuted.** No qualifying trajectory with positive normalized price is produced; the structured sub-symbols are a static obstruction to the method, not a counterexample.
- **Possible sharpening.** Replace \(\Gamma_d\) by the LP value of (1a); and bound \(\|P_\Lambda w'\|\) on the same divisors to weaken \((\mathrm H_\Gamma)\) to the product criterion in §5(c).

No result here establishes R287 (7), the growing-energy estimate, the ordered Jacobi pairing or the ordinary theta limit.
