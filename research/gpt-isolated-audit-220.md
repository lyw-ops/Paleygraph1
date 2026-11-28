## Blind overlap section

**Shared R220 obligation.** Both reports study `cand:optimal-pair-spread` for primes \(p\equiv1\pmod4\), \(n=(p-1)/2\). They ask whether **some** even theta-optimal pair has total squared off-identity position mass \(D_p^2=o(n^{1/6})\), with \(D_p^2\) the minimum over the optimal faces. Both connect this estimate to `cand:delayed-window-negative-tail` through R219. Their common zero-floor observables include the energy at \(b=4T\), the mean positive root activation \(\rho_b\), and \(\kappa_p\rho_b\), where \(T=\lceil n^{1/3}\rceil\). Product tracking alone leaves the individual theta ratios undetermined.

**Distinct contributions.** The proof report proposes a field-general distance identity for arbitrary normalized pairs. Its weaker open estimate is \(\mathcal E_p(8T)=o(n^{1/6})\), minimizing \(\|u-v\|^2+8T(1-\sqrt{u(0)v(0)})\). It offers capped spectra and positive-floor fixed points as sufficient constructions. Both sign-specific autoconvolution deficits remain uncontrolled at the required scale. Its peak estimates, Hanson–Petridis argument, square-order computations, Walsh bound and planted-model heuristic have different hypotheses. The census instead computes both Fourier LPs and minimizes on their optimal faces, including nonunique cases at 29 and 97. It reports 1,372 prime minima through 25,000, nine additional numerical minima and 18 larger-order proxies. Its structured selections and finite extrema leave the cofinal quantifiers open.

**First checks after unlock.**

1. Align \(F_\pm(1)=1\), \(u=\widehat F_+/\sqrt n,\ v=\widehat F_-/\sqrt n\), both masses \(\sqrt n\), counting norms and inverse-pair endpoint weights. Check \(\vartheta_+=\vartheta(\bar H)\), \(\kappa=\vartheta_-/\sqrt n\), \(\|u-v\|^2=\|u\|^2+\|v\|^2-2\), and the unnormalized convolution deficits \(\|v\|^2/\kappa,\ \kappa\|u\|^2\), respectively. Compare shared-prime LP values, minima, long-iterate norms and residuals, preserving the distinction between a vertex, a face minimum and an iterate.
2. Rebuild every prefix \(\rho_N\) from signed roots at \(0\le t<N\). Test the proof report’s two-sided interval \([(1+\epsilon_N)^{-1},1+\epsilon_N]\) for \(\kappa\rho_N\), with \(\epsilon_N=2D_p\sqrt{D_p^2+1}/N\), on LP rows. Check zero-floor energy against \(4\mathcal E_p(8T)\le4D_p^2\), and the endpoint hinge with negative sign, root excluded, shift \(\eta(b-\lfloor\sqrt T\rfloor)\) and normalization \(n^{-7/6}\). Keep \(8T\) proxies and feasible brackets separately identified.
3. Compare Section E’s positive-floor \(m\) with the census’s zero-floor \(\rho_b\) at shared primes. Check \(11/\sqrt T\) for \(T\ge4\), the opposite-sign pairing with the census minus optimizer, \(E-U=-R_+\), and fixed \(\eta>0\) before \(\eta\downarrow0\). The credited window tail and endpoint hinge require their stated transfer.
4. Test the cap-8 proposal on census optimizers and structured/outlier primes, resolving capped LPs where needed. Compare bulk spectral maxima, peak norms and subgroup sign/order with attained objectives. Check the capped dual’s opposite sign and negative-mass penalty against the census’s feasibility repair. For arbitrary feasible pairs distinguish the product gap from the root-tracking error; check \(8T\) versus the profile table’s \(16T\), and \(\pi=1/W\) after floor normalization.

**Earlier reuse.** Trace older square-order, Schur and R8 inputs separately from R219’s fixed-pair budget, deficits, trajectories, endpoint tables and audit Sections B/E. The census explicitly rechecks 12 fixed-table and 20 endpoint rows. Those historical comparisons are distinct from the R220 cross-tests above. Dispatch chronology, prior comparison coverage and dispatch impact are unknown.

## Chronology and overlap after unlock

This independent GPT agent audit is not human acceptance or mathematical certification. “Proved” below denotes an argument checked in this audit. All optimizer, orbit and fit values are double-precision diagnostics.

The before-snapshot is dated 2026-11-27 11:18:38.554762 UTC. The census request was recorded at 11:18:57.166867, its first event at 11:18:58.822 and its final event at 11:34:41.655 (exit 0). The manifest brackets the proof launch return between the census request and 11:19:14.395615. Its exact start, final time and process exit status are unknown. The manifest records a handback and a harness duration. It records the census replay as complete and the proof replay as running when the packet was frozen. These are coordinator records; the external event streams and GPT final-message bytes are unavailable here.

All **39 path-addressed SHA-256 values** in the inflight manifest match: five coordination/checkpoint inputs, four mission/brief files, 17 census and 13 proof files. Both mission parent digests, their 15 census and 11 proof source references, and the before-snapshot parent match. The comparison text equals the dependency draft. The unbundled final-message hash could not be checked. The file checks authenticate the packet against those recorded digests, not the recorded launch events.

The blind comparison matches the one registered candidate, `cand:optimal-pair-spread`, at exactly its existential quantifier and all-prime scale. The pre-dispatch comparison recognized the census as measurement of the proof lane’s unknown quantities, including both deficits, and the extremizers as tests of a mechanism. The briefs keep the two investigations separate and assign the Section E recheck to the proof worker. The arbitrary-pair budget, rate, and cap-8 cross-tests became specific after the reports. I see no reason in this overlap to have suppressed or sequenced either original call. An actual alternative dispatch, unrecorded comparisons and private read histories remain unknown.

I found no census-only number, extremizer, file import or outlier selection in the proof report or its programs. The shared primes and control families already occur in earlier work or in the proof worker’s own outputs. Seeing filenames is disclosed. Neither text analysis nor hashes establish what a process opened. The proof worker also disclosed a discarded partial capped run and two brief process-count overruns. The census uses `theta.py` for the generator and its secondary HiGHS check, explicitly credits the R219 padded transform, reuses old ladder **orders**, and compares fresh measurements with two named historical CSVs. The full-FFT recheck and feasible projection/lift bracket have antecedents in the R219 audit; the latter should receive explicit method credit. The census’s LP basis path, face minimization and signed-root series are computed in R220. I found no import of an R219 program or replacement of a fresh optimizer by an old saved value. Restarting its checkpoint runner **does** reuse existing R220 rows, as documented. The manifest’s fresh replay and my independently computed sample are separate evidence. The R219 trajectory runner itself and the entire earlier repository history are outside this mirror, so source-wide copying comparisons remain unknown. The coordinator’s replay narrative says “ten generated files” and “five JSONL”; the frozen census has **six** JSONL, three CSVs and one summary, ten outputs in total.

## A. The R219 audit’s Section E

Write \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ a=\lfloor\sqrt T\rfloor,\ b=4T,\ d=b-a\). Use counting norms and \(J=\mathbf1\mathbf1^t/n\). Unmarked window averages are over \(a\le t<b\) at \(\tau=1/T,\ w_0=1,\ w_i=\tau/n\) off the root, \(W=1+(1-1/n)\tau\). The zero-floor \(\rho_N\) averages \(A^0_{+,t}(0)=e^{\gamma^0_t}\) for \(0\le t<N\). The Fourier zero and position identity are different marked coordinates. On the prime sequence \(\kappa=\vartheta_-/\sqrt n\), with \(\kappa,\kappa^{-1}=O(1)\).

