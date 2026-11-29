# R260 · Binary marking of the cold prime orbit

Sole GPT investigator's report for `cand:delayed-window-negative-tail`. The R259 coordinator record and ten frozen research inputs matched the assigned SHA-256 values. R259 is the latest acceptance in this checkout. This report is an investigator assessment.

## Normalization and terminal

Fix η>0 independently of the prime p≡1 mod 4. Write n=(p−1)/2, T=ceil(cuberoot(n)), a=floor(sqrt(T)), b=4T, d=b−a, l=a+1, h=b−1, I=[l,h]∩ℤ, G=log(2+T). Norms count frequency sites. On the cyclic group of order n, K is the unitary Fourier conjugate of c(j)=χ(1−g^{2j}) for a primitive root g. Its symbol is real, even, and has its only zero at the physical identity. Thus K is real symmetric, K²=P=Id−11*/n, K1=0, and k=Ke₀ satisfies k₀=−1/n and ‖k‖∞≤√p/n (R259 prime-column bound).

Both orbits start at zero and update by (z+Kφ)/2, φᵢ=√(zᵢ²+4wᵢ). The root weight is one in both. Write x for the cold orbit with zero bulk weights, z for the warm orbit with bulk weights 1/(nT), and Aₜ=(φₜʷ+zₜ)/2. With cη=ηd/√n, take the bulk hinge gᵢ=[−x_b(i)−|x_a(i)|−Σ_I Aₜ(i)−cη]₊ and g₀=0. Write H=‖g‖, v=g/H for H>0 and zero otherwise, S=supp(v), D=cη‖v‖₁, C_v=Σ_I〈Aₜ,v〉. Testing the hinge gives H=−〈x_b,v〉−〈|x_a|,v〉−D−C_v. There are d threshold units and d−1 warm occupations. By R220 §E the original first tail at the same fixed threshold is equivalent to nH²=o(n^{7/6}), hence to H=o(T^{1/4}). We have H²≤E_b=‖x_b‖²≤2b and |S|cη²≤E_b.

## Affine telescope, centered loss and the two marked rows

Let γₜ=√(xₜ(0)²+4), εₜ=2/γₜ, mₜ₀=xₜ(0)/γₜ. On the bulk choose mₜᵢ=sgn(xₜᵢ) off zeros and either unit sign on each exact-zero inversion orbit. For a deformed schedule allow any even unit signs on S, with honest signs elsewhere. Put Mₜ=diag(mₜ) and eₜᵢ=|xₜᵢ|1_{mₜᵢxₜᵢ<0} on the bulk, eₜ₀=0. For either schedule

$$
\phi_t^0=M_t x_t+2\epsilon_t e_0+2e_t.
$$

Indeed γₜ−xₜ(0)²/γₜ=4/γₜ, and a wrong bulk slope changes |x|−mx from zero to 2|x|. Here e₀ in the root source denotes the unit coordinate vector. Use one linear map per fixed slope schedule, with u_b(f)=Pf, Lₜf=Ku_{t+1}(f), uₜ(f)=(u_{t+1}(f)+PMₜLₜf)/2. Recompute this map when changing slopes. Every forward xₜ is centered. Pair its update with u_{t+1}, then sum from l to h. This gives

$$
H+B^c+D+C_v+Z+F=0,\quad B^c=\langle x_l,u_l(v)\rangle+\langle |x_a|,v\rangle,\quad Z=\sum_I\epsilon_t(L_tv)_0,\quad F=\sum_I\langle e_t,L_tv\rangle. \tag{1}
$$

Replacing x_l by x_a in the first pairing changes its value by at most ‖x₁‖≤1 by nonexpansiveness. The signed prefix itself can be of decision scale. All following exact identities use x_l.

Write Δuₜ=u_{t+1}−uₜ **at fixed terminal**, μₜ(f)=mean(MₜLₜf). On centered vectors K is isometric. Applying the squared midpoint formula and subtracting the constant component gives the exact loss

$$
\|u_{t+1}\|^2-\|u_t\|^2=\|\Delta u_t\|^2+\tfrac12\epsilon_t^2(L_tf)_0^2+\tfrac n2\mu_t(f)^2. \tag{2}
$$

