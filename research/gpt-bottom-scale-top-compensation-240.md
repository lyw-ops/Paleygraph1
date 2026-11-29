# R240 Bottom-scale donor and compensation for the actual top piece

An energetic top piece of physical sign \(s\) receives its upper response from a same-sign donor whose amplitudes lie between fixed multiples of \(E/\sqrt n\). The transformed top piece has positive response on a portion of that donor and negative response on a disjoint set. The actual complementary factor must compensate the negative response there. Its counting energy pays for both the upper output and the negative response. [R240 mission](../coordination/missions/round-240/bottom-scale-top-compensation.md)

## The actual cuts and their operator bounds

Use the R238 positive-floor stationary family through eligible primes \(p\equiv1\pmod4\), with \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and \(t\in[t_*-1/8,t_*]\). The floor \(0<\tau=o(T^{-1/2})\) is fixed on each prime's interval. Write \(w=\delta Ku\), \(u=\Phi_\tau(w)\), \(\delta=\tanh t\), \(r=e^{-2t}\), \(E=\|w\|_2^2\), \(j=\mathbf1/\sqrt n\), \(g=\langle j,u\rangle/2\), and \(A_s=(u+sw)/2\). The root is coordinate \(0\). All norms are counting norms. On the stated critical-or-larger branch, \(E\asymp E_*\gtrsim\sqrt T\) and \(E=O(T)\) uniformly in width. We use \(r\asymp T^{-1}\), \(g,u_0=O(1)\), \(\|u\|_1=O(\sqrt n)\), \(\|u\|_2^2=E+O(1)\), and \(K^2=I-jj^{\mathsf T}\). [R236 stationary energy and trim](gpt-smoothed-high-sign-drift-236.md#a-prime-specific-upper-trim) · [R238 actual factors](gpt-same-sign-amplitude-transfer-238.md#actual-factors-and-cuts)

