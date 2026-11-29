# Receiver-priced quadratic test after the exact single-factor transfer

Post-dispatch calculation under `cand:delayed-window-negative-tail`, pending independent review. Use the hypotheses, original charge \(P_M^*=\sum_S v_i\pi_i\) with \(\pi_i=\beta_i+b_i-d_i^*\ge\theta/4\), and fixed-\(M\) prime limit of [R281 (10)](../../research/gpt-signed-even-bottom-overlap-281.md) and [R282](../../research/gpt-signed-retained-displacements-282.md). The receiver and its entire charge are held at the original values.

Use the actual sender \(\psi=\mathbf1_E m_0 U\) with the real time set and height band from R280. In particular \(\|\psi\|\ll T^{1/4}\), \(\|\psi\|_\infty\ll_M T^{-1/2}\) and \(\psi\) is even. Write \(Z=-K\psi\). The proof of R281 (10) **before** the projection, with \(D_E-U_E=o_{\eta,M}(T^{1/4})\), gives
\[
 \limsup_p T^{-1/4}|H+P_M^*-\langle v,Z\rangle|\ll_\eta M^{-1}.     \tag{1}
\]
The signed gate, edge and time errors entered before this equality. The shallow return is included there and paid as in R281. The square below uses a single Paley transform after making this linear comparison.

On any genuine \(H\ge\varepsilon T^{1/4}\) family let \(S_0=\{i\in S:r_i\le B_*T^{-1/4}\}\) as in R281 and keep the original charge of \(S\setminus S_0\). Since \(\|v\mathbf1_{S\setminus S_0}\|=O_{\eta,\varepsilon}(T^{-1/8})\) and \(\|Z\|\le\|\psi\|\), the tested flux on \(S_0\) exceeds \(P_M^*+(\varepsilon/2)T^{1/4}\) for sufficiently large fixed \(M\) and then sufficiently large primes on that family. Set \(\omega_i=\mathbf1_{S_0\cap\{Z_i>0\}}v_i/\pi_i\). The square expansion of R282 gives
\[
 \sum_i\omega_i Z_i^2\ge P_M^*+\varepsilon T^{1/4}                 \tag{2}
\]
with the exact slack and the original deep charge as in [the shallow square identity](round-282-synchronized-priced-donor-pairs.md). Here \(\|\omega\|_\infty=O_{\eta,\varepsilon}(1)\) and \(\sum_i\omega_i\le(4/\theta)\|v\|_1=O_\eta(T^{5/4})\). The sign selector is the actual \(Z_i>0\) of this formulation. It need not agree with the sign selector used in R282's double-factor quadratic test.

## Larger removal of donor separations

The square in (2) expands into genuine coefficients \(\omega_i\psi_h\psi_{h+d}K_{ih}K_{i,h+d}\). For each separation \(d\) the absolute sum is at most
\[
 \frac{L_K^2}{n}\sum_i\omega_i\sum_h|\psi_h\psi_{h+d}|
 \le \frac{L_K^2}{n}\|\psi\|^2\sum_i\omega_i=O_\eta(T^{-5/4}).       \tag{3}
\]
Thus any adaptive set of \(o(T^{3/2})\) donor separations, including the diagonal and short separations, can be removed with absolute price \(o(T^{1/4})\). In the nonremoved product one can center the receiver mask, replacing \(K\operatorname{diag}(\omega)K\) by \(K\operatorname{diag}(\omega-\bar\omega)K\). The discarded \(\bar\omega P\) term on the full square costs at most \(\bar\omega\|\psi\|^2=O(T^{-5/4})\). If centering after the separation deletion, zero is one of the discarded separations and the remaining mean entries are bounded by \(\bar\omega/n\); their absolute pairing is at most \(\bar\omega\|\psi\|_1^2/n\le\bar\omega\|\psi\|^2\). The retained signed sum must still exceed the exact \(P_M^*\) by positive decision-size margin on a failing family. An upper bound by \(P_M^*+o(T^{1/4})\) in the iterated sense suffices. The actual weight \(\omega\) depends on the transformed source, so an independent-mask estimate cannot be substituted for this test.

The same necessity holds at each synchronized lag of the [short endpoint window](round-282-synchronized-priced-donor-pairs.md), with \(\psi^{(k)}=\mathbf1_{E\cap R}m_0(x_{a-k}-x_{b-k})\) and with \(\omega\) held fixed from \(Z\). Indeed \(\|\psi^{(k)}-\psi\|=O_{\eta,M}(T^{1/12}G^2)=o(T^{1/8})\), and \(\sqrt\omega K\) is bounded in operator norm. The square-root version of (2), with \(P_M^*=O_\eta(T^{1/4})\), transfers a positive margin to each lag before the separation cut. Equation (3) applies uniformly to these lag sources. The cold negative-strip and warm floor sign controls are those of the [original endpoint-strip calculation](round-282-low-occupation-endpoint-strips.md).

## Finite check

An in-memory 1024-bit replay reconstructed \(\psi,Z,\pi,\omega\) from the actual R279 and R280 fields at \(p=53,97,181\) with \(M=2\), using all receiving sites in this finite identity. It verified the signed square expansion, the per-separation bound and the sum of every separation. Removing \(\{0,\pm1\}\), the squared observation, retained signed sum and exact charge at \(p=97\) had midpoints \(1.75598350,0.75842422,0.01101761\). This is a finite positive retained excess for the sufficient square test. It gives no asymptotic conclusion about the true hinge.
