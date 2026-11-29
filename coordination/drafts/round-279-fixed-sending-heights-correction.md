# Pointwise upper sending-height payment

This is a correction and strengthening of the [fixed sending-height draft](round-279-fixed-sending-heights.md) under `cand:delayed-window-negative-tail`, pending independent review. It uses the same physical class, actual values of \(t_i,c_M,\rho_i\), whole debit and original shallow return.

For its high set \(E_>=\{j:s_j>B_1/(4\sqrt T)\}\), the deterministic height budget and genuine entry flatness already give, at every receiver \(i\),
\[
 \sum_{j\in E_>} |K_{ij}D_j|
 \le \frac{L_K}{\sqrt n}\frac{4\sqrt T}{B_1}\sum_j s_j|D_j|
 \ll \frac{1}{B_1\sqrt T}.
\]
This replaces the original high-set Hölder estimate by an absolute edge bound. It applies before or after any of the actual masks, the common mask or the old product cut, with arbitrary factors of modulus at most one. At fixed \(\eta\) it bounds the high set pointwise by \(O_\eta(B_1^{-1}\theta)\), hence the weighted high-set charge is \(O_\eta(B_1^{-1}\theta\|v\|_1)\). This is an error estimate and uses the original threshold unchanged in the score.

The lower cutoff is still paid in counting norm at \(O(T^{1/4}/B_1)\), and prime-limsup replacement of the depth masks by \(L\) still costs \(O_\eta(T^{1/4}/M)\). In the notation of the original draft, its (1) therefore strengthens to
\[
 \limsup_{p\to\infty}T^{-1/4}|\mathcal R_M-\mathcal P_{M,B_1}|
 \ll_\eta B_1^{-1}+M^{-1}.
\]
The choice \(B_1=M\) gives \(O_\eta(M^{-1/2})\) after division by the actual hinge slack. The sending-height band becomes \(M^{-3}/T<s_j\le M/(4\sqrt T)\). Its lower numerical cutoff equals \(h_0\) in the original mask, which still thresholds \(|F|\) separately. The retained signed product, its full charge and the original transfer hypotheses are those of the earlier draft. The signed estimate on the retained band is still open.

An in-memory extension of the frozen R278 checker repeated the exact signed decomposition with \(B_1=M\) and verified the pointwise flatness bound on all original receivers of its seven interval rows and the supplementary split at \(p=2069\), with \(M=1,2\). At \(p=97,M=2\), the signed high contribution, weighted absolute high contribution, and weighted flatness bound had midpoints \(0.03259809,0.10136811,0.15053859\), respectively. These are finite checks on the stated instances.
