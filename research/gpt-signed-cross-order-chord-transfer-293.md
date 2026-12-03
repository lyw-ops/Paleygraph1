# R293 · Signed transfer through the physical chord

Independent investigator draft for `cand:delayed-window-negative-tail`. The reference comparison is the [R292 independent audit](gpt-independent-audit-292.md), with its full receiver and both signed backward windows. The eight supplied coordinator, checkpoint and research digests match.

**Result.** There is a cutoff containing every bank readout that is invariant under adding a whole subgroup of slope frequencies. This removes the class-periodic part of the real chord from the last crossing exactly, including every spatial order through a growing cutoff at least proportional to \(\log T\). For the remaining order pairs, the constant and linear time moments of the actual chord times the propagated probe recover the original signed transfer to \(O_M(1+N/G)\). The sign of these moments against the pooled credit remains open.

## Decision class

Use genuine primes \(p\equiv1\pmod4\), counting norm, \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ N=T^{1/4},\ G=\log(2+T)\). Fix \(\eta,\varepsilon>0\) and \(0<c_*\le C_*<\infty\). Both orbits start at zero under the genuine midpoint map with common unit mark and bulk weights zero and \(1/(nT)\), respectively. Impose \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\) and the R287 off-mark hinge \(H\ge\varepsilon N\). Here \(a_0=\lfloor\sqrt T\rfloor, b=4T,q=\lfloor a_0/G\rfloor,m=b-q\). All normalized errors are taken on qualifying primes at each sufficiently large fixed \(M\) first.

Write \(P=\mathcal P\) for R292's projection through \(R=\lfloor\sqrt n/(d(n)G^2)\rfloor\), including the constant. Use \(D_s=\operatorname{diag}((x_s+y_s)/(\phi^0(x_s)+\phi^w(y_s)))\), \(L_s=(I+KD_s)/2\), and the full R292 bank readout sequence \(b_j\). Put \(\lambda_b=b_b,\ \lambda_s=b_s+PL_s^*\lambda_{s+1},\ k_s=K\lambda_{s+1}\). The real high-space field \(h_s=(I-P)D_s k_s/2\) has \(\sum_s\|h_s\|^2\le B_0^2\), \(B_0=\sum_j\|b_j\|=O_M(1)\), by projected midpoint loss. The quantity under study is \(\sum_{s<b}\langle x_s,h_s\rangle\) with the original comparator credit \(L-e_J[\tau]-\sum_s w_s\).

## Analytic evidence · time resolution of a genuine crossing

Let \(\delta_s=x_{s+1}-x_s\). The cold map \(F=(I+K\phi^0)/2\) is a midpoint with a nonexpansive second operand. The parallelogram identity gives
\[
 \|Fu-Fv\|^2+\|(Fu-u)-(Fv-v)\|^2\le\|u-v\|^2.
\]
The physical cold energy identity, with \(j=\mathbf1/\sqrt n\), is
\[
 \|x_{s+1}\|^2+\|\delta_s\|^2+\tfrac12|j^*\phi^0(x_s)|^2
 =\|x_s\|^2+2.
\]
Here \(K^2=I-jj^*\) and \(\|\phi^0(x_s)\|^2=\|x_s\|^2+4\). In particular \(\|x_j\|^2\le2j\), and nonexpansiveness gives \(\|x_{s+j}-x_s\|\le\sqrt{2j}\). Apply the midpoint inequality to the two times \(s+j,s\) and telescope. For each integer \(j\ge1\),
\[
 \sum_s\|\delta_{s+j}-\delta_s\|^2\le 2j.                 \tag{1}
\]
One can end the sum at any valid time. Starting at \(t\) instead bounds the tail by \(\|x_{t+j}-x_t\|^2\le j^2\|\delta_t\|^2\), since speeds decrease. Also \(\|\delta_t\|\ll(1+t)^{-1/4}\): for \(v_s=(x_{s+j}-x_s)/j\), Jensen and (1) give \(\sum_{s<t}\|\delta_s-v_s\|^2\le j\), whereas \(\|v_s\|\le\sqrt{2/j}\). Average over \(s<t\), use decreasing speeds and take \(j=\max(1,\lfloor\sqrt t\rfloor)\). The same bound follows using only \(s\le t-j\).