The root is smooth, and every chosen bulk sign has square one even at a tie or a deformation. Summed loss is ≤‖Pf‖². For rₜ(f)=〈k,uₜ(f)〉, sₜ(f)=uₜ(f)(0), R_{σ,t}=rₜ−σsₜ, we have (Lₜf)₀=r_{t+1} and 〈k,Lₜf〉=s_{t+1}. Thus 2rₜ=r_{t+1}+〈k,MₜLₜf〉 and 2sₜ=s_{t+1}+mₜ₀r_{t+1}−μₜ. Set q_{σ,t}=(γₜ−σxₜ(0))/2, so q₊q₋=1 and qσ(1+σmₜ₀)=εₜ. Substitution gives for each sign

$$
\epsilon_t r_{t+1}(f)=\sigma q_{\sigma,t}\langle(1+\sigma m_t)k,L_tf\rangle+2q_{\sigma,t}\Delta R_{\sigma,t}(f)+\sigma q_{\sigma,t}\mu_t(f). \tag{3}
$$

In particular the minus donor and minus mean both have negative coefficients. The suppressed root in the donor sum has sign σ and equals σk₀εₜr_{t+1}(f).

Inversion of squares preserves c since χ(−1)=χ(g^{2j})=1. Frequency reversal commutes with K and P. Both orbits, both floors and the hinge are even, hence so are all masks and rows applied to even inputs with the stated tie convention. An inversion atom is a pair {i,−i} or the singleton n/2 when present. Site zero is excluded. Put Pₜ={i≠0:mₜᵢ=+1}, Nₜ={i≠0:mₜᵢ=−1}, λₜ=1_{Nₜ}, f₊ₜ=λₜv and f₋ₜ=1_{Pₜ}v. Use (3) on these two terminals without renormalizing. They sum to v. Both entries of a mirror pair have the same phase, killing diagonal and cross entries of its matching block. All other same-phase bulk entries vanish by the same coefficient. The entire bulk donor sum is

$$
X_c=X_++X_-,\quad
 X_+=2\sum_I q_{+,t}\langle 1_{P_t}k,L_tf_{+,t}\rangle,\quad
 X_-=-2\sum_I q_{-,t}\langle 1_{N_t}k,L_tf_{-,t}\rangle. \tag{4}
$$

Here X₋ includes its sign. This identity also works for the deformed masks with their own Lₜ and F.

## Summation by parts and comparison of representations

The half-increment in (3) sums to A∂+Q_c+J_c, where

$$
\begin{aligned}
 A_\partial&=\sum_\sigma[q_{\sigma,h}R_{\sigma,b}(f_{\sigma,h})-q_{\sigma,l}R_{\sigma,l}(f_{\sigma,l})],\\
 Q_c&=\sum_{l<t\le h,\,\sigma}(q_{\sigma,t-1}-q_{\sigma,t})R_{\sigma,t}(f_{\sigma,t}),\\
 J_c&=\sum_{l<t\le h}[-x_{t-1}(0)r_t-\gamma_{t-1}s_t]((\lambda_{t-1}-\lambda_t)v).
\end{aligned}
$$

At the internal row t insert the old q on the current terminal between old-q/old-input and new-q/new-input. The old plus-minus difference is q₊−q₋=−x_{t−1}(0) on rₜ and −(q₊+q₋)=−γ_{t−1} on sₜ. This accounts for the sign of a receiver going from positive to negative. Define Nμ=Σ_{I,σ}σq_{σ,t}μₜ(f_{σ,t}) and K₀=Σ_I k₀εₜ r_{t+1}(f₊ₜ−f₋ₜ). The exact fully restored comparison is

$$
H+B^c+D+C_v+X_++X_-+2J_c+2Q_c+F=-2A_\partial-N_\mu-K_0. \tag{5}
$$

Empty S gives zero in every tested term. Different exact-zero ties may change individual terms of (5).

