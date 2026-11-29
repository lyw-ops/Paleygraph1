# Independent R276 mathematical audit

## Verdict

**R276 proves the occupation cut for both signed sources, including its price on the actual depth bands. It leaves the critical first tail open.** The projected cold test (10) and transported warm test (11) give the same normalized decision as R275 (8)–(10). The cold replacement has a vanishing **unscaled** endpoint error at fixed \(M\). The warm replacement has a signed endpoint correction with absolute bound \(O(\sqrt G)\). Only the final allocation *within* (11) is an exact equality without that correction. The supplementary rectangle comparison is sufficient with the debit allocation below. Neither route obtains a second payment from the absolute prefix. This is an independent agent assessment of the assigned tail. [Final study](gpt-signed-depth-band-comparison-276.md) · [R275 baseline](gpt-independent-audit-275.md)

### The physical comparison

Fix \(\eta>0\) and both constants in \(E_b=\|x_b\|^2\asymp\sqrt T\) along genuine primes \(p\equiv1\bmod4\). All vector norms use counting measure. Write \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ G=\log(2+T),\ a=\lfloor\sqrt T\rfloor,\ l=a+1,\ b=4T,\ d=b-a,\ I=[l,b)\cap\mathbb Z,\ m=d-1\). The real symmetric convolution \(K\) has multiplier \(\chi_p(1-g_*^{2k})\) for a primitive generator. With \(j=\mathbf1/\sqrt n\), \(K^2=P=I_n-jj^*\), \(Q_\pm=(P\pm K)/2\), and \(L_K=\sqrt n\|Ke_0\|_\infty=O(1)\). The argument uses the genuine arithmetic fourth moment and entry bound.

Both orbits start at zero and take the midpoint \((y+K\phi(y))/2\), where \(\phi_i(y)=\sqrt{y_i^2+4w_i}\). Both marked weights equal one. The cold bulk weight is zero, the warm bulk weight \(1/(nT)\). Write \(A_t=(\phi^0(x_t)-x_t)/2,\ C_t=(\phi^0(x_t)+x_t)/2,\ c_t=(\phi^w(z_t)+z_t)/2,\ \Omega=\sum_I c_t\). Use \(\theta=\eta d/\sqrt n\) and precisely the off-mark hinge \(g=[-x_b-|x_a|-\Omega-\theta]_+\), with \(g(0)=0\), \(H=\|g\|\), and \(v=g/H\) for \(H>0\), zero otherwise. Honest empty positive cold visits mean \(x_t(i)\le0\) at **every** \(t\in I\) on this support. They impose no sign on other donors. On the support \(r_i=-x_b(i)>\theta\) and \(\theta\|v\|_1\le\langle r,v\rangle\le\|x_b\|\). Every restriction uses this normalization, even for a small hinge.

The exact timed charge is \(V=\sum_i d_i\). On the hinge sum \(v_i(z_t(i))_+\) into \(d_i\) only for \(t\in I,\ t<b-\lfloor\sqrt T/G\rfloor\) satisfying both \(|x_t(i)|<G^2r_i/\sqrt T\) and \(J^{-1}\sum_{h=0}^{J-1}|x_{t+h}(i)|<r_i/G\), with \(J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). Equality at either cutoff contributes zero. Off the hinge \(d_i=0\). R274 gives \(0\le\langle\Omega,v\rangle-V\ll_\eta1+T^{1/4}/G\). The individual warm heights \(c_t\), the timed positive states, and the donor occupation test have distinct uses. [R274 warm ledger](gpt-signed-real-mark-warm-ledger-274.md)

Keep the actual terminal restrictions \(u_0,u_1,u_2\) of \(A_b\), including the soft mark, on \([0,t_0],(t_0,t_1],(t_1,\infty)\), with \(t_0=(TG^2)^{-1}\) and \(t_1=\max(t_0,2L_K\|A_b\|^2/(\eta d))\). For \(E=(A_a-u_1)_+\), take the least \(s\ge0\) with \(L_K\|(E-s)_+\|_1\le\eta d/4\). Then \(B=(E-s)_+\), \(F_+=(u_1-A_a)_+\), \(F_-=\min(E,s)\), and \(F=F_+-F_-=u_1-A_a+B\). The signed threshold is \(\Theta=\theta\mathbf1+Ku_2-KB\), with \(\Theta_i\ge\theta/4\) since the two field suprema cost at most \(\theta/2,\theta/4\). In R275 the common height cancels before \(K\). The exact prefix error \(e_a=\langle |x_a|+KA_a,v\rangle\) gives \(S=-\langle KF,v\rangle-\langle\Theta,v\rangle-V-e_a\). This identity spends the absolute prefix once.

### Genuine donor and depth estimates

For either orbit let \(\delta_t^y=y_{t+1}-y_t\). All states are centered. Orthogonal decomposition of the midpoint gives \(Q_+ A_t=Q_+\delta_t^x,\ Q_-C_t=-Q_-\delta_t^x,\ j^*A_t=j^*C_t=\mu_t=j^*\phi^0(x_t)/2\). The warm positive row obeys the same negative-sector identity. These identities use the soft factor at the mark. For an interval \([u,v')\), the negative projection of its **sum** of positive rows equals \(-Q_-(y_{v'}-y_u)\).

In R276 (1), \(U_J\) is the mean of \(C_t+c_t\), and \(U=U_{[0,a)}+U_{[b-a,b)}+\alpha U_I,\ W=aU\), where \(\alpha=\min(1,T^{1/4}/(1+\|U_I\|))\). The true endpoints of all three intervals have norm \(O(T^{1/4})\) by the terminal assumption, same-start difference, zero-start growth, and contraction over at most \(a+1\) steps where needed. Interior states of each short interval satisfy the same estimate. The long-interval mean needs only \(O(\sqrt T)\) before scaling. For either floor the energy telescope gives \(\sum_{t\in J}(\mu_t^y)^2\le |J|\sum_i w_i+\|y_{\min J}\|^2/2\). Taking means and the projected displacement on each interval yields
\[
 \|U\|\ll T^{1/4},\quad |j^*U|\ll1,\quad \|Q_-U\|\ll T^{-1/4},\quad
 \alpha\gg T^{-1/4}.
\]
The overlapping intervals define one nonnegative donor selector. They introduce no debit.

For \(1\le L\le a^{3/2}/8\) remove \(W>L|F|\) and write \(f_\pm\) for the removed parts. On gain sites \(F_+\le A_b\). The three sectors bound \(\langle A_b,U\rangle\) by \(\mu_b|j^*U|+\|\delta_b\|\|U\|+\|A_b\|\|Q_-U\|=O(1)\), using the inherited late speed on \([3T,b]\). Thus \(\|f_+\|^2\le a\langle A_b,U\rangle/L\). Excess sites can lie outside the middle band. For \(q=\lfloor aL^{-2/3}\rfloor\), the actual mean \(A'\) over \([a-q,a)\) satisfies \(\|A_a-A'\|\le\sqrt{2q},\ \|Q_+A'\|\le\sqrt{2/q},\ j^*A'\le\sqrt{a/q}\). These follow from contraction, the positive-sector telescope and the energy budget from zero. Decomposing \(\langle A',U\rangle\) gives \(O(1+T^{1/4}/\sqrt q)=O(L^{1/3})\). Since \(F_-\le A_a\), on \(A'<F_-/2\) use \(F_-^2\le4|A_a-A'|^2\). On the other removed sites use \(F_-^2\le2aA'U/L\). The resulting norms are \(O(T^{1/4}L^{-1/2})\) for gain and \(O(T^{1/4}L^{-1/3})\) for excess. The argument includes \(s=0\).

