# Independent mathematical audit of Paley R219

## Blind overlap section

**Shared estimate.** Both R219 reports study `cand:zero-floor-negative-part` on primes \(p\equiv1\bmod4\), with \(n=(p-1)/2\), \(z_0=0\), root weight one and zero bulk weights. Both take \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and \(y=\sqrt n\,z\). Their common target is, for **every fixed** \(\eta>0\),
\[
Z_\eta=\sum_{i\ne0}(-y_b(i)-\eta d)_+^2=o(n^{7/6}).
\]
They also examine D2’s sufficient estimates at \(b\) for bulk negative \(z\)-energy \(o(\sqrt T)\), maximum bulk negative \(y\)-depth \(o(T)\), and total \(z\)-energy \(o(\sqrt T)\). Claude’s static criterion addresses the two energy estimates. Both reference `cand:delayed-window-negative-tail` through R218 D2.

**Distinct mechanisms and open terms.** Claude uses cone drift to obtain the proposed necessary condition \(\limsup\kappa_p\rho_b\le1\), with \(\kappa_p=\vartheta_-/\sqrt n\) and \(\rho_b=b^{-1}\sum_{t<b}A_{+,t}(0)\). A fixed-point distance identity gives the proposed sufficient condition \(D_p^2=o(n^{1/6})\), minimizing over exact theta-optimal pairs. The prime-specific optimizer bound and the Jacobi pairing remain open. GPT measures signed mass deficits, step costs, bulk distributions and control trajectories through \(16T\). Its proposed analytic input is a uniform bound on accumulated deficit strong enough for the endpoint energy scale. The fitted decay and four sampled thresholds leave the all-prime quantifiers open.

**First checks after unlock.**

1. Match common prime, square and Walsh rows at identical integer times. Compare raw \(Z_\eta\), \(Z_\eta/n^{7/6}\), and the audit’s \(Z_\eta/(d^2\sqrt n)\), including \(\eta=0\) via bulk negative energy multiplied by \(n\). Compare depth divided by \(d\) versus \(T\), count Walsh cell multiplicities, and reverse the square multiplier for the negative spike. Both square signs share total energy and mass.
2. Reconcile \(E_N+\sum_{t<N}\|\delta_t\|^2=2\sum_{t<N}(1-g_t^2)\) against both outputs. Include the root in \(E_N,g_t\), exclude step \(N\), and retain negative deficits. Check Claude’s fixed-point budget bounds against GPT’s partial sums and speeds. Compare late energies at \(p=1009,1013\) separately from growing-order \(4T\) energies. Test the 5.6488 heuristic against GPT’s energies and moments, respecting the distinction between the residual field and bulk \(y\).
3. Test Claude’s cone lower bound against GPT’s endpoints using the same root activation, mean mass, threshold and bulk cone norm. Check the Walsh positive part in \((\sqrt2-1-\eta)_+^2\), especially above \(\sqrt2-1\), using recorded extrema. Check the square root-average premise separately. A finite orbit endpoint or LP residual alone cannot identify the minimum \(D_p\).
4. Recheck D2’s positive-floor sign \(E-U=-R_+\), its off-root term \((x-C)/d\) with \(C\ge0\), negative root sign and remainder norm. GPT’s zero-floor columns test the endpoint input. The projected positive-floor columns concern the downstream tail.

**Provenance.** Earlier sources identified by the reports include R8’s identities, R218 D2, audit code and saved comparisons, and the negative-spectrum, signed-sector and fixed-point drafts. These precedents are separate from the shared R219 endpoint work. Claude states it did not read GPT’s lane. Dispatch chronology, reciprocal access, pre-dispatch comparison and any effect on assignment choice are unknown. Remaining cross-report comparisons are unassessed.

## Chronology and overlap after unlock

This is an independent GPT agent audit. It is not human acceptance or mathematical certification. “Proved” records my mathematical check. Computations below use floating point unless explicitly identified as file hashes or integer counts.

The before-snapshot records 09:54:11.876466 UTC on 27 November 2026. The manifest records GPT requested at about 09:54:20 and its actual event interval as 09:54:21.995–10:07:48.154. Claude's launch return was bracketed between the GPT request and about 09:55:18.767. Its exact start, final timestamp and process exit code are unknown. The manifest records a successful handback and harness duration, and GPT exit 0. I did not infer precise Claude event times from that duration. The two mission exports describe proposals. The manifest describes launches. Both briefs prohibit reading the other lane. Actual read histories and independent verification of the process-list and worker-event records are unavailable here.

All 24 path-addressed manifest digests matched (five checkpoint/coordination inputs, four mission/brief files, eight GPT and seven Claude final files). Both exports' listed source digests and the parent digest in the before-snapshot matched. The comparison text agrees with the dependency draft. My replay of the trajectory analysis produced the coordinator's recorded stdout digest. The GPT final-message bytes and external event streams were absent, so its final-message digest and launch provenance cannot be independently authenticated in this packet.

The blind identification matches the single recorded shared candidate, including the time, floor, sign, threshold and scale. The mechanism/measurement split, common D2 dependency and controls were intentional before dispatch. The new optimizer, root-product and late-energy cross-checks arise from the completed work. The blind comparison supplies no reason to merge the two assignments. An actual alternative dispatch and any additional unrecorded comparisons remain unknown. Historical rederivation of R8, reuse of the R218 field indexing/cell model and old endpoint comparisons do not count as duplicate R219 discoveries. The coordinator's shorthand about form (c) needs the signed step subtraction below.

## A. Independent rederivation of R218 D2

Use the window in the blind section and counting norms throughout. Superscript 0 denotes zero floor. Unmarked symbols in this section use the positive floor \(w_0=1,\ w_i=\tau/n,\ \tau=1/T,\ W=1+(1-1/n)\tau\). Write \(\psi=\sqrt n\,\phi,\ A_\pm^*=\sqrt n A_\pm,\ \Delta z=z_b-z_a\); bars denote \(a\le t<b\). The projection identities follow by expanding \((I\pm K)/2=P_\pm+J/2\) and using \(Jz_t=0\). In particular \(P_-\delta_t=-P_-A_{+,t}\). Thus \(R_+=\sqrt n(\bar A_++P_-\Delta z/d)\). Replacing the unshifted average by the sum of \(A_{+,t}\) over \(a<t\le b\) gives \(R_+=U-E\), where \(E=\sqrt n(K\Delta z+\phi_b-\phi_a)/(2d)\).

