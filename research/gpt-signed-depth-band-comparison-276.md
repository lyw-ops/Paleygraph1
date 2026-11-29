# R276 · Signed depth bands and positive occupation on the donor sites

Sole investigator's report for `cand:delayed-window-negative-tail` on the checked R275 export.

## Verdict

The R275 iterated positive-part bound remains **open**. On the original depth bands I can discard both signed contributions from donors whose total early and late positive occupation in the two actual orbits is large compared with the donor change, as quantified by (1)–(5). At $L=G^3$ the gain costs $O(T^{1/4}G^{-3/2})$ and the capped excess costs $O(T^{1/4}/G)$ for each fixed $M$ and sufficiently large primes. Both are absolute prices and consume none of the threshold or timed warm debit. On the surviving donors the two signs can be generated from a single projected cold occupation with $o(1)$ error in the unscaled score. The equivalent warm formulation (11) identifies the part of the adverse field that the actual timed debit pays site by site. Its positive normalized excess remains open.

## Starting comparison

Work in counting norms on the genuine primes with the original zero starts and floors. Write the nonnegative cold factors as $A_t=(\phi^0(x_t)-x_t)/2$ and $C_t=(\phi^0(x_t)+x_t)/2$. With $Q_\pm=(P\pm K)/2$, the midpoint yields $Q_+A_t=Q_+\delta_t$, $Q_-C_t=-Q_-\delta_t$ and $j^*A_t=j^*C_t=\mu_t$. Here $\delta_t=x_{t+1}-x_t$ and $\mu_t=j^*\phi^0(x_t)/2$. These identities hold for the soft mark as well. Nonnegative opposite factors from different times can therefore be compared using projections and the endpoint speeds. This is a restriction on the two signed sources of R275 (8).

Fix $\eta>0$ and both constants in $\|x_b\|^2\asymp\sqrt T$ on primes $p\equiv1\pmod4$. Here $n=(p-1)/2$, $T=\lceil n^{1/3}\rceil$, $G=\log(2+T)$, $a=\lfloor\sqrt T\rfloor$, $l=a+1$, $b=4T$, $d=b-a$, $I=[l,b)\cap\mathbb Z$, $m=d-1$. The symmetric convolution has multiplier $\chi_p(1-g_*^{2k})$, $K^2=P=I_n-jj^*$ with $j=\mathbf1/\sqrt n$. Each orbit starts at zero and uses $(y+K\phi(y))/2$, with $\phi_i(y)=\sqrt{y_i^2+4w_i}$. Both marked weights are one. The cold and warm bulk weights are respectively zero and $1/(nT)$. Write $z$ for the warm orbit, $c_t=(z_t+\phi^w(z_t))/2$, $\Omega=\sum_I c_t$, $\theta=\eta d/\sqrt n$. The off-mark hinge is $g=[-x_b-|x_a|-\Omega-\theta]_+$ with $g(0)=0$, $H=\|g\|$, $v=g/H$ when $H>0$, otherwise $v=0$. On its support, $r_i=-x_b(i)>\theta$ and $x_t(i)\le0$ throughout $I$.

Put $L_K=\sqrt n\|Ke_0\|_\infty$, $t_0=1/(TG^2)$, $t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d))$. Let $u_0,u_1,u_2$ be the actual terminal heights $A_b$ on $[0,t_0],(t_0,t_1],(t_1,\infty)$ respectively, including the mark. With $E=(A_a-u_1)_+$ choose the least $s\ge0$ with $L_K\|(E-s)_+\|_1\le\eta d/4$. Keep
\[
 B=(E-s)_+,\qquad F_+=(u_1-A_a)_+,\quad F_-=\min(E,s),\quad F=F_+-F_-,\quad
 \Theta=\theta\mathbf1+Ku_2-KB .
\]
In particular $0\le F_+\le A_b$, $0\le F_-\le A_a$, and their supports are disjoint. This second envelope holds even outside the terminal middle band. The exact $V$ sums $v_i(z_t(i))_+$ on the original hinge for $t\in I$, $t<b-\lfloor\sqrt T/G\rfloor$, $|x_t(i)|<G^2 r_i/\sqrt T$ and $J^{-1}\sum_{h=0}^{J-1}|x_{t+h}(i)|<r_i/G$, $J=\max(1,\lfloor\sqrt T/G^3\rfloor)$.