Partition the transition indices \(0,\ldots,b-1\) at \(3T,m\) and the activation-window endpoints \(u-d,u\) for \(u=a_0,b\), \(d=\lceil\sqrt T/G^2\rceil\). Subdivide each piece from its left edge into blocks of maximum lengths
\[
 h_0=\max(1,\lfloor T^{1/6}/G^{2/3}\rfloor),\qquad
 h_1=\max(1,\lfloor T^{1/4}/\sqrt G\rfloor)
 \quad\text{before and from }3T\text{ respectively}.
\]
Let \(A\) be orthogonal least squares in time onto affine functions on each block, including the constant on a singleton. All spatial coordinates use the same blocks. For a block of length \(l\ge2\), approximate the trajectory by a line from its first state with slope equal to its mean internal increment. Its squared error is bounded by \(l^2\sum\|\delta_s-\bar\delta\|^2\) over internal increments. Their variance sum equals the sum of squared pair differences divided by \(l-1\). For any disjoint blocks of length at most \(h\) starting from \(t\), the resulting total squared error is at most
\[
 2h\sum_{j=1}^{h}\sum_{s\ge t}\|\delta_{s+j}-\delta_s\|^2
 \ll \min(h^3,h^4\|\delta_t\|^2).
\]
Each ordered positive-lag pair is counted at most once; only valid differences are required. The best affine fit has smaller error. With \(t=0,3T\) on the two pieces this proves \(\|(I-A)x\|_{\ell^2_s\ell^2_i}\ll N/G\). Consequently
\[
 \left|\sum_s H_s-\sum_s\langle x_s,(Ah)_s\rangle\right|
 \le \|(I-A)x\|\,\|h\|\ll_M N/G .                         \tag{2}
\]
This removes the entire part of the actual high-space transfer orthogonal to the constant and linear time moments on these blocks. The two moments are of the **product** of the real chord and the propagated probe. Separate smoothing of those factors has no justification in (2). Cancellation is taken across the full low-order input before the projected loss is used. The same error bound holds with an arbitrary union of exact *high* orders on both sides of the pairing by orthogonality. No such bound for arbitrary separately rectified low-order inputs is used.

## Analytic evidence · a cutoff closed under whole groups of slope frequencies

