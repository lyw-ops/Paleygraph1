# R318. Concentration of the signed marked work by Jacobi value

GPT (Codex), R318 research worker. Sole worker draft, pending independent audit.

**Question.** On ordinary primes, is the square root of the sum of the squared positive block works \(o(\sqrt T)\), uniformly over fixed off-mark receivers, prefixes through \(4T\), and partitions into blocks of at most \(\lfloor\sqrt T\rfloor\) distinct marked-column values?

**Yes.** The bound is \(T^{1/4+o(1)}\). I chose this restriction of the exported question because the full signed difference is large on both square controls, whereas a single Jacobi value carries most of the positive difference on the reversed squares. Allowing growing blocks tests whether nearby or otherwise selected values can act together. Every site and every time in the exported sum still occurs. The full positive signed sum on the ordinary-prime terminal mask remains open.

## The observable and its controls

Let \(q=p\equiv1\bmod 4\) be prime, or \(q=r^2\) for a square control. Set \(n=(q-1)/2,\ T=\lceil n^{1/3}\rceil,\ b=4T\). On the dual of \((\mathbb F_q^\times)^2\), the ordinary real convolution \(K\) has multiplier \(\chi(1-u)\), with \(\chi(0)=0\). Reversal uses \(-K\). Write \(k=Ke_0,\ x_0=0,\ 2x_{t+1}=x_t+K\phi_t\), where \(\phi_t(0)=a_t=\sqrt{4+r_t^2},\ r_t=x_t(0)\), and \(\phi_t(i)=|x_t(i)|\) elsewhere. Write \(\bar\phi_t=n^{-1}\sum_i\phi_t(i)\). In counting units the off-mark site work is
\[
 u_t(i)=k_i\{a_tx_t(i)-r_t|x_t(i)|\}-\bar\phi_t|x_t(i)|.
\]
For a fixed off-mark set \(R\), let \(y_i=nk_i\) and \(w_h(y)=\sum_{i\in R:y_i=y}\sum_{t<h}u_t(i)\). Thus \(S_h(R)=\sum_y w_h(y)\). On \(D=D_b=\{i\ne0:x_b(i)<0\}\), this is exactly the R314 sum of \(a_t\alpha_t-r_t\beta_t-Q_t\), with \(\alpha_t=\langle k,Dx_t\rangle,\ \beta_t=\langle k,D\phi_t\rangle,\ Q_t=\bar\phi_t\sum_{i\in D}\phi_t(i)\). Here and below a prefix uses the same terminal set. [R314 audited identities (7)-(10)](gpt-independent-audit-prime-signed-negative-work-314.md)

For integer \(L\ge1\), define
\[
 C_{h,L}(R)=\max_{\mathcal P}\left(\sum_{B\in\mathcal P}
                 \left[\sum_{y\in B} w_h(y)\right]_+^2\right)^{1/2},
 \qquad |B|\le L .
 \tag{1}
\]
The partition covers the distinct off-mark values. To evaluate the maximum, sort the positive \(w_h(y)\) in decreasing order and pack them in blocks of \(L\), with one possibly shorter block. Nonpositive values can be kept separately. Indeed, removing a negative value from a mixed block can only increase its positive part. The sum of the \(j\) largest positive block totals is at most the sum of the \(jL\) largest positive values, padded by zeros. The packed totals attain all these bounds, hence maximize the sum of squares by majorization. This permits arbitrary grouping across character orders.

I first ran the R296 control. At the three sizes its reversed-square hinge divided by \(T^{1/4}\) was \(1.2574,1.2951,1.3181\). Each of the other nine readings was below \(0.068\). For the marked work I used a second pass through each cold orbit after freezing \(D\). Reversal changes the signs of \(x_t,k,r_t\) together, so \(u_t(i)\) is identical sitewise and the reversed mask selects the strictly positive ordinary endpoint sites.

