# R257 · Signed local transfer on the charged delayed-window receiver

Sole investigator report for cand:delayed-window-negative-tail. The reference state is the R256 acceptance and coordinator record. All twelve supplied SHA-256 digests match the named local inputs, including the three unreviewed R257 drafts.

## Orbit and normalization

Fix η>0, let p≡1 mod 4 tend to infinity through primes, n=(p−1)/2, T=ceil(n^(1/3)), a=floor(√T), b=4T, d=b−a and I={a+1,…,b−1}. Norms count frequencies. Both trajectories start at zero and obey z'=(z+Kφ)/2, φ=(z²+4w)^(1/2) entrywise. Both have w(0)=1. The cold bulk has weight zero and the warm bulk has weight 1/(nT). Unadorned quantities are warm. Set A±=(φ±z)/2, q_t=A−,t(0), M_t=diag(z_t/φ_t), F=Σ_I A+,t, c₀=ηd/√n and E_b=‖z_b⁰‖². On the bulk set g=(−z_b⁰−|z_a⁰|−F−c₀)₊ and set g(0)=0. Write H=‖g‖, v=g/H for H>0, v=0 otherwise, and S=supp v. The undivided squared hinge equals nH². R220 §E identifies H=o(T^(1/4)) with the original spectral squared tail o(√n) at this same threshold, including the separately paid original spectral mark.

## Local transfer

For every disjoint piece B of S propagate u_b^B=P(1_B v) using u_t^B=(u_{t+1}^B+PM_t h_t^B)/2, h_t^B=K u_{t+1}^B. Write Δ_t^B=u_{t+1}^B−u_t^B. Since KP=K, applying K to the backward update gives h=KMh+2KΔ. With C=K_BB, exterior F_B={i≠0}∖B, the restricted equation is

    (I−C M_B)h_B = K_BF M_F h_F + k_B M(0)h(0) + 2(KΔ)_B.

Here k=K e₀. Transposing the local solve in the pairing with ℓ_B=(I+M_B)k_B gives g_B=(I−M_B C)⁻¹ℓ_B. The three resulting interior contributions divided by q_t are ⟨M_F K_FB g_B,h_F⟩, M(0)h(0)⟨g_B,k_B⟩ and 2⟨g_B,(KΔ)_B⟩. Both signs in the last two terms are positive in the bulk-source convention. The hinge pairs with the negative of the bulk source.

## Prime coefficient, sizes and total errors

Let M denote the nonzero squares as a multiplicative cyclic group in this paragraph. With the inverse unitary Mellin transform U, K=U* diag(χ(1−x)) U, J=11*/n, P=I−J. Since χ(1−x⁻¹)=χ(1−x) on M, K is real symmetric and circulant. The sole zero x=1 gives K²=P. If λ is a full-group lift of the frequency character in the entry (i,j), extending characters by zero at zero gives
$$
 K_{ij}=k_{i-j}=[J(λ,χ)+J(λχ,χ)]/(2n).
$$
Conjugating the character convention gives the same real entry. For i≠j each Jacobi sum has modulus √p by the Gauss quotient. On the diagonal the sums are J(1,χ)=−1 and J(χ,χ)=−χ(−1)=−1 (the substitutions 1−x and x/(1−x) suffice). Thus the diagonal is **−1/n**, and |Kᵢⱼ|≤√p/n throughout. The one-correction coefficient at i∈F_B is exactly m_i Σ_{j∈B} k_{i−j}(1+m_j)k_j, where m_i=M_t(i,i). Neither factor of the two-column product takes an absolute value. The omitted diagonal in the transfer is already in C, with its negative sign.

Choose any disjoint partition into nonempty pieces of integer size ≤floor(ρn/√p), when this integer is at least one. The absolute row sums give ‖C‖≤ρ (the sharper numerator is 1+(|B|−1)√p). An arbitrarily tiny positive ρ need not permit a singleton. For ρ=T^(−1/3) the cap is asymptotic to T^(7/6)/√2 and ρ≤1/2 eventually. Small p do not enter the limit. For diagnostic runs one can instead certify a singleton from its exact norm 1/n. An empty S needs no partition.

