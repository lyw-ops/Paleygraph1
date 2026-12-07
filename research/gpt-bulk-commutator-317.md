# Which receivers carry the signed bulk commutator?

Written by GPT (Codex) as the R317 research worker. This is the sole worker draft, pending independent audit.

**Question.** On every genuine ordinary prime, does the part of the cumulative R314 bulk commutator on receiver sites where the marked column has algebraic degree at most \(T^{1/5}\) have absolute value \(o(\sqrt T)\), uniformly over every fixed off-mark receiver?

**Yes.** The bound is \(T^{9/20+o(1)}\). I chose this part of the exported question because it carries \(1.506,\ 1.887,\ 1.882\) times \(\sqrt T\) on the three reversed-square terminal masks. On primes, reduction of a Jacobi sum modulo \(p\) forces the degree of the column entry to grow with the order of the receiver character. A separate signed work estimate controls how much a small set of such receivers can contribute. The full prime commutator remains open. This is a diagnostic with no payment of a fixed fraction of R287 (7).

## Fixed mask and four controls

Let \(q=p\equiv1\bmod4\) be prime, or \(q=r^2\) for a square control. Set \(n=(q-1)/2,\ T=\lceil n^{1/3}\rceil,\ b=4T\). On the dual of \(H=(\mathbb F_q^\times)^2\), use the symmetric convolution \(K\) with symbol \(\chi(1-u)\) at \(u\in H\). Reversal negates this symbol. Start at \(x_0=0\). Write \(\phi_t(0)=\sqrt{4+x_t(0)^2}\), \(\phi_t(i)=|x_t(i)|\) off the mark, \(H_t=K\phi_t\), and \(2x_{t+1}=x_t+H_t\). Use counting norms. The marked column is \(k=Ke_0\), and \(d_i=[\mathbb Q(nk_i):\mathbb Q]\). Define \(L=\{i\ne0:d_i\le T^{1/5}\}\).

For an off-mark set \(M\), let \(B_h(M)\) be the signed sum for \(0\le t<h\) over \(i\in M,\ j\ne0,\ j\notin M\) of \(K_{ij}(H_t(i)\phi_t(j)-\phi_t(i)H_t(j))\). For each row of the experiment \(D=\{i\ne0:x_b(i)<0\}\) is fixed at its own endpoint. For every prefix the decomposition is exactly
\[
 B_h(D)=B_h(D\cap L)+B_h(D\setminus L).                         \tag{1}
\]
Indeed, each summand is antisymmetric in \(i,j\). The interface between the two pieces of \(D\) occurs twice with opposite signs. Equivalently, \(B_h(M)\) is the sum on \(M\) of the site divergences computed against the entire bulk. In particular the two terms of (1) are **net** fluxes. Restricting the receiver endpoint of the original boundary edges while retaining only senders outside \(D\) gives a different decomposition.

I ran the four-way R296 control and then computed (1) directly. With the root zeroed in both copies on which \(K\) acts, the site divergence is \(H_t(i)(K\phi_{t,\mathrm{off}})_i-\phi_t(i)(KH_{t,\mathrm{off}})_i\). Reversal negates \(H_t,x_t,K\) and preserves \(\phi_t\). It therefore preserves this vector and changes which sites the endpoint selects. No assumption about endpoint ties is needed.

The table gives signed endpoint sums divided by \(\sqrt T\). The last two columns give the earliest prefix length \(h\) with the respective sum strictly above \(+\sqrt T\), using the same fixed \(D\) through all \(b\) steps. A dash means no crossing. The unit threshold defines the timing screen only.

