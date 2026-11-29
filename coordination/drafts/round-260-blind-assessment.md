**R260 gives an exact cold representation of the same hinge and a conditional reduction to one signed prime rectangle.** Its main new estimate pays the *combined* contribution from times when the receiver visits the positive phase, provided those times are sufficiently sparse. Its finite prime examples rule out several exact sign and orthogonality shortcuts. Neither result settles the first tail or the ordinary theta limit.

### The obligation carried over from R259

Fix \(\eta>0\) independently of \(p\equiv1\pmod4\), with the reports’ \(n,T,a,b,d\) and \(I=[a+1,b-1]\). The receiver is still selected by
\[
g_i=\left[-x_b(i)-|x_a(i)|-\sum_{t\in I}A_t^w(i)-\eta d/\sqrt n\right]_+,\qquad g_0=0.
\]
Thus \(x\) is cold at both endpoints, every one of the \(d-1\) occupations is warm, and the threshold charges \(d\) units. For \(H=\|g\|>0\), the test is \(v=g/H\). Its threshold debit is \(D=\eta d\|v\|_1/\sqrt n\), and its occupation debit is the full \(C_v=\sum_I\langle A_t^w,v\rangle\). The zero receiver gives zero throughout.

The inherited R220 equivalence is at this **same threshold**. The target \(nH^2=o(n^{7/6})\) is \(H=o(T^{1/4})\). Since \(H^2\le E_b=\|x_b\|^2\le8T\), the range \(E_b=o(\sqrt T)\) was already settled. The critical range \(E_b\asymp\sqrt T\) and the range \(E_b/\sqrt T\to\infty\) remain.

### What changes in the marked identity

R259 already supplies the two signed marked rows, equal-slope cancellation on inversion atoms, the moving-input Abel formula, fixed-terminal loss estimates, and dyadic bounds on columnwise changes. Its warm commutator cancels equal slopes exactly and pays the two same-sign saturated rectangles at \(O(T^{1/4}/G^3)\). Opposite phases and interactions with the warm transition band survive. R253 also supplies a cold-adjoint precedent, but its zero root slope, full affine root source, and zero bulk slope at a tie give different propagated rows.

R260’s exact specialization keeps the **smooth cold root slope** \(m_{t0}=x_t(0)/\gamma_t\), with \(\gamma_t=\sqrt{x_t(0)^2+4}\) and root source \(2\epsilon_t e_0\), \(\epsilon_t=2/\gamma_t\). Honest bulk slopes are unit signs, with either sign allowed at an exact zero if the choice respects inversion. The minus marked row tests the positive receivers, and the plus row tests the negative receivers. All same-phase bulk entries vanish, including both cross entries of a mirror pair. This leaves two opposite-phase rectangles \(X_+,X_-\), with the minus donor and minus mean carrying negative coefficients.

With \(l=a+1\), the exact prefix is \(B^c=\langle x_l,u_l(v)\rangle+\langle|x_a|,v\rangle\). Replacing \(x_l\) by \(x_a\) costs \(O(1)\), but the prefix itself can be of decision scale. The restored identity is
\[
H+B^c+D+C_v+X_++X_-+2J_c+2Q_c+F
=-2A_\partial-N_\mu-K_0 .
\]
Here \(J_c\) uses the **old** root coefficients on the **current** row applied to \((\lambda_{t-1}-\lambda_t)v\). \(Q_c\) uses the coefficient difference on the current input. The endpoint, mean and removed root mark cost \(O(G),O(T/\sqrt n),O(T/n)\), respectively. Honest ties have \(F=0\), although changing them can change the visits, rectangles and Abel terms. A wrong sign at a nonzero bulk height produces the affine defect \(F=\sum_I\langle e_t,L_tv\rangle\) with a **plus** on the left, and requires the adjoint for that schedule.

Consequently the unconditional outstanding estimate is exactly
\[
[-B^c-D-C_v-X_+-X_--2J_c-2Q_c-F]_+=o(T^{1/4}).
\]
The precise bridge to R259 is \(B_0+Z^w-e^w=B^c+Z+F\), where the warm \(e^w=O(1)\) includes both trajectory discrepancies and the warm bulk affine source. Only this complete scalar transfers. In particular, warm–cold trajectory proximity gives no termwise comparison of signs near zero, propagated rectangles, or prefixes. Using static plus removes \(J_c\) but restores a same-phase rectangle on positive receivers.

### What R260 can pay