The midpoint law gives E_b≤2b. Every i∈S has −z_b⁰(i)>|z_a⁰(i)|+F_i+c₀. Consequently |S|≤E_b n/(ηd)² and ‖k_S‖²≤(p/n)E_b/(ηd)², without an upper restriction on E_b/√T. The warm forward mean-square bound and marked recursion give Σ_I q²=O(T) and Σ_I q=O(T) (R255 audit, marked rows). Indeed |(Kφ)(0)|≤‖k‖∞Σφ, the mean square of Σφ/(2√n) is bounded by the forward energy sum, and z_t(0) is a geometric average of these marked inputs. For the backward midpoint, with ε=2√w/φ, μ=mean(Mh), the exact squared norm decrement is ‖Δ‖²+(‖εh‖²+nμ²)/2. Thus sup_t ‖h_t^B‖≤‖v_B‖ and Σ_t‖Δ_t^B‖²≤‖v_B‖², where v_B=1_B v.

For ρ≤1/2, ‖g_B‖≤4‖k_B‖. The absolute marked error costs at most 4Σq Σ_B ‖k_B‖²‖v_B‖≤O(T‖k_S‖²). The increment costs at most 8(Σq²)^(1/2) Σ_B ‖k_B‖‖v_B‖≤O(√T‖k_S‖). Disjointness gives the last Cauchy bound. Replacing g_B by ℓ_B in the exterior costs at most 4ρ Σq Σ_B‖k_B‖‖v_B‖. These three bounds are respectively O_η(E_b/T), O_η(√(E_b/T)) and O_η(ρ√E_b). In particular the leading replacement costs O_η(T^(1/6)) at the largest allowed energy. None grows with the number of pieces.

For a larger B put R=√|M_B|, U=sgn(M_B) (either sign on zero). The symmetric part of I−RCRU has same-sign blocks I−R₊C₊₊R₊ and I+R₋C₋₋R₋. The opposite-sign entries cancel since C=C*. A common lower bound δI on these blocks gives ‖(I−RCRU)⁻¹‖≤1/δ by testing against its argument. Factor CM_B=(CRU)R and use (I−AB)⁻¹=I+A(I−BA)⁻¹B. This gives ≤1+1/δ for both I−CM_B and its transpose after inversion. This conditional calculation uses no reciprocals of individual slopes. No such prime gap is needed for the small pieces.

## Paired sign and the full debit

Write B₀=⟨z_a⁰,u_{a+1}⟩+⟨|z_a⁰|,v⟩, D=c₀‖v‖₁, C_v=⟨F,v⟩ and G=log(2+T). Here u is the sum of the piece adjoints by linearity. Exactly H=−⟨z_b⁰,v⟩−⟨|z_a⁰|,v⟩−C_v−D. The affine warm telescope gives ⟨z_b,v⟩=⟨z_{a+1},u_{a+1}⟩+Σ_t⟨√w ε_t,h_t⟩. The bulk affine source costs O(1) by the midpoint loss. On the mark write r_t=⟨k,u_t⟩, s_t=u_t(0). The two backward rows give
$$
 ε_t(0)h_t(0)=q_t[\langle (I+M_t)k,h_t\rangle+2Δ(r_t-s_t)+μ_t].
$$
Here Δ is forward difference. Omitting the mark from the pairing on the right removes k₀ ε_t(0)h_t(0). The R255 one-interval Abel estimate costs O(G²+1) for the scalar increments, mean, and omitted mark. The warm-to-cold endpoint changes and the single step from a to a+1 cost O(1) in counting norm. In detail, ‖z_t−z_t⁰‖²≤2t/T, and the warm update is nonexpansive, hence its step is bounded by its first step. All these costs apply once to the original terminal.

Define X₁ by summing the following scalar over every B and t∈I:
$$
 q_t\langle (I+M_F)k_F+M_F K_{FB}(I+M_B)k_B,\ h^B_{t,F}\rangle,qquad F=F_B .
$$
The exterior includes S∖B as well as all nonreceiver bulk. Summing the exact local equation gives
$$
 |H+B₀+D+C_v+X₁|\ll_η 1+G²+ρ\sqrt{E_b}.                       \tag{1}