Set \(r_t=Ky_t-(I-J)\psi_t\). Applying \(K\) to \(2\sqrt n\,\delta_t=K\psi_t-y_t\) gives \(r_t=-2\sqrt n K\delta_t\). Also \(J\psi_t=2g_t\mathbf1\). Substitution in \(E-U\), collecting the \(b\) activation separately, gives exactly
\[
\frac{A^*_{-,b}-\psi_a-\sum_{a<t<b}A^*_{+,t}}d
-\frac{g_b-g_a}{d}\mathbf1+\frac{r_b-r_a}{2d}.
\]
Off root take \(x=(-y_b^0)_+\) and \(C=|y_a^0|+\sum_{a<t<b}A^*_{+,t}\ge0\). Subtracting \((x-C)/d\) defines \(\rho\). The bulk activation replacements cost at most \(\sqrt\tau\) and \(2\sqrt\tau\) per entry. For \(D_t=z_t^\tau-z_t^0,\ V_t=\phi_t^\tau-\phi_t^0\), expand \(\|(D_t\pm KV_t)/2\|^2\) and add. The cross-floor loss \(Q_t=\sum_i(\phi_i^\tau\phi_i^0-z_i^\tau z_i^0-4\sqrt{w_i^\tau w_i^0})\) is nonnegative termwise by Cauchy–Schwarz. This gives
\[
\|D_{t+1}\|^2+\|D_{t+1}-D_t\|^2+Q_t+\tfrac12\|JV_t\|^2
=\|D_t\|^2+2\tau(1-1/n).
\]
The two scaled endpoint costs are at most \(\sqrt{2nb\tau}\) and \(\sqrt{2na\tau}\). The orbit map is nonexpansive, so \(\|\delta_t\|\le\|\delta_0\|\le\sqrt W\). Consequently
\[
d\|\rho\|_2\le3\sqrt{n\tau}+\sqrt{8n}+\sqrt{2na/T}+\sqrt n|g_b-g_a|+2\sqrt{nW}.
\]
For R8 (12), the two-time identity in B gives \(\sum_k(g_{k+\ell}-g_k)^2\le W\ell\) by telescoping from \(z_0=0\). Thus each doubling of a future block average costs at most \(\sqrt W/2\). At block length \(2^{\lceil\log_2 t\rceil}\ge t\), the initial energy budget \(\sum_{s<N}g_s^2\le NW\) bounds the average by \(\sqrt{2W}\). This proves the cited bound, including for the positive floor. Both masses are nonnegative. For \(T\ge2\), \(W\le3/2,\ a/T\le1,\ d\ge3n^{1/3}\). The last display divided by \(\sqrt n\) is at most \(3/\sqrt2+\sqrt8+\sqrt2+2\sqrt{3/2}+\sqrt{3/2}(\sqrt2+1.5+\log_2 T/2)\), which is below \(12\log(2+T)\) (check at 2 and compare derivatives). Hence \(c=4\) works for \(p\ge13\).

For the root sign let \(h=L_+(0)=1+(n-2)/(\sqrt p+1)\) for the nonnegative basic plus row of mean one, \(c_p=h/\sqrt n\to1/\sqrt2,\ C_p=\|L_+\|/\sqrt n=O(1)\) by Parseval. Orthogonal nonconstant supports give \(\langle L_+,R_-\rangle=ng\) with \(g=\overline{g_t}\). The minus projection correction has opposite sign to the plus one, \(R_-=\sqrt n(\bar A_--P_+\Delta z/d)\). Positivity gives \(c_p\bar A_-(0)\le g+C_p\epsilon\), \(\epsilon=\|\Delta z\|/d\le\sqrt{2W/d}\) by nonexpansiveness and the initial energy bound. The root activations multiply to one at each step, so their means multiply to at least one. Therefore \(m=R_+(0)/\sqrt n\ge c_p/(g+C_p\epsilon)-\epsilon\). Energy and Jensen give \(g^2\le W(1+a/d)=1+o(1)\). This proves \(E_0-U_0=-\sqrt n\,m<0\) eventually, independently of padding at \(p=5\).

Apply the 1-Lipschitz hinge with \(C\ge0\) at the **same** fixed \(\eta>0\). Its counting norm is at most \(\sqrt{Z_\eta}/d+\|\rho\|_2\), and the latter error is \(o(n^{1/4})\). Since \(d^2\sqrt n\sim16n^{7/6}\), (Z) suffices. Form (a) bounds the raw hinge by \(n\|(z_b^0)_{-,\mathrm{bulk}}\|^2\); form (c) majorizes (a). Under (b) the bulk hinge vanishes eventually and the squared delayed tail is \(O(n^{1/3}\log^2 n)\). The exact zero-floor identity is \(E_N^{\rm orb}=2\sum_{t<N}(1-g_t^2)-\sum_{t<N}\|\delta_t\|^2\). Bounding the signed sum alone suffices for (c); the equivalence stated in D2 retains both terms. D2 passes this first cross-model check.

## B. Proof-lane audit

**Projection, cone and LP conventions (§3).** All signs here refer to \(s(a)=\chi(1-a)\) on the nonzero squares. Expanding \(z=A_+-A_-,\ \phi=A_++A_-\) proves (3.1), \(z_{t+1}=P_+A_+-P_-A_-\), at either floor for a mean-zero state. The character sum on the square mask is −1 (expand its indicator into the trivial and quadratic characters off zero); hence the two nontrivial support sizes are n/2−1 and n/2. The two cones have orthogonal nonconstant components. Thus \(\langle u,v\rangle=n\bar u\bar v\), and the nonnegative root contribution alone implies \(\vartheta_+\vartheta_-\le n\). At mass \(\sum v=\sqrt n\), \(v=Jv-Kv\) gives \(v_i\le(1+\sqrt p)/\sqrt n\), hence \(\sum v_i^2\le1+\sqrt p\), even before omitting the root. The plus sign works with \(+Kv\). Projecting the increment gives \(\delta=P_+A_--P_-A_+\). Pairing with \(P_+v=0\) gives \(\langle\delta,v\rangle=\sqrt n\bar v\,g_t-\langle A_+,v\rangle\); for \(P_-u=0\) it gives \(\langle A_-,u\rangle-\sqrt n\bar u\,g_t\). No positivity is needed for these drift identities. The projection and drift calculations hold for general real symmetric reflections with the stated constant kernel; Paley-specific entry bounds, Fourier support and LP existence are used only where indicated. The fixed-point comparison applies whenever the comparison fixed point exists.

In the ordinary trace-one theta SDP the entries on edges vanish. Average a feasible matrix over translations of \(Q\), then write it as \(F(x^{-1}y)/n\). Its trace fixes \(F(1)=1\); PSD means \(\widehat F\ge0\); the objective is \(\sum_aF(a)=\widehat F(0)\). Real symmetric averaging allows real even rows. Thus support on \(1\) and \(s=+1\) corresponds to \(\vartheta(\bar H)\); support on \(1\) and \(s=-1\) corresponds to \(\vartheta(H)\). The LP ratio is invariant under rescaling. Translation is transitive since \(x\in Q\) and \(\chi(x-y)=\chi(1-y/x)\). Lovász's Theorem 8 applies to this complementary pair on **\(n\)** vertices, giving product \(n\). No self-complementarity assumption is needed. [Lovász, *On the Shannon Capacity of a Graph*, Theorem 8](https://people.orie.cornell.edu/miketodd/cornellonly/or637/lovshannon.pdf)

