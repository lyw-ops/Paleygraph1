# Independent mathematical audit of R277

## Verdict

R277 proves a two-sided reduction of the exact R276 (11) on the assigned critical class. At fixed \(M\), its (8) differs from (11) by \(O_{\eta,M}(T^{1/4}/\log(2+G))\). The proof transports the signed exterior occupation to a band of the physical cold endpoint difference and an unweighted hinge correction. It also gives a separate, compensated estimate for selected exterior sites. Neither estimate supplies the missing sign. The critical first tail and the ordinary Lovász theta limit remain open. This is an agent assessment of the frozen study.

### Physical class and the original ledger

Fix \(\eta>0\) and both constants in \(\|x_b\|^2\asymp\sqrt T\) on genuine primes \(p\equiv1\bmod4\). Use counting norms, \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ d=b-a,\ I=[l,b)\cap\mathbb Z,\ m=d-1\). The actual symmetric convolution has multiplier \(\chi_p(1-g_*^{2k})\) for a primitive generator. Thus \(j=\mathbf1/\sqrt n,\ P=I_n-jj^*,\ K^2=P,\ Q_\pm=(P\pm K)/2\). Its spatial flatness is \(L_K=\sqrt n\|Ke_0\|_\infty=O(1)\).

Both trajectories start at zero, use the midpoint \((y+K\sqrt{y^2+4w})/2\) coordinatewise in the activation, and have unit marked weight. The cold bulk has weight zero, the warm bulk \(1/(nT)\). Write \(A_t=(\phi^0(x_t)-x_t)/2,\ C_t=(\phi^0(x_t)+x_t)/2,\ c_t=(\phi^w(z_t)+z_t)/2,\ \Omega=\sum_{t\in I}c_t\). Put \(\theta=\eta d/\sqrt n\). Use exactly \(g=[-x_b-|x_a|-\Omega-\theta]_+\) off the mark, \(g(0)=0,\ H=\|g\|,\ v=g/H\) if \(H>0\), zero otherwise. On \(S=\operatorname{supp}v\) assume honest \(x_t(i)\le0\) at every \(t\in I\). Donors elsewhere may switch. On \(S\), \(r_i=-x_b(i)>\theta,\ \Omega_i\le r_i,\ \langle r,v\rangle\le\|x_b\|\). Consequently
\[
 \theta\asymp_\eta T^{-1/2},\quad \|v\|_1\ll_\eta T^{3/4},\quad
 |S|\ll_\eta T^{3/2},\quad \|\Omega_S\|\ll T^{1/4},\quad
 \|\Omega_S\|_1\ll_\eta T .
\]
The mark belongs to \(O=S^c\). Restricted receivers keep their original normalization, however small \(H\) is.

Use \(u_0,u_1,u_2\) from \(A_b\) on \([0,t_0],(t_0,t_1],(t_1,\infty)\), soft mark included, \(t_0=(TG^2)^{-1}\), \(t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d))\). With \(E=(A_a-u_1)_+\), choose the least \(s\ge0\) with \(L_K\|(E-s)_+\|_1\le\eta d/4\). Then \(B=(E-s)_+,\ F=u_1-A_a+B,\ \Theta=\theta\mathbf1+Ku_2-KB\). At \(R=2^j\theta\), \(j\ge0\), use \(w_R=v\mathbf1_{\{R\le r<2R\}}\), \(h_0=M^{-3}/T,\ h_R=\max(h_0,M^2T^{-3/2}/R^2)\), \(J_R=\mathbf1_{\{h_0<|F|\le h_R\}}\). Write \(\bar U_J\) for the mean of \(C_t+c_t\) on \(J\). The occupation cut uses
\[
 W=a(\bar U_{[0,a)}+\bar U_{[b-a,b)}+\alpha\bar U_I),\qquad
 \alpha=\min(1,T^{1/4}/(1+\|\bar U_I\|)).
\]
Freeze \(\gamma=F/(u_1-A_a)\) with zero at a zero denominator. Its range is \([0,1]\), including \(s=0\). Set \(\Gamma_R=J_R\mathbf1_{\{W\le G^3|F|\}}\gamma,\ y=\sum_R\Gamma_R Kw_R,\ k=Q_-y\). All endpoint tests below are formed **after** these masks.

With the timed \(d_i\) specified below, \(P_i=\Omega_i(-k_i)_+\), \(V=\sum_i d_i\) and \(V_{\rm use}=\sum_i\min(P_i,d_i)\). Since \((P_i-d_i)_+=P_i-\min(P_i,d_i)\), R277 (1) reproduces R276 (11) term by term.
\[
 \mathcal W_M=\sum_i(P_i-d_i)_+-\langle\Omega,k_+\rangle
 -(V-V_{\rm use})-B_{\rm th}+\langle u_0,y\rangle
 =-\langle\Omega,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle .
\]
The threshold is \(B_{\rm th}=\langle\Theta,v\rangle-\langle u_2,y\rangle
=\sum_R\langle\theta\mathbf1-KB+K[(1-\Gamma_R)u_2],w_R\rangle\).
Flatness bounds the last field in absolute value by \(\theta/2\) and \(KB\) by \(\theta/4\), so \(B_{\rm th}\ge(\theta/4)\|v\|_1\). The shallow return has absolute size \(O_\eta(T^{1/4}/\sqrt G)\) by \(\|u_0\|\ll T^{1/4}/G,\ \|y\|\ll_\eta\sqrt G\). The final test keeps both signed quantities. Using a threshold lower bound gives only a sufficient upper test. The original absolute prefix was spent when matching the common cold height. [R276 audit](gpt-independent-audit-276.md)

### The full endpoint and the two pre-bound notes