For \(R=2^k\theta\) let \(w_R=v\mathbf1_{[R,2R)}(r)\), \(h_0=M^{-3}/T,\ h_R=\max(h_0,M^2T^{-3/2}/R^2)\) and \(J_R=\mathbf1_{h_0<|F|\le h_R}\). Apply all new masks **after** making these cuts. For either sign put \(e=\|f_\pm\|/T^{1/4}\). The common row above \(h_0\) pairs with a signed disjoint union of norm at most one. From it subtract the strict tail above \(h_R\), of \(4/3\)-norm at most \(h_R^{-1/2}\|f_\pm\|^{3/2}\). This uses \(|F|=f_\pm\) on the nonzero part of that sign. The inherited complete character moment gives \(\|Kw\|_4\ll n^{-1/4}(\|w\|+p^{-1/8}\|w\|_1)\), uniform for actual signed rows chosen after the orbit. On the varying cutoffs \(\sum1/h_R\le4/(3h_0)\). At the floor combine the common tail against the signed receiver union. For the \(\ell^1\) term use \(h_R^{-1/2}\le T^{3/4}R/M\) and \(\sum R\|w_R\|_1\le\langle r,v\rangle\). Hence
\[
 \sum_R|\langle K(J_R f_\pm),w_R\rangle|
 \ll T^{1/4}e+e^{3/2}(T^{-3/8}h_0^{-1/2}+T^{1/4}/M).
\]
Absolute values enclose complete spatial block pairings. Entrywise absolute kernels or arbitrary subsets of pairs do not follow from the estimate. At \(L=G^3\) the prices are \(O(T^{1/4}G^{-3/2})\) and \(O(T^{1/4}/G)\), respectively, at each fixed \(M\) for sufficiently large primes. The normalized floor term is \(e^{3/2}M^{3/2}T^{-1/8}\). The occupation cut spends zero of \(\langle\Theta,v\rangle+V\). Small positive visits remain admissible. [R237 counting estimate](gpt-middle-band-bilinear-237.md) · [R275 signed depth cuts](gpt-signed-middle-height-pairing-275.md)

### Cold transport and the warm allocation

From \(x=C-A\) and the step identity,
\(Q_-(A_{t+1}-A_t)=Q_-C_{t+1}\). Telescoping \(a\le t<b\) includes \(C_b\), whose projection is \(-Q_-\delta_b\), in addition to \(C_I^0=\sum_{l\le t<b}C_t\). With \(\delta=\delta^x,\ X=Q_-C_I^0-u_0-u_2\) this proves exactly
\[
 u_1-A_a=X+e,\qquad e=(\mu_b-\mu_a)j+Q_+(\delta_b-\delta_a)-Q_-\delta_b .
\]
The unprojected nonnegative occupation vanishes on the true receiver. \(Q_-\) uses its full counting-space row, including its root and the subtraction \(j(j^*C_I^0)\). Its values on donors have no proved sign.

For the earlier endpoint, firm nonexpansivity gives the lag budget \(\sum_k\|\delta_{k+h}-\delta_k\|^2\le\|x_h\|^2\le2h\). Average lags below \(\lfloor\sqrt t\rfloor\). The mean speed there has norm \(O(t^{-1/4})\) by contraction. Summing the squared discrepancies on \(\lceil t/2\rceil\le k\le t\) and using speed monotonicity gives \(\|\delta_t\|\ll t^{-1/4}\). Hence \(\|\delta_a\|\ll T^{-1/8}\) and the energy identity gives \(\mu_a=O(T^{1/16})\). The union of retained donor supports has size at most \(\|F\|^2/h_0^2=O(M^6T^{5/2})\). Thus \(\|j\|\) on that union is \(O(M^3T^{-1/4})\). There are \(O_\eta(G)\) disjoint receiver depths. Both clipping functions and the net map \(t\mapsto\max(t,-s)\) are 1-Lipschitz. Cauchy–Schwarz over the receiver norms therefore prices the substitution by
\[
 O_\eta\!\left(\sqrt G\,[T^{-1/8}+M^3T^{-3/16}]\right)=o(1).
\]
It holds for each signed amplitude separately on the frozen masks. The gain enters with minus \(K(X)_+\). The excess with plus \(K\min((-X)_+,s)\). Reclassifying a donor using \(X\) is outside this estimate.

Equivalently freeze \(\gamma=F/(u_1-A_a)\) on nonzero denominators and zero elsewhere. Then \(0\le\gamma\le1\). Put \(\Gamma_R=J_R\mathbf1_{W\le L|F|}\gamma,\ y=\sum_R\Gamma_RKw_R,\ k=Q_-y\). One has \(\|y\|\le\sum_R\|w_R\|\ll_\eta\sqrt G\). In the two signed fields the exact amplitude is \(\Gamma_R(u_1-A_a)\). The warm sum enters via the **two** endpoints
\[
 Q_-(C_I^0-\Omega)=Q_-[(z_b-x_b)-(z_l-x_l)] = Q_-\Delta .
\]
The same-start bound gives \(\|Q_-\Delta\|=O(1)\). In particular, with \(D_{\rm occ}\) denoting (5), the warm score obeys \(\mathcal W_M-D_{\rm occ}=\langle\Delta,k\rangle+\langle e,y\rangle\) at \(L=G^3\). The first term can have either sign and costs \(O_\eta(\sqrt G)\). The second has the restricted endpoint price above.

Define \(P_i=\Omega_i(-k_i)_+\) on all sites. Exactly \(V_{\rm use}=\sum_i\min(P_i,d_i)\) of the adverse occupation is matched at its own sites. It can be zero or all of \(V\). Symmetry gives the exact returned deep field
\[
 B_{\rm th}=\langle\Theta,v\rangle-\langle u_2,y\rangle
 =\sum_R\langle\theta\mathbf1-KB+K[(1-\Gamma_R)u_2],w_R\rangle
 \ge(\theta/4)\|v\|_1 .
\]
The entry estimate bounds \(K[(1-\Gamma_R)u_2]\) pointwise in absolute value by \(L_K\|u_2\|_1/\sqrt n\le\theta/2\). It does not imply a pointwise ordering of two signed kernel images. The shallow return satisfies \(|\langle u_0,y\rangle|\ll T^{1/4}/\sqrt G\) by \(\|u_0\|\ll T^{1/4}/G\). With these actual quantities,
\[
 \mathcal W_M=\sum_i(P_i-d_i)_+-\langle\Omega,k_+\rangle-(V-V_{\rm use})
                  -B_{\rm th}+\langle u_0,y\rangle
 =-\langle\Omega,k\rangle+\langle u_0+u_2,y\rangle-\langle\Theta,v\rangle-V .
\]
This identity follows coordinate by coordinate. Replacing \(B_{\rm th}\) by its lower bound makes an upper test sufficient. Omitting the unused debit or the favorable field changes the exact score.

