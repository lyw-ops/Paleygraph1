# R258 · Random terminal pieces on the charged prime orbit

Sole investigator's research report for `cand:delayed-window-negative-tail`. I checked the bytes of the R257 coordinator record, the eight exported sources and both R258 calculations. The new calculations have SHA-256 `21bf20b96c891f6261d0f3e0c40ae4ed146c7dab0b2fa2c852e217a7495a8fac` (random pieces) and `363e78b5c612ee83558aa3f68ebf9307334a32f0cc39f53481c99716153b787a` (common offsets). The exported mission reproduces from the ready R257 assessment.

One partition achieves both proposed absolute prices at every allowed energy. On that partition the actual transverse Schur correction reduces, at the same price, to a diagonal of the full propagated operator (equation (2)). A separate signed estimate shows how little cross-terminal inside response independent coloring retains. Bounded groups can be kept intact, including reflection pairs. The signed first transverse exterior and the within-group response remain open.

## Orbit and terminal

Fix any η>0. Through primes p≡1 mod 4 set n=(p−1)/2, T=ceil(n^(1/3)), a=floor(√T), b=4T, d=b−a and I={a+1,…,b−1}. Norms count frequencies. The symmetric real prime circulant K has K²=P=I−11*/n, k=Ke₀, k₀=−1/n and maximum entry at most δ=√p/n. Both orbits start at zero and advance by z′=(z+Kφ)/2 with φ=(z²+4w)^(1/2). Both marks have weight one, the cold bulk weight is zero and the warm bulk weight is 1/(nT). Unadorned quantities are warm. Write m=z_t/φ_t, M=diag(m), q_t=(φ_t(0)−z_t(0))/2, F=Σ_I(φ_t+z_t)/2. On the bulk take the positive part of −z_b⁰−|z_a⁰|−F−ηd/√n and set its marked entry to zero. Its norm is H, and v is this whole vector divided by H, or zero if H=0. Write S=supp v, s=|S|, E_b=‖z_b⁰‖²≤8T. Then H≤√E_b, s≤nE_b/(ηd)² and ‖k_S‖≤δ√s≪_η √E_b/T. The R220 same-threshold comparison makes H=o(T^(1/4)) equivalent to the first credited tail. The undivided squared hinge is nH². The occupation has d−1 terms and the threshold uses d.

For f on the full space, u_b=Pf and u_j=(u_{j+1}+PM_j Ku_{j+1})/2. Write U_t f=u_{t+1}, h=Ku_{t+1} and Δ=u_{t+1}−u_t. Both U_t and K are contractions. Indeed the squared norm decrement is ‖Δ‖²+(‖(2√w/φ_t)h‖²+n mean(Mh)²)/2. The same U_t acts on every potential restriction f=1_Bv, including its initial centering. Each h^B already contains the true terminal amplitudes. The root bounds Σ_I q_t²≪T and Σ_I q_t≪T apply to the original orbit. These observations allow the probability space to be introduced after the orbit, receiver and all the U_t have been fixed.

## One partition and the local price

Let L be an integer with log n=o(L), L=o(√n). Empty S gives identically zero. Eventually 1≤L<n and ρ=Lδ<1/2. A nonempty piece of size l has ‖C_B‖≤[1+(l−1)√p]/n≤ρ for C_B=K_BB, and G_B=I_B*PI_B=I−11*/n has inverse I+11*/(n−l); I_B denotes inclusion. Thus α_B=G_B⁻¹(U_t1_Bv)_B and h^B=KI_Bα_B+r_B is an orthogonal decomposition. Indeed (KI_B)*h^B=(u_{t+1}^B)_B. The projection norm is ‖G_B^(1/2)α_B‖≤‖1_Bv‖, so Σ_B‖α_B‖²≤(1−L/n)⁻¹. At t=b−1, α_B=v|_B and r_B=0 exactly.

If 0<s≤L use S itself. All Schur and centered errors below are bounded per unit q by O(‖k_S‖) directly from contractions and the bounded inverse, hence O(T√(L/n)) on I. Otherwise set M_c=ceil(2s/L), π=1/M_c and assign each site independently one of the M_c colors uniformly. Thus 3≤M_c≤3s/L, L/3≤πs≤L/2. A specified occupancy is binomial (s,π); Chernoff gives probability ≤exp(−cL) of exceeding L (also of falling below L/6). A union bound over at most 3n colors costs o(1); no lower occupancy is required and any empty colors may be discarded. This is an eventual size assertion. At finite n check the integer occupancies and actual inverse directly. The optional cap floor(√n/log²(2+T)) is positive and in the stipulated range eventually.

