# Exterior warm recentering with its exact receiver correction

Post-dispatch calculation pending independent review. Use the exact R276 (11) masks, receiver, original timed \(V\) and the remaining threshold. For each nonempty receiver block put \(S_R=\operatorname{supp}w_R\),
\[
 y_R=\Gamma_R K w_R,\quad k_R=Q_-y_R,\quad
 a_R=\|w_R\|_\infty,\quad q_R=\mathbf1-w_R/a_R.
\]
Thus \(q_R\ge0\) and \(q_R=1\) on the whole exterior of the original hinge \(S=\operatorname{supp}v\). Define the block threshold
\[
 B_R=\langle\theta\mathbf1-KB+K[(1-\Gamma_R)u_2],w_R\rangle
        \ge \tfrac{\theta}{4}\|w_R\|_1 ,
\]
so \(\sum_R B_R=B_{\rm th}\) exactly. Empty blocks are omitted.

## The mean compensation contains a favorable quadratic term

For any choice of \(0\le m_R\le c_{\rm ext}\), where \(c_{\rm ext}\) is the mean of \(\Omega\) on \(S^c\), let \(\widetilde\Omega_R=\Omega-m_R q_R\). Since \(k_R\) is centered,
\[
 -\langle\Omega,k_R\rangle
   =-\langle\widetilde\Omega_R,k_R\rangle+\frac{m_R}{a_R}\langle w_R,k_R\rangle .
\]
Using \(Q_-=(I-jj^*-K)/2\), the precise receiver correction is
\[
 \frac{m_R}{a_R}\langle w_R,k_R\rangle
 =\frac{m_R}{2a_R}\langle w_R,\Gamma_RKw_R\rangle
  -\frac{m_R}{2a_R}\|\Gamma_R^{1/2}K w_R\|^2
  -\frac{m_R}{2a_R}(j^*w_R)(j^*y_R).                                \tag{1}
\]
The middle term is favorable for the desired upper bound, with its full quadratic energy. This uses the same original block on both sides of the quadratic term, even when the masks differ across blocks.

In the critical regime \(|S|=O_\eta(\sqrt n)\) and \(c_{\rm ext}=O_\eta(T^{-1/2})\), the latter by summing the warm one-step energy identity and using Cauchy–Schwarz on its means. Also \((j^*w_R)/a_R\le |S_R|/\sqrt n\) and \(|j^* y_R|\le\|w_R\|\le1\). Thus the sum of the last terms in (1) costs \(O_\eta(T^{-1/2})\). It is the compensation after using the actual receiver-shaped correction, not the mean from subtracting a constant on the exterior alone.

## Pricing the local term with an exact fraction of the threshold

Set \(\sigma_R=\sum_{i\in S_R}\Gamma_R(i)\). The genuine Paley entry bound gives
\[
 \frac{m_R}{2a_R}\big|\langle w_R,\Gamma_R K w_R\rangle\big|
 \le \frac{m_R L_K\sigma_R}{2\sqrt n}\|w_R\|_1.
\]
For a fixed \(0<\varepsilon<1\) one may take
\[
 m_R=\min\left\{c_{\rm ext},
          \frac{\varepsilon\theta\sqrt n}{2L_K\sigma_R}\right\},
\]
using \(m_R=c_{\rm ext}\) when \(\sigma_R=0\). This keeps
\[
 B'_R=B_R-\frac{m_R}{2a_R}\langle w_R,\Gamma_R K w_R\rangle
       \ \ge\ (1-\varepsilon)B_R.
\]
One may take the largest admissible reference using the actual signed local term. With
\(\lambda_R=(2a_R)^{-1}\langle w_R,\Gamma_R K w_R\rangle\), take
\[
 m_R=c_{\rm ext}
 \quad\hbox{if }c_{\rm ext}\lambda_R\le\varepsilon B_R,
 \qquad
 m_R=\varepsilon B_R/\lambda_R
 \quad\hbox{otherwise}.
\]
In particular a nonpositive \(\lambda_R\) allows full exterior centering and adds a favorable term to the original threshold. The flatness-based choice above gives an unconditional lower bound on this admissible reference.

In particular full exterior centering \(m_R=c_{\rm ext}\) uses \(o(B_R)\) of the threshold on any family of blocks with \(\sigma_R=o(\sqrt n)\) uniformly, since \(\eta\) is fixed. If a block is disjoint from its donor mask, it uses no threshold at all. The original \(V\) remains on the full hinge. The remaining projected warm field still uses every site with its signed coefficient.

Combining (1) with the exact net form of R276 (11) gives
\[
 \mathcal W_M
 =-\sum_R\langle\widetilde\Omega_R,k_R\rangle
 -\sum_R\frac{m_R}{2a_R}\|\Gamma_R^{1/2}K w_R\|^2
 -\sum_R B'_R-V+\langle u_0,y\rangle+O_\eta(T^{-1/2}).               \tag{2}
\]
Only the small constant-mode term was bounded absolutely in this identity. The exterior average is now removed fully on disjoint blocks and partially on blocks for which the local threshold price constrains the reference. A signed upper bound on the first term against the displayed nonnegative charges would settle the original comparison in the same order of limits. Its sign remains open.