$$
Replacing ℓ_B by g_B costs zero truncation error in this display. In particular the positive part [−B₀−D−C_v−X₁]₊ differs from H by o(T^(1/4)) at every allowed energy for the stated choice ρ=T^(−1/3). This uses the full threshold d and exactly the b−a−1 occupation terms. The empty-receiver convention sets every pairing to zero.

## A prime saving on the actual joint expression

Singletons give a more informative arithmetic decomposition. In this section index j always belongs to S. Write cʲ=Ke_j, s=1−1/n, and propagate the actual warm adjoint from Pe_j, writing its rows as uʲ,hʲ *before* multiplication by v_j. Thus the rows in (1) are v_j uʲ,v_j hʲ. At each t decompose

    hʲ = α_j cʲ + rʲ,     α_j = uʲ_{t+1}(j)/s,     ⟨rʲ,cʲ⟩=0.

Indeed ⟨Kuʲ,Ke_j⟩=uʲ(j) and ‖cʲ‖²=s. The midpoint bound gives |α_j|≤1. At b−1 one has α_j=1 and rʲ=0. One step earlier the diagonal entry hʲ(j) is exactly (k₀+Σ_i m_{b−1,i}k_{i−j}²)/2. These identities identify which signed return actually occurs. All terms below use their own t-dependent α_j,rʲ.

Put m=diag entries of M_t, m̄=mean(m), ℓ_j=(1+m_j)k_j and F_j the frequency group with 0 and j removed. Define the actual combined coefficient on F_j by eʲ_i=(1+m_i)k_i+ℓ_j m_i k_{i−j}. Then the following replacement has **absolute error summed over j and t of order O(T/√n)** in the column-parallel part:
$$
 q_t v_j α_j\sum_{i\in F_j}e_i^j k_{i-j}
 \quad\longmapsto\quad
 q_t v_j α_j\left( [K((m-\bar m)k)]_j+s\bar m\,\ell_j\right).       \tag{2}
$$
The orthogonal part remains *signed* against the same eʲ and the same true rʲ. In particular (2) concerns the **sum** of the original exterior and its correction.

To prove (2), the complete Gram identity gives Σ_i k_i k_{i−j}=−1/n for j≠0. Completing the first exterior sum and subtracting its mean-slope row leaves [K((m−m̄)k)]_j, an error at most 2/n+4|k₀k_j|. The exclusions are the two individual sites 0 and j. For the second exterior sum the complete convolution with k² has constant multiplier s. Its other multipliers, indexed by h≠1 in the physical square group, are exactly
$$
 n^{-1}\sum_{x\in Q}\chi((1-x)(1-hx))
 =\frac{-2+\sum_{x\in\mathbb F_p}\chi(x(1-x)(1-hx))}{2n}.          \tag{3}
$$
Here Q denotes the nonzero squares. Fourier orthogonality proves the left formula, using inversion invariance of the prime symbol. To expand the restriction to Q use (1+χ(x))/2 on x≠0. The complete quadratic sum is −1 since h is square and its roots are distinct (the ratio (1−x)/(1−hx) omits one value). Removing x=0 subtracts one more. The cubic has three distinct roots 0,1,h⁻¹. The Hasse bound for its smooth elliptic curve gives absolute cubic sum ≤2√p. This is a complete character sum at one translate, with no ordering of Jacobi phases. In particular
$$
 \|(k^2*m)-s\bar m\mathbf1\|_2
 \le (1+\sqrt p)\|m-\bar m\|_2/n=O(1).
$$
Here convolution uses counting measure and k² is pointwise. The two excluded squares cost at most k₀²+k_j². Now |v_jα_jℓ_j|≤2v_j|k_j| and ‖v·k‖₂≤√p/n. Cauchy bounds the summed absolute convolution discrepancy at one time by O(q_t/√n). The first exterior's constant error costs O(q_t‖v‖₁/n)≤O(q_t/√n). Its two exclusions and those of the square term cost O(q_t/n) using Σ v_j|k_j|≤1. Sum q_t=O(T). The rate T/√n is O(T^(−1/2)) even when E_b/√T diverges. This controls the discrepancy about the *true signed mean slope*, not the magnitude of the mean term. In the singleton case the exact local inverse multiplies ℓ_j by (1+m_j/n)⁻¹, so its own leading truncation costs only O_η(√E_b/n).

