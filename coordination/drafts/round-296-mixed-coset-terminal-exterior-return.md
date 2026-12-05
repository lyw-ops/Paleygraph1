# A prime gap on mixed coset covers forces signed exterior return

Use genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N=T^{1/4}\), and the original qualifying class with its two cold endpoints, actual receiver \(S\), and complete price. The prime limsup precedes \(M\to\infty\). Write \(m_0=n/\sqrt p\), \(Q_\pm=(I-J\pm K)/2\), and \(J\) for the counting-space constant projection. This extends the previous common-subgroup test to a bounded union of cosets of **different** subgroups. It also gives a signed consequence for the original physical sender. It awaits independent review. [Common-subgroup terminal comparison](round-296-square-control-transfer-audit.md#apply-the-prime-gap-to-a-nonnegative-uneven-terminal-restriction) · [R151 mixed-coset cap](../../research/ordinary-prime-coset-spread-151.md#a-rich-ratio-bound-for-mixed-cosets)

## Bounded unions of different cosets have a fixed signed deficit

Write \(Q=(\mathbb F_p^\times)^2\) for the multiplicative group in this section and \(G_{\rm cyc}=\widehat Q\) for the physical cyclic grid. The exact symbol is \(s(x)=\chi_p(1-x)\) on \(Q\), and the normalized kernel \(k(j)=m_0 K_{j0}\) has \(|k|\le1\). Let \(B=\bigcup_{j=1}^r C_j\subset G_{\rm cyc}\), with \(r\le r_0\) fixed and with each \(C_j\) a coset of a cyclic subgroup that may depend on \(j,p\). There are constants \(\gamma,c>0\) depending only on \(r_0\) such that, for \(|\,|B|/m_0-1\,|<\gamma\) and large \(p\), both signs obey
\[
 d_\sigma(B)=\frac1{|B|^2}\sum_{i,j\in B}
                 (1-\sigma k(i-j))\ \ge c .                          \tag{1}
\]

Suppose instead there is a sequence \(m=|B|\sim m_0\) and \(d_\sigma(B)\to0\), fixing \(\sigma\) and \(r\) after passing to a subsequence. Choose an anchor \(i_0\in B\) whose mean row deficit is no larger than \(d_\sigma(B)\). Define on \(Q\), extended by zero to \(\mathbb F_p\),
\[
 F(x)=m^{-1}\sum_{i\in B}(i-i_0)(x),\qquad
 |F|\le1,\qquad \|F\|^2=n/m\sim\sqrt p.
\]
There are two exact defect identities from the same normalized kernel. The compression of the additive Paley convolution \(\mathcal T\) to \(Q\) is diagonal with multiplier \(k\) in the multiplicative characters, and \(K\) has symbol \(s\). These give
\[
 \begin{aligned}
 \frac{\langle F,(I-\sigma\mathcal T)F\rangle}{\|F\|^2}
     &=\frac1m\sum_{i\in B}(1-\sigma k(i-i_0)),\\
 \frac{\sum_{x\in Q}(1-\sigma s(x))|F(x)|^2}{\|F\|^2}
     &=1-\frac m{m_0}(1-d_\sigma(B)).
 \end{aligned}                                                       \tag{2}
\]
Both tend to zero. [R20 derivations and normalization](../../research/parallel-rectangle-20.md#3-consequence-for-within-set-rectangles)

Apply inclusion–exclusion to \(\mathbf1_B\) on the physical grid. Each nonempty intersection \(C_I=\bigcap_{i\in I}C_i\) is a coset of the intersection of its subgroups. There are at most \(2^{r_0}-1\) terms. On a further subsequence each \(|C_I|/m\) has a limit. Drop terms with limit zero. The total counting \(\ell^2\) error in \(\mathbf1_B\) is at most \(\sum_{\mathrm{dropped}}\sqrt{|C_I|}=o(\sqrt m)\), so the corresponding relative \(\ell^2\) error in \(F\) is \(o(1)\). Every retained coset has size comparable to \(m\); its Fourier transform is supported on a multiplicative subgroup \(H_I\) of \(Q\) of size \(n/|C_I|\asymp\sqrt p\). Translating by the anchor adds a character factor to that transform and preserves its support. In particular, for \(D=\bigcup_{\mathrm{retained}}H_I\),
\[
                 \|\mathbf1_{Q\setminus D}F\|=o(\|F\|).
\]
The comparison constants for the sizes of the \(H_I\) are fixed along this subsequence. This handles both a negligible intersection of unrelated cosets and a large intersection of commensurate cosets.

Restrict \(F\) to \(D\), calling the result \(F_0\). The two deficits in (2) remain \(o(\|F\|^2)\) since the two forms are positive semidefinite and bounded by twice the squared norm. Choose \(v\) with \(\chi_p(v)=\sigma\), and set \(b(x)=\mathbf1_Q(x)F_0(1-vx)\). The affine change carries the first form to \(I-\mathcal T\). The mass discarded by \(\mathbf1_Q\) is \(o(\|F\|^2)\) by the second form, with at most one additional unit of squared mass at \(x=0\) from \(F_0(1)\). Thus \(|b|\le1\), \(\|b\|^2\sim\sqrt p\), and \(\langle b,(I-\mathcal T)b\rangle=o(\|b\|^2)\). Its support lies in \(Q\cap v^{-1}((1-D)\setminus\{0\})\). R151 gives a fixed positive Rayleigh gap for that support. It applies to the retained finitely many \(H_I\), including different subgroups, using Mit'kin's prime-field estimate. This is a contradiction. The subsequence argument proves uniform constants in (1) for the fixed \(r_0\). [R151 cap and size hypotheses](../../research/ordinary-prime-coset-spread-151.md#a-rich-ratio-bound-for-mixed-cosets) · [Mit'kin estimate, Lemma 2.1](https://arxiv.org/abs/1701.06192)

## A nonnegative terminal row has signed return outside the cover

Let \(v_B=\mathbf1_B/\sqrt m\). From (1), after reducing the size window, \(2\|Q_{-\sigma}v_B\|^2=1-\|Jv_B\|^2-\langle v_B,\sigma Kv_B\rangle\) has a fixed positive lower bound. The same lower bound up to fixed factors holds for **every** nonnegative \(f\) supported in \(B\):
\[
                           \|Q_{-\sigma}f\|\ge c_0\|f\|.               \tag{3}
\]
For a unit \(f\), if \(\langle f,v_B\rangle>1-\delta\) its squared distance from \(v_B\) is below \(2\delta\); otherwise flatness bounds \(\langle f,\sigma Kf\rangle\le(m/m_0)(1-\delta)^2\le1-\delta\). Choose fixed \(\delta\) small compared with the gap for \(v_B\), shrink the size window, and use \(\|Jf\|^2\le m/n=o(1)\). The proof works without knowledge of the depths inside each individual coset.

The estimate also holds on a physical set \(B'\) that differs from such a cover by at most \(\kappa m_0\) sites, for sufficiently small fixed \(\kappa\) depending on \(r_0\). Indeed the two normalized indicators are at distance \(O(\sqrt\kappa)\), and \(|B'|/m_0\) stays in the size window after starting with a slightly smaller window for \(B\). The two-case proof of (3) then gives a fixed gap on \(B'\) as well. Further, if a nonnegative unit row has squared mass at least \(1-\kappa\) on \(B'\), truncating to \(B'\) and restoring the tail loses at most \(\sqrt\kappa\) in the opposite-sector norm. These statements use a near-critical bound on the size of the cover itself.

On the genuine cold trajectory take \(f=\mathbf1_B A_b\), and let \(A_{\rm out}=\mathbf1_{B^c}A_b\). With \(\sigma=-1\), the exact signed return obeys
\[
 \begin{aligned}
 -\langle Kf,A_{\rm out}\rangle
  &=\langle f,(I+K)f\rangle-\langle f,(I+K)A_b\rangle\\
  &\ge 2c_0^2\|f\|^2-O\!\left((N^{-1}+\sqrt{m/n})\|f\|\right).
 \end{aligned}                                                       \tag{4}
\]
Here \(I+K=2Q_++J\), the true phase gives \(\|Q_+A_b\|=O(N^{-1})\), and the terminal energy identity gives \(\|JA_b\|=\mu_b=O(1)\). Therefore a decision-size core forces positive return through the **same physical exterior** in (4). If \(\|f\|\ge c_1N\), it suffices to keep exterior sites with \(c_2/T\le A_b(i)\le L/\sqrt T\), using small \(c_2>0\) and large \(L\) chosen at fixed \(c_1,r_0\). The lower clipping costs \(O(\sqrt{c_2}N\|f\|)\) by \(\sum A_b\ll\sqrt n\); the upper clipping costs \(O(N\|f\|/L)\) by terminal energy, \(\|Kf\|_\infty\ll T^{-3/4}\|f\|\), and \(\sum_{A_b>L/\sqrt T} A_b\ll T/L\). In particular the signed return has favorable exterior first mass \(\gtrsim T\), even after these two cuts. [True terminal phase and mean](../../research/gpt-independent-audit-276.md#cold-transport-and-the-warm-allocation)

## The same sign is forced in the actual common sender

Write \(U=A_b-A_{a_0}\) and use \(D=B\cap S\), with \(f=\mathbf1_DU\). This is nonnegative by the original receiver identity \(U_i=g_i+\theta+\Omega_i+[x_{a_0}(i)]_+\) on \(S\). If \(\|\mathbf1_B g\|\ge c_1N\), then \(\|f\|\ge c_1N\). Apply the exact pairing in (4) with \(A_b\) replaced by \(U\) and the exterior \(D^c\). The phase \(\|(I+K)U\|=o(N)\) follows from the actual early and late velocities and the two means. Consequence (3) is valid for \(f\) because \(D\subseteq B\). Thus
\[
 -\langle Kf,\mathbf1_{D^c} U\rangle
       \ge 2c_0^2\|f\|^2-o(N^2).                                     \tag{5}
\]
For this displacement, the same \(c_2/T\) lower aperture follows from the genuine joint lag clip estimate \(\|\mathbf1_{\{|U|\le c_2/T\}}U\|\ll c_2^{2/5}N+O(1)\). The upper aperture uses \(\|U\|=O(N)\) as above. The exterior here is outside the tested original receiving portion \(D\); it can include sites in \(B\setminus S\) and other original receivers. [Actual joint-lag first-norm estimate](round-296-price-weighted-receiver-first-norm.md#replace-the-two-state-samples-with-one-jointly-selected-physical-lag)

On this same aperture one can replace \(U\) in the exterior pairing by the compensated physical source \(\widetilde\psi=\psi-C_\pi+u_H\). Its actual counting error is \(O_\eta(N/M)+o_M(N)\); contraction costs \(O_\eta(N\|f\|/M)+o_M(N^2)\) even after restriction to these sites. The compensation shifts the row threshold by the exact signed response of \(C_\pi-u_H\). Thus (5) identifies a required main-scale signed return on the structured branch in the original priced comparison. An independent upper bound on the indicated exterior work by less than the margin in (5) would exclude that branch. Establishing the corresponding bounds on general prime profiles, or a structural reduction to a bounded collection of these covers, remains open. [Common-source restoration with the original price](round-296-common-sender-price-contrast.md#the-source-left-after-subtracting-the-common-correction)

## Finite replay

Run `.venv/bin/python -B coordination/drafts/round-296-mixed-coset-terminal-exterior-return-check.py`. The 1024-bit Arb replay constructs overlapping and disjoint pairs of distinct-subgroup cosets in the genuine \(p=181\) grid. It checks the inclusion–exclusion transforms, the exact overlap error, and both identities in (2) using additive and multiplicative character data. The actual cold terminal exterior works for the two covers are approximately \(0.13929\) and \(0.38368\). With the original receiving portions of one and two sites, the corresponding cold displacement works are approximately \(0.05504\) and \(0.14145\). The replay computes the finite phase corrections separately. The uniform analytical gap uses the R151 cap and the limiting cover argument. [Replay script](round-296-mixed-coset-terminal-exterior-return-check.py)
