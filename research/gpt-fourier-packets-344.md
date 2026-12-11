# R344: signed multiplicative Fourier packets on D through the ratio-deficit bound

Worker: GPT Astra (gpt-6.2-astra) through one OpenAI API call with web search and no repository access; prompt SHA-256 and inlined files in coordination/round-344-inflight.json; raw output coordination/drafts/round-344-gpt-fourier-packets-raw-output.md, reproduced below unchanged. Unaudited worker report.

## 1. Result

[P] **Outcome (B): a barrier for the one-sided ratio-deficit method, not a refutation of the packet inequality on \(D\).** The packets have \(\lfloor(\sqrt p+1)/4\rfloor\) cosine modes of equal amplitude and arbitrary phases. The target is a \(1/100\) upper-edge gap.  
[P] There is a mask \(X\subset Q\) of **exactly** \(|D|\) points for which *every* set of \(v\) points of \(Q\) has at least \(v(v-2)/2\) distinct ordered ratios outside \(X\), counted with multiplicity. Yet on \(X\) these packets have Rayleigh quotients tending to one. They can be chosen signed, with negligible mass on every \(1.03\sqrt p\) coordinates.  
[P] The distinction from R343 is that \(X_4\) **fails** the ratio test; the new mask **passes** it with room to spare. The barrier does not preserve the exact Fourier identity for \(1_D\), or the lower bound on the number of ratios *inside* \(D\).

## 2. Family, inequality, comparison, and mechanism

**(a) [P, definition]** Put \(r=\sqrt p,\ k=\lfloor(r+1)/4\rfloor\). On a mask \(Y\) use
\[
 f_Y(x)=1_Y(x)\sum_{j=1}^k\Re\bigl(b_j\psi_j(x)\bigr),\qquad |b_j|=1,
\]
where the \(\psi_j\) are multiplicative characters of the full field, nonreal on \(Q\), and their restrictions to \(Q\) are distinct up to conjugation. Retain the packets taking both signs on \(Y\). Full-field characters make the interval comparison unambiguous; extend them by zero at zero.

**(b) [N, target; not proved]** For all sufficiently large eligible primes, every such \(f_D\) should satisfy \(\langle f_D,Mf_D\rangle\le0.99\|f_D\|^2\). The negative stop rule is to realize the *same* family with quotient \(1-o(1)\) on a mask of size \(|D|\) passing the stated \(0.06\) ratio test for every \(A\subset Q\) of size at least \(\lfloor0.99r\rfloor\). Require vanishing mass fraction on every \(1.03r\) coordinates of the witness.

**(c) [C]** Contraction gives one; R325 A charges the mean, B transfers to the centered edge, C has no unconditional centered-edge input, and D gives strictness at a prime, not this rate. R341 controls indicators at fixed \(K r\), B2 controls arbitrary amplitudes up to \(1.03r\), and Corollary F treats flat signs at fixed \(K r\), not these packets. The single-character test controls diagonal terms, not their sum with the cross terms. `research/fourier.md`, "Fourier formulas", gives the stronger identity \(2\,1_D=1+w-\delta_1\) on \(Q\), \(w(u)=\chi(1-u)\); it does not assert the target for a superposition. None of these upper bounds constructs the required near-one witness. [P] Below, the family fails the target at squares and on \(X_4\). On intervals the same-family inequality remains unproved here: the R343 interval witness is an **additive** packet, not this one.

**(d) [P]** The attempted bridge samples the positive and negative levels using nonnegative weights. It retains the mass of ordered ratios outside the mask for a level paired with itself. The signed form instead subtracts a positive-level/negative-level pairing and weights each ratio by \(w\). The counterexample below keeps the ratio lower bound even after positive weighting, while the signed convolution is near maximal. It locates precisely which information cannot be discarded.

## 3. Literature check

[C] D. Kunisky, *Spectral pseudorandomness and the road to improved clique number bounds for Paley graphs*, arXiv:2303.16475, Conjecture 1.9, concerns primes \(p\equiv1\bmod4\), fixed degree \(a\), and the minimum adjacency eigenvalue of the graph of extensions of an independent \(a\)-set. It conjectures that the minimum and maximum over the anchor sets of the eigenvalue scaled by \(2^{a+1}/\sqrt p\) both tend to \(-2\sqrt{2^a-1}\). Theorem 1.18 proves the edge at \(a=1\). At \(a=2\), the nonsquare dilation and rank-one comparison are `research/claude-a2-spectral-edge-325.md`, (0.2) and Corollary B2. A newer public proof report on bounded-anchor necklace sums expressly distinguishes its outlier-*count* claim from excluding the last outlier; I do not use its claims. I found no unconditional two-anchor edge gap in the sources checked. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

