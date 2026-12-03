# Minimal invariant cutoff for the actual bank readouts

Use the genuine R292 decision family, the same signed state tests, true cold–warm chord, and original pooled marked work. The prime limit is taken first at each sufficiently large fixed \(M\). This is a refinement of the arithmetic cutoff in the ongoing R293 report and awaits independent review. [R292 independent audit](../../research/gpt-independent-audit-292.md) · [R293 quotient cutoff](../../research/gpt-signed-cross-order-chord-transfer-293.md)

## Close the actual readouts instead of the whole lower order range

In the cyclic frequency group \(\mathbb Z/n\), put \(\Lambda_u=\{\gamma:u\gamma=0\}\) for \(u\mid n\). Let \(Z\) include zero and the Fourier frequencies of all original state tests \(b_j\). It can safely be chosen as zero and both Paley signs of each exact order \(e\) in the bank list \(\mathscr E\). For a selected \(u\) define
\[
 \Omega_u=Z+\Lambda_u,
 \qquad P_u=\mathbf1_{\Omega_u}(\text{Fourier frequencies}).           \tag{1}
\]
This is the smallest frequency set containing \(Z\) and invariant under shifts by \(\Lambda_u\), since every such set must contain each coset of each member of \(Z\). It commutes with \(K\) and preserves real fields. Put \(q_u=n/u\), and let \(\mathscr F_u\) be the set of exact orders in the cyclic quotient \((\mathbb Z/n)/\Lambda_u\) occupied by the image of \(Z\). With the safe full list above,
\[
 \mathscr F_u=\{1\}\cup\{e/\gcd(e,u):e\in\mathscr E\},
 \qquad r_u=\operatorname{rank}P_u=u\sum_{f\in\mathscr F_u}\varphi(f). \tag{2}
\]
An order-\(e\) cyclic subgroup maps to one of order \(e/\gcd(e,u)\), and all its generators map onto all generators of the image. Surjectivity on generators follows by lifting a unit modulo the image order to a unit modulo \(e\), using the additional prime factors of \(e\) if needed. Repeated quotient orders in (2) are counted once. With a smaller actual support \(Z\), the exact rank is \(u\) times the count of distinct image frequencies even if they occupy only part of an order.

For admissibility test \(r_u\le\sqrt n/G^2\) directly. Every \(u\) permitted in the original R293 construction is admissible here, since (1) is a subset of its quotient order cutoff for that \(u\). A new \(u\) need only meet (2), and can benefit when many large bank orders project to the same small quotient order. If \(u\mid v\), then \(\Omega_u\subseteq\Omega_v\), so the increasing-divisor prefix selection can use the exact rank at each proposed enlargement. The construction also permits testing any divisor directly; it makes no claim about the sizes of divisors available for every prime.

With \(P_u\) chosen in (1), recompute the bank adjoint using the entire original physical diagonal, \(\lambda_s=b_s+P_uL_s^*\lambda_{s+1}\), with terminal \(\lambda_b=b_b\). Then \(K\lambda_{s+1}\) has support in \(\Omega_u\). Writing \(d_s\) for the true sitewise chord, multiplication by its \(u\)-periodic class mean can be removed **exactly from the last transition**:
\[
 h_s^u=(I-P_u)L_s^*\lambda_{s+1}
       =\tfrac12(I-P_u)\operatorname{diag}(d_s-\mathcal A_u d_s)K\lambda_{s+1}. \tag{3}
\]
No such replacement is made inside the recurrence defining \(\lambda\). The rank estimate pays the confined mark at \(O_M(b\sqrt{r_u/n})=O_M(N_T/G)\). The same projected midpoint loss and R289 bulk ratio pay confined bulk work at \(O_M(1)\). Since the original window is unchanged, the signed sum \(\sum_s\langle x_s,h_s^u\rangle\) differs from the original R292 high transfer by \(O_M(1+N_T/G)\), by subtracting the two exact telescopes. The original spatial term, shortage and pooled marked work retain their signs and prices.

## Exact counts for the remaining frequency edges