For $R=2^k\theta$, $k\ge0$, let $w_R=v\mathbf1_{[R,2R)}(r_i)$ on the original support, and for fixed $M\ge1$ put $h_0=1/(M^3T)$, $h_R=\max(h_0,M^2T^{-3/2}/R^2)$, $J_R=\mathbf1_{\{h_0<|F|\le h_R\}}$ on donors. The assigned $D$ is $-\sum_R\langle K(J_RF),w_R\rangle-\langle\Theta,v\rangle-V$. All new restrictions below multiply $J_R$ after these cuts have been determined.

## Positive occupation at the two endpoints and over the charged times

For an integer interval $J$ write $U_J=|J|^{-1}\sum_{t\in J}(C_t+c_t)$. Take $J_a=[0,a)$, $J_b=[b-a,b)$ and define the nonnegative row
\[
 \alpha=\min\{1,T^{1/4}/(1+\|U_I\|)\},\qquad
 U=U_{J_a}+U_{J_b}+\alpha U_I,\qquad W=aU .                         \tag{1}
\]
All intervals contain integer times. $W$ is a donor test. Its endpoint sums use the positive heights themselves, even where the other orbit is negative. The two endpoint sums and the scaled full-window sum may overlap in time. Their nonnegative sum is used only to select donors. It is never added to the score. In particular the warm occupation in (1) has no effect on the definition or amount of $V$.

**Claim.** Uniformly on the given class,
\[
 \|U\|\ll T^{1/4},\qquad |j^*U|\ll1,\qquad \|Q_-U\|\ll T^{-1/4},
 \qquad \alpha\gg T^{-1/4}.                                        \tag{2}
\]
For either floor the update is nonexpansive, $\|y_h\|^2\le 2h\sum_iw_i$, and $\|y_{t+h}-y_t\|\le\|y_h\|$. The warm endpoint satisfies $\|z_b-x_b\|=O(1)$ by the same-start R274 (2). Thus the states in both endpoint intervals, including their endpoints, have norm $O(T^{1/4})$. The positive factor has norm at most $\|y_t\|+(\sum_iw_i)^{1/2}$, so each endpoint mean has this same order. Over $I$, even the zero-start growth bound gives $\|U_I\|\ll\sqrt T$. This proves the norm and lower bound for $\alpha$ directly from (1).

For each individual orbit, the positive factor has $j$-coordinate $\mu_t^y=j^*\phi(y_t)/2$, since $j^*y_t=0$. Summing the one-step energy identity bounds $\sum_{t\in J}(\mu_t^y)^2\le |J|\sum_iw_i+\|y_{\min J}\|^2/2$. Each interval in (1) starts with energy $O(\sqrt T)$ and has length at least $a$. This gives the asserted mean bound. Finally $Q_-$ of each averaged positive factor equals $-Q_-(y_{\max J+1}-y_{\min J})/|J|$. The endpoints are $O(T^{1/4})$ and the shortest intervals have length $a$. This proves the third bound. These estimates use no bound of order $T^{1/4}$ on every state in the interior of $I$.

For $1\le L\le a^{3/2}/8$ (eventually sufficient), designate a nonzero donor as removed when $W_j>L|F(j)|$. Write $f_\pm$ for $F_\pm$ restricted to these donors. Then
\[
       \|f_+\|\ll T^{1/4} L^{-1/2},\qquad
       \|f_-\|\ll T^{1/4} L^{-1/3}.                                \tag{3}
\]
For the gain, the exact sector decomposition and nonnegativity give
\[
 0\le\langle A_b,U\rangle\le
 \mu_b |j^*U|+\|\delta_b\|\|U\|+\|A_b\|\|Q_-U\|\ll1 .
\]
Here $\|A_b\|=O(T^{1/4})$, $\mu_b=O(1)$, and $\|\delta_b\|=O(T^{-1/4})$ are the original terminal estimates. Since $F_+\le A_b$, the removed squared norm is at most $a\langle A_b,U\rangle/L$.

