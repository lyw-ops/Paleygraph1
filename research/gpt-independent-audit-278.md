# R278 independent audit of the signed endpoint and shallow hinge

## Verdict

**Inconclusive on the critical first tail.** On the genuine critical class, R278 proves a subcritical joint edge deletion, a weighted absolute bound on the defect of the signed receiver rows, and an exact allocation of a common fraction of both signs. The price of the allocation is its actual coefficient of the physical hinge. After paying that coefficient, (9) is equivalent to the assigned R277 (8) test in the prescribed iterated limit. The required vanishing of its normalized positive part is open. The single-mask norm estimate and the positive-shift localization are additional two-sided comparisons. None of these estimates establishes the growing-energy branch or the ordinary prime Lovász theta limit.

### Physical class and exact starting score

Fix \(\eta>0\) and both constants in \(\|x_b\|^2\asymp\sqrt T\) along genuine primes \(p\equiv1\bmod4\). Use counting norms, \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ d=b-a,\ I=[l,b)\cap\mathbb Z,\ m=d-1\). For the actual symmetric convolution with multiplier \(\chi_p(1-g_*^{2k})\) at a primitive generator, \(j_*=\mathbf1/\sqrt n,\ P=I_n-j_*j_*^*,\ K^2=P,\ Q_\pm=(P\pm K)/2\), and \(\sqrt n\max_{ij}|K_{ij}|=L_K=O(1)\). Both orbits start at zero, use \((u+K\phi(u))/2,\ \phi_i(u)=\sqrt{u_i^2+4w_i}\), and have unit marked weight. The cold and warm bulk floors are respectively zero and \(1/(nT)\).

Use \(A_t=(\phi^0(x_t)-x_t)/2,\ C_t=(\phi^0(x_t)+x_t)/2,\ c_t=(\phi^w(z_t)+z_t)/2,\ \Omega=\sum_I c_t,\ \theta=\eta d/\sqrt n\). Off the mark take \(g=[-x_b-|x_a|-\Omega-\theta]_+\), with \(g(0)=0,\ H=\|g\|,\ v=g/H\) for \(H>0\) and zero otherwise. On \(S=\operatorname{supp}v\), \(r_i=-x_b(i)>\theta\). The inherited class requires, on \(S\), honest \(x_t(i)\le0\) throughout \(I\). Other donors may switch. Here \(\langle r,v\rangle\le\|x_b\|\), \(|S|\ll_\eta T^{3/2}\), and \(\|v\|_1\ll_\eta T^{3/4}\). Every restricted receiver retains this original normalization.

The masks agree including their boundaries. Split the true \(A_b\), soft mark included, into \(u_0,u_1,u_2\) at \(t_0=(TG^2)^{-1}\) and \(t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d))\), assigning each equality to the lower class. For \(E=(A_a-u_1)_+\), take the least \(s\ge0\) with \(L_K\|(E-s)_+\|_1\le\eta d/4\), \(B=(E-s)_+,\ F=u_1-A_a+B\), and \(\gamma=F/(u_1-A_a)\) with zero convention. On negative differences the cap retains their magnitude up to \(s\), so \(0\le\gamma\le1\), also at \(s=0\). At \(R=2^j\theta\), \(w_R=v\mathbf1_{R\le r<2R}\), \(h_0=M^{-3}/T,\ h_R=\max(h_0,M^2T^{-3/2}/R^2)\). With bars denoting means of \(C_t+c_t\), the actual \(W=a(\bar U_{[0,a)}+\bar U_{[b-a,b)}+\alpha\bar U_I)\) uses \(\alpha=\min(1,T^{1/4}/(1+\|\bar U_I\|))\). Freeze
\[
 \Gamma_R=\gamma\mathbf1_{W\le G^3|F|}\mathbf1_{h_0<|F|\le h_R},
 \qquad y=\sum_R\Gamma_R K w_R,\qquad k=Q_-y .
\]

Write \(O=S^c,\ U=A_b-A_a,\ \ell=\log(2+G),\ B_0=\ell^2,\ h=(TB_0^3)^{-1},\ h^+=B_0T^{-1/4},\ S_0=S\cap\{r\le h^+\}\). Only after forming the masks set
\[
 D=\mathbf1_{O\cap\{h<|U|\le h^+\}}U+\mathbf1_{S_0}(g+\theta\mathbf1_S+\beta).
\]
The timed \(\beta_i\) sums \((z_t(i))_+\) on \(S\) for \(t\in I,\ t<b-\lfloor\sqrt T/G\rfloor\), \(|x_t(i)|<G^2r_i/\sqrt T\), and \(J^{-1}\sum_{s'=0}^{J-1}|x_{t+s'}(i)|<r_i/G\), \(J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). It is zero off \(S\). The unweighted shallow field contains \(\theta\) even at a site with arbitrarily small positive \(v_i\). The timed debit is \(V=\sum_S v_i\beta_i\). The signed threshold density is
\[
 b_i=\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i,\qquad
 B_{\rm th}=\sum_S v_i b_i
 =\langle\theta\mathbf1+Ku_2-KB,v\rangle-\langle u_2,y\rangle .
\]
Self-adjointness gives the last equality. Flatness and the water-level budget cost at most \(\theta/4\) for \(KB\), and \(\|u_2\|_1\le\|A_b\|^2/t_1\) costs at most \(\theta/2\) for the block-dependent field. Thus \(b_i\ge\theta/4\). Formula (1) is precisely
\(\mathcal J_M=-\langle D,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle\).
Both debits cover the entire original \(S\). Replacing \(b_i\) by its floor would give only an upper test. The warm predecessor is \(\mathcal W_M=-\langle\Omega,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle\), with the original used and unused timed debit already combined. [R277 study](gpt-signed-warm-transport-277.md) · [R277 audit](gpt-independent-audit-277.md)

### Endpoint transport and the joint edge cut