Suppress t; put ℓ=1_S(1+m)k, e_F=(1+m_F)k_F+M_F K_FBℓ_B and F_B={i≠0}∖B (write F in a subscript for this exterior). It contains S∖B. From h=KMh+2KΔ the local dual inverse is g=(I−M_B C_B)⁻¹ℓ_B. In the bulk-source convention the three signed terms enter with plus signs, giving ⟨M_F K_FB g,h_F⟩+m₀ h(0)⟨k_B,g⟩+2⟨g,(KΔ)_B⟩. This follows by transposing I−C_B M_B. Summing absolute root and increment prices after multiplication by q_t gives O(T‖k_S‖²+√T‖k_S‖)=O_η(1), by the piece midpoint budget and disjointness. Since g−ℓ_B=(I−M_B C_B)⁻¹ M_B C_B ℓ_B, the exterior substitution costs at most 2q_t Σ_B‖C_Bℓ_B‖‖1_Bv‖ on good caps.

Condition on the color of i. In the summand at i the other color matches are independent indicators, so **exactly**

$$
\mathbb E\sum_B\|C_B\ell_B\|^2=
\sum_{i\in S}\left|K_{ii}\ell_i+\pi\sum_{j\ne i}K_{ij}\ell_j\right|^2
+\pi(1-\pi)\sum_{i\ne j\in S}K_{ij}^2\ell_j^2 .
$$

Thus it is ≪(n⁻²+π²+πs/n)‖ℓ‖² by ‖K_SS‖≤1 and flatness. By Cauchy and Jensen the expected price, restricted to good caps, is ≪T√(L/n). In particular √π‖ℓ‖≪√(L/n), πs≤L/2 and ‖ℓ‖≤2. This argument bounds the proxy Σ_t q_t Σ_B‖C_Bℓ_B‖‖1_Bv‖ itself. Later uses of the proxy need no reversal of the inequality for the actual replacement error.

## Arithmetic of the masked return

Write A=K(M−m̄I)K, m̄=mean(m). Then ‖A‖≤2. The centered diagonal a_i=A_ii is the counting convolution of k² with m−m̄. On every nonconstant multiplier indexed by h in the square group its kernel multiplier is (−2+Σ_x χ(x(1−x)(1−hx)))/(2n). The square-group expansion gives −1 for the complete quadratic sum, removes one at x=0, and the squarefree cubic has absolute sum ≤2√p. The constant multiplier is 1−1/n and is killed here. Plancherel and ‖m−m̄‖≤√n give ‖a‖₂≪1. This is the offset-zero arithmetic input from R257. The full fixed-offset version follows from the complete multiplier in the frozen static-diagonals note.

On good caps replacing α_B by (U_t1_Bv)_B in ⟨ℓ_B,A_BB α_B⟩ costs ≪(L/n)‖ℓ‖ per time after summing absolute values. In the following restrict all matrices to S in both slots, write U for the restriction of U_t and v for v|_S. One color's scalar with this substitution has coefficients c_ijd=ℓ_i A_ij U_jd v_d multiplying X_i X_j X_d. Put a=diag(A), u=diag(U), D_x=diag(x), and c_i=ℓ_i a_i u_i v_i. The exact two-label arrays before deleting their diagonal, indexed by their two free labels in the order displayed, are

$$
R=D_{\ell a}UD_v\quad(i=j,d),\qquad
N=D_\ell A D_{uv}\quad(i,j=d),\qquad
V=D_{\ell v}W\quad(i=d,j),\quad W_{ij}=A_{ij}U_{ji}.
$$

Juxtaposition within a diagonal subscript means entrywise product. Each diagonal is c. With 1 the all-ones vector their inclusive row and column sums are respectively

$$
(\ell a)\cdot(Uv),\ v\cdot(U^*(\ell a));\qquad
\ell\cdot(A(uv)),\ (uv)\cdot(A^*\ell);\qquad
(\ell v)\cdot(W\mathbf1),\ W^*(\ell v).
$$

The corresponding exact totals are ⟨ℓa,Uv⟩, ⟨ℓ,A(uv)⟩ and ⟨ℓv,W1⟩. To get strict two-label arrays subtract D_c in **each**; from each marginal subtract c and from each total subtract Σc_i. Each total is O(‖ℓ‖) and each marginal has squared norm O(‖ℓ‖²). For W every absolute row and column sum is ≤2 by Cauchy, so both the sup row sum and the induced 2-norm are bounded. The squared coefficient sums are O(‖ℓ‖∞²)=O(1/n): for R,N sum down columns against v_d² or (u_j v_j)², and for V sum across each row against (ℓ_i v_i)². The all-one-label contribution summed in absolute value over colors is deterministically ≤Σ|c_i|≤‖ℓ‖∞‖a‖₂‖v‖₂≪n⁻¹ᐟ².

