# Coarsening a prescribed seed partition of the actual receiver

Supplementary calculation during the R258 study, pending independent review. Use the original R258 orbit, terminal, slopes, weights and comparison. The calculation below preserves every seed group, pays the random-piece return and local correction, and bounds the part of the transverse cost that can be estimated by the squared response outside the matched column span.

Let \(\mathcal G\) be a fixed partition of \(S\). It may depend on the true time window, provided it is fixed before the coloring. Each seed \(G\) has size at most \(m\) and all within-seed differences belong to a common cyclic offset set \(\mathcal D_0\). Let \(L=o(\sqrt n)\), \(L/m\gg\log n\), and use \(M\ge\max(2,\lceil 2s/L\rceil)\) colors with \(M=O(n)\). Give each entire seed an independent uniform color, and set \(\pi=1/M\). A color piece \(B\) is the union of its seeds. All pieces have size at most \(L\) with probability \(1-o(1)\). In fact for the weighted sum of the seed indicators of one color, convexity gives \(e^{\lambda |G|/m}-1\le (|G|/m)(e^\lambda-1)\). At \(\lambda=\log 2\) the exponential bound for exceeding \(L\) is \(\exp(-(\log 2-1/2)L/m)\), since \(\pi s\le L/2\). Take the union over the colors.

## Response retained by inclusion of the seed column spans

At time \(t\) let \(h^D=KU_t(1_Dv)\), let \(\Pi_D\) be the orthogonal projection onto \(\operatorname{ran}(KI_D)\), and put \(r_D=(I-\Pi_D)h^D\) for a seed or any union of seeds. The adjoint \(U_t\) is the same true linear map for all such sets. Since each seed-column span is contained in its color-column span,
\[
 r_B=(I-\Pi_B)\sum_{G\subset B}r_G,
 \qquad
 \mathbf E\sum_B\|r_B\|^2
 \le (1-\pi)\sum_G\|r_G\|^2+\pi\big\|\sum_G r_G\big\|^2.
\]
The last assertion follows by expanding the squared norm of the sum of seed remainders for each color and using the collision probability \(\pi\) for distinct seeds. We have \(\|\sum_G r_G\|=O(1)\) uniformly in time. Indeed \(\|KU_tv\|\le1\), and the sum of the seed projections is \(K\sum_G I_G\alpha_G\), with \(\alpha_G=(I_G^*PI_G)^{-1}(U_t(1_Gv))_G\) and \(\sum_G\|\alpha_G\|^2\le (1-m/n)^{-2}\sum_G\|1_Gv\|^2\). Disjointness of the seed inputs and outputs is used in this last bound. For example, if \(\Lambda_0=\sum_tq_t^2\sum_G\|r_G\|^2\), the mean weighted squared remainder on the new color pieces is \(O(\Lambda_0+\pi T)\).

## Prices on the same coloring

Write \(A=K(M_t-\bar m I)K\), \(\ell=(I+M_t)k1_S\), and \(C_B=K_{BB}\). Conditional on the seed of each index taking its color, the other seed contributions to \(C_B\ell_B\) are independent. The deterministic contribution to its conditional mean is \(K_{GG}\ell_G\), of block norm at most \(O(m/\sqrt n)\|\ell_G\|\). The remaining conditional mean is bounded in the sum of squares over all indices by \(O(\pi^2)\|\ell\|^2\), by subtracting the block diagonal from \(K_{SS}\). The conditional variance summed over indices is at most \(\pi\sum_G\|K1_G\ell\|^2\le\pi\|\ell\|^2\). Hence the expected leading local replacement price restricted to valid caps is \(O(T(m/\sqrt n+\sqrt\pi)\|k_S\|)\), with the same argument for the interior exclusions as in the random-piece calculation.