For clarity about the inherited forward hypotheses, put wΣ=Σwᵢ and gmeanₜ=‖φₜ‖₁/(2√n). The forward midpoint gives Σ_{t<N}gmeanₜ²≤NwΣ. Its lag-j version loses at least 2(gmean_{t+j}−gmeanₜ)² and starts from ‖x_j‖²≤2jwΣ. Comparing adjacent j-averages, then doubling up to the prefix scale, gives max_{t≤b}gmeanₜ=O(G). The root height is an exponentially weighted average of (Kφₜ)₀; the prime column bound and Jensen give max |xₜ(0)|=O(G), Σ_{t≤b}xₜ(0)²=O(T). For lag one the scalar mark secant of γ has squared deficit at least 16/(γₜ+γ_{t−1})², by γₜγ_{t−1}−xₜ(0)x_{t−1}(0)≥4. The lag-one loss and Lipschitz q in the height give Σ_{l<t≤h}|q_{σ,t}−q_{σ,t−1}|²/ε_{t−1}²=O(G⁴). This specializes the R255/R259 argument to wΣ=1. In particular max(qσ,1/ε)=O(G), Σ_I qσ²=O(T). Contraction gives |A∂|=O(G), |Nμ|=O(T/√n) and |K₀|=O(T/n). Fixed-terminal observation with rows ε_{t−1}rₜ has bounded operator norm by (2). The same holds for ε_{t−1}sₜ from sₜ=m_{t−1,0}rₜ−μ_{t−1}+2Δs_{t−1}. Both increment-row operators Δr, Δs have norm ≤1.

R253 uses scaled heights √n x, bulk signs with zero at a tie, zero **root slope**, and the entire root activation as an affine source. Testing the uncontrasted v over its zero-start history gives the same terminal scalar after conversion of units (its H is √n H/d). Its uncentered backward recursion can be centered at each step since K kills constants and every primal state is centered. Its root source and propagated rows differ from (1). Its contrasted terminal, Haar deletion and Cayley pairings have their own substitution errors and conditional value-distribution test. They do not give estimates for either rectangle of (4).

For comparison, use the genuine R259 warm rows in (3), with their soft atomwise weights. There the affine source includes warm bulk terms; the telescope with B₀=〈x_a,u_lʷ(v)〉+〈|x_a|,v〉 gives H+B₀+D+C_v+Zʷ=eʷ. Here eʷ=〈z_b−x_b,v〉+〈x_a−z_l,u_lʷ(v)〉−Σ_I〈1_bulk√w εʷ,Lₜʷ v〉=O(1) by ‖z_t−x_t‖²≤2t/T, one bounded step and the warm loss. Restoring its own two endpoints, mean and mark gives Zʷ=X_mix+2(A∂ʷ+Jʷ+Qʷ)+Nμʷ+K₀ʷ. Thus B₀+Zʷ−eʷ=Bᶜ+Z+F **exactly**. Using R259's paid rectangle deletion changes its side by o(T^{1/4}). This comparison transfers the charged scalar only. Neither its prefix nor its individual exteriors or temporal costs transfer separately.

## What orthogonality and the actual visit history can pay

**The complementary masks.** For fixed time t let f=1_{Nₜ}v, j=1_{Pₜ}v. They are orthogonal before centering. Polarizing (2) along the *same* schedule gives exactly

$$
 \langle L_tf,L_tj\rangle=
 -\frac{\|f\|_1\|j\|_1}{n}-
 \sum_{s=t+1}^{h}\left[
 \langle\Delta u_s(f),\Delta u_s(j)\rangle+
 \tfrac12\epsilon_s^2 r_{s+1}(f)r_{s+1}(j)+
 \tfrac n2\mu_s(f)\mu_s(j)\right].                         \tag{6}
$$

The explicit centering product costs at most |S|/n per row. Even summed with q weights this costs Oη(E_b/T)=Oη(1), using the support estimate. The polarized loss has either sign. Row Pythagoras before propagation gives only an absolute norm bound, and (4) pairs the propagated columns with **two different masked k rows**. Orthogonality of the spectral projections (P±K)/2 also holds before the time-dependent masks. Inserting a diagonal mask between those projections does not preserve their product zero. The interval tests below evaluate (6)'s left side, the actual signed rectangle and the Abel charges, all with the prime convolution. Thus the failure involves the actual receiver.

There is a precise algebraic cost of switching back to a fixed plus representation. On the *honest* adjoint, use (3) on v with plus at all times. Its bulk row is \(Y_t=2q_{+,t}\langle1_{P_t}k,L_tv\rangle\). Relative to the plus rectangle of (4), this restores \(W_t=2q_{+,t}\langle1_{P_t}k,L_t(1_{P_t}v)\rangle\). Subtract the two copies of (3) on \(1_{P_t}v\): the signed minus rectangle at t minus \(W_t\), the change in twice the half-increment, and the changes of mean and root sum to zero **at that time**. The full static-plus identity has J=0 and Q=O(G²) by (2) and weighted Cauchy–Schwarz. Paying a newly restored same-phase rectangle or bounding the full \(Y\) is a real obligation. Minimizing a restored expression over the two descriptions returns the same hinge.

