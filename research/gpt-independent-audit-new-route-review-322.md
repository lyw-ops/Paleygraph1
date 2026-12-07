# R322 independent audit of the static Fourier LP route

**Recommendation: reject the proposed R323 proof assignment.** The restricted question (Q) follows from the within-set gap in R20. The restriction to coset packets enters at an essential step, and the project has no theorem placing near-optimal rows in that class. Record the exclusion as a proved structural diagnostic. The unrestricted fixed improvement and both sharp theta bounds remain open.

I reviewed the frozen R322 candidate in a separate GPT thread. The mathematical conclusions below use the statements in the cited sources. This is an agent audit. [Exported mission](../coordination/missions/round-322/new-route-review-322.md) and [frozen candidate](gpt-new-route-review-322.md)

## 1. Benchmark: confirmed

Write \(r=\sqrt p\), \(n=(p-1)/2\), \(D_\pm=\{x\in Q:\chi(1-x)=\pm1\}\), \(Q=(\mathbb F_p^\times)^2\), and \(d=|D_-|=n/2\). For \(L\) the negative of the least eigenvalue of the \(D_-\) adjacency, R198 gives \(H_p=nL/(d+L)\le r-1\). R200 proves \(\theta_+(p)<H_p\) at every eligible prime \(p\ge13\), with equality at \(5\). The degree-one spectral limit gives \(L/r\to1/2\) when combined with the Jacobi bound \(L\le(r+1)/2\). Hence \(H_p/r\to1\) and \(H_p/\sqrt n\to\sqrt2\). These limits describe the certificate. The finite strict inequality and R200's explicit additive gap give no fixed fractional saving. [R198](gpt-neighbourhood-projectors-198.md), [R200 acceptance](round-200-acceptance.json), and [Kunisky](https://arxiv.org/abs/2303.16475)

The best recorded leading upper coefficient for \(\theta_+\) is therefore \(1\) in units of \(\sqrt p\). The coefficient \(1/2\) is on the lower side, from \(\theta_+\theta_-=n\) and \(\theta_-\le r\). A proof that \(\limsup\theta_+(p)/\sqrt p<1\) through primes \(p\equiv1\bmod4\) would improve the project benchmark. The conjectured coefficient is \(1/\sqrt2\) in these units, or \(1\) in units of \(\sqrt n\). A clique bound cannot substitute for an upper bound on the ordinary theta relaxation. [R215 roadmap](../coordination/roadmaps/roadmap-v2-r215-review-2026-11-26.md)

## 2. Feasible rows: confirmed

With diagonal normalized to one, a real plus-feasible row has \(f=\sum_j w_j j\), \(w_{-j}=w_j\ge0\), \(\sum w_j=1\), \(f|_{D_-}=0\), and objective \(T=nw_0\). The case \(w_0=1\) would give \(f=1\) on the nonempty forbidden set. Thus \(\mu_j=w_j/(1-w_0)\) for \(j\ne0\) is defined. Its transform equals \(-w_0/(1-w_0)\) everywhere on \(D_-\), so \(V=0\) and \(B=-dw_0/[r(1-w_0)]\). If (Q) holds at \(e\) and this law belongs to \(\mathcal C_p(e)\), then \(B>-1/2+e\). In fact, writing \(a=(1-2e)r\) gives \(T/(1-T/n)<a\), hence \(T<a/(1+a/n)<(1-2e)r\). This uses only spectral positivity and the prescribed zero positions. [Ordinary Fourier LP](fourier.md) and [R200 equality criterion](gpt-hoffman-strictness-200.md)

## 3. The three estimates: confirmed for (Q) as stated

Negating (Q) gives \(e_i\downarrow0\), increasing eligible primes \(p_i\to\infty\), and laws in \(\mathcal C_{p_i}(e_i)\) with \(B\le-1/2+e_i\) and \(V<e_i\). Below all errors refer to this sequence. For \(j\ne0\) put \(b_j=\sum_{D_-}j(x)\) and \(k(j)=r^{-1}\sum_Q\chi(1-x)j(x)\), with the latter definition also at zero. The mask identity gives \(2b_j=-1-rk(j)\) off zero and \(|k(j)|\le1\) everywhere. In particular \(B\to-1/2\) and \(\sum_j\mu_j k(j)=-2B-1/r\to1\).

