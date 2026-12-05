# Review of the first-step displacement weights

## Initial outline recorded before opening either draft

I take the counting norm on the cyclic physical group of order \(n=(q-1)/2\), and write \(k=Ke_0\). Since \(x_0=0\) and the first marked activation is \(2e_0\), the first displacement column is exactly \(x_1=k\). Its even powers have nonzero mass on either side. Normalize \(k^{2r}\) by its sum. With unnormalized Fourier multipliers the candidate ratio should equal the \(2r\)-fold cyclic convolution of the original sign symbol at a frequency divided by the same convolution at zero. For \(r=1\) I would lift the correlation over the square subgroup using its quadratic indicator. For \(r=2\) I would convolve that correlation with itself, isolate the identity fiber, and compare a Legendre family with a multiplicatively translated copy. A puncture seen by only one copy should obstruct a geometric isomorphism even after a quadratic twist. This requires irreducibility as well as singularity information. The denominator can be bounded below by Cauchy–Schwarz and the known squared column norm.

For the orbit comparison, subtract the uniform displacement operator. It kills constants, and Parseval bounds its quadratic form in either direction by the largest nonconstant multiplier times the centered counting energy. The R298 midpoint identity bounds energy by \(2t\), so summation through \(b=4\lceil n^{1/3}\rceil\) costs at most order \(b^2/\sqrt q=O(\sqrt b)\). Geometric averaging should give the corresponding first moment of time, with an index shift if activation at time \(t\) is exchanged for the next state. I will check whether the stronger error depends on the actual energy and whether it can be absorbed in either direction. Small signed numerical discrepancies require outward enclosure. A small multiplier alone supplies no upper estimate on the resulting signed weighted orbit sum.

## The arithmetic estimate

