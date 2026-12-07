# Independent audit of the R316 signed return

**Overall verdict: confirmed with correction at diagnostic scope.** Equations (1)-(4) hold with the stated quantifiers. At the critical scale the complement of \(S_b\) can be removed from the signed return. The high-branch upper bound remains open. Two numerical transcription or rounding corrections are recorded below. I recommend a different next question because the proposed cap on \(S_b\) is equivalent on this branch to the R315 cap, and the same three reversed squares already pass it.

I am the GPT independent auditor and did not write the candidate. Line references are to the [frozen R316 report](gpt-signed-return-316.md), SHA-256 \(\mathtt{5f036d5c7e9a1831a4cb451f66907c5691d8aa9bfa28677af3ddcd4fe868ead5}\). This is an independent agent assessment.

## 1. Mission choice and endpoint cap (lines 5-47, 122)

**Confirmed with correction.** At \(b=4T\), with the full off-mark receiver and \(\eta=1/200\), the reversed-square endpoints give the following readings. Here \(C=(E_{\rm ret}-\|f\|^2/16)/\sqrt T\).

| Field | \(M(f)/\|f\|^2\) | \(C\) | \(\|f\|/T^{1/4}\) |
|---|---:|---:|---:|
| \(103^2\) | 0.9743 | -0.066819 | 1.257367 |
| \(317^2\) | 0.9914 | -0.093640 | 1.295066 |
| \(1009^2\) | 0.9976 | -0.105041 | 1.318108 |

All three enter the high branch and pass the finite cap with zero additive allowance. The largest observed norm ratio rounds to **1.318** at three decimals. Line 23's 1.319 is a loose upper endpoint. All six prime endpoints, across the two orientations, have mass ratio below \(1/2\). These statements concern the sampled endpoints.

The replacement is legitimate under the [mission](../coordination/missions/round-316/signed-return-316.md). It asks one quantified localization question, equation (1) with a uniform bound for its remainder \(V_t\). The original cap by itself passes on the reversed squares, whereas (1) has positive excess there and bounds the part of the return that can be discarded on ordinary primes. This justifies a diagnostic partial answer. The R315 cap in combination with the ordinary lower bound remains a sufficient criterion. [R315 acceptance](round-315-acceptance.json)

## 2. Signed decomposition and price (lines 9-21, 31-36)

**Confirmed.** The price \(c_t\) is nonnegative. At each site with \(f(i)>0\), \(i\in R\), \(x_t(i)<-c_t(i)\), and \(A_t(i)=-x_t(i)\). Hence \(h(i)=c_t(i)\). Every other site has zero weight in \(\langle f,h\rangle\), including a threshold tie and the mark. The entire soft-mark factor stays in \(h\). Thus \(\langle f,h\rangle=P\) for arbitrary \(R\), including the empty set. Writing \(H_+=\{u:s(u)=+1\}\), the multiplier of \(2\Pi=I-J+K\) is two on \(H_+\) and zero elsewhere, including the trivial frequency. Unitary Plancherel gives
\[
 E_{\rm ret}=-\langle f,(I-J+K)h\rangle
 =-2\operatorname{Re}\sum_{u\in H_+}\overline{\widehat f(u)}\,\widehat h(u)
 =E_t(H_+).
\]
The identity term accounts for the price exactly once. Restricting \(f\) changes \(h=A_t-f\) in the same identity. [R315 audit, item 3](gpt-independent-audit-route-select-315.md)

## 3. Frequency inequalities (lines 25-43, 74-87)

**Confirmed.** Write \(F=\widehat f\). The envelope uses the full cold factor \(\widehat A_j\), including its mark. On \(H_+\), \(\widehat A_j=\widehat{\Pi A_j}=\widehat{\Pi\delta_j}\). The first equality is restriction to the projection's spectrum. The second follows from \(2\delta_j=K\Phi_{\rm cold}(x_j)-x_j\) and \(\Pi K=\Pi\). Only the positive modes enter \(V_t\).

For \(u\in S_t\), the inclusion of \(j=t\) gives \(|\widehat A_t(u)|\le W_t(u)<|F(u)|/L\). Expanding the signed summand as \(2|F|^2-2\operatorname{Re}(\overline F\widehat A_t)\) gives both bounds in (2). On \(H_+\setminus S_t\), including equality in the threshold test, the total power is at most \(L^2V_t\). For \(u\ne\pm1\), the ordinary product law \(s(u)s(-u)=s(u^2)\) ensures a positive position in each triple. Any positive mode occurs at most \(1+1+2\) times, including repeated positions. Thus \(M(f)/4\le\|\Pi f\|^2\). Splitting this norm and using the lower side of (2) on \(S_t\) proves (1), since \(L>1\).