The mark and mean columns give \(\sum_{t<b}(a_t\alpha_t-r_t\beta_t)\) and \(\sum_{t<b}Q_t\). All work and norm columns are divided by \(\sqrt T\). The single-value column is \(\max_y[w_b(y)]_+/\sqrt T\), and \(C=C_{h,\lfloor\sqrt T\rfloor}(D)\). Each first crossing uses a strict \(+\sqrt T\) threshold at integer prefix length \(h\). A dash means no crossing through \(b\).

| Field | Side | \(T\) | Mark | Mean | \(S_b\) | Single value | \(C\) at \(b\) | First \(S_h\) | First \(C\) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 10009 | ordinary | 18 | 32.5289 | 31.8013 | 0.7276 | 0.0293 | 0.5935 | - | - |
| \(103^2\) | reversed | 18 | 32.6172 | 29.9318 | 2.6854 | 2.4772 | 2.6614 | 23 | 38 |
| 10009 | reversed | 18 | 32.5682 | 31.7541 | 0.8141 | 0.0317 | 0.6000 | - | - |
| \(103^2\) | ordinary | 18 | 32.5218 | 30.2064 | 2.3154 | 0.0661 | 0.9611 | 34 | - |
| 100049 | ordinary | 37 | 47.7973 | 47.2284 | 0.5689 | 0.0055 | 0.3394 | - | - |
| \(317^2\) | reversed | 37 | 47.7986 | 45.3716 | 2.4270 | 2.0249 | 2.1056 | 72 | 98 |
| 100049 | reversed | 37 | 47.7900 | 47.2308 | 0.5592 | 0.0055 | 0.3420 | - | - |
| \(317^2\) | ordinary | 37 | 47.7957 | 45.4786 | 2.3171 | 0.2506 | 0.5969 | 77 | - |
| 1032193 | ordinary | 81 | 71.4579 | 71.0800 | 0.3779 | 0.0008 | 0.1906 | - | - |
| \(1009^2\) | reversed | 80 | 71.0191 | 68.7733 | 2.2458 | 1.9468 | 1.9709 | 184 | 225 |
| 1032193 | reversed | 81 | 71.4556 | 71.0741 | 0.3816 | 0.0009 | 0.1909 | - | - |
| \(1009^2\) | ordinary | 80 | 70.9990 | 68.7854 | 2.2136 | 0.1084 | 0.2988 | 187 | - |

On the three reversed squares the largest positive level has ordinary \(nk_i=r\). The off-mark annihilator of \(\mathbb F_r^\times\) alone contributes \(2.1487,2.0249,1.9455\) in these units. It lies in that level by R312, and the checker measures its contribution separately so other sites of equal value are allowed. Primality distinguishes the multiplicity of a value, while orientation determines whether the terminal receiver captures the comb. The ordinary-square signed sums still exceed \(2\sqrt T\) at all three endpoints. [R312 comb identity](gpt-genuine-square-critical-comb-margin-312.md)

At the first reversed-square crossings of (1), the preceding and crossing readings were \(0.98561/1.02337,\ 0.98555/1.00351,\ 0.99806/1.00652\). A single level first crossed at \(h=41,102,227\). The maximum over all prefixes of \((S_h-\max_y[w_h(y)]_+)/\sqrt T\) was only \(0.6143,0.5245,0.3720\) or less on those same controls. The extra ordinary primes \(12289,65537,786433\) gave endpoint pairs \((S_b,C)/\sqrt T=(0.7153,0.5593),(0.6176,0.3552),(0.4039,0.1971)\).