At a fixed point \(Jz=0\); (3.1) forces \(P_-u=P_+v=0\) for \(u=A_+,\ v=A_-\). Their common mean is positive and their entrywise product is \(e_0\); the cone pairing gives mean \(1/\sqrt n\). The root ratios attain both optima since their product is \(n\). Conversely for **any** two optimizers rescaled to this mean, product equality gives \(u_0v_0=1=\langle u,v\rangle\), hence disjoint bulk supports. Then \(\Phi(u-v)=u+v,\ K(u+v)=u-v\). In particular \(u_0=1/\kappa,\ v_0=\kappa,\ \gamma_*=-\log\kappa\). Parseval for \(u=\widehat F_+/\sqrt n,\ v=\widehat F_-/\sqrt n\) gives \(\|z_*\|^2=\sum_{a\ne1}(|F_+(a)|^2+|F_-(a)|^2)\). Ordinary squares suffice in the repository's real even convention; arbitrary real spectra need Hermitian inverse rows and absolute squares. Symmetrizing optimizers preserves optimum and cannot increase the minimum. The fixed set is closed and convex (also the image under subtraction of the compact convex normalized optimum faces).

Each nontrivial position support has size at most \(n/2\). Cauchy–Schwarz applied to its sum \(\vartheta_\sigma-1\) proves the stated lower bound \(2\sum_\sigma(\vartheta_\sigma-1)^2/n\ge4(1-1/\sqrt n)^2\). The two cone norm caps give the upper bound \(2(1+\sqrt p)-2=2\sqrt p\). In particular both normalized theta values are bounded above and bounded away from zero, by the entry bound and the product identity.

**Cone test (§4).** Normalize \(v\in\mathcal C_-\) by \(\sum v=\sqrt n\). Sum the drift from 0 to \(N-1\). Dropping the nonnegative bulk occupation gives \(-\langle z_N,v\rangle\ge\sum_{t<N}(v_0A_{+,t}(0)-g_t)\). In the opposite direction keep \(v_0(-z_N(0))_+\), bound the bulk by \(h\sum_{\rm bulk}v_i/\sqrt n\le h\) plus \(\|v_{\rm bulk}\|\,\|(-y_N-h)_{+,\rm bulk}\|/\sqrt n\). This proves 4.1 for \(N\ge1,\ h\ge0,\ \|v_{\rm bulk}\|>0\), with its stated signs. The bracket may be replaced by its positive part before squaring. At \(N=b,\ h=\eta d\), use \(\bar g_{[0,b)}\le1,\ |z_b(0)|\le\sqrt{2b}\), \(d/b\le1\), and the squared bulk norm cap \(1+\sqrt p\). This yields exactly
\[
Z_\eta\ge\frac{nb^2}{1+\sqrt p}
[\kappa\rho_b-1-\eta-\kappa\sqrt{2/b}]_+^2 .
\]
If an optimizer is root-only (possible at \(p=5\)), the undivided drift bound makes the bracket nonpositive directly. The prefactor divided by \(n^{7/6}\) tends to \(16/\sqrt2=8\sqrt2\). If the product exceeds \(1+\epsilon\) infinitely often, choose one fixed \(0<\eta<\epsilon\). Thus (Z) implies \(\limsup\kappa\rho_b\le1\). Equivalently \(\vartheta_+/\sqrt n=1/\kappa\ge\rho_b-o(1)\), using the uniform reciprocal bounds. The constant \(1/\sqrt2-o(1)\) for the zero-floor root average follows by the mark argument in A on \([0,b)\), \(W=1\), subtracting the \(O(b^{-1/2})\) projection correction.

**Controls and quantifiers.** For reverse squares, the annihilator \(A\) of \(\mathbb F_r^\times\) has \((r+1)/2\) elements and its indicator is minus-feasible for the reversed multiplier. The normalized root is \(2\sqrt n/(r+1)\to\sqrt2\), with squared bulk norm \(n(|A|-1)/|A|^2\sim\sqrt{2n}\). For Walsh use the \(m\)-point \(A_0\), \(n=2m^2\), and \(KV=-V\) for its centered indicator. Its root is exactly \(\sqrt2\), squared bulk norm \(2(m-1)\). The draft's root argument extends to zero floor: energy gives \(O(\sqrt T)\) for the norm, exterior cells have equal multiplicities and offsets \(O(\sqrt T\sqrt m/n)\). Bulk activation is even and 1-Lipschitz, so its \(W_0\) coefficient is \(O(\sqrt{T/m})\); the damped swap gives the same \(U_0\) bound. The \(V\) contribution at the root is also \(O(\sqrt{T/m})\). Uniformly up to \(b\) the root tends to zero, so \(\rho_b\to1\).

The resulting Walsh lower bound is \(8\sqrt2(\sqrt2-1-\eta)_+^2\) for the **liminf** of \(Z_\eta/n^{7/6}\). The ordinary square in §§4,9 and the verdict requires \(0\le\eta\le\sqrt2-1\). Above the transition 4.1 only gives zero here. For instance the largest saved Walsh depth is about \(1.653T\) at \(b\), so a threshold \(\eta=1\) already kills that finite hinge. At \(\eta=0\), \(Z_0\le n\|z_b\|^2\); Fejér's bound gives every Walsh fixed point squared norm at least \((2\sqrt2(\sqrt2-1)^2-o(1))n^{1/6}\), coefficient about 0.4853. No matching asymptotic upper is supplied. The earlier draft estimates the **credited, positive-floor** tail for \(0<\eta<\sqrt2-1\); division by \(d^2\sqrt n\) reconciles the constants, not the observables. The reverse-square corollary with that coefficient requires the additional asymptotic root premise, only measured here. The exact square LP values do not determine the growing-window average. “Sharp on both” should read “recovers the Walsh lower constant and is numerically close on both controls.” The Fejér inequality continues to hold on these models; the small-norm hypothesis loses its force.

**Fixed-point comparison (§5).** With \(a=\Phi(x)-\Phi(y),\ v=x-y,\ j=\mathbf1/\sqrt n\), the sum of the first two squared norms in the two-point identity is \((\|v\|^2+\|a\|^2-\langle j,a\rangle^2)/2\). Use \(\|v\|^2-\|a\|^2=2Q,\ \langle j,a\rangle=2(m(x)-m(y))\). Coordinatewise Cauchy–Schwarz gives \(Q\ge0\). Against an exact fixed point the telescope leaves \(\|z_*\|^2-\|z_N-z_*\|^2\). At the root \(Q\) contributes \(4(\cosh(\gamma_t-\gamma_*)-1)\); on the bulk it is twice the opposite-sign occupation. This proves 5.1 and gives each numbered consequence.

