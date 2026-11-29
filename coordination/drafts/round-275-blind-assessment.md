**The uniform signed prime comparison remains open.** R275 gives a valid reduction of the R274 score to a narrower signed spatial pairing, with error \(o(T^{1/4})\) on the original critical class. The reduction works for the actual hinge receiver, including arbitrarily small nonzero hinges. Its unresolved term contains both the terminal gain and the unmatched prefix excess. Neither the estimates nor the finite controls determine its sign along qualifying primes.

### Original receiver and charges

The receiver is \(v=g/H\) for \(H=\|g\|>0\), and zero otherwise, with \(g=[-x_b-|x_a|-\Omega^w-\theta]_+\) off the mark and \(g(0)=0\). Every restriction of \(v\) keeps that normalization. On its support, \(r_i=-x_b(i)>\theta\) and \(\sum_i r_iv_i\le\|x_b\|\ll T^{1/4}\).

The starting score uses the actual middle values \(u_1=A_b\mathbf1_{t_0<A_b\le t_1}\), where \(t_0=(TG^2)^{-1}\) and \(t_1=\max\{t_0,2L_K\|A_b\|^2/(\eta d)\}\). Its threshold is exactly \(\theta_{\rm eff}=\theta\mathbf1+Ku_2\), including the soft root whenever it is deep. The entry bound gives \(\|Ku_2\|_\infty\le\theta/2\). Substituting \(\theta/2\) for the actual field would give only a one-sided estimate.

The timed debit \(V\) uses the original weights \(v_i(z_k(i))_+\) at \(k\in I\), \(k<b-L\), with both strict cuts \(|x_k(i)|<\kappa r_i\) and \(J^{-1}\sum_{h<J}|x_{k+h}(i)|<r_i/G\). Under honest empty cold visits, R274’s same-start loss and lagged comparisons give
\[
0\le\langle\Omega^w,v\rangle-V\ll_\eta 1+T^{1/4}/G.
\]
Together with the shallow terminal and endpoint bounds, this gives \(S=H+O_\eta(1+T^{1/4}/G)\). It gives no separate decision-scale estimate for \(V\).

### Exact signed cancellation

Off the root, \(A_a=(-x_a)_+\). Thus the full absolute prefix pays for replacing it by a signed donor through the exact identity
\[
e_a=\langle |x_a|+KA_a,v\rangle
=\langle(x_a)_++2Q_c\delta_a+\mu_a j,v\rangle .
\]
The first honest visit is at \(a+1\), so \((x_a)_+\le|\delta_a|\) on the receiver. Contraction gives \(\|\delta_a\|\le1\), and \(\mu_a|\langle j,v\rangle|\ll_\eta T^{-1/2}\). Hence \(e_a=O_\eta(1)\) without dividing an error by \(H\).

In \(u_1-A_a\), the common height \(\min(u_1,A_a)\) cancels coordinatewise **before** applying \(K\). For \(E=(A_a-u_1)_+\), choose the least \(s\ge0\) such that \(B=(E-s)_+\) satisfies \(L_K\|B\|_1\le\eta d/4\). The inequality \((z-s)_+\le z^2/(4s)\) gives \(s=O_\eta(T^{-1/2})\). The resulting identity is
\[
F=(u_1-A_a)_+-\min(E,s),\qquad
\Theta=\theta\mathbf1+Ku_2-KB,\qquad
S=-\langle KF,v\rangle-\langle\Theta,v\rangle-V-e_a .
\]
Here \(\|KB\|_\infty\le\theta/4\), so \(\Theta_i\ge\theta/4\). The score retains the actual \(\Theta_i\). The positive part of \(F\) is confined to genuine terminal middle sites. The negative part can extend outside that interval and can *raise* the score through its signed field. At a marked middle site the height is the soft factor \(A_k(0)\). The calculation gives no asymptotic lower bound on the common height.

### Scope and price of the deletions

- **Small changes.** The entire pairing of \(F\mathbf1_{|F|\le h_0}\) costs \(O(T^{1/4}G^{-2/3})\) at \(h_0=t_0\), or \(O(T^{1/4}\epsilon^{1/3})\) at fixed \(h_0=\epsilon/T\). This includes nearly equal large heights whose *difference* is small. The prefix price follows by averaging the cold energy bound over \(q\) times and using contraction. It requires no terminal-style \(\ell^1\) bound at the prefix and uses no fourth moment.
- **Large changes on a receiver block.** For \(w_R=v\mathbf1_{R\le r_i<2R}\) and \(h_R=\max\{h_0,M^2T^{-3/2}/R^2\}\), the quoted genuine-prime fourth moment gives
  \[
  \sum_R\left|\left\langle K(F\mathbf1_{|F|>h_R}),w_R\right\rangle\right|
  \ll T^{-3/8}h_0^{-1/2}+T^{1/4}/M .
  \]
  The \(\ell^2\) receiver term uses the geometric sum of \(h_R^{-1}\) on blocks above the floor. Blocks at the floor share a tail and can be combined after assigning each block its pairing sign. The \(\ell^1\) term uses \(h_R^{-1/2}\le M^{-1}T^{3/4}R\) and \(\sum_R R\|w_R\|_1\le\sum_i r_iv_i\). The bound applies separately to either donor sign, even for orbit-dependent coefficients. The absolute value is taken **after summing the signed spatial field** on a block. There is no entrywise absolute-kernel estimate or expenditure of threshold or warm debit.
