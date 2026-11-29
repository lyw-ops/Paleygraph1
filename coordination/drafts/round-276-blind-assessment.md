**R276 establishes a reduction of the R275 critical first tail. The tail remains open.** The two signed donor removals have subcritical cost even after the depth-dependent cuts. The surviving score admits both the projected cold representation (10) and the warm representation (11). Neither representation proves that its normalized positive part vanishes. Neither displayed alternative spends the original absolute prefix twice.

### 1. Donor occupation and endpoint identities

The comparison requires genuine primes \(p\equiv1\bmod4\), fixed \(\eta>0\), and fixed lower and upper constants in \(\|x_b\|^2\asymp\sqrt T\). It uses the actual Paley convolution, counting norms, both zero starts, the common unit soft mark, and the cold and warm bulk floors \(0\) and \(1/(nT)\). The receiver throughout is the original off-mark hinge
\[
g=[-x_b-|x_a|-\Omega-\theta]_+,\qquad g(0)=0,
\]
with \(v=g/\|g\|\) when nonzero and \(v=0\) otherwise. Each \(w_R\) is a restriction of this \(v\) with its original normalization.

The midpoint gives \(Q_+A_t=Q_+\delta_t\), \(Q_-C_t=-Q_-\delta_t\), and \(j^*A_t=j^*C_t=\mu_t\), including at the soft mark. In particular,
\[
Q_-(A_{t+1}-A_t)=Q_-C_{t+1}.
\]
Summing from \(a\) to \(b-1\) produces one extra row \(C_b\) beyond \(C_I^0=\sum_{a<t<b}C_t\). It contributes **\(-Q_-\delta_b\)**. Thus, with \(X=Q_-C_I^0-u_0-u_2\), the exact endpoint identity is
\[
u_1-A_a=X+(\mu_b-\mu_a)j+Q_+(\delta_b-\delta_a)-Q_-\delta_b.
\]
The unprojected cold sum vanishes on the hinge because the receiver excludes the mark and \(x_t(i)\le0\) there throughout \(I\). Its projection uses the full row, including the mark and the centering term. Its values on retained donors have no established sign.

The occupation test \(W=aU\) uses positive heights from **both** orbits. The endpoint energy bounds, interval energy sums, and telescoped \(Q_-\) displacements give
\[
\|U\|\ll T^{1/4},\qquad |j^*U|\ll1,\qquad
\|Q_-U\|\ll T^{-1/4},\qquad \alpha\gg T^{-1/4}.
\]
These estimates require only the weaker \(O(\sqrt T)\) bound for the full-window mean before multiplication by \(\alpha\). Overlap among the intervals affects donor selection alone.

### 2. The removal bound survives the depth cuts