Put \(\delta_t=x_{t+1}-x_t,\ e_t^{\,w}=z_t-x_t,\ \mu_t=j_*^*\phi^0(x_t)/2\). Projecting the step gives \(Q_+A_t=Q_+\delta_t,\ Q_-C_t=-Q_-\delta_t,\ j_*^*A_t=\mu_t\). The states are centered and the factors retain their means. Summing the cold factor increments from \(a\) through \(b-1\) includes \(C_b\). The warm telescope starts at \(l\). For \(C_I=\sum_I C_t\),
\[
 U=Q_- C_I-Q_-\delta_b+Q_+(\delta_b-\delta_a)+(\mu_b-\mu_a)j_*,
 \qquad Q_-(\Omega-U)=Q_-(\delta_b-e_b^{\,w}+e_l^{\,w}).
\]
Thus \((I-Q_-)U=Q_+(\delta_b-\delta_a)+(\mu_b-\mu_a)j_*\), and \(I+K\) doubles the plus component and keeps the same mean. The inherited speed, energy and same-start estimates give \(O(1+T^{1/16})\) for both nonnegative-sector expressions and \(O(1)\) for the negative-sector discrepancy. On \(S\),
\[
 U_i=g_i+\theta+\Omega_i+(x_a(i))_+,\qquad 0\le D_i\le U_i\le r_i .
\]
The first honest visit at \(l\) gives \(\|\mathbf1_S(x_a)_+\|\le\|\delta_a\|\). R277 gives \(0\le\mathbf1_S\Omega-\beta\) with counting norm \(O_\eta(1+T^{1/4}/G)\). This last bound includes the suffix comparison, the two failed depth tests and the true warm floor correction \(m\sqrt{|S|}/\sqrt{nT}\). A scalar discrepancy against \(v\) alone would leave the unweighted shallow test uncontrolled.