[C] The distribution input used below is N. M. Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, Ch. 9, Theorems 9.5-9.6, in the specialization checked in `research/gpt-independent-audit-scale-barrier-343.md`, Section 3. For distinct multiplicative shifts, a fixed nontrivial additive character of the field, variable multiplicative character omitting the inverse shifts, and field size tending to infinity, the shifted normalized Gauss sums are jointly Haar distributed. For the prime-field application, Kunisky, Theorem 3.9, gives a bound \((\sum |m_i|)\sqrt p+2s\) on the unnormalized sum of a torus monomial for \(s\) distinct shifts and a **nonzero** integer exponent vector. Only four shifts and fixed monomials are needed, not equidistribution in growing dimension. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

## 4. Statements and proofs

### 4.1 A mask passing the ratio test, including its weighted version

[P] Let \(H=X_4\), let \(a\in Q\setminus H\), and set \(C=aH\). Take \(X=C\setminus\{z\}\) for any \(z\in C\). Then \(|X|=(p-5)/4\) and \(1\notin X\). For any nonnegative weight \(h\) on \(Q\), let \(s=\sum h\). One has
\[
 \sum_{\substack{x\ne y\\ y/x\notin X}}h(x)h(y)
 \ \ge\ \frac{s^2}{2}-\sum_x h(x)^2.                                      \tag{1}
\]
In particular for \(h=1_A\) this gives \(v(v-2)/2\), stronger than \(0.06v(v-1)\) already at \(v\ge3\).

[P] **Proof.** If both endpoints lie in \(H\), or both in \(C\), their ratio belongs to \(H\) and hence is outside \(X\). Write \(s_0,s_1\) for the two weight totals. The mass of these pairs, after deleting the diagonal, is \(s_0^2+s_1^2-\sum h^2\), and \(s_0^2+s_1^2\ge s^2/2\). Deleting \(z\) can only help. This proof is field-general: it uses just an index-two subgroup. What fails on squares is the transfer of the R342 prime theorem to the **actual** \(D\): all distinct ratios from \(\mathbb F_r^\times\) belong to \(D\). Likewise the actual \(H\) fails that test at primes by taking \(A\subset H\). Thus testing \(H\) and testing its coset are genuinely different experiments.

### 4.2 Many good quartic modes suffice, without simultaneous control of a growing list of angles

[P, using Katz as cited] For every fixed \(\epsilon>0\), all sufficiently large eligible primes have at least \(c_\epsilon |H|\) nonreal characters of \(H\), counted up to conjugation, whose \(T_H\)-eigenvalues exceed \(1-\epsilon\), where \(c_\epsilon>0\).