For completeness the unrestricted total is ℓ*AUv; the strictly distinct ordered total is this minus the three inclusive totals plus 2Σc_i. Unrestricted one-slot marginals are ℓ·(AUv), (A*ℓ)·(Uv), v·(U*A*ℓ), with squared norms O(‖ℓ‖²). Writing subscripts r,c for inclusive row and column marginals, the strict marginals in slots i,j,d respectively subtract (R_r+N_r+V_r), (R_r+N_c+V_c), (R_c+N_c+V_r) from those three unrestricted marginals, and each adds back 2c. For the two-slot marginals the sum in the third slot can even be absolute: for (i,j) use Σ_d|U_jd v_d|≤1, for (j,d) use Σ_i|ℓ_i A_ij|≤2‖ℓ‖, for (i,d) use Σ_j|A_ij U_jd|≤2. Summing squares over the free pair in each case gives O(‖ℓ‖²), also after restricting to distinct triples. The unrestricted coefficient square sum is ≤‖ℓ‖∞² Σ_d v_d² Σ_j U_jd² Σ_i A_ij²≪1/n.

For an unordered triple J let t_J sum all six ordered coefficients; for an unordered pair J let b_J sum the strict arrays R,N,V in both orders. Set ξ_i=X_i−π, τ=π(1−π). For *the complete scalar*, including triple coincidences, the exact coefficients in the orthogonal squarefree ξ basis are

$$
\begin{aligned}
d_\varnothing&=\pi^3\sum t+\pi^2\sum b+\pi\sum c,\\
d_i&=\pi^2\sum_{J\ni i}t_J+\pi\sum_{J\ni i} b_J+c_i,\\
d_{ij}&=\pi\sum_{J\supset\{i,j\}} t_J+b_{ij},\qquad d_{ijk}=t_{ijk}.
\end{aligned}
$$

Here the three sorts of J are distinguished by the named array. Its exact indicator variance is Σ_{J≠∅} τ^|J| d_J². Permutation aggregation loses at most a fixed factor in squared bounds. Applied to just t, the mean is O(π³‖ℓ‖) and the variance is O((π⁵+π⁴)‖ℓ‖²+π³/n); for just b these are O(π²‖ℓ‖) and O(π³‖ℓ‖²+π²/n). These two polynomials need not be uncorrelated. Bound their absolute first moments separately by the absolute mean plus the standard deviation, sum over 1/π colors and add the triple coincidences. This gives

$$
\mathbb E\sum_B |Y_B|\ll n^{-1/2}+\sqrt{\pi}\,\|\ell\| .
$$

No independence between colors or times is used. Multiply by the actual nonnegative q_t and sum. The expected sum of this absolute proxy and the Schur proxy is ≪T√(L/n). Markov at a fixed large multiple and the cap event intersect with probability bounded below (indeed the constants can make it ≥1/2 eventually). Select once. The Gram error on good caps is ≪T(L/n)‖k_S‖. This proves both claimed time-and-piece absolute prices on that one partition, including every E_b≤8T.

## Completion, signs and the charged scalar

The full parallel correction is ℓ_B*(K M K)_BB α_B=m̄ ℓ_B*G_Bα_B+ℓ_B*A_BBα_B. To restrict the intermediate index to F_B subtract m₀⟨ℓ_B,k_B⟩⟨k_B,α_B⟩ and ⟨C_Bℓ_B,M_B C_Bα_B⟩. The total marked cost is ≪T‖k_S‖², even bounding |⟨k_B,α_B⟩| by O(‖1_Bv‖). The second costs at most O(ρ) times the selected Schur proxy. In the first exterior term the full coefficient on B is

$$
[K((m-\bar m)k)]_B-(1+\bar m)\mathbf1_B/n
$$

because Kk=Pe₀ and 0∉B. To obtain the true exterior subtract (1+m₀)k₀⟨k_B,α_B⟩ and ⟨C_Bℓ_B,α_B⟩ in the pairing. The former costs ≪T‖k_S‖/n and the latter uses the same Schur proxy. The completed constant costs ≪T√s/n≤T/√n. No term from S∖B was subtracted.

Write w_t=K((m−m̄)k). With the unmodified transverse exterior retain

$$
Z=\sum_{t\in I,B}q_t\left(w_{t,B}^*\alpha_B+
       \bar m\,\ell_B^*(u_{t+1}^B)_B+
       \langle e_F,r^B_F\rangle\right).
$$

Here and below t is implicit on every slope, coefficient and adjoint. The first term samples two different prime columns at each receiver. The exterior and both parallel terms have **plus** signs in Z. The exact charged hinge uses their negative. In detail, for u from the unsplit terminal v define