- **Receivers with no retained donor.** For the union \(w\) of blocks with \(h_R=h_0\), the retained band is empty. At \((M,h_0)=(G,t_0)\), restricting the endpoint bounds and nonnegative warm loss gives
  \[
  0\le\langle g,w\rangle+\langle\Theta,w\rangle+V(w)
  \ll_\eta 1+T^{1/4}G^{-2/3}+T^{1/8}G .
  \]
  This prices the hinge and its matching charges on that restriction. The displayed \(D(M,h_0)\) still subtracts the charges on the **full** \(v\).

The surviving interactions satisfy \(h_0<|F(j)|\le h_R\) and \(r_i^2|F(j)|<4M^2T^{-3/2}\). At \((G,t_0)\), the total error between \(S\) and \(D\) is \(O_\eta(1+T^{1/4}G^{-2/3}+T^{1/8}G)=o(T^{1/4})\). At fixed \(M\ge1\), \(h_0=1/(M^3T)\), the normalized limsup error is \(O_\eta(M^{-1})\), taking primes first. Thus the iterated positive-part test in R275 is equivalent to the original decision. A failure \(H\ge cT^{1/4}\) would require \(\|F\|_2\gtrsim_c T^{1/4}\) and, for sufficiently large fixed \(M\), retained signed forcing exceeding \(\langle\Theta,v\rangle+V\) by at least \((c/2)T^{1/4}\) eventually on the failing subsequence. Middle-band energy alone supplies no such excess.

### R273 and R272 transfer

At the original real shift \(\lambda=G^2/T\), R273 uses the actual terminal minus bulk \(N\), including ties and excluding the root, and the restriction \(v_N\) of the original receiver. Its full identity is
\[
H=\lambda\langle n_N,R_\lambda v_N\rangle
-c_-q^*R_\lambda v_N-D_v
+\langle Q_c\delta_b,A^*R_\lambda v_N\rangle .
\]
The last term costs \(O(T^{1/4}/G)\) under the inherited late-speed bound. The ordinary row keeps its zero atom; the signed soft-mark row has coefficient \(-c_-\). R274’s paid tails leave the ordinary interval \([0,G^3/T)\) and the marked interval \((G/T,G^2/\sqrt T)\). R275 supplies no additional deletion of either row. The separate mark-only comparison at \(1/T\) still requires the sufficient hypothesis \(b_{1/T}\to0\).

At \(r=G/T\), R272 retains the original centered \(KPMP\), soft marked slope, minus at bulk ties, and the original receivers \(P_rv_o,w',t_r\). The score is
\[
\mathcal B_r=-m\langle B_c(x_L+x_H),P_rv_o\rangle+\mathcal S_{270}
+Y_s-Y_r-Z-E_v+E_r+\langle x_l,t_r\rangle .
\]
Both smoothed donors and the central binomial polynomial stay. The alternative representation keeps the deep low donor and all four signed boundary columns with the original high-band inverse. The full mean keeps the left Gram projection before coupling, the original right and both exterior legs, the normalized complementary Schur inverse, and the marked, real-atom, signed-phase, diagonal, recentering and baseline terms at their inherited cuts. The centered complex substitute has its separate \(sTG\to\infty\) premise.

The transfer uses norm activity \(m\|Y\|=o(T^{1/4})\) or the matching smooth scalar payment on \(w'\), with complementary activity on \(w'-t_r\), drift on \(w-t_r\), and time powers through exponent zero. The first-rectangle implication also requires the signed adjoint prefix and other adjoint payments, vanishing honest affine defect, and the \(O(1+G^2)\) static Abel comparison. On that scope, \(\mathcal B_r=H+O(T^{1/4}G^{-1/4}+T^{-5/4})\). The transfer is through the **whole score**. In particular \(Z=D_v+\langle x_l,v\rangle\) stays intact; drawing another prefix, threshold or warm payment from it would count the same charge twice.

### Evidence boundary

The reported \(p=181\) control isolates the sign issue. Gain minus remaining charges is about \(-0.03334\). Including the capped excess gives \(D\approx0.04335\), while the original \(S\approx-0.00735\). At \(2069\), two retained events give \(V\approx4.37964\times10^{-5}\). The large-change field vanishes at \(M=G\) on all five nonzero-hinge rows; the separate \(M=1/2\) controls exercise the deletion identity. The sixth row tests a deep soft root with an empty receiver. These are reported finite interval controls. R273’s unit-atom models obstruct converses between spectral tests only. Neither supplies a qualifying prime sequence, verifies asymptotic activity, or settles the surviving signed correlation. The two reports do not establish launch timing.