On \(W>L|F|\), the removed gain satisfies \(\|f_+\|^2\le a\langle A_b,U\rangle/L\ll a/L\) by the terminal sector and speed bounds. The excess needs a different estimate because \(F_-\le A_a\) can extend outside the terminal middle band. Averaging the last \(q=\lfloor aL^{-2/3}\rfloor\) prefix rows gives \(\|A_a-A'\|\ll\sqrt q\) and \(\langle A',U\rangle\ll L^{1/3}\). Splitting at \(A'=F_-/2\) gives \(\|f_-\|^2\ll q+(a/L)L^{1/3}\ll aL^{-2/3}\). Both arguments apply with the original cap, including \(s=0\).

For \(e=\|f_\pm\|/T^{1/4}\), the genuine post-cut estimate is
\[
\sum_R|\langle K(J_Rf_\pm),w_R\rangle|
\ll T^{1/4}e+
 e^{3/2}\bigl(T^{-3/8}h_0^{-1/2}+T^{1/4}/M\bigr).
\]
The common row above \(h_0\) is tested against a signed disjoint union of receivers. The strict tails above \(h_R\) use the inherited genuine four-shift estimate, the geometric sum of inverse cutoffs, and \(\sum_R R\|w_R\|_1\le\langle r,v\rangle\). Floor blocks share one tail. This justifies absolute values **after each block pairing**. It gives no entrywise absolute-kernel estimate and requires no independence between the orbit-selected donors and receivers.

At \(L=G^3\), the resulting absolute prices are \(O(T^{1/4}G^{-3/2})\) for the gain and \(O(T^{1/4}/G)\) for the excess, for each fixed \(M\) and sufficiently large qualifying primes. The normalized floor-cut term is \(e^{3/2}M^{3/2}T^{-1/8}\), which explains the order of limits. Neither removal uses any threshold or warm debit.

On the surviving bands, the gain enters as \(-KX_+\) and the capped excess as \(+K\min((-X)_+,s)\). Both masks are frozen from the original \(F\). The speed estimate at \(a\) and the restricted norm of \(j\) on \(\{|F|>h_0\}\) bound the replacement error, for either sign, by
\[
O_\eta\!\left(\sqrt G\,[T^{-1/8}+M^3T^{-3/16}]\right)=o(1)
\]
in the **unscaled** score at fixed \(M\). Recomputing the masks from \(X\) would lose this justification.

### 3. Exact threshold, timed warm charge, and prefix accounting

Freezing the true gain or saturation ratio in \(\Gamma_R\) gives \(y=\sum_R\Gamma_RKw_R\) and \(k=Q_-y\). The warm substitution has the exact endpoint correction
\[
Q_-(C_I^0-\Omega)=Q_-[(z_b-x_b)-(z_l-x_l)].
\]
The inherited same-start estimate bounds its pairing with \(y\) by \(O(\sqrt G)\). Thus the warm score has subcritical substitution error, while the following regrouping *within* that score is exact:
\[
B_{\rm th}
=\langle\Theta,v\rangle-\langle u_2,y\rangle
=\sum_R\langle\theta\mathbf1-KB+K[(1-\Gamma_R)u_2],w_R\rangle
\ge \tfrac{\theta}{4}\|v\|_1 .
\]
The peeled field costs at most \(\theta/4\) pointwise and the remaining deep field at most \(\theta/2\). The signed value \(B_{\rm th}\) is the threshold in (11). Substituting its lower bound yields only a sufficient upper test. The shallow return costs \(O(T^{1/4}/\sqrt G)\).

Here \(d_i\) is precisely the original contribution to \(V\), including \(v_i\), the early-time cutoff, and **both strict** instantaneous and forward-average depth tests. With \(P_i=\Omega_i(-k_i)_+\), the amount paid against adverse forcing at its own site is \(V_{\rm use}=\sum_i\min(P_i,d_i)\). Consequently
\[
\mathcal W_M
=\sum_i(P_i-d_i)_+-\langle\Omega,k_+\rangle
 -(V-V_{\rm use})-B_{\rm th}+\langle u_0,y\rangle .
\]
The unused debit must remain. The equality follows from \((P_i-d_i)_+=P_i-\min(P_i,d_i)\), even when the local allocation is zero.

The original absolute prefix \(\langle|x_a|,v\rangle\) was already exchanged for the \(KA_a\) term through the exact prefix identity with error \(e_a=\langle |x_a|+KA_a,v\rangle\). Both R276 representations start from the resulting \(u_1-A_a\). The early occupation in \(W\) only selects sites. In the inherited ledger, \(-Z\) already includes \(-D_v\), hence that same prefix, threshold, and warm occupation. The transfer compares **whole scores through \(H\)**. Adding a separate absolute-prefix payment to either new score or to \(-Z\) would spend it twice. The supplementary fixed-rectangle test is not displayed, so its accounting cannot be independently assessed from these reports.

### 4. Decision and inherited transfer

At each fixed \(M\), both new scores differ from \(D(M,M^{-3}/T)\) by \(o(T^{1/4})\). The baseline comparison through \(S\) therefore gives
\[
\limsup_{p\to\infty}T^{-1/4}|H-\mathcal W_M|\ll_\eta M^{-1},
\]
and likewise for \(D_{\rm tr}(M,G^3)\). The unresolved criterion is exactly
\[
\limsup_{M\to\infty}\ \limsup_{p\to\infty}
 T^{-1/4}[\mathcal W_M]_+=0
\]
on the qualifying prime class. The prime limsup comes first. A positive value in this order would refute the assigned tail. A large individual source, an unsigned occupation, or a positive finite score does not decide it.

The inherited transfer retains the following terms and hypotheses.

- **R273 real shift.** At \(\lambda=G^2/T\), the actual minus bulk includes ties and excludes the mark. Both \(\lambda\langle P_NA_b,R_\lambda v_N\rangle\) and \(-A_b(0)q^*R_\lambda v_N\) remain at that same shift with \(-D_v\) and the \(O(T^{1/4}/G)\) speed error. The ordinary row keeps its zero atom. The surviving ordinary and marked intervals are respectively \([0,G^3/T)\) and \((G/T,G^2/\sqrt T)\). The separate \(1/T\) mark-only route requires \(b_{1/T}\to0\).
- **R272 ledger.** At the original \(r,\tau,\rho,\rho_0\), with the centered terminal operator, minus bulk ties, and true soft marked slope, the compared quantity remains
  \[
  -m\langle B_c(x_L+x_H),P_rv_o\rangle+\mathcal S_{270}
       +Y_s-Y_r-Z-E_v+E_r+\langle x_l,t_r\rangle .
  \]
  Both donor projections follow smoothing and \(B_c\) is the actual central binomial polynomial. The activity premise is \(m\|Y\|=o(T^{1/4})\) or the matching signed smooth scalar payment. Complementary activity tests \(w'-t_r\), while drift tests \(w-t_r\). The restoring prefix, unpaid marked and bulk increments through exponent zero, and matching first-rectangle adjoint payments remain, with vanishing honest affine defect and \(O(1+G^2)\) static Abel cost. The R273 boundary-column alternative retains its deep low donor, both signed boundary pairs, and its unreprojected strict-high inverse.
- **Schur mean.** Both exterior legs use the normalized full complementary inverse. The small real left Gram projection precedes the couplings, and the original right leg remains. The two linear marked couplings, marked quadratic, unit real zero atom, signed phase with its original cuts, compressed diagonal, recentering, and signed baseline all survive. The separate centered complex alternative retains its own \(sTG\to\infty\) condition. On the inherited transfer class, \(\mathcal B_r=H+O(T^{1/4}G^{-1/4}+T^{-5/4})\). The donor removal supplies no separate payment for any ledger term.

**Evidence boundary.** The deductions above use the mathematical baseline supplied in the question. The reported finite interval checks illustrate features the algebra permits, including full local use of \(V\) at \(p=2069\), a change of sign in the removed excess, and opposite signs for \(D\) and (11) at \(p=181\). I did not replay the checker or verify the hashes. Those checks establish no asymptotic branch, and the reports supply no model or qualifying prime sequence that settles the criterion. They also establish no launch timing.