$$
B_0=\langle z_a^0,u_{a+1}\rangle+\langle|z_a^0|,v\rangle,\qquad
D=\eta d\,\|v\|_1/\sqrt n,\qquad C_v=\langle F,v\rangle .
$$

The exact hinge identity is H=−⟨z_b⁰,v⟩−⟨|z_a⁰|,v⟩−D−C_v. The warm affine telescope is ⟨z_b,v⟩=⟨z_{a+1},u_{a+1}⟩+Σ_I ⟨√w (2√w/φ_t),h_t⟩. The bulk affine source costs O(1) by the loss, and ‖z_t−z_t⁰‖≤√(2t/T) and the bounded warm step pay the endpoints. For the mark, with R_j=⟨k,u_j⟩, V_j=u_j(0), μ=mean(Mh), the two backward rows give

$$
(2/\phi_t(0))h(0)=q_t\big(\langle(1+m)k,h\rangle
 +2[(R_{t+1}-V_{t+1})-(R_t-V_t)]+\mu\big).
$$

The R257 audited single-interval Abel estimate, including mean and marked deletion, is O(1+log²(2+T)) **once**. The global comparison is consequently

$$
|H+B_0+D+C_v+Z|\ll_\eta 1+\log^2(2+T)+T\sqrt{L/n}. \tag{1}
$$

Equivalence at the same η uses the 1-Lipschitz positive part and H≥0. The arithmetic and Schur price itself needs no log² telescope error. For L=o(√n), T√(L/n)=o(T^(1/4)); the concrete logarithmic cap gives O(T^(1/4)/log(2+T)). In the older common-offset calculation Cauchy down the |Diffe| allowed full diagonals gives O(T√(|Diffe| L/n)); it suffices for intervals of length o(T^(3/4)). The R257 deterministic leading price alone was O_η(ρ√E_b) with example ρ=T^(−1/3), cap asymptotic to T^(7/6)/√2. That estimate would be subcritical at maximal energy for L=o(T^(5/4)); it gives no all-offset centered replacement on such pieces. The present cap is on cardinality, with unrestricted relative offsets across pieces and within each color.

## Actual transverse response on the same partition

There is an absolute saving on one signed component over the **entire** window. Orthogonality to KI_B gives the exact identity

$$
\bar m\langle K_{FB}\ell_B,r_F^B\rangle
 =-\bar m\langle C_B\ell_B,r_B^B\rangle
  -\bar m\,r^B(0)\langle k_B,\ell_B\rangle .
$$

where r_B^B means the coordinates of r^B on B. Since ‖r^B‖≤‖1_Bv‖, the absolute price summed over B,t is O_η(1+T√(L/n)) on precisely the selected partition. Thus (1) also holds with the transverse coefficient (1+m_F)k_F+(M_F−m̄I)K_FBℓ_B. This bounds the scalar effect of the uniform-slope part of the **transverse Schur correction**; m̄ℓ_B*(u^B)_B stays in Z. The first exterior and fluctuating transverse correction still have uncontrolled sign.

There is a quantitative obstruction to strong norm localization for a long-lived **actual** backward response, uniform in the choice of capped partition. Define x=‖KI_Bα_B‖ and y=‖r^B‖ at time t, with x²+y²=‖u_{t+1}^B‖². From u_{t+1}^B=PMh^B+2Δ^B, the projection formula and the row bound on C_B give, for κ=(1−L/n)^(−1/2),

$$
x\le\kappa\|(u_{t+1}^B)_B\|
 \le \kappa\big(\rho\kappa x+y+\sqrt{L/n}\,\|u_{t+1}^B\|+2\|\Delta^B\|\big).
$$

Indeed |mean(Mh^B)|≤‖h^B‖/√n. In the bulk row itself M_B has norm ≤1. Let N=Σ_{t,B}q_t(x²+y²), X=Σ q_t x², Y=Σ q_t y². Minkowski, Σ_{t,B}‖Δ^B‖²≤1 and max q_t≪log(2+T) (audited marked bound) give

$$
\sqrt X\le (1+O(\rho+L/n))\sqrt Y
      +O\big(\sqrt{L/n}\sqrt N+\sqrt{\max_t q_t}\big).
$$

In particular Y≥(1/2−o(1))N whenever N/max q_t→∞. The unweighted assertion on any time set has the same conclusion when the unweighted N→∞. This is a lower bound on the transverse energy of a persistent adjoint. It rules out retaining nearly all that energy in matching columns on any such partition, including favorably correlated pieces; the persistence hypothesis is explicit. It supplies no lower bound on a signed score. The exact row at b−1 provides the opposite extreme at one time.