### The supplementary rectangle note

For an envelope \(U_j\) with squared norm \(O(\sqrt T)\), group \(t<U_j\le2t\) at dyadic \(t\ge t_0\), with slab energy \(E_t\). A common signed donor row dominated by the slab has \(4/3\)-norm at most \(t^{-1/2}E_t^{3/4}\). For \(r_t=v\mathbf1_{w>L_{\rm rect}T^{-3/4}/\sqrt t}\) and nonnegative \(w\), the geometric sum gives \(\sum_t t^{-1/2}\|r_t\|_1\ll T^{3/4}\langle w,v\rangle/L_{\rm rect}\). The other four-shift term costs \(O(T^{1/8}G)\) since \(\sum t^{-1/2}\ll t_0^{-1/2}\). This proves the note's (2) for whole signed rectangles, with \(C\langle w,v\rangle/L_{\rm rect}\) as the debit-dependent price. Its first version \(r_t=v\mathbf1_{v>G/(T\sqrt t)}\) costs \(O(T^{1/8}G+T^{1/4}/G)\) absolutely. On a failing subsequence \(H\ge cT^{1/4}\), the note's additional large-receiver deletion uses \(\|v_{\rm hi}\|_1\le\sqrt T\|v_{\rm hi}\|^2/A\) on \(v>A/\sqrt T\). Absorption in \(H\|v_{\rm hi}\|^2\ll T^{1/8}\|v_{\rm hi}\|+T^{-1/4}\|v_{\rm hi}\|_1\) gives \(\|v_{\rm hi}\|\ll_c T^{-1/8}\) and \(O_c(1)\) of the matching original charge. This last estimate requires its failure premise. [Bound rectangle note](../coordination/drafts/round-275-matched-height-rectangles.md)

Before prefix matching, the note uses \(u_1\) and debit density \(\theta\mathbf1+Ku_2+|x_a|+V_i\), where \(d_i=v_iV_i\). Choosing this nonnegative weight and \(C/L_{\rm rect}\le1/4\) uses at most one quarter of its debit plus \(o(T^{1/4})\). The sufficient retained score gets the other three quarters. With \(w=r\) at this stage one has \(\langle w,v\rangle=H+D_v\) and \(D_v\le2\langle\theta\mathbf1+Ku_2+|x_a|+V_i,v\rangle+o(T^{1/4})\), explaining the note's coefficients \(1-C/L_{\rm rect}\) and \(1-2C/L_{\rm rect}\).

**After prefix matching**, use \(w_i=r_i-|x_a(i)|=g_i+\theta+\Omega_i>0\) on the hinge and zero elsewhere. Exactly
\[
 \langle w,v\rangle=H+\theta\|v\|_1+\langle\Omega,v\rangle .
\]
One valid optional test starts directly from the R275 common signed \(F\), deletes \(|F|\le t_0\) at its proved absolute price, then uses \(U=|F|\) on the rest with both signs and the same slab masks. This avoids presuming the rectangle estimate for an arbitrary subrelation of R276's depth cuts. Write \(A_\Theta=\langle\Theta,v\rangle\), \(D_0=A_\Theta+V\), \(E_{\rm rem}\) for the **signed** removed forcing and \(F_{\rm keep}\) for the signed retained forcing. The equivalent corrected debit is exactly \(D_0-E_{\rm rem}\), up to the separately priced shallow and prefix errors in the comparison to \(H\). The absolute estimate gives, with \(\epsilon=C/L_{\rm rect}\),
\[
 |E_{\rm rem}|\le\epsilon(H+\theta\|v\|_1+V)+o(T^{1/4})
                 \le\epsilon H+4\epsilon A_\Theta+\epsilon V+o(T^{1/4}).
\]
Consequently \((1-\epsilon)H\le F_{\rm keep}-(1-4\epsilon)A_\Theta-(1-\epsilon)V+o(T^{1/4})\). For example choose the fixed cutoff so \(\epsilon\le1/16\). The sufficient test may reserve \(3A_\Theta/4+15V/16\) for the retained forcing and absorb at most \(H/16\) on the left. These are budget bounds. The exact signed share is \(E_{\rm rem}\). Using the already-debited \(|x_a|\) again to pay deletion would double count it. The study uses **none** of these optional payments in (5), (10), or (11). [Bound mission brief](../coordination/missions/round-276/signed-depth-band-comparison.brief.md)

### Transfer through the entire score

R275 gives \(|H-S|\ll_\eta1+T^{1/4}/G\) and \(|S-D(G,t_0)|\ll_\eta1+T^{1/4}G^{-2/3}+T^{1/8}G\). At fixed \(M\) its lower and upper change cuts cost \(O_\eta(M^{-1})\) and \(O_\eta(M^{3/2}T^{-1/8}+M^{-1})\) in normalized units, respectively. Combining with the new estimates gives
\[
 \limsup_{p\to\infty}T^{-1/4}|H-\mathcal W_M|\ll_\eta M^{-1},
 \qquad T^{-1/4}|D(M,M^{-3}/T)-\mathcal W_M|\longrightarrow0
 \quad(M\text{ fixed}).
\]
The same statements hold for \(D_{\rm tr}(M,G^3)\). This distinction matters: the fixed-\(M\) price through \(H\) can survive the inner limit. Positive part is 1-Lipschitz. The growing-parameter R275 comparison is a separate estimate.

**R273 real shift.** Use the actual terminal minus bulk \(N\), including ties and excluding the mark, \(A=P_N|_{\operatorname{ran}Q_+}\), \(q=P_NQ_+e_0,\ R_\lambda=(AA^*+\lambda I_N)^{-1}\), and \(D_v=\langle\theta\mathbf1+|x_a|+\Omega,v\rangle\). Testing the restricted endpoint equation against \(R_\lambda v_N\) gives
\[
 H=\lambda\langle P_N A_b,R_\lambda v_N\rangle
    -A_b(0)\,q^*R_\lambda v_N-D_v
    +\langle Q_+\delta_b,A^*R_\lambda v_N\rangle .
\]
The last term costs at most \(\|\delta_b\|/(2\sqrt\lambda)=O(T^{1/4}/G)\) at the original \(\lambda=G^2/T\). The augmented receiver is \((v_N,0)\). Both rows stay at that shift. The ordinary row retains the zero atom and the marked row annihilates it. The paid tails leave ordinary \([0,G^3/T)\) and marked \((G/T,G^2/\sqrt T)\). The marked soft height and its sign survive. At \(\lambda_0=1/T\), a mark-only sufficient branch needs \(b_{\lambda_0}=\lambda_0 v_N^*R_{\lambda_0}v_N\to0\). R276's physical cuts impose no such condition. [R273 real solve](gpt-augmented-negative-receiver-273.md)