Here are the estimates for replacing \(U\) by \(D\). Both fields have norm \(O(T^{1/4})\). For \(|U|\le h\) on the exterior, clipping \(A_b,A_a\) separately, the terminal bound is \(O((h\sqrt n)^{1/2})\). With \(q\asymp a/B_0^2\), the prefix bound is \(O(\sqrt q+(h\sqrt n)^{1/2}(a/q)^{1/4})=O(T^{1/4}/B_0)\). The large exterior and deep hinge form \(X\) with \(|X|\ll T/B_0^2\). Their first-norm price against a flat test of supremum \(O_\eta(T^{-3/4})\) is \(O_\eta(T^{1/4}/B_0)\), since their total first norm is at most \((\|U\|^2+\|x_b\|^2)/h^+\). This applies to \(y\) by flatness and the disjoint, nonnegative \(w_R\). For \(k\) use \(2k=y-Ky-j_*j_*^*y\). Its direct restriction costs \(\sqrt{|X|}\|y\|_\infty\), its mean costs \(\sqrt{|X|/n}\|y\|\), and duality bounds the kernel term by
\[
 \|y\|\sup_{\|f\|=1,\ \operatorname{supp}f\subset X}
 \|\mathbf1_{\{|F|>h_0\}}Kf\|
 \ll M^{3/2}\|y\|(T^{-1/8}+\sqrt{|X|/T}).
\]
This follows from \(\#\{|F|>h_0\}\ll M^6T^{5/2}\) and the genuine fourth moment below. The independently proved (10) yields \(\|y\|=O_{\eta,M}(1)\) eventually, hence \(\|k_X\|\ll_{\eta,M}B_0^{-1}\). Small changes, \(X\), and the unweighted shallow difference now cost \(O_{\eta,M}(T^{1/4}/B_0)\) against either \(k\) or \(y\). Pairing \(U\) with \(y-k\) costs \(O_{\eta,M}(1+T^{1/16})\) by the projected endpoint. This proves the first bound in (2).

For the second bound choose *any* real \(|m_i|\le1\). The test \(K(mv)\) has norm at most one and supremum at most \(L_K\|v\|_1/\sqrt n\), so the same small, large and shallow comparisons cost \(O_\eta(T^{1/4}/B_0)\) independently of \(m\). Use \(-KU=U-(I+K)U\), then the formula for \(U_i\) on **all** of \(S\). Taking the supremum over \(m\) gives
\[
 \sum_S v_i|-(KD)_i-(g_i+\theta+\beta_i)|\ll_\eta T^{1/4}/B_0.
\]
The sign is taken after kernel summation. The estimate permits observation-dependent receiver weights. An arbitrary field of norm \(O(T^{1/4})\) has no corresponding endpoint identity.

The uniformity in adaptive site weights applies here to the receiver defect. The first assertion of (2) tests the specific \(D\) against \(y-k\). Arbitrary donor weights inserted there would break the projected endpoint argument.

Give each retained exterior sender height \(s_j=|U_j|\), each shallow hinge sender \(s_j=r_j\), and the others zero. Then \(\sum s_j|D_j|\le\|U\|^2+\|x_b\|^2\ll T^{1/2}\). Majorizing the strict deletion indicator by \(Tr_i s_j/\ell\) costs at most
\[
 \frac{L_K T}{\ell\sqrt n}\langle r,v\rangle\sum_j s_j|D_j|
 \ll_\eta T^{1/4}/\ell
\]
in total variation, for masked and unmasked edges. Equality at the cutoff is retained. Every surviving sender to \(i\) satisfies \(s_j\le\ell/(Tr_i)\ll_\eta\ell T^{-1/2}\). This product cut concerns \(D\). The selector's bound on \(R^2|F(j)|\) concerns a different height and stays in the original masks.

### Same-row allocation and normalization

Put \(f_{ij}=-K_{ij}D_j\mathbf1_{r_i s_j\le\ell/T}\). Sum its positive and negative magnitudes in each row to obtain \(A_i,N_i\), and sum them with \(\Gamma_{R_i}(j)\) to obtain \(p_i,n_i\). Write \(d_i^{\rm phys}=g_i+\theta+\beta_i\). The row defect \(e_i=A_i-N_i-d_i^{\rm phys}\) has \(\sum v_i|e_i|\ll_\eta T^{1/4}/\ell\) by (2) and the unmasked deletion. This genuine cancellation controls any adaptive common fraction on a row, including rows outside \(S_0\). Taking absolute values before applying \(K\) would produce \(A_i+N_i\).

Set \(a_i^+=p_i/A_i,\ a_i^-=n_i/N_i\) with fraction one for an empty class. For \(\delta_M=1/(2\sqrt M)\) define
\[
 t_i=\min\{a_i^+,a_i^-,1-\delta_M,(b_i+\beta_i)/(\theta+\beta_i)\},
 \quad \rho_i=b_i+\beta_i-t_i(\theta+\beta_i),
 \quad c_M=\sum_S t_i v_i^2 .
\]
The denominator in the debit cap is positive. These are the largest same-row fractions satisfying all four bounds. The residual adverse \(p_i-t_iA_i\), favorable \(n_i-t_iN_i\), and unused local debit \(\rho_i\) are separately nonnegative. The latter two enter with minus signs. The matched difference less its paid debit is exactly \(t_i(g_i+e_i)\). Weighting its physical part by \(v_i\) gives \(c_MH\), including when different sites choose different minima.

With \(s_i^*=\min(a_i^+,a_i^-)\), the residual brace in (6) is exactly
\[
 A_i[a_i^+-a_i^-]_+-N_i[a_i^--a_i^+]_+
 +(s_i^*-t_i)(d_i^{\rm phys}+e_i)-\rho_i .
\]
This follows by subtracting \(s_i^*\) from both fractions first. At a binding adverse minimum the whole adverse flux is paid, and the remaining brace is nonpositive. A strict favorable minimum exhausts the favorable class. A binding cap may leave both. The unmatched common part then tests the signed physical height with its row defect. Upper estimates may discard a nonpositive brace, but the exact remainder \(\mathcal R_M\) sums every brace against \(v_i\) and adds \(\langle u_0,y\rangle\) once. Explicitly,
\[
 \mathcal R_M=\sum_{i\in S}v_i\big[(p_i-t_iA_i)-(n_i-t_iN_i)-\rho_i\big]+\langle u_0,y\rangle .
\]
The extra condition \(a_i^+\le\min(a_i^-,1-\delta_M,(b_i+\beta_i)/(\theta+\beta_i))\) at every receiver exhausts all residual adverse flux. It is sufficient because the original shallow return is \(O_\eta(T^{1/4}/\sqrt G)\) and the slack is bounded below at fixed \(M\). Individual finite matches imply no such ordering.

For finite primes, \(-\langle D,k\rangle=-\langle D,y\rangle+L_D\), \(L_D=\langle D,y-k\rangle\). Expanding the \(y\) term recovers the masked flux plus the *signed* deleted masked sum \(E_{\rm cut}=\sum_{\rm deleted} -v_i\Gamma_{R_i}(j)K_{ij}D_j\). Hence
\[
 (1-c_M)\mathcal J_M
 =\mathcal R_M+\underbrace{L_D+E_{\rm cut}+\sum_i v_it_ie_i}_{\varepsilon_M}
   +c_M(H-\mathcal J_M).
\]
The three absolute prices are respectively \(O_{\eta,M}(T^{1/4}/\ell^2)\), \(O_\eta(T^{1/4}/\ell)\), and \(O_\eta(T^{1/4}/\ell)\). The finite compensation has a plus sign and uses the entire physical comparison.

At every fixed \(M\ge1\), R277's warm-to-endpoint error is \(O_{\eta,M}(T^{1/4}/\ell)\). Indeed its signed discrepancy is \(-\langle U-D,k\rangle-\langle\delta_b-e_b^{\,w}+e_l^{\,w},k\rangle\). The normalized differences between \(\mathcal W_M\) and the inherited \(D(M,M^{-3}/T)\) and \(D_{\rm tr}(M,G^3)\) scores also vanish at fixed \(M\). R275–276 retain a normalized prime-limsup price \(O_\eta(M^{-1})\) between \(\mathcal W_M\) and \(H\). Consequently \(\limsup_p T^{-1/4}|H-\mathcal J_M|\ll_\eta M^{-1}\). Since \(0\le c_M\le1-\delta_M\), the price from \(\varepsilon_M\) after division and normalization tends to zero at that fixed \(M\). The compensating term costs at most \(O_\eta((M\delta_M)^{-1})=O_\eta(2/\sqrt M)\) in the inner limsup. Positive part is 1-Lipschitz and \(1-c_M>0\). Thus the two normalized positive-part prime limsups differ by at most this last price. Their outer limsups agree. Equality of the inner limsups at a given \(M\) is stronger than (8). A diagonal \(M(p)\), or omission of the denominator from the residual, would change the test. For \(H=0\), \(v=y=k=0\), all receiver sums, scores and finite errors vanish, \(c_M=0\), and the slack is one. The exterior field \(D\) itself may survive.

### Counting-norm and shifted comparisons

The R277 nesting argument supplies an \(O_\eta(\ell)\) norm. For (10) take the common \(L=\gamma\mathbf1_{W\le G^3|F|}\mathbf1_{|F|>h_0}\). Exactly \(LKv-y=\sum_R L\mathbf1_{|F|>h_R}Kw_R\). Hölder with \(\#\{|F|>s\}\ll\sqrt T/s^2\) and the complete Paley estimate
\[
 \|Kf\|_4\ll n^{-1/4}(\|f\|+p^{-1/8}\|f\|_1)
\]
gives \(O(T^{-5/8}h_R^{-1/2}(\|w_R\|+T^{-3/8}\|w_R\|_1))\) per block. The input may depend on the orbit. On \(h_R>h_0\), the reciprocals increase geometrically by factors of at least four. Their sum is at most \(4/(3h_0)\). Cauchy–Schwarz and disjointness pay the norm terms. Group every floor tie into one vector with the same multiplier, of norm at most one, at cost \(O(T^{-5/8}h_0^{-1/2})\). For the first-norm terms, also on the tied group by additivity, \(h_R^{-1/2}\le T^{3/4}R/M\) and \(\sum R\|w_R\|_1\le\langle r,v\rangle\). This yields
\[
 \|LKv-y\|\ll_\eta M^{3/2}T^{-1/8}+M^{-1}.
\]
In particular \(\limsup_p\|k\|\le\limsup_p\|y\|\le1+C_\eta/M\) at fixed \(M\). Testing the difference on \(D\) can still cost \(O_\eta(T^{1/4}/M)\) on that scale after the prime limsup. The row allocations use the true block masks throughout.

For the shift in R278 only, take \(E_0=O\cap\{|U|\le T^{-1}\ell^{-3}\}\), \(C=Q_-P_{E_0}Q_-\) on the negative sector, \(\lambda=\ell^{-1}\), \(z_\lambda=(C+\lambda I)^{-1}k,\ k_\lambda=\lambda z_\lambda\). From \(k-k_\lambda=Q_-P_{E_0}z_\lambda\) the **exact** warm score with all its payments is
\[
 \mathcal W_M=-\langle\Omega,k_\lambda\rangle
 -\langle P_{E_0}Q_-\Omega,P_{E_0}z_\lambda\rangle
 -V-B_{\rm th}+\langle u_0,y\rangle .
\]
It is the projection of the entire occupation in the correction. The bounds \(s/(s+\lambda)^2\le(4\lambda)^{-1}\) and \(\lambda/(s+\lambda)\le1\) give \(\|P_{E_0}z_\lambda\|\le\|k\|/(2\sqrt\lambda)\), \(\|P_{E_0}k_\lambda\|\le\sqrt\lambda\|k\|/2\), and contraction. At the low cutoff the terminal clip and prefix estimate with \(q\asymp a/\ell^2\) give \(\|P_{E_0}U\|\ll T^{1/4}/\ell\). Thus the absolute correction costs \(O_{\eta,M}(\sqrt\ell(T^{1/4}/\ell+1+T^{1/16}))=O_{\eta,M}(T^{1/4}/\sqrt\ell)\).

On \(X=(O\cap\{|U|>h^+\})\cup(S\setminus S_0)\), \(|X|\ll T/\ell^4\). Energy bounds give \(|E_0^c|\ll_\eta T^{5/2}\ell^6\), including \(S\). For a unit \(f\) on \(X\), the same fourth moment gives
\[
 \|P_{E_0^c}Kf\|\ll_\eta\ell^{3/2}(T^{-1/8}+\sqrt{|X|/T})
 \ll_\eta\ell^{-1/2}.
\]
Since \(Kk_\lambda=-k_\lambda\), split \(-\langle k_\lambda,Kf\rangle\) over \(E_0,E_0^c\). Contraction on the first and the reverse-direction estimate on the second give \(\|(k_\lambda)_X\|+\|(k_\lambda)_{E_0}\|\ll_{\eta,M}\ell^{-1/2}\). Both omitted ranges are controlled in norm. Pairing \(U\) there costs \(O_{\eta,M}(T^{1/4}/\sqrt\ell)\). Within the negative-sector pairing the replacement of \(\Omega\) by \(U\) costs only \(O_{\eta,M}(1)\). Replacing \(U\) by \(g+\theta+\beta\) on \(S_0\) costs \(O_{\eta,M}(1+T^{1/4}/G)\). Restoring R277's \(\mathcal W_M\) first costs \(O_{\eta,M}(T^{1/4}/\ell)\). Together these give the two-sided error \(O_{\eta,M}(T^{1/4}/\sqrt\ell)\) for \(\mathcal J_M\) tested as \(-\langle D',k_\lambda\rangle-V-B_{\rm th}+\langle u_0,y\rangle\), where \(D'=D\) on \(S_0\) and \(O\cap\{T^{-1}\ell^{-3}<|U|\le h^+\}\), and is zero elsewhere.

The low-change draft supplies the full-score resolvent identity and spectral inequalities. The study changes its parameters and proves the large-change estimate for its own shifted vector. This leaves the draft's different pair \((\ell^{-6},T^{-1}\ell^{-15})\) outside that large-change conclusion. The exterior-mean draft shares the endpoint and nesting inputs. Its favorable quadratic comes from recentering by \(m_R(\mathbf1-w_R/\|w_R\|_\infty)\), with signed local term charged to \(B_R\). R278 uses no such subtraction. No part of that quadratic or fractional threshold allocation enters \(t_i\) or \(\rho_i\). [Low-change draft](../coordination/drafts/round-277-low-change-dual-resolvent.md) · [Compensated-mean draft](../coordination/drafts/round-277-compensated-warm-exterior-mean.md)

### Transfer through the complete hinge

At R273 take the true terminal negative bulk \(N\) including ties and excluding the mark, \(A=P_N|_{\operatorname{ran}Q_+},\ q_N=P_NQ_+e_0,\ R_\sigma=(AA^*+\sigma I_N)^{-1},\ \sigma=G^2/T\). The ordinary input in augmented coordinates is \((v_N,0)\). The identity \(Q_+A_b=Q_+\delta_b\) restricted to \(N\) gives \(AA^*(P_NA_b)+A_b(0)q_N=AQ_+\delta_b\). Since \(H=\langle P_NA_b,v_N\rangle-D_v\), \(D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle\), insertion of \(R_\sigma\) gives
\[
 H=\langle\sigma P_N A_b-A_b(0)q_N,R_\sigma v_N\rangle-D_v
     +\langle Q_+\delta_b,A^*R_\sigma v_N\rangle .
\]
The last term costs \(\|\delta_b\|/(2\sqrt\sigma)=O(T^{1/4}/G)\). The ordinary zero atom survives and \(q_N\in\operatorname{ran}A\) annihilates that atom on the marked row. The ordinary \([0,G^3/T)\) and marked \((G/T,G^2/\sqrt T)\) ranges use the same positive shift and the displayed soft-mark sign. [R273 terminal comparison](gpt-augmented-negative-receiver-273.md)

For R272 set \(C_b=KPM_bP\) on \(j_*^\perp\), with minus on bulk ties and \(M_b(0)=x_b(0)/\phi^0(x_b)(0)\). Put \(A'=(I+C_b)/2,\ D_2=(I-C_b)^2,\ S_i=D_2D_2^*,\ S_o=D_2^*D_2,\ P_r=\mathbf1_{[0,r^2]}(S_o)\). The smooth weights are \(L_t=t^2(\Lambda^2+t^2I)^{-1}\) for \(\Lambda=(K-PM_bP)(K+j_*j_*^*)(K-PM_bP)\). Retain \(r=G/T,\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2}\) and outgoing \(\rho_0=T^{-3}G^{-4}\). Use \(w=Pv,\ w'=(I-L_\rho)w,\ t_r=(I-P_r)w',\ v_o=L_\tau w'\). The smoothed input \(KL_\tau K\delta_{3T}\) has low cut \(x_L\) through radius \(\sigma'=T^{-3/4}\sqrt G\) and \(x_H\) on the exceptional range of \(S_i^{-2}\mathbf1_{(\sigma'^2,\infty)}(S_i)[S_i^2-D_2^2(D_2^*)^2]\). \(B_c\) uses the central binomial weights of \(C_b^k\) on \(|k-T/2|\le\sqrt{T\log T}\). The comparison is
\[
 -m\langle B_c(x_L+x_H),P_rv_o\rangle+\mathcal S_{270}
  +Y_s-Y_r-Z-E_v+E_r+\langle x_l,t_r\rangle
 =H+O(T^{1/4}G^{-1/4}+T^{-5/4}).
\]
Here \(Y=\delta_b-(A')^T\delta_{3T}\) uses a time power. \(Y_s=-m\langle Y,w'\rangle,\ Y_r=-m\langle Y,t_r\rangle\). \(E_v,E_r\) pair \(x_b-x_l-m\delta_b\) with \(v,t_r\). Activity tests \(w'-t_r\) while drift tests \(w-t_r\). \(Z=D_v+\langle x_l,v\rangle\). The prefix on \(t_r\) returns with plus sign. Keep \(m\|Y\|=o(T^{1/4})\) or the matching smooth scalar payment on its original stream. Every unpaid marked and bulk increment retains its time power \((A')^{b-1-t}\), \(3T\le t<b\), including exponent zero. The first-rectangle implication keeps the actual signed adjoint prefix and all corresponding adjoint payments, vanishing honest affine defect, and \(O(1+G^2)\) static Abel cost.