**A joint estimate on times of actual positive visits.** Fix honest slopes. Let \(\mathcal V=\{t\in I:S\cap P_t\ne\varnothing\}\), including exact-zero ties assigned plus. Denote its cardinality by m and its number of consecutive runs by kᵥ. On \(I\setminus\mathcal V\) the plus rectangle is \(Y_t\), the minus rectangle is zero and the terminal in (3) is the full v. On \(\mathcal V\) restore both actual rows, temporal increments, mean and mark *before* taking absolute values. Their sum at time t is \(\epsilon_t r_{t+1}(v)\). By (2) even the sum of absolute values of these restored row totals is ≤√(2m). This payment holds for any data-selected time set with its cardinality in place of m. It has no switch multiplicity factor.

To convert the complement's increment to a paid static Abel term, sum the all-time static \(q_{+,t}\Delta R_{+,t}(v)\), which is O(G²), then subtract its sum over the holes. The latter costs \(O((\sum_{\mathcal V}q_{+,t}^2)^{1/2})\) since the fixed-terminal increment rows have bounded squared sum. Alternatively Abel on the runs. The internal coefficient differences on *all* runs together cost O(G²) by the single observation budget. At their endpoints the old and current q are O(G) and \(1/\epsilon_{t-1}=O(G)\); Cauchy–Schwarz over at most \(2kᵥ\) endpoints gives \(O(G^2\sqrt{kᵥ})\). Each row occurs at most twice and the initial unobserved l costs O(G). Include the mean and mark on the complement at their earlier absolute prices. Consequently

$$
 \left|H+B^c+D+C_v+\sum_{I\setminus\mathcal V}Y_t\right|
 \ll G^2+\sqrt m+
 \min\!\left\{\left(\sum_{\mathcal V}q_{+,t}^2\right)^{1/2},
                         G^2(1+\sqrt{kᵥ})\right\}.               \tag{7}
$$

This is a signed joint deletion from (5). In particular it pays \(X_+|_{\mathcal V}+X_-+2J_c+2Q_c\) up to the endpoint, mean and mark bounds. It provides no individual sign or absolute rectangle payment. The remaining sum is the actual opposite-phase rectangle over *all the other times*, with Bᶜ, D and C_v intact. The same conclusion at decision scale follows, for example, from \(m=o(\sqrt T/G^2)\) with arbitrary run pattern, or \(m=o(\sqrt T)\) and \(kᵥ=o(\sqrt T/G^4)\). These are forward history tests on both unresolved energy ranges. A single long positive run can have one switch and violate the time-count hypothesis. Even \(\mathcal V=\varnothing\) leaves the displayed charged exterior to estimate. The census tests m and its runs separately below.

**A prime bound on exceptional receiver columns.** There is also a spatial version when \(\mathcal V\) is long. Every row of the true convolution has the same \(\ell_\infty\) bound \(\sqrt p/n\). Unrolling the forward averaging shows
\[
 |x_b(i)|\le(\sqrt p/n)\sum_{s<b}2^{s-b}\|\phi_s^0\|_1\ll G
\]
uniformly in i, by the forward mean estimate. Let \(U=S\cap\bigcup_I P_t\), a set of sites, including both members of each pair. In the honest fixed map split **every term** of (5) linearly into columns U and its complement, using unnormalized subtests \(1_Uv\) and \(1_{U^c}v\). The complete signed contribution to H of the former, with the sign prescribed by (5), is exactly \(\|1_Ug\|^2/H\) for H>0. It is at most \(\min(\|1_Ug\|,O(G^2|U|/H))\). Thus if \(|U|=o(\sqrt T/G^2)\) the complete charge on these columns is subcritical even with arbitrary visit duration. On the complement there is a static plus input and the opposite exterior \(2\sum_I q_{+,t}\langle1_{P_t}k,L_t(1_{U^c}v)\rangle\). All donor sites in \(P_t\), including U, still enter. One may retain the U charges explicitly as the paid joint term; dropping U from the exterior alone has no such bound. This uses the arithmetic column bound, rather than a frequency-count assumption about an abstract reflection. The site-count hypothesis has no uniform prime proof here.

