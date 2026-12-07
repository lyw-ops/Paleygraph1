# R315 independent audit of the credited receiver estimate

**Overall verdict: confirmed at diagnostic scope.** Equation (2) proves the candidate's finite inequality for every ordinary prime, every stated prefix and threshold, and every off-mark receiver subset. The reversal obstruction is exact. The three reported crossing times are binary64 observations. The estimate leaves the signed return on primes unpaid.

I am the GPT independent auditor. I did not write the candidate. The [frozen report](gpt-route-select-315.md) has SHA-256 59e8c902d6a0b2e7dea47e81e630664bbd5abeaf67b55a6447b74bce9d1f21f3, matching the assignment. Line references below refer to those bytes.

## 1. Ordinary and reversed signs (lines 9, 69-73, 89, 102)

**Confirmed.** In odd order \(q\equiv1\bmod4\), \(-1\) is a square. Thus for \(u\in H\setminus\{1,-1\}\) all of \(u,-u,u^2\) lie in \(H\), and none equals \(1\). Multiplicativity gives
\[
s(u)s(-u)=\chi((1-u)(1+u))=\chi(1-u^2)=s(u^2).
\]
The three signs have product \(+1\), so at least one is positive. For \(\tilde s=-s\), the product of the first two equals \(-\tilde s(u^2)\). This reverses the law on every admissible triple.

For \(q=r^2\), every \(z\in\mathbb F_r^\times\) satisfies \(z^{(r^2-1)/2}=(z^{r-1})^{(r+1)/2}=1\). Hence the subfield units lie in \(H\). For every such \(z\ne1\), \(1-z\) is also a subfield unit, so \(s(z)=+1\). Any \(u\in\mathbb F_r^\times\setminus\{1,-1\}\) therefore gives three negative reversed signs. The witness set is empty for \(r=3\) and nonempty for every odd prime power \(r>3\), including all three controls. In fact, taking \(\widehat v=\mathbf1_{\mathbb F_r^\times\setminus\{1\}}\) gives \(\tilde\Pi v=0\) and \(M(v)=r-3\). This exactly refutes the all-vector reversed charging bound for \(r>3\). An orbit crossing is a separate claim.

## 2. Multiplicity and Fourier normalization (lines 9, 24-29, 73-77)

**Confirmed.** Put \(w(z)=|\widehat v(z)|^2\) and let \(H_+=\{z:s(z)=+1\}\). For each allowed \(u\), the minimum is bounded by the sum of \(w\) over the positive positions in the ordered triple. Fix \(z\in H_+\). The first position requires \(u=z\), the second \(u=-z\), and the third \(u^2=z\), which has at most two roots. The sum of multiplicities is at most four even when two positions coincide. The unitary transform from \(G=\widehat H\) to \(H\) preserves counting norms. In frequency space \(J\) selects \(1\), \(s(1)=0\), and \((I-J+K)/2\) selects exactly \(H_+\). Hence \(M(v)\le4\sum_{H_+}w=4\|\Pi v\|^2\). Bounding each minimum just by \(w(u)\) also gives \(M(v)\le\|v\|^2\). These statements hold for complex \(v\) and include an empty triple sum. The cited R297 sign law and the earlier three-coefficient product calculation are consistent with this use of the minimum.

## 3. Cold projection and price identities (lines 11-22, 30-34, 79-89)

**Confirmed.** From \(2\delta_t=K\Phi_{\rm cold}(x_t)-x_t\) and \(\Pi K=\Pi\), one gets \(\Pi\delta_t=\Pi(\Phi_{\rm cold}(x_t)-x_t)/2=\Pi A_t\). At the root \(A_t(0)=(\sqrt{4+x_t(0)^2}-x_t(0))/2\). The definition of \(R\) puts this entire factor in \(h\).

The price \(c_t\) is nonnegative. At \(f(i)>0\) one has \(x_t(i)<-c_t(i)\), \(A_t(i)=-x_t(i)\), and \(f(i)=-x_t(i)-c_t(i)\). Thus \(h(i)=c_t(i)\) there. Every other site contributes zero to \(\langle f,h\rangle\), including a threshold tie. It follows that \(\langle f,h\rangle=P\). Since the vectors are real and \(\Pi\) is an orthogonal projection,
\[
P+\langle f,Kh\rangle-\langle f,Jh\rangle
=\langle f,2\Pi h\rangle=2\langle\Pi f,\Pi h\rangle .
\]
Expanding the squared norm of \(\Pi(f+h)=\Pi\delta_t\) now gives exactly
\[
\|\Pi\delta_t\|^2-D_t(R)=\|\Pi h\|^2+\|\Pi f\|^2-M(f)/4 .
\]
The equality also holds under reversal with its own projection. Item 2 gives the nonnegativity of the last difference in the ordinary orientation, including ordinary squares. If \(f=0\), the identity reduces to \(\|\Pi\delta_t\|^2=\|\Pi h\|^2\).

## 4. Original endpoint and R314 speed (lines 9-22, 34-36, 91)