The scored mean approximates \(m\mu_b\langle PM_bj_*,L_\rho w\rangle\). In the inherited Gram coordinates \(A_E=B_{EE}+iI,\ W_E=B_{ED'}\), retain
\[
 D_{\rm eff}=B_{D'D'}+iI-W_E^{\mathsf T}A_E^{-1}W_E,\qquad
 D_{\rm eff}^{-1}=H_D^{-1/2}(K_D+iI)^{-1}H_D^{-1/2},
\]
where \(H_D=\Im D_{\rm eff}\), \(K_D=H_D^{-1/2}(\Re D_{\rm eff})H_D^{-1/2}\). Both coupled legs use \(H_D^{-1/2}W_E^{\mathsf T}A_E^{-1}\). The real left Gram projection on \((0,T^{-1/2})\) precedes \(D_g,J_g\) and coupling. The right input keeps \(J_gD_g U_{\rm Gram}^{\mathsf T}v\) at the original \((0,T^{3/2}G^2]\) cut. Bilinear transposes, both linear marked terms and the marked quadratic survive. At \(b_*=T^{3/4}G\) the real weight \(1/(1+\kappa^2)\) includes its unit atom through \(|\kappa|\le\sqrt{b_*}\). The phase weight is \(-\kappa/(1+\kappa^2)\) on \(1/b_*<|\kappa|\le b_*\). The diagonal \(-\Im(x_E^{\mathsf T}A_E^{-1}v_E)\), recentering \((1-j_*^*M_bj_*)\langle j_*,v\rangle\) and baseline \(+\rho\Im(h'^{\mathsf T}R_0v)\) enter once. The residual normalization passes through the entire \(H\). It supplies no separate estimate on a Schur summand and spends no second prefix or threshold. [R272 signed ledger](gpt-signed-annulus-defect-pairing-272.md)

## Receipts, dependence and ranked next test

**Rank 1.** For `cand:delayed-window-negative-tail` decide
\[
 \limsup_{M\to\infty}\ \limsup_{\substack{p\to\infty\\p\ {\rm qualifying}}}
 \frac{[\mathcal R_M]_+}{(1-c_M)T^{1/4}}=0 .
\]
The positive contribution to compare is the actual unmatched same-row adverse flux and the signed shallow return. Against it stand the actual remaining favorable flux and each receiver's unused debit. A refutation requires excess persisting in this order of limits for one fixed \(\eta\) and fixed critical constants under the original premises. The estimates give an equivalent test, with no proof or refutation of its sign.

**Finite arithmetic.** All 17 frozen outputs reproduced byte for byte, including 15 numerical archives (R265–273, both R274 modes, R275–278), the inherited atom diagnostic and the study's Pandoc output. The 1024-bit Arb/Acb R278 checker rebuilds the two physical orbits, sharing arithmetic and orbit routines with earlier rounds. A separate 768-bit real-cosine reconstruction below uses the earlier independent auditor's physical orbit, computes the R278 allocations in physical coordinates and checks all seven analytic controls at both \(M=1,2\), plus the modified split at 2069. Its compared balls have radii below \(10^{-55}\) and overlap the saved decimal enclosures. Its finite signed identities enclose zero with absolute error below \(10^{-55}\). It also checks the common-mask difference coordinatewise, and the full correction, energy and negative-sector identities on the smaller shifts at \(M=2,\ p\le181\).

| \(p\) | \(\eta\) | R277 (8) at \(M=2\) | Residual at \(M=2\) |
|---:|---:|---:|---:|
| 13 | 3/1000 | .023111 | −.006430 |
| 53 | 119/1000 | .143934 | −.016383 |
| 97 | 1/200 | .185610 | .083196 |
| 181 | 119/1000 | −.001624 | .001667 |
| 389 | 1/200 | .225953 | .089850 |
| 2069 | 1/200 | .205154 | .085823 |
| 53 | 1 | 0 | 0 |

At nonempty 53, \(M=2\), the signed edge deletion is \(+.159022\) and the weighted defect is \(-.155561\). At 2069 the residual changes from \(-.011365\) at \(M=1\), with 16 strict adverse minima among 66 receivers, to \(+.085823\) at \(M=2\), with \(c_M\simeq.646447\). The latter row has signed imbalance \(+.022452\) and common physical cost \(+.066636\) before its cap error and debit. All seven analytic upper cutoffs leave the deep hinge empty. The supplementary upper cutoff at 2069 puts 62 of 66 sites there and retains the full timed debit of about \(4.37964\cdot10^{-5}\). It checks a different finite cutoff with the original masks. These checks concern actual finite orbits. Earlier floating-point and abstract atom/model controls have their own scope. Finite signs do not verify the activity premise or decide the prime limsup. [Study](gpt-signed-endpoint-shallow-hinge-278.md) · [Interval archive](paley-278-signed-endpoint-shallow-hinge-interval.jsonl)

**Dispatch and review.** The before snapshot at 18:12:36.470892 UTC on 2026-11-29 names one call. Its prose identifies `cand:delayed-window-negative-tail`, its structured per-call ID list is empty, and the pre-dispatch comparison records no active sibling. Both R277 notes appear in the byte-bound study prompt. Timing and overlap for other unassessed alternatives remain unknown. The actual starts below come from bounded rollout turns with matching original CLI thread events, user prompts, models, effort and working directories. [Before snapshot](../coordination/shared-obligations/round-278-before.json) · [Dependency assessment](../coordination/drafts/round-278-dependency-assessment.json)

| Stage on 2026-11-29 UTC | Thread | Actual start | Completion observed |
|---|---|---|---|
| Study | `01a22882-9a26-74a0-bf69-76e7bd419468` | 18:12:58.816 | 18:28:24.662, CLI exit 0 |
| Read-only blind assessment | `01a22891-5cca-7b50-b154-472850792ef7` | 18:29:06.357 | 18:29:45.943, CLI exit 0 |
| Detailed resume | `01a22891-5cca-7b50-b154-472850792ef7` | 18:30:33.045 | This audit was written during the turn. |

All three actual turn contexts record `gpt-6.2-astra` and `high` effort. The blind turn contained zero tool calls. Its final CLI message matches the frozen blind assessment. The resumed turn has workspace-write access. The input check binds the study and the mathematical part of the R277 baseline in the blind prompt. The fresh thread and the zero-tool stage establish the stated procedural separation. This is an independent agent assessment. [Frozen blind result](../coordination/drafts/round-278-blind-assessment.md)

**Frozen SHA-256 receipts**

| Input | SHA-256 |
|---|---|
| Frozen inflight | `3b8006e4fb165fcf212ccc162616a43da60721d7813088662cfffca3d78080b8` |
| Canonical ordered list of all 229 frozen inputs | `413d6883eeb0b7ae8a922b378636956b9ca9313d0e602fa32fddbdc5eb26f206` |
| Mission | `b28032a89ebe4f058a93d8608462cb96dbc17cce73bf82a390eccc9c985ac8df` |
| Brief | `e84c9538c937874ca1fe2cd6ff56320ebb6db8e8d6df00cbcb8d3450b9b47487` |
| R277 mathematical baseline, complete source file | `a010cddbafa3efb981a561fc2d6613121861df8080a752866010688b48d47e11` |
| R278 report | `772e3bba4ded6845509c7131e289c5776f3e8954a12f7c9db764555ff09d8814` |
| R278 checker | `add716076ed5f9cb3bfa3af54f34920c5b46532b3481ae8fd5d27f08588bf7e3` |
| R278 numerical archive | `00e028ebf35474e24a56fc050f540fb475389eb491ec96386498aab2748e262d` |
| Frozen blind answer | `347354b9d8fec1f9b288386d57d9cc97161d5bc3d0790cec9d50993cefbdd727` |

The first block checks every input against its individual digest, both mission documents and their 17 bound references, including the coordinator. It permits only the added `archived_report` field on a post-archive live blind stage and verifies the archived hash, destination and bytes. Mathematical inputs and calculations use the frozen isolate. The absolute original scratch directory is `/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r278.p769_58c`. The live inflight, original rollout locations and optional blind archive are read solely for the requested provenance checks.

### Independently executable checks

Run each Python block separately from the frozen isolate using `/Users/lyuyuwei/Paley/.venv/bin/python -I -B -` with the block on standard input. Each block compares in memory.

**Frozen inputs, blind payload and archival comparison**

~~~python
from hashlib import sha256
from pathlib import Path
import json, re

scratch = Path("/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r278.p769_58c")
original = Path("/Users/lyuyuwei/Paley")
assert Path.cwd().resolve() == (scratch/"isolate").resolve()
def checked(ref, root=Path.cwd()):
    b = (root/ref["path"]).read_bytes()
    assert sha256(b).hexdigest() == ref["sha256"], ref["path"]
    return b
name = "coordination/round-278-inflight.json"
m = json.loads(checked(dict(path=name,sha256="3b8006e4fb165fcf212ccc162616a43da60721d7813088662cfffca3d78080b8")))
lane, = m["lanes"]
rev = m["independent_review"]
blind = rev["blind_stage"]
# The live record supplies receipt metadata. Research inputs come from the isolate.
live = json.loads((original/name).read_bytes())
assert live["lanes"] == [lane] and live["independent_review"]["codex_thread_id"] == rev["codex_thread_id"]
later = dict(live["independent_review"]["blind_stage"])
assert "archived_report" not in blind
if "archived_report" in later:
    archive = later.pop("archived_report")
    assert archive == dict(path="coordination/drafts/round-278-blind-assessment.md",
                           sha256=blind["frozen_prefix"]["sha256"])
    assert checked(archive,original) == checked(blind["frozen_prefix"])
assert later == blind
inputs = live["independent_review"]["math_inputs"]
canonical = json.dumps(inputs,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
assert sha256(canonical).hexdigest() == "413d6883eeb0b7ae8a922b378636956b9ca9313d0e602fa32fddbdc5eb26f206"
assert len(inputs) == len({v["path"] for v in inputs}) == 229
for ref in inputs:
    checked(ref)
def walk(x):
    if isinstance(x,dict):
        if {"path","sha256"} <= x.keys():
            checked(x)
        for v in x.values():
            walk(v)
    elif isinstance(x,list):
        for v in x:
            walk(v)
walk(m)
dispatch = json.loads(checked(dict(path=str(scratch/"dispatch.json"),
                           sha256="354d513c298ebdd1ea3ef5e5c20fe6c34205f17e452a89dc1464d5f215e72b25")))
assert dispatch["call"] == lane["call_id"]
for k,v in dispatch.items():
    if k != "call":
        assert v == (lane[k] if k in ("mission","brief") else m[k])
mission,brief = [checked(lane[k]).decode() for k in ("mission","brief")]
pairs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$",mission+"\n"+brief,re.M)
pairs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)",mission).groups())
assert len(pairs)==len(dict(pairs))==17
for path,digest in pairs:
    checked(dict(path=path,sha256=digest))
assert checked(lane["prompt"]).decode().endswith(mission+"\n"+brief)
baseline = Path("research/gpt-independent-audit-277.md").read_text().split(
    "\n### Physical class and the original ledger",1)[1].split("\n## Receipts, dependence and ranked next test",1)[0]
def cleaned(s):
    return "\n".join(line for line in s.splitlines() if not line.lower().startswith(
        ("author:","thread:","coordinator:","agent research assessment")))
assert checked(blind["prompt"]).decode().split("\n--- New study ---\n\n",1)[1] == (
    cleaned(checked(lane["report"]).decode())+"\n\n--- Mathematical baseline ---\n\n"+cleaned(baseline)+"\n")
print("229 frozen files, 17 mission references, dispatch, blind pair and archive rule verified")
~~~

**Actual launch and review turns**

~~~python
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import json

name = "coordination/round-278-inflight.json"
original = Path("/Users/lyuyuwei/Paley")
raw = Path(name).read_bytes()
assert sha256(raw).hexdigest() == "3b8006e4fb165fcf212ccc162616a43da60721d7813088662cfffca3d78080b8"
m = json.loads(raw)
lane, = m["lanes"]
rev = m["independent_review"]
blind = rev["blind_stage"]
resume = json.loads((original/name).read_bytes())["independent_review"]["math_stage"]
scratch = Path(m["scratch_local"])
assert scratch.is_absolute() and (scratch/"isolate").resolve() == Path.cwd().resolve()
sid,bid = lane["codex_thread_id"],rev["codex_thread_id"]
assert len({sid,bid,m["coordinator_chat"]})==3
def utc(s):
    return datetime.fromisoformat(s.replace("Z","+00:00")).timestamp()
def checked(ref):
    b = Path(ref["path"]).read_bytes()
    assert sha256(b).hexdigest() == ref["sha256"]
    return b
def lines(p):
    # An active file may end in one incomplete record.
    return [json.loads(x) for x in Path(p).read_bytes().split(b"\n")[:-1] if x]
before = json.loads(checked(m["shared_obligations_before"]))
assert before["call_ids"] == [lane["call_id"]]
assert before["coordinator_sha256"] == m["coordinator"]["sha256"]
assert utc(before["captured_at_utc"]) < lane["requested_utc_epoch"]
def cli(stage,ref,tid):
    path = Path(ref["events_local"])
    assert path == scratch/(stage+".events.jsonl")
    rows = lines(path)
    assert [r["thread_id"] for r in rows if r["type"]=="thread.started"] == [tid]
    if stage == "math":
        return
    assert (scratch/(stage+".exit")).read_text().strip()=="0"
    assert rows[-1]["type"]=="turn.completed"
    assert checked(ref["final_events" if stage=="study" else "events"]) == path.read_bytes()
    items = [r["item"] for r in rows if "item" in r]
    final = [i["text"] for i in items if i["type"]=="agent_message"][-1]
    if stage=="blind":
        assert all(i["type"] in {"reasoning","agent_message","error"} for i in items)
        assert (final.rstrip()+"\n").encode() == checked(ref["frozen_prefix"])
    else:
        for f in [lane["report"],*lane["output_artifacts"]]:
            assert f["sha256"] in final
            checked(f)
for stage,ref,tid in [("study",lane,sid),("blind",blind,bid),("math",resume,bid)]:
    cli(stage,ref,tid)
def turns(path,tid):
    assert Path(path).is_absolute()
    rows = lines(path)
    assert [r["payload"]["id"] for r in rows if r["type"]=="session_meta"] == [tid]
    starts = [i for i,r in enumerate(rows) if mark(r,"task_started")]
    return [rows[i:j] for i,j in zip(starts,starts[1:]+[len(rows)])]
def mark(r,t):
    return r["type"]=="event_msg" and r["payload"].get("type")==t
def verify(rows,ref,stage):
    start = rows[0]
    turn = start["payload"]["turn_id"]
    ctx = next(r["payload"] for r in rows if r["type"]=="turn_context" and r["payload"]["turn_id"]==turn)
    assert (ctx["model"],ctx["effort"]) == ("gpt-6.2-astra","high")
    assert ctx["sandbox_policy"]["type"] == ("read-only" if stage=="blind" else "workspace-write")
    assert Path(ctx["cwd"]).resolve() == (original if stage=="study" else Path.cwd()).resolve()
    assert ref["requested_utc_epoch"] < utc(start["timestamp"])
    assert Path(ref["prompt"]["path"]) == scratch/(stage+".prompt.md")
    prompt = checked(ref["prompt"]).decode().strip()
    if stage=="math":
        assert ref["prompt"]["sha256"] == "67c839d1d5b442ecd38b3b3acc0711957846ce47cce3def629ddc015c0e9e615"
    items = [r["payload"] for r in rows if r["type"]=="response_item"]
    assert prompt in [c["text"].strip() for v in items if v.get("role")=="user"
                      for c in v["content"] if c.get("type")=="input_text"]
    if stage!="math":
        end, = [r for r in rows if mark(r,"task_complete")]
        assert end["payload"]["turn_id"]==turn
        assert end["timestamp"]==ref.get("actual_completed_utc",ref.get("completed_utc"))
        assert start["timestamp"]==ref.get("actual_started_utc",ref.get("started_utc"))
    if stage=="blind":
        assert {v["type"] for v in items} <= {"message","reasoning","additional_tools"}
    return utc(start["timestamp"])
study, = turns(lane["rollout_local"],sid)
review = turns(blind["rollout_local"],bid)
ss = verify(study,lane,"study")
bs = verify(review[0],blind,"blind")
ms = verify(review[1],resume,"math")
assert ss == lane["started_utc_epoch"] < utc(lane["actual_completed_utc"]) < blind["requested_utc_epoch"] < bs
assert bs < utc(blind["completed_utc"]) < resume["requested_utc_epoch"] < ms
print(sid,bid,"three actual high-effort gpt-6.2-astra contexts; blind tool calls 0")
~~~

**Byte replay of all declared calculations**

~~~python
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import json, os, subprocess, sys

scratch = Path("/var/folders/6l/9qg2d8995s55q_4r1pfg83940000gn/T/paley-r278.p769_58c")
raw = (scratch / "coordinator-study-replays.json").read_bytes()
assert sha256(raw).hexdigest() == "2473e0eb212054dce02ba6b80f9389a172a7df2b1e96b0623abba14db744383e"
jobs = json.loads(raw)
assert len(jobs) == len({j["name"] for j in jobs}) == 17
assert sum("frozen_reference" in j for j in jobs) == 15
env = dict(os.environ, PYTHONPATH=str(Path("python").resolve()),
           OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
def replay(j):
    cmd, = j["commands"]
    if cmd[0] == ".venv/bin/python":
        cmd = [sys.executable, *cmd[1:]]
    else:
        assert cmd[0] == "pandoc"
    got = subprocess.check_output(cmd, env=env)
    dest = j["output"]
    assert Path(dest["path"]).parent == scratch
    for ref in [dest] + ([j["frozen_reference"]] if "frozen_reference" in j else []):
        assert got == Path(ref["path"]).read_bytes()
        assert sha256(got).hexdigest() == ref["sha256"]
    return j["name"]
with ThreadPoolExecutor(max_workers=3) as pool:
    print("Matched", *pool.map(replay, jobs))
~~~

**Independent physical reconstruction and outward sign checks**

~~~python
from hashlib import sha256
from pathlib import Path
import json, re
import numpy as np
from flint import arb, arb_mat

# Take only the physical-orbit and cap construction from the earlier independent
# cosine-matrix audit. Stop before its M loop and build both R278 masks here.
base = Path("research/gpt-independent-audit-276.md").read_bytes()
assert sha256(base).hexdigest() == "ced15d18f4f012a7fdbe827060e9dfec7b886a34b55761afc4c01b30d342adae"
source, = [s for s in re.findall(r"^~~~python\n(.*?)^~~~$", base.decode(), re.S|re.M)
           if "def orbit(bulk):" in s]
stop = "    for record in row['experiments']:"
assert source.count(stop) == 1
ns = {}
exec(source.split(stop)[0] + "    return locals()\n", ns)
Z, gt, same, enclosed, vec = (ns[k] for k in ("Z","gt","same","enclosed","vec"))
one = arb(1)
def archive(num):
    path, = Path("research").glob(f"paley-{num}-*-interval.jsonl")
    return {(r["p"],r["eta"]): r for r in map(json.loads,path.read_bytes().splitlines())}
seed, baseline, saved = map(archive,(276,277,278))
assert seed.keys() == baseline.keys() == saved.keys() and len(seed) == 7
def check(q, row, split=False):
    n,T,b,a,G,theta,r,g,v,H,V,Vsite,U2,B,F,diff,W,u0,omega = (
        q[k] for k in ("n","T","b","a","G","theta","r","hinge","v","H","V","Vsite",
                       "u2","B","F","diff","W","u0","omega"))
    reps,sites,mult,entry,K,dot,minus = (q[k] for k in ("reps","sites","mult","entry","K","dot","minus"))
    U = q["A"][b]-q["A"][a]
    vel = q["x"][1:]-q["x"][:-1]
    warm_gap = q["z"]-q["x"]
    for err in (U-minus(U)-q["plus"](vel[b]-vel[a])-q["mean"](U),
                minus(omega-U-vel[b]+warm_gap[b]-warm_gap[a+1])):
        for val in err:
            same(val,Z)
    beta = vec(Vsite[i]/v[i] if i in sites else Z for i in reps)
    ell = (2+G).log()
    hi,lo = ell**2/arb(T).sqrt().sqrt(),1/(T*ell**6)
    if split:
        hi = (min(r[i] for i in sites)+max(r[i] for i in sites if gt(beta[i],Z)))/2
        lo = lo.min(hi/2)
    deep = [i for i in sites if gt(r[i],hi)]
    assert row["sites"] == sum(mult[i] for i in sites)
    assert row["deep_sites"] == sum(mult[i] for i in deep)
    enclosed(sum((mult[i]*Vsite[i] for i in deep),Z),row["deep_V"])
    for val,label in [(lo,"lower"),(hi,"upper"),(V,"V")]:
        enclosed(val,row[label])
    def heights(i):
        if i in sites:
            return (Z,Z) if i in deep else (g[i]+theta+beta[i],r[i])
        amp = abs(U[i])
        return (U[i],amp) if gt(amp,lo) and not gt(amp,hi) else (Z,Z)
    vals,amps = map(vec,zip(*(heights(i) for i in reps)))
    def rep(j):
        return min(j%n,(-j)%n)
    phys = [rep(j) for j in range(n)]
    depth = {}
    for i in sites:
        R,power = theta,0
        while not gt(2*R,r[i]):
            R,power = 2*R,power+1
        depth.setdefault(power,[]).append(i)
    for rec in row["results"]:
        M = rec["M"]
        cap = 1-one/(2*arb(M).sqrt())
        h0 = one/(M**3*T)
        L = vec(F[j]/diff[j] if gt(abs(F[j]),h0) and not gt(W[j],G**3*abs(F[j])) else Z for j in reps)
        y,deleted = v*0,v*0
        cost = cred = remain = fav = debit = coeff = defect = tail = th = Z
        imbalance = common_h = common_e = Z
        edges = fully = 0
        KD = K(vals)
        for power,group in depth.items():
            R = theta*2**power
            hR = h0.max(M**2/(arb(T).sqrt()**3*R**2))
            mask = vec(Z if gt(abs(F[j]),hR) else L[j] for j in reps)
            kw = K(vec(v[i] if i in group else Z for i in reps))
            y += mask*kw
            deleted += (L-mask)*kw
            charge = theta+K((1-mask)*U2-B)
            for i in group:
                A = N = p = neg = cut = unmasked_cut = Z
                for j,t in enumerate(phys):
                    edge = -entry(i-j)*vals[t]
                    if gt(r[i]*amps[t],ell/T):
                        unmasked_cut += edge
                        cut += mask[t]*edge
                        edges += mult[i]
                    else:
                        a1,n1 = edge.max(Z),(-edge).max(Z)
                        A,N,p,neg = A+a1,N+n1,p+mask[t]*a1,neg+mask[t]*n1
                same(A-N+unmasked_cut,-KD[i])
                pa = p/A if gt(A,Z) else one
                pn = neg/N if gt(N,Z) else one
                assert charge[i] >= theta/4
                ratio = (charge[i]+beta[i])/(theta+beta[i])
                s = pa.min(pn)
                t = s.min(cap).min(ratio)
                assert t <= cap or abs(t-cap) < arb('1e-55')
                if pa < pn and pa < cap and pa < ratio:
                    fully += mult[i]
                w = mult[i]*v[i]
                phys_h = g[i]+theta+beta[i]
                e = A-N-phys_h
                tail += w*cut
                th += w*charge[i]
                coeff += w*t*v[i]
                cost += w*p
                cred += w*t*A
                remain += w*(p-t*A)
                fav += w*(neg-t*N)
                debit += w*(charge[i]+beta[i]-t*(theta+beta[i]))
                defect += w*t*e
                imbalance += w*(A*(pa-pn).max(Z)-N*(pn-pa).max(Z))
                common_h += w*(s-t)*phys_h
                common_e += w*(s-t)*e
        k = minus(y)
        for val in L*K(v)-y-deleted:
            same(val,Z)
        ret = dot(u0,y)
        J = -dot(vals,k)-V-th+ret
        residual = remain-fav-debit+ret
        lift = dot(vals,y-k)
        same(residual,imbalance+common_h+common_e-debit+ret)
        same(J,coeff*H+residual+defect+tail+lift)
        same((1-coeff)*J,residual+defect+tail+lift+coeff*(H-J))
        assert (fully,edges) == (rec["fully_paid_strict"],rec["edge_cuts"])
        for name,val in dict(J=J,H=H,c=coeff,residual=residual,lift=lift,
                retained_adverse=cost,matched_adverse=cred,remaining_favorable=fav,
                remaining_debit=debit,edge_tail=tail,row_defect=defect,sign_imbalance=imbalance,
                cap_cost=common_h,cap_error=common_e,mask_error_squared=dot(deleted,deleted)).items():
            enclosed(val,rec[name])
        if M==2 and not split:
            enclosed(J,baseline[(row["p"],row["eta"])]["ranked"])
        if "shift_low_sites" in rec:
            E = [j for j,t in enumerate(phys) if t not in sites and not gt(abs(U[t]),1/(T*ell**3))]
            assert len(E)==rec["shift_low_sites"]
            lam = 1/ell
            def Q(i,j):
                return ((i==j)-one/n-entry(i-j))/2
            sol = (arb_mat([[Q(i,j)+(i==j)*lam for j in E] for i in E])
                   .solve(arb_mat([[k[rep(i)]] for i in E])).entries()) if E else []
            shift = vec(k[i]-sum((Q(i,j)*u for j,u in zip(E,sol)),Z) for i in reps)
            for j,u in zip(E,sol):
                same(shift[rep(j)],lam*u)
            for val in K(shift)+shift:
                same(val,Z)
            same(dot(shift,shift)+sum((shift[rep(j)]**2 for j in E),Z)/lam,dot(y,shift))
            correction = -dot(omega,k-shift)
            projected = minus(omega)
            same(correction,-sum((projected[rep(j)]*u for j,u in zip(E,sol)),Z))
            warm = -dot(omega,k)-V-th+ret
            same(warm,-dot(omega,shift)+correction-V-th+ret)
            enclosed(correction,rec["shift_signed_correction"])
for key,row in saved.items():
    q = ns["check"](seed[key])
    check(q,row)
    if "finite_split_hinge" in row:
        check(q,row["finite_split_hinge"],True)
    print("Independent cosine orbit",key,flush=True)
~~~