For a fixed slope frequency \(\gamma\), let \(v\) be its order in the quotient of size \(q_u\). Take \(Z\) to be the safe full list so that all quotient classes in (2) are full exact-order blocks. Write \(C_{q_u}(f,e;v)\) for the number of quotient frequencies \(\beta\) of order \(f\) for which \(\beta+\bar\gamma\) has order \(e\). It depends only on \(v\), not on the particular generator of that order. It is a product over primes \(\ell\mid q_u\). With \(a=v_\ell(f)\), \(b=v_\ell(e)\), \(c=v_\ell(v)\), the local factor is
\[
 \begin{cases}
 \varphi(\ell^a)\,\mathbf1_{b=\max(a,c)},&a\ne c,\\
 \mathbf1_{b=0},&a=c=0,\\
 \varphi(\ell^b),&a=c>0,\ b<a,\\
 \ell^{a-1}(\ell-2),&a=c=b>0,\\
 0,&\text{otherwise}.
 \end{cases}                                                         \tag{4}
\]
At unequal exponents the larger order survives addition. At equal positive exponents write both local elements as units with the same common power of \(\ell\). Outputs divisible by \(\ell\) give a unit input automatically, and outputs that are units must avoid both zero and the fixed slope's nonzero residue modulo \(\ell\). The Chinese remainder theorem multiplies the counts. In particular equal positive two-adic exponents always lower the output exponent.

Let \(m_u(v)=\sum_{f\in\mathscr F_u,e\mid q_u,\ e\notin\mathscr F_u}C_{q_u}(f,e;v)\). Each quotient input has exactly \(u\) lifts, so \(u m_u(v)\) is the exact number of high-to-low edges for a fixed slope harmonic of quotient order \(v\). With the normalized transform \(\widehat d_s(\gamma)=n^{-1}\sum_i d_s(i)e_n(-\gamma i)\), there is the exact Hilbert–Schmidt identity
\[
 \|(I-P_u)\operatorname{diag}(d_s)P_u\|_{\rm HS}^2
   =u\sum_\gamma m_u(\operatorname{ord}(\bar\gamma))|\widehat d_s(\gamma)|^2. \tag{5}
\]
Every matrix entry has just one slope frequency. Formula (5) therefore counts actual possible edges without taking any absolute value of the signed state pairing. In particular a harmonic with \(m_u(v)=0\) makes no last transition, including all harmonics in \(\Lambda_u\). More generally a whole subgroup of harmonics of order dividing \(u\) can have this property for a Fourier projection only if its range is invariant under the subgroup's shifts. This recovers (1) as the minimum-rank choice for that deletion. The signed paired contribution of the remaining edges still needs a bound against the original pooled marked work on qualifying primes.

If \(u\) is maximal under divisibility among the admissible choices in (2), there are no additional translation symmetries of \(\Omega_u\) outside \(\Lambda_u\). Indeed a harmonic with zero edges translates the finite set \(\Omega_u\) into itself and hence onto itself. The subgroup generated by it and \(\Lambda_u\) could then be used in (1) at the same rank. This would contradict maximality. Thus for a maximal chosen subgroup, zero possible edges exactly characterize its harmonics.

## Checks on the enlarged finite orbit

The exact counting test covered 61,842 triples of an input order, an output order and a fixed shift across 13 cyclic group sizes. On the actual enlarged \(p=181\) control use \(n=90\) and the tested list \(\{2,3,5,6,9,10\}\). With the illustrative full quotient-order threshold \(R=30\) and \(u=2\), the old-style full cutoff has rank 42, while (1) needs rank 26. At that same illustrative rank limit, (1) also admits \(u=6\), eliminating all harmonics in \(\Lambda_6\). For \(u=6\), the quotient crossing counts at orders \(1,3,5,15\) are \(0,4,2,5\).

The 1024-bit Arb replay applies (5) to the actual physical chord at times 1, 2 and 18. It also recomputes the complete signed adjoint and verifies (3) and the exact mark, bulk and high-transfer sum for \(u=6\). The high transfer is \(+0.005691475308\), the confined mark is \(-0.004907011942\), the confined bulk is \(-0.000188491529\), and the unchanged retained window is \(+0.000595971837\). Equalities have outward residuals below \(10^{-50}\). The illustrative rank limit differs from the prescribed asymptotic one, and the checks do not bound the growing-prime signed transfer. [Replay script](round-293-minimal-slope-closure-check.py)
