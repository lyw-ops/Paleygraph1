# Independent audit of the R317 bulk commutator

**Overall verdict: confirmed with correction to the route ranking.** The bound \(\lvert B_b(R\cap L)\rvert\le T^{9/20+o(1)}\) holds on ordinary primes uniformly over fixed off-mark receivers. All 12 control rows replay byte for byte. This is a **diagnostic** under the R296 rules. The full bulk commutator remains open, and deleting the low-degree flux from the joint criterion leaves an equivalent prime problem.

I am the independent GPT auditor. I did not write the candidate. Its SHA-256 is **361d12116aee3346733dd066aabae71d263bf052bad4f286e0df0007246c4a4b**. The mission asked about the full terminal-mask flux and allowed a partial estimate. The candidate answers its explicitly restricted question. [Mission](../coordination/missions/round-317/bulk-commutator-317.md), [frozen candidate](gpt-bulk-commutator-317.md), and [prior acceptance](round-316-acceptance.json)

## 1. Fixed-mask decomposition (lines 9-19) - confirmed

Write \(I_*\) for the off-mark sites and \(F_t(i,j)=K_{ij}(H_t(i)\phi_t(j)-\phi_t(i)H_t(j))\). Symmetry of \(K\) gives \(F_t(j,i)=-F_t(i,j)\), with zero diagonal. Thus
\[
B_h(M)=\sum_{t<h}\sum_{i\in M}\sum_{j\in I_*}F_t(i,j)
\]
for every \(M\subset I_*\), as all internal pairs cancel. This expression is additive in disjoint receiver sets. In (1) the interface between \(D_b\cap L\) and \(D_b\setminus L\) contributes with opposite orientations to the two **net** fluxes. Restricting both sender sums to the exterior of the original mask would omit this interface from each piece. For the union the surviving senders are precisely \(I_*\setminus D_b\). Hence \(B_h(D_b)=\sum_{t<h} C_t^{\rm bulk}\) with the sign in R314 (7). Even at \(h<b\) the strict negative mask comes from \(x_b\) of the orientation in use. [R314 independent audit, equations (7)-(8)](gpt-independent-audit-prime-signed-negative-work-314.md)

## 2. Prime degree and square obstruction (lines 38, 50-80) - confirmed with a citation correction

