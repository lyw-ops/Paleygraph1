**R264 localizes the signed endpoint comparison from R263.** Its new contribution is a two-sided spectral cut for the actual centered power and a sharper estimate for the true outgoing velocity on the inner spectral subspace. At critical energy, that inner estimate leaves one signed mean term. The annular comparison on genuine primes remains open.

### Inherited endpoint and activity

R263 already gives the exact ledger for every visit history. With \(u=\delta_{3T}\), \(w=Pv\), and \(Y=Y_0+Y_{\rm bulk}\),
\[
\begin{aligned}
H&=-m\langle\delta_b,v\rangle-Z-E_v,\qquad \delta_b=A^Tu+Y,\\
Z&=\frac{\eta d}{\sqrt n}\|v\|_1+
   \sum_{t=l}^{b-1}\langle c_t,v\rangle+
   \langle x_l+|x_a|,v\rangle,\\
E_v&=\langle x_b-x_l-m\delta_b,v\rangle .
\end{aligned}
\]
The comparator uses the outgoing step to \(x_{b+1}\). The debit retains all \(d\) threshold units, all \(m\) warm activations and the actual signed prefix. Negative \(E_v\) increases the excess, while positive \(E_v\) can absorb an outgoing excess.

The central binomial time band, its \(O(T^{-5/4})\) multiplied truncation error, and the late speed \(\|u\|=O(T^{-1/4})\) are inherited. So are the phase-variation price for both activity streams and the conditional marked-stream prices from excursion, weighted secant loss or binomial coefficients. The unconditional prime-specific marked payment covers only the direct \(j=0\) coefficient through \(E_b\le8T\). The other marked coefficients and the bulk stream still require a price.

### New real-pencil estimates

On the centered space, put \(N=I-C\), \(\Lambda=KN^2=(K-S)K(K-S)\), \(E_t=\mathbf1_{[-t,t]}(\Lambda)\), and \(F_t=KE_tK\). The binomial smoothing estimate \(\|N^2A^T\|\ll T^{-1}\) and its adjoint give, for \(G=\log(2+T)\) and \(\tau=G/\sqrt T\),
\[
-m\langle A^Tu,w\rangle
=-m\langle A^TF_\tau u,E_\tau w\rangle+O(T^{1/4}/G).
\]
The input cut is \(F_\tau\), the output cut is \(E_\tau\), and the operator between them is the **actual nonnormal \(A^T\)**. Its R263 central binomial expansion remains available between those endpoints. The proof needs no commutation of \(E_\tau\) with \(A\). The rank-\(11\) comparison with the full binary pencil controls half-line counts by \(11\) and interval counts by \(22\), including the added constant zero on the extended genuine side. Those counts give no control of either weighted endpoint.

The stronger inner result uses the terminal identity \(M_bf=x_b\), including at the smooth mark. With \(f=\phi^0(x_b)\), \(j=\mathbf1/\sqrt n\), \(g=\langle j,f\rangle/2\), and \(q_b=PM_bj\), it gives \(\delta_b=N^*Kf/2-gq_b\). Interpolation on the real-pencil subspace gives \(\|NE_\rho\|\le3\sqrt\rho\). The inherited forward defect then gives the new weighted estimate \(\|E_\rho q_b\|\le\sqrt6\,\rho^{1/4}\). Together they yield
\[
-m\langle\delta_b,E_\rho w\rangle
=mg\langle q_b,E_\rho w\rangle
+O\!\left(m\sqrt{E_b+4}\sqrt\rho\,\|E_\rho w\|\right).
\]
The mean has a **plus sign** in the score. The true outgoing pairing vanishes on the exact pencil kernel.

At \(E_b\asymp\sqrt T\), \(g=O(1)\). Taking \(\rho=T^{-2}G^{-2}\) leaves only the mean at error \(O(T^{1/4}/G)\). Every smaller interval of radius \(o(T^{-3})\) has total outgoing score \(o(T^{1/4})\). In particular, with \(\rho_0=T^{-3}G^{-4}\), the full critical ledger becomes
\[
\begin{aligned}
H={}&-m\langle A^TF_\tau u,(E_\tau-E_\rho)w\rangle
 +mg\langle q_b,(E_\rho-E_{\rho_0})w\rangle\\
&-m\langle Y_0+Y_{\rm bulk},(I-E_\rho)w\rangle
 -Z-E_v+O(T^{1/4}/G).
\end{aligned}
\]
The inner estimate pays the **combined** outgoing response there. A norm price transfers it to the inner homogeneous response. A signed price on the complement alone suffices to discard the displayed complementary activity. A signed price only on the original whole receiver suffices for the original ledger and outer cut, but cancellation across the inner and complementary pairings prevents that price from paying either separately.

### Scope and obstructions

- **Genuine primes and visits.** The identities apply on visiting primes as well. Honest empty visits concern strict positivity on the charged support. Donors elsewhere may switch. On empty visits the inherited first-rectangle interpretation keeps the actual adjoint prefix, zero honest affine defect and \(O(1+G^2)\) static Abel costs. On visiting primes the second rectangle, temporal costs, signed affine correction and actual prefix still require their own accounting. The critical annular inequality against the full \(Z+E_v\), with the signed mean and any unpaid complementary activity restored, is a proposed test. A fixed-\(\eta\) upper bound settles the first tail on the qualifying subclass. A positive normalized limsup along qualifying primes would violate it there.
- **Energy.** For \(E_b=o(\sqrt T)\), the inherited \(H\le\sqrt{E_b}\) settles the tail. On the growing branch \(\sqrt T\ll E_b\le8T\), the terminal identity gives \(g=O(T^{1/8})\). The choices \(\rho=T^{-5/2}G^{-2}\) and \(\rho_0=T^{-7/2}G^{-4}\) pay the inner remainder and the complete smaller interval, respectively, at \(O(T^{1/4}/G)\). The wider signed comparison remains open on both the critical and growing branches.
- **Walsh obstruction.** R263 already supplied the empty-visit, critical-energy, norm-paid orbit with normalized excess tending to \(c_\gamma-c_\eta>0\) for \(0<\eta<\gamma=\sqrt2-1\), where \(c_y=4\,2^{-1/4}y\). R264 locates its score on a single genuine pencil eigenline in the invariant cell space at \(|\lambda_*|\asymp T^{-3}\). The normalized inner outgoing, mean and homogeneous scores all tend to \(c_\gamma\) along the dyadic sequence. The binary inner projector annihilates the receiver there. Substituting **only that output projector**, even with the genuine power and input cut, changes the limiting excess to \(-c_\eta\). This establishes sharpness of the complete-inner scale in the model and a decision-scale failure of the weighted substitution. It leaves binary substitution at the coarser \(\tau\), growing-energy behavior and prime asymptotics unresolved.
- **Finite prime evidence.** At the same \(\eta=1/200\), the reported interval enclosures give multiplied inner mean scores near \(+0.074302\) at \(p=97\) and \(-0.025086\) at \(p=389\), both with empty visits. These unnormalized scores exclude a universal finite sign. The activity column tests the whole receiver. Neither row establishes an asymptotic activity price or an infinite prime obstruction. The separate binary64 replay is a numerical check.

The ordinary prime theta limit remains open. The two reports establish mathematical dependencies only. Actual launch timing and prior recognition cannot be inferred from them.