This counting step also works for ordinary squares. Reversal changes the triple product to \(-1\). In a square field every subfield unit is a square, so \(u\in\mathbb F_r^\times\setminus\{\pm1\}\) has three negative reversed symbols. This witness set is nonempty for the tested \(r\). [R315 counting and reversal argument](gpt-independent-audit-route-select-315.md)

## 4. Block maximum and dyadic cover (lines 87-101)

**Confirmed.** Use the zero-start cold orbit, its unit soft mark, and counting norms throughout. In R314 (4) take lag one, so \(g_j=\delta_j\). The mean loss is nonnegative and the activation loss is nonnegative by coordinatewise 1-Lipschitz continuity, including at the mark. Telescoping from \(m\) through \(2m-1\) bounds the squared differences by \(\|\delta_m\|^2-\|\delta_{2m}\|^2\). R314 (5) gives \(\|\delta_j\|^2\ll(1+j)^{-1/2}\) uniformly on this orbit. These inputs apply to the actual cold velocities on the whole time interval, independently of the warm orbit and receiver. [R314 audit, equations (4) and (5)](gpt-independent-audit-prime-signed-negative-work-314.md)

Set \(d_j=\widehat{\Pi\delta_j}\). At each frequency, telescope \(|d_j(u)|^2\) up to a maximizing time in \([m,2m]\). Each absolute change is at most \((|d_{j+1}(u)|+|d_j(u)|)|d_{j+1}(u)-d_j(u)|\). Sum the nonnegative products over the full block and apply Cauchy-Schwarz in \((j,u)\). The triangle inequality in frequency gives the first squared factor at most \(\sum_j(\|d_{j+1}\|+\|d_j\|)^2=O(\sqrt m)\). Projection contraction, Plancherel and the telescoped lag estimate give the second squared factor \(O(m^{-1/2})\). Their square roots have product \(O(1)\), and the starting squared norm is \(O(m^{-1/2})\).

Starting the blocks at \(m=2^ka\) covers \([a,t]\) in \(O(1+\log(t/a))\) blocks since \(a\ge1\). The last block can end at \(t\), and shared endpoints only increase the sum of nonnegative maxima. Summing the bounds proves \(V_t\ll1+\log(t/a)\ll\log(2+T)\), including \(t<2a\).

## 5. Endpoint bounds and uniformity (lines 5, 103-121)

**Confirmed.** Put \(D=H_+\setminus S_b\) and \(Q=\sum_{u\in S_b}|F(u)|^2\). On \(D\), \(|F|\le LW_b\) and \(|\widehat h|\le(L+1)W_b\). Thus even the sum of the absolute signed summands on \(D\) is at most \(2L(L+1)V_b\). With \(b=4T\) and \(L=2T^{1/8}\) this is \(O(T^{1/4}\log(2+T))=o(\sqrt T)\), proving (3). Independently, \(\sum_D|F|^2\le L^2V_b\). Hence on the high branch
\[
 Q\ge M(f)/4-L^2V_b\ge\|f\|^2/8-O(T^{1/4}\log(2+T)),
\]
which proves (4). All constants come from the cold orbit and the choice of \(L\), uniformly over \(\eta>0\) and all off-mark \(R\). Equation (2) gives \(|E_b(S_b)-2Q|\le2Q/L\), also valid at \(Q=0\). In particular a high-branch sequence with \(\|f\|^2\ge c\sqrt T\) for fixed \(c>0\) must carry critical power on \(S_b\).

## 6. Checker, saved rows and printed table (lines 45-72)

**Confirmed with correction.** For the reversed prime \(1032193\), line 61's normalized left side is
\[
 \frac{6.869492904521465\cdot10^{-6}}{4\sqrt{81}}
 =1.908192473478185\cdot10^{-7}.
\]
The table should read **0.0000001908** in place of 0.0000001951. The other 47 endpoint entries across the four numerical columns agree with the saved values at the displayed precision. The correction leaves the crossing and branch classifications intact.

I replayed the checker from the repository root and compared its captured stdout directly with the saved file. All 12 rows matched byte for byte (10,883 bytes). The checker SHA-256 is `0a91221ef45dc1810881ffc5394ad697f102a07e32cdb0d990aee4aaa077e601`. The replay and saved JSONL both have SHA-256 `f97843995ee78921b361002ba35bdbb5435c16f7608e179dd4f7bde22a4f0f1a`.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-316-signed-return-check.py
~~~

