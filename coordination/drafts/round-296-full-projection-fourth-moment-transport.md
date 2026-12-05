# A fourth-moment test for the full projected sender

The full-bank prefix comparison can use the measured fourth moment of the original projected endpoint instead of its rank or maximum height. A bound for this fourth moment follows by separating the prime powers in each genuine frequency order. It permits high rank when the actual endpoint energy uses orders with few distinct prime factors. This local derivation awaits independent review. [Nested full-mask transport](round-296-nested-mask-full-projection-stability.md) · [Original full Fourier bank](../../research/gpt-independent-audit-288.md)

## Use an amplitude tail in the full projected comparison

Keep the original receiver \(v\), physical \(U=A_b-A_{a_0}\), and \(Z=P_\Lambda U\), where \(\Lambda\) is the entire original negative bank and neither its frequencies nor \(v\) are trimmed. Keep the same original occupation data and the trial mask \(a'_M\) of the nested comparison. That argument gives
\[
 |a'_M-a_M|\le(a_{2M}-a_{M/2})+\min(1,4q_0^{-1}(|U'-U|+|F'-F|)).
\]
The minimum is valid since both masks lie in \([0,1]\). The continuous coefficient in this bound has counting norm \(O(M^3T\rho N)\) when \(\|P'-P\|\le\rho N\), by the water projection estimate. On \(|Z|\le A/T\), testing this coefficient against \(Kv\,Z\) costs \(O_M(\rho A N)\). On its complement the coefficient is bounded by one, so the cost is at most \(\|\mathbf1_{|Z|>A/T}Z\|\). With \(L_M\) the original weighted shell load and \(\Omega_Z=(T/N)\|Z\|_4^2\), this gives
\[
 |\langle Kv,a'_M P_\Lambda U'-a_M P_\Lambda U\rangle|
 \le L_M+O_M\big(N(\rho+\rho A+\Omega_Z/A)\big).                        \tag{1}
\]
The last term uses \(\|\mathbf1_{|Z|>A/T}Z\|\le (T/A)\|Z\|_4^2\). The displacement change inside the projection costs \(\rho N\) directly. The same geometric grid as before pays \(L_M/N\) by \(O(1/J)\) on a cofinal subfamily at a fixed chosen parameter, and the priced field error is the same as in the nested comparison. Thus \(\rho\to0\) and \(\rho\Omega_Z\to0\) make the new continuous cost subscale, by choosing \(A=\max(1,\sqrt{\Omega_Z/\rho})\) when \(\rho>0\). In particular the two original lag blocks both admit this comparison if \(\Omega_Z=o(\sqrt G)\).

## Tensor the elementary prime-power estimate

Write \(n=\prod_p p^{b_p}\), where in this section the \(p\) in the product runs over the prime divisors of \(n\). First use averaged norms on one factor \(\mathbb Z/p^b\mathbb Z\). Write \(g=\sum_{r=0}^b g_r\) with \(g_0\) constant and \(g_r\) the difference of successive averages over residues modulo \(p^r\) and \(p^{r-1}\). These are orthogonal in \(L^2\); \(g_r\) has average zero conditional on the preceding residue partition, and its frequencies have exact order \(p^r\). Define the real operator
\[
 \mathcal T_p g = g_0+\tfrac12\sum_{r=1}^{b}p^{-r/4}g_r .
\]
For real \(X\) measurable at the preceding partition and an increment \(Y\) of conditional mean zero, the \(X^3Y\) term in the fourth power averages to zero. If \(x=\|X\|_4\), \(y=\|Y\|_4\), then
\[
 \|X+Y\|_4^4\le x^4+6x^2y^2+4xy^3+y^4\le(x^2+4y^2)^2 .
\]
Apply this one residue step at a time to \(Y=\tfrac12p^{-r/4}g_r\). Since \(g_r\) is constant on \(p^r\) equal classes, \(\|g_r\|_4\le p^{r/4}\|g_r\|_2\). It follows that \(\|\mathcal T_p g\|_4^2\le |g_0|^2+\sum_{r\ge1}\|g_r\|_2^2=\|g\|_2^2\).

These maps tensorize with norm at most one from averaged \(L^2\) to averaged \(L^4\). For two factors, apply the first operator on each slice, use the mixed-norm inequality \(L^4_y L^2_x\le L^2_x L^4_y\), then apply the second operator. Iterate through the factors using the Chinese remainder isomorphism. If a frequency has exact order \(e\mid n\), the tensor multiplier is \(2^{-\omega(e)}e^{-1/4}\), where \(\omega(e)\) counts its distinct prime factors. The negative-bank projection is real because the frequency set is closed under conjugation. Apply the tensor bound to its real preimage under this multiplier. Returning to counting norms gives
\[
 \boxed{\displaystyle
 \|Z\|_4^2\le\frac1{\sqrt n}\sum_{e\mid n}
       4^{\omega(e)}\sqrt e\,\|P^-_eU\|^2 .}                           \tag{2}
\]
Here \(P^-_e\) is the restriction of the **original** projection to exact order \(e\) and is zero for other orders. This proof makes no replacement of the genuine negative symbol by a divisor-closed set. It only uses the residue partitions to bound the norm of the function on its actual frequencies.

Put \(B=\max(2,\lfloor\sqrt T\rfloor)\). Since \(n\asymp T^3\), (2) gives the energy-weighted estimate
\[
 \Omega_Z\ll \sum_{e\le B}4^{\omega(e)}\sqrt{e/B}\,
                                           \frac{\|P^-_eU\|^2}{N^2}.  \tag{3}
\]
Orders with bounded \(\omega(e)\) therefore allow the full lag width regardless of their aggregate rank. More generally a cutoff \(\omega(e)\le c\log G\) with \(c<1/(2\log 4)\) pays that part of the full projection in (1). If the complementary part has counting norm \(o(N)\), it enters the comparison at \(o(N)\) directly under either mask. If it has larger norm, (1) still applies to the low-factor part and the original complementary part remains in the full score.

A full order support can have rank much larger than \(\sqrt T\,G\) even with \(\omega(e)\le3\). As an arithmetic illustration, take \(n=30^a\) and \(B=\lfloor n^{1/6}\rfloor\). For \(1\le i,j\le a/10\) one can choose \(k\in[1,a]\) such that \(B/5<2^i3^j5^k\le B\), for all large \(a\). These give order rank at least a constant times \(B a^2\) before any symbol sign selection. The bound (3) makes no restriction on this total rank. The illustration makes no claim about an infinite sequence of genuine primes or about the signs on those frequencies.

## A separate estimate for private prime powers

There is also a direct fourth-moment certificate for a family of disjoint blocks of the original bank. In one family, suppose for each block \(b\) there is a prime \(p_b\) and an exponent \(r_b\) so that every frequency in the block has exact-order \(p_b\)-valuation at least \(r_b\), and all frequencies of the other blocks in the family have valuation below \(r_b\). Take real, conjugation-closed blocks, with sizes \(m_b\) and corresponding fields \(Z_b\). In the fourth-power expansion, any term with one block appearing only once averages to zero. In the \(p_b\)-primary coordinate that one frequency has strictly higher additive order than the others, hence their sum is nonzero. The only surviving terms are one block four times or two blocks twice. If \(m_*=\max_b m_b\), flat Fourier columns give
\[
 \left\|\sum_b Z_b\right\|_4^4
  =\sum_b\|Z_b\|_4^4+6\sum_{b<c}\|Z_b Z_c\|_2^2
  \le \frac{3m_*}{n}\left(\sum_b\|Z_b\|^2\right)^2 .                    \tag{4}
\]
In (1) this replaces the total rank of the family by \(O(m_*)\) in the condition for the full lag width. For example, orders in \((1,B]\) having a prime factor greater than \(\sqrt B\) can be grouped by that unique large prime, with the actual block ranks in (4). Equations (3) and (4) may be applied separately to disjoint parts and the resulting \(L^4\) bounds summed. Any modes outside the chosen parts retain their original projection.

The finite replay verifies the residue-step and tensor bounds, the private-power fourth expansion, and (2) on a genuine finite Paley endpoint. A bound on the contributions from the remaining high-factor orders, or the signed first-gate bound by the reassembled marked score, is still needed on unrestricted qualifying families. [Replay script](round-296-full-projection-fourth-moment-transport-check.py) · [Full signed reassembly](round-296-full-marked-adjoint-reassembly.md)