Write \(\delta_t=x_{t+1}-x_t,\ e_t=z_t-x_t,\ \mu_t=j^*\phi^0(x_t)/2\). All states are centered. The step gives \(Q_+A_t=Q_+\delta_t,\ Q_-C_t=-Q_-\delta_t,\ j^*A_t=j^*C_t=\mu_t\). The warm step gives \(Q_-c_t=-Q_-(z_{t+1}-z_t)\). In particular
\[
 Q_-\Omega=-Q_-(z_b-z_l),\quad Q_-C_I^0=-Q_-(x_b-x_l),\quad
 Q_-(C_I^0-\Omega)=Q_-(e_b-e_l),\quad C_I^0=\sum_{I} C_t .
\]
The initial endpoint here is \(l\), even though the cold **factor difference** starts at \(a\). From \(x=C-A\), \(Q_-(A_{t+1}-A_t)=Q_-C_{t+1}\). The sum \(a\le t<b\) includes \(C_b\). For the full physical \(U=A_b-A_a\) this gives
\[
 U=Q_-C_I^0-Q_-\delta_b+Q_+(\delta_b-\delta_a)+(\mu_b-\mu_a)j,\qquad
 Q_-(\Omega-U)=Q_-(\delta_b-e_b+e_l).
\]
In particular the low endpoint contributes both \(-Q_+\delta_a\) and \(-\mu_a j\). Centering the states does not center their positive or negative factors. \(Q_-C_I^0=(C_I^0-KC_I^0-jj^*C_I^0)/2\) includes the root and the mean of the entire occupation. At zero start even the initial cold factor has \(\mu_0=1/\sqrt n\). R276's restricted middle-donor formula follows by subtracting \(u_0+u_2\) on both sides. For \(X=Q_-C_I^0-u_0-u_2\), its error is \(e=(\mu_b-\mu_a)j+Q_+(\delta_b-\delta_a)-Q_-\delta_b\). The R276 comparison to its occupation-cut score includes \(+\langle e_b-e_l,k\rangle+\langle e,y\rangle\).

R274 gives \(\|e_t\|^2\le2t/T\) through \(b\). R276's lag budget yields \(\|\delta_t\|\ll t^{-1/4}\): average lags \(h<\sqrt t\), use \(\sum_k\|\delta_{k+h}-\delta_k\|^2\le2h\) and the averaged displacement norm \(O(t^{-1/4})\), then speed monotonicity on \([t/2,t]\). With \(\mu_t^2=1-\langle x_t,\delta_t\rangle-\|\delta_t\|^2\), zero-start growth \(\|x_a\|\le\sqrt{2a}\) and critical terminal energy give \(\mu_a=O(T^{1/16}),\ \mu_b=O(1)\). Thus \(\|Q_-(\Omega-U)\|\ll1\), whereas the physically restricted comparison may use \(\|Q_-\Omega-U\|\ll1+T^{1/16}\). For the local pairing one needs the **absolute** norm \(\|Q_-\Omega\|\le\|z_b\|+\|z_l\|\ll T^{1/4}\). This follows from \(\|x_b\|\ll T^{1/4},\ \|x_l\|\le\sqrt{2l}\) and the same-start bound at both endpoints. It does not require a bound on the full unprojected warm occupation.

The first optional R276 note forms \(U\) before cutting. On \(S\), \(A_b=r,\ A_a=(-x_a)_+\), hence \(U-\Omega=g+\theta+(x_a)_+\) and \(U_-=0\). Also \((I+K)U=2Q_+(\delta_b-\delta_a)+(\mu_b-\mu_a)j\). The exact cold-displacement relation is \(x_a-x_b=U+C_a-C_b\). It explains why its optional displacement test needs a separate error estimate even for unmarked sites. These identities are valid on the present class. Its separate joint cap \(\widehat W=\operatorname{clip}_{[-h_\star,h_\star]}U\) can pay both peeled signs since \((z-h)_+\le z^2/(4h)\) for \(z\ge0\), with \(\Theta_\star=\theta\mathbf1+K(U-\widehat W)\ge\theta/2\) at its stated budget. Its receiver blocks use \(r-|x_a|\), and its donor masks use \(|\widehat W|\). Those are different comparisons. The second note's full identity is exactly the formula above for \(U\). On its own frozen masks the support bound \(O(M^6T^{5/2})\) gives restricted \(j\)-norm \(O(M^3T^{-1/4})\). The 1-Lipschitz joint clip and disjoint receiver blocks then give \(O_\eta(\sqrt G[T^{-1/8}+M^3T^{-3/16}])\) unscaled amplitude pairing error. R277 needs the full endpoint identity and the speed/mean bounds only. Its proof uses neither the separate displacement replacement by \(x_a-x_b\), the common-profile sufficient branch, nor the net-depth off-block deletion. [Endpoint difference](../coordination/drafts/round-276-signed-endpoint-difference.md) · [Endpoint transport](../coordination/drafts/round-276-signed-endpoint-transport.md)

### Exterior interpolation, absolute prices and signs

Let \(D\subset O\), \(s_D=|D|\), \(E_D\) the zero extension and \(C_D=E_D^*Q_-E_D\). Since \(2C_D-I_D=-E_D^*(K+jj^*)E_D\) is symmetric, its spectral norm is bounded by its maximum absolute row sum \(\epsilon_D=(L_K/\sqrt n+1/n)s_D\). For \(\epsilon_D\le1/2\), the least eigenvalue is at least \(1/4\). Set \(t=C_D^{-1}k_D,\ q=Q_-E_Dt,\ u=KE_Dt+n^{-1}(\sum_Dt_i)\mathbf1\). On the empty set use zero. Then \(2q=E_Dt-u,\ q_D=k_D,\ \|q\|^2=\langle k_D,C_D^{-1}k_D\rangle\le4\|k_D\|^2\). In particular the inverse norm costs four and the interpolation norm costs two. The constant in \(u\) has a plus sign. Exact exterior accounting gives
\[
 \mathcal E_D=-\langle\Omega_D,k_D\rangle+\tfrac12\langle\Omega_{O\setminus D},u_{O\setminus D}\rangle
 =-\langle Q_-\Omega,q\rangle+\langle\Omega_S,q_S\rangle,\qquad
 -\langle\Omega_O,k_O\rangle=\mathcal E_D-\langle\Omega_{O\setminus D},(k+u/2)_{O\setminus D}\rangle .
\]
Cauchy–Schwarz with the two absolute norms proved above gives \(|\mathcal E_D|\ll T^{1/4}\|k_D\|\), uniformly over the choice of \(D\). No bound on a sum of absolute adverse products follows.

For \(\mathcal A=\{|F|>h_0\}\), \(|\mathcal A|\le\|F\|^2/h_0^2\ll M^6T^{5/2}\). The supported \(y\) has \(\|y\|_\infty\le L_K\|v\|_1/\sqrt n\ll_\eta T^{-3/4}\). R275 (6) uses the genuine R237 complete fourth-moment estimate, in counting units
\(\|Kf\|_4\ll n^{-1/4}(\|f\|+p^{-1/8}\|f\|_1)\). Its two terms come from the fourth moment and the \(O(p^{-1/2})\) per-quadruple error before taking the fourth root. It applies to signed orbit-dependent rows without an independence hypothesis. For unit \(f\) supported on any \(D\), Hölder gives \(\|\mathbf1_{\mathcal A}Kf\|\ll M^{3/2}T^{5/8-3/4}(1+T^{-3/8}\sqrt{s_D})\). Duality and \(2k=y-Ky-jj^*y\) give
\[
 \|k_D\|\ll_\eta T^{-3/4}\sqrt{s_D}+
 \|y\|\big[\sqrt{s_D/n}+M^{3/2}(T^{-1/8}+\sqrt{s_D/T})\big].
\]
Here the \(jj^*\) term carries \(\sqrt{s_D/n}\). This estimate is valid on either side of the hinge. For \(s_D=O(T/G^2)\), the coarse \(\|y\|\ll_\eta\sqrt G\) already gives \(O_{\eta,M}(G^{-1/2})\) for large primes at fixed \(M\). Thus even the largest observed exterior adverse products admit an absolute \(O_{\eta,M}(T^{1/4}/\sqrt G)\) price **with** their signed redistribution. [Genuine moment and prefix clip](gpt-signed-middle-height-pairing-275.md)