**Exceptional mass.** Let \(m\in[-1,1]\) be a median of \(g\) on \(D_-\), and \(\bar g=rB/d\) its mean there. Least squares at the mean gives
\[
\sum_{D_-}(g-\bar g)^2\le\sum_{D_-}(g-m)^2\le2rV,\qquad
d\bar g^2=O(1).
\]
Conjugation symmetry makes \(g=\sum_j\mu_j j\) real. Expanding \(\sum_{D_-}|g|^2\) gives diagonal \(d\sum_j\mu_j^2\). The absolute off-diagonal contribution is at most \((r+1)/2\) since the weights are nonnegative with total one. Thus \(\sum_j\mu_j^2=O(1/r)\). For any permitted decomposition, the exceptional submeasure is dominated by \(\mu\). Its mass on at most \(p^{1/3}\) characters is at most \(p^{1/6}\|\mu\|_2=O(p^{-1/12})\), including overlaps with packets.

**Off the union of periods.** Cyclicity gives one subgroup per divisor of \(n\), so the union \(U\) of all periods used has \(|U|\le(1+e)r\tau(n)=p^{1/2+o(1)}=o(d)\) as an upper bound. For \(S=D_-\setminus U\), any nontrivial character has \(|\sum_S j|\le(r+1)/2+|U|\). Consequently the exceptional submeasure contributes \(O(p^{-1/12})(O(r)+|U|)=o(r)\) to the signed sum on \(S\). This cancellation matters: bounding the exceptional mass times \(|S|\) would be too costly.

For \(A=H^\perp\), \(a_H=|A|=n/h\), the transform of a full coset packet \(\gamma A\) is \(\gamma(x)1_H(x)\) before symmetrization. A shifted packet vanishes on \(S\). A centered packet with the root removed has transform \((a_H1_H-1)/(a_H-1)\). Write \(t_H\) for its weight and \(c=\sum_Ht_H/(a_H-1)\). Thus \(\sum_Sg=-|S|c+o(r)\). On the other hand \(\sum_{D_-}|g-\bar g|\le2rV=o(r)\), by first centering at the median. Since \(|S|/d\to1\), \(\sum_Sg=|S|rB/d+o(r)\). Equating the two expressions yields \(dc=(1/2+o(1))r\).

**Packet weights and R20.** Uniformly for the permitted \(h\),
\[
\frac{d}{a_H-1}=\frac{h}{2(1-h/n)},\qquad
\sum_H t_H\,h/r=1+o(1).
\]
Since \(\sum_Ht_H\le1\) and \(h/r\le1+e\), the centered mass tends to one. For each fixed \(\delta>0\), its weight on \(h/r\le1-\delta\) tends to zero, by bounding the weighted sum above by \(1+e-(\delta+e)\sum_{h/r\le1-\delta}t_H\). Thus arbitrarily many different periods cause no loss of uniformity.

R20 section 3 with one coset and sign \(+\) gives fixed \(\eta,\epsilon>0\) and a prime threshold such that the within-set deficit is at least \(\epsilon\) when \(\big||A|/(n/r)-1\big|<\eta\). Here the ratio is \(r/h\), and \(j-i\) for a uniform pair in \(A^2\) is uniform on \(A\). Hence the **full centered** packet has mean \(k\) at most \(1-\epsilon\) in that window. The deleted-root mean differs by at most \(2/a_H=O(1/r)\), uniformly. A fixed sufficiently small neighborhood of \(h/r=1\) sits inside R20's window and carries mass \(1-o(1)\). Bounding \(k\le1\) on everything else gives \(\limsup\sum\mu_j k(j)\le1-\epsilon\), a contradiction. R20's unresolved rectangle between distinct cosets never enters. I found no separate R20 acceptance record in the checkout. The within-set theorem and its review history are documented in the original note and twentieth-pass ledger entry. [R20, sections 2-4](parallel-rectangle-20.md) and [ledger](ledger.md)

On these inputs a proof round confined to (Q) would be likely to succeed: the contradiction above supplies the qualitative existence of \(e,p_0\). It supplies no numerical \(e\), in particular no proof for \(e=.01\). The most delicate step is recovering the centered debit off \(U\) after deleting zero and controlling an exceptional law of arbitrary initial mass. It is also where an extension to general spectra loses its premise. The R20 constants need no strengthening for this application.

## 4. Four controls: replay confirmed, interpretation corrected

I ran the requested comparison from the repository root with pipeline failure propagation enabled. It exited zero with empty output. All 16 JSON lines matched byte for byte. The saved output SHA-256 is 87a1ac60a179bc65fe14349cd950cb8456a298630b38f54d4ce5c6726757b237. All table entries, including \(5^3\), round as printed. The three negative ordinary fixed-probe margins also agree. These are binary64 HiGHS results. [Checker](paley-322-new-route-review-check.py) and [saved rows](paley-322-new-route-review-check.jsonl)