For the excess, set $q=\lfloor aL^{-2/3}\rfloor\ge1$ and $A'=q^{-1}\sum_{a-q\le t<a}A_t$. Nonexpansivity from zero and the Lipschitz negative factor give $\|A_a-A'\|\le\sqrt{2q}$. Also $\|A'\|\ll T^{1/4}$, $\|Q_+A'\|\le\sqrt{2/q}$ by telescoping, and $j^*A'\le\sqrt{a/q}$ by the energy budget from zero. Hence
\[
       0\le\langle A',U\rangle\ll 1+T^{1/4}/\sqrt q\ll L^{1/3}.
\]
On removed excess sites with $A'< F_-/2$, we have $F_-\le2|A_a-A'|$. On the others, $F_-^2\le (2a/L) A'U$ pointwise. Summing proves the second bound of (3), with both squared costs $O(\sqrt T L^{-2/3})$. This argument uses the true prefix and the terminal speed only on the corresponding rows. It works when $s=0$, when the soft mark intervenes, and for a zero receiver.

## The price after the depth-dependent cuts

For either removed sign write $e=\|f_\pm\|/T^{1/4}$. Even the sum of the absolute **block pairings** satisfies
\[
 \sum_R |\langle K(J_R f_\pm),w_R\rangle|
 \ll T^{1/4}e+
 e^{3/2}\big(T^{-3/8} h_0^{-1/2}+T^{1/4}/M\big).                  \tag{4}
\]
To see the first term, use the same row $f_\pm\mathbf1_{|F|>h_0}$ on all blocks, choose the block signs for the absolute sum, then use contraction against the resulting signed receiver of norm at most one. Subtract the rows $f_\pm\mathbf1_{|F|>h_R}$. On the support of either $f_\pm$, its nonzero height equals $|F|$. Each tail thus has $4/3$ norm at most $h_R^{-1/2}\|f_\pm\|^{3/2}$. Self-adjointness and the genuine R237 four-shift bound
$\|Kw\|_4\ll n^{-1/4}(\|w\|+p^{-1/8}\|w\|_1)$ give exactly the R275 (7) summation with the extra $e^{3/2}$ factor. Explicitly the $h_R>h_0$ inverse cutoffs sum to at most $4/(3h_0)$, and the $h_R=h_0$ rows share one tail tested against a signed disjoint union. For the $\ell^1$ part use $h_R^{-1/2}\le T^{3/4}R/M$ and $\sum_R R\|w_R\|_1\le\langle r,v\rangle\ll T^{1/4}$. Thus (4) needs no count of depth bands and holds for either sign chosen after the orbit. It bounds space-summed fields, without taking absolute values of individual matrix entries.

Let $D_{\rm occ}(M,L)$ have exactly the two signed fields
\[
 -\sum_R\langle K[J_RF_+\mathbf1_{W\le L|F|}],w_R\rangle
 +\sum_R\langle K[J_RF_-\mathbf1_{W\le L|F|}],w_R\rangle
 -\langle\Theta,v\rangle-V .                                        \tag{5}
\]
All quantities determining $\Theta,V,w_R,h_R,F_\pm$ are the original ones. Equations (3)–(4) prove a normalized prime-limsup price $O(L^{-1/2})$ for the removed gain and $O(L^{-1/3})$ for the removed excess at fixed $M,L\ge1$; the constants are uniform in $M$ after taking primes first. More specifically the $h_0$ term in (4), divided by $T^{1/4}$, is $e^{3/2}M^{3/2}T^{-1/8}$. We may take $L=G^3$ at each prime. The difference of (5) from the original (8) is then $o(T^{1/4})$ for **each fixed $M$**, spending zero of $\langle\Theta,v\rangle+V$. The retained sites have total positive height from both actual orbits on the two length-$a$ intervals at most $G^3|F(j)|$ and $U_I(j)\le G^3|F(j)|/(a\alpha)$. The same growing-$L$ conclusion holds for any $L\to\infty$ within the stated range. Small positive visits on retained donors remain in the test.

## A signed test using transport of the actual cold occupation

