# R308 two-column diagnostic

For a prime p congruent to 1 modulo 4 take H=(F_p^×)^2 and n=(p−1)/2. Put s(x)=χ(1−x), where χ denotes the quadratic character, and choose the physical characters η_i of H so that
k(i−j)= n^(-1) Σ_{x∈H} s(x)η_{i−j}(x).
For a real row weight a put â(u)=n^(-1/2) Σ_i a_i conj(η_i(u)).
For d=j−k, take ν to be either character of F_p^× restricting to η_d. Define

T_ν(u)=p^(-1/2) Σ_{v∈F_p^×} conj(ν(v))χ((1−v)(v−u)).

The exact weighted Gram entry is

Σ_i a_i k(i−j)k(i−k)
 = sqrt(p)/(2 n^(3/2)) Σ_{u∈H} conj(â(u) η_k(u)) (T_ν(u)+T_{νχ}(u)).

Expand the two columns and change variables to u=vw. Since v is a square,
s(v)s(u/v)=χ((1−v)(v−u)). The column phases give conj(η_k(u)η_d(v)).
Extend the inner v-sum using 1_H(v)=(1+χ(v))/2 for nonzero v. The formula includes u=1, where the inner H character sum is −1 for d≠0.

Writing J for the Jacobi sum and G for the Gauss sum with a fixed nontrivial additive character, the Mellin coefficient against ρ(u) is

p^(-1/2) J(ρ conj(ν) χ,χ) J(ρ,χ)
 = p^(-3/2) G(ρ conj(ν)χ) G(ρ) conj(G(ρ conj(ν)) G(ρχ)).

The first formula follows by multiplicative convolution after factoring χ(v−u)=χ(v)χ(1−u/v). With characters extended by zero, J(A,χ)=G(A)G(χ)conj(G(Aχ))/p when Aχ is nontrivial. At Aχ=1 it follows from J(χ,χ)=−χ(−1), G(1)=−1, and G(χ)^2=pχ(−1). Thus the Mellin identity includes the exceptional characters. Mellin inversion identifies T_ν with the normalized Katz (2,2) hypergeometric sum having upper characters {conj(ν)χ,1} and lower characters {conj(ν),χ}; the latter are conjugated in the sum written with x_1 x_2/(y_1 y_2)=u and additive phase ψ(x_1+x_2−y_1−y_2). This specifies the trace up to the conventional scalar normalization.

For d≠0 the two multisets are disjoint, and their products agree. Katz gives geometric irreducibility, tame monodromy at 0 and ∞, and a tame pseudoreflection at 1 of determinant 1. This pseudoreflection is nonidentity unipotent, giving infinite geometric monodromy. In rank 2 with geometric irreducibility this gives non-solvable monodromy. The complexity is uniformly bounded. See Katz, section 2, https://web.math.princeton.edu/~nmk/g2hyper62finalcorr.pdf and Fouvry–Kowalski–Michel–Sawin, Remark 1.1 and Lemma 11.2, https://arxiv.org/pdf/2511.09459.

For the late signed source e in the R308 block test, f=Br and a=|e|. The term where this calculation applies is −⟨e,K'f⟩, together with the other original terms +⟨e,Af⟩−⟨r,C+θ⟩. For unit f after scaling by its norm, set M=Σ_i a_i|(K'f)_i|². With ||a||₁=O(sqrt(p)), Cauchy prices the pairing at o(p^(1/12)) if M=o(p^(-1/3)). The diagonal contribution is O(p^(-1/2)) by the Jacobi entry bound. The absolute estimate is only a sufficient condition for the signed test.

Writing â=n^(-1/2)(hat(sqrt(a))*hat(sqrt(a))) on H, each lift gives an exact product-kernel bilinear sum with prefactor sqrt(p)/(2 n²). The unrestricted product kernel has operator norm at most sqrt(p) on H by multiplicative Plancherel and the displayed Jacobi-product Mellin coefficients (average the two full-field lifts). This gives the familiar O(p^(-1)||a||₁) individual-column estimate. A hypothetical p^(−δ) saving from the larger dense trivial bilinear scale p||a||₁ gives only O(p^(−1/2−δ)||a||₁) per Gram entry. Even granting that saving over all y, termwise summation at ||f||₁²=O(sqrt(p)) would need δ>5/6 to meet the sufficient M bound. The stated Type II theorem has a dyadic second variable in a specified size range. No assertion of an arbitrary translated interval result is needed for the loss calculation. This leaves the coupled j,k summation at the true weights or a direct signed estimate open.

check.py checks the formula against all p−1 squared Mellin entries and all n squared weighted column pairs for p in {13,29,101,173}. Its a uses a binary64 warm late mean and damped cold activation from h=b=4T. The script checks the identity even when a receiver mask is empty, since the identity holds for every column choice. This check concerns finite algebra, not the gate estimate or independent review.