Set \(b=E/\sqrt n\), \(a=\lambda((1+E)/\sqrt p)^{1/4}\), and \(\eta=C_1((1+E)/\sqrt p)^{1/4}\), where \(C_1\) is the R236 upper-trim coefficient and \(0<\lambda<C_1\) is fixed. For fixed \(0<\epsilon<L\), split the actual retained bulk into the masks
\[
 \mathcal H=\{a\le |w|<\eta\},\qquad
 \mathcal C=\{Lb\le |w|<a\},\qquad
 \mathcal D=\{\epsilon b\le |w|<Lb\}.
\]
Every mask excludes the root. Since \(Lb/a\lesssim (L/\lambda)E^{3/4}p^{-3/8}=O_{L,\lambda}(p^{-1/8})\), the cuts are ordered throughout the stated energy range. With \(Q_B\) the coordinate projection onto \(B\), their cardinalities give
\[
 |\mathcal H|\lesssim\lambda^{-2}\sqrt{1+E}\,p^{1/4},\qquad
 |\mathcal C|\le\frac{n}{L^2E},\qquad
 |\mathcal H|=o(n/E).
\tag{1}
\]
The last ratio is \(O_\lambda(E\sqrt{1+E}\,p^{-3/4})=O_\lambda(p^{-1/4})\). The entry bound gives \(\|Q_{\mathcal H}KQ_{\mathcal H}\|_{2\to2}=O_\lambda(p^{-1/12})\). In R237 (1), put the two supported tests on \(\mathcal C\) and \(\mathcal H\) respectively, so that the latter cardinality is squared. This gives
\[
 \|Q_{\mathcal H}KQ_{\mathcal C}\|_{2\to2}
 \lesssim (L^2E)^{-1/4}+\lambda^{-1}L^{-1/2}.
\tag{2}
\]
Both operator bounds apply to arbitrary real supported rows, including the two physical sign restrictions. [R237 weighted bilinear bound](gpt-middle-band-bilinear-237.md#two-sided-bound-in-counting-norms)

## Positive transfer from the bottom scale

For \(s\in\{+1,-1\}\), write \(\mathcal H_s=\mathcal H\cap\{sw>0\}\), \(f=u\mathbf1_{\mathcal H_s}\), \(c_s=u\mathbf1_{\mathcal C\cap\{sw>0\}}\), and \(d=u\mathbf1_{\mathcal D\cap\{sw>0\}}\). These rows retain the actual activation weights. Put \(b_s=A_s-f-c_s-d\). The omitted low and high bulk have squared norms \(O(\epsilon E+\tau)\) and \(O(\sqrt{1+E}+\tau)\) by R236. The root has bounded norm. Since \(A_+A_-=\tau/n\) in the bulk, the difference there between \(A_s\) and \(u\mathbf1_{\{sw>0\}}\) has norm at most \(\sqrt\tau\). It follows that
\[
 \|b_s\|_2^2\lesssim\epsilon E+\sqrt{1+E}+1,
 \qquad \|Q_{\mathcal H}A_s-f\|_2\le\sqrt\tau.
\]
The exact sector relation \(P_{-s}A_s=rP_{-s}A_{-s}\) gives \(sKA_s=A_s-gj-2P_{-s}A_s\), with \(\|P_{-s}A_s\|_2=O(r\sqrt E)\). Restrict this identity to \(\mathcal H\) and use (2), the small upper self block, and \(\|K\|_{2\to2}\le1\). This yields
\[
 \boxed{\displaystyle
 \|Q_{\mathcal H}sKd-f\|_2
 \lesssim \left(\sqrt\epsilon+\lambda^{-1}L^{-1/2}
                  +(1+E)^{-1/4}+\lambda^{-2}p^{-1/12}\right)\sqrt E .}
\tag{3}
\]
Here \(L\ge1\), and \((L^2E)^{-1/4}\) is absorbed by the energy error on the growing branch. The other sign part of \(\mathcal H\) obeys the same error because \(f\) vanishes there. [R238 restricted transfer](gpt-same-sign-amplitude-transfer-238.md#restricted-transfer-and-donor-energy)

Assume \(A=\|f\|_2^2\ge c_0E\) at the width and sign under consideration, with fixed \(c_0>0\). Choose \(L\) large and \(\epsilon\) small in terms of \(\lambda,c_0\) before the prime limit. In particular (3) gives \(\langle f,sKd\rangle\ge A/2\) at every such width for sufficiently large primes. Thus this transfer uses only actual same-sign amplitudes between \(\epsilon E/\sqrt n\) and \(LE/\sqrt n\), with the two fixed cutoffs controlling its accuracy.

There is a positive response set inside this actual donor. Write \(F=sKf\). From R237 and (1), \(\|F\|_4^4\lesssim_\lambda E^3/n\), while \(\|F\|_2^2\le A\), \(\|d\|_2^2\lesssim E\), and \(\|d\|_1\lesssim\sqrt n\). The part of the positive pairing with \(0<F<\alpha b\) is \(O(\alpha E)\). The part with \(F>Mb\) is \(O_\lambda(E/M)\) by Cauchy–Schwarz and the fourth-moment bound. Since \(\langle F,d\rangle=\langle f,sKd\rangle\ge c_0E/2\), take fixed \(\alpha>0\) small and \(M\) large. The region \(\alpha b\le F\le Mb\) then carries positive pairing \(\gtrsim E\). Its cardinality is \(O(n/E)\) by \(\|F\|_2^2\le A\). Within it the part with \(0<d<\alpha' b\) costs \(O_{\alpha,M}(\alpha' E)\), and the part with \(d>M'b\) costs \(O_M(E/M')\) by \(\sum_{d>M'b}d_i\le\|d\|_2^2/(M'b)\). Choosing \(\alpha',M'\) in that order of dependence leaves a set of \(\asymp n/E\) coordinates on the actual donor with both \(F_i\asymp b\) and \(d_i\asymp b\) and total positive pairing \(\gtrsim E\). These coordinates have stationary physical sign \(s\). Their \(|w_i|\) are also comparable to \(b\), since \(|u_i-|w_i||\le 2\sqrt{\tau/n}=o(b)\) in the bulk.

## Negative response and exact compensation