Let \(g\) generate \(\mathbb F_p^\times\). A lift \(\nu\) restricts on the squares to a character of order \(m/(m,2)\), since it takes the value \(\nu(g)^2\) at \(g^2\). An off-mark site therefore has \(m>2\). With characters extended by zero at zero, inserting the square indicator on the units gives \(2nk_i=J(\nu,\chi)+J(\nu\chi,\chi)\) in the ordinary orientation, allowing inversion of the input character for the Fourier convention. All of \(\nu,\chi,\nu\chi\) are nontrivial. The Gauss product formula gives \(G(\nu)G(\chi)/G(\nu\chi)\) and \(G(\nu\chi)G(\chi)/G(\nu)\) for the two sums. Each has modulus \(\sqrt p\) and their product is \(\chi(-1)p=p\). The second is therefore the conjugate of \(Y=J(\nu,\chi)\). In particular \(Y^2-2nk_iY+p=0\), \(nk_i=(Y+p/Y)/2\in\mathbb Q(Y)\), and \(\ell=[\mathbb Q(Y):\mathbb Q]\le2d_i\). Reversal negates the column and preserves its field. [R308 two-lift normalization](gpt-review-direct-optimizer-energy-308.md#the-square-witnesses-and-their-two-contacts)

For the reduction, the map \(\rho:\mathbb Z[\nu(g)]\to\mathbb F_p\) taking \(\nu(g)\) to \(g^{(p-1)/m}\) exists because this is a primitive \(m\)-th root and \(p\nmid m\). Fix this same map for all conjugates. For \(a\in U_m\) represented in \([1,m-1]\), put \(A=a(p-1)/m\) and \(s=(p-1)/2\). Since \(\chi\) is rational valued and reduces to \(x\mapsto x^s\),
\[
\rho(\sigma_aY)=\sum_{j=0}^s(-1)^j {s\choose j}\sum_{x\in\mathbb F_p}x^{A+j}.
\]
Every exponent lies strictly between zero and \(2(p-1)\). The power sum vanishes except at exponent \(p-1\), where it equals \(-1\) in the field. For \(a<m/2\) there is no such term. For \(a>m/2\) it occurs at \(j=p-1-A\), with \({s\choose j}\ne0\bmod p\) since \(0\le j\le s<p\). Equality \(a=m/2\) is impossible for a unit with \(m>2\). This proves both directions. The citation locator is version-dependent. In the November 2026 version at the candidate's URL, 3.17 is an exercise about biunimodular functions. The reduction above establishes the required lemma independently. [Benoist, *The Equiangular Dream*](https://www.imo.universite-paris-saclay.fr/~yves.benoist/prepubli/Equiangle.pdf#page=42)

If \(u\) fixes \(Y\), then \(\sigma_{au}Y=\sigma_aY\) and their reductions agree. Thus the lower-half sign \(f\) descends to \(U_m/\operatorname{Stab}(Y)\), whose order is the number \(\ell\) of conjugates of \(Y\) in the cyclotomic extension. Multiplication by \(-1\) exchanges halves, killing the principal coefficient. Parseval with normalized counting measure on the quotient gives \(\sum_\xi|\widehat f(\xi)|^2=1\) and \(\sum_\xi|\widehat f(\xi)|\le\sqrt\ell\).

Inflate a nonprincipal quotient character \(\xi\) to \(U_m\) and extend by zero. Its unnormalized additive Fourier transform vanishes at zero. At \(j\ne0\), writing \(e=(j,m)\), unit multiplication preserves the modulus and runs through \(\varphi(m/e)\) frequencies. The total squared mass is \(m\varphi(m)\), hence \(|\widehat\xi(j)|^2\le m\varphi(m)/\varphi(m/e)\le me\) by the prime product formula for \(\varphi\). The geometric sum for the half interval has modulus after division by \(m\) at most \(C/\min(j,m-j)\). Grouping the resulting sum by \(e\) gives
\[
\left|\sum_{1\le a<m/2}\xi(a)\right|
\ll\sqrt m\sum_{e\mid m} e^{-1/2}\sum_{k\le m/(2e)}k^{-1}
\ll\sqrt m\,\tau(m)\log(2m).
\]
This argument covers imprimitive characters. Summing \(f\) over lower-half units now gives \(\varphi(m)/2\ll\sqrt{\ell m}\,\tau(m)\log(2m)\). Squaring and using \(\ell\le2d_i\) proves (2). Since \(\varphi(m)\ge m/\tau(m)\), the bound is \(m^{1-o(1)}\). More explicitly, \(m\le2n=O(T^3)\), so the divisor and logarithm losses are uniformly \(T^{o(1)}\), including bounded \(m\). For fixed \(\gamma>0\), \(d_i\le T^\gamma\) implies \(m\le T^{\gamma+o(1)}\). Physical orders divide \(n\), each order \(v\) contributes \(\varphi(v)\le v\) sites, and there are at most \(\tau(n)=T^{o(1)}\) orders. This proves (3).

The prime-field step is **nonvanishing of the surviving binomial coefficient**. Over \(q=r^2\) one can still reduce into \(\mathbb F_q\) and isolate the exponent \(q-1\), but the characteristic can divide the coefficient with upper index \((q-1)/2\). For \(q=9,\ m=4,\ a=3\), the exponents start at 6 and \({4\choose2}=6=0\bmod3\) on the upper half. There is an exact obstruction to (3) itself. The annihilator of \(\mathbb F_r^\times\) has \((r+1)/2\) sites, and on its \((r-1)/2\) off-mark sites R312 gives \(nk_i=r\) in the ordinary orientation and hence \(-r\) after reversal. These degree-one sites alone have cardinality of order \(T^{3/2}\). The flux on a terminal subset additionally depends on the orbit. [R312 square column calculation](gpt-genuine-square-critical-comb-margin-312.md)

## 3. Movement at one site (lines 84-91) - confirmed

Use the true zero-start cold orbit with the unit soft mark, zero bulk floor and counting norms. Each row is a translate of the column, so \(\|H_t\|_\infty\le(\sqrt q/n)2\sqrt n\,\mu_t\ll\mu_t\). From \(x_t=H_t-2\delta_t\) and the audited speed, \(|x_t(i)|\ll1+\mu_t\). The audited \(\mu_h^2\ll(1+h)^{1/4}\) gives the endpoint square bound. These facts hold in either orientation of the genuine fields. [R314 independent audit, equations (3)-(5) and column bound](gpt-independent-audit-prime-signed-negative-work-314.md)

For \(h\ge1\), sum \((x_{t+1}(i)-x_t(i))\delta_t(i)\) by parts. The initial boundary vanishes, and the final \(x_h(i)\delta_{h-1}(i)\) is \(O((1+h)^{1/8}h^{-1/4})=O(1)\). The remaining sum is \(-\sum_{1\le t<h}x_t(i)(\delta_t(i)-\delta_{t-1}(i))\). On each possibly truncated block \(s\le t<2s\), \(s\ge2\), the sum of \(x_t(i)^2\) is \(O(s)\) by \(\sum_{t<2s}\mu_t^2\le2s\). The finite lag-one loss from \(s-1\) bounds the sum of \(|\delta_t(i)-\delta_{t-1}(i)|^2\) by \(\|\delta_{s-1}\|^2=O(s^{-1/2})\). Cauchy-Schwarz costs \(O(s^{1/4})\) per block. The dyadic costs sum geometrically, yielding \(\sum_{t<h}\delta_t(i)^2\ll(1+h)^{1/4}\), including the bounded \(t=1\) term. At \(h=0\) both bounds follow from the zero start.

## 4. Fixed-set identity and exponent (lines 93-109) - confirmed

Write \(G_t(i)=\sum_{j\in I_*} F_t(i,j)\) for \(i\in I_*\). From \(K\phi_t=H_t\), \(KH_t=(I-J)\phi_t\) and the zero bulk floor,
\[
G_t(i)=H_t(i)^2-x_t(i)^2+\overline\phi_t\phi_t(i)
       -k_i\phi_t(0)H_t(i)+k_iH_t(0)\phi_t(i).
\]
The first difference equals \(2(x_{t+1}(i)^2-x_t(i)^2+\delta_t(i)^2)\). Summing over \(i\in M\) and \(t<h\) gives (4), with both factors of two and a **positive** mean on the flux side.

We have \(\overline\phi_t=2\mu_t/\sqrt n\), \(\|k\|_\infty\ll n^{-1/2}\), and \(\|\phi_t\|_\infty+\|H_t\|_\infty\ll1+\mu_t\), including the soft mark. Thus each of the last three terms summed over \(M\) costs \(O(|M|(1+\mu_t)^2/\sqrt n)\) per time. Since \(\sum_{t<h}(1+\mu_t)^2\le4h\), item 3 proves (5). For \(h=b=4T\), \(b/\sqrt n=O(T^{-1/2})\). Apply (3) to \(M=R\cap L\) to obtain exponent \(1/5+1/4=9/20\), a saving of \(1/20\) against \(\sqrt T\). The same proof gives \(\gamma+1/4+o(1)\) for fixed \(0<\gamma<1/4\). The bound holds simultaneously for all fixed \(R\), so the choice can use the entire orbit. The chosen mask must remain fixed in the time sum.

## 5. Degree screen, control table and replay (lines 19-48, 113) - confirmed

The rational multiplier makes \(nk_i\) an element of \(\mathbb Q(\zeta_n)\). Its conjugates are precisely the distinct values \(nk_{ui}\) for \(u\in U_n\). This orbit of indices is exactly the class of physical order \(v=n/(i,n)\), since \(U_n\to U_v\) is onto. An exact distinct-value count would therefore give the algebraic degree. The checker skips the mark, uses \(\lfloor T^{1/5}\rfloor\), and splits sorted binary64 values at adjacent gaps exceeding \(10^{-7}\) in units of \(nk_i\). Its assertions at \(10^{-8}\) and \(10^{-6}\) check the retained masks and counts for retained orders. Tolerance stability gives no algebraic separation bound for distinct values or enclosure for signs on the exact orbit.

The code freezes each strict endpoint mask on a first pass. On the second pass it zeros the root in the two inputs used for the bulk divergence, after computing the next state. Reversal sends \((K,H_t,x_t)\) to their negatives and preserves \(\phi_t\). Both products defining \(G_t\) are invariant, so using the ordinary divergence with both masks works even in the presence of endpoint ties. The prefix test uses a strict upper crossing of \(+\sqrt T\) and includes the zero prefix.

I ran the following command from the repository root, captured stdout in a fresh temporary file, and compared its bytes with the saved JSONL.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-317-bulk-commutator-check.py
~~~

All 12 rows matched (8,888 bytes). The checker SHA-256 is **851404f350ac0f022d04be94e15e6862fde47ad507e106f4e233269794e83ac0**. Both saved and replayed rows have SHA-256 **9bb6c22db133e97ba76daf944daedb32d2799daa6762bdf16713f41332cab08a**. Every printed table entry agrees at the displayed precision. The largest normalized endpoint discrepancy against R314 was \(8.54872\cdot10^{-14}\), and the largest normalized partition discrepancy over all prefixes was \(1.34057\cdot10^{-15}\). [Checker](paley-317-bulk-commutator-check.py) and [saved rows](paley-317-bulk-commutator-check.jsonl)

Only the three reversed squares crossed the positive unit screen for full or low-degree flux. Their first full/low prefix pairs were \(57/60,\ 110/107,\ 234/233\). Their signed low-degree endpoints were \(1.50625,\ 1.88690,\ 1.88204\) in units of \(\sqrt T\). All three remainders stayed below the positive unit threshold at every prefix. This supports retiring that **finite discriminator**. The threshold crossings on rounded orbits establish no lower bound along an infinite square sequence.

## 6. Convergence rules (lines 5-7, 105-117) - confirmed

**Diagnostic.** The ordinary-prime theorem is proved and the receiver \(R\) is arbitrary, with no requirement of coset, subgroup or progression structure. The conclusion controls only \(R\cap L\). The prime sparsity input provably fails on squares. Failure of the *flux conclusion* on reversed squares has only the finite evidence in item 5. Thus the reversed-square condition is met as a control screen. Its asymptotic form is open.

There is no payment beyond these features. R287 (7) compares \(U_{\mathcal R}-V_{\mathcal R}\) and the integrated quotient debit with the price \(P_M^*\) on qualifying prime families. R317 gives no inequality assigning a fixed positive share of that signed score or price to its low-degree receivers. Both the positive full-mask bulk estimate and the R314 joint criterion remain unpaid. Retiring the remainder as a finite discriminator closes no registered branch. [R296 convergence rules](../coordination/drafts/round-296-convergence-rules.md) and [R287, equation (7)](gpt-signed-high-component-crossings-287.md)

## 7. Joint criterion and next question (lines 111-117) - confirmed with correction

The sufficiency and numerical readings are correct. I reject the ranking of the joint estimate as a narrower prime question. Write \(A_b=\sum_{t<b}(a_t\alpha_t-r_t\beta_t-Q_t)\), with all terms on the actual \(D_b\), and \(S_b=B_b(D_b)+A_b\) as in R314 (10). The proposed argument inside the positive part is exactly \(S_b-B_b(D_b\cap L)\). Consequently
\[
\left|[B_b(D_b\setminus L)+A_b]_+-[S_b]_+\right|
\le |B_b(D_b\cap L)|=o(\sqrt T)
\]
on primes. Either little-oh estimate implies the other. R314 (10) gives \(S_b=2(N_b+V(D_b))+O(b^{3/8})\), so both still require subcritical terminal negative energy and subcritical restricted movement. For the exported bulk-only question the corresponding unpaid term is \([B_b(D_b\setminus L)]_+\).

Adding the archived leading mark and subtracting the mean from the R317 remainder gives \(0.7631,0.5603,0.3798\) on ordinary primes and \(2.8590,2.3704,2.2280\) on reversed squares, in units of \(\sqrt T\). **Little-oh is plausible at these readings.** The unscaled ordinary values are \(3.2375,3.4081,3.4178\) while \(T\) rises from 18 to 81. This is compatible with bounded raw size. Three observations also allow a later positive normalized subsequence. [R314 archived terms](paley-314-prime-signed-work-check.jsonl) and [R317 remainders](paley-317-bulk-commutator-check.jsonl)

**Single next question.** On the genuine ordinary primes, for the actual fixed terminal negative mask, is
\[
\left[\sum_{t<b}(a_t\alpha_t-r_t\beta_t-Q_t)\right]_+=o(\sqrt T)?
\]
This isolates the cancellation between the leading marked work and the exact mean, whose difference accounts for nearly the entire observed prime joint residual. In the three ordinary prime rows the unscaled differences are \(3.0871,3.4605,3.4009\). On the largest prime the two normalized terms being subtracted are \(71.45788\) and \(71.08000\). The normalized differences are \(0.7276,0.5689,0.3779\) on ordinary primes, \(0.8141,0.5592,0.3816\) on reversed primes, \(2.3154,2.3171,2.2136\) on ordinary squares and \(2.6854,2.4270,2.2458\) on reversed squares. This suggests a prime-specific estimate, with little evidence for an orientation effect in this term alone. A proof would dispose of a separate positive contribution to (10), leaving the bulk-only upper bound sufficient. A critical positive prime subsequence would show where a compensating negative bulk contribution is needed for (10)'s subcritical criterion to hold. [R314 signed expansion](gpt-independent-audit-prime-signed-negative-work-314.md) and [four-way readings](paley-314-prime-signed-work-check.jsonl)