The archive stores both cumulative pieces, their signed difference and (1) at every prefix for all 18 rows. It clusters numerical \(nk_i\) using adjacent sorted gaps within each existing group, successively at the sites \(ui\bmod n\) for the recorded units \(u\). Exact equality persists under each of these Galois permutations. Gap tolerances \(10^{-8},10^{-7},10^{-6}\) gave the same level counts, terminal block norms and crossing times. The largest raw discrepancy between the summed level works and the two separately accumulated pieces was below \(5.0\cdot10^{-13}\). The 24 normalized mark and mean endpoints shared with R314 agreed within \(1.5\cdot10^{-14}\). These are binary64 checks of rounded masks and numerical equality classes. Neither an exact classification of square sites nor a cofinal square lower bound follows from the replay. [Checker](paley-318-mark-minus-mean-check.py), [18 prefix traces](paley-318-mark-minus-mean-check.jsonl), [R314 archive](paley-314-prime-signed-work-check.jsonl)

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  coordination/drafts/round-296-square-order-control-check.py \
  --prime 10009 100049 1032193 --square 103 317 1009
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-318-mark-minus-mean-check.py | cmp - research/paley-318-mark-minus-mean-check.jsonl
~~~

## How often can one value occur on a prime?

Let \(M_p=\max_y\#\{i\ne0:y_i=y\}\), using exact algebraic equality in the chosen real embedding. Fix a physical character order \(e\mid n,\ e>1\). The \(\varphi(e)\) characters of order \(e\) form a single Galois orbit. Indeed the Fourier formula for \(nk_i\) has rational multiplier coefficients, and applying a cyclotomic automorphism raises the character to the corresponding unit power. The map from this orbit onto the conjugates of \(y_i\) is equivariant and surjective. Consequently each value in its image occurs exactly \(\varphi(e)/d_i\) times at this order, where \(d_i=[\mathbb Q(y_i):\mathbb Q]\).

Choose a lift of that character to \(\mathbb F_p^\times\), of order \(m\mid p-1\). Then \(e=m/(m,2)\) and \(m>2\). The R317 prime estimate gives
\[
 d_i\gg\frac{\varphi(m)^2}{m\,\tau(m)^2\log^2(2m)} .
\]
Its prime input is the mod-\(p\) test on conjugates of the lifted Jacobi sum. The binomial coefficient at exponent \(p-1\) survives for every upper-half unit. The audit supplies the reduction and the degree estimate. Since \(\varphi(e)\le\varphi(m)\) and \(m/\varphi(m)\le\tau(m)\), even a value shared across orders has multiplicity at most
\[
 M_p\ll \tau(n)\tau(p-1)^3\log^2(2p)=T^{o(1)}.                 \tag{2}
\]
Here \(\tau\) counts divisors. The sum over all physical orders in (2) matters since the blocks can mix them. There is no upper cutoff on \(d_i\). On \(q=r^2\), the level \(nk_i=r\) already has at least \((r-1)/2\) off-mark sites. This is an exact obstruction to (2) on squares. [R317 independent audit, prime degree and square obstruction](gpt-independent-audit-bulk-commutator-317.md)

## Work on each block

Write \(E_t=\|x_t\|_2^2,\ \mu_t=\sqrt n\,\bar\phi_t/2,\ \delta_t=x_{t+1}-x_t\). With \(J=\mathbf1\mathbf1^*/n\), \(K^2=I-J\) and \(\|\phi_t\|_2^2=E_t+4\). The midpoint identity gives \(E_h+\sum_{t<h}\|\delta_t\|_2^2=2\sum_{t<h}(1-\mu_t^2)\). Hence \(E_t\le2t\) and \(\sum_{t<h}\mu_t^2\le h\). The midpoint map is nonexpansive, so \(\|\delta_t\|_2\le\|\delta_0\|_2\le1\). The two-lift Jacobi bound gives \(\|k\|_\infty\le\sqrt q/n\), and by convolution \(\|K\phi_t\|_\infty\ll\mu_t\). From \(x_t=K\phi_t-2\delta_t\) it follows that \(\|x_t\|_\infty+a_t\ll 1+\mu_t\). [R314 audit, marked terms](gpt-independent-audit-prime-signed-negative-work-314.md)

Thus \(|u_t(i)|\ll(1+\mu_t)|x_t(i)|/\sqrt n\). Put \(v_h(i)=\sum_{t<h}u_t(i)\) on the bulk. The triangle inequality followed by Cauchy-Schwarz in time gives
\[
 \|v_h\|_2\ll\frac1{\sqrt n}
 \left(\sum_{t<h}(1+\mu_t)^2\right)^{1/2}
 \left(\sum_{t<h}E_t\right)^{1/2}\ll\frac{h^{3/2}}{\sqrt n},
 \qquad
 \|v_h\|_\infty\ll\frac{1}{\sqrt n}\sum_{t<h}(1+\mu_t)^2
 \ll\frac h{\sqrt n}.                                             \tag{3}
\]
For a block \(B\), the sites \(R_B=\{i\in R:y_i\in B\}\) number at most \(LM_p\) on primes. The sets \(R_B\) are disjoint. Applying Cauchy-Schwarz within each block and summing their squares gives, for every \(1\le h\le b\),
\[
 C_{h,L}(R)\le\sqrt{LM_p}\,\|v_h\|_2
       \ll \sqrt{LM_p}\,\frac{h^{3/2}}{\sqrt n}.                  \tag{4}
\]
Since \((T-1)^3<n\le T^3\), taking \(L=\lfloor\sqrt T\rfloor\) proves the stated \(T^{1/4+o(1)}\) bound. All constants are independent of the receiver, which may depend on the orbit, and of the partition, which may depend on the signed works. In fact (4) stays subcritical for \(L\le T^{1-\epsilon}\) at any fixed \(\epsilon>0\). The proof also applies to reversed primes.

## First unpaid signed term

For the actual \(D_b\), let \(A\) consist of the largest \(\lfloor T^{3/4}\rfloor\) positive \(w_b(y)\), taking all of them if fewer exist. From (2) and the sup norm in (3),
\[
 0\le\sum_{y\in A} w_b(y)\ll |A| M_p\,b/\sqrt n
       \le T^{1/4+o(1)} .
\]
The first unpaid term is \([\sum_{y\notin A}w_b(y)]_+\), retaining every negative level. Its subcriticality is equivalent on primes to the exported bound. The obstruction to concluding from (4) is that the number of remaining levels grows. On the ordinary primes in the table, summing only the positive individual levels gives \(6.179,\ 9.018,\ 13.154\) times \(\sqrt T\), even though the complete signed sums are below \(\sqrt T\). R314 (10) still includes both this signed mark-minus-mean work and the bulk commutator. There is no new upper payment for the signed crossing excess of R287 (7) and no registered branch closes. [R287 signed target](gpt-signed-high-component-crossings-287.md)

For the next test let \(c=\lfloor T^{2/5}\rfloor\) and \(s_t=\sum_{i\in D_b}u_t(i)\). The time sum through \(c\) costs \(O(c)\) since \(\sum_i|x_t(i)|\le2\sqrt n\,\mu_t\) and \(\sum_{t<c}\mu_t^2\le c\). Cauchy-Schwarz then gives
\[
 [S_b(D_b)]_+\le O(c)+\sqrt b\left(\sum_{c\le t<b}[s_t]_+^2\right)^{1/2}.
\]
The proposed test keeps cancellation across all Jacobi values at each time. It is sufficient for the exported bound and can fail through temporal oscillation even when the signed sum is small. Its raw late squared sums are \(0.551,0.345,0.215\) on the ordinary primes in the table and \(1.827,1.537,1.385\) on the reversed squares. These are binary64 readings only.

Proved. On ordinary primes, the positive block works in (1) have norm at most \(T^{1/4+o(1)}\) for any fixed off-mark receiver and up to \(\lfloor\sqrt T\rfloor\) Jacobi values per block. This is an unaudited diagnostic.  
Retired. The residual after deleting the largest positive level passes the reversed-square screen at every prefix. Prime multiplicity and receiver orientation distinguish the concentration that this deletion removes.  
Next question ranked first. On ordinary primes with the actual fixed \(D_b\), does \(\sum_{\lfloor T^{2/5}\rfloor\le t<4T}[s_t]_+^2=o(1)\)?