For \(s_D\le\sqrt n/G^2\), \(\epsilon_D=O(G^{-2})\) and \(\|t-2k_D\|\ll G^{-2}\|k_D\|\). Self-adjointness gives \(\langle\Omega,q\rangle=\langle(Q_-\Omega)_D,t\rangle\). The full endpoint norm and \(\|U\|\ll T^{1/4}\) price its replacement by \(2\langle U_D,k_D\rangle\) at \(O((1+T^{1/16})\sqrt G+T^{1/4}G^{-3/2})\). On \(S\), \(q=-u/2\) and \(\|u\|_\infty\le(L_K/\sqrt n+1/n)\sqrt{s_D}\|t\|\ll T^{-3/4}/\sqrt G\). Multiplying by \(\|\Omega_S\|_1\ll_\eta T\) proves the two-sided
\[
 \mathcal E_D=-2\langle U_D,k_D\rangle+O_\eta(T^{1/4}/\sqrt G).
\]
An arbitrary subgroup of \(O(T/G^2)\) sites costs \(O_{\eta,M}(T^{1/4}/\sqrt G)\) here. Filling the larger allowance with \(U_i\operatorname{sgn}(k_i)\ge-T^{-1/2}\) gives an **upper** price of the same size since \(T^{-1/2}\sqrt{s_D}\|k\|\ll T^{1/4}/\sqrt G\). Sites violating that selection rule retain their signed endpoint price.

### Nesting and both endpoint tails