## Prices for a deformed receiver and for terminal slices

The affine defect F in (1) has the **plus** sign on the left. Its absolute price is at most \(\sum_I\|Pe_t\|\) since \(L_tv\) is centered and contractive. Deforming only where \(|x_t(i)|\le R\) on S costs at most \(|I|R\sqrt{|S|}\). For nonempty S take \(R=T^{1/4}/(G T\sqrt{|S|})\). This pays \(O(T^{1/4}/G)\) in absolute value without changing the warm occupation. Relative to \((nT)^{-1/2}\), the allowable width is at least a constant depending on η times \(T^{3/4}/(G\sqrt{E_b})\) by \(|S|\le nE_b/(\eta d)^2\). It is therefore at least order \(T^{1/4}/G\) on the full range and \(T^{1/2}/G\) on \(E_b\asymp\sqrt T\). This is an amplitude guarantee, with no conclusion on the number of visits to the band.

Hysteresis keeps the previous sign within that band and otherwise enforces the true sign, with a specified even initial choice consistent outside the band. A flip of the honest sign directly between nonzero adjacent heights has the lag-one bulk deficit \(4|x_{t-1}(i)x_t(i)|\) for the pair of activations \(|x_{t-1}|,|x_t|\). Summing over all such sites and times gives \(2\sum_{\rm flip}|x_{t-1}(i)x_t(i)|\le\|x_1\|^2\) by lag-one midpoint loss. This controls directly adjacent large jumps. A trajectory can cross the band through small intermediate heights, so this argument does not bound macroscopic hysteresis switches at the required width.

If each inversion atom switches ≤r times on M allowed common boundaries, the sum of squared norms of weighted jumps is ≤r‖v‖². Hence \(|J_c|\ll G\sqrt{rM}\). For Q, restrict the fixed-terminal observation to a separate suffix in each column. A dyadic decomposition uses at most one interval per level in each column. At a level the coordinate groups and output intervals are disjoint, so its operator norm costs just one fixed-input norm. The sign history is the initial input plus at most r signed suffixes per column (use positive and negative jumps separately). Thus \(|Q_c|\ll G^2(1+rG)\) by weighted Cauchy–Schwarz. Fixed r and \(M\le\sqrt T/G^4\) pay both. For blocks A, the unrestricted even sign minimizing forward squared mismatch chooses the less costly of the positive and negative square masses in each atom. Cauchy–Schwarz gives
\[
 |F|\le\sum_I\|Pe_t\|\le
 \left(|I|\sum_{A,\,i\in S}
 \min\{\sum_{t\in A}(x_t(i))_+^2,\sum_{t\in A}(x_t(i))_-^2\}\right)^{1/2}
\]
for that minimizer, counting both mirror sites. The same r bound needs a constrained minimizer (use its actual cost) or a check on the unrestricted one's switch count. Static per-atom choice makes J vanish but need not give a small signed F. The interval examples below show that even the all-negative deformation has both possible defect signs.

For the suffix results let \(1\le L\le |I|\), with \(b-L\asymp T\) for the late-speed estimate. The terminal-occupation roadmap obtains \(\|\delta_t x\|\ll t^{-1/4}\) by averaging h-step increments with \(h=\lfloor\sqrt t\rfloor\), using the lag loss \(\sum_k\|\delta_{k+j}-\delta_k\|^2\le2j\), \(\|x_{k+h}-x_k\|^2\le2h\), and monotonicity of step norm. For every receiver site which is **nonnegative** at some \(t\in[b-L,b]\), \(g_i\le x_t(i)-x_b(i)\). The coordinatewise maximum of the absolute displacement has norm at most \(\sum_{b-L\le s<b}\|\delta_s x\|\ll LT^{-1/4}\). The norm of the removed hinge is thus subcritical for \(L=o(\sqrt T)\). For the restricted hinge use its own normalized terminal (zero if empty), test its own full Bᶜ, D and C_v, with the original trajectories. Its surviving sites are strictly negative throughout this suffix, independent of tie choices. Suffix Abel is static and O(G²); its exterior on those times is the single opposite rectangle. Pythagoras for the two **hinge vectors** transfers the criterion. This argument does not assert comparable individual terms at the original normalization.