A second obstruction is specific to **independent coloring**. Given nonnegative weights on predetermined unordered links of distinct receivers (possibly computed from the entire true orbit), let W be their sum. The retained link weight has mean πW and variance π(1−π)Σ_e w_e²: matching-color indicators on distinct unordered edges are pairwise independent, even for edges sharing a site. For disjoint g-tuples the all-together indicators are independent with probability π^(g−1). In particular when s/L→∞, retaining a fixed positive fraction of any fixed link weight W>0 has probability at most π divided by that fraction. Conditioning on a good-price event of probability bounded below preserves this vanishing upper bound. This is a statement about typical draws, not nonexistence of a favorable coloring.

For an actual matrix version put V_ij=U_ij for i≠j in S and V_ii=0. Conditioning on the color of each target i gives exactly

$$
\mathbb E\sum_B\|1_B V(1_Bv)\|^2
 =\pi^2\|Vv\|^2+\pi(1-\pi)\sum_{i\ne j}|U_{ij}v_j|^2\le4\pi^2+\pi .
$$

This distinguishes retention of off-diagonal return *inside its own color* from gain of the whole signed pairing. The sum over t with weights q has expectation O(Tπ); by including it as a separately normalized nonnegative proxy in Markov, the original two prices and this bound hold on one draw. Gram normalization adds at most O(L/n) to the per-time square-root error when comparing α_B to raw coordinates. When π stays bounded below or s≤L the sparse-retention conclusion does not apply. In particular no prime lower bound on omitted *signed* credit follows.

## Forcing groups to stay together

Fix a partition of S into atoms of cardinality at most a constant g, before coloring. Atoms may depend on the entire orbit. Color the atoms independently, assigning all coordinates of an atom its one color. Keep M_c=ceil(2s/L) if s>L. The per-color occupancy is a weighted Bernoulli sum with weights ≤g, mean πs∈[L/3,L/2], variance ≤gπs. Bernstein gives overflow probability ≤exp(−cL/g); the same union bound applies. For each coordinate, conditioning on its atom's color keeps its whole atom, and elsewhere each independently sampled sum has at most g entries. Writing K₀ for the block diagonal of K_SS on atoms, the exact squared mean term in the Schur proxy is ‖K₀ℓ+π(K_SS−K₀)ℓ‖² and the variance is π(1−π)Σ_i Σ_{G∌i}|Σ_{j∈G} K_ij ℓ_j|². Since ‖K₀‖≤gδ the two terms together are ≪_g(n⁻¹+π²+πs/n)‖ℓ‖².

To expand the cubic, number the at most g positions of each atom, padding absent positions by zero. For each slot triple (a,b,c) use ℓ^a, A^{ab}, U^{bc}, v^c on atom indices, where each matrix is a coordinate compression between slot embeddings. These have the original norm and entry bounds, except that the atom diagonal of A^{ab} can now contain off-diagonal prime entries. The entire distinct-atom and two-atom proof applies slotwise, including all repeated-label marginal bounds, since those require only bounded diagonal sup norms. Sum at most g³ prices. The only new unsuppressed scalar per atom is

$$
D_G=\ell_G^* A_{GG} U_{GG}v_G .
$$

Its absolute sum in time is a sufficient extra price (if desired include q_t). By Cauchy, Σ_G|D_G|≪_g n⁻¹ᐟ²(Σ_G‖A_GG‖_F²)^(1/2). If all internal offsets of the **atoms** lie in D₀, the frozen whole-diagonal bound gives O_g(√(|D₀|/n)) per time; bounded |D₀| preserves the original rate. The unions of these atoms in each color still have arbitrary offsets. Bounded atom size by itself does not prove a bound on this all-equal-atom term using just abstract operator norms and the original main-diagonal bound: a matching permutation A, U=I, ℓ_i=n⁻¹ᐟ², v_i=s⁻¹ᐟ² has Σ_G D_G=√(s/n) on its matched pairs. This example concerns coefficient bounds only, without prime or orbit hypotheses.