[P] **Proof.** On \(H\), the matrix kernel is \(w(y/x)/r\), so the characters diagonalize it. For a full-field character \(\psi\) extending a mode on \(H\), and a quartic character \(\rho\), its eigenvalue is
\[
 \frac12\Re\left(
   \frac{\gamma(\psi)}{\gamma(\chi\psi)}
   +\frac{\gamma(\rho\psi)}{\gamma(\rho\chi\psi)}
 \right),\qquad \gamma=G/\sqrt p ,
\]
away from the four characters \(1,\rho,\chi,\rho\chi\). Indeed, expanding \(1_H\) in the four quartic powers gives four Jacobi sums; the Gauss quotient formula pairs them into two conjugate pairs. This normalization and exceptions are worked out in `research/gpt-independent-audit-scale-barrier-343.md`, Sections 2-3, and `research/fourier.md`, "Joint distribution on the even modes". The two circle ratios are jointly Haar in the limit: the pullback of the monomial with exponents \((u,v)\) has exponents \((u,-u,v,-v)\), nonzero unless \((u,v)=(0,0)\). A product of fixed open arcs about \(1\), small enough that both real parts exceed \(1-\epsilon\), has positive limiting mass. Restriction to \(H\) has fibers of size four; pairing conjugates loses at most another factor two, and discarding the real characters costs at most two modes on \(H\). This proves the assertion. No per-sum repulsion is assumed. ([arxiv.org](https://arxiv.org/pdf/2303.16475))

[P] Since \(k=o(|H|)\), choose \(k\) such characters inequivalent up to conjugacy. Equivalently, one may take the best \(k\) nonreal conjugate pairs: their *least* eigenvalue tends to one, by the preceding fixed-\(\epsilon\) assertion for each \(\epsilon\). Their extensions are admissible in our packet definition. Every choice of phases on \(H\) now has quotient \(1-o(1)\), by orthogonality. The same holds on \(C\): dilation by \(a\) preserves \(T\), since \(a\) is square, and merely changes the character phases. This spectral construction does not exploit primality against squares; it is the coset mask that tests the proposed prime-specific bridge. In particular the argument already disproves the same-family constant gap on the original quartic control, without requiring infinitely many primes \(d^4+1\).

### 4.3 Spread, deletion, and a check on the genuine family

[P] Write \(m=|C|\). On \(C\), each phase choice for the selected modes has mean zero and squared norm \(mk/2\), by character orthogonality, including orthogonality to the conjugate modes. Choose phases independently uniform on the unit circle. At each fixed \(x\),
\[
 \mathbb E f_C(x)^4
 =3k/8+6\binom{k}{2}/4\ \le\ 3k^2/4 .
\]
Indeed the individual cosines are independent, centered, with second and fourth moments \(1/2\) and \(3/8\). Some choice therefore has \(\sum_C f_C^4\le 3mk^2/4\). For this choice and every \(B\) of size \(b\),
\[
             \frac{\|1_B f_C\|^2}{\|f_C\|^2}\le\sqrt{3b/m}.                \tag{2}
\]
This is Cauchy-Schwarz on \(B\), simultaneously for all \(B\). In particular deletion of \(z\) costs \(o(1)\) of the norm squared. The normalized vectors before and after deletion differ by \(o(1)\) in norm, so their quotients differ by \(o(1)\) by contraction. Equation (2) still gives \(o(1)\) mass fraction on every \(1.03r\) coordinates after deletion. Both signs remain: a nonzero mean-zero vector that becomes one-signed after deleting \(z\) must have \(|f_C(z)|\ge\|f_C1_X\|_2\), impossible by (2). These arguments are unchanged over squares. This proves the negative stop rule.

[P] There are genuinely spread signed packets on **\(D\)** too; the barrier is not about a class that becomes sparse or empty on the set of interest. To check this, take any \(k\) admissible modes and independent random phases. With \(d=|D|\), \(Z=\sum_D f_D^2\), we have \(\mathbb EZ=dk/2\) and \(\mathbb EZ^2\le d\,\mathbb E\sum_D f_D^4\le 3d^2k^2/4\). By Cauchy-Schwarz applied to \(Z1_{\{Z\ge dk/4\}}\), the latter event has probability at least \(1/12\). By Markov's inequality \(\sum_D f_D^4>12dk^2\) has probability at most \(1/16\). Choose phases attaining the two good events. Then (2) holds with a larger absolute constant in place of \(\sqrt3\). Moreover
\[
 \sum_D |f_D|\ \ge\ \frac{Z^{3/2}}{(\sum_D f_D^4)^{1/2}}\ \gg\ d\sqrt k,\qquad
 \left|\sum_D f_D\right|\le k(r+1)/2 .
\]
The first inequality is interpolation; the second uses \(2\widehat{1_D}(\eta)=\widehat w(\eta)-1\) and \(|\widehat w(\eta)|\le r\) for nontrivial \(\eta\) on \(Q\). Since \(kr=o(d\sqrt k)\), the packet takes both signs, and even its normalized mean charge in R325 A tends to zero. This check uses a field-general fact about \(D\); it gives no edge estimate. It also explains why a bound for individual restricted characters or a perturbation of a \(1.03r\)-supported vector is not the requested bound.

### 4.4 The same-family square test

[P] Take \(q=r^2\) with \(r\) prime, \(r\equiv1\bmod4\), and \(B=\mathbb F_r^\times\). The annihilator of \(B\) in \(\widehat Q\) has odd size \(h=(r+1)/2\), so its nontrivial members form exactly \(k=(r-1)/4\) nonreal conjugate pairs. Taking one extension per pair and all phases one gives the exact packet
\[
                         f_D=\tfrac12\,1_D(h1_B-1).
\]
This follows from the character sum of the annihilator, including the trivial term before subtracting one. It takes both signs for large \(r\). The leading term \((h/2)1_{D\cap B}\) has norm of order \(r^{3/2}\), since \(D\cap B=B\setminus\{1\}\), while the subtracted term has norm \(O(r)\). The leading term has quotient \((r-3)/r\), since all distinct differences in its support are squares. Contraction then gives \(\mathrm{RQ}(f_D)\to1\). Thus the **specified packet inequality itself** fails at squares, not just an unrestricted version of it. Unlike the prime coset witnesses, these square packets are concentrated in norm; no claim of square failure subject to (2) is needed.

### 4.5 Exact point of failure of the sampling argument

[P] On the actual \(D\), put \(K(x,y)=1_{\{x\ne y,\ y/x\notin D\}}\) for \(x,y\in Q\), and denote its bilinear pairing by \(K[g,h]\). For \(f=f_+-f_-\) with nonnegative parts, the exact equation is
\[
 r\langle f,Tf\rangle
 =\left(\sum f\right)^2-\|f\|^2
 -2K[f_+,f_+]-2K[f_-,f_-]+4K[f_+,f_-].                                  \tag{3}
\]
Indeed \(w(y/x)=1-2K(x,y)\) off the diagonal and is zero on it. In particular the mixed term has the **positive** sign in the upper-edge problem. Sampling a single level against itself supplies a *lower* bound on its missing-pair mass. Applying the same test to a union also gives a **lower**, not an upper, constraint on the sum including the mixed term. Even after normalizing the weights, replacing that information by an upper bound on \(4K[f_+,f_-]\) is not valid. Equation (3) is field-general for the actual \(D\); the subfield example fails the ratio input, not the identity.

[P] There are two distinct possible uses of (3). A method that keeps the **exact** equality between its kernel \(1-2K\) off the diagonal and the ambient Paley signs is *not* refuted here. A method that keeps the genuine convolution by \(w\), but uses only a one-sided self-pair deficit as its hypothesis on the **support mask**, is refuted: (1) and (2) hold together while \(\mathrm{RQ}(f_X)\to1\). In fact for levels of the coset witness **every** ratio of two support points is outside \(X\), independently of their signs. Thus the failure persists even when a self-pair deficit holds with probability one on the sampled levels. It is the identification of those missing ratios with *negative kernel entries* that is lost. This is why the barrier is stronger than a complaint about an uncontrolled error term, but weaker than a barrier for using the full identity in `fourier.md`.

## 5. Inputs, limitations, and finite diagnostic

- [C] The indicator premise on genuine \(D\) is `research/gpt-weighted-redei-342.md`, Section 4.1, (1), with \(t=\lfloor0.99r\rfloor\), sufficiently large primes, and the change of variables in `research/gpt-independent-audit-scale-barrier-343.md`, Section 8. The source proves **both** signs have positive density. The coset mask satisfies the outside assertion chosen for this mission; it does not satisfy both assertions, since \(A\subset H\) gives no ratio in \(X\). These project inputs have agent audits, not human certification.
- [C] The comparisons in Section 2 use `research/claude-a2-spectral-edge-325.md`, Sections 2-5; `research/claude-independent-audit-weighted-redei-342.md`, Sections 2.4 and 3; and `research/gpt-independent-audit-scale-barrier-343.md`, Sections 1, 4 and 5. As the last audit notes, the linear algebra of R325 C is unconditional, the row estimates use (E1), (E2), and only the stated conjectural edge consequence requires Kunisky's conjecture. The outside-ratio premise is not a substitute for those row estimates.
- [P] **Fourier limitation.** The nontrivial character of \(Q/H\) has Fourier coefficient of \(1_X\) of magnitude \(|X|\). The bound \((r+1)/2\) for \(1_D\) excludes this model immediately. Nor do I prove a cofinal countermodel satisfying all of R325 C's numerical premises. The theorem is about the one-sided ratio hypothesis on masks, not the totality of recorded information about \(D\).
- [P] **Rate limitation.** The limit argument first fixes \(\epsilon\) and then uses \(k=o(|H|)\). It rules out any fixed positive gap for the method class, not a loss \(\omega(p^{-1/2})\). The square example and the coset example need not have the same rate.
- [N, proposed check; not run] At \(p=4001\), take a primitive root \(g\), \(H=\langle g^4\rangle\), \(C=g^2H\), \(z=g^2\). Here \(k=16\), \(|H|=1000\), and \(|X|=999\). Fourier transform the real row \((\chi(1-g^{4j}))_{0\le j<1000}/\sqrt{4001}\), select the best 16 nonreal conjugate pairs, and synthesize the packet on \(C\) by dilation. Before deletion its quotient must be the arithmetic mean of those 16 eigenvalues **for every phase choice**. After deletion compare its quotient, largest-65-coordinate mass fraction, and the three terms \(K[f_i,f_j]\) using the mask \(X\), then repeat on \(D\) with the same extensions. The missing-ratio count on the coset support is maximal, but (3) with mask \(X\) is not the Paley quadratic form. This is a finite check of the distinction, not a proposed test of an asymptotic limit.

## Verdict

[P] **Stop the one-sided ratio-deficit method as a stand-alone bridge.** A square dilation preserves the entire quartic spectrum but changes its mask from one that fails the ratio test to one that passes it. A growing equal-amplitude superposition, not just a single eigencharacter, witnesses the failure, even after deleting a point to match \(|D|\) exactly. The live gap is to control the mixed term in (3) while retaining the exact identification of the ratio mask with the signs of the convolution kernel. This round supplies no such estimate and no proof of a loss on genuine prime \(D\). I would not continue the \(U(c)\) campaign on the one-sided statistic alone.

Sources
-  (https://arxiv.org/pdf/2303.16475)
