# Square moments of the combined probe constrain cancellation in the warm bank

Use the genuine cold and warm zero starts, the original receiver \(S\), the complete R295 score, and the combined physical probe \(g=\sum_e I_e g_e\) in the retained negative exact-order spaces. Take the qualifying prime limit at fixed sufficiently large \(M\). This calculation tests the Paley spectral sectors of the sitewise square of the original probe. It bounds the common contribution to the positive and negative work without requiring a negative plateau or a cold amplitude cutoff. It awaits independent review. [Original signed occupation](round-296-warm-bank-block-contact-budget.md#use-the-true-warm-occupation-with-the-original-price-still-in-the-score) · [First gate](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Both probe signs use the same square moment

Let \(I=[a_0+1,m)=[l,r)\), \(h=r-l\asymp T\), \(H_i^{\rm occ}=\sum_{s\in I} C_s^y(i)\), \(\mathfrak m=\sum_{s\in I}\mu_s^y\), and \(d=y_r-y_l\). Write \(J_0\) for the projection onto constants and \(Q_+^0,Q_-^0\) for the genuine nonconstant sectors. The actual warm midpoint identity \(Q_-^0 C_s^y=-Q_-^0(y_{s+1}-y_s)\), summed at these same clocks, gives for any real site test \(w\)
\[
 \langle w,H^{\rm occ}\rangle
  =\frac{\mathfrak m}{\sqrt n}\sum_i w_i
   +\langle Q_+^0w,H^{\rm occ}\rangle-\langle Q_-^0w,d\rangle .             \tag{1}
\]
The marked recurrence and mean-square energy identity give \(\mathfrak m\asymp h\). The true endpoint norms and the late shift from \(b\) give \(\|d\|=O(N)\). The actual warm first mass on \(S\cup\{0\}\) over \(I\) is \(O_\eta(T)\), by the original hinge and the marked recurrence. These bounds concern the original clocks and do not depend on a class shape. [Mean lower bound](round-296-warm-bank-fejer-occupation-transfer.md#a-genuinely-negative-band-forces-nearby-positive-occupation-off-the-receiver) · [Receiver and mark estimate](round-296-warm-bank-block-contact-budget.md#use-the-true-warm-occupation-with-the-original-price-still-in-the-score)

Let \(B_g=\|g\|_\infty\) and suppose \(B_g>0\). Define
\[
 D_\pm=\sum_{i\in S^c\setminus\{0\}}[\pm g_i]_+ H_i^{\rm occ},
 \qquad A_g=\frac{\mathfrak m}{\sqrt n}\|g\|^2,\qquad
 C_g=\langle Q_+^0(g^2),H^{\rm occ}\rangle ,
\]
where \(g^2\) is a sitewise square. For both signs, \(2B_g[\pm g]_+\ge g^2\pm B_g g\) pointwise. Applying (1) to the right side and deducting the omitted occupation gives the simultaneous lower bounds
\[
 \boxed{\displaystyle
 D_\pm\ \ge\
 \frac{A_g+C_g-\langle Q_-^0(g^2\pm B_g g),d\rangle}{2B_g}
      -B_g\sum_{i\in S\cup\{0\}}H_i^{\rm occ}.}                            \tag{2}
\]
The linear part of the probe lies in \(Q_-^0\). Thus the same \(C_g\) enters both bounds and only the endpoint drift distinguishes their linear terms. In particular the drift contribution in each bound has magnitude at most \(\|g\|\,\|d\|\), by \(\|g^2\|\le B_g\|g\|\). The signed bank is the difference \(D_+-D_-\) up to the original \(O_M(1+N/G)\) error, and (1) also gives directly
\[
 |D_+-D_-|\le \|g\|\,\|d\|+B_g\sum_{i\in S\cup\{0\}}H_i^{\rm occ}.        \tag{3}
\]
For \(g=0\) both works vanish. The original receiver price, Gram and marked terms still enter the signed first gate.

## The positive sector of the square is the only extra term in this lower bound

Let \(K_g\) be the number of physical Fourier frequencies in \(g\). Fourier flatness gives \(B_g\le\sqrt{K_g/n}\|g\|\), and \(K_g\le T^{1/2+o(1)}\) for the prescribed bank. Thus \(B_g T=o(N\|g\|)\). For any fixed \(\zeta>0\), if \(C_g\ge-(1-\zeta)A_g\), equation (2) gives both \(D_+,D_-\gg_\zeta T\|g\|/\sqrt{K_g}\) at large primes. This scale is at least \(T^{3/4-o(1)}\|g\|\). Their difference is \(O_\eta(N\|g\|)\) by (3), so separate estimates of the two terms must retain their cancellation at relative scale \(O(N\sqrt{K_g}/T)\) to resolve the first gate. Conversely, if either \(D_\pm=o(T\|g\|/\sqrt{K_g})\) on a family with \(g\ne0\), (2) forces
\[
 C_g\le -(1-o(1))A_g .
\]
Indeed the drift and the omitted occupation in (2) are \(o(A_g/B_g)\) on the whole prescribed bank. This is a signed constraint on the same actual warm occupation before spatial masking.

A sufficient condition for the lower bound with fixed \(\zeta\) is
\[
 \min_i (Q_+^0(g^2))(i)\ge -(1-\zeta)\|g\|^2/n.
\]
It follows by multiplying by the genuine nonnegative occupation and using \(\sum_i H_i^{\rm occ}=\sqrt n\,\mathfrak m\). In particular the condition holds with \(\zeta=1\) if all nonzero sums of two Fourier indices in the support of \(g\) stay in the negative sector. This latter test applies on a genuine negative band when the combined probe fits into half its width. Squaring the combined probe, including cross terms from different retained orders, is essential for using (2) on the original signed bank.

## The common moment permits either sign at the critical drift scale

Suppose \(g\ne0\) and some cyclic translation sends \(g\) to \(-g\). For a fixed \(\alpha>0\) the two model occupation fields
\[
 \widetilde H_\pm=\frac{\mathfrak m}{\sqrt n}\mathbf1\ \pm\
                      \frac{\alpha N}{\|g\|}g
\]
are nonnegative at sufficiently large primes because \(N\sqrt{K_g}=o(\mathfrak m)\). They have the same total mass and zero positive-sector component. They satisfy (1) with synthetic drifts \(d_\pm=\mp\alpha Ng/\|g\|\), both of norm \(\alpha N\). The translation symmetry gives \(\langle g^2,g\rangle=\langle |g|,g\rangle=0\). Thus these fields have identical square moments and identical total absolute probe work, while their signed work is \(\pm\alpha N\|g\|\). The same sign difference survives omission of \(S\cup\{0\}\) at cost \(o(N\|g\|)\) on each field, since \(|S|\ll_\eta T^{3/2}\), each model occupation entry is \(O(T/\sqrt n)\), and \(B_gT=o(N\|g\|)\). This obstruction concerns the static moment and endpoint-norm constraints. The model occupations and drifts are freely chosen and carry no assertion about the midpoint recurrence or the complete price.

## Scope of the cold-tail criterion

Under the full negative-neighborhood premise of the cold-tail criterion, the earlier warm Fejér estimate already supplies \(\gg_\lambda h\sqrt n/q\) occupation outside \(S\cup\{0\}\) on exactly that neighborhood for \(h\asymp T\). The mark costs \(O(T)\). If \(g\le-\sigma\sqrt{q/n}\) throughout the neighborhood, this yields \(D_-\gg_{\lambda,\sigma} h/\sqrt q\) from those visits alone. In particular at \(q\asymp\sqrt T\) this direct lower bound is of order \(T^{3/4}\), with no cold-tail condition. The previous conditional \(T^{1/4}\) debit is weaker on this subclass. The reciprocal estimate can still be tested on partial or irregular negative sets where no entire neighborhood is covered and the warm spatial lower mass is unavailable. In the negative band, (2) can supply a direct bound for either sign even without a neighborhood, for example via the half-width support condition. [Cold-tail criterion](round-296-warm-bank-negative-class-tail-test.md#a-genuinely-negative-band-supplies-the-cold-first-norm) · [Warm neighborhood mass](round-296-warm-bank-fejer-occupation-transfer.md#a-genuinely-negative-band-forces-nearby-positive-occupation-off-the-receiver)

Neither a large common square moment nor a lower bound on a single sign settles the signed difference or the complete priced comparison. The genuine signed endpoint drift and the marked comparison remain the quantities to estimate jointly. [Full signed reassembly](round-296-full-marked-adjoint-reassembly.md#relation-to-the-actual-row-sender)

## Finite replay

On the genuine \(p=97\) trajectories the 1024-bit Arb replay uses the auxiliary order-eight negative band. For the fundamental cosine the square has zero positive-sector component. The measured negative and positive exterior works are about \(11.2429\) and \(7.84507\), and (2) gives lower bounds of about \(4.16109\) and \(4.33796\). Adding the second harmonic leaves the probe in the negative sector and produces a positive-sector square coupling of about \(-1.10831\). The same pairing identity and both inequalities hold. In both controls the signed exterior work is about \(-3.39779\). The auxiliary grid exceeds the prescribed order cutoff at this finite prime. Separately, the model pair on the genuine fundamental symbol uses the measured total occupation as its mass. It has identical square and absolute moments and signed works \(\pm0.707107\). [Replay script](round-296-warm-bank-probe-square-cancellation-check.py)