Write \(E_*=\max(2,\lfloor\sqrt T\rfloor)\), and \(\Lambda_u=\{\gamma:u\gamma=0\bmod n\}\) for \(u\mid n\). A character of raw order \(d\) has order \(d'=d/\gcd(d,u)\) in the cyclic frequency quotient by \(\Lambda_u\). Indeed the intersection of the two cyclic subgroups has order \(\gcd(d,u)\).

Use the following deterministic choice at all sufficiently large primes. Start with \(u=1\) and process the divisors of \(n\) in increasing order. Before processing the first divisor \(d\) for which \(\operatorname{lcm}(u,d)>\lfloor R/E_*\rfloor\), stop. Otherwise set \(u=\operatorname{lcm}(u,d)\) and continue. Let \(C\) be that first excluded divisor minus one. Define
\[
  R_u=\lfloor R/u\rfloor,\qquad
  P_u=\mathbf1_{\{\operatorname{ord}(\xi+\Lambda_u)\le R_u\}}(\text{Fourier modes}).
                                                               \tag{3}
\]
The cap is eventually at least \(T^{1/2}\) since \(d(n)=T^{o(1)}\) and \(n\asymp T^3\). It is smaller than \(n\), so a first exclusion exists. Every divisor of \(n\) at most \(C\) divides \(u\). In particular \(C\gg\log T\): if \(L(j)=\operatorname{lcm}(1,\ldots,j)\), then \(L(2h)/L(h)\) divides \(\binom{2h}{h}\) by the prime-power valuations. Iterating over powers of two and rounding up gives \(L(j)\le 2^{4j}\). One can take \(j=\lfloor(\log_2 T)/8\rfloor\). Every harmonic whose order divides this actual \(u\) is covered simultaneously. The cutoff in order grows even on sequences where only a few divisors of \(n\) lie below it.

Two checks authorize the new cutoff. First \(R_u\ge E_*\), so it contains **every** signed bank readout, including the positive-sector boundaries, for the full growing order list. Second, every quotient frequency has exactly \(u\) lifts and order \(f\) occurs \(\varphi(f)\) times in the quotient:
\[
 \operatorname{rank}P_u
   =u\sum_{f\mid n/u,\ f\le R_u}\varphi(f)
   \le u\,d(n/u)R_u\le d(n)R\le\sqrt n/G^2.                  \tag{4}
\]
This cutoff is in fact contained in the old one, since \(d\le u d'\le R\) on its support. It can move formerly low modes into the high state. The new weights must therefore be propagated again.

Let \(\lambda^u_b=b_b,\ \lambda^u_s=b_s+P_uL_s^*\lambda^u_{s+1}\), \(k^u_s=K\lambda^u_{s+1}\). Keep the **entire physical diagonal** in this propagation. With \(d_s(i)=D_s(i,i)\), put
\[
 c_s^{u}(i)=\frac u n\sum_{j\equiv i\bmod u}d_s(j),\qquad
 h^u_s=\tfrac12(I-P_u)\operatorname{diag}(d_s-c_s^u)k_s^u.
\]
The class mean has spatial Fourier support in \(\Lambda_u\). Multiplication by it only shifts frequencies inside their quotient cosets. Thus \((I-P_u)\operatorname{diag}(c_s^u)P_u=0\) **for each time**, and \(h^u_s=(I-P_u)L_s^*\lambda^u_{s+1}\) exactly. A slope can vary arbitrarily across the \(u\) residue classes and across all times in this identity. Only its variation within a class can supply the last transition. Class-periodic components can still affect the preceding state and the subsequent adjoint.

To compare with the literal R292 statistic, for either projection \(V=P,P_u\) write \(C(V)\) for the signed direct mark plus bulk work against its own adjoint. Telescoping the same \(x_s\) against that adjoint gives
\[
 B_{\mathcal H}=\sum_s\langle x_s,h_s^V\rangle+C(V),\qquad
 \sum_s\langle x_s,h_s-h_s^u\rangle=C(P_u)-C(P).              \tag{5}
\]
In detail \(C(V)=\sum_s[\alpha_s k_s^V(0)+\tfrac12\sum_{i\ne0}\rho_s(i)k_s^V(i)]\), where \(\rho_s=\phi^0(x_s)-D_sx_s\) and \(\alpha_s=\rho_s(0)/2\). Its absolute site-time sum is \(O_M(1+N/G)\) for either \(V\). The bounded mark intercept and (4) give \(O(B_0 b\sqrt{\operatorname{rank}V/n})\) for the mark. R289 bounds \(\sum_{s,i\ne0}\rho_s(i)^2/(1-d_s(i)^2)\) by \(O(1)\); midpoint loss bounds \(\sum_s\|\sqrt{1-D_s^2}\,k_s^V\|^2\le2B_0^2\) and \(\sum_s\|h_s^V\|^2\le B_0^2\). These last two inequalities follow by propagating each injection separately, summing its squared losses, and taking the triangle inequality in space-time. Equation (5) pays the **signed change of the total**. It gives no separate smallness claim for the old periodic component with the old adjoint. Equations (2) and (5) together pay the change to the new moment test for \(O_M(1+N/G)\).

For individual Fourier edges take output \(\beta\) of the low probe and \(\alpha\) of the high cold state. Write \(f,e,v\) for the quotient orders of \(\beta,\alpha,\gamma=\alpha-\beta\), respectively. With the forward transform of the slope normalized by \(1/n\), the summand in \(H_s^u\) is
\[
 \tfrac12\operatorname{Re}
 \big(\overline{\widehat x_s(\alpha)}\,
       \widehat d_s(\alpha-\beta)\,\widehat{k_s^u}(\beta)\big)
\]
using unitary transforms for the other two vectors. All nonzero edges obey
\[
 e>R_u\ge f,\qquad
 \operatorname{lcm}(f,v)=\operatorname{lcm}(f,e)>R_u,qquad
 f> R_u/v.                                                     \tag{6}
\]
Indeed \((\bar\beta,\bar\gamma)\) and \((\bar\beta,\bar\alpha)\) generate the same cyclic subgroup. For a given slope, (6) excludes every low order whose least common multiple with \(v\) stays below or at the cutoff. In particular the whole \(v=1\) slice vanishes, even when the raw slope order is large. The bank's terminal orders need not equal these intermediate low orders. The Fourier expression preserves the signed phase and both Paley signs in \(K\lambda^u\).

## The remaining signed comparison

For each time block \(B\), take its normalized constant and centered-linear profiles \(v_{B,l}\) (constant alone on a singleton). Let \(\Pi_d\) denote the full raw exact-order projection, with \(d'=d/\gcd(d,u)\). Define
\[
 \begin{split}
 X_{B,l,D}&=\sum_{s\in B}v_{B,l}(s)\Pi_D x_s,\\
 Y_{B,l,D,F}&=\sum_{s\in B}v_{B,l}(s)\Pi_D
       \operatorname{diag}(d_s-c_s^u)\Pi_F k_s^u,\\
 \mathcal C_{293}&=\tfrac12\sum_{B,l}
      \sum_{\substack{D\mid n\\D'>R_u}}
      \sum_{\substack{F\mid n\\F'\le R_u}}
          \langle X_{B,l,D},Y_{B,l,D,F}\rangle .
 \end{split}                                                    \tag{7}
\]
The order sums run over divisors of \(n\); each Fourier edge of \(Y\) satisfies (6). The prime on an order means its quotient order. Orthogonality in time identifies (7) with \(\sum_s\langle x_s,(Ah^u)_s\rangle\). By (2), (4) and (5),
\[
 \big|\textstyle\sum_s H_s-\mathcal C_{293}\big|\ll_M 1+N/G.
                                                                  \tag{8}
\]
This is a two-sided bound at the original counting scale. A decision-size bank flux in the original cutoff must survive in the **signed sum of these two moments** of the within-class chord, at the indicated crossing orders. It need not concentrate in one order pair or one block. Rapid terms can be large on individual edges whose sum cancels. There is no estimate here on the share of absolute spectral mass removed.

**One ranked next estimate.** On the unchanged qualifying class, determine the upper bound
\[
 \limsup_{M\to\infty}\limsup_{p\to\infty,\ p\ {\rm qualifying}}
 \frac{[\mathcal C_{293}-(L-e_J[\tau]-\sum_{s<b}w_s)]_+}{N}=0.   \tag{9}
\]
The first unpaid scalar is the contraction of the actual blockwise constant and linear chord-probe moments in (7) with the corresponding high-state moments. Neither the subgroup identity nor the temporal loss bounds its sign relative to the common-source credit. The reduction retains both earlier excursions in \(x_s\) and all intervening confined mixing in \(k_s^u\). In particular, the late blocks contribute even though \(w_s=0\) there.

### Endpoints, common source and return to the donor

The following are the operands of (7)–(9). With \(I=(a_0,b)\cap\mathbb Z\), the original receiver is \(v=g/H\), where off the mark \(g=[-x_b-|x_{a_0}|-\sum_I c_s-\theta]_+\), \(g(0)=0\), \(c_s=(\phi^w(y_s)+y_s)/2\), and \(\theta=\eta(b-a_0)/\sqrt n\). Put \(S=\operatorname{supp}v\), \(r_i=-x_b(i)\) there. Keep the R283 mask \(a=\mathbf1_E m_0\), the \(W\le M^3|U|\) and \(M^{-3}/T<s'\le M/(4\sqrt T)\) cuts, even lift, coefficient and displacement Schur cuts. Use \(B_f=[1,\lfloor q/4\rfloor], B_h=[\lceil3q/4\rceil,q]\) on integer lags, \(f=\mathbb E_{j\in B_f}a(x_{a_0-j}-x_{b-j})\), and the original selector \(\nu_i=v_i/\max(g_i+\pi_i,z_i)\) on \(S\cap\{z_i>0\}\), zero elsewhere. The complementary probe is \(\xi_c=(Q_--P_\Lambda)aKt\), \(t=\nu Kf\), using the full bank. Only the bank calculation takes \(\tau=t\mathbf1_{\theta<r\le G\sqrt k\,\theta}\), with \(U=A_b-A_{a_0},a,J'\) frozen and \(A_s=(\phi^0(x_s)-x_s)/2\). The signed spatial correction uses the recomputed coefficient:
\[
 e_J[\tau]=-\langle I_{J'}(I_{J'}^*Q_-I_{J'})^{-1}I_{J'}^*Q_-(aK\tau),P_\sharp U\rangle .
\]
For \(k=0\) the endpoint bank and Gram correction vanish. For \(k>0\) both original variance/load tests \(>1/(kG^2)\) select the R291 classes of the prescribed residual orders. With the centered weights \(\omega_{e,c}=\sum_{i\equiv c(e)}(a_i-\bar a_{e,c})(K\tau)_i\) and the selected class lifts \(h_e=(e/n)\sum_{c\,\mathrm{selected}}\omega_{e,c}\mathbf1_c\), use \(g_\pm=\sum_eP_e^\pm h_e\). For **any** sequence of states \(z\), the bank injections used throughout satisfy
\[
 \sum_j\langle b_j,z_j\rangle
 =\sum_{t\in\{a_0,b\}}\epsilon_t\left[
  d^{-1}\sum_{j=t-d+1}^t\langle g_-,z_j\rangle+
  d^{-1}\langle g_+,z_t-z_{t-d}\rangle\right],
 \qquad (\epsilon_{a_0},\epsilon_b)=(+1,-1).
\]
Thus \(B_{\mathcal H}=\sum_j\langle b_j,x_j\rangle\) reads both original backward activation windows with their successor and boundary lenses. Their weights are propagated at the original times before any time moments are formed.

For the uncompressed comparator use \(F_0=0,\ F_{s+1}=L_sF_s+\mathbf1_{s<m}\alpha_sKe_0\) and R291's maximal row comparator \(j^*\). Then \(-\langle F_b,j^*\rangle=\Theta+V-L\) with \(0\le L\le\|[F_b-x_b]_+\|^2/(4H)=O_\varepsilon(N/G)\). The full \(\mu\) propagates \(u_a\) at \(a_0\), \(u_b+j^*\) at \(b\), and \(+\xi_c,-\xi_c\) with weight \(1/|B_h|\) at each \(a_0-j,b-j\). Here \(u_a=-N_{a_0}l_B, u_b=N_bl_D\) are the original clipped-prefix and signed deep-rectangle probes. With \(w_s=\mathbf1_{s<m}\alpha_s(K\mu_{s+1})(0)\), the exact pooled work is \(\sum_s w_s-L\). In the adjusted form the prefix has \(j^*\), the interior \(j^*-h\); the original warm match is taken once. In particular (8) makes no allowance by taking absolute values of these marked works.

The common-source version survives the change of cutoff as well. If \(\lambda^{\rm all}\) is the full bank adjoint, \(\lambda^{\rm all}-\lambda^u\) propagates the injections \(+h_s^u\) with full \(L_s^*\). Consequently \(\sum_s\langle F_s,h_s^u\rangle=\sum_{s<m}\alpha_s[K(\lambda_{s+1}^{\rm all}-\lambda^u_{s+1})](0)\). Restoring \(x\) costs \(O_M(1+\sqrt q)\) on the **summed** identity by the two bulk estimates and the marked square-sum loss on the suffix for both adjoints, as in R292. Pre-\(m\) sources can feed a post-\(m\) crossing. Nothing in (7) removes this part.

By (8) and the audited R292 comparison, (9) is equivalent to R287 (7). The R291 bank comparison adds \(O_M(1+N/G+\sqrt{k}\,T^{-1/4})\); the previous endpoint, lag, depth and suffix errors are \(O(1+N/\sqrt G)+O_M(N/G)\), all subscale in the prescribed limit order. The signed adjustment for receiver trimming remains \(-D_\Delta\) in the complementary score. The original numerator is
\[
 [\,+U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C} b_{d(y)}(y)\,dy-P_M^*\,]_+ .
\]
It charges \(P_M^*=\sum_{i\in S}v_i\pi_i=\Theta+V-\langle A_{a_0},l_B\rangle+\langle A_b,l_D\rangle\) once, including the strict warm suffix, depth and forward-mean gates and all deep or trimmed rows. Write \(Z_{287}\) for the signed crossing and quotient sum before price. Restoring the original heights adds \(E_{\rm few}+E_{287}\) with both signs intact. In \(X_\Xi-P_M^*-\mathcal V-2(Z_{287}-P_M^*)\) their coefficients are \(+2,+2\). The full slack \(\mathcal V=\sum_Sv_i(( [z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+)\) includes zero and negative rows with their price. The inherited comparison to \(H\), activity or matched signed activity, pre-\(3T\) drift, the signed first rectangle and its matched payments, and both exterior Schur legs and Gram cuts keep their original hypotheses. [R292 audit](gpt-independent-audit-292.md) · [R291 audit](gpt-independent-audit-291.md) · [R287 transfer](gpt-signed-high-component-crossings-287.md)

## Bounded replay and evidence scope

**Exact evidence.** The checker enumerated 407,818 quotient-order triples across cyclic groups of sizes 2 through 100, checked coset closure and the rank bound on the fixture cutoffs, and verified the affine moment identities in rational arithmetic for block lengths 1 through 16. In a separate static prime check, \(p=2^{64}-2^{32}+1\) passes Lucas's primality criterion with base 7 and the complete factorization of \(p-1\). Here \(T=2^{21}, E_*=1448, R=13997, u=6, R_u=2332\). Exact totient counts give old and new ranks 102400 and 55296. Every order through \(E_*\) remains present. Order 4 is the first excluded from the subgroup construction, while the subgroup also absorbs order 6. For this check only the floor defining \(R\) needs an outward real enclosure. No orbit or qualification was tested at this prime.

**Interval evidence.** The 1024-bit Arb replay used the R292 physical \(p=181,n=90,T=5,M=2,\eta=119/1000\) fixture. The illustrative lag blocks are \(\{1\},\{2\}\), both endpoint windows have length 2, and the marked drive stops at \(m=18\). The prescribed finite bank has zero shallow load and Gram correction. The following rows use the separate enlarged bank with one retained class \((2,1)\), always with the original full complementary probe. The finite cutoffs exercise the identities; the asymptotic rank budget at this prime would not allow these illustrative spaces.

| Finite projection | Rank | Signed high-to-low sum | Part from the parity slope | Late entry, summed at \(s\ge m\) |
|---|---:|---:|---:|---:|
| Raw orders through 10, R292 control | 20 | +0.00339260963232 | −0.00031390253536 | +0.00214298775721 |
| Raw orders through 20 | 34 | +0.00380402575754 | −0.00025879973612 | +0.00194866127563 |
| Quotient by the order-two subgroup, quotient orders through 10 | 26 | +0.00236162359556 | exact zero | +0.00062419915438 |

The table rounds outward-verified values for display. In the first two rows the parity component passes through just the order pair \((D,F)=(18,9)\) or \((30,15)\), respectively. The checker reconstructed its signed work from that pair. In the last row the actual two-class mean has zero off-block field at **every** transition. The second and third rows realize the nesting of (3) with illustrative raw cutoff 20. The direct and bulk changes in (5) restore the same retained window \(+0.00059597183672\) in all three cases. The enlarged Gram is \(-0.00053642703063\). The comparator has \(L=0\) and \(-0.271580<\sum w_s-L<-0.271577\) on this timing. The old parity work is strictly nonzero, so interpreting (5) as an unchanged-adjoint componentwise deletion would already give a false finite identity.

For a nontrivial time-moment check on this small fixture we used block ends \(0,2,6,10,14,15,18,20\), an illustrative maximum length four. The quotient row gives moment contribution \(+0.00236223012285\) and signed remainder \(-0.00000060652729\). The checker independently paired the affine fit of the leakage with the physical state and the residual of the state fit with the full leakage. Their sum recovered the original flux. It also checked (1) at all 19 nonzero lags with overlapping increments. Equality residuals must enclose zero with absolute upper bound below \(10^{-50}\). The temporal rate and the growing subgroup exclusion in (8) are analytic.

**Floating-point evidence.** No float trajectory or floating-point sign test enters the result.

**Model evidence.** No synthetic multiplier or free high state was used. The large-prime calculation concerns cutoff geometry only. The nonzero small-prime calculation changes the order bank and uses illustrative timings.

Run from the repository root. The first command uses standard Python only. The second also replays the R292 checker and its independent forward reconstruction before checking the new identities.

~~~sh
python3 -B research/paley-293-signed-cross-order-chord-transfer-check.py
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-293-signed-cross-order-chord-transfer-check.py --interval
pandoc -f markdown+tex_math_single_backslash -t json research/gpt-signed-cross-order-chord-transfer-293.md > /dev/null
~~~

## Verdict

**Supported as a localized signed bound.** Up to \(O_M(1+N_T/G)\) in the original weighted transfer, a decision-scale contribution requires a change of quotient order obeying (6), driven by the within-class variation of the actual chord and visible in the two time moments (7). The class-periodic last transition vanishes exactly in the new cutoff, and the time-moment deletion also applies to the literal R292 cutoff. The unresolved step is (9), the signed comparison with the actual pooled credit. R287 (7), existence of a cofinal qualifying family, growing energy, ordered Jacobi and the ordinary prime theta limit remain open.