1. Since \(P_+v=0,\ \sum v=\sqrt n\), self-adjointness gives \(\langle R_+,v\rangle=\sqrt n\langle\bar A_+,Jv\rangle=\sqrt n\,g\). Here \(R_+=\sqrt n(J+P_+)\bar A_+\), \(g=\operatorname{mean}R_+=\overline{g_t}\). For nonnegative \(v\), isolating its root and using Cauchy–Schwarz off root gives \(\sqrt n(mv_0-g-\eta)_+\le\|v_{\rm bulk}\|H_\eta\), with \(m=R_+(0)/\sqrt n,\ H_\eta=\|(-R_+-\eta)_+\|\). For an optimal minus row \(v_0=\kappa\). From \(v=Jv-Kv\) and the entry bound, \(\|v_{\rm bulk}\|^2\le 1+\sqrt p\). This gives the report’s squared lower bound with denominator \(1+\sqrt p\). Its intermediate division by \(\|v_{\rm bulk}\|^2\) requires a positive denominator; at \(p=5\) a root-only optimizer exists. The undivided inequality covers it. The general-\(v\) and optimal-\(v\) versions must be read separately. In the Walsh reading of §2 the coefficient is \((\sqrt2-1-\eta)_+^2/\sqrt2\), with the positive part retained.
2. The energy identity gives \(g^2\le Wb/d\). Projection of the increment gives \(P_-\delta_t=-P_-A_{+,t}\), hence \(m=\bar A_+^\tau(0)+(P_-(z_b-z_a))(0)/d\), with a **plus** sign. Nonexpansiveness across starting points gives \(\|z_b-z_a\|\le\|z_d\|\le\sqrt{2Wd}\). The cross-floor parallelogram identity for \(D=z^\tau-z^0,\ V=\phi^\tau-\phi^0\) telescopes with nonnegative losses \(Q_t,\ \|D_{t+1}-D_t\|^2,\ \|JV_t\|^2/2\) and injection \(2\tau(1-1/n)\) per step. Thus \(\sum_{t<b}Q_t\le8\). The root term in \(Q_t\) is \(4(\cosh(\gamma^\tau_t-\gamma^0_t)-1)\), giving \(\sum_{t<b}|\Delta\gamma_t|^2\le4\). The original R8 bound yields \(O(\log(2+T))\) for both root activations via the damped recurrence. The mean-value bound for \(e^\gamma\), followed by omitting the first \(a\) times, costs \(O(\log(2+T)/\sqrt d+a\log(2+T)/b)=o(1)\).
3. The new rate also works without R8. For \(c_t=(K\phi_t)(0)\), \(|c_t|\le2\sqrt{p/n}\,g_t\). The recurrence from zero is convolution with nonnegative weights of sum at most one, so \(\sum_{t<N}z_t(0)^2\le\sum_{t<N}c_t^2\le4(p/n)WN\). At either floor this gives the prefix bound \(\sum_{t<N}A_{+,t}(0)^2\le N(2+8Wp/n)\). On the delayed window use \(|e^x-e^y|\le |x-y|\max(e^x,e^y)\) and the two prefix bounds at \(b\). To change the window use \(\bar A^0_{[a,b)}-\rho_b=(a/b)(\bar A^0_{[a,b)}-\bar A^0_{[0,a)})\) and the prefix bounds at **both** \(a,b\). The three errors are bounded respectively by
\[
\sqrt{2W/d},\qquad {2\over d}\sqrt{b[4+8(W+1)p/n]},\qquad
\sqrt{2+8p/n}\,{a\over b}(1+\sqrt{b/d}).
\]
For \(T\ge4\), \(n\ge28,\ p/n\le2+1/28,\ W\le5/4,\ d\ge7T/2\). After multiplication by \(\sqrt T\) the three bounds are below \(0.85,7.30,2.22\). Thus **\(|m-\rho_b|\le11/\sqrt T\)** on the stated range.
4. D2 identifies \(E-U=-R_+\). At each **fixed** \(\eta>0\), the credited tail gives \(H_\eta=o(n^{1/4})\). Take the prime limsup before \(\eta\downarrow0\). Since \(g\le1+o(1)\) and \(\kappa\) is bounded, **the credited tail itself implies \(\limsup\kappa_p\rho_b\le1\)**. E.4 also follows from B below under \(D_p^2=o(T)\). Neither implication requires unit root mean as an input.

## B. Proof report

**Optimal faces (§3.1).** Work in the even subspace for real even rows. If one starts with unrestricted real spectra, averaging under frequency inversion preserves feasibility and the root and cannot increase the pair norm. For normalized opposite spectra \(\langle u,v\rangle=1\) by orthogonality off constants. The theta product gives \(u_0v_0=1\) for **any** two optima, so their bulk supports are disjoint. Conversely at a zero-floor fixed point the two activations are nonnegative, have those cone memberships, mass \(\sqrt n\) by the fixed-point energy identity, and reciprocal roots. They optimize. Conversely the activations of \(u-v\) from any such pair are precisely \(u,v\), so the projection step fixes \(u-v\). Parseval now gives the squared distance \(\sum_{a\ne1}(F_+^2+F_-^2)\), and minimization separates into the two sign minima. “Independent” here means the choices can be made separately. The displayed off-root Parseval formula using \(D_\sigma^2\) applies to a **minimizing** optimal row.

