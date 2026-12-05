# Pay the recent warm-bank work on small orders

Use the original R294–R295 warm quotient on every retained whole periodic grid, with its actual order count \(k\), both gathered windows, original heavy-class injections, signed Gram term, and pooled marked credit. Write \(N=T^{1/4}\), \(G=\log(2+T)\), \(h=\lceil G\rceil\), \(f=1/(nT)\), and \(D_*=\lfloor T/(k^2h^8G^4)\rfloor\). The empty bank needs no estimate. On the other cases \(1\le k\le T^{o(1)}\); take qualifying primes first at every sufficiently large fixed \(M\). This draft awaits independent review. [Exact warm quotient and original prices](../../research/gpt-independent-audit-294.md#centered-warm-evolution-and-the-new-estimates) · [R295 signed recent work](../../research/gpt-independent-audit-295.md#what-r295-proves-about-recent-sites)

## Change the quotient comparator at small class means

Write \(\mathcal A_e\) for the original period-\(e\) class averaging operator and \(z=\mathcal A_e y_s\) for the actual warm mean on a class. Put
\[
 t_0=|z|-\beta^{\rm sm},\qquad
 \beta^{\rm sm}=2\sqrt f-\mathcal A_e(\sqrt{y_s^2+4f}-|y_s|).
\]
Here \(\beta^{\rm sm}\in[0,2\sqrt f]\) is the scalar smoothing term. The original gated receiver debit uses its own definition and enters the same price as in R295.

Choose \(R=\max(3,N/(G\sqrt{k}))\). In the quotient step set \(\widetilde d=0\) on \(|z|\le R\sqrt f\); elsewhere use the original \(d=zt_0/\max(z^2,t_0^2)\). As \(R\ge3\), the latter branch has \(0<t_0\le |z|\) and \(\widetilde d=t_0/z\) with \(\operatorname{sgn}\widetilde d=\operatorname{sgn}z\). The new affine residual \(\widetilde r=t_0-\widetilde d z\) is zero outside the reset and satisfies \(|\widetilde r|\le R\sqrt f\) on the reset, where \(1-\widetilde d^2=1\). Thus the same physical class state has the exact step
\[
 z_{e,s+1}=\tfrac12(I+K\widetilde D_{e,s})z_{e,s}
           +\tfrac12 K(J_{e,s}+\widetilde r_{e,s}
                                    +a_s^w\mathcal A_e e_0),
\]
with the original raw minority source \(J_{e,s}=2(e/n)U_{e,s}\) and original marked term. Compute \(\widetilde Q_{e,s}=K\widetilde\lambda_{e,s+1}\) with the new homogeneous steps and exactly the original injections. The backward midpoint identity gives \(\|\widetilde Q_{e,s}\|_2\le B_e\), \(\sum_e B_e^2=O_M(1)\), and
\[
 \sum_{e,s}\|\sqrt{1-\widetilde D_{e,s}^{\,2}}\,
                         \widetilde Q_{e,s}\|_2^2=O_M(1).
\]
The new affine contribution is bounded by \(O_M(R\sqrt{k})=O_M(N/G)\) by Cauchy–Schwarz, since \(n m f=O(1)\). The original affine contribution is \(O_M(\sqrt k)\). Both direct quotient mark terms are \(O_M(\sqrt k\,T^{-1/4})\) by the same norm bound on the probes and \(\|\mathcal A_e e_0\|_2=\sqrt{e/n}\). The original and modified steps telescope to the same signed window pairing of the actual \(z_{e,s}\). Therefore
\[
 \sum_{e,s,C} Q_{e,s}(C)U_{e,s}(C)
  =\sum_{e,s,C}\widetilde Q_{e,s}(C)U_{e,s}(C)+O_M(N/G).             \tag{1}
\]
The transfer in (1) is for the complete signed bank. The modified probe is used on the persistent and recent portions together. The signed Gram, full receiver debit, and pooled marked total carry over with their original signs. [Original midpoint and affine accounting](../../research/gpt-independent-audit-294.md#centered-warm-evolution-and-the-new-estimates)

## On the low-loss cells, the smoothing term controls every recent height below the floor

The R294 growing-prefix endpoint bound still holds for the modified probe, using the new total affine price just proved. Use the original \(\ell=\lfloor N^2/(kG^2)\rfloor\). Positives on the original receiver for \(s>a_0\) and the original recent site caps can again be removed using only \(B_e\) and the actual trajectory. The R295 physical squared-height bound is independent of the quotient comparator. It pays all remaining recent work before \(D_*\), and the actual late speed pays the last \(2h\) times. On the remaining time range write
\[
 \mathscr H=\sum_s\|y_s\mathbf1_{\rm recent}\|_2^2
               \ll h^4D_*^{-1/2}.
\]
The proof of the R295 high-loss deletion uses only the quotient loss bound, so cells with \(\delta_{e,s,C}=1-\widetilde d_{e,s,C}^2\ge D_*^{-1}\) again cost \(O_M(N/G)\) for all their recent sites. In particular the reset cells are paid. On each remaining cell,
\[
 \beta^{\rm sm}\le \delta_{e,s,C}|z|,\qquad
 \mathcal A_e\min(|y_s|,\sqrt f)\le \tfrac43\beta^{\rm sm}.           \tag{2}
\]
The first inequality is \(1-(1-u)^2\ge u\) for \(u=\beta^{\rm sm}/|z|\in[0,1]\). For the second, the scalar \(2\sqrt f+r-\sqrt{r^2+4f}\) is at least \(3r/4\) for \(0\le r\le\sqrt f\), by the square-root tangent bound. It is increasing, so it is at least \(3\sqrt f/4\) for \(r\ge\sqrt f\). This uses the bulk-floor square root in the centered quotient, including at the marked coordinate before the separate mark correction.

Put
\[
 L=\frac{D_*}{k h^4G^2}=T^{1-o(1)}.
\]
On low-loss cells with \(|z|\le L\sqrt f\), the lifted recent mass below \(\sqrt f\), denoted \(a^{\rm lo}_{e,s}(C)\), is bounded by \((4/3)\delta_{e,s,C}|z|\) by (2). Dividing its square by \(\delta\) gives at most \(O(L\sqrt f\,|z|/D_*)\); if \(\delta=0\) this source is zero. Use \(\sum_s\|\mathcal A_e y_s\|_1\le\sum_s\|y_s\|_1=O(T\sqrt n)\) by the original warm energy identity. The sum of the divided squares over sites, clocks and orders is \(O(k L\sqrt T/D_*)\). Pairing the square-root loss with the modified probe therefore costs \(O_M(\sqrt{k L\sqrt T/D_*})=O_M(N/(h^2G))\) in absolute work.

For the recent sites above \(\sqrt f\), (2) instead bounds their fraction of each such cell by \((4/3)L/D_*\). Applying the R295 restricted-class Cauchy–Schwarz estimate gives absolute work \(O_M(\sqrt{k L/D_*}\, h^2 N)=O_M(N/G)\). Both bounds hold for recent secant weights in \([0,1]\). They also pay an actual change of the minority minimum after removing these sites, by its nonnegative change bounded by the sum of their magnitudes. Thus all recent heights on \(|z|\le L\sqrt f\) are paid on the modified bank, at \(O_M(N/G)\) in total, including the high-loss cells already paid. [R295 physical height and fractional occupation bounds](../../research/gpt-signed-recent-warm-increments-295.md#a-squared-height-estimate-uniform-in-the-number-of-recent-sites)

## Only larger orders and a small family of their classes can still carry recent work

The squared cold return estimate gives \(\sum_{s<b}|\mu_s^x-1|^2=O(N^{8/3})\). The genuine same-start cross-floor loss gives \(\sum_{s<b}|\mu_s^y-\mu_s^x|^2=O(1)\). Thus there are \(O(N^{8/3})\) warm clocks with \(\mu_s^y>2\). Their recent work on the surviving time interval costs \(O_M(\sqrt{k}\,N^{4/3}h^2D_*^{-1/4})=T^{1/12+o(1)}=o_M(N/G)\), by the uniform probe bound, Jensen on each grid, and \(\mathscr H\). The remaining cells have \(\mu_s^y\le2\), so \(\|y_s\|_1\le4\sqrt n\). Accordingly
\[
 |z(C)|\le4e/\sqrt n,\qquad
 \frac1e\#\{C:|z(C)|>L\sqrt f\}\le4\sqrt T/L.
\]
In particular **every recent site on an order \(e\le L/(4\sqrt T)=T^{1/2-o(1)}\)** can be removed in the modified signed comparison. On larger orders its retained recent sites need only be observed on the classes with \(|z(C)|>L\sqrt f\), at most a \(T^{-1/2+o(1)}\) fraction at a retained time. Since the original orders satisfy \(e\le\sqrt T\), at most \(4T/L=O(k^3h^{12}G^6)\) classes per order and time can still carry recent work. Their quotient slopes have the sign of the true class mean. [Cold return estimate](round-296-full-marked-warm-debit-cold-depth.md#the-cold-return-controls-the-interior-norm-and-the-budget-difference) · [Same-start mean loss](round-296-full-marked-common-sign-velocity.md#one-actual-coldwarm-loss-controls-both-time-traces)

Using (1), the total modified comparison after these payments differs from the accepted R295 signed expression by \(O_M(N/G)\), since both reductions preserve the full raw bank up to that scale. The two original lag legs, signed Gram and full price are still present. The remaining signed estimate includes the persistent work on every order, together with recent work on the large-imbalance classes of the larger orders.

## The remaining recent classes can be held fixed over long time blocks

Partition \([D_*,m)\) into consecutive blocks of length
\[
 J_*=\left\lfloor c L D_*^{1/4}/T^{3/4}\right\rfloor
           =T^{1/2-o(1)}
\]
for a sufficiently small fixed \(c>0\), with the last block shortened if needed. The per-clock change of any actual \(z_{e,s}(C)\) is bounded by \(O(\sqrt{e/n}\,D_*^{-1/4})\) using the late warm speed and the norm of the class indicator divided by its size. Over a block this is at most \(L\sqrt f/4\) by \(e\le\sqrt T\). Thus every class carrying recent work at a retained time has a strict fixed sign of \(z(C)\) through that block. It also has \(|z(C)|\ge 3L\sqrt f/4\) throughout. If a block carries any retained work, select one clock in it with \(\mu_s^y\le2\). The same first-norm estimate there bounds the **union** of the selected classes over the block by \(O(e\sqrt T/L)=O(k^3h^{12}G^6)\) on each order.

Let \(a_{e,s}\) be the retained lifted recent source with the actual secant weights of the modified comparison. Its full squared time-space norm summed over orders is \(O(kh^4D_*^{-1/2})\) by the physical height bound and Jensen. The original-injection modified adjoint has squared increments bounded by \(O_M(1)\), using the backward midpoint defect and the squared injection sum exactly as for the original slope. Replacing \(\widetilde Q_{e,s}\) by its block mean \(\overline Q_{e,B}\) on each block \(B\) costs \(O_M(J_* \sqrt{k} h^2D_*^{-1/4})=O_M(N/G)\), by the block variance bound from adjacent increments. Therefore the retained recent scalar can be replaced by
\[
 \sum_{e,B}\left\langle\overline Q_{e,B},
                  \sum_{s\in B}a_{e,s}\right\rangle
\]
within the existing error scale. For each order and block the second vector is supported on the same small list of classes with fixed true class-mean signs. This reduces the **recent** test to signed block pairings. The persistent work, the full price and the uniform upper sign still require a joint estimate. [Backward increment bound for the same injections](round-296-warm-bank-adjoint-slope-variation.md#the-midpoint-defect-pays-changes-in-the-adjoint)

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=181\) warm orbit with the earlier enlarged parity-bank injections. It resets 36 class-times in that example, including 34 with an original slope of opposite sign to the class mean. The signed raw bank changes from about \(-0.000263211260\) to \(-0.000266931743\). The affine and mark changes account exactly for the difference, with the same endpoint readout of about \(0.001352008481\). An additional scalar cell checks the retained sign and the two bounds in (2) outside the reset. The prescribed bank at this prime is empty, and the prime-uniform order and block estimates follow from the analytic argument. [Replay script](round-296-warm-bank-small-order-recent-payment-check.py)