On the **intact honest** receiver, \(\|1_{P_t}v\|\ll(b-t)T^{-1/4}/H\) for H>0. Compare its raw half-increment at each suffix time with static plus on v. Their difference is \((x_t(0)\Delta r_t+\gamma_t\Delta s_t)(1_{P_t}v)\), costing \(O(G\|1_{P_t}v\|)\). Static Abel on any interval costs O(G²), so the intact half-increment is \(O(G^2+GL^2T^{-1/4}/H)\). Internal J has the same moving-input bound by the sum of norms of adjacent positive tests; a cut endpoint costs O(G). Hence \(L=\lfloor T^{3/8}/G\rfloor\) pays the intact temporal correction on a violating subsequence \(H\ge c T^{1/4}\) for fixed c>0. The lower bound on H cannot be replaced here by a lower bound on E_b. Separately, (2) pays the *entire restored signed row totals*, including both donor rectangles on the intact terminal, on any \(L=o(\sqrt T)\) suffix by \(O(\sqrt L)\); this last statement does not pay its temporal part in isolation. None of these suffix estimates bounds the earlier window.

## Exact-input interval tests on the prime operator

The outward computation uses the least primitive root, an integer quadratic-residue table and Python-FLINT's complex ball DFT/inverse DFT. For a forward midpoint vector with Euclidean error ρ, evaluate the entire update by balls at that midpoint and replace the resulting vector by its midpoints. Add the Euclidean norm of its component radii to ρ. This is valid because the exact update is nonexpansive; each warm activation A is 1-Lipschitz, so its accumulated enclosure carries each prior warm error. Test the full bulk hinge gap on both sides of zero before normalizing. For the selected backward observations use the true enclosed root slope and the interval-checked even bulk signs. Centering and the exact midpoint backward map are contractions. The same recentering argument applies; a k−e₀ observation adds at most 2ρ. Displayed interval radii in the JSONL include decimal printing error. For the small static example the backward recursion is evaluated directly with balls.

At η=1/200, each of the following four primes has exactly one positive receiver atom at the first time l and none at any later time in I. At each of these primes every cold bulk height in I and every nonroot hinge gap had a strict interval sign. Both sites of each listed atom switch from strictly positive to strictly negative at l+1. Thus \(X_-\) comes from a single time, J from a single jump, and every internal Q row uses the current fixed plus input v. Let \(f=1_{P_l}v\). Then \(J_c=x_l(0)\langle k,u_{l+1}(f)\rangle+\gamma_l u_{l+1}(f)(0)\); for the all-negative deformation its sole defect is \(\sum_{i\in P_l\cap S}x_l(i)(L_lv)_i\). Only the time-l slope changes, so the row at l+1 used by this last calculation is shared exactly.

| p | l→l+1 | positive atom | sites in S | signed X₋ | J_c | Q_c | X₋+2J_c+2Q_c |
|---:|:---:|:---|---:|---:|---:|---:|---:|
| 5077 | 4→5 | 782, 1756 | 176 | +3.74124e−7 | +4.83161e−8 | −1.23570e−5 | −2.42432e−5 |
| 6257 | 4→5 | 320, 2808 | 210 | +2.13710e−5 | +4.45871e−6 | −7.54516e−6 | +1.51981e−5 |
| 6673 | 4→5 | 812, 2524 | 182 | −9.83367e−5 | +3.53999e−6 | −4.88797e−6 | −1.01033e−4 |
| 10069 | 5→6 | 1654, 3380 | 212 | −7.34130e−6 | −1.88410e−6 | +4.35656e−5 | +7.60216e−5 |

Table entries are rounded centers; the rigorous intervals in the replay exclude zero. At 5077 the exact-input boxes give \(0.00080743<x_4(782)<0.00080745\), \(-0.008767<x_5(782)<-0.008766\), and \(0.00015456<g_{782}<0.00015458\) **after** charging the original threshold, prefix and all 52 warm occupations. The propagated inner product \(\langle L_l(v-f),L_lf\rangle\) is in \((-2.600,-2.598)10^{-6}\) there and in \((4.022,4.024)10^{-4}\) at 6257. The signed all-negative deformation defect is in \((-1.190,-1.188)10^{-5}\) at 5077 and \((7.161,7.164)10^{-6}\) at 10069. These enclosures disprove an exact orthogonality, a universal favorable sign for the second rectangle or for the omitted combination in the table, and a universal favorable deformation sign. The omitted combination measures the change in the **signed** main expression at fixed Bᶜ, C_v and D upon discarding those three terms. A change of its positive part is a separate question.