Order the nonempty receiver depths by increasing \(R\). At a fixed donor the lower cut, occupation cut and multiplier \(\gamma\) are common. The upper height \(h_R\) decreases to its floor, where the strict lower inequality makes the mask empty. Thus each donor takes a prefix of the ordered fields \(Kw_R\), times one common scalar in \([0,1]\). There are \(N=O_\eta(G)\) depths since \(\theta\asymp_\eta T^{-1/2}\) and \(r\le\|x_b\|\ll T^{1/4}\). Pad to a power of two. A prefix uses at most one dyadic interval per level. At one level the squared norm of the pointwise maximum of \(|K\sum_{R\in D'}w_R|\) is at most the sum of their squared norms, bounded by \(\sum_{D'}\|\sum_{R\in D'}w_R\|^2\le1\) by contraction and disjoint physical supports. The triangle inequality over \(1+\lceil\log_2 N\rceil\) levels proves \(\|k\|\le\|y\|\ll_\eta\ell=\log(2+G)\). The empty receiver gives zero directly. No positivity or orthogonality of the transformed fields is required.

Before cutting endpoints the exterior identity is
\[
 -\langle\Omega_O,k_O\rangle=-\langle\mathbf1_O U,k\rangle
 -\langle g+\theta\mathbf1_S,k\rangle
 -\langle\mathbf1_S(x_a)_+,k\rangle-\langle\delta_b-e_b+e_l,k\rangle .
\]
Here \(x_l\le0\) on \(S\) pays \(\|\mathbf1_S(x_a)_+\|\le\|\delta_a\|\). The last two pairings cost \(O_\eta(\ell)\) together. The threshold correction tests **every** site in \(S\) against \(k_i\), including sites where \(v_i\) is arbitrarily small. It does not have a factor \(v_i\). If a constant \(c\) is subtracted from \(\Omega\) on \(O\), the negative exterior pairing requires \(+c\sum_S k_i\) since \(\sum k_i=0\). The negative hinge pairing requires \(-c\sum_S k_i\) when centered there. Centering a hinge test against \(k+v\) costs the additional \(-c\sum_S v_i\).

Put \(B_0=\ell^2,\ h=1/(TB_0^3),\ h^+=B_0T^{-1/4}\) and \(U_{\rm mid}=\mathbf1_{O\cap\{h<|U|\le h^+\}}U\). Both endpoint prices hold absolutely on arbitrary subsets of their respective tails.

* For \(|U|\le h\), \(\min(|U|,h)\le\min(A_a,h)+\min(A_b,h)\). The terminal norm is \(O((h\sqrt n)^{1/2})=O(T^{1/4}B_0^{-3/2})\). At the prefix take \(q_0=\lfloor a/B_0^2\rfloor\asymp a/B_0^2\ge1\) eventually in R275 (5). Both \(\sqrt{2q_0}\) and \((h\sqrt n)^{1/2}(a/q_0)^{1/4}\) are \(O(T^{1/4}/B_0)\). The pairing costs \(O_\eta(T^{1/4}\ell/B_0)=O_\eta(T^{1/4}/\ell)\).
* For \(|U|>h^+\), \(\|U\|^2\ll T^{1/2}\) gives \(s_D\ll T/B_0^2\). In (4) the three contributions are \(O_\eta(T^{-1/4}/B_0)\), \(O_\eta(\ell/(TB_0))\), and \(O_{\eta,M}(\ell[T^{-1/8}+1/B_0])\). Here \(\|k_D\|\ll_{\eta,M}1/\ell\) eventually, giving \(O_{\eta,M}(T^{1/4}/\ell)\).

These estimates give (6) with both minus signs and error \(O_{\eta,M}(T^{1/4}/\ell)\). Alternatively \(B_0=G\) and the coarse \(\sqrt G\) mask norm give \(O_{\eta,M}(T^{1/4}/\sqrt G)\) on a wider retained band. The two choices furnish separate comparisons.

### What the timed debit pays

Put \(L'=\lfloor\sqrt T/G\rfloor,\ J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). On \(S\) let \(\beta_i\) sum \((z_t(i))_+\) at exactly \(t\in I,\ t<b-L'\), with \(|x_t(i)|<G^2r_i/\sqrt T\) and \(J^{-1}\sum_{h'=0}^{J-1}|x_{t+h'}(i)|<r_i/G\). Both inequalities are strict. Extend by zero. Then \(d_i=v_i\beta_i\) and \(V=\langle\beta,v\rangle\). For any accumulated discarded occupation \(f\) on \(S\), \(0\le f_i\le\Omega_i\le r_i\), so \(\|f\|^2\le\sum r_i f_i\). This is the absolute **unweighted** bound needed for a pairing with \(k\). The scalar R274 estimate against \(v\) alone would not imply it.

* The suffix comparison with \(x_b\), including the comparator velocity term, gives squared norm \(O((1+L'T^{-1/4})^2+L'/T)\).
* On the preceding times R274 (2) gives \(\sum_{t,i\in S}|x_t(i)|c_t(i)=O(1)\) with the time sum over \(I\). The failed instantaneous cutoff therefore costs \(O(\sqrt T/G^2)\) in squared norm.
* For lag \(0\le h'<J\), the two-start comparison begins with \(\|x_{h'}\|^2\le2h'\). Its weighted sum is at most \(h'+4\), since \(J\le L'\) eventually and all tested future times are in \(I\). Averaging gives squared norm \(O(G(J+1))\) on the failed future cutoff. The square root is \(O(T^{1/4}/G)\) eventually.
* At selected times the site is off the mark. Exactly \(c_t-(z_t)_+=(\sqrt{z_t^2+4/(nT)}-|z_t|)/2\in[0,1/\sqrt{nT}]\), including \(z_t=0\). There are at most \(m\) terms at each physical site. Their accumulated norm is at most \(m\sqrt{|S|}/\sqrt{nT}\ll_\eta T^{1+3/4-2}=T^{-1/4}\). This uses the unweighted cardinality bound, without dividing an error by a possibly small \(v_i\).

Taking disjoint discards in that order gives \(0\le\mathbf1_S\Omega-\beta\) and norm \(O_\eta(1+T^{1/4}/G)\), as in (7). For \(S_0=S\cap\{r_i\le h^+\}\), replacement on \(S_0\) costs \(O_\eta(\ell(1+T^{1/4}/G))=o(T^{1/4}/\ell)\). On \(S\setminus S_0\), \(s_D\ll T/B_0^2\) by the terminal energy, and \(0\le g_i+\theta+\Omega_i=r_i-|x_a(i)|\le r_i\). Thus the *whole* deep-hinge pairing costs \(O_{\eta,M}(T^{1/4}/\ell)\). The charge \(V\) still includes this region. In a net occupation test \(-\langle\Omega,k+v\rangle\) one must restore \(+\langle\Omega,v\rangle-V\) once. The local interpolation has supplied no credit to this global deduction. [R274 weighted comparisons](gpt-signed-real-mark-warm-ledger-274.md)

### Transfer through the entire physical hinge

At fixed \(M\), R275–276 give \(\limsup_p T^{-1/4}|H-\mathcal W_M|\ll_\eta M^{-1}\). The corresponding normalized difference from \(D(M,M^{-3}/T)\) or \(D_{\rm tr}(M,G^3)\) tends to zero at fixed \(M\). The surviving \(M^{-1}\) price through \(H\) matters. No growing-\(M\) uniformity is used.

In R273 take the actual terminal minus bulk \(N\), ties included, mark excluded, \(A=P_N|_{\operatorname{ran}Q_+}\), \(q_N=P_NQ_+e_0\), \(R_\lambda=(AA^*+\lambda I_N)^{-1}\), and \(D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle\). Testing the terminal equation at \(\lambda=G^2/T\) gives
\[
 H=\langle\lambda P_N A_b-A_b(0)q_N,R_\lambda v_N\rangle-D_v
       +\langle Q_+\delta_b,A^*R_\lambda v_N\rangle .
\]
The last term costs \(\|\delta_b\|/(2\sqrt\lambda)=O(T^{1/4}/G)\). The augmented input is \((v_N,0)\). The ordinary zero atom survives, the marked row annihilates that atom, and its soft coefficient has the displayed minus sign. Both rows use the same shift. The paid cuts retain ordinary \([0,G^3/T)\) and marked \((G/T,G^2/\sqrt T)\). The alternative mark-only branch at \(1/T\) would require its own \(b_{1/T}\to0\). The present comparison imposes no extra mass premise. [R273 real shift](gpt-augmented-negative-receiver-273.md)

For R272 use \(S_b=PM_bP,\ C=KS_b,\ A'=(I+C)/2\) on \(j^\perp\), with minus on bulk ties and \(M_b(0)=x_b(0)/\phi^0(x_b)(0)\). Let \(D_2=(I-C)^2,\ S_i=D_2D_2^*,\ S_o=D_2^*D_2,\ P_r=\mathbf1_{[0,r^2]}(S_o)\). Use the original smooth weights \(L_t=t^2(\Lambda^2+t^2I)^{-1}\) for \(\Lambda=(K-S_b)(K+jj^*)(K-S_b)\). Keep \(r=G/T,\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2}\) and outgoing \(\rho_0=T^{-3}G^{-4}\). Set \(w=Pv,\ w'=(I-L_\rho)w,\ t_r=(I-P_r)w',\ v_o=L_\tau w'\). Cut the smoothed \(KL_\tau K\delta_{3T}\) into \(x_L\) through singular radius \(\sigma=T^{-3/4}\sqrt G\) and \(x_H\) on the original exceptional range of \(S_i^{-2}\mathbf1_{(\sigma^2,\infty)}(S_i)[S_i^2-D_2^2(D_2^*)^2]\). The central polynomial \(B_c\) keeps the weights \(2^{-T}\binom Tk C^k\) at \(0\le k\le T,\ |k-T/2|\le\sqrt{T\log T}\).

Writing \(Y=\delta_b-(A')^T\delta_{3T}\) with a time power, \(Y_s=-m\langle Y,w'\rangle,\ Y_r=-m\langle Y,t_r\rangle,\ Z=D_v+\langle x_l,v\rangle\), the original bracket at this \(r\) is
\[
 -m\langle B_c(x_L+x_H),P_rv_o\rangle+\mathcal S_{270}
 +Y_s-Y_r-Z-E_v+E_r+\langle x_l,t_r\rangle
 = H+O(T^{1/4}G^{-1/4}+T^{-5/4}).
\]
The drift \(x_b-x_l-m\delta_b\) tests \(v,t_r\) in \(E_v,E_r\), hence \(w-t_r\) in the difference. Activity tests \(w'-t_r\). The plus prefix restores the \(t_r\) part. Keep \(m\|Y\|=o(T^{1/4})\) or the matching smooth scalar activity payment on its own stream against \(w'\). For every unpaid bulk or marked increment retain \((A')^{b-1-t}\) at \(3T\le t<b\), including exponent zero. The first-rectangle implication requires the actual signed adjoint prefix and all matching adjoint payments, with vanishing honest affine defect and \(O(1+G^2)\) static Abel cost. The optional R273 annular representation retains the deep-low input through \(T^{-3/4}G^{1/3}\), both signed boundary-column pairs and the plus boundary term, with \(S_o^{-1}K(x_L-x_d+x_H)\) on the strict high range before further projection. [R272 signed bracket](gpt-signed-annulus-defect-pairing-272.md)

The scored mean \(\mathcal S_{270}\) retains \(m\mu_b\langle PM_bj,L_\rho w\rangle\) in its inherited representation. In its normalized Gram coordinates keep \(A_E=B_{EE}+iI,\ W_E=B_{ED'}\) and
\[
 D_{\rm eff}=B_{D'D'}+iI-W_E^{\mathsf T}A_E^{-1}W_E,\qquad
 D_{\rm eff}^{-1}=H_D^{-1/2}(K_D+iI)^{-1}H_D^{-1/2},
\]
where \(H_D=\Im D_{\rm eff}\) and \(K_D=H_D^{-1/2}(\Re D_{\rm eff})H_D^{-1/2}\). Both legs use \(H_D^{-1/2}W_E^{\mathsf T}A_E^{-1}\). The real left Gram projection on \((0,T^{-1/2})\) precedes \(D_g,J_g\) and the couplings. The right leg keeps \(J_gD_gU_{\rm Gram}^{\mathsf T}v\) at the inherited \(D_g\) cut \((0,T^{3/2}G^2]\). Preserve bilinear transposes, both linear marked terms and the marked quadratic. With \(b_*=T^{3/4}G\) the real weight \(1/(1+\kappa^2)\) includes the unit zero atom through \(|\kappa|\le\sqrt{b_*}\), and the signed phase weight is \(-\kappa/(1+\kappa^2)\) on \(1/b_*<|\kappa|\le b_*\). The diagonal \(-\Im(x_E^{\mathsf T}A_E^{-1}v_E)\), recentering \((1-j^*M_bj)\langle j,v\rangle\), and baseline \(+\rho\Im(h'^{\mathsf T}R_0v)\) each enter once in the inherited coefficient formula. The centered-complex alternative at \(\rho/4\) requires \(sTG\to\infty\). The new real \(C_D^{-1}\) acts solely on the exterior warm test. All these transfers pass through the complete \(H\). In particular \(-Z\) already includes the prefix, occupation and threshold. [R276 transfer specification](gpt-independent-audit-276.md)

## Receipts, dependence and ranked next test

**Rank 1 — decide the signed comparison in R277 (8).** For the original class and actual masks above, define
\[
 \mathcal J_M=-\langle U_{\rm mid},k\rangle
 -\langle\mathbf1_{S_0}(g+\theta\mathbf1_S+\beta),k\rangle
 -V-B_{\rm th}+\langle u_0,y\rangle .
\]
The exact discrepancy consists of the omitted signed exterior changes, minus the prefix and projected endpoint errors above, minus the deep-hinge test of \(g+\theta+\Omega\), and minus the shallow test of \(\Omega-\beta\). Their absolute prices give \(|\mathcal W_M-\mathcal J_M|\ll_{\eta,M}T^{1/4}/\ell\). Positive part is 1-Lipschitz, so the **inner** normalized positive-part limsups agree for every fixed \(M\ge1\). Decide
\[
 \limsup_{M\to\infty}\ \limsup_{\substack{p\to\infty\\p\ {\rm qualifying}}}
 T^{-1/4}[\mathcal J_M]_+=0 .
\]
A uniform upper payment of the intermediate exterior and shallow hinge signed excess against the original debits settles this first tail. A refutation needs positive normalized excess persisting in that iterated limit on genuine qualifying primes, with the same fixed \(\eta\), energy constants and transfer premises. A diagonal choice \(M=M(p)\) by itself does not test that order.

**Finite evidence.** All 16 frozen replay outputs matched byte for byte in the isolate. They comprise R265–273, both R274 modes, R275–277 interval runs, the bound centered-atom script, and the final study's Pandoc parse. Fourteen numerical outputs also matched their saved research JSONL archives. The 1024-bit R277 Arb/Acb checker shares orbit and arithmetic helpers with earlier rounds. An independent 768-bit check below reuses the **R276 auditor's** real cosine matrix and affine cap solve, imports no investigator checker, and reconstructs the new signed pairings in the full physical coordinates, including nonsymmetric interpolation sets. All seven rows overlapped the saved outward enclosures, with independent scalar radii below \(10^{-55}\) for the compared fields. The exact-gap residual checks require containment of zero and absolute magnitude below \(10^{-55}\).

| \(p\) | \(\eta\) | Exterior net | R276 (11) | R277 (8) |
|---:|---:|---:|---:|---:|
| 13 | 3/1000 | −0.009378 | 0.034354 | 0.023111 |
| 53 | 119/1000 | 0.218942 | 0.034862 | 0.143934 |
| 97 | 1/200 | 0.022035 | 0.105482 | 0.185610 |
| 181 | 119/1000 | 0.148904 | −0.090722 | −0.001624 |
| 389 | 1/200 | 0.172353 | 0.284754 | 0.225953 |
| 2069 | 1/200 | 0.133774 | 0.215714 | 0.205154 |
| 53 | 1 | 0 | 0 | 0 |

At \(2069\), \(D=\{0,2\}\) gives source \(+0.529812\) and compensation \(-0.529442\), while \(V_{\rm use}=V\simeq4.37964\,10^{-5}\). At \(97\) the two terms have signs reversed, \(-0.487773,+0.487359\). At \(389,2069\) there are two receiver depths. The analytic upper cut leaves the deep hinge empty in all seven rows. The separate \(389\) stress cuts give 10 and 18 deep sites out of 18 and reproduce the actual omitted terms. These are finite algebraic checks at \(M=2,L=G^3\). Earlier binary64 controls are diagnostics. Abstract positive-contraction/atom obstructions in the inherited alternatives limit deductions between spectral tests. None provides the required prime subsequence or verifies asymptotic activity. [Frozen R277 interval controls](paley-277-signed-warm-transport-interval.jsonl)

**Provenance and timing.** The frozen inflight SHA-256 is `6cac02bbf9e04ae7d09f1f077c2807d05e65e69707297b656c1ac24eddf706c6`. The 211-entry input list, including this particular manifest version, is bound in the separately evolving review metadata. Its canonical JSON digest is `34dfb4195b4257b95b59a3856d453f891ce6904e8668698d5b8c9b5d48dc8c86`. The checks below verify every listed file, all manifest path/digest pairs, the two mission documents and their 16 named inputs. The final study SHA-256 is `cff21e3736eb7c3a6bf6d318f9233c3e5b388bda729d2e0a0d5dbe925c10a86f`, checker `25ab58c9374f96696a14806d7205bb413306d36b1094a9f95912064e1ffa9a89` and interval archive `db60983da41e0ede269c7ed7c76d6c662e4507789a71b8849236dea169196e6a`. The frozen blind assessment SHA-256 is `1a65f4e2149fe63274765913ced1894b2bfd29fd6d4b27b1cf202b43f1e63ab9`. [Frozen manifest](../coordination/round-277-inflight.json) · [Frozen assessment](../coordination/drafts/round-277-blind-assessment.md)

The before snapshot at 17:42:52.960252 UTC on 2026-11-29 names a single call. Its prose assigns cand:delayed-window-negative-tail, its structured per-call ID list is empty, and the dependency assessment records no active sibling. Both R276 endpoint notes were bound before this R277 call. They supply overlapping endpoint identities for the same obligation. Timing and overlap of other unassessed alternatives remain unknown. Actual dispatch evidence comes from matching the original absolute scratch CLI receipts to the original rollout task events, user prompts and per-turn contexts. [Before snapshot](../coordination/shared-obligations/round-277-before.json) · [Dependency assessment](../coordination/drafts/round-277-dependency-assessment.json)

| Stage on 2026-11-29 UTC | Actual thread | Rollout start | Rollout completion |
|---|---|---|---|
| Sole study | 01a22868-88d6-7d13-832b-9dc92c89db27 | 17:44:30.490 | 17:57:59.518 |
| Read-only blind review | 01a22875-4cb4-7be3-b1db-0e693ac7759b | 17:58:27.142 | 17:59:23.387 |
| Detailed resume | 01a22875-4cb4-7be3-b1db-0e693ac7759b | 18:00:11.769 | This report was written during that turn. |

All three actual turn contexts report gpt-6.2-astra with high effort. The study and blind stage each ended with CLI exit zero. The read-only blind turn had zero tool-call items in its bounded rollout and a matching CLI final. Tool availability and CLI configuration notices are distinguishable from execution. The original blind prompt contains the supplied study and mathematical R276 baseline. The detailed resume used the same reviewer thread and actual model/effort, with workspace-write access. The receipt check permits precisely one archival addition to the live blind-stage object and verifies its bytes against the frozen blind result. This report records independent agent review, without changing round acceptance.

### Executable checks

Run each Python block independently from the frozen isolate with the interpreter at `/Users/lyuyuwei/Paley/.venv/bin/python` and the options `-I -B -`. The receipt blocks read the original absolute scratch and rollout locations specified by the frozen manifest. The replay blocks compare in memory.

**Frozen bytes and allowable archive metadata**

~~~python
from pathlib import Path
import hashlib, json, re

def digest(b):
    return hashlib.sha256(b).hexdigest()
def content(ref,root=Path.cwd()):
    data = (root/ref["path"]).read_bytes()
    assert digest(data) == ref["sha256"], ref["path"]
    return data
def read(path):
    return json.loads(Path(path).read_bytes())
name = "coordination/round-277-inflight.json"
manifest = content(dict(path=name,sha256="6cac02bbf9e04ae7d09f1f077c2807d05e65e69707297b656c1ac24eddf706c6"))
m = json.loads(manifest)
original = Path("/Users/lyuyuwei/Paley")
live = read(original/name)
rev = m["independent_review"]
live_rev = live["independent_review"]
blind = rev["blind_stage"]
later = dict(live_rev["blind_stage"])
assert "archived_report" not in blind
if "archived_report" in later:
    archive = later.pop("archived_report")
    assert archive["path"] == "coordination/drafts/round-277-blind-assessment.md"
    assert content(archive,original) == content(blind["frozen_prefix"])
assert later == blind
assert live["lanes"] == m["lanes"] and live_rev["codex_thread_id"] == rev["codex_thread_id"]
inputs = live_rev["math_inputs"]
assert len({r["path"] for r in inputs}) == len(inputs) == 211
assert digest(json.dumps(inputs,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()) == "34dfb4195b4257b95b59a3856d453f891ce6904e8668698d5b8c9b5d48dc8c86"
for ref in inputs:
    content(ref)
def walk(node):
    if isinstance(node,dict):
        if "path" in node and "sha256" in node:
            content(node)
        for v in node.values():
            walk(v)
    elif isinstance(node,list):
        for v in node:
            walk(v)
walk(m)
lane, = m["lanes"]
mission,brief = [content(lane[k]).decode() for k in ("mission","brief")]
pairs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$",mission+"\n"+brief,re.M)
pairs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)",mission).groups())
assert len(pairs)==len(dict(pairs))==16
for path,sha in pairs:
    content(dict(path=path,sha256=sha))
assert content(lane["prompt"]).decode().endswith(mission+"\n"+brief)
baseline = Path("research/gpt-independent-audit-276.md").read_text().split("\n### The physical comparison",1)[1].split("\n## Receipts, dependence and ranked next test",1)[0]
def cleaned(s):
    return "\n".join(x for x in s.splitlines() if not x.lower().startswith(
        ("author:","thread:","coordinator:","agent research assessment")))
blind_input = content(blind["prompt"]).decode()
assert blind_input.split("\n--- New study ---\n\n",1)[1] == (
    cleaned(content(lane["report"]).decode())+"\n\n--- Mathematical baseline ---\n\n"+cleaned(baseline)+"\n")
print("211 frozen files; mission, brief, 16 bound inputs; blind text and metadata verified")
~~~

**Actual study, blind and resumed turns**

~~~python
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import json

def data(ref):
    b = Path(ref["path"]).read_bytes()
    assert sha256(b).hexdigest() == ref["sha256"]
    return b
def lines(path):
    # Ignore only an incomplete trailing write to an active JSONL.
    b = Path(path).read_bytes()
    return [json.loads(x) for x in b.split(b"\n")[:-1] if x]
def utc(s):
    return datetime.fromisoformat(s.replace("Z","+00:00")).timestamp()
manifest = "coordination/round-277-inflight.json"
m = json.loads(Path(manifest).read_bytes())
lane, = m["lanes"]
review = m["independent_review"]
blind = review["blind_stage"]
scratch = Path(m["scratch_local"])
assert scratch.is_absolute() and (scratch/"isolate").resolve() == Path.cwd().resolve()
live = json.loads((Path("/Users/lyuyuwei/Paley")/manifest).read_bytes())
resume = live["independent_review"]["math_stage"]
sid,bid = lane["codex_thread_id"],review["codex_thread_id"]
assert len({sid,bid,m["coordinator_chat"]}) == 3
before = json.loads(data(m["shared_obligations_before"]))
assert before["call_ids"] == [lane["call_id"]] and before["coordinator_sha256"] == m["coordinator"]["sha256"]
assert utc(before["captured_at_utc"]) < lane["requested_utc_epoch"]
assert lane["exit_code"] == 0 and lane["status"] == "frozen"
def cli(stage,ref,tid,done):
    path = Path(ref["events_local"])
    assert path == scratch/(stage+".events.jsonl") and path.is_absolute()
    ev = lines(path)
    assert [e["thread_id"] for e in ev if e["type"]=="thread.started"] == [tid]
    if done:
        assert (scratch/(stage+".exit")).read_text().strip()=="0" and ev[-1]["type"]=="turn.completed"
    assert Path(ref["prompt"]["path"]) == scratch/(stage+".prompt.md")
    return [e["item"] for e in ev if e["type"]=="item.completed"]
study_items = cli("study",lane,sid,True)
blind_items = cli("blind",blind,bid,True)
cli("math",resume,bid,False)
def last(items):
    return [x["text"] for x in items if x["type"]=="agent_message"][-1]
assert all(x["sha256"] in last(study_items) for x in [lane["report"],*lane["output_artifacts"]])
assert all(x["type"] in {"agent_message","reasoning","error"} for x in blind_items)
assert (last(blind_items).rstrip()+"\n").encode() == data(blind["frozen_prefix"])
def marked(r,t):
    return r["type"]=="event_msg" and r["payload"].get("type")==t
def load_run(ref,tid):
    p = Path(ref["rollout_local"])
    assert p.is_absolute()
    rows = lines(p)
    assert [r["payload"]["id"] for r in rows if r["type"]=="session_meta"] == [tid]
    return rows
def span(rows,start,end,ref,stage,expected_cwd):
    seq = rows[start:end]
    initial = seq[0]
    assert marked(initial,"task_started")
    turn = initial["payload"]["turn_id"]
    ctx, = [r["payload"] for r in seq if r["type"]=="turn_context" and r["payload"]["turn_id"]==turn][:1]
    assert (ctx["model"],ctx["effort"]) == ("gpt-6.2-astra","high")
    assert ctx["sandbox_policy"]["type"] == ("read-only" if stage=="blind" else "workspace-write")
    assert Path(ctx["cwd"]).resolve()==expected_cwd.resolve()
    actual = initial["timestamp"]
    assert ref["requested_utc_epoch"] < utc(actual)
    prompt = data(ref["prompt"]).decode().strip()
    texts = [part["text"].strip() for r in seq if r["type"]=="response_item"
             and r["payload"].get("role")=="user" for part in r["payload"]["content"]
             if part.get("type")=="input_text"]
    assert prompt in texts
    if stage != "math":
        assert seq[-1]["payload"]["turn_id"]==turn and marked(seq[-1],"task_complete")
        assert actual==ref.get("actual_started_utc",ref.get("started_utc"))
        assert seq[-1]["timestamp"]==ref.get("actual_completed_utc",ref.get("completed_utc"))
    if stage=="blind":
        assert {r["payload"]["type"] for r in seq if r["type"]=="response_item"} <= {
            "message","reasoning","additional_tools"}
    return actual
def bounds(rows,tag):
    return [i for i,r in enumerate(rows) if marked(r,tag)]
s = load_run(lane,sid)
i, = bounds(s,"task_started")
j, = bounds(s,"task_complete")
ss = span(s,i,j+1,lane,"study",Path("/Users/lyuyuwei/Paley"))
assert utc(ss) == lane["started_utc_epoch"]
b = load_run(blind,bid)
i,k = bounds(b,"task_started")[:2]
j = bounds(b,"task_complete")[0]
assert i<j<k
bs = span(b,i,j+1,blind,"blind",Path.cwd())
# Bind precisely the resumed turn, including its actual model and user request.
stop = next((h for h in range(k+1,len(b)) if marked(b[h],"task_complete")),len(b))
ms = span(b,k,stop,resume,"math",Path.cwd())
assert utc(lane["actual_completed_utc"]) < blind["requested_utc_epoch"] < utc(bs)
assert utc(blind["completed_utc"]) < resume["requested_utc_epoch"] < utc(ms)
assert data(lane["final_events"]) == Path(lane["events_local"]).read_bytes()
assert data(blind["events"]) == Path(blind["events_local"]).read_bytes()
print(ss,sid,bs,bid,ms,"gpt-6.2-astra high; blind calls 0")
~~~

**Byte-for-byte replay of the 16 frozen outputs**

~~~python
import hashlib, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

m = json.loads(Path("coordination/round-277-inflight.json").read_bytes())
scratch = Path(m["scratch_local"])
recipe = (scratch / "coordinator-study-replays.json").read_bytes()
assert hashlib.sha256(recipe).hexdigest() == "ed78c62fe555ccb0e916b88febcc151a808a3ef88a73d74459761e65090e5f82"
jobs = json.loads(recipe)
env = dict(os.environ, PYTHONPATH=str(Path("python").resolve()),
           OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1",
           PYTHONDONTWRITEBYTECODE="1")
def replay(job):
    cmd, = job["commands"]
    if cmd[0] == ".venv/bin/python":
        assert cmd[1] == "-B" and Path(cmd[2]).is_file()
        cmd = [sys.executable, *cmd[1:]]
    else:
        assert cmd == ["pandoc", "-f", "markdown+tex_math_dollars+tex_math_single_backslash",
                       "-t", "json", m["lanes"][0]["output"]]
    data = subprocess.check_output(cmd, env=env)
    frozen = job["output"]
    assert data == Path(frozen["path"]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == frozen["sha256"]
    if "frozen_reference" in job:
        f = job["frozen_reference"]
        assert data == Path(f["path"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == f["sha256"]
    print(job["name"], hashlib.sha256(data).hexdigest(), flush=True)

assert len(jobs) == 16 and len({j["name"] for j in jobs}) == 16
with ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(replay, jobs))
~~~

**Independent outward check of the physical endpoints, nonsymmetric interpolation and ranked scalar**

~~~python
from hashlib import sha256
from pathlib import Path
import json, re
import numpy as np
from flint import arb, arb_mat

# Reuse the frozen independent R276 cosine-matrix construction through (11).
# Its last experiment is M=2. Expose its physical even-coordinate rows in memory.
base = Path("research/gpt-independent-audit-276.md").read_bytes()
assert sha256(base).hexdigest() == "ced15d18f4f012a7fdbe827060e9dfec7b886a34b55761afc4c01b30d342adae"
src, = [s for s in re.findall(r"^~~~python\n(.*?)^~~~$", base.decode(), re.M|re.S)
        if "def orbit(bulk):" in s]
stop = "\n    if p in (53,97,181) and sites:"
assert src.count(stop) == 1
src = src.split(stop)[0] + """
    assert M == 2 and record['L'] == 'log_cubed'
    return (n,a,b,G,theta,entry,minus,plus,x,z,A,c,omega,r,hinge,sites,v,
            k,Vsite,V,returned,dot(u0,y),exact)
"""
ns = {}
exec(compile(src, "frozen-R276-cosine-check", "exec"), ns)
Z, same, enclosed = (ns[s] for s in ("Z","same","enclosed"))
def rows(round_no):
    path, = Path("research").glob(f"paley-{round_no}-*-interval.jsonl")
    return {(d["p"],d["eta"]): d for d in map(json.loads,path.read_bytes().splitlines())}
base_rows, new_rows = rows(276), rows(277)
assert base_rows.keys() == new_rows.keys() and len(new_rows) == 7
def check(key):
    row = new_rows[key]
    (n,a,b,G,theta,entry,minus,plus,x,z,A,c,omega,r,g,sites,v,k,
     debit,V,Bth,shallow,score) = ns["check"](base_rows[key])
    l,T = a+1,row["T"]
    U = A[b]-A[a]
    ea,eb = z[l]-x[l],z[b]-x[b]
    da,db = x[a+1]-x[a],x[b+1]-x[b]
    ep = db-eb+ea
    reps = np.minimum(np.arange(n),(-np.arange(n)) % n)
    meanU = sum(U[reps],Z)/n
    for residue in (minus(omega-U-ep), U-minus(U)-plus(db-da)-meanU,
                    minus(omega+z[b]-z[l])):
        for value in residue:
            same(value,Z)
    full = lambda f: f[reps]
    U,k,omega,g,r,v,ep = map(full,(U,k,omega,g,r,v,ep))
    S = [i for i in range(n) if reps[i] in sites]
    O = sorted(set(range(n))-set(S))
    D = row["D"]
    assert set(D) <= set(O)
    def prod(f,h,idx):
        return sum((f[i]*h[i] for i in idx),Z)
    def take(name,value):
        enclosed(value,row[name])
    take("warm_score",score)
    neg = [(-q).max(Z) for q in k]
    pos = [q.max(Z) for q in k]
    take("adverse_off",prod(omega,neg,O))
    take("favorable_off",prod(omega,pos,O))
    off = -prod(omega,k,O)
    take("off",off)
    same(off,-prod(omega-sum(omega,Z)/n,k,O)+sum(omega,Z)/n*sum(k[S],Z))
    take("V_used",sum(((omega[i]*neg[i]).min(full(debit)[i]) for i in S),Z))
    gram = arb_mat([[(int(i==j)-arb(1)/n-entry(i-j))/2 for j in D] for i in D])
    coeff = gram.solve(arb_mat([[k[i]] for i in D])).entries()
    u = [sum((entry(i-j)*t for j,t in zip(D,coeff)),Z)+sum(coeff,Z)/n for i in range(n)]
    q = [(coeff[D.index(i)]-u[i])/2 if i in D else -u[i]/2 for i in range(n)]
    for i in D:
        same(q[i],k[i])
    source,comp = -prod(omega,k,D),prod(omega,u,set(O)-set(D))/2
    take("source",source)
    take("compensation",comp)
    same(source+comp,-prod(omega,q,range(n))+prod(omega,q,S))
    same(prod(q,q,range(n)),sum((k[i]*t for i,t in zip(D,coeff)),Z))
    take("D_endpoint",-2*prod(U,k,D))
    take("D_correction",source+comp+2*prod(U,k,D))

    beta = [Z]*n
    lag = int((arb(T).sqrt()/G).floor().unique_fmpz())
    J = max(1,int((arb(T).sqrt()/G**3).floor().unique_fmpz()))
    gt = ns["gt"]
    for i in S:
        j = reps[i]
        for t in range(l,b-lag):
            if gt(G**2*r[i]/arb(T).sqrt(),abs(x[t,j])) and gt(
                    r[i]/G,sum((abs(x[t+h,j]) for h in range(J)),Z)/J):
                positive = z[t,j].max(Z)
                floor = c[t,j]-positive
                assert floor.lower() >= -arb("1e-55") and floor.upper() <= 1/arb(n*T).sqrt()+arb("1e-55")
                beta[i] += positive
        same(U[i]-omega[i],g[i]+theta+x[a,j].max(Z))
        assert omega[i]-beta[i] >= 0
    same(prod(beta,v,S),V)
    prefix = sum((x[a,reps[i]].max(Z)*k[i] for i in S),Z)
    end = prod(ep,k,range(n))
    hinge = sum(((g[i]+theta)*k[i] for i in S),Z)
    same(off,-prod(U,k,O)-hinge-prefix-end)
    take("hinge_correction",-hinge)
    def price(lower,upper):
        band = [i for i in O if gt(abs(U[i]),lower) and not gt(abs(U[i]),upper)]
        deep = [i for i in S if gt(r[i],upper)]
        kept = set(S)-set(deep)
        mid = -prod(U,k,band)
        value = mid-sum(((g[i]+theta+beta[i])*k[i] for i in kept),Z)-V-Bth+shallow
        gap = (-prod(U,k,set(O)-set(band))-prefix-end
               -sum(((g[i]+theta+omega[i])*k[i] for i in deep),Z)
               -sum(((omega[i]-beta[i])*k[i] for i in kept),Z))
        same(score-value,gap)
        return mid,value,gap,len(band),len(deep)
    rt4 = arb(T).sqrt().sqrt()
    wide = price(1/(T*G**3),G/rt4)[0]
    take("endpoint_mid",wide)
    take("off_error",off-wide+hinge)
    B0 = (2+G).log()**2
    def compare(out,lo,hi):
        _,val,gap,count,deep = price(lo,hi)
        enclosed(val,out["ranked"])
        enclosed(gap,out["ranked_gap"])
        assert (count,deep) == (out["narrowed_sites"],out["deep_hinge"])
    compare(row,1/(T*B0**3),B0/rt4)
    if key[0] == 389:
        upper = theta
        while gt(max(r[S]),2*upper):
            upper *= 2
        compare(row["hinge_cut_stress"],upper/10,upper)
        upper = max(abs(U[i]) for i in O)*37/100
        compare(row["exterior_cut_stress"],upper/10,upper)
    print(key,"independent 768-bit physical checks passed",flush=True)
for key in new_rows:
    check(key)
~~~