1. The distance to \(z_*\) decreases, so \(\|z_t\|\le2D,\ D=\|z_*\|\).
2. Total squared speed is at most \(D^2\); nonincreasing speed gives \(\|\delta_t\|^2\le D^2/(t+1)\).
3. \(\sum(g_t-1)^2\le D^2/2\). The one-time energy identity gives the signed partial sum \((\|z_N\|^2+\sum_{t<N}\|\delta_t\|^2)/2\le5D^2/2\).
4. \(\cosh x-1\ge x^2/2\) gives \(\sum(\gamma_t+\log\kappa)^2\le D^2/2\).
5. The nonnegative opposite-sign bulk occupation sum is at most \(D^2/2\).
6. On the bulk \((z_N)_-\le|z_N-z_*|+v^*\), and \((a+b-c)_+\le a+(b-c)_+\) for \(a\ge0\). The resulting norm is bounded by \(\sqrt n(\|z_N-z_*\|+\|(v^*-h/\sqrt n)_{+,\rm bulk}\|)\le2\sqrt n D\). The restriction on the second term matters at the root.

Minimizing proves \(Z_\eta\le4nD_p^2\) even at \(\eta=0\). In each fixed finite dimension the bounded orbit has a convergent subsequence; item 2 and continuity put its limit in Fix. Fejér monotonicity with respect to that very limit gives whole-orbit convergence. Hence \(D_p\le\sup_t\|z_t\|\le2D_p\); this proves the claimed equivalence with the **all-time** estimate. The limiting point need not be identified with the minimum-norm point. A bound on one iterate does not establish (S).