**Theorem 3.2.** For any real symmetric \(K\) with \(K\mathbf1=0,\ K^2=I-J\), nonnegative weights with \(w_0=1\), and zero initial state, let \(P_-u'=P_+v'=0,\ \sum u'=\sum v'=\sqrt n,\ z'=u'-v'\). From \(z=A_+-A_-\) and \(z_{\rm next}=P_+A_+-P_-A_-\),
\[
\langle\delta,z'\rangle=\langle A_+,v'\rangle+\langle A_-,u'\rangle-2g.
\]
The energy increment is \(2W-2g^2-\|\delta\|^2\). Subtracting twice this pairing gives the distance increment
\[
-\|\delta\|^2-2(g-1)^2+2(W-1)-2[\langle A_+,v'\rangle+\langle A_-,u'\rangle-2].
\]
This part permits signed \(u',v'\). For cone pairs \(\pi=u'_0v'_0=1-\sum_{\rm bulk}u'_iv'_i\in[0,1]\). The cross pairing on the bulk is the stated nonnegative occupation. At the root subtract \(2\sqrt\pi\) from \(e^\gamma v'_0+e^{-\gamma}u'_0\) to obtain the stated square. Telescoping moves twice each loss to the left and leaves \(\|z'\|^2+N[2(W-1)+4(1-\sqrt\pi)]\) on the right. The constant and the two crossed signs survive the check.

**Corollaries 3.3–3.6 and Remark 3.7.**

- At zero floor, put \(x=\|z'\|,\ e=1-\sqrt\pi\). Dropping the losses gives \(\|z_N-z'\|^2\le x^2+4Ne\), hence \(\|z_N\|^2\le (x+\sqrt{x^2+4Ne})^2\le4(x^2+2Ne)\). Minimize, then use monotonicity in \(N\). At \(b=4T\) the objective coefficient is **\(8T\)**. The geometric mean is concave, the pair domain compact, and the objective convex in the pair. The minimum is concave and nondecreasing in the penalty. Compactness of minimizers forces \(\pi\to1\) as the penalty tends to infinity at fixed \(p\), with limiting value \(D_p^2\). Since \((1-\pi)/2\le e\le1-\pi\), a pair of squared norm \(o(n^{1/6})\) and relative product gap \(o(n^{-1/6})\) suffices. R219’s \(o(n^{-1/2})\) was sufficient. These are not necessary gap rates for an individual orbit. Both optimum values are comparable to \(\sqrt n\), so relative errors of this size correspond to absolute shortfalls \(o(n^{1/3})\).
- At \(\pi=1\), the old exact budget follows term by term. At a positive-floor **fixed point** of floor \(\tau'\), \(g^2=W'\). Normalize the activations by \(\sqrt{W'}\), yielding \(\pi=1/W'\) and squared pair norm \(\|z_*^{\tau'}\|^2/W'\). Since \(4(1-1/\sqrt{W'})\le2\tau'\), the claimed cross-floor bound follows. Arbitrary central-path points and arbitrary cone pairs are different sets of witnesses. The condition is \(\tau'_p=o(T^{-1/2})\) together with \(\|z_*^{\tau'}\|^2=o(\sqrt T)\). The numerical profile column uses **\(16T\)** and therefore supplies a looser feasible objective. A terminal residual alone does not certify feasibility of its activations. For the basic prime pair \(x^2\to2,\ \pi\to1/2\); the unsquared triangle bound gives \((4-2\sqrt2+o(1))N\) for squared energy as \(p,N\to\infty\). The coefficient \(4.69\) at \(4T\) is an upward rounding.
- For an exact fixed point \(z_*=u_*-v_*\) of norm \(D\), sum the minus-cone drift to get \(\sum\langle A_+,v_*\rangle=\sum g_t-\langle z_N,v_*\rangle\). Energy gives \(\sum g_t\le N\). The left side dominates \(N\kappa\rho_N\), and \(\|z_N\|\le2D,\ \|v_*\|^2\le D^2+1\). The plus-cone drift gives the same upper bound for \(\kappa^{-1}\overline{e^{-\gamma}}\), and \(\overline{e^{-\gamma}}\,\rho_N\ge1\). Thus \((1+\epsilon_N)^{-1}\le\kappa\rho_N\le1+\epsilon_N\) for every \(N\ge1\), with the stated \(\epsilon_N=2D\sqrt{D^2+1}/N\). In fact \(Jz_N=0\) and \(\|v_*-Jv_*\|,\|u_*-Ju_*\|\le D\) give \(2D^2/N\) by the same argument. This explains the \(O(D_p^2/T)\) formulation.
- On Walsh, use the audited **liminf** lower bound at threshold zero, \(Z_0/n^{7/6}\ge8\sqrt2(\sqrt2-1)^2-o(1)\), and \(Z_0\le n\|z_b\|^2\). Division by four gives \(\mathcal E(8T)/n^{1/6}\ge 2\sqrt2(\sqrt2-1)^2-o(1)>0.485-o(1)\). This obstructs every pair at the requested little-oh scale. An “exact scale” understood as a matching two-sided asymptotic is **unproved**. Reverse squares need the additional measured premise \(\rho_b\to1\). For signed pairs at zero floor with positive roots, the root square still applies, even if \(\pi>1\). On the bulk \(A_\pm=(\pm z)_+\); the two negative parts cost \(Y_t^+N_1(v')+Y_t^-N_1(u')\), with the factor two in 3.7 from the distance increment.

**Proposition 3.8.** Cap the **unnormalized, nonroot** spectrum by \(c\ge1\); \(\delta_1\) ensures feasibility. In normalized units each bulk squared norm is at most \(c\). Each root is at most \((1+\sqrt{2n+1})/\sqrt n\). Thus
\[
\|u'-v'\|^2\le 2c+2(1+\sqrt{2n+1})^2/n-2\le2c+3\quad(n\ge100).
\]
An uncapped optimum is allowed at \(c=1+\sqrt p\). The capped primal maximizes the normalized root. Its dual has a mass multiplier \(\mu\), an unrestricted subspace multiplier, and \(\nu_i\ge0\) **only off root**. With \(v=\mu\mathbf1+P_{-\sigma}q\) the root constraint is \(v_0\ge1\), and the minimum bulk multipliers are \((-v_i)_+\). The dual objective is positive at feasibility by weak duality and the positive primal value, so scaling gives \(v_0=1\). Strong LP duality proves the displayed formula with \(P_\sigma v=0\) and price \(c/\sqrt n\). The ratio reading for general signed rows requires \(v_0>0\). With \(c\to\infty\) this is the opposite nonnegative cone. The quantitative dual reading is the objective inequality itself: a deficit \(\Delta\) below the required normalized value costs at least \(\sqrt n\,\Delta/c\) in negative mass. There is no universal \(n^{1/6}\) price independent of \(c,\Delta\). Condition (U) asks for **some** \(c_p=o(n^{1/6})\) with relative product loss \(o(n^{-1/6})\). It implies (S⁻); necessity is unknown. Fourier and entry-bound conclusions in the report’s final items 2–3 require their respective prime/Walsh hypotheses, beyond the abstract reflection identities.


**A stronger check on the Walsh “exact scale” claim.** In fact the frozen Walsh construction determines a different order for the *static objective*. Let \(n=2m^2,\ |A_0|=m,\ |E_{\rm ext}|=n-2m\) in the signed-sector roadmap. The centered indicator of \(A_0\) is a minus eigenvector, so every normalized plus vector has \(\sum_{A_0}u_i=m/\sqrt n=1/\sqrt2\), hence \(u_0\le1/\sqrt2\). The roadmap swaps \(U_0=(e_0-\mathbf1_{A_0}/m)/\sqrt{1-1/m}\) with \(W_0=\pm1/\sqrt{|E_{\rm ext}|}\) on the exterior and zero elsewhere. Every normalized minus vector satisfies \(\langle v,U_0\rangle=-\langle v,W_0\rangle\). Consequently
\[
 v_0\le m^{-1}\sum_{A_0}v_i+
 \sqrt{1-1/m}\frac{\sum_{E_{\rm ext}}v_i}{\sqrt{|E_{\rm ext}|}}
 \le \|v\|/\sqrt m+1 .
\]
The constant pair gives \(\mathcal E(8T)\le8T\). At a minimizer \(\|v\|^2\le\|u-v\|^2+1\le8T+1\), and \(T/m\to0\). Hence \(\pi\le(1+o(1))/\sqrt2\), so
\[
 8T(1-2^{-1/4}-o(1))\ \le\ \mathcal E_{\rm Walsh}(8T)\ \le\ 8T .
\]
This argument uses the actual Walsh swap on the full space and positivity of the spectra. It strengthens Corollary 3.6 and resolves the ambiguity: the reported **lower bound** at \(n^{1/6}\) holds, but the Walsh static minimum itself has order \(T\asymp n^{1/3}\). The energy lower bound at \(4T\) and the minimum of the static program are different quantities. There is no prime conclusion here.

**Peaks and the prime-field input (§§4.1–4.2).** On the bulk put \(w=(u-L/\sqrt n)_+\) and \(h=\min(u,L/\sqrt n)\), extended by zero at the root. For either sign \(\sigma Ku=u-\mathbf1/\sqrt n\). Pair with \(w\) and use \(L\ge1,\ \|h\|^2\le L\). Moving the nonnegative \((L-1)\|w\|_1/\sqrt n\) to the left proves the claimed upper bound for \(\|w\|^2-\langle w,\sigma Kw\rangle\); spectral decomposition gives exactly \(2\|P_{-\sigma}w\|^2+\|Jw\|^2\). Expanding \(\|h+w\|^2\) gives at most \(3L+\|w\|^2\). Both Rayleigh implications follow by division when \(w\ne0\); the zero case is immediate. The support contains at most \(n/L\) indices. A large peak in **one** optimal row bounds that row, and obstructing (S) requires a cofinal lower bound for **all** choices on at least one side (passing to a subsequence if necessary).

The subgroup example **misidentifies its peak**. For a sign-\(\sigma\) subgroup of order \(m\), let \(A=\Gamma^\perp,\ h=|A|=n/m\). For \(L<m,\ h>1\), the nonzero vector is proportional to \(\mathbf1_A-e_0\). The quotient \(1-1/m\) is for the full indicator. Since \(\sigma K\mathbf1_A=\mathbf1_A-\mathbf1/m,\ K_{00}=-1/n\), the bulk peak’s quotient is
\[
 1-\frac1m-\frac{1-1/m+\sigma/n}{h-1}.
\]
At \(L\ge m\) the peak vanishes. For \(m\lesssim\sqrt n\) the corrected defect is still \(O(1/m)\). A sufficiently strong uniform compression gap would have substantive clique consequences. The paper supplies neither such a gap nor a proof it is impossible. The geometric-progression count is a sketch. The “only bound known” literature claim is unassessed. In §4.4 the displayed \(D_\sigma^2\le\max_{k\ne0}\widehat F_\sigma(k)\) also omits a root term: for a nonroot maximum \(M\), Parseval gives \(D_\sigma^2\le M(1-\vartheta_\sigma/n)+\vartheta_\sigma^2/n-1\) using any optimal row. At \(p=5\) the minus row has \(M=0,\ D_-^2=1\). The corrected \(M+O(1)\) still suffices for the proposed peak bound \(O(\sqrt{\log n})\).

For feasible, real, **pointwise nonnegative** \(G\), \(G(1)=1\), the \(3\times3\) Gram bound gives \(G(a^{-1}b)\ge2c^2-1>0\) for distinct \(a,b\in B_c\) and \(1/\sqrt2<c<1\). Thus \(a-b\) has character \(\sigma\), since \(a\in Q\). A nonsquare dilation turns the minus case into a clique. Hanson–Petridis Corollary 1.5 assumes a **prime field** and \(B-B\subset Z_d\cup\{0\}\), \(d\) a proper divisor of \(p-1\), and gives \(|B|(|B|-1)\le d\). With \(d=n\), \(\omega_p\le(1+\sqrt{2p-1})/2\). On \(B_c^c\), \(G(1-G)\ge(1-c)G\); on \(B_c\setminus\{1\}\), \(G\le1\). This proves 4.2 with the positive part as printed. The actual trigger is \(\sum_{a\ne1}G(a)>\omega_p-1\), or \(\vartheta_\sigma>\omega_p\) for a nonnegative optimizer. Substituting the explicit HP upper bound only **guarantees** improvement above that bound; \(\vartheta_\sigma\sim\sqrt n\) does not imply zero correction. Applying 4.2 to \(G=F^2\) controls a fourth moment of a signed \(F\). There is no spread estimate at \(n^{1/6}\) from HP, and the idempotent exclusion uses the actual clique bound, not a strict cutoff at \(\sqrt n\). [Hanson and Petridis, Corollary 1.5, paper p. 5](https://arxiv.org/pdf/1905.09134)

**Square and planted controls (§§4.3–4.5).** The sections distinguish a finite LP experiment, long orbits and a heuristic. On 16 forward square orders \(5\le r\le61\), the second LP minimizes \(\sum_{B\setminus\{1\}}F\) subject to an objective within \(10^{-9}\) of the numerical optimum. A true lower bound \(r-2\) would force every term to be one because \(F\le1\). The explicit subfield row attains this value. The coclique-side minimum from its basic row and Cauchy–Schwarz is \((r-1)/(r+1)\) off the identity. The inferred formula \(D_q^2=r-2+(r-1)/(r+1)\) on those faces is numerical. Additional maximum-coclique character sums test exclusion of extra frequencies at the stated small orders. Neither double-precision zero detection nor minimizing a near-optimal face proves the conclusion at all square orders. In §3.4 the square interpolation suggests a diffuse row, but one was not exhibited with the required annihilator zeros. Finite caps cannot establish a limit for all \(c=o(r)\). Reverse-square terminal norms can exceed the inferred minimum even at tiny residual. For example \(r=31\) gives \(30.27324\) versus \(29.9375\); reversing the sign exchanges the two optimal faces.

For the Haar model, pairing with \(v_A=(\sqrt n/|A|)\mathbf1_A\) gives the exact plus mass \(1/\alpha\) on \(A\) and \(1/\alpha-1/\kappa\) off its root there for a normalized optimizer. At \(n=4096,\alpha=1\) the two seeds give terminal squared norms \(66.10\) and \(6.36\), while their \(4T\) energies are \(6.28,6.32\). This is evidence for a change in the **selected orbit limit**. The experiment does not minimize on every optimal face or produce a cofinal separation theorem. A sparse maximizer can tie a spread maximizer. A narrow relative win \(o(n^{-1/6})\) is harmless for (S⁻) **if there is an actual feasible spread pair** of the required norm and product gap. The Gaussian shift, growth law, general “exactly when”, and strictness of all implications in the model remain heuristic. The drift lower bound from R219 cannot supply an upper growth law by itself.

**Section 5 and the open gap (§6).** With unnormalized cyclic convolution and even inputs, \((v*v)_0=\|v\|^2\). The normalized Schur-square row \((v*v)/\sqrt n\) belongs to the minus cone and pairs to one with \(u\). Isolate the root \(u_0=1/\kappa\) to obtain \(\|v\|^2=\kappa\,\mathrm{Def}_-\); interchange the two signs to obtain \(\|u\|^2=\mathrm{Def}_+/\kappa\). The position identity follows by Parseval with the position rows meeting only at 1. The Schur bounds give \(\mathrm{Def}_\pm\le\sqrt n\). The two minima separate, but neither prime estimate is known. A choice with both deficits \(o(n^{1/6})\) suffices for (S), since the theta ratios and their reciprocals are bounded. For \(\mathcal E_p(8T)\), exact optimal pairs give the upper bound \(D_p^2\); the basic pair gives \(2+o(1)+[8(1-1/\sqrt2)+o(1)]T\). Thus the asserted upper bound with 2.35 and the lower bound \(\|z_b^0\|^2/4\) hold. The **sufficient-condition** gap from this \(O(n^{1/3})\) estimate to \(o(n^{1/6})\) is a factor \(n^{1/6}\) plus the little-oh saving. This is a comparison of upper bounds and objectives. It does not reduce the bound on the original \(D_p^2\), or establish a matching lower bound at primes.


## C. Independent census check

I recomputed both sign LPs, an optimal-face minimum, and the zero-floor orbit at **50 distinct primes**, from 5 through 24,989, including all the requested extrema. No saved basis, coefficient or root was used as an input to a solve. I used an inverse square generator, a full length-\(n\) real FFT and cosine constraints on inverse-pair position masses \(x_j\). The objective is \(1+\sum x_j\), the squared off-identity norm is \(\sum x_j^2/m_j\), with \(m_j=2\) on inverse pairs and 1 at the self-inverse index. The variables are free in sign. At small orders I solved cold LPs with HiGHS. At larger orders I used the independently evolved orbit to predict a basis, released doubtful equalities in spectral-slack coordinates, imposed all remaining primal inequalities, and refactored and checked each sign’s full binding system and strictly positive dual. The underlying Fourier LP and floating-point linear algebra are shared mathematical infrastructure.

At 29 and 97 I minimized the quadratic on the full numerical optimum face using only its objective equality and all spectral inequalities, then minimized the gradient on that face as a variational check. Separate coordinate-range LPs found maximum plus-side mass widths 1.47650 and 0.43791 respectively; minus-side widths were zero to precision. At 29 the census’s sample vertex gives 3.584802909 and the minimum is 3.129767567. At 97 its sample vertex already gives the minimum to printed precision, despite the face having extent. Strict positive dual multipliers plus an invertible square system imply uniqueness in exact arithmetic; a failed numerical strict-basis test by itself would say nothing about uniqueness.

| Independent recomputation | Largest absolute discrepancy against saved primary rows |
|---|---:|
| \(\vartheta_+\), 50 primes | \(5.79\,10^{-12}\) |
| \(\vartheta_-\), 50 primes | \(3.97\,10^{-11}\) |
| Minimum squared norm, 50 primes | \(2.60\,10^{-11}\) |
| \(\rho_b\), 50 primes | \(2.23\,10^{-16}\) |
| \(\kappa\rho_b\), 50 primes | \(1.44\,10^{-12}\) |
| \(4T\) squared energy, 50 primes | \(1.78\,10^{-15}\) |

Entries are rounded-up discrepancy bounds. The directly compared squared minima agree to about \(3\,10^{-11}\) in this sample. There is **no certified error bound** even for those rows, and no uniform number of guaranteed digits for the census; feasibility, conditioning, rank, complementarity and the defining optimal objective are all numerical. A small objective gap alone would give no such norm accuracy.

At four orbit-only primes 278,689, 1,000,033, 1,000,037 and 1,125,001 I recomputed the \(8T\) proxy squared norms as 5.626472109, 5.644241531, 5.665439653 and 5.643052228. Absolute differences from the saved runs were below \(6.3\,10^{-15}\) for energy, \(7\,10^{-16}\) for \(\rho_b\), \(2\,10^{-16}\) for product, and \(4.6\,10^{-13}\) for either direct convolution deficit. The terminal reciprocal roots impose theta reciprocity by construction. They do not give a minimum-norm or a posteriori theta certificate.

**Census reductions.** A separate Eratosthenes sieve identified exactly the 1,372 eligible primes in the CSV, ending at 24,989. There are 675 in class 1 mod 8 and 697 in class 5. The rankings, including lower outliers, come from primary LP rows in this range. The reported maxima are \(D_p^2=6.0284182284\) at 1,213, \(\kappa=1.4142135624\) at 5, \(\rho_b=1.0201835110\) at 317 and product \(1.1113689056\) at 13. The minimum product is 0.9886984226 at 613. The minus/plus deficit maxima are 4.72712853 at 97 and 4.16573147 at 1,213. The energy maximum is at 5,237; the .005/.1 hinge maxima are at 137/53. The bulk hinge is \(n^{-7/6}\sum_{i\ne0}(-\sqrt n z_b(i)-\eta d)_+^2\), with the full counting multiplicities.

The seven bin counts are 8, 16, 59, 193, 233, 432, 431. The final product interval is [0.9991858553, 1.0008608280] to outward rounding. The unweighted five-bin slopes against the log geometric-mean prime are \(-0.92277519,-0.88477987\) for RMS and maximum absolute product error. The stated changes in median norm and maximum scaled norm also reproduce. Plus-subgroup, minus-subgroup, smooth, near-square and \(12q+1\) filters contain 108, 30, 55, 65 and 94 primes; the two subgroup filters overlap at two. Their respective norm maxima occur at 6,073, 24,733, 97, 13,001 and 1,213. The last filter was chosen retrospectively. The bounded scan through subgroup order 64 reproduced all six witnesses and the first-on-ties choices, including orders 60 and 33 in the last interval. This search does not claim maximality over subgroup orders above 64 throughout those intervals. A monochromatic subgroup supplies a feasible competing row with value its order. Even order 34 at 130,969 and order 21 at 51,913 fall well below the corresponding LP value. Subgroup existence alone says nothing about which optimal face wins.

The large selection contains nine LP primaries and 18 proxy primaries. Across the nine same-prime overlaps the largest absolute norm/product differences were 0.005777981 and 0.00002751513. Across the seven top **saved** rows, the numerical feasible product brackets have envelope [0.9987172282, 1.0013160810] to the displayed precision, versus maximum absolute proxy error 0.000002851333 from one. Data above \(10^7\) were read and summarized only. The summary’s read-only mode regenerated its rankings byte for byte. The old-row checks use 12 fixed-table primes, eight with LP pairs, and 20 endpoint primes. Both the precision of those old files and the distinction between \(4T\), \(8T\), a long orbit and an optimal face matter. Small reporting roundings include \(6.29008\,10^{-12}\) printed as \(6.30\,10^{-12}\) in the nine-prime check and \(1.0000045057\) described by the outward upper value \(1.0000046\) on the high subgroup witnesses.

## D. Cross-tests and proof-program replays

Across **all 1,381 numerical LP primaries**, I rebuilt every \(\rho_N,\ 1\le N\le4T\) from saved signed roots. The largest \(\max(\kappa\rho_N-1,1/(\kappa\rho_N)-1)/\epsilon_N\) is 0.200137, at \(p=5,N=8\), also the maximum across endpoints. Maximum \(\|z_b\|^2/(4D_p^2)\) is 0.268315 at 61. Both endpoint hinges obey \(Z_\eta\le n\|z_b\|^2\). The all-row energy comparison tests the **combined** inequality. The census has no column for \(\mathcal E_p(8T)\).

For a direct intermediate test I solved the convex program independently at 5, 13, 17, 29, 37, 53, 97, 137, 317 and 613. In position masses its first term is just \(\sum x_j^2/m_j\) over both supports; the two root objectives are affine. I minimized the smooth objective and minimized its tangent linear functional over the full feasible cone pair for a numerical lower estimate. All ten give \(\|z_b\|^2/4\le\mathcal E_p(8T)\le D_p^2\) to tolerance. For example:

| \(p\) | \(\|z_b\|^2/4\) | \(\mathcal E_p(8T)\), numerical | \(D_p^2\), numerical |
|---:|---:|---:|---:|
| 13 | 0.628081 | 2.362410 | 2.500000 |
| 29 | 0.801934 | 3.083339 | 3.129768 |
| 97 | 1.075453 | 3.995739 | 5.781617 |
| 317 | 1.268339 | 4.790538 | 5.017182 |
| 613 | 1.387388 | 5.309621 | 5.486635 |

Across these cases the absolute primal/tangent differences are below \(2.3\,10^{-7}\). Some signed gaps reverse by up to \(3.2\,10^{-8}\) within solver tolerance; the two values are not outward-certified intervals. In particular one cannot infer an intermediate optimal value for every census row by substituting \(D_p^2\).

| Common prime | Census \(D_p^2\) | Census \(\kappa\) | Census \(\rho_b\) | Census energy at \(4T\) |
|---:|---:|---:|---:|---:|
| 1,009 | 5.05297529 | 1.00914366 | 0.98983779 | 5.01894928 |
| 1,013 | 5.46965690 | 1.01917363 | 0.98699336 | 5.55404009 |
| 4,861 | 5.58442478 | 0.99291953 | 1.00753290 | 5.59279263 |
| 10,009 | 5.45923898 | 1.00715655 | 0.99316644 | 5.46255076 |
| 100,049 | 5.64988259 | 0.99753879 | 1.00238624 | 5.64985701 |

The proof lane’s four common LP pair norms differ by at most \(4.25\,10^{-10}\) from these census values. Its available common root means and \(4T\) profile energies agree at printed precision. At 10,009 and 100,049 the *long-iterate* energies fall short of the LP minima by \(1.73\,10^{-6}\) and \(3.74\,10^{-5}\). At 1,000,033 the proof long iterate and the census \(8T\) proxy differ by 0.000372 in energy. None is a contradiction. At the four overlapping Section E optimal-minus rows, substituting the census \(\kappa\) and \(\|v_{\rm bulk}\|^2=\kappa\,\mathrm{Def}_--\kappa^2\) gives minimum hinge slack 0.03005 over the three thresholds. Across all 11 proof rows the maximum normalized pairing residual is \(8.89\,10^{-16}\) and the maximum measured \(\sqrt T\,|m-\rho_b|\) is 0.02251.

**Cap 8.** The table gives each sign’s largest **off-root** spectral entry of the computed minimum-norm optimal pair. A pair already under the cap witnesses the full capped value at that prime. At binding caps I solved the constrained LP. Products numerically equal to one are rounded here.

| \(p\) | Plus peak | Minus peak | \(\vartheta_+(8)\vartheta_-(8)/n\) |
|---:|---:|---:|---:|
| 5 | 1.0000 | 0.0000 | 1 |
| 13 | 1.5000 | 3.0000 | 1 |
| 97 | 3.6198 | 6.6689 | 1 |
| 317 | 5.0619 | 6.9512 | 1 |
| 613 | 5.6163 | 5.2974 | 1 |
| 997 | 4.9062 | 8.1401 | 0.9999504553 |
| 1,213 | 7.2880 | 6.5667 | 1 |
| 2,081 | 7.2686 | 6.4773 | 1 |
| 2,293 | 6.6064 | 7.9321 | 1 |
| 5,237 | 6.2345 | 6.5682 | 1 |
| 13,649 | 7.3027 | 7.1105 | 1 |
| 22,769 | 6.9471 | **10.3258** | **0.9997317462** |
| 24,989 | 6.7329 | 7.6280 | 1 |

All 50 peak pairs are in the small/upper audit outputs. At 22,769 the pricing LP released 226 slack coordinates on the minus side, checked reduced costs of the entire basis, and returned a peak of 8.000000000000007 with minimum spectral slack above \(-10^{-12}\). Cap 8 being free on the proof worker’s three primes is reproducible. Extending that observation to all primes already fails numerically. A fixed-cap loss at a finite prime is compatible with (U), which permits a varying cap and asks for an asymptotic rate.

I independently solved the signed opposite-subspace dual for both signs at \(c=3,4,8\) on five primes. Largest normalized primal/dual disagreement was \(1.24\,10^{-11}\). The census feasibility repair projects into \(J+P_\sigma\), adds a constant and restores mass; the result supplies an ordinary cone witness. The capped dual allows negative bulk and charges its \(\ell^1\) mass. On four re-evolved \(8T\) pairs, the repaired root product agrees with \(\kappa_{\rm lo}/\kappa_{\rm hi}\) to \(5\,10^{-15}\). At 1,000,033 it is 0.99268112, giving feasible objective about 7.9492 versus \(\|z_b\|^2/4=1.41115\). Using the reciprocal proxy roots would spuriously erase the gap penalty.

**Replay scope.** At the original step counts I replayed all 11 Section E, 60 arbitrary-pair, 54 capped, 16 square-face, three coclique and seven peak rows. I replayed all 20 planted rows at \(n=1024\) and both seeds around the transition at \(n=4096\) (six rows), and 26 of 36 floor-profile rows including \(n^{-1/6}\) on the largest prime and square in that experiment. I reduced the number of expensive instances, retaining the reported iteration counts. Scientific fields match their saved counterparts at serialized precision in these runs; timing fields were excluded. The arbitrary-pair identity residual peaks at \(5.69\,10^{-14}\); minimum distance-bound slack is 2.8195. The controls and planted results are finite floating point except where the algebra above supplies a proof.


Two small numerical wording points matter for reproducibility. The largest prime peak Rayleigh quotient in §4.4 is 0.2413257544 (1009), so “at most 0.24” is a rounded description. The largest planted reflection defect is \(5.0393\,10^{-13}\). In the census code `gap_abs` is computed as \(n\,\mathrm{fl}(\mathrm{fl}(\vartheta_+\vartheta_-)/n-1)\) with floating arithmetic throughout. At 24,317 the saved value is \(-4.22490265\,10^{-10}\); direct double multiplication followed by subtraction gives \(-4.22005542\,10^{-10}\). They express the same real formula with different roundoff. The claimed census maximum is for the saved column. A stripped-line comparison of all six census programs with all the R219 programs in this mirror found no common consecutive block longer than four lines; the longest was imports. This supplements the dependency and method inspection above, and cannot reconstruct author read histories.

## E. What remains of the first estimate

For the prime sequence, with the floor, root, delayed window and scaling in A, the proved sufficient implications are
\[
 \left.\begin{array}{l}
 {\rm (S)}:\ D_p^2=o(n^{1/6})\\
 {\rm (U)}:\ \exists c_p\ge1,\ c_p=o(n^{1/6}),\
 1-\vartheta_+(c_p)\vartheta_-(c_p)/n=o(n^{-1/6})\\
 \exists\tau'_p=o(n^{-1/6}),\ \tau'_p>0,\ \|z_*^{\tau'_p}\|^2=o(n^{1/6})
 \end{array}\right\}
 \Longrightarrow {\rm (S^-)}:\mathcal E_p(8T)=o(n^{1/6}).
\]
Each is a separate arrow. Then
\[
 {\rm (S^-)}\Longrightarrow \|z_b^0\|^2=o(\sqrt T)
 \Longrightarrow \|(z_b^0)_{-,{\rm bulk}}\|^2=o(\sqrt T)
 \Longrightarrow {\rm (Z)}\Longrightarrow {\rm (Tail)}
 \Longrightarrow \limsup_p\kappa_p\rho_b\le1 .
\]
Here (Z), `cand:zero-floor-negative-part`, is \(Z_\eta=\sum_{i\ne0}(-\sqrt n z_b^0(i)-\eta d)_+^2=o(n^{7/6})\) for **every fixed** \(\eta>0\). (Tail), `cand:delayed-window-negative-tail`, is \(\sum_i(E_i-U_i-\eta)_+^2=o(\sqrt n)\) for every fixed \(\eta>0\). D2 uses the *same* threshold: off root \(E_i-U_i=(x_i-C_i)/d+e_i\), \(x_i=(-\sqrt n z_b^0(i))_+\), \(C_i=|\sqrt n z_a^0(i)|+\sum_{a<t<b}\sqrt n A_{+,t}^\tau(i)\ge0\), with \(\|e\|=O(n^{1/6}\log(2+T))=o(n^{1/4})\). The marked component is eventually harmless. The hinge is 1-Lipschitz and \(d^2\sqrt n\sim16 n^{7/6}\). Dropping the credit gives the sufficient (Z). Keeping it gives the **least remaining statement for the first estimate**, equivalently
\[
 \forall\eta>0\text{ fixed},\qquad
 \sum_{i\ne0}(x_i-C_i-\eta d)_+^2=o(n^{7/6}).
\]
This last equivalence holds in both directions by the same norm error. Necessity of the uncredited (Z), an energy bound, or any static sufficient condition has not been shown. A persistent positive product excess on a prime subsequence refutes the credited tail. The necessary limsup by itself does not prove it. Under (S), \(D_p^2=o(T)\) gives full tracking \(\kappa_p\rho_b\to1\). Even (S⁻) gives this qualitative tracking: take its witnesses with bounded reciprocal root scales and \(\pi\to1\). The two individual root ratios to their optima then tend to one, since each is at most one. Their norms are \(O(1)+o(n^{1/12})\), and the endpoint drift error divided by \(b\) is bounded by \(\|z_b\|\max(\|u'\|,\|v'\|)/b=o(1)\). The two drift inequalities in B now bound the positive and reciprocal root averages, giving the claim by Cauchy–Schwarz. Tracking still permits \(\rho_b\) to follow \(1/\kappa_p\) away from one.

If \(\liminf\rho_b\ge1\) is supplied, the credited tail yields the **minus** theta upper half, \(\limsup \vartheta_-/\sqrt n\le1\), equivalently the plus lower half. The ordinary target also requires \(\limsup\vartheta_+/\sqrt n\le1\). Under full tracking, \(\rho_b\to1\) would give both halves. The ordered nonzero-frequency Jacobi estimate would supply the lower mark per the R219 roadmap; it has not been examined here. No proof presented derives (S⁻) or (U) from either theta half or even from the two values converging. In the other direction neither condition alone sets a unit root mean or supplies either half unconditionally on prime Paley localizations. Logical independence and strict strength over either half are unknown. The capped product compares to the product of the *actual* opposite optima, identically \(n\) before capping; it does not prescribe either individual value.

**Difficulty judgment.** Three rounds have made a sufficient route quantitatively easier to state and test: the admissible relative loss is now \(o(n^{-1/6})\) and the known upper-bound gap for the static objective has fallen by a power. They have not demonstrated that the first estimate is easier to prove than the theta limit. I would budget it as comparable in difficulty at present. The credit already forces a theta-root constraint, the available prime theorem acts on cliques at \(\sqrt n\), and no prime-specific comparison controls near-optimal spread to the required precision. The Walsh computation in B shows explicitly how badly field-general identities can miss the static criterion. This judgment about the available methods is weaker than a mathematical equivalence.

## F. Classification

| Status in this agent audit | Object and scope |
|---|---|
| Proved | R219 Section E, including the delayed mark comparison and the necessary product limsup as an implication. The \(11/\sqrt T\) variant holds for \(T\ge4\). D2 transfers (Z) with the stated floor, credit and threshold. |
| Proved | Optimal-face product and separation of minimizations, arbitrary-pair distance identity, normalized gap and occupation bounds, exact-pair and floor specializations, root-product rate, signed-pair bound, capped LP duality and norm bound on their stated domains. Both Schur deficit identities hold for the corresponding normalized even pairs. |
| Proved | Truncation inequality in 4.1, 4.2 using HP Corollary 1.5, the block mass identity, the Walsh one-sided obstruction and the stronger Walsh static order in B. The square subfield gives an explicit optimal row; the minimum over the entire face requires a separate argument. |
| Proved conditionally | Each of (S), (U), or the stated small positive-floor fixed point gives (S⁻). (S⁻) gives the endpoint energy bound, (Z) and the credited tail. Tail plus the lower root premise gives the minus-theta upper half. Reverse-square critical lower bound requires the measured premise \(\rho_b\to1\). |
| Finite evidence | All optimizer and minimum-norm numerics, root histories, residuals, cap costs, separately solved static objectives, square-face tests, coclique character exclusions evaluated in floating point, profile and planted trajectories, and fits. Prime enumeration, discrete subgroup sign tests, and byte digests have exact discrete meanings. |
| Heuristic or incomplete argument | Diffuse-plus-one-ray decomposition, Gaussian block shift, asymptotic planted transition and strict separations, universal spectral peak law, extrapolation of fitted slopes, sketch for long clique progressions. |
| Unproved, separately | Ordinary prime theta limit and each of its leading-constant upper halves; credited delayed tail; (Z); (S); (S⁻); (U); prime unit root mean; general square optimal-face rigidity; the second ordered Jacobi estimate. No cofinal prime obstruction was obtained. |


## Reproduction and integrity

All scientific runs used the specified interpreter from the frozen source root, single-thread OpenBLAS, and the audit prefix for new files. The largest newly evolved prime was 1,125,001; the discrete subgroup scan stopped at \(10^7\). A separate Euler-criterion reconstruction checked both largest subgroup orders on all 1,392 saved primes within the run cap. I did not run the seven higher orders. Each science command finished within the requested time limit. The LP solves used half-frequency matrices only up to the census upper endpoint; I avoided the main checkout and used its explicitly authorized interpreter only. No external message, acceptance record, dispatch or repository change outside the requested audit files was made.

The full command ledger follows. The initial four read-only commands were repeated to retain their explicit exit codes (first output retained, repeat status 0 in each case). Heredoc entries denote creation of the files whose text is preserved here; the report was assembled in successive sections. The patch tool removed two unused lines from final-checks.py and changed one wording in this report. Session polls only collected process output and exits. The external source lookup was a find for “Corollary 1.5” in the Hanson–Petridis PDF, successful. The final three read commands check the report digest, blind section and heading order. The report’s own hash is delivered outside the report to avoid self-reference.

<details>
<summary>Commands and shell exit statuses</summary>

```text
read  pwd; rg --files | sort
read  cat coordination/round-220-inflight.json coordination/drafts/round-220-dependency-assessment.json coordination/shared-obligations/round-220-before.json
read  cat docs/WORKFLOW.md; cat coordination/missions/round-220/*
read  cat coordination/checkpoints/round-219.md; cat research/gpt-isolated-audit-219.md
0  cat research/paley-220-pair-spread-census-orbit.py; cat research/paley-220-pair-spread-census-lp.py
0  cat research/paley-220-pair-spread-proof-checks.py
0  cat research/paley-220-pair-spread-proof-{capped,profile}.py; cat research/paley-220-pair-spread-census-summary.txt; cat coordination/checkpoints/round-219.md
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-checks.py squares --squares 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 --lp-max-n 2000 --out research/paley-220-audit-squares.csv > /dev/null
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-capped.py --primes 1009 1013 4861 --squares 31 47 71 --caps 3 4 5 6 8 12 16 24 --out research/paley-220-audit-capped.csv > /dev/null
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-checks.py planted --sizes 1024 --alphas 0 0.5 0.7 0.85 0.95 1.0 1.05 1.15 1.25 1.4 --seeds 220 221 --steps 30000 --out research/paley-220-audit-planted.csv > /dev/null
0  cat coordination/shared-obligations/round-220-before.json | tail -n 37; cat coordination/missions/round-220/*.brief.md; head -n 2 research/paley-220-pair-spread-census-rows.csv; head -c 1100 research/paley-220-pair-spread-census-small.jsonl
0  cat research/paley-220-pair-spread-census-structure.py; sed -n '25,115p' research/gpt-isolated-audit-219.md; rg -n '219|import|loadtxt|DictReader|read_text' research/paley-220-pair-spread-census-*.py
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-cocliques.py --squares 7 11 13 --out research/paley-220-audit-cocliques.csv > /dev/null
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-checks.py pairs --primes 1009 1013 4861 10009 --squares 31 97 --out research/paley-220-audit-pairs.csv > /dev/null
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-checks.py sectionE --primes 1009 1013 10009 10037 100049 100069 1000033 --out research/paley-220-audit-sectionE.csv > /dev/null
0  cat > research/paley-220-audit-independent.py <<'PALEY_AUDIT_EOF'
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-audit-independent.py energy 5 13 17 29 37 53 97 137 317 613 > research/paley-220-audit-energy.txt
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-checks.py peaks --primes 1009 10009 --squares 31 97 --levels 4 6 8 --steps 300000 --out research/paley-220-audit-peaks.csv > /dev/null
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-profile.py --primes 1009 10009 --squares 31 97 --steps 60000 --out research/paley-220-audit-profile.csv > /dev/null
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-audit-independent.py lp 5 13 17 29 37 41 53 97 101 137 281 313 317 353 457 461 613 733 997 1009 1013 1213 1297 1453 1481 2081 2293 3517 4493 4861 4969 5237 6073 6277 > research/paley-220-audit-small.txt
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-audit-independent.py proxy 278689 1000033 1000037 1125001 > research/paley-220-audit-proxies.txt
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-audit-independent.py lp 8689 9677 10009 10601 13001 13649 15073 16981 17477 18713 19441 22769 24317 24733 24809 24989 > research/paley-220-audit-upper.txt
0  sed -n '23,58p' research/gpt-isolated-audit-219.md; cat coordination/roadmaps/delayed-window-zero-floor-transport.md | head -n 78; cat research/paley-219-audit-orbit.py | head -n 120
0  head -n 2 research/paley-220-pair-spread-proof-{peaks,capped,pairs,squares,cocliques,profile,planted}.csv; cat research/paley-220-audit-{energy,small,upper,proxies}.txt | tail -n 20; cat research/paley-220-pair-spread-census-structure.py
0  cat research/paley-220-audit-energy.txt; cat research/paley-220-audit-{small,upper}.txt | awk '$8>8 || $9>8 || $10<0.9999'; cat research/paley-220-pair-spread-census-audit.csv; cat coordination/missions/round-220/optimal-pair-spread-proof.md | head -n 19; cat docs/WORKFLOW.md | head -n 36
0  rg -n 'Schur|independent|approximate|mass|291|lambda_eq|log n' research/native-claude-optimal-pair-spread-220.md | tail -n 30; cat research/paley-220-pair-spread-proof-capped.csv | rg 'square_.*,(3|4),' | cut -d, -f1,4,11,16,17; rg 'def |import ' theta.py
0  cat > research/paley-220-audit-cap.py <<'PALEY_AUDIT_EOF'
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-census-structure.py --select-only > research/paley-220-audit-structure.txt
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-audit-cap.py 22769 > research/paley-220-audit-cap.txt
0  rg -n 'ranked_closeout|proof_scope|failed_paths_and_open_bounds|Sufficient|Jacobi' research/round-219-acceptance.json | cut -c1-485 | head -n 24; cat research/paley-220-pair-spread-proof-capped.py | head -n 78; sed -n '13,44p' research/native-claude-audit-218.md
0  tail -n 22 coordination/missions/round-220/optimal-pair-spread-proof.md; cat research/paley-220-pair-spread-census-summary.py | tail -n 89; rg -n 'def |from ' research/paley-219-audit-root.py; cat research/paley-220-audit-{upper,cap}.txt | tail -n 8
0  rg -n 'Fej|whether|Walsh|gamma' research/native-claude-optimal-pair-spread-220.md | head -n 21; cat research/paley-220-audit-cap.txt; head -n 4 research/paley-220-audit-small.txt; cat research/paley-220-pair-spread-census-extended.py | head -n 105
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-census-summary.py --partial > research/paley-220-audit-rankings.txt
0  cat > research/paley-220-audit-tables.py <<'PALEY_AUDIT_EOF'
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-audit-tables.py > research/paley-220-audit-tables.txt
0  cat research/paley-220-audit-tables.txt; cat research/paley-220-audit-{structure,proxies}.txt; cat research/paley-220-audit-small.txt | awk '$1==97 || $1==317 || $1==613 || $1==1213 || $1==2081 || $1==1013' 
0  sed -n '521,617p' research/paley-220-pair-spread-proof-checks.py; sed -n '102,140p' research/round-219-acceptance.json; head -n 75 research/paley-219-audit-root.py; head -n 100 research/paley-220-pair-spread-census-audit.py
0  awk -F, '$1==4096 {print $2,$5,$NF}' research/paley-220-pair-spread-proof-planted.csv; awk -F, '/100049|313_reverse/ {print $1,$5,$NF}' research/paley-220-pair-spread-proof-profile.csv; cat research/paley-220-pair-spread-proof-peaks.csv | cut -d, -f1,34; cat research/paley-220-audit-small.txt | awk '$1==2293 || $1==137 || $1==53 || $1==5237'
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-checks.py peaks --primes 100049 1000033 --squares 313 --steps 300000 --out research/paley-220-audit-large-peaks.csv > /dev/null
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-profile.py --primes 100049 --squares 313 --exponents 0.16666666666666666 --steps 60000 --out research/paley-220-audit-critical-floor.csv > /dev/null
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-pair-spread-proof-checks.py planted --sizes 4096 --alphas 0.95 1 1.05 --seeds 220 221 --steps 30000 --out research/paley-220-audit-transition.csv > /dev/null
0  cat > research/gpt-isolated-audit-220.md <<'PALEY_AUDIT_EOF'
0  cat >> research/gpt-isolated-audit-220.md <<'PALEY_AUDIT_EOF'
0  cat research/paley-220-pair-spread-proof-squares.csv; cat research/paley-220-pair-spread-proof-planted.csv | cut -d, -f1,2,5,8,19,20,21 | tail -n 17; cat research/paley-220-pair-spread-proof-peaks.csv | cut -d, -f1,3,4,5,6,7,8; head -n 16 research/gpt-zero-floor-mass-trajectory-219.md; rg -n 'Haar|unit root' research/iteration-parity.md | head -n 5
0  cat > research/paley-220-audit-dual.py <<'PALEY_AUDIT_EOF'
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-audit-dual.py > research/paley-220-audit-dual.txt
0  wc -l research/paley-220-audit-{transition,large-peaks,critical-floor}.csv; awk -F, 'NR>1{if($8>mx){mx=$8;p=$1}}END{print p,mx}' research/paley-220-pair-spread-proof-profile.csv; sed -n '488,524p' research/paley-220-pair-spread-proof-checks.py; head -n 20 theta.py; rg -n 'signed|invariant|unique' research/iteration-parity.md | head -n 9
0  cat coordination/roadmaps/delayed-window-signed-sector-obstruction.md | head -n 178; cat research/paley-220-audit-dual.txt | tail -n 10; cat research/paley-220-audit-critical-floor.csv | tail -n 2
0  cat >> research/gpt-isolated-audit-220.md <<'PALEY_AUDIT_EOF'
0  tail -n 10 research/paley-220-audit-dual.txt; head -n 30 research/paley-220-audit-dual.txt | sort -grk6 | head -n 4; wc -l research/paley-220-audit-{transition,large-peaks,critical-floor}.csv; cat research/paley-220-audit-upper.txt | tail -n 1
0  cat > research/paley-220-audit-final-checks.py <<'PALEY_AUDIT_EOF'
0  wc -l research/paley-220-audit-{transition,large-peaks,critical-floor}.csv; cat research/paley-220-audit-dual.txt | head -n 30 | awk '{if($6<0){v=-$6}else{v=$6}; if(v>m)m=v}END{print m}'
0  awk -F, '$1==278689||$1==1526449||$1==2510041||$1==6126649||$1==1000237||$1==1000669||$1==10000357||$1==100237 {print $1,$18,$21}' research/paley-220-pair-spread-census-rows.csv; cat research/paley-220-audit-transition.csv | cut -d, -f1-5,10,13; tail -n 3 research/paley-220-audit-large-peaks.csv | cut -d, -f1-8
0  cat >> research/gpt-isolated-audit-220.md <<'PALEY_AUDIT_EOF'
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-audit-final-checks.py > research/paley-220-audit-final-checks.txt
0  cat research/paley-220-audit-final-checks.txt; cat research/paley-220-audit-dual.txt | head -n 3; wc -l research/gpt-isolated-audit-220.md
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-audit-final-checks.py > research/paley-220-audit-final-checks.txt
0  cat >> research/gpt-isolated-audit-220.md <<'PALEY_AUDIT_EOF'
0  shasum -a 256 research/paley-220-audit-*
0  cat > research/paley-220-audit-subgroups.py <<'PALEY_AUDIT_EOF'
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-220-audit-subgroups.py > research/paley-220-audit-subgroups.txt
0  cat research/paley-220-audit-subgroups.txt; rg '^## ' research/gpt-isolated-audit-220.md; sed -n '1,7p' research/gpt-isolated-audit-220.md
0  shasum -a 256 research/paley-220-audit-*
0  pwd; rg --files | sort
0  cat coordination/round-220-inflight.json coordination/drafts/round-220-dependency-assessment.json coordination/shared-obligations/round-220-before.json
0  cat docs/WORKFLOW.md; cat coordination/missions/round-220/*
0  cat coordination/checkpoints/round-219.md; cat research/gpt-isolated-audit-219.md
0  rg 'sublogarithmic-power scale' research/gpt-isolated-audit-220.md
0  cat >> research/gpt-isolated-audit-220.md <<'PALEY_AUDIT_EOF'
0  shasum -a 256 research/gpt-isolated-audit-220.md
0  sed -n '3,/^## Chronology and overlap after unlock$/{ /^## Chronology and overlap after unlock$/d; p; }' research/gpt-isolated-audit-220.md
0  rg '^## ' research/gpt-isolated-audit-220.md
```

</details>

**SHA-256 of the 28 audit programs and outputs**

```text
4b63af34776aeef7fc507aa08a19eb20901989730780a8b2ca3b85bde153545e  research/paley-220-audit-cap.py
a3fb2e7b5b515362952f368621c1f68072c1a0de710d57d4a17dee6fdf329061  research/paley-220-audit-cap.txt
55fd7fe0125468cc4111bfd492b0f328ebbb50e18d8e19c97f9b57146c0d5744  research/paley-220-audit-capped.csv
e78ef0c601362a196f1595a506be0de1b2c1a931a9fb85b797ec6623facc6e41  research/paley-220-audit-cocliques.csv
3f56249aa85205c4b0f53335a6d38e3a6883588e43f7cc03253a93496bbd2331  research/paley-220-audit-critical-floor.csv
e3654066047e9773b284575d3ffbbca7035815749c753a96379b0ea006529336  research/paley-220-audit-dual.py
8dd3d8c93c41148d6b9737b663f2ed7ce09adc4cdd5e6d07f98b7babc73ba473  research/paley-220-audit-dual.txt
d9c5bdad7711f44b456f14f442e16ec768e1f93d1b00033e6b4856f795598523  research/paley-220-audit-energy.txt
a783a4025ed02142226151bec3bf2689298be77f4b4c887907bff8d11fc10ae2  research/paley-220-audit-final-checks.py
dd5ad5e988b2757e0508bfa09b715e3828fbdf9ffffbbc0ca13b28bc5eb7d013  research/paley-220-audit-final-checks.txt
8611157eec61c34ae2b7ae4fed2d8998d96dba5944c09bec9194f99be5b9de88  research/paley-220-audit-independent.py
2a5aa25fb6c888387ab378eff002842a2b751552d5e841e1322e1ae036b2a318  research/paley-220-audit-large-peaks.csv
fb189796096266f05bc24246453d86ab72c9c54929c0fbb0b69634bb7af56386  research/paley-220-audit-pairs.csv
a4537d18660734a3e5d4f734aafd1bdf77cd89fea9336a3756b2743fdb7e8336  research/paley-220-audit-peaks.csv
6630ba3eff22cf034b2f6ce668d190451fdab929444ff75a4a91dca64a68ba6b  research/paley-220-audit-planted.csv
4538a6678c266397cf37c1b7aafda0da39c2fb8e9c6ae2bd0acea2bf583129bf  research/paley-220-audit-profile.csv
8c31e4aeb3443b1875d79ca76f21258dfd53167a779416e53deea3dbd71250f8  research/paley-220-audit-proxies.txt
fe7a26597c73cf27c3b659036279ab9181fedc3ef973f8f386e876b4c5dc836c  research/paley-220-audit-rankings.txt
0c5d50b4a13d82a346386f03521b19533e36210c15a92b8f7cd13f8484c052a1  research/paley-220-audit-sectionE.csv
3ba4f23f1dab38705b299374770b883f70cecfcc983ad3797126c1aa60022770  research/paley-220-audit-small.txt
1d435b24b764b9b16500dc34e047d93bef950e5854784887fb37c4845e283bdd  research/paley-220-audit-squares.csv
3839ffee55bd2788e45a985dcc15183aca95ce0fe1ea23d9bf788812c639d605  research/paley-220-audit-structure.txt
0e814a2a97aa40ae0b68f504b5aa5da8b1ca22ba261afd497499072f85f6e736  research/paley-220-audit-subgroups.py
f87ed039966595dbcb88fb2ca22c6a1fe8aa09ff80c9d8f4f672dc90d02f3482  research/paley-220-audit-subgroups.txt
d84dd8c7851d8295ea2afcff73a9a3ab2887951b0a6b8682f784d5ace096315a  research/paley-220-audit-tables.py
ad8bcd13e0b923065176bbd324c353b4e43d8e6b190775b14a43d4d4c409e2e9  research/paley-220-audit-tables.txt
5602a9055b0eefb150f107fb1bcfdb7d9e534a02c4da76e6dd53a7cc31ac9aa2  research/paley-220-audit-transition.csv
c7d67b59212df245b709749ca46c229f1a2eb962e797ba877b3d3be029ef7fbe  research/paley-220-audit-upper.txt
```

## Verdict

| Object | Verdict | Scope |
|---|---|---|
| R220 Claude proof report | **Correct with listed corrections** | The distance identity, improved sufficient gap, root rate, capped dual, truncation and clique inequalities survive. Restore the root/positive-part and quantifier qualifications. Correct the subgroup peak quotient and bulk maximum inequality. On the stated Walsh construction the static minimum actually has order \(T\); \(n^{1/6}\) is a valid lower obstruction, not its asymptotic order. Square rigidity and planted strictness beyond the finite observations remain unproved. |
| R220 GPT census report | **Correct as stated** as finite floating-point evidence | Enumeration, extremizers, optimal-face treatment, fits and structured selections reproduce. Section D specifies floating evaluation order and reporting precision. Agreement on the 50 independent LP pairs and four larger trajectories supplies no exact error certificate or cofinal inference. |
| R219 audit, Section E | **Correct as stated** | The credited tail forces the product limsup on this floor and window. The independent no-R8 rate holds. A unit lower mark remains a separate premise for the minus-theta upper half. |

**Strongest remaining obligation.** The first ordered task is the all-prime **credited** tail in E. The weakest static sufficient target exhibited by the pair-distance argument is `(S⁻)` at penalty \(8T\); exact-optimum spread (S) remains open as a stronger sufficient target. Neither the first task nor either ordinary-theta half is settled. The second ordered estimate stays paused.

**One recommended next assignment, for the user’s decision after the pause.** Prove or give a cofinal prime obstruction to the uncapping comparison (U). A single quantitative target is the infimum, over real \(c\ge1\), of the larger of \(c/n^{1/6}\) and \(n^{1/6}[1-\vartheta_+(c)\vartheta_-(c)/n]\). Prove it tends to zero, or bound it below by a fixed positive constant along a prime subsequence. The opposite-sign dual in B identifies exactly the mean/negative-mass inequality to prove. A proof supplies (S⁻), (Z) and the credited tail. A cofinal lower bound rules out this capped construction and leaves the direct pair program and credited tail open. A binding cap at isolated primes, including 997 and 22,769, does neither. An inconclusive result should identify the uncontrolled sign and negative-mass scale; it gives no basis to advance to the Jacobi estimate.