The low-occupation restriction can be combined with a time identity **on the same retained bands**. Put $C_I^0=\sum_{t=a+1}^{b-1} C_t$, with its actual root, and define
\[
 X=Q_- C_I^0-u_0-u_2,\quad X_+= (X)_+,\quad X_{-,s}=\min((-X)_+,s).
                                                                        \tag{6}
\]
In particular the projected input is a single nonnegative time sum, identically zero on the original hinge. It is formed in the full counting space before restricting donors. In coordinates $Q_- C_I^0=(C_I^0-j(j^*C_I^0)-KC_I^0)/2$. The centering of this cumulative row can be decision-relevant. Retain it in full.

For a proof, use $x_t=C_t-A_t$ and $Q_-\delta_t=-Q_- C_t$. Then $Q_-(A_{t+1}-A_t)=Q_- C_{t+1}$. Telescoping up to $b$ and applying the midpoint once at $b$ gives the exact formula
\[
 u_1-A_a=X+(\mu_b-\mu_a)j+Q_+(\delta_b-\delta_a)-Q_-\delta_b.       \tag{7}
\]
Both subtractions $u_0,u_2$ in (6) convert the true terminal endpoint to the middle height before clipping. The signed deep field also stays in $\Theta$. They play the same two roles as the split of $A_b$ and the $Ku_2$ charge in R275. A related opposite-sector telescope at endpoint $b-1$ appears in the [earlier endpoint calculation](../coordination/roadmaps/delayed-window-endpoint-change.md). Here the times in $I$, the correction at $b$, the lower saturation $-s$ and the actual retained masks all enter the signed score.

Define $D_{\rm tr}(M,L)$ by (5) replacing **only its two field amplitudes** $F_+,F_-$ by $X_+,X_{-,s}$, respectively. Both indicator functions in (5) are evaluated on the original $F$. The net pre-kernel clipping map $t\mapsto t_+-\min((-t)_+,s)=\max(t,-s)$ and each of its two individual parts are 1-Lipschitz. For fixed $M$, uniformly in the occupation cut,
\[
 |D_{\rm tr}(M,L)-D_{\rm occ}(M,L)|
 \ll \sqrt G\big(T^{-1/8}+M^3 T^{-3/16}\big)=o(1).                \tag{8}
\]
This error is in the **unscaled** score. It also bounds each sign separately up to a constant. In particular an upper bound for the *net* flux in (6) would price both source signs on the original normalization.

Here are the estimates for (8). For completeness, the cold speed at integer time $t\ge4$ satisfies $\|\delta_t\|\ll t^{-1/4}$. The map is a midpoint of the identity and the nonexpansive map $y\mapsto K\phi^0(y)$. For any lag $j'$, the parallelogram identity, telescoped over steps, gives
$\sum_{k\ge0}\|\delta_{k+j'}-\delta_k\|^2\le\|x_{j'}\|^2\le2j'$ (finite partial sums suffice).
Take $h=\lfloor\sqrt t\rfloor$ and $k$ from $\lceil t/2\rceil$ through $t$. The average $h^{-1}\sum_{j'=0}^{h-1}\delta_{k+j'}$ has norm at most $\sqrt{2/h}$ by same-map contraction. Jensen and the lag budget bound the sum of its squared differences from $\delta_k$ by $O(h)$. Summing $\|\delta_k\|^2$ and using speed monotonicity gives $\|\delta_t\|^2\ll 1/h+h/t$. At $a$, the speed is therefore $O(T^{-1/8})$. Also $\mu_a^2=1-\langle x_a,\delta_a\rangle-\|\delta_a\|^2$ by the cold energy identity, so $\mu_a=O(T^{1/16})$.

The union of retained donor supports lies in $|F|>h_0$. Its size is at most $\|F\|^2/h_0^2\ll M^6 T^{5/2}$. The norm of $j$ on this union is $O(M^3T^{-1/4})$. Thus the $j$ term of (7) costs $O(M^3T^{-3/16})$ in restricted norm, and the remaining correction costs $O(T^{-1/8})$ by the speeds. There are $O_\eta(G)$ nonempty receiver depths because $r_i\le\|x_b\|$ and $r_i\ge\theta$. Summing the pairing errors by contraction on each receiver costs at most the square root of this count. This proves (8) even at cap or band ties, since neither the cap level nor the receiver or donor cuts are recomputed from $X$.

## Whole-score transfer and precise gap