## A smaller bound from the nested depth masks

At fixed \(M\), all masks \(J_R=\mathbf1_{\{h_0<|F|\le h_R\}}\) are nested in decreasing order of the receiver depth \(R\). The other multiplier \(\gamma\mathbf1_{\{W\le G^3|F|\}}\) is common to all blocks and lies in \([0,1]\). Hence each coordinate of \(y\), up to this scalar multiplier, is a prefix of the coordinate sums of the ordered rows \(K w_R\).

For \(N\) nonempty receiver blocks, pad the list to a power of two and split each prefix into at most one dyadic block at each scale. At a fixed scale the \(\ell^2\) norm of the pointwise maximum over the disjoint index blocks is at most
\[
 \left(\sum_{\text{blocks } B}
       \left\|K\sum_{R\in B} w_R\right\|^2\right)^{1/2}
 \le \left(\sum_R\|w_R\|^2\right)^{1/2}\le1 .
\]
This uses disjointness of the original receivers and \(\|K\|\le1\). Summation over scales gives the uniform improvements
\[
 \|y\|+\|k\|=O_\eta(G_2),\qquad
 |\langle u_0,y\rangle|\ll_\eta T^{1/4}G_2/G,\qquad
 G_2=\log(2+G),
\]
since \(N=O_\eta(G)\). The signed mean compensation in (1) was already smaller and does not need the new bound.

Here are two consequences for the current R277 exterior calculation. The donor union is contained in \(\{|F|>h_0\}\), of size \(O(M^6T^{5/2})\), and \(\|y\|_\infty=O_\eta(T^{-3/4})\) by flatness and the disjoint receiver sum. Duality with the genuine R275 fourth moment gives, for exterior sets \(D\) of size \(N_D\),
\[
 \|k_D\|\ll_\eta T^{-3/4}\sqrt{N_D}
  +G_2\left[\sqrt{N_D/n}
      +M^{3/2}\left(T^{-1/8}+\sqrt{N_D/T}\right)\right].
\]
Thus the R277 interpolating projection can delete an arbitrary exterior set of size up to \(T/G_2^4\), with the same signed exterior compensator, at \(O_{\eta,M}(T^{1/4}/G_2)\) cost. Indeed the principal compression of \(Q_-\) has a bounded inverse by entrywise flatness, the interpolant has norm \(O(\|k_D\|)\), and the complete exterior price is bounded by this norm times \(\|Q_-\Omega\|+\|\Omega_S\|=O(T^{1/4})\).

At \(N_D\le\sqrt n/G_2^4\), let \(U=A_b-A_a\) as in the full-endpoint relation. The same signed exterior price is
\[
 -2\langle U_D,k_D\rangle+O_\eta(T^{1/4}/G_2).
\]
The principal inverse differs from \(2I_D\) by \(O(G_2^{-4})\), multiplied by \(O(G_2)\) in the tested norm. The endpoint error is \(O((1+T^{1/16})G_2)\). Across the disjoint hinge, the interpolant obeys the flat bound \(O(\sqrt{N_D/n}\,\|k_D\|)\) pointwise, times \(\|\Omega_S\|_1=O_\eta(T)\) in the score. These estimates give the stated remainder. In particular any such set on which \(U_i\operatorname{sgn}k_i\ge-T^{-1/2}\) has a subcritical upper price.

For the R277 whole-exterior endpoint reduction, one may use the narrower middle interval
\[
          T^{-1}G_2^{-6}<|U|\le T^{-1/4}G_2^2
\]
with \(O_{\eta,M}(T^{1/4}/G_2)\) absolute error. The upper cutoff leaves at most \(O(T/G_2^4)\) discarded sites by the endpoint energy bound. For the lower cutoff \(h\), use the R275 prefix averaging estimate with \(q\asymp a(hT)^{2/3}\). Its norm costs \(O(T^{1/4}G_2^{-2})\), and the terminal shallow norm is smaller. Both prices are on the original tested \(k\). The exact hinge correction in the R277 exterior identity stays in the comparison, as do all warm and threshold charges.

## Finite spot checks

An in-memory extension of the frozen [R276 outward replay](../../research/paley-276-signed-depth-band-comparison-check.py) checked (1)–(2) using the original \(M=2,L=G^3\) masks on all seven finite inputs. With \(\varepsilon=1/4\) and the actual signed local coefficient, every nonempty block admitted the full exterior mean. At \(p=2069\), the quadratic and local sums had midpoints \(0.8133428673\) and \(-0.4124732165\), and the signed mean term before subtraction was \(-0.01241428287\). Both local and quadratic contributions were favorable there. The same replay checked nesting and reconstructed \(y\) coordinatewise from its prefix sums. These finite checks exercise the compensation, the cap and the mask ordering.