For a precise residual let
$$
 Z=\sum_{t\in I,j\in S}q_t v_j
 \left\{α_j\big([K((m-\bar m)k)]_j+s\bar m\ell_j\big)
                +\langle e^j,r^j\rangle_{F_j}\right\}.
$$
Then |H+B₀+D+C_v+Z|≪_η 1+G²+T/√n by (1) at singleton size and (2). **The remaining prime estimate is**
$$
 [ -B₀-D-C_v-Z ]_+=o(T^{1/4})                                      \tag{4}
$$
for every fixed η>0 through all the specified primes. The term K((m−m̄)k) involves two distinct columns, and rʲ is the backward response transverse to the matching column. Equation (3) supplies no factor of p^(−1/2) for their joint pairing: the former is K applied to a signed vector with norm O(1), the latter need only have norm ≤1. Actual time, terminal, signs and debit still enter (4). Taking a norm of each eʲ misses even the completed −1/n contribution. No estimate here makes either remaining term one-signed.

### A complementary check on the debit

In prime physical coordinates write A=(I+K)/2, W=Σ_I φ_t. The forward identity AW=z_b−z_{a+1}+F follows by summing z'−z+A₊=Aφ. Define P₀=⟨|z_a⁰|+z_a⁰,v⟩≥0. The original signed prefix and full occupation in (1), including the correction, therefore satisfy
$$
 B₀+D+C_v+X₁=P₀+D+\langle v,AW\rangle+O_η(1+G²+ρ\sqrt{E_b}).
$$
Indeed both sides equal −H to the indicated accuracy, with the forward endpoint discrepancy bounded separately by O(1). The true occupation is built into AW. It can be displayed explicitly as C_v+⟨v,AW−F⟩. This argument would fail for arbitrary exterior test vectors.

For a real even Mellin multiplier w(x) with 0≤w≤1 and Σ_x w²≤L, let Q_w be its operator on frequency rows. The drift contributed by these weights is at most
$$
 |\langle Q_w v,AW-F\rangle|\le
 \sqrt{L/n}\,\|v\|_1\,\|z_b-z_{a+1}\|
 \ll_η \sqrt L\,(E_b+\sqrt T)/T.                               \tag{5}
$$
This uses ‖Uv‖∞≤‖v‖₁/√n, the true threshold support, and the endpoint bound ‖z_b−z_{a+1}‖≤√E_b+O(1+T^(1/4)). For any symmetric choice of L physical positions, their drift can be deleted **with all C_v retained** at subcritical cost when L=o(√T) at unrestricted energy or L=o(T^(3/2)) at E_b=O(√T). This is a deletion in the physical Mellin representation of the joint drift. Where c=+1 its coefficient is the transform of Σ A₋, where c=−1 it is minus the transform of F, and the identity drift is zero. Those signs follow from the true forward rows.

When Q_w has nonnegative convolution kernel, the signed flux ⟨Q_w v,AW⟩ agrees with the nonnegative ⟨Q_w v,F⟩ to the same error. Examples include averaging over parity classes (physical positions 1,−1) and triangular Fejér weights (1−|l|/L)₊ on the cyclic group of physical exponents, L≤n/2. The latter inverse kernel is |Σ_{j<L}exp(2πijr/n)|²/(nL) for integer L. The weighted number Σw² is at most L. For the parity example the actual coarse flux is
$$
 \frac{(\sum v)(\sum W)}{2n}
 +1_{p\equiv1\ (8)}\frac{(\sum_i(-1)^iv_i)(\sum_i(-1)^iW_i)}{n},
$$
since χ(2) selects the order-two physical site. Its negative part costs O_η(1) at all energies. But the positive coarse credit and the complementary negative flux can both exceed the decision scale in the samples. Dropping the positive coarse credit gives only a stronger sufficient test. In the equivalent deletion (5) the entire original credit stays in the identity. The untrimmed complement remains uncontrolled.

## Six-cell obstruction with the original floors