For an approximate point \(z'\), telescoping its iterates and comparing starts gives \(2\|z'\|+t\|Fz'-z'\|\). Equal means, \(u_0v_0=1\), and cone membership give \(F(u-v)-(u-v)=-K(\mathbf1_{\rm bulk}\min(u,v))\). Its squared norm is bounded by \(\sum_{\rm bulk}u_iv_i=n/(\vartheta_u\vartheta_v)-1\), where \(\vartheta_u,\vartheta_v\) are the attained ratios. At \(t=b\), \(b^2o(n^{-1/2})=o(n^{1/6})\). This and \(\|u-v\|^2=o(\sqrt T)\) suffice. For a positive-floor fixed point the cross-floor comparison gives \(\|z_b^0\|\le2\|z_*^{\tau'}\|+\sqrt{2b\tau'}\). The hypotheses \(\tau'=o(T^{-1/2})\), \(\|z_*^{\tau'}\|^2=o(\sqrt T)\) suffice, including \(\tau'=1/T\) if its norm meets the bound.

For real even feasible \(F\), \(F^2(1)=1\), position support is preserved and \(\widehat{F^2}=(\widehat F*\widehat F)/n\ge0\). Its objective proves \(1+\sum_{a\ne1}F(a)^2\le\vartheta_\sigma\) with equality iff it optimizes. Summing at an optimum pair gives 5.3. Also \((v*v)/\sqrt n\) is minus-feasible of mass \(\sqrt n\), and its pairing with normalized optimal \(u^*\) equals one. Since \((v*v)_0=\|v\|^2\) for even \(v\), the factor multiplying \(\sqrt n-\sum_{k\ne0}u^*(k)(v*v)(k)\) is \(1/u^*_0=\kappa\); on the other side it is \(1/\kappa\). The equivalence with (S) requires **existence of a choice** of optimal pair with both deficits \(o(n^{1/6})\); it does not require every optimal pair to spread. On forward squares the explicit subgroup row squares to itself, giving squared spectral norm \(r-1\) for that optimizer. This example alone does not minimize over the optimal face.

**External input and heuristic (§§6–7).** Hanson–Petridis, Corollary 1.5, gives \(|B|(|B|-1)\le d\) when \(B-B\subset Z_d\cup\{0\}\) for an order-\(d\) proper subgroup of \(\mathbb F_p^\times\). For \(d=(p-1)/2\) this is precisely \((1+\sqrt{2p-1})/2\) as the clique-size upper bound. For \(B\subset Q\), differences have the ratio sign because the factor from \(B\) is square; a nonsquare dilation handles the minus side. For nonempty \(B\), Parseval gives \(\sum|\widehat{\mathbf1_B}|^2/|B|=n\), root \(|B|\); hence the reported normalized bound for this subclass. It makes no assertion for an arbitrary optimizer. The ancillary identity in §6 for \(\|A_{-,b}\|^2-1\) follows by pairing \(-\sum_{t<b}\delta_t\) with \(A_{-,b}\), using \(P_+\delta_b=P_+A_{-,b}\). [Hanson and Petridis, *Refined Estimates Concerning Sumsets Contained in the Roots of Unity*, Corollary 1.5](https://arxiv.org/pdf/1905.09134)

Item 4 and Cauchy–Schwarz bound the average log-root error on **any** length-\(L\) window by \(D_p/\sqrt{2L}\). Thus \(D_p^2=o(T)\) suffices when \(L\asymp T\). At the fixed point \(z_*=K\Phi(z_*)\); its marked entry gives precisely \(1/\kappa-\kappa=n^{-1}\sum_{j\ne0}(\lambda_j/\sqrt n)|y_*(j)|-(\kappa+1/\kappa)/n\). The index sign is harmless because the symbol is even. “Uncorrelated” here means vanishing of this normalized mixed moment, not a Pearson coefficient with an uncontrolled denominator. This is an optimizer identity. The ordered second estimate is about \(L_+\) against the delayed **positive-floor** \(\bar A_-\) off the mark. The identity is not a proof of that estimate or its equivalence to it.

For §7 put \(B=|y_*|\mathbf1_{\rm bulk},\ Y_1=\sqrt n K e_0,\ G=KB\). Then \(y_*=(\kappa+1/\kappa)Y_1+G\); \(\langle Y_1,G\rangle/n=-\bar B/\sqrt n\), \(\bar B=2-(\kappa+1/\kappa)/\sqrt n\), and \(\|G\|^2/n=\|B\|^2/n-\bar B^2\). These last norm identities include **all output coordinates**. A bulk variance must subtract the root contribution \(G(0)^2/n\), which need not vanish before obtaining \(\kappa\to1\). Under the stated centered independent Gaussian/arcsine model with convergence of the moments used (weak convergence alone is insufficient), symmetry gives zero mixed root pairing, hence \(\kappa\to1\). The scalar equation then gives variance 1.64879510 and energy 5.64879510. The predicted raw fourth moment is \(24+24\sigma^2+3\sigma^4\simeq71.73\). The top trajectory rung reports 72.18–72.40 at \(4T\), and energy 5.65275–5.65670. These are different limits and observables from an exact optimizer law. The Gaussian model and both proposed limiting energies remain heuristic. Treat nominal independent-sample errors for deterministic, even Fourier coordinates as heuristic too.

## C. Independent trajectory checks

I used full physical \(z\)-coordinates, a direct length-\(n\) real FFT, the inverse square generator at primes, and independent updates of **both** square signs. For square-field arithmetic only, I used the packet’s root module. For Walsh I applied the sign flip on \(V\) and the \(U_0,W_0\) swap as physical vector projections on the invariant space; no weighted five-cell matrix or worker trajectory code was used. Every integer step through \(16T\), including the outgoing step, was checked. I recomputed signed deficits and cumulative costs, bulk extrema, all four raw hinges at \(b\), and the seven quantiles and four moments at the saved times. Both mod-8 classes are represented.

| Independently evolved family | Orders |
|---|---|
| Prime, first three rungs | 1009, 1013, 1021, 1033; 10009, 10037, 10061, 10169; 100049, 100057, 100069, 100109 |
| Prime, fourth rung | 1000033, 1000037, 1000081, 1000117 |
| Square, each sign | \(31^2,97^2\) |
| Walsh | \(m=4,8,16,32\) |

Across these 24 trajectories, maximum absolute discrepancies were below \(9.5\,10^{-15}\) for \(g\), \(1.1\,10^{-12}\) for either energy, \(7.2\,10^{-13}\) for signed partial sums, \(1.5\,10^{-15}\) for squared speed, \(6.4\,10^{-13}\) for bulk extrema and \(2.86\,10^{-9}\) for the **unnormalized** hinge sum. Quantile discrepancies were below \(3.0\,10^{-13}\), fourth moment discrepancies below \(4.3\,10^{-9}\). The largest square and top prime rung in the original tables were checked as saved CSV statistics only. No orbit above order \(10^7\) was run.

I regenerated the worker analysis from all 38,968 step rows, 457 bulk rows, 40 endpoints and the long-time CSV. Its stdout is byte-identical to the coordinator's recorded digest. I separately reconstructed the numerical tables and checked their precision. The pooled \(16,32,64,128\) signed-bin slopes at the last four rungs are −2.66872, −2.76173, −2.78805 and −2.74545. Subtracting the four-prime mean at each integer time gives the displayed log-RMS regression coefficients −0.54347 and −1.32004 on the balanced grid. At \(u=1024\), 47.66% of top-rung observations have negative deficit; signed and positive-part budgets cannot be interchanged. The original analysis enforces exclusive partial sums at each row. On the 20 saved primes the highest partial through \(16T\) is 3.749017 and the highest sum of positive deficits before \(4T\) is 3.743962. At the top prime rung the \(4T\) width is 0.00190242. The intervals in the verdict are values **at** \(4T\); the partial at time zero is zero.

For the three departure clocks in report order (sustained deficit, reverse depth, energy), the reverse-square triples are \((11,6,14),(13,4,19),(18,6,34),(23,6,57),(30,7,100)\). Listed Walsh triples for \(m=16,128,512,2048\) are \((12,12,21),(20,15,60),(26,17,117),(37,19,230)\). The reference is the same-time median of the nearest rung in log mean \(n\), and the sustained comparison requires four consecutive steps starting at \(t\ge2\). The fourth-moment growth in the controls, seven-quantile stability at large primes, and separation of the two square signs in forms (a),(b) reproduce. At \(p=10{,}000{,}121\) the raw hinge is 404525.93665 at the smallest threshold, 0.005. The three larger thresholds give zero.

**Presentation corrections.** At \(p=1009,t=4T\) the 25% quantile is −1.77648683, hence −1.776 to three decimal places (printed −1.777). Two displayed upper endpoints are outward roundings: \(3.78273856\,10^{-5}\) and \(3.04475854\,10^{-6}\) were printed \(3.79\,10^{-5}\) and \(3.05\,10^{-6}\). These enclose the data. No fitted exponent, departure clock or interpretation depends on these last digits. All decay rates, apparent plateaus, threshold vanishings, and distributional comparisons are properly restricted to finite floating-point evidence.

## D. Cross-lane tests and proof replays

For every common trajectory and saved proof fixed-point row I used \(D_{\rm num}^2=\|z_{\rm end}\|^2\). I tested, in order, cumulative squared speed through \(N=16T\) divided by \(D_{\rm num}^2\), \(2\sum_{t<N}(g_t-1)^2/D_{\rm num}^2\), peak signed partial sum through \(N\) divided by \(5D_{\rm num}^2/2\), and peak energy divided by \(4D_{\rm num}^2\). Checking the peak is important because the deficit can change sign.

| Frozen overlap | Speed ratio | Mass ratio | Signed-sum ratio | Squared norm ratio |
|---|---:|---:|---:|---:|
| Seven primes | 0.3092–0.3328 | 0.4841–0.5228 | 0.2622–0.2690 | 0.2500–0.2563 |
| Three squares, both signs | 0.0065–0.0655 | 0.0351–0.1237 | 0.1087–0.2122 | 0.1343–0.2488 |

All ratios are below one. Endpoint energies, negative energies and signed sums agree across these tables to \(4.8\,10^{-9}\) in their own units. The cone experiment gives 78 overlapping comparisons of \(Z_0,Z_{.005},Z_{.1}\), divided by \(n^{7/6}\); the largest discrepancy in the printed actuals is \(4.94\,10^{-10}\). Every measured cone lower bound is consistent with the other lane’s actual. The square/Walsh “88% to 99.9%” description fits the displayed rows approximately, but over the entire saved controls the actual range includes **85.72%** (Walsh \(m=4,\eta=.1\)) and 100% at \(m=4,\eta=0\). Finite small-threshold prime hinges can have size comparable to the bulk energy; the latter was never proved to be asymptotic to \(2.8n\).

| \(p\) | GPT energy, \(t=131072\) | Audit replay energy, \(t=150000\) | LP pair squared norm | \(\vartheta_-/\sqrt n\), LP | In original proof fixed table? |
|---:|---:|---:|---:|---:|---|
| 1009 | 5.052975289 | 5.052975289 | 5.052975289 | 1.009143660 | yes |
| 1013 | 5.469656905 | 5.469656902 | 5.469656902 | 1.019173633 | yes |
| 1021 | 5.024140100 | 5.024140100 | 5.024140100 | 1.017838669 | no |
| 1033 | 5.218823074 | 5.218823074 | 5.218823074 | 1.031781941 | no |

The last two are new comparisons obtained by running the proof program with LPs. The largest replay fixed-point residual in these four cases was \(7.90\,10^{-11}\). At the eight original small primes, small LP product errors and residuals give numerical agreement; they do not certify the orbit limit, exact LP optimum, minimum norm over the face, or the bound \(D_p^2\le5.72\). For example at 4861 the two squared norms are 5.584276818 and 5.584424783. At larger primes the proof estimates its optimizer by the last orbit root only. A rounded \(D_{\rm num}\) is a diagnostic substitution in 5.1; the theorem assumes an **exact** fixed point. No budget violation or discrepancy between the two time series emerged.

**Products.** The steps CSV contains no time-resolved signed root; the endpoint root alone cannot recover \(\rho_b\). From the independent runs and floating LPs, the eight smaller trajectory primes, in ascending order, give \(\kappa\rho_b=0.998889,1.005918,1.000781,1.004510,1.000274,0.999933,1.000101,0.999178\). For the next two rungs the 16T-root proxies give respectively \(0.999917,0.999851,1.000023,1.000015\) and \(0.999998,0.999988,1.000009,1.000011\). As a separate check, projecting each terminal activation onto \(J+P_\pm\) and lifting its minimum to zero produces two feasible ratios in exact arithmetic; their complementary product bounds \(\kappa\) from both sides. The per-order numerical brackets are in the orbit outputs, all within [0.99655,1.00346] and [0.99872,1.00120] on those two rungs. They are not outward interval certificates. With the proof lane's *longer* root proxies the common large primes 100049, 100069 and 1000033 give essentially the same near-one products. The four top primes exceed the run cap, and their products cannot be recovered from the supplied columns. Finite products slightly above one are consistent with a limsup of one; near-one products also occur when \(\rho_b\) tracks \(1/\kappa\). They do not establish \(\rho_b\to1\).

**Replay receipts.** The complete proof-lane D2 (11 primes), cone (37 vector-instance rows), and Schur (eight instances) files reproduce every printed scientific field, matching by instance and vector; timing columns vary. Schur is byte-identical. Max D2 projection/decomposition residuals are \(3.42\,10^{-13}\) and \(2.64\,10^{-15}\). The reduced fixed replay above includes new LP comparisons. Separate checks on seven primes test the new inequality in E, the cross-floor root cosh budget, and the four small-subgroup sign examples. Across those seven primes the largest normalized pairing residual was below 9 × 10⁻¹⁶ and the smallest hinge-inequality slack exceeded 0.030. The Schur square theorem is exact algebra. A square LP solver returning a squared norm \(r-1\) up to rounding checks the identity numerically; finite data do not distinguish exact optimum faces.

## E. What the first estimate costs in theta

There are two implications here. D2 goes from the uncredited zero-floor hinge (Z) to the positive-floor tail and does not run backwards. Nevertheless, **the credited tail has its own necessary root-product bound**. The following argument uses the projected row directly, so it does not require recovering the discarded credit. This refinement is my derivation in the unlocked audit.

1. For the positive-floor row and an optimal minus cone vector \(v\) with \(\sum v=\sqrt n\), the disjoint nonconstant supports give \(\langle R_+,v\rangle=g\sqrt n\), exactly, even though \(R_+\) can be signed. Write \(R_+(0)=m\sqrt n,\ v(0)=\kappa\). For fixed \(\eta>0\), set \(H_\eta=\|(-R_+-\eta)_+\|_2\). Since \(-R_+(i)\le\eta+(-R_+(i)-\eta)_+\),
   \[
   m\kappa\le g+\eta+\frac{\|v_{\rm bulk}\|}{\sqrt n}H_\eta .
   \]
   The tail states \(H_\eta=o(n^{1/4})\) separately at every fixed \(\eta>0\), and \(\|v_{\rm bulk}\|^2\le1+\sqrt p\). Thus \(\limsup(m\kappa-g)\le0\) by letting \(\eta\downarrow0\) **after** the prime limsup. A gives \(g\le1+o(1)\).

2. On this particular floor/window, \(m=\rho_b+o(1)\) unconditionally. Here are the needed changes of projection, floor and window. The projection correction at the root has magnitude at most \(\|\Delta z\|/d=O(T^{-1/2})\). Telescoping the cross-floor identity in A to \(b\) gives \(\sum_{t<b}Q_t\le2b\tau=8\); its root term is \(4(\cosh(\gamma_t^\tau-\gamma_t^0)-1)\). Hence \(\sum_{t<b}|\gamma_t^\tau-\gamma_t^0|^2\le4\). Both root activations are \(O(\log(2+T))\) uniformly through \(b\): the entry bound gives \(|(K\phi_t)(0)|\le2\sqrt{p/n}\,g_t\), R8 bounds \(g_t\) at both floors, and the damped scalar recurrence starts from zero. By the mean value theorem for the exponential and Cauchy–Schwarz, the two averages of \(A_+(0)=e^\gamma\) on \([a,b)\) differ by \(O(\log(2+T)/\sqrt d)\). Omitting the first \(a\) zero-floor times changes the full average by \(O(a\log(2+T)/b)\). Both errors vanish. This comparison would need rechecking at other floors or other windows.

3. It follows that the **tail itself** implies \(\limsup\kappa_p\rho_b\le1\). D2 by itself yields no such converse implication to (Z). For (Z) the same product bound follows separately from 4.2. For **either** tail hypothesis, an additional \(\rho_b\to1\) (indeed \(\liminf\rho_b\ge1\) suffices) yields \(\vartheta_-\le(1+o(1))\sqrt n\), or \(\vartheta_+\ge(1-o(1))\sqrt n\). This is one half of the stated theta limit. Neither the unit root premise nor the complementary upper bound on \(\vartheta_+\) is proved here. The roadmap's ordered nonzero-frequency inequality would give \(m\ge1-o(1)\) and hence also supply the required lower mark for this side. The root average is measured on finite samples; its prime limit is open. The unconditional lower mark near \(1/\sqrt2\) does not supply the constant one.

4. (S) implies (a),(c), (Z), and the tail. Indeed the same norm bound also controls the opposite sign's terminal hinge. It does not set \(\kappa\) to one. In fact under \(D_p^2=o(T)\), the **full** cosh loss in 5.1 gives \(\kappa\rho_b=1+o(1)\): with \(h_t=\gamma_t+\log\kappa\), \(\overline{\cosh h-1}=o(1)\) on \([0,b)\), and \(\overline{|\sinh h|}\le(\overline{\cosh h-1}\ \overline{\cosh h+1})^{1/2}=o(1)\). This tracks the optimizer's root, whatever its value. In particular under (S), the further hypothesis ρ_b → 1 would give the full theta limit, since then κ → 1. Conversely a theta-value limit gives no norm control in the supplied arguments. Whether one of (S) and the theta limit implies the other **on prime Paley localizations** is unknown. Calling them logically independent or claiming strict strength would require another argument. A value/spread distinction already occurs for transitive Cayley graphs in general: a group of order \(m^2\) partitioned into cosets of a subgroup of order \(m\), with edges within each coset, has both theta values \(m\). On the subgroup support, achieving objective \(m\) forces every one of its \(m\) position coefficients to be one, since positive definiteness and \(F(1)=1\) give \(|F(a)|\le1\). The resulting squared bulk position norm is \(m-1\). This illustrates the missing implication from a value alone, without making a prime counterexample claim.

A cofinal violation of (Z) alone still leaves the credited tail undecided. A cofinal positive gap \(\kappa_p\rho_b\ge1+\epsilon\) is different: the argument above would refute **both** tails along that sequence, irrespective of a numerical estimate for the credit. Neither event is established at primes.

## F. Status by statement

| Status | Statements and scope |
|---|---|
| Proved in this agent check | R218 D2 with its actual credit, root sign and unchanged threshold; the three sufficient implications; the two cone drifts, product identity for the stated graphs, fixed-point/optimizer correspondence, 4.1–4.2, and the resulting necessary root-product bound. The direct implication from the credited tail to the same necessary bound is derived in E. |
| Proved in this agent check | The two-point identity; 5.1 items 1–6 with bulk restriction in item 6; \(Z_\eta\le4nD_p^2\), the all-time equivalence, both approximation inequalities, Schur identities, elementary bounds on \(D_p\), HP on the clique subclass and the corrected Walsh liminf and fixed-point lower bounds. The square cone construction and square theta values are exact. |
| Proved conditionally | (S) gives window forms (a),(c), (Z) and the delayed tail. Either approximate-pair criterion in B gives (c) under its stated norm and gap/floor hypotheses. Either tail plus the unit lower root premise gives the minus-theta upper half. A reverse-square lower bound at the Walsh coefficient follows if the reverse-square root average tends to one. |
| Finite evidence | All LP solutions, orbit limits estimated by terminal iterates, ratios, residuals, distribution tables, departure clocks and fitted exponents. Numerical closeness to a lower bound does not show equality. The order-dependent small-prime plateaus and the increasing-order \(4T\) plateau concern different regimes. |
| Heuristic | Independent Gaussian residual, the associated optimizer law/energy, and power-law extrapolation outside the fitted bins. \(4\sqrt2\) is also a candidate numerical level. |
| Unproved | The ordinary theta limit on all eligible primes; either leading-constant upper bound without extra hypotheses; the positive-floor delayed tail; (Z); (S); \(\rho_b\to1\) at primes or reverse squares; the ordered nonzero-frequency Jacobi bound; equality in a limiting control tail from 4.1 alone. No prime counterexample was obtained. |

## Reproduction and integrity receipts

All shell invocations below ran in the isolated mirror. Each line gives the shell exit status, followed by the command. The first table-check invocation failed while parsing a superscript exponent. I corrected my parser and reran it. All science runs finished. The only external material consulted was the two primary papers linked in B, by title/theorem search and PDF lookup. The saved stdout, input comparisons and per-column errors are in the audit-prefixed files. I used the patch tool to create the four audit programs and this report, and to correct the superscript parser. Session polls collected the exits of the listed commands, without launching new processes. The report's own digest is supplied separately at delivery to avoid self-reference.

<details>
<summary>Command ledger</summary>

```text
0  pwd && rg --files | sort
0  cat coordination/round-219-inflight.json coordination/drafts/round-219-dependency-assessment.json coordination/shared-obligations/round-219-before.json
0  cat coordination/missions/round-219/*
0  cat docs/WORKFLOW.md coordination/checkpoints/round-218.md
0  cat coordination/roadmaps/delayed-window-negative-spectrum.md coordination/roadmaps/delayed-window-terminal-occupation.md
0  cat coordination/roadmaps/delayed-window-zero-floor-transport.md coordination/roadmaps/delayed-window-signed-sector-obstruction.md
0  cat research/astra-iterate-8.md research/smoothing.md
0  rg -n -A62 '### D2|## D2' research/native-claude-audit-218.md
0  rg -n 'def |add_argument|__main__' research/paley-219-zero-floor-proof-{checks,schur}.py
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-zero-floor-proof-checks.py d2 --primes 13 101 1009 1013 10009 10037 100049 100069 1000033 1000037 3162317 --out research/paley-219-audit-d2.csv
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-zero-floor-proof-checks.py cone --primes 541 757 1009 1013 10037 4861 10009 51913 100049 1000033 --squares 31 97 313 997 --walsh 4 8 16 32 --lp-max 10100 --out research/paley-219-audit-cone.csv
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-zero-floor-proof-checks.py fixed --primes 1009 1013 1021 1033 --steps 150000 --lp-max 1100 --out research/paley-219-audit-fixed.csv
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-zero-floor-proof-schur.py --primes 541 757 1009 1013 4861 5021 --squares 31 47 --out research/paley-219-audit-schur.csv
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-mass-trajectory-analyse.py > research/paley-219-audit-analysis.txt
0  head -n 2 research/paley-219-{mass-trajectory-{steps,endpoints,bulk,long},zero-floor-proof-fixed}.csv
0  cat coordination/roadmaps/delayed-window-signed-sector-obstruction.md
0  cat square_control.py | head -n 165
0  cat research/paley-219-mass-trajectory-analyse.py
0  sed -n '155,195p;336,495p' research/paley-219-zero-floor-proof-checks.py
0  head -n 60 research/smoothing.md && cat research/astra-iterate-8.md | head -n 150
0  cat research/paley-219-audit-analysis.txt
0  cat research/paley-219-mass-trajectory-analyse.py
0  rg -n 'repair|pinning|Jacobi|root activation|theta|修复' research/native-claude-audit-218.md coordination/roadmaps/delayed-window-zero-floor-transport.md research/round-218-acceptance.json | cut -c1-800 | head -n 105
0  cat research/paley-219-mass-trajectory-endpoints.csv | cut -d, -f1-5
0  cat research/square-order-control.md | head -n 55
0  cat coordination/roadmaps/delayed-window-zero-floor-transport.md | head -n 105 && cat theta.py | head -n 90
0  cat research/paley-219-zero-floor-proof-cone.csv | cut -d, -f1,6,10,11,20-24 | tail -n 12
0  cat research/paley-219-zero-floor-proof-fixed.csv | cut -d, -f1-9,18,34-39
0  cat research/paley-219-mass-trajectory-run.py | head -n 160
0  cat coordination/shared-obligations/round-219-before.json | tail -n 28
0  cat research/round-218-acceptance.json | tail -n 39 && rg -n 'both sides|both signs|one side|upper bound|upper-primes|theta-minus|two estimates' coordination/round-218.json | cut -c1-900 | head -n 45
0  sed -n '108,160p;207,292p' research/paley-219-zero-floor-proof-checks.py
0  cat research/paley-219-zero-floor-proof-schur.py
0  cat research/paley-219-zero-floor-proof-cone.csv | head -n 2
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-audit-orbit.py > research/paley-219-audit-orbit.txt
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-audit-orbit.py --large > research/paley-219-audit-orbit-large.txt
0  wc -l research/paley-219-audit-{d2,cone,fixed,schur}.csv research/paley-219-audit-orbit*.txt && tail -n 3 research/paley-219-audit-orbit.txt
0  sed -n '1,75p' research/native-claude-zero-floor-negative-part-219.md && sed -n '150,190p' research/native-claude-zero-floor-negative-part-219.md
0  rg -n 'half|both|repair|修复' research/gpt-delayed-window-tail-prime-input-218.md | head -n 18
0  cat research/paley-219-audit-fixed.csv | cut -d, -f1-9,34-39 && rg -n 'unsuppl|accepted|proof_scope|ranked' research/round-218-acceptance.json | head -n 12
0  tail -n 2 research/paley-219-audit-orbit-large.txt | cut -c1-280 && wc -l research/paley-219-audit-{d2,cone}.csv
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-audit-compare.py > research/paley-219-audit-comparison.txt
0  rg '^product' research/paley-219-audit-orbit*.txt
0  head -n 34 research/paley-219-zero-floor-proof-checks.py && cat research/paley-219-audit-d2.csv | cut -d, -f1,7,8
0  tail -n 42 research/paley-219-audit-comparison.txt
0  awk -F, 'NR>1 && $3==131072 {print $1,$4,$10}' research/paley-219-mass-trajectory-long.csv
0  cat research/paley-219-audit-orbit.txt | tail -n 8 | cut -c1-230
0  shasum -a 256 research/paley-219-audit-*
1  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-audit-tables.py > research/paley-219-audit-tables.txt
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-audit-tables.py > research/paley-219-audit-tables.txt
0  cat research/paley-219-audit-tables.txt && rg '1\.94|1\.9|88%|varian|zero-floor' research/native-claude-zero-floor-negative-part-219.md | tail -n 9
0  OPENBLAS_NUM_THREADS=1 /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-219-audit-root.py > research/paley-219-audit-root.txt
0  awk -F, '$6=="lp_optimal_minus" {print $1,$10*$11}' research/paley-219-zero-floor-proof-cone.csv
0  rg '^prime_(541|757|4861|51913),' research/paley-219-zero-floor-proof-cone.csv | cut -d, -f1,6,10,11
0  awk -F, '$1=="prime" && $2==10000121 && $6==684 {print}' research/paley-219-mass-trajectory-bulk.csv
0  cat research/paley-219-audit-root.txt && rg -n 'correl|outside|root estimates' research/native-claude-zero-floor-negative-part-219.md | head -n 4
0  shasum -a 256 research/paley-219-audit-*
0  shasum -a 256 research/gpt-isolated-audit-219.md && rg '^## ' research/gpt-isolated-audit-219.md
0  sed -n '/^## Blind overlap section$/,/^## Chronology and overlap after unlock$/{ /^## /d; p; }' research/gpt-isolated-audit-219.md
```

</details>

**SHA-256 of audit programs and outputs**

```text
aeb8bdb6a9804b0fb8dfcba43b8ce8c00a1d85834f4cfe42cb6494965a419dcc  research/paley-219-audit-analysis.txt
50146a3fd61ce595333a741468bdf7137764f048b3ac34ce5fff7eb25f7a6c82  research/paley-219-audit-compare.py
00f48e54e07078f8cdea6d0f86263fb1c1c5a913ef81015a2a52a223fc68b181  research/paley-219-audit-comparison.txt
a55ba4093a2bc0bef09933da52b1556380e6de698614e2f6b45a94ab8651be3a  research/paley-219-audit-cone.csv
90591abaff63db3345dc5ef4fca9e76c6261d3df56c646de6a6cac6f6c8687e8  research/paley-219-audit-d2.csv
0820925dd4ac9bc50ba57cbda8489a11b2fda5ad881c39ec57707cbcc53d863a  research/paley-219-audit-fixed.csv
f3252e1116c2669e9317a04ca1461f28c351b2cedc73fa6bba6d7e90a4cef473  research/paley-219-audit-orbit-large.txt
968b64fb2cbdfcb4cd05b89ca64cac493068c07942ee39c99f75c7b7557590b6  research/paley-219-audit-orbit.py
339c73447c442a1c51c0ae8e6419614f5f9d75702ca6822f6b788e42b1dc7289  research/paley-219-audit-orbit.txt
cef39c1bc7b59ab175014c2a8af95406fdf143ace9a8d94326af0be79723a355  research/paley-219-audit-root.py
2737b7c061e035486045831a0bac2fdb33ea1b7893ec146ab4881df56562a491  research/paley-219-audit-root.txt
473fc751551c91deeb83a30667c4dd5735ac8fb6057ccb2fe7ce9f23ac4d2df9  research/paley-219-audit-schur.csv
b837263bb4bc234a1ff11e2921e9259c182d23e97e0296684b75b51c391484d2  research/paley-219-audit-tables.py
4111c68bf08d568d5d50614d2d8c850d3d18cb1f11293994f3da56f297badba3  research/paley-219-audit-tables.txt
```

## Verdict

| Object | Verdict | Scope |
|---|---|---|
| Claude proof report | **Correct with listed corrections** | The conditional route, cone obstruction and D2 recheck survive. Restore the positive part or restrict the Walsh threshold, state a liminf and a conditional square comparison, quantify optimizer spread existentially, retain the even/bulk conventions, and read computed endpoints as numerical approximations. The optimizer pairing and the ordered delayed pairing are different statements. |
| GPT trajectory report | **Correct with listed corrections** | The finite evidence, fits and comparisons reproduce. Correct the \(p=1009\) quartile’s last digit and read the two upper endpoints specified in C as outward roundings. The range 3.33577–3.73939 is for the signed sum evaluated at \(4T\). |
| Proposition D2 of R218 | **Correct as stated** | First cross-model mathematical check, with \(c=4\) valid for \(p\ge13\), eventual root sign, and a sufficient implication at every fixed positive threshold. |

The ordered first obligation remains the credited all-prime tail. The strongest surviving static sufficient estimate proposed this round is \(D_p^2=o(n^{1/6})\). It controls every time and asks more than the endpoint reduction requires. No part of the all-prime ordinary theta limit has been certified.

**One next assignment.** Prove or give a cofinal prime obstruction to existence of an even theta-optimal pair with \(\sum_{a\ne1}(F_+(a)^2+F_-(a)^2)=o(n^{1/6})\), using the two Schur convolution deficits of 5.3. A proof would discharge (S), (Z) and the first ordered tail, allowing the ordered Jacobi estimate to proceed. A lower bound at scale \(n^{1/6}\) must hold for **every** optimal pair on the proposed subsequence to rule out this route. Such an obstruction alone leaves the actual tail open; a further cofinal gap \(\kappa\rho_b>1+\epsilon\) would rule out the credited tail by E. If neither bound is found, report which optimizer deficit remains uncontrolled at that scale and retain the credited tail as the first obligation.