There is also a prime-specific way to pay this extra price for **any** disjoint bounded-size atoms. For clarity it uses one additional earlier local arithmetic input beyond the two frozen price calculations: the uniform *fixed four-distinct-shift moment* in [the fourth-moment receiver calculation, equation (2) and its termwise proof](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md#four-shift-upper-bound). In our units it says

$$
\left|\sum_h k_{h-i}k_{h-j}k_{h-i'}k_{h-j'}\right|\ll n^{-3/2}
 \quad(i,j,i',j'\ \text{all distinct}).
$$

Indeed the unweighted normalized four-center mean has zero independent-angle main term and error O(p⁻¹ᐟ²); dividing by n gives this display. This uses the existing fixed moment, with no estimate of an ordering of phases. The proof of the original random-site result above is independent of this extra input.

Use one row b_{ij}(h)=k_{h-i}k_{h-j} for each unordered distinct pair lying in one atom. There are O_g(s) rows. A row shares either index with O_g(1) rows; their inner products are O(1/n) by flatness and column norms. All remaining Gram entries obey the four-shift display. The absolute row-sum bound on this Gram matrix is O_g(n⁻¹+s n⁻³ᐟ²). Applying the row operator to m−m̄, of norm ≤√n, gives Σ_{i<j within atoms}|A_ij|²≪_g 1+s/√n. The ordinary main diagonal costs O(1) by the squared-column multiplier. Hence the additional all-atom price is

$$
\sum_{t,G}q_t|D_G|
 \ll_g T n^{-1/2}\sqrt{1+s/\sqrt n}
 \ll_{\eta,g} T/\sqrt n+\sqrt{E_b}\,n^{-1/4}=O_{\eta,g}(T^{-1/4}).
$$

Thus any fixed bounded-size atom prescription is compatible with the *total* O_{η,g}(1+T√(L/n)) local and centered prices. If one wants the sharper per-time bound O_g(n⁻¹ᐟ²+√π‖ℓ‖) without a separate atomic price, the shown proof needs an actual row bound such as bounded internal-offset count. The projection obstruction above continues to apply, even after forcing the atoms. None of these statements permits g to grow without further estimates.

One natural prescription is the orbit of frequency inversion i↦−i. Both forward trajectories, v,k,m and ℓ are even, and U_t,K commute with this reflection. The folded partition (atoms of size ≤2) therefore has exactly zero odd component of every true h^B and r^B, at all times, on the same low-price event. This removes a specific source of split responses. To quantify it let j index the two-site orbits, v_j=v_{−j}, e_j⁻=(e_j−e_{−j})/√2. For ordinary independent site coloring the exact expected sum of squared odd propagated pieces is

$$
\mathbb E\sum_B\|P_{\rm odd}U_t(1_Bv)\|^2
 =(1-\pi)\sum_{j}v_j^2\|U_te_j^-\|^2 .
$$

For one color the odd input coefficients are v_j(X_j−X_{−j})/√2, independent with mean zero across pairs. K is isometric on the centered output, so the same formula holds for h^B. At the terminal this is (1−π)/2 of the terminal squared mass on two-site orbits. The formula concerns full piece rows; orthogonal projection onto a nonsymmetric chosen piece need not commute with reflection. In the forced partition each local column space is reflection-invariant and the odd transverse part vanishes identically. The even transverse score still needs a signed estimate. This use of exact symmetry does not assert strict improvement of that score or that the odd mass in independent pieces had one sign.

## A signed test of what grouping actually retains

The energy obstruction alone would leave open how the new cross-terminal responses pair with the source. There is a stronger signed statement for the actual inside and for the **whole transverse Schur correction**, including its fluctuating slope. For any fixed bounded family of common operators V_t with ‖V_t‖≪1 define the cross terms in a color by

$$
J_B(V_t)=\sum_{\substack{i,d\in B\\i\ne d}}\ell_i(V_t)_{id}v_d .
$$

Their unordered-pair coefficients are the two orientations of D_ℓ V_t D_v off the diagonal. Their total is O(‖ℓ‖), their one-label marginals have squared sum O(‖ℓ‖²) by the row and column marginal formulas for N above with U_jj=1, and their squared coefficients sum to O(1/n). The two-label Bernoulli estimate therefore gives

$$
\mathbb E\sum_B|J_B(V_t)|\ll n^{-1/2}+\sqrt\pi\,\|\ell\|.
$$

For predetermined bounded atoms, exclude pairs from the *same atom* in this formula and use the two-slot compression argument. No four-shift estimate is needed for the cross-atom statement. In the single-piece branch the difference from the diagonal or block diagonal is ≤2‖V_t‖‖ℓ‖. Select the extra nonnegative prices simultaneously with all earlier ones by Markov. In particular, for the independent draw the probability that any of these weighted absolute cross prices reaches a fixed positive multiple of T^(1/4) tends to zero, also conditional on any earlier good event of probability bounded below.

1. Take V_t=KU_t. The original signed inside before Schur transfer differs, on each piece, from Σ_{i∈B}ℓ_i (KU_t)_ii v_i by exactly J_B(KU_t). Its weighted absolute difference over the **whole** I and all pieces is O(T√(L/n)). Thus typical valid coloring cannot gain or lose decision-scale signed inside from correlations between distinct terminal sites. Since the sum of original inside and original exterior is independent of the partition, the signed aggregate original exterior moves by at most this price as well. For forced atoms this compares to exactly the inside of the atom partition; its internal correlated responses stay in full.
2. For the actual transverse Schur correction complete the intermediate index:

$$
\langle MKI_B\ell_B,r^B\rangle
 =\ell_B^*(A U_t1_Bv)_B-\ell_B^* A_{BB}\alpha_B .
$$

Indeed the two mean parts collapse to m̄ ℓ_B*[(u^B)_B−G_Bα_B]=0. Restricting back to F_B subtracts m₀ r^B(0)⟨k_B,ℓ_B⟩ and ⟨M_B C_Bℓ_B,r^B_B⟩, paid by the marked and selected Schur proxies. The centered parallel subtraction was paid in the cubic proof. Apply the new pair bound to V_t=A U_t, a full-space product with ‖V_t‖≤2, **before** restricting the endpoint labels. We obtain

$$
\sum_{t,B}q_t\left|
 \langle M_F K_{FB}\ell_B,r_F^B\rangle-
 \sum_{i\in B}\ell_i (A U_t)_{ii}v_i
 \right|\ll_\eta 1+T\sqrt{L/n}. \tag{2}
$$

For forced bounded atoms replace the inner sum by Σ_{G⊂B}ℓ_G*((A U_t)_{GG})v_G, with the same total price under the atomic hypotheses above. The intermediate coordinate in A U_t runs over the entire space. The frozen diagonal multiplier bounds the squared sum of A_ii, while (A U_t)_ii includes the propagated column and can be large under the available estimates. Formula (2) is an absolute error bound for a part of the **true signed transverse expression**. It also exhibits its unpaid part explicitly. At most O_η(√E_b) follows for the time-summed diagonal from ℓ-flatness or ‖ℓ‖ and operator norms alone; this reaches the decision scale at critical energy. No favorable sign for the singleton or the atom term has been established.

Thus the joint residual in (1) may equivalently use the same true w_B*α_B and m̄ℓ_B*(u^B)_B, the true first transverse exterior ⟨(1+m_F)k_F,r^B_F⟩, and the retained diagonal (or atom) sum in (2), all with the positive q_t in Z. The signed prefix, threshold and all occupation remain exactly as in (1). The near-square-root size improvement buys no new decision-scale signed inside across independently colored atoms. It can buy a choice of which within-atom correlation to preserve; the actual even correlation still needs a bound together with the exterior.

## Four-prime replay

The owned program builds the prime symbol from modular powers of the least primitive root, forms the dense circulant, and propagates the actual columns on S using dense matrices. It imports no earlier replay. At η=.005 the R257 singleton parallel, substituted, transverse and absolute substitution values match the separately rerun frozen program to its printed precision at all four primes. The finite caps 2,2,4,7 are illustrative integer choices; each passes [1+(L−1)√p]/n<1/2. For s>L each reported site or mirror coloring minimizes the sum of four window proxies over 24 capped draws with a fixed seed. They price the leading Schur substitution, cubic centered return, inside cross term and the cross term for A U_t. Only the asymptotic argument selects from the whole probability space. The comparison with singleton uses exactly the same true trajectory and charge.

The following signed transverse scores use the original e_F and units of T^(1/4). The final column is the absolute price in (2), also divided by T^(1/4), on the site partition. All sums use q_t.

| p | T | s | H/T^(1/4) | Singleton transverse | Site transverse | Mirror transverse | (2) price, site |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 53 | 3 | 4 | .486740170 | −.252937553 | −.252937553 | −.136413645 | .003077881 |
| 97 | 4 | 2 | .113719557 | −.086405278 | +.008164154 | +.008164154 | .003033378 |
| 373 | 6 | 16 | .176909724 | −.147341613 | −.142737515 | −.150280994 | .000846084 |
| 997 | 8 | 40 | .234484478 | −.198037057 | −.194039939 | −.182696582 | .000489278 |

The selected site partitions have 4,1,8,12 nonempty pieces, with maximum occupancy 1,2,4,7. Their absolute (Schur, centered) prices in the same units are (.000392031,.002708139), (.004287103,.011712353), (.000136873,.000572435), (.000046979,.000298092). At 997 the absolute inside cross prices for site/mirror are .000651774/.000543098 relative to their respective atom baselines. The q-weighted transverse squared-energy fractions of the site rows at 373 and 997 are .438216 and .527261, respectively. The odd transverse squared energies of all mirror rows are zero to rounding (fraction below 10⁻²⁹). Mirror grouping makes the signed transverse term more negative at 373 and less negative at 997. A sign change at 97 uses a single piece covering both terminal sites. Local Schur identity discrepancies on the table runs were below 3×10⁻¹⁸. The program checks that restoring every omitted term gives the original charged telescope; its global equality checks use double precision with absolute and relative tolerances 8×10⁻¹². At η=.1 the support counts are 2,0,0,2, including the empty-hinge branch.

The indicator law has two independent evaluations for the full sampled time row at **each** prime. One uses the centered coefficients. The other evaluates the original polynomial on sets of up to three labels, subtracts strict submask coefficients and contracts every pair of resulting monomials with π^|J∪K|. Direct enumeration of elementary outcomes also checks the Schur conditional second moment and the variance on the stated number of sites. At 997 this last enumeration uses the 12 indexed coordinates selected by the script from the full 40; the polynomial-pair calculation uses all 40. At 97 the variance experiment uses π=1/2 separately from the deterministic one-piece branch.

| p | t | 1/π | Full one-color mean | Full one-color variance | Enumerated sites |
|---:|---:|---:|---:|---:|---:|
| 53 | 6 | 4 | 2.21688286150×10⁻⁴ | 2.90458689512×10⁻⁷ | 4 |
| 97 | 9 | 2 | 2.11544883965×10⁻⁴ | 1.50767063293×10⁻⁷ | 2 |
| 373 | 13 | 8 | −1.37987073637×10⁻⁶ | 1.39700937737×10⁻¹¹ | 16 |
| 997 | 17 | 12 | 4.09950288599×10⁻⁷ | 1.87981868123×10⁻¹² | 12 |

The Bernoulli weights and moment identities are exact algebraically. The displayed prime-orbit coefficients and evaluations use floating point. The replay SHA-256 is `912aa10a98e54b85501834d34df26d4756af4fd2800e0b06ef921e7ebbe7c233`. The additional fixed four-shift source used only for unrestricted bounded atoms has SHA-256 `27a94573ed65ade6169dc305f246a2b264f5f41a994c1b6a055ceb9954854a7a`.

## Replay commands

Run from the assigned checkout with its NumPy environment. The first two commands inside the checkout compare the export while R257 is current. The numerical commands replay independently of coordinator status.

~~~sh
cd /Users/lyuyuwei/Paley
python3 -B scripts/round_review.py check --current
python3 -B scripts/round_review.py mission --call random-piece-column-return | cmp - coordination/missions/round-258/random-piece-column-return.md
shasum -a 256 coordination/round-257.json research/round-{256,257}-acceptance.json research/gpt-signed-local-resolvent-257.md research/gpt-independent-audit-257.md research/paley-257-signed-local-resolvent-replay.py coordination/roadmaps/delayed-window-passage-receiver-static-diagonals.md coordination/drafts/round-257-soft-sign-sector-loss.md research/gpt-isolated-audit-220.md coordination/drafts/round-258-{random-piece,block}-column-return.md
shasum -a 256 coordination/roadmaps/delayed-window-receiver-fourth-moment.md
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-257-signed-local-resolvent-replay.py --returns --primes 53 97 373 997
.venv/bin/python -B research/paley-258-random-piece-column-return-replay.py --eta .005 --primes 53 97 373 997
.venv/bin/python -B research/paley-258-random-piece-column-return-replay.py --eta .1 --primes 53 97 373 997
shasum -a 256 research/gpt-random-piece-column-return-258.md research/paley-258-random-piece-column-return-replay.py
~~~

## Verdict

**Price supported at all energies.** For every fixed η>0, one coloring fixed over I, with arbitrary relative offsets and log n=o(L), L=o(√n), pays both absolute replacements at O_η(1+T√(L/n))=o(T^(1/4)). The previously audited singleton route remains valid. Larger pieces beyond the proven cap would still need quantitative inverse and error control; the R257 same-sign gap is only a sufficient condition there.

**Transverse mechanism is partial.** Equation (2) pays the coupling between different terminal sites in the true transverse Schur correction and isolates a propagated diagonal. The matching signed inside also differs from the singleton inside by a subcritical price on the selected coloring. Prescribed bounded atoms retain their internal correlations under the stated arithmetic control; reflection pairs remove the odd component exactly. Even on these pieces, persistent adjoint energy forces a comparably large transverse component. These facts give neither a sign nor a uniform saving on the joint residual.

Precisely, the remaining prime condition is

$$
[-B_0-D-C_v-Z]_+=o(T^{1/4})
$$

at the original threshold, with Z from (1), equivalently its replacement using (2). It retains the distinct-column slope, the mean-slope partner, the signed first transverse exterior and the unresolved within-atom propagated return, together with the full original debit. The branch E_b=o(√T) follows directly from H≤√E_b. Both E_b comparable to √T and E_b/√T→∞ up to E_b≤8T remain open. The first D2 tail and the ordinary prime Lovász theta limit remain open. This is the sole investigator's assessment.
