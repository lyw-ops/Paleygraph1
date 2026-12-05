# Square-control scope and a prime gap for the centered comb

This note checks two specific parts of the Fable square-order comparison and connects its observed comb to a prior prime-field estimate. It does not serve as a round acceptance. The model is the genuine operator over \(\mathbb F_{r^2}\) with the sign reversed. The binary64 replay uses the original physical row statistic. [Fable route review](round-296-first-gate-route-review.md) · [Field-input ledger](round-296-discriminating-input-ledger.md) · [Square-order comparison](round-296-square-order-control.md)

## One place where the reverse sign changes an R287 hypothesis

For any eligible finite field of order \(q\), set \(n=(q-1)/2\), \(x=g_*^{2\xi}\), \(s(\xi)=\chi_q(1-x)\), and \(s_\epsilon=\epsilon s\) for the two sides \(\epsilon=\pm1\). For \(\xi\ne0,n/2\) there is the exact identity
\[
 s_\epsilon(\xi+n/2)s_\epsilon(\xi)=\epsilon\,s_\epsilon(2\xi).
                                                                    \tag{1}
\]
Indeed the left side is \(\chi_q((1+x)(1-x))\). R287 uses the \(\epsilon=+1\) instance, with \(s(hk)=s(2hk)=+1\), to obtain \(s(hk+n/2)=+1\). For the reverse side the same positive run instead gives \(s_-(hk+n/2)=-1\), for every such \(h,k\). Also \(s_-(n/2)=-1\) on squares since \(\chi_{r^2}(2)=1\). Parity is in the negative sector there. These changes are independent of the quality of any character-sum bound. [R287 parity-conditioned moment argument](../../research/gpt-signed-high-component-crossings-287.md#the-cost-within-a-class-and-the-signed-mean-that-survives)

For example, take a unit \(k\) in a positive run of length at least two. For the reverse side the counting-space test \(w_i=\cos(2\pi(k+n/2)i/n)\) is in the negative sector. The unconditioned moment at \(k\) vanishes, but the restriction to parity \(c\) has moment \((-1)^c n/4\) for \(n>4\). This is a test of the parity inference on the real reversed symbol. The physical R287 adjoint \(w'\) would need its own estimate of that coefficient.

The **count** of positive runs in R286 does extend to this reversed square control. Replace each factor \(1+\chi_q(1-X^h)\) by \(1-\chi_q(1-X^h)\) in the expansion. The absolute coefficients are unchanged. When the run length is below the characteristic, the primitive root of unity of order \(\max D\) in a nonempty subset \(D\) still witnesses the same non-power after each subgroup twist. The same root count, complete Weil bound, and Möbius inversion give \(\varphi(n)2^{-L}+O(2^{\omega(n)}L^2\sqrt q)\) on both sides. This validates one entry of the field-input ledger while identifying a separate signed algebraic input that must be handled in any square-side port. [R286 count and moment hypotheses](../../research/gpt-independent-audit-286.md#what-the-legendre-multiplier-supplies)

The observed hinge and row statistics thus supply a genuine dynamical control. The exact R287 scalar \(Z_{287}-P_M^*\), its adaptation to the reverse identity (1), and the inherited asymptotic activity and first-rectangle conditions remain separate checks. The share of the hinge's squared Fourier norm on bank frequencies is evidence about the hinge support. The signed bank score uses different probes and time weights and still needs direct evaluation. [Original transfer scope](../../research/gpt-independent-audit-287.md#receiver-and-donor-accounting)

## The square-side comb and an existing prime-only gap at its scale

On an order \(q=r^2\) take \(d=r-1\), \(m=n/d=(r+1)/2\), and let \(D=\{i:i\equiv0\bmod d\}\) on the physical cyclic grid. The comb has \(m\) sites including the mark and \(m-1\) off it. The nonzero Fourier coefficients of its centered indicator all represent \(\mathbb F_r^\times\setminus\{1\}\). They are all in the negative sector of \(K_-\). Therefore
\[
 K_-\mathbf1_D=-\mathbf1_D+d^{-1}\mathbf1,\qquad
 (K_-)_{D,D}=\frac{(r+1)I_m-r\mathbf1_m\mathbf1_m^*}{n}.         \tag{2}
\]
For the second identity the diagonal entry is \(1/n\). This follows by averaging \(-\chi_q(1-x)\) over the squares, using the two elementary quadratic sums. The row sum on \(D\) is \(-1+1/d\), equal to \(1/n-(m-1)r/n\). Every off-diagonal entry is at least \(-r/n\) by flatness, so every entry off the diagonal must attain that endpoint exactly. The centered comb also shows why the two terms of the available fourth-moment estimate do not conflict with the square data. For \(f=\mathbf1_D-d^{-1}\mathbf1\), \(K_-f=-f\); the ratio \(\|K_-f\|_4/[n^{-1/4}(\|f\|_2+q^{-1/8}\|f\|_1)]\) tends to \(1/\sqrt2\). Thus the first-norm term is necessary at this square-order scale. [Fable Fourier diagnostic](round-296-square-order-control.md#结果)

There is a precise prime-field comparison for this same shape already available from R20. Let \(p\equiv1\bmod4\) be prime, \(H\) be a multiplicative subgroup of the squares of order \(d\), and \(D\) be its cyclic annihilator or a translate thereof, of size \(m=n/d\). Write \(v_D=\mathbf1_D/\sqrt m\). For either sign \(\sigma\),
\[
 \frac{m_0}{m}\langle v_D,\sigma K v_D\rangle
       =\frac{\sigma}{\sqrt p}\sum_{x\in H}\chi_p(1-x),
       \qquad m_0=n/\sqrt p .
\]
This is the signed average of the normalized \(K\)-entries on the rectangle \(D\times D\), equivalently the flat Fourier average on \(H\). R20 gives a fixed positive deficit of this average from one for \(m/m_0\) in a fixed sufficiently small neighborhood of one. The proof uses the rich-intersection estimate on \(1-H\) derived from Mit'kin's prime-field bound. For comparison Hanson–Petridis directly precludes the exact monochromatic case once \(d(d-1)>n\); its exact clique bound alone gives no fixed lower bound on the fraction of wrong signs. [R20 prime gap](../../research/parallel-rectangle-20.md#3-consequence-for-within-set-rectangles) · [Mit'kin estimate, Lemma 2.1](https://arxiv.org/abs/1701.06192) · [Hanson–Petridis, Corollary 1.5](https://arxiv.org/abs/1905.09134)

Shrinking the neighborhood of \(d/\sqrt p=1\) by a fixed amount if needed gives constants \(\gamma,\epsilon>0\) such that for \(|d/\sqrt p-1|<\gamma\) and large prime \(p\),
\[
 \|Q^{(p)}_{-\sigma}(v_D-Jv_D)\|^2
    =\frac{\#\{x\in H\setminus\{1\}:s(x)=-\sigma\}}{d}
    \ge \epsilon .
                                                                    \tag{3}
\]
Indeed the number on the right is \((d-1-\sigma\sum_H s)/2\). The same statement holds for either choice of the physical Paley side by exchanging the sector names. In particular on a genuine cold prime trajectory the phase \(\|Q_+^{(p)}A_b\|=O(N^{-1})\) gives the actual terminal estimate
\[
 |\langle A_b,v_D\rangle|
    \le \sqrt{1-\epsilon}\,\|A_b\|+O(N^{-1})
                                                                    \tag{4}
\]
for the same range of \(D\). Decompose the pairing into the positive sector and its orthogonal complement and use (3) with \(\sigma=-1\). The square comb in (2) has zero leakage in that sector. Formula (4) controls correlation with a flat spatial comb. Arbitrary Fourier mode spans are invariant under \(K\), so the assertion for every approximately invariant subspace would already fail for the line spanned by the corresponding component of the terminal field. The next substantive link is a trajectory argument connecting a decision-size prime hinge to a structured concentration or marked forcing at this scale, with enough control of the exterior to use (3) or the earlier mixed-coset gap. The matrix identity and (4) leave general nonuniform shapes and the growing-energy branch open. [Original terminal phase](../../research/gpt-independent-audit-276.md) · [Earlier mixed-coset estimate](../../research/ordinary-prime-coset-spread-151.md)

## Apply the prime gap to a nonnegative, uneven terminal restriction

The flat restriction in (4) can be relaxed on a critical-size coset cover. Fix \(r_0\), and let \(U\) be a union of at most \(r_0\) cosets of one physical cyclic subgroup, with \(m=|U|\) in a sufficiently small fixed neighborhood of \(m_0=n/\sqrt p\). Use the rectangular deficit from R20 on the constant unit vector \(v_U=\mathbf1_U/\sqrt m\). Exactly as in (3), after shrinking the size neighborhood, this gives \(\|Q_{-\sigma}^{(p)}v_U\|^2\ge\epsilon(r_0)>0\). This step uses \(m/n=o(1)\) for the constant component.

For an arbitrary nonnegative unit vector \(f\) supported in \(U\), put \(a=\langle f,v_U\rangle=\|f\|_1/\sqrt m\). If \(a>1-\delta\), then \(\|f-v_U\|\le\sqrt{2\delta}\), so choose a fixed \(\delta\) sufficiently small compared with \(\epsilon(r_0)\) to obtain \(\|Q_{-\sigma}^{(p)} f\|\ge\sqrt{\epsilon(r_0)}/2\). If \(a\le1-\delta\), flatness gives
\[
 \langle f,\sigma K f\rangle
     \le \frac{\sqrt p}{n}\|f\|_1^2
     \le \frac{m}{m_0}(1-\delta)^2
     \le 1-\delta
\]
by shrinking the size neighborhood again. The identity \(2\|Q_{-\sigma}^{(p)}f\|^2=1-\|Jf\|^2-\langle f,\sigma Kf\rangle\) and \(\|Jf\|^2\le m/n\) now give the fixed gap in this case as well. Thus, uniformly in these covers and for either sign,
\[
 \|Q_{-\sigma}^{(p)} f\|\ge c(r_0)\|f\|\qquad
   (f\ge0,\ \operatorname{supp}f\subseteq U).                     \tag{5}
\]
This is a cone estimate for all physical depths on the cover. The proof extracts near-flatness only in the branch that could otherwise saturate the flatness bound. [R20 bounded-coset rectangular deficit](../../research/parallel-rectangle-20.md#3-consequence-for-within-set-rectangles)

Apply (5) with \(f=\mathbf1_U A_b\) and \(\sigma=-1\) on the actual cold prime trajectory. The terminal phase yields
\[
 \|\mathbf1_{U^c}A_b\|
     \ge c(r_0)\|\mathbf1_U A_b\|-O(N^{-1}).
                                                                    \tag{6}
\]
Indeed \(\|Q_+(\mathbf1_U A_b)\|\le\|Q_+A_b\|+\|\mathbf1_{U^c}A_b\|\). In particular if \(\|\mathbf1_U g\|\ge c_1 N\), then actual cold terminal depth outside this cover is also \(\gtrsim_{c_1,r_0}N\) since \(g\le A_b\). A single square-type near-critical support therefore cannot carry the whole cold negative factor on a prime trajectory. A route from (6) to the first gate needs to control the signed exterior transfer or establish a sharper structural alternative for the hinge. The bound applies to the critical size window specified above and a bounded number of cosets, with no assumption of nearly constant physical heights.

## Replays and the inherited norm-activity diagnostic

The Fable binary64 script reproduces the saved \(p=1032193\) positive-side row and the \(103^2,317^2,1009^2\) reverse-side rows, including \(b_{1/2}=0\) at \(M=16,64\). The squared hinge mass on the off-mark comb is approximately \(0.99995925,0.99998842,1\) on the three respective controls. The first two values indicate very small exterior mass rather than exact support.

Run `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B coordination/drafts/round-296-square-control-transfer-audit-check.py`. It checks (1) with integer multiplicative symbols on all three square orders and finds units \(59,169,23\) with positive runs of lengths \(3,4,4\), respectively. In each case the shifted frequency at the first clock of that run is negative. It checks (2) numerically with FFT and computes the original R272 norm-activity diagnostic with the frozen terminal slope, including its soft mark and the minus-on-ties convention. The normalized values \((b-a-1)\|\delta_b-A^T\delta_{3T}\|/N\) are

| Square reverse | Value | Nearby prime plus | Value |
| --- | ---: | --- | ---: |
| \(103^2\) | \(0.3535\) | \(10009\) | \(0.3761\) |
| \(317^2\) | \(0.2570\) | \(100049\) | \(0.2777\) |
| \(1009^2\) | \(0.1833\) | \(1032193\) | \(0.1839\) |

These values are binary64 at six finite field orders. They decrease on both sampled sides at comparable rates. The required asymptotic activity, matching signed activity, pre-\(3T\) drift, and first rectangle are still open in this comparison. [Original R272 norm test](../../research/gpt-signed-annulus-defect-pairing-272.md#the-actual-score-and-the-minimal-columns) · [Replay checker](round-296-square-control-transfer-audit-check.py)