There is a finite obstruction even on the complementary, all-negative receiver. At p=137, least generator 3, n=68, T=5, l=3 and b=20, the exact receiver is \(\{2,6,8,29,31,37,39,60,62,66\}\). No receiver site is nonnegative anywhere in I. Thus m=0, \(X_-=J_c=F=0\). With \(B^c=0.58690458\ldots,\ C_v=0.29857391\ldots,\ D=0.02653665\ldots,\ X_+=-1.17177379\ldots,\ Q_c=0.00999121\ldots\), the interval calculation gives
\[
 0.2397<-B^c-D-C_v-X_+-2Q_c<0.2399 .
\]
Restoring the actual endpoints, mean and mark gives \(0.75822<H<0.75824\). In particular even **no visits or switches** does not make the intact signed main expression nonpositive at every prime. This tests an exact proposed domination; a bounded positive value at a single prime cannot test a little-o assertion. No surrogate reflection or independently chosen terminal is used in these examples. The R253 Cayley comparison model and the R259 flat-reflection obstruction have their respective historical scopes.

## Binary64 census, prices and replay

The screen uses 64-bit real arrays, SciPy real FFTs, stable positive warm activation on negative heights, and the actual two zero starts. Each census counts sites with strictly positive hinge gap. “Ever positive” means at least one strictly positive cold bulk height in I on that receiver. “Switch” means adjacent strict opposite signs on that same coordinate, with no implied choice at exact zero.

| fixed η | eligible primes p≤12000 | nonempty receivers | primes ever positive | primes with a switch | ever-positive sites / switched sites, summed over primes | largest switch count at a site |
|---:|---:|---:|---:|---:|:---:|---:|
| .005 | 707 | 704 | 13 | 13 | 26 / 26 | 1 |
| .0001 | 707 | 704 | 23 | 23 | 46 / 46 | 1 |

