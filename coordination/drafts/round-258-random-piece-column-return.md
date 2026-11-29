# Column returns on prime pieces without a common offset set

Coordinator calculation for the original D2 tail, pending independent review. Retain the genuine charged hinge \(H\), the terminal \(v\), its support \(S\), the warm slope \(M_t\), the original \(q_t\), and the full prefix, threshold and occupation of R257. Use \(n\asymp T^3\), counting norms, the prime circulant \(K\) with \(K^2=P\), and \(k=Ke_0\). In this note \(s=|S|\), \(L\) is an integer cap on the size of every piece, \(2\ll L=o(\sqrt n)\), and \(L\gg\log n\). A concrete choice is \(L=\lfloor \sqrt n/\log^2(2+T)\rfloor\). All calculations permit the full cold energy range \(E_b\le 8T\).

The result is one partition of the actual terminal support for which R257's leading local correction and a simultaneous complete mean-slope replacement on its entire column-parallel part have total error
\[
 O_\eta(1+T\sqrt{L/n})=o(T^{1/4}).
\]
The arithmetic error holds in the sum of absolute scalar errors over pieces and times, before adding their signed scores. No common small set of relative offsets is assumed. The resulting signed exterior retains every transverse term and the true distinct-column and mean-slope terms.

## Exact dependencies and a cap on the pieces

At time \(t\), write \(U=U_t\) for the linear map from an uncentered terminal vector to the true \(u_{t+1}\). It includes the initial centering, and \(\|U\|\le1\) by the actual backward midpoint inequality. Crucially, \(U\) is formed from the original unsplit forward trajectory. It is the same linear operator for every possible partition. Piece \(B\) uses \(U I_B I_B^*v\). With \(I_B\) the inclusion, let
\[
 G_B=I_B^* P I_B,\qquad
 \alpha_B=G_B^{-1}(U(1_Bv))_B,\qquad
 h^B=K I_B\alpha_B+r_B,\quad r_B\perp\operatorname{ran}(KI_B).
\]
On the support of any capped piece, \(G_B^{-1}=I+O(L/n)\) in operator norm. Write \(C_B=K_{BB}\), \(\ell=(I+M_t)k\,1_S\), \(\bar m=n^{-1}\operatorname{tr}M_t\), and \(A=K(M_t-\bar m I)K\). Throughout, \(\|A\|\le2,\ \|\ell\|_\infty\ll n^{-1/2},\ \|\ell\|\le2\|k_S\|\), \(\|v\|\le1\). The inherited all-offset multiplier includes the bound \(\|(\,A_{ii}\,)_{i}\|\ll1\) for the centered actual slope, since \(\|M_t-\bar m I\|_{\mathrm{Frob}}\le\sqrt n\). Only this diagonal bound and the operator norm of \(A\) are needed below.

If \(s\le L\), take one piece. All centered-return and leading-correction errors below then cost at most \(O(T\|k_S\|)\ll T\sqrt{L/n}\) directly. If \(s>L\), independently assign each element of \(S\) one of \(M=\lceil2s/L\rceil\) equally likely colors, once for the whole time window. Put \(\pi=1/M\). With probability \(1-o(1)\) all color sizes are at most \(L\), by the binomial overflow bound \(M e^{-cL}\). We only use local transfers on partitions in that good event. Because \(\pi s\le L/2\), \(\sqrt{\pi}\|k_S\|\ll\sqrt{L/n}\). This argument still permits the partition to be chosen after the actual terminal and the whole actual forward orbit are known.

## Leading local replacement on a suitable partition

For each time the exact local response is \(g_B=(I-M_{t,B} C_B)^{-1}\ell_B\). On a capped partition \(\|C_B\|\le L\sqrt p/n=o(1)\), so \(\|g_B-\ell_B\|\ll\|C_B\ell_B\|\). An expectation sharper than the deterministic cap price follows by conditioning on the color of \(i\):
\[
 {\bf E}\sum_B\|C_B\ell_B\|^2
 \ll(\pi^2+\pi s/n+n^{-2})\|\ell\|^2 .
\]
Indeed the \(i\)-summand contains \(K_{ii}\ell_i=-\ell_i/n\) and the sum over \(j\ne i\) contains independent Bernoulli \(\pi\) indicators after conditioning. Its conditional squared mean costs at most twice \(\ell_i^2/n^2+\pi^2 |(K_{SS}\ell)_i-K_{ii}\ell_i|^2\), and its variance is at most \(\pi\sum_j |K_{ij}\ell_j|^2\). Sum over \(i\) and use \(|K_{ij}|^2\ll1/n\). Multiply by \(q_t\), use disjointness of the terminal pieces and Cauchy against their norms \(\|1_Bv\|\), and sum in time. The expected absolute leading-replacement cost on the good event is \(O(T\sqrt{L/n})\).

## Absolute expected price for the centered coherent return

With the Gram inverse replaced by identity, the centered block return is the cubic mask sum
\[
 Y_B=\sum_{i,j,d\in S}\ell_i A_{ij}U_{jd}v_d\,1_B(i)1_B(j)1_B(d).
\]
The Gram replacement in the true block returns costs \(O((L/n)T\|k_S\|)\), using the bounded operator norm and \(\sum_B\|1_Bv\|^2\le1\). We prove for each time
\[
 {\bf E}\sum_B|Y_B|\ll n^{-1/2}+\sqrt{\pi}\|\ell\|.
 \tag{1}
\]
For this estimate one fixed color has independent indicators \(X_i\) with mean \(\pi\). Use \(X_i=\pi+\xi_i\), where the independent \(\xi_i\) are centered with variance at most \(\pi\), and monomials in distinct-index sets are orthogonal in probability \(L^2\). Collapse repeats using \(X_i^2=X_i\) before expanding. The bounds on sums of collapsed coefficients are as follows, with uniform constants:

| Terms | Full signed sum | \(L^2\) sum of one-index marginals | \(L^2\) sum of two-index marginals | Squared-modulus sum of coefficients |
| --- | --- | --- | --- | --- |
| Three distinct indices | \(O(\|\ell\|)\) | \(O(\|\ell\|^2)\) | \(O(\|\ell\|^2)\) | \(O(1/n)\) |
| Exactly two distinct indices | \(O(\|\ell\|)\) | \(O(\|\ell\|^2)\) | — | \(O(1/n)\) |

Here a squared \(L^2\) sum means the sum of squares of the marginals. The full unrestricted sum is \(\ell^TA_{SS}U_{SS}v\). The unrestricted one-index marginals are \(\ell_i(AUv)_i\), \((A^T\ell)_j(Uv)_j\), and \(v_d(U^TA^T\ell)_d\) with all indices in \(S\); their squared sums have the displayed bound. Each two-index marginal may use absolute sums in the third index. For indices \(i,j\), bound \(\sum_d|U_{jd}v_d|\le1\) and then use the row norms of \(A\). For \(j,d\), bound \(\sum_i|\ell_i A_{ij}|\ll\|\ell\|\) and use the column norms of \(U\). For \(i,d\), bound \(\sum_j|A_{ij}U_{jd}|\ll1\) and use \(\sum_i\ell_i^2\sum_dv_d^2\). The unrestricted squared-modulus sum is \(O(\|\ell\|_\infty^2)\) by column norm bounds.

The three families with exactly two equal labels are restrictions of \(\ell_i A_{ii}U_{id}v_d\), \(\ell_i A_{ij}U_{jj}v_j\), and \(\ell_i v_i A_{ij}U_{ji}\). Their row and column marginals obey the stated squared bounds by the operator norms and the diagonal bounds \(\sup|A_{ii}|\le2,\ \sup|U_{ii}|\le1\). In the last family the matrix with entries \(|A_{ij}U_{ji}|\) has both absolute row and column sums \(O(1)\) by Cauchy, which gives the same bound for both marginals. Their squared-modulus sums are \(O(\|\ell\|_\infty^2)\) by the row and column norms. Dropping repeated labels from unrestricted expressions subtracts sums of a bounded number of these marginals and triple-diagonal coefficients, preserving the above bounds. Grouping ordered tuples by the same unordered label set changes bounds by absolute constants only. The triple-diagonal absolute sum \(\sum_i|\ell_i A_{ii}U_{ii}v_i|\) is \(O(n^{-1/2})\) by Cauchy with the prime diagonal bound.

For a fixed color the three-distinct mean is \(O(\pi^3\|\ell\|)\). Its centered variance is \(O((\pi^5+\pi^4)\|\ell\|^2+\pi^3/n)\): the three contributions come from the one-, two-, and three-index \(\xi\)-monomials. The exactly-two-label mean and variance are \(O(\pi^2\|\ell\|)\) and \(O(\pi^3\|\ell\|^2+\pi^2/n)\), respectively. Taking means and square roots and summing over \(1/\pi\) colors gives (1), including the entire triple-diagonal absolute sum. In particular the true time-summed absolute centered correction costs \(O(T\sqrt{L/n})\) in expectation with the Gram error on valid caps. The absolute value can remain on each piece.

Select a single coloring with all caps and bounded sum of these two prices over the entire window. Such a coloring exists by the overflow probability and Markov's inequality applied to the sum of the two nonnegative error prices, one restricted to good caps. This does not impose probabilistic independence of the resulting pieces and their adjoints. All estimates used the common fixed operator \(U_t\) and the actual restriction \(U_t(1_Bv)\).

## Surviving signed expression

In the coherent correction, completion from \(F_B\) to the full intermediate index gives \(\bar m\langle\ell_B,G_B\alpha_B\rangle+\langle\ell_B,A_{BB}\alpha_B\rangle\). The omitted mark costs \(O_\eta(T\|k_S\|^2)\). The omitted \(B\) term costs \(O(L\sqrt p/n)\) times the leading-correction price already paid above: pair \(C_B\ell_B\) against \(M_B C_B\alpha_B\). This avoids the deterministic \(O(\rho^2\sqrt{E_b})\) bound when \(L\) approaches \(\sqrt n\). The first exterior parallel term completes to \(\langle[K((m-\bar m)k)]_B,\alpha_B\rangle\) where \(m=\operatorname{diag}M_t\). Its omitted \(B\) term \(\langle\ell_B,C_B\alpha_B\rangle\) uses the same paid price for \(C_B\ell_B\) by symmetry. Its constant and marked terms cost \(O_\eta(1+T/\sqrt n)\). The local transfer also keeps its R257 root and increment costs \(O_\eta(1)\) since the cap gives a bounded inverse.

The sum in the D2 comparison consequently uses, for every true piece and time, the two coherent scores
\[
 q_t\left(\langle[K((m-\bar m)k)]_B,\alpha_B\rangle+
                  \bar m\,\langle\ell_B,(u_{t+1}^B)_B\rangle\right)
\]
and the genuine transverse exterior pairing against \(r_B\), with its sign and the original first exterior plus leading correction. All original debit stays in the comparison, and \(F_B\) includes the other receiver pieces. Only the errors stated above have been removed. This allows general larger pieces, for example \(L\asymp \sqrt n/\log^2 T\), at a total error \(O_\eta(T^{1/4}/\log T+1)\), as compared to the smaller contiguous width in the prior candidate. It does not imply a bound on the transverse adjoint or the signed joint residual. A useful research follow-up would seek a coherent grouping or a prime cancellation of this transverse term whose correctness is preserved under the same signed comparison.