The lower column minimizes over all symmetric laws. The upper column minimizes over packets plus one selected conjugacy orbit. These domains respectively contain and are contained in the proposed class at the tested orders. Both minimize dispersion **after averaging within the cells**. On \(D_-\) the cells are inversion orbits, where \(g\) is already constant, so this brackets the raw minimum numerically. On \(D_+\) Jensen's inequality gives \(V_{\rm cell}\le V_{\rm raw}\). The reversed entries bracket the cell statistic only. Their lower column also bounds the raw minimum from below. The upper column need not bound the raw minimum from above. The packet-only prime strips are empty in the saved runs, while adding the selected exceptional orbit makes each strip nonempty.

| Control | Audit verdict |
|---|---|
| Ordinary prime | **Confirmed for the restricted raw statistic** by section 3. At \(101,401,1009\) the unrestricted numerical lower readings at \(e=.01\) are \(0.4996,0.3251,0.3619\). The unrestricted asymptotic remains open. |
| Reversed prime | **Confirmed for the raw restricted analogue.** Use \(d'=n/2-1\), \(2b'_j=-1+rk(j)\) off zero, and sign \(-\) in R20. The same estimates force centered mass near \(h/r=1\) and contradict mean \(k\to-1\). The stronger cell-averaged pass remains a prediction here. At \(101\) its numerical interval starts at zero and ends at \(0.1397\), which decides neither the class minimum nor an eventual failure. |
| Ordinary square | **Confirmed exactly.** For \(q=r^2\) with odd prime \(r\), \(H=\mathbb F_r^\times\) has \(h=r-1\), \(a_H=(r+1)/2\), and \(D_-\cap H=\varnothing\). The deleted packet gives \(g=-2/(r-1)\) on \(D_-\), \(B=-(r+1)/(2r)\), and \(V=0\) for every trial \(e\). It is the off-root law of the feasible row \(1_H\), whose mass \(r-1\) attains \(\theta_+\). |
| Reversed square | **Confirmed as a prediction only.** The same packet has \(B=(r-1)/(2r)>0\) on physical \(D_+\), outside the adverse strip. Exact reversed plus optimum \((r+1)/2\) establishes compatibility with a gain for feasible rows. It gives no dispersion bound for every strip law. The four positive numerical lower readings concern the stronger cell statistic. Both classes of odd prime roots modulo four occur. |

The subfield computation proves which square orientation violates (Q), independently of the numerical optimizer. [Square-order witnesses](square-order-control.md)

## 5. Route judgment: proposed promotion refuted

The rules concern general receivers and require an audited result that pays a fixed fraction of R287 (7) or closes a registered branch. R322 also explicitly permits a different route to an **unrestricted** theta milestone. For that purpose, the structural assumption has moved to the Fourier probability being bounded. An arbitrary mixture over many cosets remains a structural hypothesis: the proof uses a common small spatial union outside which every packet is zero or constant. Neither the nonedge equations \(f|_{D_-}=0\) nor the near-edge identity \(\sum\mu k\to1\) supplies a known reduction to such a decomposition. R199 concerns sparse character extensions of a constructed opposite-side certificate and gives no inverse theorem for these probabilities. R217's finite intervals concern another restriction on constructed rows. Neither source covers the missing spectra. [R296 convergence rules](../coordination/drafts/round-296-convergence-rules.md), [R199](gpt-sparse-character-dual-199.md), and [R217 reassessment](../coordination/roadmaps/psd-fourier-reassessment-after-r217.md)

The control orientations also differ. The first-gate rules specify failure on the **reversed square** receiver. The static plus milestone has its exact obstruction on the **ordinary square** and predicts a reversed-square pass. That is the right obstruction for an independent direct attack on \(\theta_+\). It gives no payment of the first-gate signed term. I found no registered branch whose remaining obligation consists precisely of these packet mixtures. Proving (Q) excludes a family of genuine feasible competitors and is stronger than finite evidence. Under the convergence rules its status is a diagnostic with a structural hypothesis.

Removing the packet restriction from (Q) would yield a sufficient unrestricted dispersion estimate. The argument above offers no prime-field estimate for that larger domain, and restricting the minimizing laws also removes the justification for a single dual correction working against every frequency. The missing input is a theorem controlling *all* near-Hoffman competitors, either through a justified reduction to the excluded class or through an estimate on its complement. **Keep R323 proof work paused on this proposal.** No additional finite control can establish that coverage.