Here n=2m², m a power of two tending to infinity. Only the kernel changes. Use the same T,a,b,d, both zero starts, the unit mark, cold bulk zero, warm bulk 1/(nT), and the same charged hinge with η=.005. Take A={0}∪A′ of size m, B of size m, and exterior halves E₊,E₋ of size (n−2m)/2. In the R256 five-cell space let V be the normalized centered indicator of A, U the normalization of e₀−1_A/m, N the normalization of 1_B−[m/(n−m)]1_{Aᶜ}, and W₀=(1_{E₊}−1_{E₋})/√(n−2m). Put κ=−.6, γ=.8, δ=κ/√m, θ=1/T, L=cosδ N−sinδ U, R=cosδ U+sinδ N.

**Full-space extension.** Start with the R256 flat reflection including its audited Walsh complement. For a uniformly balanced split B=B₊⊔B₋ put D₀=(1_{B₊}−1_{B₋})/√m. The expected diagonal part of ⟨D₀,KD₀⟩ is Σ_B K_ii/m and the off-diagonal part is −Σ_{i≠j∈B}K_ij/[m(m−1)]. Their absolute sum is O(1/m). Some split therefore has ‖(I−K)D₀/2‖ bounded below. Its normalized negative component is orthogonal to the old five-cell space, and has sup norm O(1/√m) using ‖D₀‖₁=√m and entry flatness. Reflecting this component to positive changes entries by O(1/m), fixes the old restriction and makes D₀ positive. Now rotate by ξ=−γ/√m, R′=cosξ R+sinξ D₀, D′=cosξ D₀−sinξ R. On the six-cell space use

    K′ = cosθ(VV*−LL*)−sinθ(VL*+LV*)+R′W₀*+W₀R′*+D′D′*.

Use the post-flip operator on the orthogonal complement. This kills the constant, squares to P, swaps R′,W₀ and fixes D′. Relative to the enlarged pre-rotation operator the R,D₀ cross coefficients are O(1/√m), the RR* coefficient is O(1/m), and ‖R‖∞≤1, ‖D₀‖∞=1/√m, ‖W₀‖∞=O(1/m). This checks full entry flatness. At the root D₀(0)=W₀(0)=0 and R(0)→1. Thus mk_{B₊}→κ+γ=.2 and mk_{B₋}→κ−γ=−1.4. The sign of ξ matters.

**Forward dynamics.** Use pointwise counting values X=mz(A′), u=mz(B₊), w=mz(B₋), Y=(u+w)/2, e=(u−w)/2. This w denotes a signed state only in this paragraph and the next. Cell constancy follows by invariance and the equality of floors within cells. Energy gives ‖z‖+‖φ‖=O(√T), so small bulk point values are O(√(T/m)). Centering bounds the exterior midpoint times m by O(√(T/m)); evenness and Lipschitz continuity give ⟨W₀,φ⟩=o(1). The small V,L,D′ root entries, the W₀ row and the energy bound then give z(0)=o(1), φ(0)=2+o(1), q=1+o(1), all uniformly. We have ⟨R′,φ⟩=2+o(1) by the root contrast and |δ|√T+|ξ|√T=o(1). The W₀ coefficient of z evolves by a half average with ⟨R′,φ⟩, giving 2(1−2^(−t))+o(1). Thus mφ(E±)=√2+o(1) after ceil(log(2+T)) initial steps and is bounded throughout.

Summing the cells gives √m⟨V,φ⟩=mφ(A′)+2−√2+o(1) and √m⟨L,φ⟩=m[φ(B₊)+φ(B₋)]/2−√2−2κ+o(1) after this start. The subtracted √2 is the scaled exterior mean. On the difference row, ⟨D₀,K′φ⟩=cos²ξ⟨D₀,φ⟩+sinξ(⟨W₀,φ⟩−cosξ⟨R,φ⟩). Its last term times √m/2 tends to +γ. The cos²ξ−1 error on this scale is O(√(T/m)). At A′ and in the mean of B the extra terms along R cost o(1) since R=O(1/m) pointwise there and |ξ|√T=o(1). The cosθ linearization error after scaling is O(√(mT)/T²)=o(1). The scaled bulk smoothing width is exactly √(2/T) for the warm recurrence and zero for cold. Substitution, with A_*=(2−√2)/2, B_*=(√2+2κ)/2, gives the uniform rows for either trajectory:

    X′ = max(X,0)+A_*−(|u|+|w|)/(4T)+o(1)
    u′ = (u−|w|)/2+B_*−|X|/(2T)+γ+o(1)
    w′ = (w−|u|)/2+B_*−|X|/(2T)−γ+o(1).