The checker uses the oriented symbol in both orbit updates, the unit soft mark, warm off-mark weight \(1/(nT)\), and \(f(0)=0\). It initializes credit with \(|x_a|\), scores \(t\) before adding \(B_t\), and updates the Fourier maximum before scoring, starting at \(a\). The unnormalized FFT factors cancel in the threshold comparison. The signed sum and \(V_t\) use \(1/n\) at the self-conjugate frequencies and \(2/n\) for conjugate pairs. For exponent \(0<k<n/2\), the folded exponents of \(-u,u^2\) are \(n/2-k\) and \(\min(2k,n-2k)\). The factor two outside the minimum restores the conjugate triple. The physical evaluation uses the separate kernel, mean and full-price pairings.

Across 2,094 prefix evaluations the first positive excess of (1) occurs only for the reversed squares. The successive unscaled excesses are \((-0.019281,0.0003131)\) at steps \(29,30\), \((-0.005662,0.004384)\) at \(44,45\), and \((-0.002253,0.002911)\) at \(71,72\). Each other run has negative maximum excess. The largest recorded discrepancy between the physical and Fourier returns is \(5.342948306008566\cdot10^{-16}\). These binary64 summaries support the reported screen. The crossing signs have no outward error enclosure, and the ordinary-prime sample contains no high-branch endpoint. [Checker](paley-316-signed-return-check.py) and [saved rows](paley-316-signed-return-check.jsonl)

## 7. Classification and next question (lines 113-123)

**Confirmed with correction to the route ranking.** The localization is genuine. \(W_b\) takes a separate maximum in time for each frequency, yet the entire complementary return has an absolute subcritical budget. The proposed upper bound on the surviving frequencies makes no further reduction in the high-branch proof obligation.

Indeed, \(0\le f\le |x_b|\) pointwise and R314 (3) gives \(\|x_b\|^2\le2b\). The identity from item 2 gives
\[
 E_{\rm ret}=2\|\Pi f\|^2-2\operatorname{Re}\langle\Pi f,\Pi\delta_b\rangle.
\]
The cross term is \(O(\sqrt b\,b^{-1/4})=O(T^{1/4})\) by R314 (5). Also \(0\le\|\Pi f\|^2-Q\le L^2V_b\). Consequently \(E_{\rm ret}=2Q+O(T^{1/4}\log(2+T))\) uniformly. The R315 cap therefore corresponds directly to \(Q\le\|f\|^2/32+o(\sqrt T)\). The candidate's coefficient \(1/16\) is weaker, but (4) then forces \(\|f\|^2/16\le o(\sqrt T)\). Conversely a subcritical hinge gives \(Q=o(\sqrt T)\) and \(E_{\rm ret}=o(\sqrt T)\). For each fixed \(\eta\), the two proposed caps and the small-hinge conclusion are thus equivalent on the ordinary full-receiver high branch, including the possibility that this branch has no cofinal sequence.

The saved controls give a second reason to change direction. From (2), which works on \(S_b\) in either orientation, the three reversed-square endpoint readings bound \(Q\) above by \(E_b(S_b)/(2(1-1/L))\), respectively \(0.02176,0.004580,0.0003684\) rounded upward. Their respective \(\|f\|^2/16\) are about \(0.4192,0.6376,0.9712\). Thus even the proposed subset cap passes on these rounded controls. The orientation distinction in (1) comes from the inherited lower bound on positive power. There is no upper payment against the height-sorted signed numerator of R287 (7). Both receiver branches, the R314 signed combination, \(N_b=o(\sqrt T)\), and the original credited first tail remain open. [R315 audit, item 6](gpt-independent-audit-route-select-315.md) and [R287, equation (7)](gpt-signed-high-component-crossings-287.md)

**Recommendation for the next round.** Test whether \(\big[\sum_{j<b}C_j^{\rm bulk}\big]_+=o(\sqrt T)\) on the genuine ordinary primes, for the actual fixed terminal negative mask in R314 (7)-(10). This isolates the bulk cross-boundary commutator, whose kernel and mask can be studied directly. Its saved signed readings divided by \(\sqrt T\) are \(0.0478,-0.0083,0.0020\) on the three ordinary primes and \(1.6798,1.8303,1.8642\) on the corresponding reversed squares. These finite readings motivate testing the term. A proof would dispose of its positive contribution while leaving the leading marked difference and exact mean to estimate together. A critical positive subsequence would show that a joint cancellation is necessary for the R314 criterion. [R314 signed expansion](gpt-independent-audit-prime-signed-negative-work-314.md) and [R314 saved measurements](paley-314-prime-signed-work-check.jsonl)