For the centered coherent return, use the cubic on **seed** labels with coefficients \(c_{G,H,J}=\ell_G^*A_{GH}U_{HJ}v_J\). The Bernoulli expansion by distinct label sets applies. Here are marginal bounds needed after collapsing repeated labels. The unrestricted single-label marginals are the block analogues of \(\ell_i(AUv)_i\), \((A^*\ell)_j(Uv)_j\), and \(v_d(U^*A^*\ell)_d\), with all indices restricted to \(S\). Their squared sums are \(O(\|\ell\|^2)\). The unrestricted two-label marginals are
\[
 \ell_G^*A_{GH}(Uv)_H,\quad
 (A^*\ell)_H^*U_{HJ}v_J,\quad
 \ell_G^*(AU)_{GJ}v_J.
\]
The first squared sum is bounded using \(\sup_H\|(Uv)_H\|\le1\) and \(\sum_H\|A_{GH}^*\ell_G\|^2\le\|A\|^2\|\ell_G\|^2\). For the second use \(\sup_H\|(A^*\ell)_H\|\le\|A\|\|\ell\|\) and \(\sum_{H,J}\|U_{HJ}v_J\|^2\le1\). The third follows by applying the operator bound on \(AU\) to each \(1_Jv\) and using \(\sup_G\|\ell_G\|\le\|\ell\|\). The marginals for \(G=H\) or \(H=J\) use those same first-degree arguments with the block diagonal of \(A\) or \(U\), respectively. For \(G=J\), the marginal on \(G\) is \(\ell_G^*(AU)_{GG}v_G\). The marginal on \(H\) is bounded in squared sum by
\[
 \sum_H\left(\sum_G\|A_{GH}^*\ell_G\|^2\right)
        \left(\sum_G\|U_{HG}v_G\|^2\right)
 \le \|A\|^2\|\ell\|^2.
\]
Removing triple coincidences preserves these bounds. The repeated-label full signed sums are \(O(\|\ell\|)\) by the operator bounds, Cauchy on the diagonal compressions of \(AU\), and the same bound for triple coincidences using the block diagonals of \(A\) and \(U\). Removing repeats from unrestricted marginals leaves all one- and two-label squared bounds valid. For the coefficient squares over all ordered seed triples use
\[
 \sum_{G,H,J}|c_{G,H,J}|^2
 \le\Big(\max_G\|\ell_G\|^2\Big)\|A\|^2\sum_{H,J}\|U_{HJ}v_J\|^2=O(m/n).
\]
This bound applies to every equality pattern, and grouping by unordered labels costs only a bounded factor. The all-same labels add an absolute price \(O(\sqrt{|\mathcal D_0|m/n})\) by the inherited diagonal Hasse bounds on \(A\) and the contiguous-piece Cauchy argument with \((U_t(1_Gv))_G\). Thus the expected absolute price of the centered return over all colors at a fixed time is \(O(\sqrt\pi\|\ell\|+\sqrt{m/n}+\sqrt{|\mathcal D_0|m/n})\). Gram inversion costs \(O((L/n)T\|k_S\|)\) on valid caps as before.

Markov's inequality applied to the sum of the nonnegative normalized prices and weighted remainder, together with the cap event, selects one partition paying all these bounds up to absolute constant factors. In particular for seed intervals of length \(m=o(T^{3/4})\), and \(L=\lfloor\sqrt n/\log^2(2+T)\rfloor\), the combined local and centered-return price is subcritical. This uses \(\sqrt\pi\|k_S\|=O(\sqrt{L/n})\), \(\|k_S\|=O_\eta(T^{-1/2})\), and \(|\mathcal D_0|=O(m)\).

## Scope of the transverse estimate

The leading transverse correction with coefficient \(M_{F_B}K_{F_BB}\ell_B\) on this partition costs at most \(O(\sqrt T\,\|k_S\|\sqrt{\Lambda_0+\pi T})\) by Cauchy. The extra term from random mixing is therefore \(O(T\sqrt{L/n})\). The seed contribution is subcritical if the actual seed leakage satisfies \(\Lambda_0=o(T^{3/2}/E_b)\) on a positive energy branch, by \(\|k_S\|=O_\eta(\sqrt{E_b}/T)\). This argument supplies no such bound on the seed leakage. It also leaves the common first exterior coefficient paired with the signed sum of the transverse remainders. That contribution, the signed coherent returns and all original debit still occur in the first-tail comparison.