The initial constants may have bounded errors for the first logarithmic interval. The unforced half-pair map is a midpoint with a nonexpansive map. Discrete Gronwall first gives O(log T) on the initial interval and O(T) up to b. The unforced distance to the nonpositive diagonal, in units proportional to √((Y₊)²+e²), becomes 0 for Y≤−|e|, |e| for Y≥|e|, and (|e|+Y)/2 in between. In each region this is ≤1/√2 times the original distance. Bounded forcing now gives Y₊+|e|=O(1), and (−X)₊=O(1). Centering plus the exterior estimate give E_b=O(1+T²/m)=O(√T).

**Macroscopic limit and microscopic plateau.** With time s=t/T, x=X/T, y=Y/T, the interior drift is (A_*−|y|/2,B_*−|x|/2). The unscaled boundary regulators are the added (−X)₊ and the subtracted (u₊+w₊)/2 on the mean row. They are bounded and supported within O(1) of their respective axes. Interpolating the scaled states and accumulated regulators gives uniformly Lipschitz sequences. Any limit solves the normal reflection equation on x≥0,y≤0. The regulator contribution to the derivative of squared distance between two solutions is nonpositive, so Gronwall gives uniqueness. Initial logarithmic transients vanish after scaling. Direct substitution gives the common limit for both floors. Up to s₀=2B_*/A_* it is (A_*s,0). Thereafter it is

    (2B_*+2A_* sin((s−s₀)/2), 2A_*(cos((s−s₀)/2)−1)).

In particular y(4)≈−.62296955 and x(4)>0. On each compact subinterval of (0,s₀), c(s)=B_*−A_*s/2 is positive. On a slightly larger compact interval, the bounded difference and positive c force any large negative Y up by at least a fixed amount per step until it is bounded. This takes o(T) steps since Y/T→0. Boundedness persists: outside a fixed lower threshold both halves are negative and the drift is positive, and a crossing step is bounded. The frozen map of the half pair has unique fixed point (2c,−2γ). In fact u+|w|=2(c+γ) and w+|u|=2(c−γ) force precisely these signs when c,γ>0. The frozen midpoint Fejér inequality decreases squared distance to this point by at least the squared step. On a bounded set, for c in a compact positive interval and distance ≥ε, the residual has a positive minimum. A uniformly bounded number of steps therefore brings the frozen pair within ε, where it stays. The actual pair tracks to 2ε by freezing over this many steps before each target time, since its forcing errors are o(1) and the map is nonexpansive. Sending ε to zero gives the claimed uniform mixed-sign plateau. This argument also handles the warm width, which is already in the uniform row error.

On compact intervals after s₀ both halves are macroscopically negative. The positive scaled activations stay bounded everywhere by Y₊+|e|+O(T^(−1/2)). Riemann summation, removing arbitrarily short endpoint/transition intervals, now gives mF(B₊)/T→2L_F, mF(B₋)/T→0, L_F=B_*s₀/2≈.03916738. Both have mz_b⁰/T→y(4), m|z_a⁰|/T→0. The original threshold mc₀/T→2√2η. Both gaps are strictly positive at .005, while A′ is cold positive, the exterior is O(1/m) and the mark is excluded. Thus S=B₊⊔B₋ eventually. More precisely H/T^(1/4) tends to 2^(1/4) times the root mean square of −y(4)−2L_F−2√2η and −y(4)−2√2η. Both endpoints, every earlier warm plus credit and the entire threshold enter these two values.

**Completion and the true adjoint.** On an interior interval before s₀ the normalized warm plus levels tend to 2√2 c(s) and zero. For example [0.15,0.40] in s puts the first strictly inside [.07,.28], while q≤2. For the R256 moving cutoffs, E_b is of order √T by the terminal lower bound just obtained, so the upper cutoff tends to infinity. On B₋ the positive activation level is O(1/T), below T^(−1/4)/log(2+T). Hence the mixed forced mask works there too. For the fixed-band criterion, allowing arbitrary weights in [0,1] on already paid cells is legitimate: multiplying the R256 individual absolute tail estimates by 1−ω≤1 preserves those estimates. The projected pairing identity follows from (I+M)h=(I+K)u_{t+1}−2Δ+μ1; pairing with ωk gives the same O_η(1) aggregate increment/mean cost. On the critical branch the projected mass o(T^(−1/2)) for every fixed band and cutoff would suffice after removing fixed-cutoff tails in the R256 order.