**R272 signed ledger.** On \(j^\perp\) use \(S_b=PM_bP,\ C=KS_b,\ A'=(I+C)/2,\ D_2=(I-C)^2,\ S_i=D_2D_2^*,\ S_o=D_2^*D_2\). The bulk sign is minus at ties and \(M_b(0)=x_b(0)/\phi^0(x_b)(0)\). With \(\Lambda=(K-S_b)(K+jj^*)(K-S_b)\), \(L_t=t^2(\Lambda^2+t^2I)^{-1}\), retain \(r=G/T,\ \tau=G/\sqrt T,\ \rho=T^{-2}G^{-2}\) and outgoing \(\rho_0=T^{-3}G^{-4}\). Use \(w=Pv,\ w'=(I-L_\rho)w,\ v_o=L_\tau w',\ P_r=\mathbf1_{[0,r^2]}(S_o),\ t_r=(I-P_r)w'\). Project the already smoothed \(KL_\tau K\delta_{3T}\) to \(x_L\) through \(\sigma=T^{-3/4}\sqrt G\) in singular radius and to \(x_H\) on the exceptional range of \(S_i^{-2}\mathbf1_{(\sigma^2,\infty)}(S_i)[S_i^2-D_2^2(D_2^*)^2]\). \(B_c\) uses the actual binomial weights \(2^{-T}\binom Tk C^k\) for \(0\le k\le T,\ |k-T/2|\le\sqrt{T\log T}\).

