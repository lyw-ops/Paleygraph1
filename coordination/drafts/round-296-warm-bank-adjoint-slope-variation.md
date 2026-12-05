# Warm bank work on classes with changing quotient slopes

Use the genuine qualifying family, the whole periodic grids, the original R294 centered warm quotient and gathered injections, and the surviving recent sites after the R295 cuts. The two lag windows, physical warm states, class masks, signed spatial Gram and full pooled credit are those of R294–R295. This draft bounds part of the remaining signed work with the original adjoint. It awaits independent review. [Original centered quotient](../../research/gpt-independent-audit-294.md#centered-warm-evolution-and-the-new-estimates) · [Recent physical height estimate](../../research/gpt-independent-audit-295.md#what-r295-proves-about-recent-sites)

## The midpoint defect pays changes in the adjoint

Fix one nonempty-bank order and suppress its index temporarily. On its whole periodic grid with physical counting norm, let \(D_s=\operatorname{diag}d_{s,C}\) be the original centered quotient slope, \(\lambda_m=b'_m\), \(Q_s=K\lambda_{s+1}\), and
\[
 \lambda_s=b'_s+\tfrac12(\lambda_{s+1}+D_s Q_s),\qquad
 E_s=\lambda_{s+1}-D_sQ_s\quad(0\le s<m).
\]
Here \(b'_j=\Pi_e\widetilde b_j\) are from the two original windows and \(\sum_{j\le m}\|b'_j\|_2\le B_e\). Since \(K^2=I-J\) with \(J\) the constant projection, the exact energy identity for one homogeneous backward step \(A_s=(I+D_sK)/2\) is
\[
 \|u\|_2^2-\|A_su\|_2^2=
 \tfrac14\|u-D_sKu\|_2^2+
 \tfrac12\|\sqrt{I-D_s^2}\,Ku\|_2^2+\tfrac12\|Ju\|_2^2.                \tag{1}
\]
Apply (1) to the backward solve from each individual injection. Its squared defect, summed down to time zero, costs at most four times the squared injection norm. The time-space triangle inequality on the sum of these solves proves \((\sum_s\|E_s\|_2^2)^{1/2}\le2B_e\). The exact increment identity \(\lambda_s-\lambda_{s+1}=b'_s-E_s/2\) now gives
\[
 \left[\sum_{s<m}\|\lambda_s-\lambda_{s+1}\|_2^2\right]^{1/2}\le 2B_e .
                                                                         \tag{2}
\]
Applying \(K\) to the relevant increments gives the same bound for \(Q_{s+1}-Q_s\) over \(s<m-1\). The bound includes injection times and retains the full grid, including means created by \(D_s K\).

## Restrict the original probe on classes with time variation

Fix an integer \(J_*\ge1\) and \(0<\kappa\le2\). At a class-time \((s,C)\) select the cell if some \(t\in[0,m)\) with \(|s-t|\le J_*\) satisfies
\[
 |d_{t,C}-d_{s,C}|\ge\kappa .                                           \tag{3}
\]
The witnessing \(t\) may depend on \(s,C,e\). At a selected cell the exact identities \(D_sQ_s=\lambda_{s+1}-E_s\) and \(D_tQ_t=\lambda_{t+1}-E_t\) give
\[
 \kappa |Q_s(C)|
 \le |\lambda_{s+1}(C)-\lambda_{t+1}(C)|
       +|E_s(C)|+|E_t(C)|+|Q_s(C)-Q_t(C)|.
\]
For either increment term, its square is at most \(J_*\) times the sum of squared adjacent increments in the whole possible window of radius \(J_*\) at \(s\). Each increment occurs in at most \(2J_*+1\) windows. The squared defect at \(t\) is at most the sum of its squares in that window. Multiply by the class size \(n/e\) and sum, and then use (1)–(2). Writing \(\mathbf1_{\mathcal V_{e,s}}\) for the lifted mask of selected classes, this gives
\[
 \sum_{s<m}\|\mathbf1_{\mathcal V_{e,s}} Q_{e,s}\|_2^2
 \ll \kappa^{-2}(J_*+1)^2 B_e^2.                                       \tag{4}
\]
This uses the defect \(E_s\) even when \(1-d_{s,C}^2\) is extremely small or zero. For instance, at a class-time with \(|d_{s,C}|\ge 3/4\), a witness of the opposite sign or zero within the window satisfies (3) with \(\kappa=1/2\).

## Pay the surviving recent work on these cells

Let \(k\) be the actual number of retained bank orders, \(h=\lceil G\rceil\) the R295 physical lookback, \(D_*=\lfloor T/(k^2h^8G^4)\rfloor\), and \(N=T^{1/4}\). Sum the accepted physical bound R295 (5) from \(D_*\) through the retained interior time range. The already removed terminal strip stays removed, so \(\sum_s\|y_s\mathbf1_{\rm recent}\|_2^2\ll h^4D_*^{-1/2}\). The lifted class average of any nonnegative removed recent heights has the same squared bound by Jensen on each grid. This remains true for a decrement of the minimum after recomputing the two masses, since that decrement lies between zero and the total removed height on the class.

Sum (4) over orders with \(\sum_eB_e^2=O_M(1)\) and use space-time-order Cauchy–Schwarz. The total absolute work of all remaining recent sites in the selected cells, counting each order, is at most
\[
 O_M\!\left(\frac{J_*+1}{\kappa}\sqrt{k}\,h^2 D_*^{-1/4}\right).          \tag{5}
\]
The same bound holds for their original secant-weighted contribution to R295 (10), since the weights belong to \([0,1]\). Choose \(J_*=\lfloor \kappa N D_*^{1/4}/(G\sqrt{k}h^2)\rfloor\), of order \(\kappa\sqrt T/(kh^4G^2)\) when the argument of the floor diverges. Equation (5) is \(O_M(N/G)\) for fixed \(\kappa>0\), and also for \(\kappa=G^{-1}\) since \(k\le T^{o(1)}\) and \(h=\lceil G\rceil\). There is no occupancy cap on the cells paid here. Overlaps with the accepted R295 deletions can be charged only on the previously surviving sites. In particular with \(\kappa=G^{-1}\), combining the new deletion with the accepted \(1-d_{s,C}^2<D_*^{-1}\) restriction puts every surviving recent cell in the same sign and within \(G^{-1}+D_*^{-1}\) of that sign throughout the window, truncated at the original endpoints. The radius is \(T^{1/2-o(1)}\). There is no assertion about the density or occurrence of the selected cells in any infinite qualifying family.

The exact signed recent scalar now needs only the old survivors with \(|d_{t,C}-d_{s,C}|<\kappa\) throughout the original horizon within \(J_*\) of \(s\). The first gate still includes persistent work, the original gated warm debit and the signed comparison with \(L-e_J[\tau]-\sum_{s<b}w_s\). All estimates are at fixed sufficiently large \(M\), with the prime limit before \(M\to\infty\). [Original first gate and exact recent weights](../../research/gpt-signed-recent-warm-increments-295.md)

## Finite replay

In an exact two-class model with unit slopes and one inserted positive step among otherwise negative steps, the old slope loss is zero. The squared midpoint defect is \(8\), and the selected squared probe mass at radius one is \(4\). This verifies that (4) can apply even when the earlier slope-loss term vanishes everywhere.

The 1024-bit Arb replay on the genuine \(p=181\) warm trajectory uses the previously enlarged parity bank and its actual gathered tests. It recomputes the backward probe and matches the independent forward response within \(10^{-50}\), including the constant loss in (1). The summed squared midpoint defect is about \(0.00196438\). At illustrative \(\kappa=1/2\) and radius four there are six selected class-times, four at \(s\ge2\). The prescribed bank is empty in this finite control. The selected times in the enlarged bank illustrate the probe bound. [Replay script](round-296-warm-bank-adjoint-slope-variation-check.py)