At the forced times f=k on B₊, f∈[k,0] on B₋ and f=0 elsewhere. Since D′ is a unit positive eigenvector and ‖D′−D₀‖=O(m^(−1/2)), every completion satisfies

    ‖P₊f‖ ≥ ⟨D′,f⟩ ≥ (κ+γ+o(1))/(2√m) − O(1/m).

Here the sign on the free half can only increase ⟨D₀,f⟩. Thus Σ‖P₊f_t‖²≳T/m≍T^(−1/2). For contiguous blocks of maximum size o(T), retain the blocks wholly in the chosen interval. Their total length is ≳T and their q-weighted averages obey the same signed bound since q=1+o(1). For the finite minimum, the orthogonal six-cell average commutes with P₊ and preserves feasibility. The forced half is fixed, so it suffices to minimize a scalar quadratic over [0,1] on the free half.

Propagate the genuine warm adjoint of the charged hinge. It is six-cell constant. In orthonormal coordinates the mean indicator of B tends in norm to L and its difference to D′. Their eigen-actions on this pair tend respectively to −1,+1. Thus the B-to-B block in half coordinates tends to negative swap, with coupling to the other four cells o(1); the constant projector on these rows is o(1) as well. On the interior plateau M_B tends to diag(+1,−1). The resulting backward block tends to (I+diag(+1,−1)·negative_swap)/2, of norm 1/√2. Iterating back from the right of a larger compact interval, the initial norm ≤1 decays geometrically and the other-cell forcing sums to o(1). Both ‖1_B u_{t+1}‖ and ‖1_B h_t‖ are o(1) uniformly on the smaller interval. After s₀, 1+m_i=o(1) uniformly on each late compact, directly from the negative macroscopic state and the true floor. Near 0,s₀,4 a total O(εT+1) times costs O((εT+1)/√m), using bounded q, ‖k_B‖=O(m^(−1/2)), and ‖h_t‖≤1. Taking the size limit and then ε↓0 gives Σ_{t,i∈B}|q_t(1+m_i)k_i h_t(i)|=o(T^(1/4)). This controls the original **unsplit** inside. The completed energy nevertheless has a critical lower bound, and the true hinge has a critical lower bound even after paying the full credit. This refutes both a model-uniform completed-mask saving and a model-uniform joint D2 saving under these common hypotheses. The constructed operator is a flat Walsh-based reflection. It represents neither a prime Paley operator nor a square-order finite-field Paley localization. No square-order Paley counterexample is used.

## Finite evidence and replay

The owned script uses full cyclic prime FFTs, both true forward trajectories, and a separate backward solve for each actual terminal piece. It checks the original hinge, the affine telescope, the marked Abel identity, the signed local inverse (including its mark and increment), linear reconstruction, and the exact finite residual of (1) after reinstating all its error terms. It also checks the Hasse multiplier bound and, through p=100049, the exact cubic formula at up to three distinct translates using modular integer sums. The asymptotic bounds are analytic. The orbit data below use double precision.

For η=.005 the four previously quoted normalized raw/projected masses in the R256 prime [.05,10], Q=2 mask reproduced to their printed precision: 4.1909043/.87709167 at 53, .42702755/.15858843 at 997, .0055743517/.0027462709 at 9413, and .00000027576421/.00000013790847 at 100049. At 373 the four-piece exact local identity residual was below 10⁻¹⁸, although the local M and C did not commute. At 100049 there were 654 receiver sites and 14 pieces. The signed original exterior, exact correction, one-correction approximation and part of the exact effective exterior on *other receiver pieces*, divided by T^(1/4), were −.1068904, .00001403801, .00001384566 and .0001272944. The last number is a subset of the total and must not be added again. At .1 both 373 and 9413 have empty hinges. Prime 1000033 was a forward-only check with T=80, 266 receiver sites, E_b/√T=.6310851 and H/T^(1/4)=.0025961.

The singleton runs below apply (2) to both signed exterior coefficients together. Each column is divided by T^(1/4). The last column sums individual absolute substitution errors before summing over time and receivers.