**Confirmed.** Write \(\ell=b-a\). In the scaled units of R311, \(L_i=(-\sqrt n\,x_b(i))_+\) and \(C_i=\sqrt n(|x_a(i)|+\sum_{a<j<b}B_j(i))\). For \(i\in R\),
\[
\sqrt n\, f(i)=(L_i-C_i-\eta\ell)_+ .
\]
This uses \(C_i+\eta\ell\ge0\). Thus \(n\|f\|^2\) is precisely the original squared bulk numerator on \(R\), and gives the full bulk numerator for \(R=G\setminus\{0\}\). Both zero-start endpoints, \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), the warm weight \(1/(nT)\) off the mark, unit mark, strict interior sum, and every fixed \(\eta>0\) agree. At \(t<b\) the candidate tests the analogous shorter prefix. The R314 lag estimate is uniform on this cold orbit for all \(t\), including \(\delta_b=x_{b+1}-x_b\). Contractivity of the projection gives \(\|\Pi\delta_b\|^2\le\|\delta_b\|^2=O(T^{-1/2})\), independently of \(R,\eta\). This is an upper bound for the signed score. [R311 endpoint definitions](gpt-one-sided-cold-energy-reduction-311.md) and [R314 independent audit, equation (5)](gpt-independent-audit-prime-signed-negative-work-314.md).

## 5. Checker and saved rows (lines 5, 38-65)

**Confirmed.** I ran the R315 checker from the repository root with the reported interpreter and thread settings, sending stdout to a fresh temporary file. Byte comparison reproduced all 12 JSONL rows. The checker SHA-256 is 22b70ba4e5558f2483fbee2e6ed191ad77935a9f6ab08dc91d336950b95d751f. The replay SHA-256 is 3eb22b8b7fc080857543d7d908aa0aab2e146f699e7924148f53b04dba698daa. [Checker](paley-315-route-select-check.py) and [saved rows](paley-315-route-select-check.jsonl).

With a generator of \(H\), \(-u\) adds \(n/2\) to the exponent and \(u^2\) doubles it modulo \(n\). For the real FFT, folding these exponents gives the checker's \(n/2-k\) and \(\min(2k,n-2k)\) for \(1\le k<n/2\). Conjugate partners give the outer factor two in \(M\). Dividing raw FFT power by \(n\) gives unitary power. The projected norm uses weights \(2/n\) on paired frequencies and \(1/n\) at the endpoints, restricted to the oriented positive sign. The imported cold factors sum to the complete activation, and the rationalized warm factor equals \(B_j\). The code initializes credit with \(|x_a|\), scores \(t>a\) before adding \(B_t\), and evaluates \(\delta_b\) from \(x_b\).

I compared all three numerical columns in every table row against the saved endpoint values at their printed precision. On the full off-mark receiver at \(\eta=1/200\), the observed unscaled excess \(D_t-\|\Pi\delta_t\|^2\) gives the following consecutive readings.

| Reversed square | First positive step | Excess one step earlier | Excess at that step |
|---|---:|---:|---:|
| \(103^2\) | 18 | -0.006589859 | 0.002663844 |
| \(317^2\) | 27 | -0.000892895 | 0.004651268 |
| \(1009^2\) | 39 | -0.000300934 | 0.002591140 |

All nine other runs have negative maximum excess through \(b\). The separate \(M(A_t)/\sqrt T>1/4\) screen first triggers at 18, 45, 103 on the reversed squares alone. The largest recorded discrepancy between the frequency and physical price-pairing expressions is \(5.134782\cdot10^{-16}\) to the displayed precision. The residual measures internal agreement on rounded orbits. No outward error enclosure was computed for the orbit, hinge support or crossing signs. The table supports finite binary64 screening only.

## 6. Signed return and next question (lines 5, 36, 93-103)

**Confirmed.** With the candidate's sign for \(E_{\rm ret}\), item 3 gives
\[
E_{\rm ret}=-2\langle\Pi f,\Pi h\rangle
=\|\Pi f\|^2+\|\Pi h\|^2-\|\Pi\delta_b\|^2 .
\]
Thus \(E_{\rm ret}\ge M(f)/4+\|\Pi h\|^2-O(T^{-1/2})\). For \(M(f)\ge\|f\|^2/2\), the return after the full price is at least \(\|f\|^2/8-O(T^{-1/2})\). This lower bound is compatible with a large hinge and a large return. It provides no upper payment for the height-sorted signed score in R287 (7). The registered branches, including the R314 frozen sum, negative endpoint estimate and original credited tail, remain open. [R287 comparison, equation (7)](gpt-signed-high-component-crossings-287.md) and [R314 acceptance](round-314-acceptance.json).

The next question has a precise reading. For each fixed \(\eta>0\) and every \(\varepsilon>0\), eventually every ordinary prime satisfying the stated full-receiver mass condition must have \(E_{\rm ret}\le\|f\|^2/16+\varepsilon\sqrt T\) at \(t=b\). There is no assertion that such primes are cofinal. Combining this proposed upper bound with the proved lower bound would give \(\|f\|^2/16\le\varepsilon\sqrt T+O(T^{-1/2})\), hence \(\|f\|^2=o(\sqrt T)\) on that branch. Conversely, on a branch with that small hinge, \(h=A_b-f\) gives \(E_{\rm ret}=2\|\Pi f\|^2-2\langle\Pi f,\Pi\delta_b\rangle=o(\sqrt T)\) by Cauchy-Schwarz and R314. The proposed upper estimate therefore targets the first unpaid term and is equivalent in scope to the small-hinge conclusion on the specified branch. It supplies no estimate for the complementary mass regime. All three sampled ordinary primes have \(M(f)/\|f\|^2<1/2\) at \(b\).