Use \(H=(\mathbb F_q^\times)^2\), \(G=\widehat H\), \(q=p^h\equiv1\pmod4\), \(p\) odd, \(h\ge1\), \(n=|H|=(q-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(b=4T\), and \(\epsilon\in\{+1,-1\}\). Let \(\chi\) be the quadratic character of the field. Write \(s(u)=\chi(1-u)\), with \(\chi(0)=0\). For \(u\in H\), \(s(u^{-1})=s(u)\) since \(\chi(-1)=\chi(u)=1\). Fix the Fourier convention
\[
 k(d)=\frac{\epsilon}{n}\sum_{u\in H}s(u)d(u),\qquad
 m_j(a)=\sum_{d\in G}\nu_j(d)\overline{d(a)},\qquad
 \nu_j(d)=k(d)^j/\sum_e k(e)^j .
\]
The physical kernel is real and even. Character orthogonality gives \(\sum_d k(d)^j\overline{d(a)}=\epsilon^j n^{1-j}s^{*j}(a)\) for **unnormalized** multiplicative convolution on \(H\). The probability multipliers for \(j=2,4\) are therefore exactly \(s^{*j}(a)/s^{*j}(1)\), with \(m_j(1)=1\). Both probabilities are side independent.

Set \(c=s*s\). Inversion symmetry gives \(c(1)=\sum_H s^2=n-1\). For \(a\in H\setminus\{1\}\), the summand on squares is \(\chi((u-1)(u-a))\). Extending from squares by \((1+\chi(u))/2\) **on nonzero elements**, the untwisted quadratic sum on the full field equals \(-1\). Indeed \((u-1)/(u-a)\) maps \(\mathbb F_q\setminus\{a\}\) bijectively to \(\mathbb F_q\setminus\{1\}\). Removing \(u=0\) subtracts another \(\chi(a)=1\). The weighted sum has zero term at zero. Hence
\[
 c(a)=-1+\tfrac12\tau(a),\qquad
 \tau(t)=\sum_{u\in\mathbb F_q}\chi(u(u-1)(u-t)).
\]
For smooth \(t\), the Legendre elliptic curve has trace \(-\tau(t)\), giving \(|\tau(t)|\le2\sqrt q\). Thus \(\eta_2:=\max_{a\ne1}|m_2(a)|\le(1+\sqrt q)/(n-1)\). At the identity, \((c*c)(1)=\sum_{u\in H}c(u)^2\ge(n-1)^2\) by the same inversion symmetry.

For \(a\ne1\) in \(H\), put \(S=H\setminus\{1,a\}\) and \(U=\mathbb P^1\setminus\{0,1,a,\infty\}\). Expanding gives the full numerator
\[
 (c*c)(a)=2(n-1)c(a)+|S|-\tfrac12\sum_{t\in S}(\tau(t)+\tau(a/t))
             +\tfrac18\sum_{e=0}^1\sum_{t\in U(\mathbb F_q)}
                  \chi(t)^e\tau(t)\tau(a/t).
\]
The first term counts the two distinct singular arguments with their actual convolution values. Its modulus is at most \(2(n-1)(1+\sqrt q)\). The next two terms cost at most \((n-2)(1+2\sqrt q)\) together. No trace at a puncture is used in the completed sums.

### Why the two completed sums cancel

The input recorded in R212 is the ordinary Legendre \(R^1\) sheaf \(L\) on the thrice-punctured line, of rank two and pure of weight one, with geometric monodromy \(\mathrm{SL}_2\) over characteristic-zero coefficients (one may take \(\overline{\mathbb Q}_2\)). Katz gives a single nontrivial unipotent block at each of 0 and 1, and a quadratic character times a single unipotent block at infinity. All three actions are tame in odd characteristic. This infinity character and the optional quadratic Kummer twist in the completion have different roles. Deligne's compact-support weight theorem gives weights at most \(w+i\) on \(H_c^i\) for a sheaf of weights at most \(w\). These are the external inputs as cited in the isolated R212 review. [R212 audit, ordinary family and weights](gpt-isolated-audit-212.md) · [Katz, chapter 15, p. 73](https://web.math.princeton.edu/~nmk/mellin331.pdf#page=73) · [Deligne, Weil II, Corollary 3.3.4](https://publications.ias.edu/sites/default/files/Number40.pdf#page=70)

For \(f_a(t)=a/t\), put \(B=f_a^*L\otimes\mathcal K_{\chi}^{e}\) on \(U\), \(e=0,1\). The map \(f_a\) exchanges 0 and infinity and takes \(a\) to 1. Its pulled-back singularities are \(0,a,\infty\). The Kummer character is tame at 0 and infinity and unramified at all other points of \(\mathbb G_m\), including 1. The two Legendre factors are geometrically irreducible after restriction to \(U\) because removing a further smooth point induces a surjection on geometric fundamental groups (a connected finite étale cover of the larger smooth curve stays connected on that dense open). Pullback by this fractional linear isomorphism, passage to the dual and tensoring by a rank-one character preserve irreducibility. Over the geometric field, inertia at 1 acts nontrivially on \(L|_U\) and trivially on \(B^\vee\), since \(f_a(1)=a\) is smooth for \(L\). Thus \(L|_U\) and \(B^\vee\) are nonisomorphic irreducibles. In particular
\[
 \operatorname{Hom}_{\pi_1^{\rm geom}(U)}(L,B^\vee)
   =\operatorname{Hom}_{\pi_1^{\rm geom}(U)}(L\otimes B,\mathbf 1)=0.
\]
This is the new exclusion of a trivial **quotient**. The individual unipotent block itself has a fixed line. Its presence alone would not establish the Hom vanishing without the global irreducibility argument.

The tensor \(L\otimes B\) is lisse of rank four and pure of weight two on \(U\), with zero Swan conductor at all four punctures. \(H_c^0=0\) on this connected nonproper smooth curve and \(H_c^2=0\) by the preceding coinvariant calculation and duality (up to the usual Tate twist). The compact-support Euler characteristic is \(4(2-4)=-8\), giving **dimension eight** in degree one for each twist. The trace formula, the two minus signs in the elliptic traces, and the weight-three upper bound now give
\[
 \left|\sum_{t\in U(\mathbb F_q)}\chi(t)^e\tau(t)\tau(a/t)\right|\le8q^{3/2}.
\]
The four points stay distinct even for \(a=-1\) when permitted. Base change to \(\mathbb F_{p^h}\) leaves the geometric argument intact, including at \(p=3\). The bound uses Frobenius over \(q\), with an absolute coefficient independent of \(p,h,a\). The prime Type II estimate and the R212 symmetric-power sum supply no product correlation here.

It follows that \(\eta_4:=\max_{a\ne1}|m_4(a)|\) is at most
\[
 \frac{2(n-1)(1+\sqrt q)+(n-2)(1+2\sqrt q)+2q^{3/2}}{(n-1)^2}.
\]
In particular both \(\eta_j\ll q^{-1/2}\) uniformly, including the smallest case \(q=5\). This is a bound on the completed arithmetic multipliers. It imposes no sign on their pairing with an orbit.

## The actual orbit and the signed quantity

The physical vectors use the real counting inner product and the unitary DFT. Write \(j=\mathbf1/\sqrt n\), \(P=I-jj^*\). The symbol of \(K\) is \(\epsilon s\), with its single zero at 1. Thus \(K=K^*\), \(K^2=P\), and \(K\) commutes with translations and inversion. At the single marked site \(\phi_t(0)=\sqrt{x_t(0)^2+4}\). At every other site \(\phi_t(i)=|x_t(i)|\). Start at zero, set \(x_{t+1}=(x_t+K\phi_t)/2\), \(v_t=x_{t+1}-x_t\), \(E_t=\|x_t\|^2\), \(V_b=\sum_{t<b}\|v_t\|^2\), and \(2\mu_t=\langle j,\phi_t\rangle\). All states and velocities are centered and inversion-even. Negating \(K\) negates every state and velocity, preserves every activation and interchanges \(A_t^+\) and \(A_t^-\).

Since \(\|\phi_t\|^2=E_t+4\), the midpoint identity gives
\[
 E_{t+1}-E_t+\|v_t\|^2=2(1-\mu_t^2),\qquad
 F:=b-\sum_{t<b}\mu_t^2=(E_b+V_b)/2 .
\]
In particular \(E_u\le2u\). For two states the activation is 1-Lipschitz, and applying \(K\) drops the square of the constant coefficient of their activation difference. Applying the midpoint identity to the difference of updates and telescoping two trajectories separated by \(\ell\) gives
\[
 \sum_{t<b-\ell}\bigl(\|v_{t+\ell}-v_t\|^2
             +2(\mu_{t+\ell}-\mu_t)^2\bigr)\le E_\ell\le2\ell .
\]
Also \(\|x_{t+\ell}-x_t\|^2\le E_\ell\) by nonexpansiveness, and \(\|v_t\|\le\|v_0\|\le1\). For full consecutive blocks of length \(m=\lceil\sqrt b\rceil\), each block contributes at most 2 from its mean velocity, by the segment bound. The sum of within-block variances is at most \(m^{-1}\sum_{\ell<m}2\ell=m-1\) by the pairwise variance identity. The remaining velocities cost at most \(m-1\). Thus \(V_b\le2b/m+2(m-1)\le4\sqrt b\). At \(b=4T\) this recovers \(E_b=O(\sqrt T)\iff F=O(\sqrt T)\). For the same partition including its short remainder,
\[
 b-\sum_B |B|\bar\mu_B^2
   = F + \sum_B\sum_{t\in B}(\mu_t-\bar\mu_B)^2.
\]
The last sum costs at most \((m-1)/2\) on the full blocks collectively and \((r-1)/2\) on a nonempty length-\(r\) remainder by the scalar lag budget. This recovers the signed block-mean formulation with its original allowance. Individual times with \(\mu_t>1\) enter with their negative sign. [R298 energy and lag audit](gpt-independent-audit-298.md) · [R302 scalar lag audit](gpt-independent-audit-302.md)

### The translation identity and sharper finite replacement

Let \(T_d y(i)=y(i-d)\), \(A_t^\pm=(\phi_t\pm x_t)/2\), \(C_t(d)=\langle A_t^+,T_d A_t^-\rangle\), and \(Z_t=(I-T_d)x_t\). Inversion-evenness gives \(C_t(d)=C_t(-d)\), so the side interchange preserves the contact. Expanding the two contacts gives \(4C_t(d)=\langle\phi_t,T_d\phi_t\rangle-\langle x_t,T_dx_t\rangle\). In the difference recurrence \(K\) is isometric on \((I-T_d)\phi_t\). Applying the midpoint identity there gives
\[
 \|Z_{t+1}\|^2-\|Z_t\|^2+\|(I-T_d)v_t\|^2=4(1-C_t(d)).
\]
Since \(Z_0=0\), the single-displacement finite formula is
\[
 b-\sum_{t<b} C_t(d)=\tfrac14\left(\|(I-T_d)x_b\|^2+
                    \sum_{t<b}\|(I-T_d)v_t\|^2\right).
\]
Let \(u\) denote the uniform law on \(G\). Then \(\mathbb E_u C_t=\mu_t^2\), since \(x_t\) is centered. For a symmetric displacement law \(\nu\), write \(M_\nu=\sum_d\nu(d)T_d\), \(F_\nu=b-\sum_{t<b}\mathbb E_\nu C_t\). Summing the last identity from zero gives, for \(\nu=\nu_2,\nu_4\),
\[
 F_\nu-F=-\tfrac12\left(\langle x_b,M_\nu x_b\rangle+
                  \sum_{t<b}\langle v_t,M_\nu v_t\rangle\right),
 \qquad |F_\nu-F|\le\eta_j F .
\]
Indeed \(\mathbb E_\nu\|(I-T_d)y\|^2=2\|y\|^2-2\langle y,M_\nu y\rangle\), and the centered operator norm is \(\eta_j\) by Parseval. This pays for **one endpoint and the sum of squared increments**. It improves the per-time energy summation in the initial outline. Unconditionally \(F\le b\), so the absolute cumulative error is \(O(b/\sqrt q)=O(T^{-1/2})\). The normalized finite error is at most \(\eta_j F/b=O(q^{-1/2})=O(T^{-3/2})\). If \(F=O(\sqrt T)\) the corresponding cumulative error even falls to \(O(T^{-1})\). At growing orders \((1-\eta_j)F\le F_{\nu_j}\le(1+\eta_j)F\), so the equivalence works in both directions. The finitely many smaller orders affect only the absolute constants. [Scoped R303 identity](../coordination/drafts/round-303-r298-linear-energy-reflection.md#同刻异号重叠的正密度位移判据)

### Infinite normalized Abel replacement

At width \(b\), let \(\rho=1-1/b\), \(\mathrm{Av}_b f=(1-\rho)\sum_{t\ge0}\rho^t f_t\), and \(D_b(d)=1-\mathrm{Av}_b C_t(d)\). Linear energy growth ensures convergence. The condition \(Z_0=0\) yields \(\mathrm{Av}_b\|Z_{t+1}\|^2=\rho^{-1}\mathrm{Av}_b\|Z_t\|^2\). In particular
\[
 4D_b(d)=\frac{\mathrm{Av}_b\|Z_t\|^2}{b-1}
               +\mathrm{Av}_b\|(I-T_d)v_t\|^2 .
\]
Put \(D_u=\mathbb E_u D_b(d)=1-\mathrm{Av}_b\mu_t^2\). Averaging gives \(2D_u=(b-1)^{-1}\mathrm{Av}_b E_t+\mathrm{Av}_b\|v_t\|^2\), hence \(0\le D_u\le1\). For either weight,
\[
 \mathbb E_\nu D_b-D_u=-\tfrac12\left(
      \frac{\mathrm{Av}_b\langle x_t,M_\nu x_t\rangle}{b-1}
            +\mathrm{Av}_b\langle v_t,M_\nu v_t\rangle\right),
 \qquad |\mathbb E_\nu D_b-D_u|\le\eta_j D_u .
\]
Thus the normalized true Abel allowance is \(O(q^{-1/2})=O(T^{-3/2})\), or \(O(T^{-1/2})\) after multiplying by the width. This transfers an Abel estimate to its uniform Abel counterpart. The finite comparison above separately preserves the original terminal deficit. An Abel sum stopped at \(b\) would miss weight \(\rho^b\) and would have an endpoint term. [R303 zero-start Abel shift](gpt-review-abel-sign-cone-303.md#inputs-and-conventions)

## Independent finite evidence

The checker constructs \(H\) by a full multiplicative cycle of length \(n\), then obtains each \(s(u)\) by exact square membership of \(1-u\). Changing generator only permutes the indices by a unit modulo \(n\), preserving the maxima, the mark and the half-turn. Two polynomial squarings in \(\mathbb Z[X]\), folding by \(X^n=1\) after each, give the following maxima. The fourth-power numerator is the largest absolute **nonidentity** coefficient.

| Field | \(n\) | Exact \(\eta_2\) | Quartic numerator | Quartic identity coefficient | Exact \(\eta_4\) |
|---|---:|---:|---:|---:|---:|
| \(1009\) | 504 | \(30/503\) | 34188 | 380013 | \(11396/126671\) |
| \(31^2\) | 480 | \(30/479\) | 37948 | 349245 | \(37948/349245\) |
| \(17^3\) | 2456 | \(14/491\) | 426716 | 9121325 | \(426716/9121325\) |

In each of these three fields the square weight has the smaller maximum. These integer comparisons concern the multiplier alone.

For the dynamics the sign convention below is **quartic minus uniform cumulative deficit**. The binary64 runs on both sides compare direct same-time contacts with the terminal and kinetic formula, including the update into \(x_b\). The interval column gives centers rounded to 18 decimal places, each with a conservative outward allowance of \(10^{-18}\).

| Field | \(T,b\) | Binary64 difference on either side | Outward center, radius \(10^{-18}\) |
|---|---|---:|---:|
| \(13\) | \(2,8\) | — | \(+0.109011327906261807\) |
| \(1009\) | \(8,32\) | \(-0.04183367250225\) | \(-0.041833672502249435\) |
| \(31^2\) | \(8,32\) | \(-0.19219929335234\) | \(-0.192199293352337360\) |
| \(17^3\) | \(14,56\) | \(-0.02562345393137\) | \(-0.025623453931369653\) |

At \(p=13\) the exact symbol is \([0,1,-1,-1,-1,1]\). The checker obtains the kernel from the integer values of \(2\cos(2\pi j/6)\) and computes every contact by a direct counting sum with 192-bit Arb arithmetic, separately for both signs. The resulting balls lie inside \((0.10901132,0.10901134)\). For the three larger fields a second interval computation uses the exact quartic multiplier, the Acb DFT in the recurrence, and Parseval on the endpoint and every velocity. This uses the plus side with 640, 640 and 2048 working bits respectively, and exact reflection transfers each result to the other side. The finite sign change is therefore established by outward enclosures independently of the binary64 comparisons. It rules out either fixed direction for the quartic replacement over the full field family.

### Half-turn at the stated Abel width

Here \(d=n/2\), both fields have \(T=18\), and the **width is \(b=72\)**. The checker uses the original normalized weights through \(t=N-1\), \(N=36b=2592\), and evaluates both the direct deficit and the positive difference expression. It retains the truncation's original mass.

| Field and replayed side | \(n,d\) | Binary64 \(\sqrt T\sum_{t<N}(1-\rho)\rho^t(1-C_t(d))\) | Quoted rounding |
|---|---|---:|---:|
| \(103^2\), reverse | \(5304,2652\) | 0.162784677694 | 0.162785 |
| \(10009\), ordinary | \(5004,2502\) | 0.201593727201 | 0.201594 |

The analytic omission is below \(3\cdot10^{-12}\) in each **scaled** row. Indeed \(A_t^\pm\ge0\) and \(\|A_t^+\|^2+\|A_t^-\|^2=E_t+2\), hence \(0\le C_t(d)\le(E_t+2)/2\le t+1\). The absolute direct tail is bounded by \(\sum_{t\ge N}(1-\rho)\rho^t(t+1)=\rho^N(N+b)\). The checker verifies \(5(71/72)^{2592}(2592+72)<3\cdot10^{-12}\) with rational arithmetic and \(\sqrt{18}<5\). This tail bound applies to the exact trajectory. The displayed prefix evaluations and their six-decimal comparisons are floating-point diagnostics, with no interval bound on accumulated prefix roundoff.

For the square field, \(\mathbb F_{103}^\times\) is the unique subgroup of order 102 in \(H\). In cyclic frequency indices it consists of the multiples of \(5304/102=52\). The half-turn has value \((-1)^i\) on frequency \(i\), hence annihilates the entire subfield subgroup in the character sense (its character is identically one there). The displacement difference misses that spectral energy. The earlier criterion requires a set of displacements of density at least a **fixed** \(\delta>0\) as the fields grow. A single half-turn has density \(1/n\). Its value gives no such criterion or asymptotic ordering of primes and squares.

### Reproduction and source boundary

From the isolated root run

```sh
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-304-quartic-displacement-weight-check.py
shasum -a 256 research/round-302-acceptance.json research/round-303-acceptance.json research/gpt-review-abel-sign-cone-303.md
shasum -a 256 coordination/drafts/round-304-quartic-displacement-candidate.md research/gpt-independent-audit-298.md research/gpt-isolated-audit-212.md
```

The checker passed with python-flint 0.9.0, NumPy 2.3.5 and SciPy 1.16.3. All three mission source hashes matched. The candidate hash was `d8dc82723e1d14cdfa0aac6ebf62e86a6e8a83cebf9c3d2f71a29f53a861fa53`. The isolate contains the mission export and R303 checkpoint. The named coordinator record `coordination/round-303.json` is absent, so its supplied digest could not be verified. The external sheaf inputs above are used in the form documented in the isolated R212 sources. [Independent checker](paley-304-quartic-displacement-weight-check.py)

## Verdict

**Supported for both first-step weights, over every admissible odd prime power and on both actual cold sides.** The quartic claim adds a uniform completed Legendre product estimate. Its consequence for replacement is the same as for the simpler square weight. The cumulative finite error is at most \(\eta_j F=O(T^{-1/2})\). The normalized finite and true Abel errors are \(O(T^{-3/2})\). Each bound is absolute and preserves the signed deficit at the requested scale.

The remaining estimate is \(F_{\nu_j}=O(\sqrt T)\) on the genuine finite orbit, equivalently the R298 signed block-mean bound at this horizon. A bound of that strength would prove \(E_{4T}=O(\sqrt T)\) on both sides and exclude unbounded \(E_{4T}/\sqrt T\). Energy of order \(\sqrt T\) would still be allowed. The arithmetic replacement alone leaves the weighted orbit bound, the original first gate, R287 (7) and the ordinary prime theta limit open. A distinction in favor of quartic weighting would require control of the actual signed contacts specific to \(k^4\) beyond what \(k^2\) already gives at the same precision. Neither the completed multiplier estimate nor these finite signs furnish that control. The R303 hold on a new asymptotic assignment stands.