| p | Exact column-parallel term | Replacement (2) | True orthogonal term | Absolute error |
|---:|---:|---:|---:|---:|
| 53 | −.40420743 | −.25573538 | −.25293755 | .14875711 |
| 373 | −.15514298 | −.13607903 | −.14734161 | .02934811 |
| 997 | −.18313432 | −.16810119 | −.19803706 | .01517785 |
| 3253 | −.11807780 | −.11240749 | −.22029784 | .00584089 |

For the parity test at 65537, the order-two pairing divided by scale is −.0009586883. At 100049 it is +.001476176. The two-mode total fluxes including the identity are +5.3034903 and +5.0152668, while the signed complementary fluxes are −5.3448706 and −5.0501189. Their respective two-mode drift discrepancies from their genuine smoothed credit are +.000009873888 and −.000004475852. These finite cancellations explain the importance of preserving the full credit in (5).

All four six-state runs selected exactly both split halves as the terminal receiver. Here the count is the number of times forcing only B₊ in [.07,.28] at Q=2. The third column of numerical results sums absolute values over *individual inside coordinates* using the true backward row.

| m | Forced count / T | √T × summed minimum on those times | Absolute inside / T^(1/4) | H / T^(1/4) |
|---:|---:|---:|---:|---:|
| 1024 | .46093750 | .00594580 | .00155645 | .69659405 |
| 16384 | .50430504 | .00704244 | .00024866 | .68704664 |
| 262144 | .50552219 | .00713574 | .00003936 | .68211408 |
| 1048576 | .50599815 | .00715032 | .00001563 | .68094081 |

Run in the assigned checkout. The first two checks apply while round 256 is current. The remaining commands use the frozen inputs and the owned replay independently of coordinator status.

~~~sh
cd /Users/lyuyuwei/Paley
python3 -B scripts/round_review.py check --current
python3 -B scripts/round_review.py mission --call signed-local-resolvent | cmp - coordination/missions/round-257/signed-local-resolvent.md
shasum -a 256 coordination/round-256.json research/round-25{5,6}-acceptance.json research/gpt-{isolated-audit-220,independent-audit-255,receiver-activation-band-256,independent-audit-256}.md coordination/drafts/round-256-projected-activation-band.md research/paley-256-receiver-activation-band-replay.py coordination/drafts/round-257-{opposite-column-completion-control,signed-local-resolvent,activation-projection-completion}.md
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
r=research/paley-257-signed-local-resolvent-replay.py
.venv/bin/python -B "$r" --bands --primes 5 17 53 97 373 997 3253 5077 9413
.venv/bin/python -B "$r" --cap 64 --bands --primes 65537 100049
.venv/bin/python -B "$r" --returns --primes 5 53 97 373 997 3253
.venv/bin/python -B "$r" --eta .1 --primes 373 9413
.venv/bin/python -B "$r" --forward-only --primes 1000033
.venv/bin/python -B "$r" --controls 1024 16384 262144 1048576
shasum -a 256 research/gpt-signed-local-resolvent-257.md "$r"
~~~

Replay script SHA-256 is `b2939e5a15f90d4695e09f660403a23990f786611042a04ae20b33d20d548d79`. The accompanying final message binds the report's final bytes.

## Verdict

The signed local transfer holds, with an O_η(T^(1/6)) one-correction error at ρ=T^(−1/3), the true marked term, and no loss per piece. The six-cell control proves a strict obstruction to the completed-mask criterion in the flat-reflection class with the original charging rule.

On the prime orbit (2) removes the nonconstant squared-column discrepancy from the actual joint exterior at total error O(T/√n). The surviving signed inequality is (4), with the original prefix, threshold and full occupation. The distinct-column slope term, its mean-slope partner and the true orthogonal adjoint response still have to be controlled together. Bound (5) pays only the stated portion of their equivalent charged drift. At E_b=o(√T), H≤√E_b already suffices. The decision-scale signed estimate remains open both at energy comparable to √T and on subsequences with E_b/√T→∞ up to E_b≤8T. The analysis supplies a quantitative prime reduction and leaves the first D2 tail and the ordinary Lovász theta limit open. This is the sole investigator's assessment.