With \(Y=\delta_b-(A')^T\delta_{3T}\) (time power), \(Y_s=-m\langle Y,w'\rangle,\ Y_r=-m\langle Y,t_r\rangle,\ Z=D_v+\langle x_l,v\rangle\), and \(E_v,E_r\) the tests of \(x_b-x_l-m\delta_b\) against \(v,t_r\), the ledger is
\[
 \mathcal B_r=-m\langle B_c(x_L+x_H),P_rv_o\rangle+\mathcal S_{270}
               +Y_s-Y_r-Z-E_v+E_r+\langle x_l,t_r\rangle .
\]
The norm activity premise \(m\|Y\|=o(T^{1/4})\) pays the total. The alternative smooth scalar premise pays its matching signed stream on \(w'\) only. Complementary activity tests \(w'-t_r\), drift tests \(w-t_r\). All unpaid marked and bulk increments retain \((A')^{b-1-k}\), \(3T\le k<b\), including exponent zero, and the restoring prefix has its plus sign. Negative \(E_v\) raises the score. The first-rectangle implication still requires the signed adjoint prefix and all corresponding adjoint payments, with vanishing honest affine defect and \(O(1+G^2)\) static Abel cost. Donors elsewhere can switch. In the R273 (2) alternative keep the deep low donor through \(T^{-3/4}G^{1/3}\), both signed boundary-column pairs, and \(x_0=S_o^{-1}K(x_L-x_d+x_H)\) on the strict high range. Its boundary term has sign plus, and its inverse is used before any further projection. [R272 (11)](gpt-signed-annulus-defect-pairing-272.md) · [R273 (1)–(2)](gpt-augmented-negative-receiver-273.md)

**Schur term.** The physical mean is \(m\mu_b\langle PM_bj,L_\rho w\rangle\). Use the R275 baseline's binary plus mark, support inverse, normalized Gram coordinates and complementary split. With \(A_E=B_{EE}+iI,\ W_E=B_{ED'}\), the compression keeps
\[
 D_{\rm eff}=B_{D'D'}+iI-W_E^{\mathsf T}A_E^{-1}W_E,\qquad
 D_{\rm eff}^{-1}=H_D^{-1/2}(K_D+iI)^{-1}H_D^{-1/2}.
\]
Here \(H_D=\Im D_{\rm eff},\ K_D=H_D^{-1/2}(\Re D_{\rm eff})H_D^{-1/2}\). Both exterior legs use \(J_D=H_D^{-1/2}W_E^{\mathsf T}A_E^{-1}\). The real left Gram cut \((0,T^{-1/2})\) acts before \(D_g=\mathbf1_{(0,T^{3/2}G^2]}(\mathscr H)\), \(J_g\), and these couplings. Keep the right input \(J_gD_gU^{\mathsf T}v\), with \(U\) here the Schur basis of R275. In its notation \(t_\alpha(z)=(J_DJ_gD_g z)^{\mathsf T}\Pi_\alpha J_DJ_gD_gU^{\mathsf T}v\) uses bilinear transposes. At \(b_*=T^{3/4}G\) the complete signed sum, divided by \(m\mu_b\) as a specification of its coefficients, is
\[
 \sum_{|\alpha|\le\sqrt{b_*}}\frac{\Re t_\alpha(x_{\rm Gram})}{1+\alpha^2}
 -\sum_{1/b_*<|\alpha|\le b_*}\frac{\alpha\,\Im t_\alpha(U^{\mathsf T}h')}{1+\alpha^2}
 -\Im(x_E^{\mathsf T}A_E^{-1}v_E)
 +(1-j^*M_bj)\langle j,v\rangle+\rho\,\Im(h'^{\mathsf T}R_0v).
\]
The unit real zero atom, both linear marked couplings, marked quadratic, signed phase, diagonal, recentering and baseline remain. The separate centered complex branch at \(t=\rho/4\) requires its own \(sTG\to\infty\). On the inherited transfer class \(\mathcal B_r=H+O(T^{1/4}G^{-1/4}+T^{-5/4})\). Thus (11) transfers through the **whole** physical hinge. In particular \(-Z\) already accounts for the original absolute prefix, threshold and warm occupation. No individual Schur, activity or drift term is paid by the donor deletion. [Full Schur definitions and exterior legs](gpt-independent-audit-275.md#the-r272-11-ledger-and-its-schur-term) · [R271 scored mean](gpt-schur-terminal-activation-271.md)

## Receipts, dependence and ranked next test

**Rank 1.** With \(L=G^3\), decide on the stated genuine critical class whether
\[
 \limsup_{M\to\infty}\ \limsup_{p\to\infty}
      T^{-1/4}[\mathcal W_M]_+=0 .
\]
Estimate the uncovered sitewise adverse occupation against the favorable occupation, the unused timed debit and the exact returned-deep threshold, retaining the signed shallow return. A uniform payment proves the assigned critical first tail. Refutation requires a positive normalized excess on qualifying genuine primes persisting in this iterated decision. The prime limsup is taken **first at each fixed \(M\)**. The uniform estimates above establish the reduction. No cofinal sign estimate or qualifying countersequence is supplied. The ordinary Lovász theta limit remains open.

**Finite scope.** I reran nine R265–273 checkers, both R274 modes, the R275 and R276 interval checkers, the bound centered-atom script, and the frozen study's Pandoc parse. All 15 outputs matched their recorded bytes. Thirteen numerical runs also matched the saved research JSONL files. The atom script matched its scratch output. R274's binary64 controls are diagnostics. The R276 1024-bit Arb/Acb run is an exact-input outward check for seven orbit/parameter choices. It shares the investigator's cap and generator helpers with earlier rounds. To check that dependence, a separate 768-bit Arb calculation below uses a direct cosine sum, even-coordinate real matrix multiplication with physical multiplicities, and an affine cap equation. It imports no investigator checker. Every saved R276 score component at both parameter choices overlapped its independently computed ball of radius below \(10^{-55}\). [Frozen interval controls](paley-276-signed-depth-band-comparison-interval.jsonl) · [Study checker](paley-276-signed-depth-band-comparison-check.py)

| \(p,\eta\) | \(D\) at \(M=2\) | \(D_{\rm occ}\) | Removed gain | Removed excess | Warm (11) |
|---|---:|---:|---:|---:|---:|
| \(13,3/1000\) | .348882 | .115941 | .068418 | .164523 | .034354 |
| \(53,119/1000\) | .299068 | .247184 | .022091 | .029792 | .034862 |
| \(97,1/200\) | .293973 | .270995 | 0 | .022978 | .105482 |
| \(181,119/1000\) | .066050 | .066050 | 0 | 0 | −.090722 |
| \(389,1/200\) | .373339 | .373339 | 0 | 0 | .284754 |
| \(2069,1/200\) | .336650 | .337206 | 0 | −.000556 | .215714 |
| \(53,1\) | 0 | 0 | 0 | 0 | 0 |

At \(2069\) both charged physical sites satisfy \(P_i>d_i\), hence \(V_{\rm use}=V\simeq4.37964005\cdot10^{-5}\). At \(181\) the warm and original finite scores have opposite signs. At \(13,M=1\) there is no retained forcing and the strict upper cut contributes about \(+.122371\). The \(53,\eta=1\) row has the zero receiver. The optional rectangle spot checks delete one of \(4,10,18\) even-representative pairs at \(53,97,181\), respectively. Direct outward evaluation at \(97\) gives \(-0.20502721480881987246\) to the digits shown, rounding to **−.20502721** at eight places. The note prints −.20502722. The difference affects the last displayed digit only. All three deleted pairings are negative, and the geometric bound and surviving products agree. These checks do not establish the asymptotic size of an unpaid score. R273's positive-contraction atom models obstruct implications between sufficient spectral tests. They do not provide actual prime orbits or evidence of failure of (11).

**Launch and independence.** The pre-dispatch snapshot at 17:14:10.426263 UTC on 2026-11-29 selects only the signed-depth-band call. Its text identifies **cand:delayed-window-negative-tail**, its structured per-call candidate list is empty, and the dependency assessment records no active sibling. The rectangle note is bound input to this same comparison. Timing or overlap of unassessed alternatives is unknown. The mission export alone supplies no launch evidence. [Before snapshot](../coordination/shared-obligations/round-276-before.json) · [Dependency assessment](../coordination/drafts/round-276-dependency-assessment.json)

| Stage on 2026-11-29 UTC | CLI thread | Rollout task start | Rollout task complete |
|---|---|---|---|
| Study | 01a2284c-f15e-7a21-a3c3-04da319f4551 | 17:14:22.473 | 17:28:33.303 |
| Zero-tool blind assessment | 01a2285a-6d4d-79c0-a576-fe9ca692fed5 | 17:29:05.990 | 17:30:14.197 |
| Detailed resume | same blind thread | 17:30:28.248 | outside this turn's receipt |

The study and blind CLI streams each have a matching rollout session, delivered prompt, task boundaries, final message and zero exit. The blind prompt contained the frozen report and the specified mathematical excerpt of R275. Its first turn has one assistant answer and zero tool calls or returns. Startup CLI diagnostics do not represent actions by that turn. The study and review threads differ from each other and from the coordinator. The resume's own turn context, for turn **01a2285b-b40f-78a2-a739-020d45d66476**, records **gpt-6.2-astra, high**. Its start follows blind completion by 14.051 seconds. The mathematical reports alone do not establish this chronology. [Frozen blind answer](../coordination/drafts/round-276-blind-assessment.md) · [Bound inflight record](../coordination/round-276-inflight.json)

| Bound item | SHA-256 |
|---|---|
| R276 final study | db6e827342f38198c941b4aa00f9ea07743a48c91cc4e249b57804eedc507581 |
| Study checker | f8948a92e68cd9914f49ae33bf7304c43435578aa1ab0415e0333ec1df0b20c3 |
| Study intervals | cf9878145d4f06f56e01969cfe826de673a4213a0cb5b6d22beb897b9ec1640f |
| Frozen pre-archive inflight | f51b618aafad1b19bdf596a25d48db68b673004815ed005ba98f8d38d0314fc9 |
| Frozen blind answer | 8125e5c872fb29c04a1bfb42577f36c55b6a2b9e509c266be5cb235a3e0a6eaa |

All 193 copied mathematical inputs matched the resume inventory. Both mission documents and their 16 referenced inputs were checked. The live blind stage equalled the frozen pre-archive stage at audit time. The receipt check permits exactly the added named archive reference on later replays and requires both its recorded SHA-256 and file bytes to equal the frozen answer. It checks the live resume separately.

### Running the checks

Run this command from the isolate. It validates strict UTF-8, control bytes, fenced blocks, ordered math delimiters and Pandoc math nodes. It executes each Python block in a fresh repository virtual-environment process with bytecode writes disabled.

~~~sh
/Users/lyuyuwei/Paley/.venv/bin/python -I -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import json, os, re, subprocess, sys

path = Path('audit-276.md')
data = path.read_bytes()
text = data.decode('utf-8', 'strict')
assert data.endswith(b'\n') and all(b>=32 or b in (9,10) for b in data)
assert text.count('## Verdict\n')==text.count('## Receipts, dependence and ranked next test\n')==1
fence = re.compile(r'^~~~(sh|python)\n(.*?)^~~~$', re.M | re.S)
blocks = fence.findall(text)
assert [kind for kind,_ in blocks]==['sh','python','python','python']
prose = fence.sub('', text)
assert '~~~' not in prose
opens = {'\\(':'\\)', '\\[':'\\]'}
stack = []
count = {'InlineMath':0,'DisplayMath':0}
for token in re.findall(r'\\[()[\]]', prose):
    if token in opens:
        assert not stack
        stack.append(opens[token])
        count['InlineMath' if token=='\\(' else 'DisplayMath']+=1
    else:
        assert stack.pop()==token
assert not stack and all(count.values())
ast = json.loads(subprocess.check_output(['pandoc','-f','markdown+tex_math_single_backslash',
                                          '-t','json',str(path)]))
def walk(obj):
    if isinstance(obj,dict):
        if obj.get('t')=='Math':
            yield obj['c'][0]['t']
        for child in obj.values():
            yield from walk(child)
    if isinstance(obj,list):
        for child in obj:
            yield from walk(child)
nodes=list(walk(ast))
assert all(nodes.count(k)==n for k,n in count.items())
env=dict(os.environ, OPENBLAS_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
for kind,source in blocks:
    if kind=='python':
        subprocess.run([sys.executable,'-I','-B','-'],input=source.encode(),env=env,check=True)
print('verified',count,sha256(data).hexdigest())
PY
~~~

#### 1. Execution provenance and blind-stage immutability

~~~python
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import json, re

repo = Path('/Users/lyuyuwei/Paley')
name = Path('coordination/round-276-inflight.json')
def bound(ref, root=Path.cwd()):
    data = (root/ref['path']).read_bytes()
    assert sha256(data).hexdigest() == ref['sha256'], ref['path']
    return data
def lines(path):
    return [json.loads(s) for s in Path(path).read_bytes().splitlines() if s.strip()]
def tagged(row, tag):
    return row['type'] == 'event_msg' and row['payload']['type'] == tag
def user_text(span):
    return [c['text'] for r in span if r['type'] == 'response_item'
            and r['payload'].get('role') == 'user' for c in r['payload']['content'] if 'text' in c]
stamp = lambda s: datetime.fromisoformat(s).timestamp()
assert sha256(name.read_bytes()).hexdigest() == 'f51b618aafad1b19bdf596a25d48db68b673004815ed005ba98f8d38d0314fc9'
frozen = json.loads(name.read_bytes())
live = json.loads((repo/name).read_bytes())
lane, = frozen['lanes']
review = frozen['independent_review']
current = live['independent_review']
assert live['lanes'] == [lane] and current['codex_thread_id'] == review['codex_thread_id']
refs = current['math_inputs']
assert len(refs) == len({r['path'] for r in refs}) == 193
for ref in refs:
    bound(ref)
blind = review['blind_stage']
prefix = bound(blind['frozen_prefix'])
assert prefix == Path('blind-assessment.md').read_bytes()
before, after = blind, current['blind_stage'].copy()
assert 'archived_report' not in before
if 'archived_report' in after:
    archive = after.pop('archived_report')
    assert archive == dict(path='coordination/drafts/round-276-blind-assessment.md',
                           sha256=before['frozen_prefix']['sha256'])
    assert bound(archive, repo) == prefix
assert before == after
dispatch = json.loads(Path('../dispatch.json').read_bytes())
assert dispatch['call'] == lane['call_id']
for key in ('coordinator','accepted_checkpoint','shared_obligations_before',
            'pre_dispatch_dependency_assessment','preserved_hold','unreviewed_coordinator_calculation'):
    assert dispatch[key] == frozen[key]
    bound(frozen[key])
assert dispatch['supplements'] == frozen['supplements']
for ref in frozen['supplements']:
    bound(ref)
snap = json.loads(bound(frozen['shared_obligations_before']))
assert snap['call_ids'] == [lane['call_id']]
assert stamp(snap['captured_at_utc']) < lane['requested_utc_epoch']
references = {}
for key in ('mission','brief'):
    assert lane[key] == dispatch[key]
    doc = bound(lane[key])
    assert doc.strip() in bound(lane['prompt'])
    for path, digest in re.findall(rb'^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$', doc, re.M):
        references[path.decode()] = digest.decode()
references[frozen['coordinator']['path']] = frozen['coordinator']['sha256']
assert len(references) == 16
for path, digest in references.items():
    bound(dict(path=path, sha256=digest))
baseline = Path('research/gpt-independent-audit-275.md').read_text().split(
    '\n### Class, receiver and the R274 starting score',1)[1].split(
    '\n## Receipts, dependence and ranked next test',1)[0]
def redact(text):
    return '\n'.join(s for s in text.splitlines() if not s.lower().startswith(
        ('author:', 'thread:', 'coordinator:', 'agent research assessment')))
expected = redact(bound(lane['report']).decode())+'\n\n--- Mathematical baseline ---\n\n'+redact(baseline)+'\n'
assert bound(blind['prompt']).decode().split('--- New study ---\n\n',1)[1] == expected
ids = [lane['codex_thread_id'], review['codex_thread_id']]
assert len(set(ids+[frozen['coordinator_chat']])) == 3
for label, stage, sid in zip(('study','blind'),(lane,blind),ids,strict=True):
    eventref = stage['final_events' if label == 'study' else 'events']
    assert bound(eventref) == Path(stage['events_local']).read_bytes()
    cli = lines(stage['events_local'])
    assert [e['thread_id'] for e in cli if e['type']=='thread.started'] == [sid]
    assert cli[-1]['type']=='turn.completed' and Path('../'+label+'.exit').read_text().strip()=='0'
    log = lines(stage['rollout_local'])
    assert log[0]['type']=='session_meta' and log[0]['payload']['id']==sid
    start = next(i for i,r in enumerate(log) if tagged(r,'task_started'))
    turn = log[start]['payload']['turn_id']
    end = next(i for i,r in enumerate(log) if tagged(r,'task_complete') and r['payload']['turn_id']==turn)
    span = log[start:end+1]
    a,b = span[0]['timestamp'],span[-1]['timestamp']
    assert (a,b) == ((stage['actual_started_utc'],stage['actual_completed_utc']) if label=='study'
                     else (stage['started_utc'],stage['completed_utc']))
    assert stage['requested_utc_epoch'] <= stage['thread_started_observed_utc_epoch'] < stamp(a) < stamp(b)
    assert bound(stage['prompt']).decode() in user_text(span)
    messages = [r['item']['text'] for r in cli if r['type']=='item.completed'
                and r['item']['type']=='agent_message']
    assert messages[-1] == span[-1]['payload']['last_agent_message']
    if label == 'study':
        for ref in [lane['report'], *lane['output_artifacts']]:
            bound(ref)
            assert ref['sha256'] in messages[-1]
    else:
        assert len(messages)==1 and (messages[0].rstrip()+'\n').encode() == prefix
        assert {r['item']['type'] for r in cli if r['type'].startswith('item.')} <= {'error','agent_message'}
        assert {r['payload']['type'] for r in span if r['type']=='response_item'} <= {
            'message','reasoning','additional_tools'}
    print(label,sid,a,b)
assert stamp(lane['actual_completed_utc']) < blind['requested_utc_epoch']
resume = '01a2285b-b40f-78a2-a739-020d45d66476'
ctx, = [r['payload'] for r in log if r['type']=='turn_context' and r['payload']['turn_id']==resume]
start, = [r for r in log if tagged(r,'task_started') and r['payload']['turn_id']==resume]
math = current['math_stage']
assert [r['thread_id'] for r in lines(math['events_local']) if r['type']=='thread.started'] == [ids[1]]
assert bound(math['prompt']).decode().strip() in [s.strip() for s in user_text(log[end+1:])]
assert stamp(blind['completed_utc']) < math['requested_utc_epoch'] <= math['thread_started_observed_utc_epoch'] < stamp(start['timestamp'])
assert Path(ctx['cwd']).resolve() == Path.cwd()
assert (ctx['model'],ctx['effort']) == ('gpt-6.2-astra','high')
print('resume',resume,start['timestamp'],ctx['model'],ctx['effort'])
~~~

#### 2. Frozen numerical outputs and study format replay

~~~python
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import json, os, subprocess, sys

root = Path.cwd()
receipt = Path('../coordinator-study-replays.json').read_bytes()
assert sha256(receipt).hexdigest() == '50f3c49763b82b4e270b579a1e3c3d9a386e3d50ea57b5d79610f74830bb7e57'
jobs = json.loads(receipt)
names = {f'inherited-{i}' for i in range(265,274)} | {
    'inherited-274-prime','inherited-274-interval','inherited-275-interval',
    'bound-draft-atoms','interval','pandoc'}
assert len(jobs) == len(names) and {r['name'] for r in jobs} == names
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONPATH=str(root/'python'),
           OPENBLAS_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
def reproduce(row):
    cmd, = row['commands']
    assert row['exit_code'] == 0
    if row['name'] != 'pandoc':
        assert cmd[:2] == ['.venv/bin/python','-B'] and Path(cmd[2]).is_file()
        cmd = [sys.executable, *cmd[1:]]
    result = subprocess.run(cmd, cwd=root, env=env, capture_output=True, check=True)
    data = result.stdout
    for key in ('output','frozen_reference'):
        if key in row:
            ref = row[key]
            assert data == Path(ref['path']).read_bytes()
            assert sha256(data).hexdigest() == ref['sha256']
    if row['name'] == 'pandoc':
        assert json.loads(data)['blocks'] and b'"Math"' in data
    return row['name'], sha256(data).hexdigest()
with ThreadPoolExecutor(max_workers=3) as pool:
    for name, digest in pool.map(reproduce, jobs):
        print(name, digest, flush=True)
~~~

#### 3. Independent physical orbit, transport, sitewise debit and rectangle checks

The even representatives have multiplicity two except at zero and the antipode. The kernel below resolves its symbol with an integer residue set and forms the real cosine column directly. Comparisons use outward balls. Midpoints only order candidate cap levels or select a candidate largest gap, followed by interval tests. Output comparisons require overlap with each saved decimal enclosure.

~~~python
from pathlib import Path
from fractions import Fraction
from math import isqrt
import json
import numpy as np
from flint import arb, arb_mat, ctx

ctx.prec = 768
Z = arb(0)
def vec(seq):
    return np.asarray(list(seq), dtype=object)
def gt(x, y):
    if x > y:
        return True
    assert x <= y, (x,y)
    return False
def pos(x):
    return x.max(Z)
def same(x,y):
    d = x-y
    assert d.contains(0) and abs(d) < arb('1e-55'), d
def enclosed(x, text):
    assert x.rad() < arb('1e-55') and arb(text).overlaps(x), (x,text)
def check(row):
    p,T = row['p'],row['T']
    n = (p-1)//2
    assert (T-1)**3 < n <= T**3
    a,b = isqrt(T),4*T
    l = a+1
    G, rt = arb(T+2).log(), arb(T).sqrt()
    eta = Fraction(row['eta'])
    theta = arb(eta.numerator)*(b-a)/(eta.denominator*arb(n).sqrt())
    g = next(s for s in range(2,p) if len({pow(s,k,p) for k in range(p-1)}) == p-1)
    squares = {k*k%p for k in range(1,p)}
    args = [(1-pow(g,2*k,p))%p for k in range(n)]
    sym = [0 if t==0 else 1 if t in squares else -1 for t in args]
    reps = range(n//2+1)
    mult = vec(1 if i in (0,n//2) else 2 for i in reps)
    cos = [(2*arb.pi()*i/n).cos() for i in range(n)]
    col = [sum((s*cos[(h*k)%n] for k,s in enumerate(sym)),Z)/n for h in reps]
    def entry(d):
        return col[min(d%n,(-d)%n)]
    mat = arb_mat([[entry(i-j)+(entry(i+j) if mult[j]==2 else Z) for j in reps] for i in reps])
    def K(f):
        return vec((mat*arb_mat(len(reps),1,list(f))).entries())
    def dot(f,h):
        return sum(mult*f*h,Z)
    def mean(f):
        return sum(mult*f,Z)/n
    def minus(f):
        return (f-mean(f)-K(f))/2
    def plus(f):
        return (f-mean(f)+K(f))/2
    def norm(f):
        return dot(f,f).nonnegative_part().sqrt()
    def orbit(bulk):
        state = vec(Z for _ in reps)
        history,positive,negative = [],[],[]
        for t in range(b+2):
            f = vec((y*y+4*(bulk if i else 1)).sqrt() if bulk>0 or i==0 else abs(y)
                    for i,y in enumerate(state))
            history.append(state)
            positive.append((f+state)/2)
            negative.append((f-state)/2)
            if bulk==0:
                positive[-1][1:] = vec(pos(s) for s in state[1:])
                negative[-1][1:] = vec(pos(-s) for s in state[1:])
            state = (state+K(f))/2
        return np.array(history),np.array(positive),np.array(negative)
    x,C,A = orbit(Z)
    z,c,_ = orbit(arb(1)/(n*T))
    cold,omega = C[l:b].sum(axis=0),c[l:b].sum(axis=0)
    r = -x[b]
    gap = r-vec(map(abs,x[a]))-omega-theta
    sites = [i for i in reps if i and gt(gap[i],Z)]
    assert sum(mult[i] for i in sites)==row['hinge_sites']
    assert all(x[t,i]<0 and cold[i]==0 for i in sites for t in range(l,b))
    hinge = vec(gap[i] if i in sites else Z for i in reps)
    H = norm(hinge)
    v = hinge/H if sites else hinge
    Vsite = vec(Z for _ in reps)
    lag = int((rt/G).floor().unique_fmpz())
    win = max(1,int((rt/G**3).floor().unique_fmpz()))
    for i in sites:
        for t in range(l,b-lag):
            if gt(G**2*r[i]/rt,abs(x[t,i])) and gt(r[i]/G,sum(abs(q) for q in x[t:t+win,i])/win):
                Vsite[i] += v[i]*pos(z[t,i])
    V = sum(mult*Vsite,Z)
    enclosed(V,row['V'])
    flat = arb(n).sqrt()*max(abs(q).upper() for q in col).union(max(abs(q).lower() for q in col))
    t0 = 1/(T*G**2)
    t1 = t0.max(2*flat*dot(A[b],A[b])/(theta*arb(n).sqrt()))
    u2 = vec(q if gt(q,t1) else Z for q in A[b])
    u1 = vec(q if gt(q,t0) and not gt(q,t1) else Z for q in A[b])
    u0 = A[b]-u1-u2
    diff = u1-A[a]
    E = vec(pos(-q) for q in diff)
    budget = theta*arb(n).sqrt()/(4*flat)
    s = Z
    if gt(sum(mult*E,Z),budget):
        order = sorted(reps,key=lambda i:float(E[i].mid()),reverse=True)
        total,weight = Z,0
        for j,i in enumerate(order):
            total += mult[i]*E[i]
            weight += mult[i]
            s = (total-budget)/weight
            if j+1==len(order) or s>E[order[j+1]]:
                assert s>0 and E[i]>s
                assert all(E[h]>s for h in order[:j+1])
                assert all(E[h]<=s for h in order[j+1:])
                break
    B = vec(pos(q-s) for q in E)
    if s>0:
        same(sum(mult*B,Z),budget)
    fg,fe = vec(map(pos,diff)),vec(q.min(s) for q in E)
    F = fg-fe
    net = theta+K(u2-B)
    enclosed(dot(net,v),row['theta_net'])
    weight = vec(r[i]-abs(x[a,i]) if i in sites else Z for i in reps)
    same(dot(weight,v),H+theta*sum(mult*v,Z)+dot(omega,v))
    combined = C+c
    whole = combined[l:b].mean(axis=0)
    alpha = arb(1).min(rt.sqrt()/(1+norm(whole)))
    enclosed(alpha,row['alpha'])
    U = combined[:a].mean(axis=0)+combined[b-a:b].mean(axis=0)+alpha*whole
    W = a*U
    vel = x[1:]-x[:-1]
    opposite = minus((x[a]+z[a]+x[b]+z[b]-x[b-a]-z[b-a])/a
                     +alpha*(x[b]+z[b]-x[l]-z[l])/(b-l))
    for q in minus(U)+opposite:
        same(q,Z)
    latent = minus(cold)-u0-u2
    corr = mean(A[b]-A[a])+plus(vel[b]-vel[a])-minus(vel[b])
    for q in diff-latent-corr:
        same(q,Z)
    cross = (z[b]-x[b])-(z[l]-x[l])
    for q in minus(cold-omega-cross):
        same(q,Z)
    for record in row['experiments']:
        M = record['M']
        L = arb(1) if M==1 else G**3
        q = a if M==1 else max(1,int((a/G**2).floor().unique_fmpz()))
        prior = A[a-q:a].mean(axis=0)
        removed = [i for i in reps if gt(W[i],L*abs(F[i]))]
        assert sum((mult[i]*fg[i]**2 for i in removed),Z) <= a*dot(A[b],U)/L
        assert sum((mult[i]*fe[i]**2 for i in removed),Z) <= 4*dot(A[a]-prior,A[a]-prior)+2*a*dot(prior,U)/L
        h0 = arb(1)/(M**3*T)
        signed = [Z for _ in range(4)]
        tail = proxy = returned = Z
        y = vec(Z for _ in reps)
        blocks = {}
        for i in sites:
            R,k = theta,0
            while not gt(2*R,r[i]):
                R,k = 2*R,k+1
            blocks.setdefault(k,[]).append(i)
        for k,indices in blocks.items():
            R = theta*2**k
            h = h0.max(M**2/(rt**3*R**2))
            w = vec(v[i] if i in indices else Z for i in reps)
            field = K(w)
            coeff = vec(Z for _ in reps)
            for i in reps:
                amp = abs(F[i])
                if not gt(amp,h0):
                    continue
                if gt(amp,h):
                    tail -= mult[i]*F[i]*field[i]
                    continue
                off = gt(W[i],L*amp)
                j = 2 if off else 0
                signed[j] -= mult[i]*fg[i]*field[i]
                signed[j+1] += mult[i]*fe[i]*field[i]
                if not off:
                    coeff[i] = F[i]/diff[i]
                    proxy -= mult[i]*latent[i].max(-s)*field[i]
            y += coeff*field
            returned += dot(theta+K((1-coeff)*u2-B),w)
        k = minus(y)
        adverse = omega*vec(pos(-t) for t in k)
        used = sum((mult[i]*adverse[i].min(Vsite[i]) for i in reps),Z)
        favorable = dot(omega,vec(map(pos,k)))
        exact = sum(mult*vec(map(pos,adverse-Vsite)),Z)-favorable-(V-used)-returned+dot(u0,y)
        debit = dot(net,v)+V
        occ = signed[0]+signed[1]-debit
        same(returned,dot(net,v)-dot(u2,y))
        same(exact,-dot(omega,k)+dot(u0+u2,y)-debit)
        same(exact-occ,dot(cross,k)+dot(corr,y))
        values = dict(zip(('kept_gain','kept_excess','removed_gain','removed_excess'),signed,strict=True))
        values.update(D=sum(signed)-debit,D_occ=occ,D_transport=proxy-debit,large_change=tail,
                      warm_score=exact,warm_debit_used=used,deep_threshold=returned)
        for key,value in values.items():
            enclosed(value,record[key])
        if p==2069 and M==2:
            active = [i for i in sites if Vsite[i]>0]
            assert sum(mult[i] for i in active)==2 and all(adverse[i]>Vsite[i] for i in active)
            same(used,V)
    if p in (53,97,181) and sites:
        assert len(sites)==1
        bands = {}
        for i in reps:
            if gt(u1[i],Z):
                t,k = t0,0
                while gt(u1[i],2*t):
                    t,k = 2*t,k+1
                bands.setdefault(k,[]).append(i)
        levels = sorted((T*v[i]*(t0*2**k).sqrt(),k) for k in bands for i in sites)
        gaps = [levels[j+1][0]-levels[j][0] for j in range(len(levels)-1)]
        j = max(range(len(gaps)),key=lambda u:float(gaps[u].mid()))
        assert all(j==i or gaps[j]>q for i,q in enumerate(gaps))
        cut = (levels[j][0]+levels[j+1][0])/2
        deleted, kept, count = Z,Z,0
        geometric = Z
        for level,k in levels:
            t = t0*2**k
            donor = vec(u1[i] if i in bands[k] else Z for i in reps)
            value = dot(K(donor),v)
            if gt(level,cut):
                deleted += value
                count += len(bands[k])
                geometric += sum(mult*v,Z)/t.sqrt()
            else:
                kept += value
                assert all(u1[i].sqrt()*v[sites[0]]<=arb(2).sqrt()*cut/T for i in bands[k])
        assert geometric <= T*dot(v,v)/(cut*(1-1/arb(2).sqrt()))
        same(deleted+kept,dot(K(u1),v))
        assert sum(map(len,bands.values()))=={53:4,97:10,181:18}[p] and count==1
        target = {53:'-.42572778',97:'-.20502721',181:'-.20726708'}[p]
        assert abs(deleted-arb(target))<arb('5e-9')
    print(p,row['eta'],len(sites),'even receiver representatives',flush=True)
rows = Path('research/paley-276-signed-depth-band-comparison-interval.jsonl').read_bytes().splitlines()
assert len(rows)==7
for line in rows:
    check(json.loads(line))
~~~