For each threshold the two prime lists agreed exactly. The smallest absolute nonroot gap over the scan was \(7.16\,10^{-9}\) and \(2.80\,10^{-8}\), respectively. The smallest absolute receiver height in I was \(6.43\,10^{-5}\) and \(9.17\,10^{-6}\); none rounded to zero. This is a floating-point zero count. Mathematical absence of zeros was established only in the scopes of the ball checks. At both thresholds m was at most three, the visiting times had at most one run, and the latest positive visit occurred at offset two from l. Thus the observed quantity in (7) is duration as well as switch count. Across the visiting primes at each threshold, both signed main expressions (with and without the table's omitted combination) lay below zero in binary64. The two-sign obstruction in the interval table does not give a clipped finite-prime counterexample on those rows.

The signed ledger replays (1)–(5) at both thresholds for all 164 eligible primes through 2273, and for all four switch primes. It also tests the fixed-negative, hysteresis and four-contiguous-block schedules on those four primes, each with its own adjoint and signed defect. At 5077 and η=.005, the honest \(B^c,D,C_v\) are approximately \(0.46519636,0.05503257,0.19913951\) and \(X_+=-0.56120714\). The squared-mismatch minimizer on four blocks chooses the same schedule on S as the fixed-negative option, with absolute block price 0.00823428, sharper centered sum-of-norms price 0.00114144 and actual signed F approximately −0.0000118943. Its prefix changes to 0.46520825. Hysteresis initialized from the first honest sign retains the switch and has zero defect here. On this prime the nonvisit rectangle in (7) is −0.56262625; restoring the one visiting row's source costs +0.00089805 with its sign. There remains a static half-increment on the complement, including its boundaries.

The replay recomputes the warm mixed ledger on the eight selected prime/threshold pairs using the R259 checker. The largest observed discrepancy in \(B_0+Z^w-e^w=B^c+Z\) was \(2.23\,10^{-16}\) or less. It also tests actual pointwise-in-time displacement and restricted hinge/charge telescopes at the two prescribed integer cutoffs and at lengths 0, 1, half and all of I. At 5077 the full-length diagnostic removes hinge norm 0.000218597 and gives restricted \(H=0.2785835385\), distinct from intact \(H=0.2785836242\). The one-step suffix removes zero. Full length is a finite check on restriction and normalization, outside the growing subcritical-length assertion. The largest absolute residual in the honest marked, affine, Abel and fully restored identities was 6.67×10⁻¹⁶ or less. All these comparisons use floating point.

From the repository root, the following commands compare each replay with its saved bytes in this environment. They use Python 3.12.11, NumPy 2.3.5, SciPy 1.16.3 and Python-FLINT 0.9.0. The four switch certificates use 160-bit Arb precision; the p=137 static check uses 512 bits. Decimal and binary64 byte stability on other library builds is not assumed.

```sh
cd /Users/lyuyuwei/Paley
set -o pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-260-cold-binary-marking-replay.py screen --bound 12000 | cmp - research/paley-260-cold-binary-marking-screen.jsonl
.venv/bin/python -B research/paley-260-cold-binary-marking-replay.py ledger --full-through 2273 | cmp - research/paley-260-cold-binary-marking-ledger.jsonl
.venv/bin/python -B research/paley-260-cold-binary-marking-balls.py | cmp - research/paley-260-cold-binary-marking-balls.jsonl
shasum -a 256 research/gpt-cold-binary-marking-260.md research/paley-260-cold-binary-marking-*
```

The replay imports the existing prime-symbol generator in [theta.py](../python/theta.py) (SHA-256 95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2) and uses the [R259 warm replay](paley-259-receiverwise-mixed-marks-check.py) (37774b915db31954d7b86b1e37b4b18e738e521d7f47febb1d2e9942466b168d) for the warm comparison. The ball checker constructs its own generator and symbol.

| Companion artifact | SHA-256 |
|---|---|
| [Binary64 replay](paley-260-cold-binary-marking-replay.py) | fa3c5ffb988423903ab22fda7b82cade53cf125d248e7418244c8b38abef792c |
| [Census](paley-260-cold-binary-marking-screen.jsonl) | 50afb3165b4df0e7082af65825936288dd46a60e7a26d864759c00f44fe8ad7e |
| [Signed ledgers and slices](paley-260-cold-binary-marking-ledger.jsonl) | c322545dc6efbe81e2a4f7db25ea2bfbecb84c9233df3a585511c25e7c430033 |
| [Interval replay](paley-260-cold-binary-marking-balls.py) | d4a5ce4472cda7b51d7515a23787674af4823dc44f001ef60553bbd4d76a7990 |
| [Exact-input enclosures](paley-260-cold-binary-marking-balls.jsonl) | ada40405a764296165f48833ee7ea6cb887165796ccf8f00f5369b1a420b5ed3 |

## Verdict

The exact cold affine representation and the two opposite-phase rectangles hold with arbitrary even exact-zero ties, with (5) giving every signed charge. Equation (7) pays all visiting-time exterior contributions and the temporal corrections **jointly** under its actual time-count and root-weight hypotheses, on both the critical and higher-energy branches. Its remaining all-negative-time rectangle still has to be compared with the signed prefix and the entire debit. The interval examples rule out universal favorable signs and exact orthogonality, and the p=137 example rules out exact debit domination even with an empty visit set. None implies an eventual obstruction to a subcritical bound. Variation, hysteresis, sparse visits and terminal restriction each require the specific hypotheses above.

Without such a uniform payment, the exact outstanding estimate for each fixed η>0 is
$$
 \big[-B^c-D-C_v-X_+-X_--2J_c-2Q_c-F\big]_+=o(T^{1/4}),
$$

with F=0 for honest slopes. Equivalence follows from (5) and its uniform endpoint, mean and mark prices. Under (7) at subcritical cost, it suffices and is necessary to bound \([-B^c-D-C_v-\sum_{I\setminus\mathcal V}Y_t]_+\) at that scale. \(E_b=o(\sqrt T)\) is already paid by \(H\le\sqrt{E_b}\). No estimate here pays the last scalar uniformly for \(E_b\asymp\sqrt T\) or growing \(E_b/\sqrt T\) through \(E_b\le8T\); the first tail and ordinary theta limit remain open. A further mathematical advance on this route would have to control the surviving prime rectangle against the actual debit even on trajectories with an empty visit set.