Equation (3) gives \(\|d\|_2^2\asymp E\). For the effective supports \(R_f=\|f\|_1^2/A\) and \(R_d=\|d\|_1^2/\|d\|_2^2\), one has \(R_f\le|\mathcal H|=o(\sqrt p)\), \(R_d\lesssim_{c_0} n/E\), and \(R_f^2R_d\lesssim_{\lambda,c_0} p^{3/2}\). The normalized pairing \(\langle F,d\rangle/(\sqrt A\|d\|_2)\) is bounded below. The R239 cubic and fourth-moment proof applies to any real input row and nonnegative donor meeting these support and pairing hypotheses. Hölder with exponent four gives \(R_d\gtrsim n/E\), using the fourth-moment bound \(O_\lambda(E)\) for the normalized row \(\sqrt n F/\sqrt A\). The R239 negative response shell accordingly has \(\asymp n/E\) coordinates with \(-F_i\asymp b\), carrying \(\gtrsim E\) negative energy. It survives deleting \(o(n/E)\) coordinates, so (1) permits taking it outside the entire \(\mathcal H\) and the root. Its sign is the sign of the response \(F\). The sign of the original \(w\) there is unspecified. [R239 shell and support bound](gpt-signed-odd-donor-surplus-239.md#opposite-sign-energy-and-its-amplitude-band)

Let \(h=Q_{\mathcal H_s}A_s\) and \(v=A_s-h\ge0\), the genuine complementary input of the same factor. Then \(\|h-f\|_2\le\sqrt\tau\), and pointwise
\[
 sKv=A_s-F+e,
 \qquad e=-gj-2P_{-s}A_s+sK(f-h),\qquad
 \|e\|_2\lesssim 1+r\sqrt E+\sqrt\tau=O(1).
\tag{4}
\]
On the negative shell, \(A_s\ge0\) and \(-F_i\ge c b\) with fixed \(c>0\). At most \(O(b^{-2})=O(n/E^2)=o(n/E)\) coordinates have \(|e_i|>c b/2\). After deleting them the complementary response satisfies \((sKv)_i\ge c b/2\) at every remaining coordinate. On the disjoint high mask, (4) gives \(\|Q_{\mathcal H}sKv-f\|_2=o(\sqrt E)\), since \(\|Q_{\mathcal H}F\|_2\lesssim_\lambda p^{-1/12}\sqrt E\). This high-output estimate uses no central or donor cutoff error.

The energy lower bound can charge the entire negative output of \(F\) and the actual activation already present there. Put \(N=\{i\notin\mathcal H\cup\{0\}:F_i<0\}\). The two output masks are disjoint. The identity \(\|v\|_2^2=\|Kv\|_2^2+|\langle j,v\rangle|^2\) and (4) give
\[
 \|v\|_2^2\ge A+\|Q_N(A_s+F_-)\|_2^2-o(E),
 \qquad F_-=\max(-F,0).
\]
Indeed the high error is \(o(\sqrt E)\), and the error in squared norm on \(N\) is \(O(\sqrt E)\) since \(\|A_s\|_2+\|F\|_2=O(\sqrt E)\). The contribution of \(F_-^2\) omitted on \(\mathcal H\) is \(o(E)\) by the self block. Its contribution at the root is \(O(1)\) by the entry bound and \(\|f\|_1=O(\sqrt n)\). Expanding the nonnegative square proves the stronger disjoint-output bound
\[
 \boxed{\displaystyle
 \|v\|_2^2\ge A+\|F_-\|_2^2
             +2\langle Q_N A_s,F_-\rangle+\|Q_N A_s\|_2^2-o(E).}
\tag{5}
\]
In particular \(\|v\|_2^2\ge A+c'E-o(E)\) with \(c'>0\) depending on the fixed energetic top premise. As \(h\) and \(v\) have disjoint input supports and \(\|h\|_2^2=A+o(E)\), this also forces \(2A+c'E\le \|A_s\|_2^2+o(E)\). Equivalently the physical sign-\(s\) bulk energy on that width exceeds twice the top energy by a fixed relative amount, since the floor and root change the squared factor norm from that physical energy by \(O(1+\tau+\sqrt{\tau E})=o(E)\).

These conclusions are pointwise in the actual width and sign under the fixed energetic top hypothesis. They leave the lower-only case and the uniform signed balance of the retained energy unresolved. The paired ridge residual remains a separate sufficient route. The first credited tail and the subsequent ordered Jacobi pairing remain open. No numerical evidence is used.