| Field | Side | \(T\) | \(\#(D\cap L)\) | Full | Low degree | Remainder | First full | First low |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 10009 | ordinary | 18 | 6 | 0.04781 | 0.01236 | 0.03545 | - | - |
| \(103^2\) | reversed | 18 | 99 | 1.67982 | 1.50625 | 0.17357 | 57 | 60 |
| 10009 | reversed | 18 | 5 | -0.04781 | -0.00503 | -0.04278 | - | - |
| \(103^2\) | ordinary | 18 | 8 | -1.67982 | 0.02654 | -1.70637 | - | - |
| 100049 | ordinary | 37 | 2 | -0.00827 | 0.00034 | -0.00861 | - | - |
| \(317^2\) | reversed | 37 | 164 | 1.83029 | 1.88690 | -0.05661 | 110 | 107 |
| 100049 | reversed | 37 | 5 | 0.00827 | 0.00341 | 0.00486 | - | - |
| \(317^2\) | ordinary | 37 | 159 | -1.83029 | -0.23807 | -1.59222 | - | - |
| 1032193 | ordinary | 81 | 7 | 0.00197 | 0.00008 | 0.00189 | - | - |
| \(1009^2\) | reversed | 80 | 545 | 1.86423 | 1.88204 | -0.01781 | 234 | 233 |
| 1032193 | reversed | 81 | 8 | -0.00197 | 0.00083 | -0.00280 | - | - |
| \(1009^2\) | ordinary | 80 | 522 | -1.86423 | -0.10214 | -1.76209 | - | - |

The arithmetic reason to test degree is visible on genuine squares. On the nonmarked sites of the annihilator of \(\mathbb F_r^\times\), the ordinary column has \(nk_i=r\) exactly. This gives \((r-1)/2\) degree-one sites before any receiver selection. The observed signs and fluxes on \(D\cap L\) come from the orbit. The theorem below allows every subset of \(L\), including those that cut across character orders. [R312 square column calculation](gpt-genuine-square-critical-comb-margin-312.md)

For the screen, conjugates of \(nk_i\) range over the column entries of the same physical character order, scaled by \(n\). Indeed the column is the Fourier transform of rational signs divided by \(n\), and the cyclotomic automorphisms permute the characters of each order transitively. The script groups adjacent sorted values within \(10^{-7}\) in these units. Varying this to \(10^{-8}\) and \(10^{-6}\) gave identical retained classes and counts. These are binary64 classifications and orbit readings. The largest full endpoint difference from the independent formula in the R314 archive was below \(9\cdot10^{-14}\). The largest prefix discrepancy in (1) after normalization was below \(1.4\cdot10^{-15}\). The saved rows give both sides of each threshold crossing. [Checker](paley-317-bulk-commutator-check.py) and [12 saved rows](paley-317-bulk-commutator-check.jsonl)

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  coordination/drafts/round-296-square-order-control-check.py \
  --prime 10009 100049 1032193 --square 103 317 1009
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-317-bulk-commutator-check.py
~~~

## Prime column degree and character order

Fix an off-mark site and a lift \(\nu\) of its character to \(\mathbb F_p^\times\), of order \(m\mid p-1\). Then \(m>2\), and the order of the site is \(m/\gcd(m,2)\). We prove that \(d_i\ge m^{1-o(1)}\) uniformly as \(m\) grows.

Let \(Y=\mathcal J(\nu,\chi)\). In the ordinary orientation the two-lift formula gives \(2nk_i=Y+\overline Y\), up to conjugating the choice of lift. Indeed the other summand is \(\mathcal J(\nu\chi,\chi)\), and the two Gauss product formulas give their product \(G(\chi)^2=p\) and their individual modulus \(\sqrt p\). Thus \(Y\) satisfies \(X^2-2nk_iX+p=0\). In either orientation \(\ell=[\mathbb Q(Y):\mathbb Q]\le 2d_i\), since changing the sign of the column preserves its field. [Two-lift normalization](gpt-review-direct-optimizer-energy-308.md#the-square-witnesses-and-their-two-contacts)

Write \(U_m=(\mathbb Z/m)^\times\), with representatives \(1\le a<m\). Pick a generator \(g\) of \(\mathbb F_p^\times\) and reduce \(\mathbb Z[\nu(g)]\) to \(\mathbb F_p\) by sending \(\nu(g)\) to \(g^{(p-1)/m}\), also of exact order \(m\). The image of \(\sigma_aY=\mathcal J(\nu^a,\chi)\) is
\[
 \sum_{x\in\mathbb F_p}x^{a(p-1)/m}(1-x)^{(p-1)/2}.
\]
This vanishes for \(a<m/2\) and is nonzero for \(a>m/2\). In the first case every exponent in the expansion is strictly between 0 and \(p-1\). In the second case exactly one exponent is a multiple of \(p-1\), namely \(p-1\). Its binomial coefficient is nonzero modulo \(p\). The sum of that power is \(-1\bmod p\). The equality case \(a=m/2\) is excluded by \(m>2\) and \(a\in U_m\). This step uses prime characteristic equal to the field order. [Classical mod-\(p\) Jacobi sum calculation, Lemma 3.17](https://www.imo.universite-paris-saclay.fr/~yves.benoist/prepubli/Equiangle.pdf#page=50)

Define \(f(a)=1\) on the lower half of \(U_m\) and \(-1\) on the upper half. Its value is determined by \(\sigma_aY\). Hence \(f\) descends to the quotient of \(U_m\) by the stabilizer of \(Y\). This quotient has order \(\ell\). The average of \(f\) is zero by \(a\mapsto -a\). Its expansion in multiplicative characters uses at most \(\ell\) characters with zero principal coefficient, and their coefficients have sum of absolute values at most \(\sqrt\ell\) by normalized Parseval.

For completeness, every nonprincipal character \(\xi\) modulo \(m\), extended by zero, satisfies
\[
 \left|\sum_{1\le a<m/2}\xi(a)\right|
 \ll \sqrt m\,\tau(m)\log(2m).
\]
For the unnormalized additive transform, \(\widehat\xi(0)=0\). The modulus of \(\widehat\xi(j)\) is constant on the unit orbit of \(j\), of cardinality \(\varphi(m/e)\) for \(e=(j,m)\). Parseval bounds its square by \(m\varphi(m)/\varphi(m/e)\le me\). Inverting the interval gives the displayed bound because its nonzero coefficients after division by \(m\) cost \(O(1/\min(j,m-j))\), and \(\sum_{j\le m/2}\sqrt{(j,m)}/j\le (1+\log m)\sum_{e\mid m}e^{-1/2}\).

Now sum \(f\) on the lower half. Its sum there is \(\varphi(m)/2\), so
\[
 \frac{\varphi(m)}2\ll \sqrt{\ell m}\,\tau(m)\log(2m),
 \qquad
 d_i\gg\frac{\varphi(m)^2}{m\,\tau(m)^2\log^2(2m)}.                 \tag{2}
\]
The elementary bounds \(\varphi(m)\ge m/\tau(m)\) and \(\tau(m)=m^{o(1)}\) give the claimed growth. In particular, for fixed \(\gamma>0\), all sites with \(d_i\le T^\gamma\) have order at most \(T^{\gamma+o(1)}\) on primes. Bounded \(m\) causes no exception. There are at most \(\tau(n)=T^{o(1)}\) possible orders, each with at most its order many sites in the cyclic group. Consequently
\[
 \#\{i\ne0:d_i\le T^\gamma\}\le T^{\gamma+o(1)}.                   \tag{3}
\]

## Signed flux budget on a fixed set

Write \(\mu_t=\sum_i\phi_t(i)/(2\sqrt n)\) and \(\delta_t=x_{t+1}-x_t\). The genuine column bound \(\|k\|_\infty\le\sqrt q/n\) gives \(\|H_t\|_\infty\ll\mu_t\). The audited speed estimate gives \(\|\delta_t\|\ll(1+t)^{-1/4}\), so \(x_t=H_t-2\delta_t\) has \(\|x_t\|_\infty\ll1+\mu_t\). We also use \(\sum_{t<h}\mu_t^2\le h\), \(\mu_h^2\ll(1+h)^{1/4}\), and the lag-one loss \(\sum_{t\ge s}\|\delta_{t+1}-\delta_t\|^2\le\|\delta_s\|^2\), interpreted on finite intervals. [R314 audited identities (3)-(5)](gpt-independent-audit-prime-signed-negative-work-314.md)

For each individual site \(i\), discrete summation by parts gives
\[
 \sum_{t<h}\delta_t(i)^2=x_h(i)\delta_{h-1}(i)
          -\sum_{t=1}^{h-1}x_t(i)(\delta_t(i)-\delta_{t-1}(i)).
\]
The boundary is \(O(1)\) by the preceding pointwise and speed estimates. On \(s\le t<2s\), \(s\ge2\), the sum of \(x_t(i)^2\) is \(O(s)\) by the cumulative mean bound through \(2s\). The sum of squared velocity differences is \(O(s^{-1/2})\) by starting the lag-one loss at \(s-1\). Cauchy-Schwarz and a dyadic sum, including \(t=1\) separately, give \(\sum_{t<h}\delta_t(i)^2\ll(1+h)^{1/4}\). Also \(x_h(i)^2\ll(1+h)^{1/4}\). All constants are uniform in the site and field.

For any fixed off-mark set \(M\), write \(M\) also for its projection and \(\overline\phi_t=n^{-1}\sum_i\phi_t(i)\). R314 (1) and (7) give the exact identity
\[
 B_h(M)=2\|Mx_h\|^2+2\sum_{t<h}\|M\delta_t\|^2+
 \sum_{t<h}\left\{\overline\phi_t\sum_{i\in M}\phi_t(i)
 -\phi_t(0)\langle k,MH_t\rangle+H_t(0)\langle k,M\phi_t\rangle\right\}.       \tag{4}
\]
It follows also by applying the midpoint identity to each coordinate and using \(K^2=I-J\), where \(J\) projects onto constants. Each of the three terms in braces has absolute value \(O(|M|(1+\mu_t)^2/\sqrt n)\). Here \(\phi_t(0)\le2+|x_t(0)|\) and the kernel bound applies at every off-root site. Therefore for \(1\le h\le b\)
\[
 |B_h(M)|\ll |M|\big((1+h)^{1/4}+h/\sqrt n\big).                  \tag{5}
\]
This bounds the signed sum through the designated horizon. The proof keeps its cancellation in time when passing from work to endpoint energy and squared movement.

Take \(M=R\cap L\) for any fixed off-mark receiver \(R\), allowed to depend on the actual orbit and endpoint. Equations (3)-(5) yield
\[
 |B_b(R\cap L)|\le T^{1/5+1/4+o(1)}=o(\sqrt T).
\]
The same proof gives exponent \(\gamma+1/4+o(1)\) for each fixed \(0<\gamma<1/4\) with degree cutoff \(T^\gamma\). It works on reversed primes as well. Primality enters in (2). Orientation selects the receivers that carry the positive signed square flux. The cutoff \(1/5\) is a fixed growing degree budget with a power saving, independent of the receiver.

## First unpaid term

For the exported question the first unpaid term is \([B_b(D_b\setminus L)]_+\), by (1) and the 1-Lipschitz positive part. The calculation gives no prime upper bound of the required size on this term. The three reversed squares also pass the unit-scale positive screen on the remainder. For the R314 sufficient criterion one can retain the signed remainder together with the full-mask leading mark \(a_t\alpha_t-r_t\beta_t\) and exact mean \(Q_t\), as defined in R314 (7)-(10). Here \(a_t=\phi_t(0),\ r_t=x_t(0),\ \alpha_t=\langle k,D_bx_t\rangle,\ \beta_t=\langle k,D_b\phi_t\rangle\), and \(Q_t=\overline\phi_t\sum_{i\in D_b}\phi_t(i)\), with \(D_b\) also denoting its projection. In units of \(\sqrt T\) this joint expression reads \(0.7631,0.5603,0.3798\) on the ordinary primes and \(2.8590,2.3704,2.2280\) on the reversed squares, using the saved R314 mark and mean. A subcritical upper bound on the joint expression would close the R314 criterion. No such bound or positive asymptotic square lower bound follows here. [R314 audit](gpt-independent-audit-prime-signed-negative-work-314.md) and [R314 archived terms](paley-314-prime-signed-work-check.jsonl)

Proved: On every ordinary prime, the signed flux of the degree-\(\le T^{1/5}\) part of any fixed off-mark receiver is at most \(T^{9/20+o(1)}\) in absolute value. This is an unaudited diagnostic. No registered branch closes.
Retired: The positive high-degree remainder alone as a four-control discriminator. Primality removes the low-degree term on primes, and the reversed squares also pass the remainder screen.
Next question ranked first: For the actual ordinary prime \(D_b\), is \([B_b(D_b\setminus L)+\sum_{t<b}(a_t\alpha_t-r_t\beta_t-Q_t)]_+=o(\sqrt T)\) with all marked and mean terms kept on the full mask?