With $S=-\langle Ku_1,v\rangle-\langle\theta\mathbf1+Ku_2+|x_a|,v\rangle-V$, R275 gives $|S-H|\ll_\eta 1+T^{1/4}/G$. Its (9) compares $S$ to $D(G,t_0)$ with error $O_\eta(1+T^{1/4}G^{-2/3}+T^{1/8}G)$. Its (10) gives $\limsup_p T^{-1/4}|S-D(M,1/(M^3T))|\ll_\eta M^{-1}$. Combining (3)–(8) at $L=G^3$ gives
\[
 \limsup_{p\to\infty} T^{-1/4}|H-D_{\rm tr}(M,G^3)|\ll_\eta M^{-1}.
                                                                         \tag{9}
\]
The prime limit is first at every fixed $M$. The positive-part function is 1-Lipschitz. Equations (4) and (8) also compare $D_{\rm tr}$ with $D(M,1/(M^3T))$ at normalized error tending to zero for each such $M$.

In the R273 real-shift comparison put $D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle$, $N$ the actual negative bulk including ties and excluding the mark, $A=P_N|_{\operatorname{ran}Q_+}$, $R_\lambda=(AA^*+\lambda I_N)^{-1}$, $q=P_N Q_+e_0$. At $\lambda=G^2/T$ the exact expression is
\[
 H=\langle\lambda P_N A_b-A_b(0)q,R_\lambda v_N\rangle-D_v+
       \langle Q_+\delta_b,A^* R_\lambda v_N\rangle .
\]
The last term costs $O(T^{1/4}/G)$. The ordinary zero atom, the signed soft mark and $D_v$ remain in their original positions. This transfer uses both rows at the same real shift. [R273 (9)](gpt-augmented-negative-receiver-273.md)

For R272 (11) take $r=G/T$, $\tau=G/\sqrt T$, $\rho=T^{-2}G^{-2}$ and outgoing $\rho_0=T^{-3}G^{-4}$. Use the original centered $C=KPM_bP$ on $j^\perp$ with bulk ties minus and the true soft marked slope. Write $w=Pv$, $w'=(I-L_\rho)w$, $v_o=L_\tau w'$, $t_r=(I-P_r)w'$. The compared expression is
\[
 \mathcal B_r=-m\langle B_c(x_L+x_H),P_r v_o\rangle+\mathcal S_{270}
       +Y_s-Y_r-Z-E_v+E_r+\langle x_l,t_r\rangle .
\]
Both originally smoothed R273 (1) donors and the actual central binomial polynomial are used. With $Y=\delta_b-((I+C)/2)^T\delta_{3T}$ (time exponent), $Y_s=-m\langle Y,w'\rangle$, $Y_r=-m\langle Y,t_r\rangle$, $Z=D_v+\langle x_l,v\rangle$; $E_v,E_r$ test $x_b-x_l-m\delta_b$ on $v,t_r$. The norm activity is $m\|Y\|=o(T^{1/4})$, or use the inherited matching smooth scalar activity on its signed stream. Complementary activity tests $w'-t_r$ and drift tests $w-t_r$. All unpaid marked and bulk increments through exponent zero remain. The first-rectangle reading retains the signed adjoint prefix and all matching adjoint payments, its vanishing honest affine defect and $O(1+G^2)$ static Abel cost.