- **Visiting times.** For honest slopes let \(\mathcal V=\{t:S\cap P_t\ne\varnothing\}\), counting ties assigned plus, with \(m\) times in \(k_{\mathcal V}\) runs. The decisive step is to restore both marked rows at each visiting time *before* estimating. Their total is \(\epsilon_t r_{t+1}(v)\) on the single fixed terminal, so even the sum of absolute row totals costs at most \(\sqrt{2m}\). Static Abel on the complement then gives an error of order
  \[
  G^2+\sqrt m+
  \min\!\left\{\Big(\sum_{\mathcal V}q_{+,t}^2\Big)^{1/2},\ G^2(1+\sqrt{k_{\mathcal V}})\right\}.
  \]
  When this is \(o(T^{1/4})\), the remaining equivalent test is \([-B^c-D-C_v-\sum_{I\setminus\mathcal V}Y_t]_+=o(T^{1/4})\), where \(Y_t=2q_{+,t}\langle1_{P_t}k,L_tv\rangle\). Sufficient hypotheses are \(m=o(\sqrt T/G^2)\), or \(m=o(\sqrt T)\) together with \(k_{\mathcal V}=o(\sqrt T/G^4)\). A switch count alone permits a long positive run. Even \(m=0\) leaves the entire complementary rectangle.
- **Visiting sites.** For \(U=S\cap\bigcup_I P_t\), convolution flatness and the forward mean bound give \(\|x_b\|_\infty=O(G)\). Splitting every term on the same honest map assigns exactly \(\|1_Ug\|^2/H\) of \(H\) to these columns. Thus \(|U|=o(\sqrt T/G^2)\) pays their complete charge irrespective of duration. Donors in \(U\) still act on the surviving columns. Neither this site hypothesis nor the time hypothesis is proved uniformly on primes.
- **Deformations.** On nonempty \(S\), changing signs only at heights of magnitude at most \(T^{1/4}/(GT\sqrt{|S|})\) pays \(|F|=O(T^{1/4}/G)\). This width gives no visit or switch bound. The lag-one loss controls adjacent flips through \(\sum|x_{t-1}(i)x_t(i)|\), allowing crossings through small intermediate heights. The inherited bounds \(J_c=O(G\sqrt{rM})\) and \(Q_c=O(G^2(1+rG))\) are subcritical for fixed \(r\) switches per atom on \(M\le\sqrt T/G^4\) common boundaries. A blockwise mismatch minimizer must satisfy the switch hypothesis and the defect budget on the **same schedule**.
- **Late slices.** The speed input \(\|\delta_t x\|\ll t^{-1/4}\) is inherited. R260 applies it coordinatewise to the actual hinge. For \(b-L\asymp T\), the hinge norm on sites nonnegative anywhere in \([b-L,b]\) is \(O(LT^{-1/4})\), subcritical for \(L=o(\sqrt T)\). The surviving hinge needs its own normalization and full debit. On the intact honest test, the separate temporal price is \(O(G^2+GL^2T^{-1/4}/H)\). This pays \(L=\lfloor T^{3/8}/G\rfloor\) on a violating subsequence \(H\ge cT^{1/4}\), extending the reported warm temporal slice \(T^{1/3}/G\). A lower bound on \(E_b\) cannot replace that hypothesis. Fixed-terminal loss also pays all restored row totals on an \(o(\sqrt T)\) suffix, without isolating their temporal part. The earlier window remains.

### What the evidence establishes

The receiver depends on the cold endpoint, the cold prefix and the entire warm occupation. Its masks, propagated columns and donor rows share orbit data. Orthogonality of the two masked terminals before centering does not survive propagation in general. The polarized identity has a centering product and a loss pairing of indefinite sign, and the two rectangles test different masked \(k\) rows. The visiting-time argument accommodates this dependence precisely because it restores a row on fixed \(v\).

At \(\eta=1/200\), the **reported outward enclosures** at \(5077,6257,6673,10069\) give strict receiver and window signs, with one positive receiver atom at \(l\) only. Across those examples the propagated inner product, \(X_-\), \(X_-+2J_c+2Q_c\), and the all-negative deformation defect each take both signs. These are finite prime obstructions to exact orthogonality and universal sign claims. The omitted combination changes a signed expression before clipping. Its two signs do not establish a change of positive part. At \(p=137\) the receiver has no visits, yet \(-B^c-D-C_v-X_+-2Q_c\in(0.2397,0.2399)\), with restored \(H\in(0.75822,0.75824)\). This refutes exact domination at every prime. A single bounded value cannot refute little‑\(o\).

The binary64 census covers 707 eligible primes through 12000 at each of two thresholds, with 13 and 23 visiting primes respectively, at most three visiting times and one run. These are finite floating-point sign counts. The selected interval checks have narrower scope. Small ledger residuals check numerical consistency, and the warm replay shares the earlier checker. Neither supplies a uniform visit theorem. R259’s Walsh example gives a decision-scale obstruction for a flat-reflection model under small variation and matching cancellation. It lacks Legendre arithmetic. The R253 Cayley comparison likewise supplies no estimate on either actual cold rectangle.

The advance is a smaller **conditional joint obligation** and several exact finite obstructions to proposed simplifications. The missing prime estimate is the one-sided comparison of the surviving exterior with the signed prefix, threshold and complete warm occupation, even on an all-negative receiver. This assessment uses only the two supplied reports. Their replay and provenance statements do not establish actual launches or prior recognition.
