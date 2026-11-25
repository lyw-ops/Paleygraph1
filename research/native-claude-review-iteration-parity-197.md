# Review of `research/iteration-parity.md` (Round 197, call `review-iteration-parity`)

Reviewer: Claude Fable 5.2, research session of Round 197. This is an agent review. It is not human acceptance and not mathematical certification. I wrote none of the reviewed draft. No existing note, record or hash was edited; no claim about the target (ϑ(H̄)/√n → 1 through primes) is made anywhere below.

Reviewed bytes: `research/iteration-parity.md`, SHA-256 `9b33ce2acc86cb09e27b7d7272dfe784d9faed99708d989c1c4c2908d83f2ccf` (the hash in the mission file and in all 63 records that name the draft).

Evidence labels used throughout:

- **[P]** proved, and the argument checked by me line by line (ordinary mathematics, given the sourced inputs it names).
- **[S]** sourced: the cited statement was read at source and its hypotheses compared with the use; the proof inside the source was not re-derived.
- **[S?]** not verified at source (stated from general knowledge or from the draft's own citation; nothing rests on it unless said).
- **[N-exact]**, **[N-interval]**, **[N-float]** numerical evidence: exact integer arithmetic, outward Arb enclosures, float64. Numerical rows confirm instances; they prove no asymptotic statement.

## 0. Result in brief

The fixed-depth argument of the draft is correct, with four repairs that change no conclusion (one missing hypothesis that is satisfied by every object the argument forms, two citation precisions, one statement that needs to be worded more narrowly). It holds for all prime powers q ≡ 1 (mod 4), not only primes; primality is used nowhere. It gives no rate and nothing uniform in the depth, so it is consistent with the non-vanishing stationary marks at squares. Of the downstream uses, the fixed-depth ones are covered; the growing-depth window of Round 38 needs quantitative bookkeeping that is not in this draft and was not reviewed here.

## 1. The statements the draft makes

Notation of the draft and of `research/smoothing.md`: q the field order (the draft writes p), Q the nonzero squares, n = (q−1)/2, s(a) = χ(1−a) on Q, K = F diag(s) F⁻¹ on even real vectors indexed by Q̂, x = Fs/√n, w₀ = 1, w_k = τ/n, Φ(v)_k = √(v_k² + 4w_k), φ(y) = √(y² + 4τ).

**(A) Marked coordinate of the Picard iterates.** Verbatim (first paragraph):

> "This gives a proof draft that $v^{(t)}_0\to0$ through primes $p\equiv1\pmod4$ for every fixed smoothing weight $\tau>0$ and every fixed number of Picard updates $t$. It uses the local multiplicative convolution formula at $1$. The estimate needed to let the iteration depth grow with $p$ remains open."

and, at the end of "Application to the Picard iterates", for v^{(t+1)} = KΦ(v^{(t)}), v^{(0)} = 0, V_t = √n v^{(t)}, a_t = v^{(t)}₀:

> "Induction using the empirical cancellation, Lipschitz continuity of $\phi$, and $\|K\|_{2\to2}\le1$ proves both $a_t=o(1)$ and $\|V_t-W_t\|_{2,n}=o(1)$ for fixed $t$."

Quantifiers: for every τ > 0 and every integer t ≥ 0: lim_{p→∞} v^{(t)}₀ = 0. No rate. No uniformity in τ or in t. W_t is the bulk model W₀ = 0, W_{t+1} = 2x + Kφ(W_t), and ‖·‖_{2,n} is the normalized ℓ² norm.

**(B) Marked coordinate of the averaged iterates.** For z^{(t+1)} = (z^{(t)} + KΦ(z^{(t)}))/2 from 0 ("The remaining analytic limit" and "A criterion involving only the iterates"):

> "The same fixed-depth argument applies, since all new terms are linear combinations of the existing iterate and the even feedback." … "All the finitely many marked coordinates $z^{(t)}_0$ tend to zero".

Same quantifiers as (A).

**(C) Odd bulk means.** What the draft states is two things, both in "Application to the Picard iterates":

> "For fixed $t$ and a chosen approximation accuracy, each $W_t$ can be approximated in normalized $\ell_2$ by a bounded linear combination of negative fields." … "All odd moments of the approximating fields are $O(p^{-1/2})$ at fixed complexity." … "Taking $p\to\infty$ and then the approximation error to zero yields $\frac1n\sum_k x_k\phi(W_{t,k})\longrightarrow0$ for every fixed $t$."

So the O(p^{-1/2}) statement is about the *approximating* fields (finite combinations of "negative fields"), and the only statistic of the iterates themselves that the draft displays is n⁻¹Σ x_k φ(W_{t,k}) → 0 (no rate). The coordination layer's phrase "vanishing of fixed-degree odd bulk means" is not a displayed statement of the draft; see §4, Repair 4, for what the argument does and does not give.

**(D) Uniform fixed-expression trace estimates** (section of that name). With m_M(ψ) = Σ_{a≠0} ψ(a) t_M(a) and 𝒜(M)(k) = (m_M(ψ) + m_M(ψχ))/2 for a lift ψ of k:

> "With any fixed expression, the ranks, convolution dimensions and completeness exceptions are bounded independently of $p$."
>
> "A fixed odd product of negative traces has normalized mean $O(p^{-1/2})$ by character orthogonality." … "The same estimate applies to an odd product of lifts averaged to $\widehat Q$ by expanding into the two Kummer twists before taking the mean."
>
> (even polynomial rule) "applying $K$ to the polynomial replaces each positive object by the twist of its nonpunctual part. The result is a finite linear combination of negative fields up to $O(p^{-1/2})$ in normalized $\ell_2$ … The same error bound holds pointwise for the exceptional-character correction".

The implied constants depend on the expression (number of factors, the objects), not on p.

**Order of limits**, verbatim: "The order of limits in the proof fixes the polynomial approximations and iteration depth before taking $p\to\infty$. Their pointwise bounds, ranks, and errors can depend on depth." So: τ, t, accuracy ε fixed → p → ∞ → ε → 0. Depth growing with p is explicitly not claimed.

**Field orders**, verbatim (last part of "A criterion involving only the iterates"): "The same tame inertia argument applies over quadratic extensions, where the subfield clique forces a different asymptotic theta constant." The first paragraph says "through primes"; the body says "Work on $\mathbb G_m/\mathbb F_p$".

The draft also contains deterministic statements about the averaged iteration (norm identity, residual decay, two sufficient criteria). They are not part of `cand:fixed-depth-marked-cancellation`; §3.4 records what I checked of them.

## 2. Sources

### 2.1 What was read

- **Rojas-León, "Local convolution of ℓ-adic sheaves on the torus", arXiv:1106.1398v1 (7 June 2011).** This is the file behind the draft's link and the only arXiv version (the abstract page lists v1 only). Read as rendered pages: §1, §2 (pp. 1–4), and §5 from Theorem 5.1 to Proposition 5.10 (pp. 15–22), including the proofs of Theorem 5.1 (skimmed), Corollaries 5.3, 5.4, 5.6, 5.7 and Lemma 5.5. A web search gives the published version as Math. Z. 274 (2013), 1211–1230; **the published version was not retrieved, and its numbering was not compared [S?]**.
- **Katz, "Convolution and Equidistribution: Sato–Tate theorems for finite-field Mellin transforms", the preprint PDF `mellin331.pdf` on the author's Princeton page** (the file the draft links; SHA-256 of my download `af8a4d93…d0aa14`). Read as extracted text: Chapter 1 (the passage on bad characters), Chapters 2, 3, 4, 5, Theorem 6.1, the proof of the main theorem in Chapter 7 with Remark 7.5, and Chapter 19 up to Theorem 19.9. The book version (Annals of Mathematics Studies 180, 2012) **was not retrieved; numbering not compared [S?]**.
- Not retrieved: Gabber–Loeser, Laumon, Deligne Weil II, Katz ESDE, Chen–Hu–Hu–Wang–Yang (arXiv:2610.22971). Statements attributed to them below are marked [S?] or are quoted through Katz / Rojas-León.

Downloads are outside the repository.

### 2.2 The cited statements, with their hypotheses

**Rojas-León.** Setting (§2): k a finite field, k̄ its algebraic closure, ℓ ≠ char k; no restriction on the characteristic. S is the subcategory of D^b_c(𝔾_{m,k̄}) of objects whose cohomology sheaves are successive extensions of Kummer sheaves; "𝒫" is the image of the perverse objects in the quotient by S, and convolution is taken there. An object of 𝒫 is *semisimple* "if it is isomorphic in 𝒫 to a semisimple perverse sheaf", and "the convolution of two semisimple objects is semisimple" (citing Katz, paragraph after Lemma 3.3). For a **semisimple** perverse K and t ∈ k̄^×, K_(t) is defined as H⁻¹ of the cone of the specialization map, with (p. 3–4)

> 0 → ℋ⁻¹(K)_η̄ / ℋ⁻¹(K)_t → K_(t) → ℋ⁰(K)_t → 0, "where ℋ⁻¹(K)_t is the stalk of ℋ⁻¹(K) at t, which coincides with the I_t-invariant subspace of ℋ⁻¹(K)_η̄ since K is semisimple".

- **Theorem 5.1** (p. 15): "For every u ∈ k̄^× there exist bi-exact functors ρ^{(u)}_{(0,∞)} : ℛ^w_0 × ℛ^w_∞ → ℛ_u and ρ^{(u)}_{(s,t)} : ℛ_s × ℛ_t → ℛ_u for s,t ∈ k̄^× with st = u such that, if we define ρ^{(u)}_{(∞,0)}(ℱ,𝒢) := ρ^{(u)}_{(0,∞)}(𝒢,ℱ), for every K, L ∈ 𝒫 there is an isomorphism of I_u-representations (K∗L)_(u) ≅ ρ^{(u)}_{(0,∞)}(K^w_(0), L^w_(∞)) ⊕ ρ^{(u)}_{(∞,0)}(K^w_(∞), L^w_(0)) ⊕ ⊕_{st=u} ρ^{(u)}_{(s,t)}(K_(s), L_(t))." Hypotheses: K, L in 𝒫; since K_(s) is only defined for semisimple objects, K and L are semisimple (the introduction says "for any semisimple perverse objects K, L"). K^w_(0), K^w_(∞) are the *wild* parts of the monodromy at 0 and ∞.
- **Corollary 5.3** (p. 19): "Let K, L ∈ 𝒫. Suppose that (1) K_(0) and L_(∞) do not have any positive slope in common and (2) K_(∞) and L_(0) do not have any positive slope in common. Then S(K∗L) = S(K)·S(L)." (S(·) is the set of points u with (·)_(u) ≠ 0.)
- **Lemma 5.5** (p. 20): "for every semisimple K, L ∈ 𝒫 which are smooth on 𝔾_{m,k̄} − {1} and tame at 0 and ∞ we have ρ^{(1)}_{(1,1)}(K_(1), L_(1)) ≅ R⁻¹Φ_{(1,1)}, where RΦ is the vanishing cycles complex for the object K ⊠ L relative to μ_S." Its proof ends with the exact sequence 0 → (R⁻¹π_*M)_1 → (R⁻¹π_*M)_η̄ → R⁻¹Φ̃ → (R⁰π_*M)_1 → 0.
- **Corollary 5.7** (p. 21): "Let ℱ ∈ ℛ^t_s and 𝒢 ∈ ℛ^t_t. Then ρ^{(st)}_{(s,t)}(ℱ,𝒢) ≅ ℱ ⊗ 𝒢." Hypothesis: both representations tame. (Remark 5.8: false without tameness.)
- **Corollary 5.9** (p. 22): "If K and L are everywhere tamely ramified, then K∗L is everywhere tamely ramified."

**Katz.** Setting (Chapter 2, first lines): "Let k be a finite field, q its cardinality, p its characteristic, ℓ ≠ p a prime number". No primality of q.

- Chapter 2: 𝒫 is the full subcategory of perverse sheaves with no shifted Kummer sheaf as subobject or quotient; N ⋆_mid M := Image(N ⋆_! M → N ⋆_* M); by Gabber–Loeser the two convolutions coincide on Perv/Neg, which is a neutral Tannakian category "with δ₁ as the unit object, M ↦ [x ↦ 1/x]^*DM as the dual, and χ(𝔾_m/k̄, M) as the dimension", and 𝒫 ≅ Perv/Neg.
- **Lemma 2.1**: "For a semisimple object N ∈ 𝒫, the compact cohomology groups H^i_c(𝔾_m/k̄, N) vanish for i ≠ 0." Hypothesis: N semisimple in 𝒫.
- Chapter 3: "For any Kummer sheaf ℒ_χ on 𝔾_m/k̄, the operation M ↦ M ⊗ ℒ_χ is an autoequivalence of 𝒫 with itself as Tannakian category." 𝒫_ss (semisimple objects) "is a subcategory stable by middle convolution".
- Chapter 4: objects of 𝒫_arith that are ι-pure of weight zero are geometrically semisimple and "stable by middle convolution and form a full Tannakian subcategory"; "The same holds for the objects N in 𝒫_arith which are geometrically semisimple, resp. which are arithmetically semisimple". **Theorem 4.1**: "Suppose that N in 𝒫_arith is ι-pure of weight zero and arithmetically semisimple. Then the following six conditions are equivalent. (1) … the 'forget supports' map is an isomorphism j_!N ≅ Rj_*N. … (5) For every object M in ⟨N⟩_arith, the 'forget supports' map is an isomorphism j_!M ≅ Rj_*M. …". **Corollary 4.2**: "Suppose N in 𝒫_arith is ι-pure of weight zero and arithmetically semisimple. If a character ρ of some G(E) is good for N, then for every M in ⟨N⟩_arith, H⁰_c(G/k̄, M ⊗ ℒ_ρ) is ι-pure of weight zero for Frob_E, and the construction M ↦ H⁰_c(G/k̄, M ⊗ ℒ_ρ) is a fibre functor on ⟨N⟩_arith, on which Frob_E acts and is ι-pure of weight zero." Hypotheses: **ι-pure of weight zero and arithmetically semisimple**.
- Chapter 1 (Overview): "if we denote by rk(N) the generic rank of N, there are at most 2rk(N) bad ρ for N", because bad characters are the inverses of the tame characters occurring in the local monodromies at 0 and ∞.
- Chapter 5: for good χ, "This action of Frob_E on ω_χ gives us an element in the Tannakian group", i.e. Frobenius acts as a tensor automorphism of the fibre functor.
- Chapter 7, proof of the main theorem: "For any ρ, the cohomology groups H^i_c(G/k̄, M ⊗ ℒ_ρ) vanish for i ≠ 0, cf. Lemma 2.1, so the Lefschetz Trace formula gives Trace(Frob_E | H⁰_c(G/k̄, M ⊗ ℒ_ρ)) = Σ_{s∈G(E)} ρ(s) Trace(Frob_{E,s} | M). By the main theorem of Deligne's Weil II, H⁰_c is ι-mixed of weight ≤ 0, so we have the estimate |Trace(Frob_E | H⁰_c(G/k̄, M ⊗ ℒ_ρ))| ≤ 'dim'(M)", and, summing over all characters, "the first sum (1/#All)Σ_All is Trace(Frob_{E,1}|M)", with |Trace(Frob_{E,1}|ℱ)| ≤ gen.rk(ℱ)/√#E for a middle extension pure of weight −1 (Weil II 1.8.1). This is the computation the draft's second section repeats.
- **Lemma 19.5**: "Suppose S, T ⊂ G(k̄) are finite nonempty subsets, and N ∈ 𝒫_geom is lisse outside S and geometrically semisimple. Suppose further that the local monodromy of N at both 0 and ∞ is tame. Suppose M ∈ 𝒫_geom is lisse outside T, and geometrically semisimple. Then their middle convolution N ⋆_mid M is lisse outside ST."

The draft cites "Katz, Chapters 2 and 19" and "Chapters 4, 5 and 19" without statement numbers except Lemma 2.1; the statements above are the ones its steps need, and all of them exist with the hypotheses shown.

## 3. Step-by-step check

Status words: **correct**, **correct with repair** (the repair is in §4), **gap**, **wrong**. No step came out as "gap" or "wrong".

### 3.1 "Types of local inertia"

| # | Step of the draft | Status | Basis |
|---|---|---|---|
| 1 | Setting: Katz's pure weight-zero middle-convolution category on 𝔾_m over the finite field; types read geometrically, traces arithmetically. | correct with repair (Repair 1) | [S] Katz Ch. 2, 4. The later use of Theorem 4.1 / Corollary 4.2 also needs *arithmetic* semisimplicity, which the draft does not state. |
| 2 | Definition of T (twist of the nonpunctual part by ℒ_{χ(1−a)} on U = 𝔾_m∖{1}, middle extension, same shift) and of the negative and positive types. | correct | Definitions. A Kummer sheaf fits the wording of the positive type literally (trivial inertia at 1) but is excluded by "Negligible Kummer objects are excluded"; negative objects cannot contain one because their inertia at 1 is nontrivial. |
| 3 | The convolution dual of a negative object is negative. | correct | [S] dual = [x ↦ 1/x]^*D (Katz Ch. 2). [P] Verdier duality replaces each tame character at 1 by its inverse, and so does the pullback by x ↦ 1/x, which fixes the point 1; −1 is its own inverse, so the eigenvalue is preserved whatever the conventions. Lissity on U, tameness, semisimplicity and the absence of a punctual part are preserved. |
| 4 | T maps (the nonpunctual part of) a positive object to a negative object; its stalk at 1 vanishes; the trace function of T(C) is s·t_C on all of 𝔾_m(𝔽_q), the factor s(1) = 0 killing the punctual part. | correct | [P] unipotent ⊗ (character of order 2) has only the eigenvalue −1, hence no inertia invariants, hence stalk 0 at 1 for the middle extension. On U both sheaves are lisse and traces multiply. This needs that C is lisse on U and has punctual part only at 1, which is part of the definition of the type. Checked on instances in §7 (K𝒜 identities hold exactly in the word tests by construction; the vanishing at 1 is s(1) = 0). |
| 5 | neg ⋆ neg and pos ⋆ pos are positive: only the pair (1,1) contributes in Theorem 5.1 "because both boundary monodromies are tame". | correct | [S] Theorem 5.1: the two boundary terms involve only the wild parts K^w_(0), K^w_(∞), which vanish; K_(s) = 0 for s ≠ 1 and ρ is bi-exact, so the sum reduces to ρ^{(1)}_{(1,1)}(K_(1), L_(1)) at u = 1 and to 0 at u ≠ 1. Hypothesis "semisimple" holds (geometrically semisimple types). |
| 6 | Corollary 5.7 gives that contribution as the tensor product of the two tame representations. | correct | [S] Corollary 5.7, hypothesis: both tame. |
| 7 | "For a middle extension, vanishing cycles at 1 are a quotient of the generic inertia representation by the invariant stalk"; eigenvalues −1 only, resp. +1 only; tensor product of equal types has eigenvalue +1 only. | correct | [S] Rojas-León §2 exact sequence (which also covers the punctual quotient ℋ⁰(K)_1, with trivial action). [P] (−1)(−1) = 1 and 1·1 = 1 on semisimplifications. |
| 8 | "The specialization exact sequence in Lemma 5.5 shows that the remaining contribution to generic inertia at 1 has trivial action … This yields unipotent inertia for the nonpunctual part of the middle convolution, which is a subquotient of compactly supported convolution." | correct with repair (Repair 2) | The conclusion is right. The sequence meant is in the *proof* of Lemma 5.5; a shorter route is available and is the one I checked: K ⋆_mid L is a semisimple perverse sheaf (Katz Ch. 3) isomorphic to K ⋆_! L modulo negligible objects (Katz Ch. 2), so it is the representative to which Rojas-León's §2 sequence and Theorem 5.1 apply: C_(1) ≅ K_(1) ⊗ L_(1) has eigenvalue +1 only, ℋ⁻¹(C)_η̄/ℋ⁻¹(C)_1 is a subrepresentation of it, and ℋ⁻¹(C)_1 is the invariants. [S]+[P]. |
| 9 | "Corollaries 5.3 and 5.9 give lissity off 1 and tameness. Applying the same lissity statement to the forget-supports image puts any punctual part at 1." | correct | [S] Corollary 5.3 (hypotheses (1), (2) hold trivially: no positive slopes) gives S(K∗L) = {1}, which includes the support of the punctual part; Corollary 5.9 gives tameness. [S] Katz Lemma 19.5 gives lissity outside {1} for the middle convolution directly, with exactly the hypotheses available here. |
| 10 | Punctual factors (at 1) act as the unit geometrically. | correct | [S] δ₁ is the unit (Katz Ch. 2). |
| 11 | An even number of negative factors has positive middle convolution. | correct | [P] associativity and commutativity in the Tannakian category, steps 5–10. |
| 12 | An odd number of negative factors has no geometric δ₁ summand: a summand would give a nonzero morphism from the dual of one negative factor to the positive product of the others, "excluded by the lisse inertia eigenvalues and the absence of a punctual constituent of the negative factor". | correct | [P] Rigidity: Hom(δ₁, M ⋆ P) ≅ Hom(M^∨, P). Both sides are semisimple objects of 𝒫, a full subcategory of Perv, so a nonzero morphism forces a common irreducible constituent. A constituent of M^∨ is a nonpunctual middle extension of rank ≥ 1 with inertia eigenvalue −1 at 1; a constituent of P is δ₁ or has eigenvalue +1 there. No common constituent. Self-duality is not used, as the draft says. |
| 13 | "Equivalently, the geometric convolution group of any fixed direct sum of negative objects contains the simultaneous scalar −I." | correct; not needed for (A)–(D) | [P] −I acts on a mixed tensor space of total degree d by (−1)^d; odd spaces have no invariants (step 12 applied to the direct sum and its dual), so −I fixes every invariant tensor. A reductive subgroup of GL(V) is the fixer of its tensor invariants [S?] (Katz uses the same principle inside G_arith in the proof of Theorem 6.1, read at source; the GL(V) form is the standard one and was not looked up). "Equivalently" is accurate in both directions. Used by `research/uniform-fixed-depth.md`, not by the statements reviewed here. |

Two consistency checks of steps 5–8 that do not go through Rojas-León's proofs [P]. (a) Dimensions: for a tame semisimple object M of 𝒫 with no singularity on 𝔾_m other than 1, dim M_(1) = drop of the rank at 1 plus the punctual dimension = χ(𝔾_m, M) = d(M). The rule (K∗L)_(1) ≅ K_(1) ⊗ L_(1) therefore gives d(K∗L) = d(K)d(L), which is the multiplicativity of the Tannakian dimension, known independently. (b) Rank one: for N₀ the rule gives, for the m-fold convolution, generic rank m with an (m−1)-dimensional space of invariants at 1 and quotient character χ^m, i.e. a pseudoreflection of determinant χ^m; this is the local monodromy at 1 of the hypergeometric sheaf of type (m,m) that `research/smoothing.md` quotes from Katz's work on hypergeometric sheaves ([S?], not retrieved here).

### 3.2 "Uniform fixed-expression trace estimates"

| # | Step | Status | Basis |
|---|---|---|---|
| 14 | x = −√(q/n)·𝒜(N₀) for N₀ = j_*ℒ_{χ(1−a)}(1/2)[1], "exactly", including the trivial frequency. | correct | [P] t_{N₀} = −s₀/√q with s₀(a) = χ(1−a) on 𝔽_q^×; the two-lift average of the Mellin transform is the Fourier transform of the restriction to Q; at k = 0: m(1) = m(χ) = q^{-1/2}, so x₀ = −1/√n = λ₀/√n. [N-interval] K₀₀ = −1/n and \|λ_k\| ≤ √q at 12 fields. |
| 15 | The lift average is half the Mellin trace of M ⊕ (M ⊗ ℒ_{χ(a)}); twisting by χ(a) preserves both types. | correct | [P]; [S] the twist is a tensor autoequivalence (Katz Ch. 3). |
| 16 | Rank bound r(M⋆N) ≤ r_M d_N + r_N d_M + r_M r_N; dimensions multiply; T keeps the rank and has dimension ≤ rank; bad characters bounded by boundary ranks. | correct | [P] On a generic fibre a ≠ 1 the sheaf ℱ_M(x) ⊗ ℱ_N(a/x) is tame with two interior singular points; −χ_c = r_N·drop₁(M) + r_M·drop₁(N) ≤ r_N d_M + r_M d_N, dim H²_c ≤ r_M r_N, H⁰_c = 0; the generic rank of the middle convolution is at most that of ℋ⁻¹ of the !-convolution. For T the dimension equals the rank (no invariants at 1). [S] at most 2·rk bad characters (Katz Ch. 1). "A Kummer twist … new dimension bounded by the rank" refers to T; for the twist by ℒ_{χ(a)} the dimension is unchanged. |
| 17 | Outside the bad characters of the inputs, the product of Mellin traces is the Mellin trace of the middle convolution. | correct with repair (Repair 1) | [S] Katz Theorem 4.1 (1)⇔(5) and Corollary 4.2, Ch. 5 (Frobenius is a tensor automorphism of ω_ρ), Ch. 7 (trace formula). Hypotheses: ι-pure of weight 0 **and arithmetically semisimple**. |
| 18 | At every character the trace is at most the convolution dimension. | correct | [S] Lemma 2.1 (semisimple object of 𝒫; M ⊗ ℒ_ψ is one) and weights ≤ 0 on H⁰_c; verbatim in Katz Ch. 7. |
| 19 | Odd product of negative traces has normalized mean O(q^{-1/2}): the mean over all characters of the convolution trace is the trace at 1; no δ₁; middle-extension stalks have weight ≤ −1; bad characters contribute O(q⁻¹). | correct | [P] given 12, 17, 18: (q−1)⁻¹Σ_ψ Π m_{M_i}(ψ) = t_C(1) + (q−1)⁻¹Σ_{ψ bad}(Π m_{M_i}(ψ) − m_C(ψ)), \|t_C(1)\| ≤ r(C)/√q, bad term ≤ 2 d(C)·#Bad/(q−1). An arithmetic punctual constituent at the point 1 would be a geometric δ₁, excluded; C is lisse on U so there is nothing punctual elsewhere. [S] the same computation is Katz's proof of his main theorem. [N-exact]/[N-float] §7.2. |
| 20 | The same for lift averages, by expanding into the two twists. | correct | [P] Π_i 𝒜(M_i)(k) = 2^{-d}Σ_S Π_i m_{M_i^{S}}(ψ), each M_i^{S} ∈ {M_i, M_i ⊗ ℒ_χ} negative; n⁻¹Σ_{k∈Q̂} = (q−1)⁻¹Σ_ψ because the expression is invariant under ψ ↦ ψχ. |
| 21 | Even polynomial rule: an even monomial in negative fields is, off O(1) frequencies, a lift average of positive objects; K turns 𝒜(C) into 𝒜(T C); errors O(q^{-1/2}) in normalized ℓ² and pointwise. | correct | [P] 2^{-d}Σ_S m_{C_S}(ψ) = 2^{-d}Σ_S 𝒜(C_S)(k) because C_S ⊗ ℒ_χ = C_{S^c} (the twist is monoidal); F⁻¹𝒜(C) = t_C\|_Q up to the normalization; multiplication by s gives t_{T C}\|_Q on all of Q (step 4), so K𝒜(C) = 𝒜(T C) with no error; the error vector has O(1) entries of size O(1), so normalized ℓ² norm O(n^{-1/2}), and \|Ke\|_j ≤ O(1)·max\|K_{jk}\| ≤ O(√q/n). A constant is 𝒜(δ₁) and T kills it, matching K·1 = 0. |

### 3.3 "Application to the Picard iterates"

| # | Step | Status | Basis |
|---|---|---|---|
| 22 | The exact bulk recurrence V_{t+1} = b_t x + Kφ(V_t), b_t = √(4+a_t²) − √(a_t² + 4τ/n), a_{t+1} = n⁻¹Σ_k x_k φ(V_{t,k}) − b_t/n (with V_{t,0} = √n a_t). | correct | [P] re-derived from K_{jk} = λ_{j−k}/n. [N-interval] the identity holds inside 256-bit enclosures for t ≤ 5 at 12 fields and two weights (§7.1). |
| 23 | For fixed t and accuracy, W_t is within the accuracy, in normalized ℓ², of a bounded combination of negative fields, with a pointwise bound uniform in q. | correct | [P] Induction: Ŵ₀ = 0; given Ŵ_t = Σc_i𝒜(M_i) with \|Ŵ_t\| ≤ B := Σ\|c_i\|d(M_i) everywhere (step 18), take an even polynomial P with sup_{[−B,B]}\|φ − P\| ≤ ε; then ‖Kφ(W_t) − KP(Ŵ_t)‖ ≤ ‖W_t − Ŵ_t‖ + ε since φ is 1-Lipschitz and ‖K‖ ≤ 1; by step 21, KP(Ŵ_t) is a combination of negative fields plus O_{t,ε}(q^{-1/2}); 2x = −2√(q/n)𝒜(N₀) has a bounded coefficient. So limsup_q ‖W_t − Ŵ_t‖_{2,n} ≤ Σ of the chosen ε's. This is how a non-polynomial nonlinearity becomes a finite expression: by uniform polynomial approximation on the bounded range of the *approximant* (not of the iterate), with the error carried in ℓ² by the Lipschitz bound. |
| 24 | n⁻¹Σ x_k φ(W_{t,k}) → 0. | correct | [P] \|n⁻¹Σ xφ(W_t)\| ≤ ‖x‖_{2,n}(‖W_t − Ŵ_t‖ + ε) + \|n⁻¹Σ xP(Ŵ_t)\|; the last term is a finite sum of odd monomials in negative fields (x times an even monomial; x times the constant has mean exactly 0), so it is O_{t,ε}(q^{-1/2}) by step 20. q → ∞, then ε → 0. |
| 25 | For the actual iteration: a_t = o(1) and ‖V_t − W_t‖_{2,n} = o(1) for each fixed t. | correct | [P] V_{t+1} − W_{t+1} = (b_t − 2)x + K(φ(V_t) − φ(W_t)), norm ≤ \|b_t − 2\| + ‖V_t − W_t‖; a_{t+1} = n⁻¹Σ xφ(W_t) + O(‖V_t − W_t‖) − b_t/n. [N-float] ‖V_t − W_t‖_{2,n} is of order n^{-1/2} for t ≤ 8 on the ladders of §7.3. |
| 26 | Quadratic proxy and the differential of the fourth update. | correct | [P] parity count of the words; derivative moved to the other factor by symmetry of K. Side remarks, not used. |
| 27 | Averaged iteration: "the same fixed-depth argument applies". | correct | [P] Z_{t+1} = (Z_t + b_t x + Kφ(Z_t))/2 is a linear combination of the previous field, x and K of an even function of the previous field; steps 23–25 go through verbatim. |

### 3.4 The deterministic part of "The remaining analytic limit" (outside the candidate; checked for completeness)

- Norm identity ‖z^{(t+1)}‖² = ‖z^{(t)}‖² + 2W − ½S_t² − ¼‖r_t‖²: **correct** [P] (from K² = I − J, ‖Φ(z)‖² = ‖z‖² + 4W). [N-float] §7.4.
- ‖z^{(t+1)} − v*‖² ≤ ‖z^{(t)} − v*‖² − ¼‖r_t‖², monotonicity of ‖r_t‖, ‖r_t‖ ≤ 2‖v*‖/√(t+1), ‖z^{(t)}‖ ≤ 2‖v*‖: **correct** [P] (averaged map of a nonexpansive map; parallelogram identity).
- Residual decay ‖r_t‖₂ ≤ 2(1+√2)√W (t+1)^{-1/4} at every field order: **correct** [P] (firm nonexpansiveness, the telescoping in k, the average in s, L = ⌈√N⌉). [N-float] §7.4.
- The two sufficient criteria use Proposition 4.3 and (4.13), (4.15) of Chen et al.: **not checked** (source not retrieved; outside this call).

## 4. Repairs, stated precisely

**Repair 1 (a hypothesis to state; it holds for every object used).** Katz's Theorem 4.1 and Corollary 4.2, on which steps 17–21 rest, require the generating object to be ι-pure of weight zero *and arithmetically semisimple*. The draft says "pure weight-zero" and "geometrically semisimple" only. Add: all objects are arithmetically semisimple objects of 𝒫_arith. This is true for everything the argument forms: N₀ is arithmetically irreducible (rank one); M ↦ M ⊗ ℒ_{χ(a)} preserves arithmetic irreducibility; middle convolution preserves arithmetic semisimplicity (Katz Ch. 4, quoted in §2.2); and T preserves it, because an arithmetically semisimple positive object is a direct sum of arithmetically irreducible constituents, each either punctual at the point 1 (dropped) or j_*ℱ[1] with ℱ arithmetically irreducible lisse on U, and ℱ ⊗ ℒ_{χ(1−a)} is again arithmetically irreducible. (`research/uniform-fixed-depth.md` and `research/parallel-fixed-width-13.md` do state the hypothesis.) [P]+[S].

**Repair 2 (citation precision; conclusion unchanged).** In step 8, replace "The specialization exact sequence in Lemma 5.5" by "the exact sequence of Rojas-León §2 for the semisimple perverse representative K ⋆_mid L (the same sequence appears in the proof of Lemma 5.5)", and add Katz Lemma 19.5 as a direct source for lissity outside {1}. Theorem 5.1 is a statement in the quotient by Kummer objects, so it applies to the middle convolution itself; the phrase "subquotient of compactly supported convolution" is then not needed.

**Repair 3 (class of field orders).** Replace "𝔾_m/𝔽_p" and "through primes p ≡ 1 (mod 4)" by "𝔾_m/𝔽_q" and "through prime powers q ≡ 1 (mod 4)", and O(p^{-1/2}) by O(q^{-1/2}). Justification in §5.

**Repair 4 (the bulk statement, worded as what is proved).** The following is a corollary of steps 23–25 and 27 that the draft does not write out, and it is what `research/signed-drift.md` uses:

> *For fixed τ > 0 and t, and every odd Lipschitz function g: ℝ → ℝ, n⁻¹Σ_k g(V_{t,k}) → 0 and n⁻¹Σ_k g(Z_{t,k}) → 0 as q → ∞ through prime powers q ≡ 1 (mod 4).*

Proof [P]: with Ŵ_t as in step 23 and an odd polynomial P with sup_{[−B,B]}|g − P| ≤ ε, |n⁻¹Σ g(V_t)| ≤ Lip(g)·‖V_t − Ŵ_t‖_{2,n} + ε + |n⁻¹Σ P(Ŵ_t)|, and P(Ŵ_t) is a finite sum of odd monomials in negative fields. (The coordinate k = 0 contributes at most Lip(g)·|a_t|/√n.) No rate.

What is **not** proved by the draft: convergence to 0 of polynomial odd moments n⁻¹Σ_k V_{t,k}^d, d ≥ 3, of the *iterates*. Normalized ℓ² closeness to a bounded approximant does not control a cubic moment, and the draft gives no sup bound on V_t (that is the claim of the separate draft `research/uniform-fixed-depth.md`, not reviewed here). The O(q^{-1/2}) odd-moment statement of the draft is for the approximating fields. The coordination-layer wording "vanishing of fixed-degree odd bulk means" should therefore be read as: (i) odd monomials in negative fields of bounded complexity have mean O(q^{-1/2}); (ii) means of odd Lipschitz functions of the scaled iterates tend to 0.

Minor: the draft says "τ > 0", but nothing in steps 22–27 uses τ > 0 (φ is 1-Lipschitz and even for τ = 0 too); "Kummer object" for ℒ_{χ(1−a)} is a translate of a Kummer sheaf.

## 5. Field orders

**The argument is valid as written, after Repair 3, for every prime power q ≡ 1 (mod 4): primes, squares, and non-square prime powers.** Where each ingredient stands:

| ingredient | what it needs | primality used? |
|---|---|---|
| Katz's category, fibre functors, Theorem 4.1, Corollary 4.2, Lemma 2.1, trace formula | "k a finite field, q its cardinality" | no [S] |
| Rojas-León Theorem 5.1, Corollaries 5.3, 5.7, 5.9 | 𝔾_m over the algebraic closure of a finite field, ℓ ≠ p | no [S] |
| the quadratic character χ, the object ℒ_{χ(1−a)}, eigenvalue −1 at 1 | odd characteristic | no |
| the two-to-one restriction of characters of 𝔽_q^× to Q, Fourier inversion on Q | 𝔽_q^× cyclic of even order | no |
| s even, K real symmetric, K² = I − J | χ(−1) = 1, i.e. q ≡ 1 (mod 4) | no |
| rank, dimension and bad-character bounds | tame Euler characteristic formula; recursions with no field-dependent constant | no; uniform in q *and* in the characteristic |
| weight bounds | Deligne; O(q^{-1/2}) | no |

In fixed characteristic (5^k, 17^k, …) the objects are the base changes of objects over the prime field; nothing changes. For q ≡ 3 (mod 4) the sign array is not even and the smoothing setup itself is different; not considered.

So primality is **not used anywhere**. This is forced by the controls as well: the statement must hold at squares (it does, numerically, §7.3) while the stationary mark does not vanish there, so whatever distinguishes primes cannot be in a fixed-depth argument. The draft's own remark ("applies over quadratic extensions") and `research/square-order-control.md` say the same; the Round 196 reading (§3.4 of `research/native-claude-l2-criterion-necessity-196.md`) is confirmed, now with the hypotheses read at source.

## 6. Downstream uses

### 6.1 Does each use need more than the draft proves?

| use | what it needs | covered by the draft (with repairs)? |
|---|---|---|
| `research/signed-drift.md`, (P): H̄_T = o(1) at fixed τ, T, "using the marked cancellation and the bulk odd Lipschitz logarithm" | z^{(t)}₀ → 0 for t < T, and n⁻¹Σ_{i≠0} arsinh(Z_{t,i}/(2√τ)) → 0 for t < T | **Yes**, the first by (B), the second by the corollary of Repair 4 (arsinh(·/(2√τ)) is odd and Lipschitz). The deduction is not written in either note. No rate, fixed T only. |
| `research/signed-drift.md`, square obstruction: "(A_{t,−σ})₀ … tends to one in the field-first limit by fixed-depth marked cancellation", at squares | z^{(t)}₀ → 0 at squares, fixed t | **Yes** (field-general). |
| `research/averaged-mark-35.md` eq. (7): X_{±,T}(0) → 1 at fixed τ, T, "through eligible primes and square orders" | v^{(t)}₀ → 0 for t ≤ T+1 at fixed τ; μ_t = O_{τ,T}(n^{-1/2}) | **Yes**: the first is (A); the second is deterministic (the energy identity (2) of that note), no arithmetic. |
| `research/averaged-mark-35.md` eq. (8), growing T_n | a Cesàro bound on marks along growing depth | **Not covered and not claimed**: (8) is a hypothesis of that note. |
| `research/critical-shell-44.md`: "depth tending to infinity **after** taking the prime limsup at each fixed depth, since fixed-depth marked cancellation suffices for B_T/T → 0 in that order" | v_j(0) → 0 for j < T, fixed τ, T (0 ≤ 2 − b_j ≤ \|v_j(0)\| + 2√(τ/n)) | **Yes.** |
| `research/critical-shell-44.md`: "In the round-38 marked window, B_T/T = o(1) uniformly over 0 < τ ≤ 1", depth increasing inside the window | the Round 38 window | **No**: needs uniformity in τ and in depth and a rate; see next row. |
| `research/vanishing-floor-38.md` §1 (accepted in Round 38): sup_{0≤τ≤1} max_{t ≤ D(q)+1} \|v_{t,0}\| = O_B(D(q)^{−B}), D(q) ≈ log₂* q | (i) the sign rule and the absence of δ₁ in odd words; (ii) *explicit* growth laws for ranks, dimensions, bad characters and coefficient norms along a word, summable over depth; (iii) polynomial approximation with explicit budgets, uniform in τ ∈ [0,1]; (iv) a rate | **Only (i)** is supplied by this draft, plus the shape of the trace estimate in step 19 (error ≤ r(C)/√q + 2d(C)·#Bad/(q−1)), which is explicit enough to be fed into such bookkeeping. (ii)–(iv) are in `research/parallel-depth-window-30.md` (4)–(9), (15)–(16) and in §1 of the Round 38 note; **I did not review them**. The Round 38 window is therefore conditional on this draft *and* on that unreviewed bookkeeping. Note that the window uses the rank recursion without the r_M r_N term (an extra H²_c vanishing argued in `research/parallel-depth-window-30.md`); the draft's recursion has the term and is the safe one. |
| `research/square-order-control.md`: "conditional on the fixed-depth proof draft, ‖v*‖₂ → ∞ at square orders" | z^{(t)}₀ → 0 at squares at fixed t; the first criterion of the draft | The arithmetic input is **covered**; the criterion also uses Proposition 4.3 of Chen et al. (not checked). |
| `research/uniform-fixed-depth.md` (sup-norm version; −I in the geometric group) | steps 5–13 | The sign rule and step 13 are **covered**; the Banach-algebra argument, the polynomial rank bound and the coset argument of that draft are **not reviewed**. |
| odd-word statements for other word families in later rounds (records 105, 118, 126, 132, 139) | step 12 for the objects of those notes | The rule is **covered**; whether the objects of each note are of negative type in the draft's sense (tame, lisse on 𝔾_m∖{1}, eigenvalue −1 only at 1, no punctual part) is a hypothesis of each use and was **not checked**. |

Summary by kind of extra requirement: uniformity in τ — not provided (fixed τ only; the algebraic part is independent of τ, the approximation step is not); uniformity in depth — not provided, and must not be (§7.4); a rate — not provided for the iterates (only for fixed expressions); the bulk statement — provided for odd Lipschitz statistics only (Repair 4).

### 6.2 Acceptance records carrying the draft

`research/paley-197-parity-records.py` lists every `research/*acceptance*.json` that names `research/iteration-parity.md`: **63 records**, all with the current SHA-256. That is the 62 counted in Round 196 plus `research/round-196-acceptance.json` itself. In 61 the file appears only as a key of `inherited_proof_dependency_sha256`, in one (`research/averaged-complex-35-acceptance.json`) under `inherited_dependencies` with the scope "Inherited fixed-depth marked cancellation, not a new all-depth arithmetic claim", and in Round 196 also in three text fields. No record has it among its own proof files. `research/round-38-acceptance.json` does not name the draft at all; it inherits it through `research/vanishing-floor-38.md` → `research/parallel-depth-window-30.md`.

The hash map is cumulative (it grows from 22 entries in Round 96 to 209 in Round 196), so being listed does not show that a round used the draft. Grouping by a keyword scan of each record's own text (fields other than the hash map; keywords: fixed-depth, parity, marked cancellation, marked window, odd-word, inertia). **I did not read the notes behind these records; the grouping says what the record's text mentions, not what its proofs need.**

| kind of use (as the record's text shows) | records | covered by the draft? |
|---|---|---|
| fixed-depth marked cancellation, named as inherited | averaged-complex-35 | yes (§6.1, eq. (7)) |
| fixed-depth or fixed-complexity parity checked or used as an item | round-129, round-134, round-177, round-179 | the fixed-depth statement is covered; each note's own use not checked |
| odd-word / "no geometric punctual constituent at the identity" / "tame tensor inertia" for further word families | round-105, round-118, round-126, round-132, round-139 | rule covered; hypotheses on the new objects not checked |
| the "marked window" of Rounds 30/38 (growing depth) | round-140, round-141, round-153 | not covered by the draft alone (§6.1) |
| keyword hit that on reading the excerpt is about something else ("exact marked cancellation" of a frozen resolvent, "parity limit" of another note, "even-parity window") | round-102, round-135 | not a use of this draft as far as the record's text shows |
| the records of Rounds 194–196, which discuss the notes that use the draft (signed drift, square-order control; in 195–196 also (P), E9/E13 and the draft's status) | round-194, round-195, round-196 | fixed-depth uses covered (§6.1); window uses not |
| hash carried in the cumulative map, no mention in the record's own text | round-96, round-128, round-130, round-131, round-133, round-151, round-152, round-154 to round-176, round-178, round-180 to round-193 (45 records) | nothing to cover as far as the record shows |

Full per-record key paths and excerpts: `research/paley-197-parity-records.jsonl`.

## 7. Controls

All computations are in `research/paley-197-parity-check.py`, with its own field construction (for k ≥ 2 it finds a monic f over 𝔽_p for which X has order q−1 in 𝔽_p[X]/(f); this makes the ring a field and X primitive). Every sign array passes exact checks: s₀ = 0, other entries ±1, Σs = −1, s even, and at even k the value +1 on the subfield of index 2. At primes the arrays equal `theta.paley_sign` (checked at 13, 29, 101, 1009, 9413).

### 7.1 First updates, interval arithmetic [N-interval]

`research/paley-197-parity-picard.jsonl`: 256-bit Arb enclosures of v^{(t)}₀ and z^{(t)}₀ for t ≤ 5 at q = 13, 29, 53, 101, 229 (primes), 5², 7², 3⁴, 11², 13², 17² (squares), 5³ (non-square prime power), τ = 1/20, and at 13, 101, 7², 11², 5³ for τ = 1/100. In all 17 rows:

- K₀₀ = −1/n and max_{k≠0}|λ_k| ≤ √q hold in the enclosures (equality |λ_k| = √q at the squares, as it must be on the characters trivial on the subfield);
- the closed forms of `research/smoothing.md` for v^{(1)}₀ and v^{(2)}₀ overlap the iterated values;
- the draft's exact bulk recurrence (step 22) holds for t ≤ 5: both sides overlap, with differences below 3·10⁻⁷⁰;
- the first three markers of `smoothing.smoothing` (float64) lie inside the enclosures.

The enclosure radii are below 10⁻⁷⁰. These fields are far too small to show the limit (the marks v^{(t)}₀ range from 0.002 to 0.43 in absolute value); the rows test the identities, not the asymptotics.

### 7.2 The sign rule, tested through its consequence [N-exact], [N-float]

A field in the draft's sense is F(g)·n^{−e/2} for an integer array g on Q; products of fields are cyclic convolutions of the arrays, K multiplies the array by s, and the mean over the n frequencies is g(1)·n^{−e/2}. So every word mean is an exact integer over a power of √n. Negative fields used: x; A = K(x²); B = K(xA); C = K(A²); D = K(x⁴); E = K(BC); G = K(AD). In the draft's terms A, C, D, E, G come from twists of convolutions of higher-rank negative objects, which is where the rule "neg ⋆ neg is positive" has content beyond rank one.

Thirty odd words (xxx, xxA, xAA, AAA, xxB, xAB, ABB, BBB, xxC, xAC, xCC, CCC, xxD, xDD, ADD, xBC, ABC, xxE, xEE, AEG, xGG, EEE, x⁵, x³A², xA⁴, x⁴A, xABCD, x²ABC, A⁵, x⁷) and thirteen even words were evaluated at 61 field orders: exactly for n ≤ 6000 (31 orders), in float64 beyond (the float values agree with the exact ones to 10⁻¹⁴ where both exist).

max over the 30 odd words of |mean|·√q:

| class | orders | range of q | max_w \|mean_w\|·√q, smallest … largest over the class |
|---|---|---|---|
| primes | 18 | 13 … 2 000 029 | 2.7 … 19.4 |
| squares (r prime, both classes mod 4, and 3⁴, 5⁴, 3⁶, 7⁴, 3⁸, 5⁶) | 29 | 25 … 1 985 281 | 6.5 … 38.6 |
| non-square prime powers (5³, 13³, 5⁵, 17³, 29³, 37³, 5⁷, 53³, 13⁵, 73³, 101³, 17⁵, 113³, 5⁹) | 14 | 125 … 1 953 125 | 7.9 … 25.9 |

No trend in q over five decades in any class: the odd means are of order q^{-1/2} with a constant depending on the word, as step 19 says. The test has power: nine of the thirteen even words have means bounded away from 0 at every order with q > 1000 (x²: 1.00; x⁴: 1.50; A²: 0.49–0.52; B²: 0.47–0.55; C²: 0.36–0.47; D²: 2.08–2.31; E²: 0.16–0.31; AD: 0.99–1.07; x²A²: 0.47–0.55; the first, second, third and sixth are the arcsine-law values 1, 3/2, 1/2, 17/8). The other four (xA, xB, AC, x³A) are small, which the rule allows: a positive object may but need not contain δ₁; for xA the mean is −1/√n within 0.5% at every order with q > 1000, i.e. again a stalk trace. If the sign rule failed for some pair of the objects involved, some odd word would acquire a δ₁ summand and its mean would tend to a nonzero constant instead of decaying like q^{-1/2}; none of the 30 does on this range. This is evidence for the rule on these words, not a proof of it. The constants are somewhat larger at squares for some words (up to 39 against 19 at primes), which is the fixed-complexity shadow of §7.4.

Rows: `research/paley-197-parity-words-{primes,squares,others}.jsonl`.

### 7.3 Fixed-depth marks and the bulk model [N-float]

`research/paley-197-parity-ladder-*.jsonl`, τ = 0.05, the same 61 orders: √n·v^{(t)}₀ for t ≤ 8, ‖V_t − W_t‖_{2,n}, √n·n⁻¹Σxφ(W_t), √n times the bulk mean of arsinh(V_{t,k}/(2√τ)), and √n·z^{(T)}₀ at T = 2, 8, 32, 128, 512.

- **Primes** (18 orders, n from 6 to 10⁶): max_{t≤8} √n|v^{(t)}₀| between 0.4 and 2.4 with no trend in n; |√n·z^{(T)}₀| ≤ 1.7 at every T ≤ 512; ‖V_t − W_t‖_{2,n} falls like n^{-1/2} (at t = 2: 0.022 at n = 504, 0.0005 at n = 10⁶), which is the qualitative statement of step 25 with a rate the proof does not give.
- **Squares** (29 orders): max_{t≤8} √n|v^{(t)}₀| between 0.9 and 5.4. For the 11 squares with n ≥ 10⁴, √n·z^{(T)}₀ lies in [−0.2, 0.3], [−0.4, 2.8], [3.1, 7.1], [14.8, 17.5], [59.6, 62.9] at T = 2, 8, 32, 128, 512, in both residue classes of r and at 5⁶: the mark is of order n^{-1/2} at each fixed depth with a constant growing roughly linearly in the depth. At small r and T = 512 the iterate has already converged (41²: 17.6, i.e. z₀ = 0.61).
- **Non-square prime powers** (14 orders): max_{t≤8} √n|v^{(t)}₀| between 0.9 and 4.3 (the largest, 4.3 at 73³, is above the range of the 18 primes and inside that of the squares); |√n·z^{(T)}₀| ≤ 3.1 at every T ≤ 512, with no growth in T beyond T = 32, unlike squares.

These agree with the saved Round 196 rows (`research/paley-196-l2nec-parity-*.jsonl`, τ = 0.05) to 2·10⁻¹³ in √n·z^{(T)}₀ on all 99 shared averaged rows and to 10⁻¹⁴ on all 21 shared Picard rows, at the 19 shared orders (the 14 squares with r from 41 to 1409, 97², 5⁹, 17⁵, 113³, and two primes), from independent code and an independent field construction. So the draft's statement is consistent with the Round 196 numerics in all three classes: order n^{-1/2} at fixed depth, with a constant that is bounded in the depth at primes and non-square prime powers on the range and grows linearly at squares.

### 7.4 "Not too much": depth-uniform cancellation must fail at squares

[N-float] `research/paley-197-parity-deep.jsonl` reproduces the draft's two numbers at τ = 0.05 and depth 1024: marked coordinate 0.63503 with residual 2.05·10⁻⁷ at 97², and 0.00081 with residual 1.1·10⁻¹⁵ at 9413. Along both runs the norm identity of §3.4 holds to 6·10⁻¹⁴ and the residual never exceeds 0.41 times the draft's bound 2(1+√2)√W(t+1)^{-1/4}. At 97² the scaled bulk maximum √n·max_{k≠0}|z_k| is 89, against 6.9 at 9413.

The argument cannot give cancellation uniformly in depth, and no step of it does:

- the only arithmetic estimates are for a *fixed* expression, with constants r(C) (generic rank), d(C) (dimension) and #Bad ≤ 2Σ rank; under one convolution r grows like r_M d_N + r_N d_M + r_M r_N and d multiplies, so for the depth-t approximant the constants grow at least exponentially in the number of factors;
- the polynomial approximating φ is chosen on [−B_t, B_t], where B_t is the pointwise bound of the depth-t approximant, and its degree and coefficients grow with t and with 1/ε;
- the final step is o(1) through a double limit (q → ∞, then ε → 0) at fixed t.

Nothing in steps 5–27 is uniform in t, and the draft says so ("Their pointwise bounds, ranks, and errors can depend on depth"). At squares the linear growth of the constant with depth (§7.3) is what interpolates between "→ 0 at each fixed depth" and the stationary mark 0.635.

## 8. The Round 196 reading, tested

`research/native-claude-l2-criterion-necessity-196.md` §3 and the matching part of `research/native-claude-audit-196.md` were used as input, not as confirmation.

- §3.1 (a), (b), (d): the quotations are exact and the order of limits is as stated. **Confirmed.**
- §3.1 (c), "the bulk part of H is the normalized mean of an odd Lipschitz function of the scaled bulk field" and follows from two statements of the draft: **confirmed, with the deduction now written** (Repair 4). The corrected candidate statement of §3.2 ("together with the companion statement that fixed-degree odd moments of the scaled bulk iterate vanish") **overstates** the draft: polynomial odd moments of the iterates of degree ≥ 3 are not shown (Repair 4). What (P) needs is the Lipschitz version, which holds.
- §3.4, "the proof does not use primality (a reading)": **confirmed as a checked statement** (§5), including non-square prime powers.
- §3.3, "never audited": no acceptance record audits the geometric core; that is confirmed (§6.2). But the archive does contain earlier agent notes that say they checked it against the originals: `research/parallel-fixed-width-13.md` ("local-inertia audit", which restates the rule with arithmetic semisimplicity, the §2 sequence of Rojas-León and Corollaries 5.3, 5.7, 5.9), `research/parallel-complexity-14.md` ("geometric inputs checked against the originals"), `research/parallel-depth-window-30.md` ("The original sources were checked again"). They have no acceptance records and I did not review them; I note that `research/parallel-fixed-width-13.md` already contains Repairs 1 and 2 in substance. "Never audited" is accurate for the record layer, not for the note layer.
- §3.5 measurements: **reproduced** at all shared orders by independent code (§7.3).

## Verdict

**supported**, in the mission's sense: the draft is correct with the stated repairs, in the class of all prime powers q ≡ 1 (mod 4). Scope of this verdict: an agent review; the theorems of Katz and Rojas-León were read at source in the versions the draft links (Katz's preprint PDF; arXiv:1106.1398v1) and their hypotheses checked against each use, but their proofs were not re-derived and the published versions were not compared.

**The exact statement that stands.** Let q run through prime powers with q ≡ 1 (mod 4), n = (q−1)/2, and let K, Φ, x be as in `research/smoothing.md`. Fix τ > 0 and an integer t ≥ 0. Then, as q → ∞:

1. v^{(t)}₀ → 0 for the Picard iterates v^{(0)} = 0, v^{(s+1)} = KΦ(v^{(s)}), and z^{(t)}₀ → 0 for the averaged iterates z^{(s+1)} = (z^{(s)} + KΦ(z^{(s)}))/2 from 0;
2. ‖√n v^{(t)} − W_t‖_{2,n} → 0, where W₀ = 0, W_{s+1} = 2x + Kφ(W_s) (and likewise for the averaged iteration);
3. n⁻¹Σ_k g(√n v^{(t)}_k) → 0 and n⁻¹Σ_k g(√n z^{(t)}_k) → 0 for every odd Lipschitz g;
4. (the arithmetic input) for negative objects M₁, …, M_d in the sense of the draft, arithmetically semisimple, with d odd: |n⁻¹Σ_{k∈Q̂} Π_i 𝒜(M_i)(k)| ≤ max_S ( r(C_S)/√q + 2 d(C_S)·#Bad_S/(q−1) ), where C_S runs over the middle convolutions of the M_i and their twists by ℒ_{χ(a)}, r is the generic rank, d the convolution dimension and #Bad_S ≤ 2Σ_i r(M_i); for a fixed expression the right side is O(q^{-1/2}) with a constant independent of q and of the characteristic.

No rate in 1–3; nothing uniform in t or in τ; depth growing with q is not covered. Not shown: polynomial odd moments of degree ≥ 3 of the iterates.

**Steps by status** (numbers of §3):

- correct as written: 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27; and the three deterministic items of §3.4;
- correct with a stated repair: 1 and 17 (Repair 1: state arithmetic semisimplicity; satisfied by all objects used), 8 (Repair 2: citation and a shorter route); statement-level: Repair 3 (field orders), Repair 4 (bulk statement);
- gap: none;
- wrong: none.

Among these, the steps resting on a source rather than on my own derivation are 5, 6, 7, 9 (Rojas-León) and 1, 10, 17, 18 (Katz); the reductive-group principle in step 13 is [S?] and is not needed for the statement.

**Downstream.** Covered: the parity statement (P) of `research/signed-drift.md` at fixed T (through Repair 4) and its square obstruction; equation (7) of `research/averaged-mark-35.md`; B_T/T → 0 in `research/critical-shell-44.md` in the order "field first, then depth"; the arithmetic input of the conditional statement ‖v*‖₂ → ∞ at squares. Not covered by this draft alone: the quantitative window of `research/vanishing-floor-38.md` (and with it the "in the round-38 marked window" form of B_T/T = o(1), equation (8) of `research/averaged-mark-35.md` as a proved statement, and the three records that refer to the marked window); it needs the growing-depth bookkeeping of `research/parallel-depth-window-30.md` and of Round 38 §1, which this review did not examine. The sup-norm strengthening `research/uniform-fixed-depth.md` is a separate draft and is not reviewed.

**For the record layer** (a proposal to the coordinator, not an edit): `cand:fixed-depth-marked-cancellation` can be recorded as an agent-reviewed proof for prime powers q ≡ 1 (mod 4) with the statement 1–3 above (items 1 and 3 are what the depth-T criteria use), with "odd bulk means" replaced by "means of odd Lipschitz functions of the scaled iterates", and with the Round 38 window kept as a separate, still unreviewed dependency.

## Replay

From the repository root (about 7 minutes in total on this machine; the interval and word runs take seconds, the three ladders 100 s, 85 s and 220 s):

```sh
sh research/paley-197-parity-run.sh
```

or step by step:

```sh
.venv/bin/python -B research/paley-197-parity-records.py > research/paley-197-parity-records.jsonl
.venv/bin/python -B research/paley-197-parity-check.py picard 13 29 53 101 229 5^2 7^2 3^4 11^2 13^2 17^2 5^3 --tau 1/20 > research/paley-197-parity-picard.jsonl
.venv/bin/python -B research/paley-197-parity-check.py picard 13 101 7^2 11^2 5^3 --tau 1/100 >> research/paley-197-parity-picard.jsonl
.venv/bin/python -B research/paley-197-parity-check.py words 13 29 53 101 229 509 1009 2017 4001 8009 16001 32009 64013 128021 256021 512009 1000033 2000029 > research/paley-197-parity-words-primes.jsonl
.venv/bin/python -B research/paley-197-parity-check.py deep 9413 97^2 --tau 0.05 --depth 1024 > research/paley-197-parity-deep.jsonl
```

(the square and prime-power lists for `words` and `ladder` are in `research/paley-197-parity-run.sh`). The `words` rows with n ≤ 6000 are exact and must reproduce byte for byte apart from the `seconds` field; the others are float64. Files written by this call: this review, `research/paley-197-parity-check.py`, `research/paley-197-parity-records.py`, `research/paley-197-parity-run.sh`, and `research/paley-197-parity-{records,picard,words-primes,words-squares,words-others,ladder-primes,ladder-squares,ladder-others,deep}.jsonl`.

## Not checked

- The **proofs** of the cited theorems (Rojas-León Theorem 5.1 and Corollaries 5.3, 5.7, 5.9; Katz Theorem 4.1, Corollary 4.2, Lemma 2.1, Lemma 19.5, and the Gabber–Loeser and Deligne results they rest on). Their statements and hypotheses were read; I rely on them.
- The **published versions** (Math. Z. 274 (2013); Annals of Mathematics Studies 180): not retrieved, numbering not compared with the arXiv v1 / preprint numbering used by the draft and by this review.
- The reductive-group fixer principle in the form used in step 13 (not needed for the statement).
- Chen–Hu–Hu–Wang–Yang, Proposition 4.3 and equations (4.13), (4.15), hence the two sufficient criteria of "The remaining analytic limit" beyond their deterministic identities.
- `research/uniform-fixed-depth.md`, `research/parallel-depth-window-30.md`, `research/vanishing-floor-38.md` beyond what §6.1 quotes, `research/parallel-fixed-width-13.md`, `research/parallel-complexity-14.md`, `research/large-smoothing.md`, `research/marked-response.md`, `research/stationary-tails.md`: read only as far as needed to see how they use the draft; none is reviewed.
- The notes behind the 63 records: the grouping of §6.2 is by keyword scan of the records' own text.
- Any rate for the marks: the n^{-1/2} behaviour is numerical evidence only, on n ≤ 10⁶ and depth ≤ 512.
- Word tests: 30 odd words of nesting depth ≤ 3, not an exhaustive family; exact for n ≤ 6000, float64 above.
- q ≡ 3 (mod 4), characteristic 2, and weights τ varying with q.