Here $\mathcal S_{270}$ denotes exactly the R272–273 scored mean. Both exterior legs use the normalized **full** complementary inverse
\[
 D_{\rm eff}=B_{D'D'}+iI-W_E^{\mathsf T}A_E^{-1}W_E,\qquad
 D_{\rm eff}^{-1}=H_D^{-1/2}(K_D+iI)^{-1}H_D^{-1/2}.
\]
Keep the small real left Gram projection before couplings, the original right leg, both marked linear couplings and the marked quadratic. The real weight includes its unit zero atom, and the phase weight, diagonal, recentering and baseline have the original signs and cuts. The precise terms and exterior legs are displayed in the [R275 transfer audit](gpt-independent-audit-275.md#the-r272-11-ledger-and-its-schur-term). On this class $\mathcal B_r=H+O(T^{1/4}G^{-1/4}+T^{-5/4})$. Equation (9) transfers the whole score through $H$. The charges in (5) and the $Z$ in this ledger describe the same physical comparison. Removing donors in (3)–(5) consumes no part of that debit. [R272 (11)](gpt-signed-annulus-defect-pairing-272.md)

Thus on the genuine critical class the following cold comparison remains open.
\[
 \limsup_{M\to\infty}\limsup_{p\to\infty}
 T^{-1/4}\left[
 -\sum_R\langle K[J_R\mathbf1_{W\le G^3|F|}X_+],w_R\rangle
 +\sum_R\langle K[J_R\mathbf1_{W\le G^3|F|}X_{-,s}],w_R\rangle
 -\langle\Theta,v\rangle-V\right]_+=0 .                             \tag{10}
\]
This asks whether the **projected cold positive occupation** in (6) produces enough signed forcing on donors with little actual endpoint occupation to exceed the original charges. The local cold occupation vanishes on the receiver but its projected field on the donors has no established sign. No bound here pays (10). A failure would require a qualifying prime sequence for the whole comparison in the prescribed limit order. The following form of this same comparison puts the timed warm payment on the coordinates where the transport is adverse.

## Matching the transported forcing to its timed warm debit

There is an alternative to applying the clipping map anew in (6). Freeze its true multiplicative factor $\gamma_j=F(j)/(u_1(j)-A_a(j))$ for a nonzero denominator, zero otherwise. Thus $0\le\gamma_j\le1$, with multiplier one on the gain and the true saturation ratio on the excess. Write $\Gamma_R=J_R\mathbf1_{W\le L|F|}\gamma$ as a diagonal multiplier, $y=\sum_R\Gamma_R K w_R$, and $k=Q_-y$. In particular $\|y\|\ll\sqrt G$ by disjointness of the original receivers, and $y$ is supported on $|F|>h_0$. These definitions fold the two opposite signs of $F$ into the single identity $\Gamma_R(u_1-A_a)=J_R\mathbf1_{W\le L|F|}(F_+-F_-)$.

Equation (7) gives the field in (5) as $-\langle C_I^0,k\rangle+\langle u_0+u_2,y\rangle$ up to the unscaled error of (8). For either orbit the negative-sector projection of its summed positive factor on $I$ is the negative projected displacement from $l$ to $b$. Hence
\[
 Q_-(C_I^0-\Omega)=Q_-[(z_b-x_b)-(z_l-x_l)].
\]
The same-start comparison R274 (2) bounds the norm by $O(1)$. Replacing $C_I^0$ by the **whole** warm occupation in this overlap costs $O(\sqrt G)$, also subcritical. Now the transported forcing and its timed debit come from the same positive heights.

Let $d_i$ denote the contribution of site $i$ to the original $V$ (including $v_i$), zero off the hinge. Put $P_i=\Omega_i(-k_i)_+$ and $V_{\rm use}=\sum_i\min(P_i,d_i)$. Exactly $V_{\rm use}$ units of adverse forcing are paid at their own sites, with $V-V_{\rm use}$ left in the signed comparison. This allocation can be zero, and is always in $[0,V]$. The other sign of $k$ remains favorable. The returned deep donor has the following **exact** remaining threshold:
\[
 B_{\rm th}=\langle\Theta,v\rangle-\langle u_2,y\rangle
 =\sum_R\langle\theta\mathbf1-KB+K[(1-\Gamma_R)u_2],w_R\rangle
 \ \ge\ (\theta/4)\|v\|_1 .
\]
Indeed $0\le(1-\Gamma_R)u_2\le u_2$, and the genuine entry bound on its field is at most $L_K\|u_2\|_1/\sqrt n\le\theta/2$. The peeled field has sup norm at most $\theta/4$. The signed identity uses the **actual** value on each block. The shallow return $|\langle u_0,y\rangle|\ll T^{1/4}/\sqrt G$ even without allocating any debit.

**Ranked test 1.** At $L=G^3$ estimate the following single signed scalar on the genuine critical class:
\[
 \mathcal W_M=
 \sum_i(P_i-d_i)_+
 -\langle\Omega,(k)_+\rangle
 -(V-V_{\rm use})
 -B_{\rm th}+\langle u_0,y\rangle .                                 \tag{11}
\]
Its value is exactly $-\langle\Omega,k\rangle +\langle u_0+u_2,y\rangle-\langle\Theta,v\rangle-V$. Thus (11) keeps every original charge once. Only sites with $P_i>d_i$ can supply the first term, and the remaining threshold has a proved positive sign. Equations (3)–(8) and the same-start transport imply $T^{-1/4}|D(M,1/(M^3T))-\mathcal W_M|\to0$ at each fixed $M$. A prime-uniform proof that the positive part of (11) has zero normalized limsup as $M\to\infty$ after the prime limsup would settle the assigned critical first tail. A qualifying positive normalized limsup would refute it. The size of the uncovered adverse warm forcing relative to the favorable field and exact residual debit is the unresolved estimate. Neither a prime sequence nor a further sign bound is established here. The auxiliary fixed-rectangle sufficient test from the supplementary note is not needed for these deductions.

## Exact finite controls and replay

The checker binds both R276 mission files, their sixteen referenced inputs including the coordinator record, and reconstructs both zero starts in full physical counting coordinates with 1024-bit Arb/Acb arithmetic. It verifies the averaged opposite-sector identity, the two finite norm inequalities behind (3), the signed sums with the true donor and receiver cuts in both orientations, the endpoint formula (7), the clipping error on the frozen masks, the full warm substitution including its signed endpoint correction, and the exact regrouping in (11). For the six R275 cases it checks overlap with the archived hinge, cap, net threshold and timed warm enclosures. It also exercises the upper depth cut at $M=1$ on a seventh input. All displayed values below are rounded from outward enclosures. No finite energy, activity or sign test establishes an asymptotic branch.

| $p$ | $\eta$ | $D$, $M=2$ | (5), $L=G^3$ | Removed gain | Removed excess | (11) |
|---:|:---|---:|---:|---:|---:|---:|
| 13 | 3/1000 | .348882 | .115941 | .068418 | .164523 | .034354 |
| 53 | 119/1000 | .299068 | .247184 | .022091 | .029792 | .034862 |
| 97 | 1/200 | .293973 | .270995 | 0 | .022978 | .105482 |
| 181 | 119/1000 | .066050 | .066050 | 0 | 0 | −.090722 |
| 389 | 1/200 | .373339 | .373339 | 0 | 0 | .284754 |
| 2069 | 1/200 | .336650 | .337206 | 0 | −.000556 | .215714 |
| 53 | 1 | 0 | 0 | 0 | 0 | 0 |

At 2069 the two sites contributing to $V$ each satisfy $P_i>d_i$ at $M=2$. Thus $V_{\rm use}=V\simeq4.37964005\cdot10^{-5}$ on this input. The removed capped excess has the opposite sign to that at 53. An unsigned gain estimate would miss both features. The negative (11) at 181 coexists with positive $D$ at these finite parameters; the warm substitution has a signed endpoint correction which the checker verifies. At 13 the upper-cut contribution at $M=1$ is approximately $.122371$, and $D$ is approximately $-.006430$ with an empty retained forcing. The $p=13$ parameters were located numerically and verified outward. The empty hinge at 53 uses the zero-receiver convention. The bound in (3) is asymptotic at $L=G^3$; the checker uses $q\ge1$ for the small finite examples and verifies the pre-asymptotic inequalities directly.

From the repository root in zsh, the following commands reproduce both interval files byte for byte and print the final three delivery digests. The shell pipelines fail if a checker fails.

```sh
cd /Users/lyuyuwei/Paley
set -o pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-275-signed-middle-height-pairing-check.py \
  | cmp - research/paley-275-signed-middle-height-pairing-interval.jsonl
.venv/bin/python -B research/paley-276-signed-depth-band-comparison-check.py \
  | cmp - research/paley-276-signed-depth-band-comparison-interval.jsonl
shasum -a 256 research/gpt-signed-depth-band-comparison-276.md \
  research/paley-276-signed-depth-band-comparison-check.py \
  research/paley-276-signed-depth-band-comparison-interval.jsonl
```

Final replay-source SHA-256 is `f8948a92e68cd9914f49ae33bf7304c43435578aa1ab0415e0333ec1df0b20c3`. Final interval-output SHA-256 is `cf9878145d4f06f56e01969cfe826de673a4213a0cb5b6d22beb897b9ec1640f`. The delivery message records the digest of the completed report alongside these two hashes. This is the sole investigator's assessment. Independent review is pending.
