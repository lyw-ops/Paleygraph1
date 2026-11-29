# A prime moment bound for deleting positive-visit receiver sites

Post-dispatch supplement to R260, pending independent review. Keep the exact cold \(x_t\), the exact warm occupation, the original threshold and all other terms in the charged hinge \(g\). Write \(E_b=\|x_b\|^2\), \(G=\log(2+T)\), and \(S=\operatorname{supp}g\). We bound the hinge mass of *any* set of exceptional receiver columns \(U\subseteq S\), including those with a positive cold visit anywhere in the charged window.

Put \(A=(\phi_b^0-x_b)/2\), the actual outgoing cold negative activation including the root, and \(\mu=\langle \mathbf1/\sqrt n,A\rangle\). Then \(A\ge0\), \(g\le A\), \(\|A\|\le\sqrt{E_b+2}\), and \(\|A\|_1=\mu\sqrt n\). The old cold late-speed bound \(\|x_{b+1}-x_b\|=O(T^{-1/4})\) applies at the outgoing step. With \(\Pi_+=(P+K)/2\), the exact sector update gives \(\Pi_+A=\Pi_+(x_{b+1}-x_b)\). The cold one-step energy identity gives \(\mu^2=1-\langle x_b,x_{b+1}-x_b\rangle-\|x_{b+1}-x_b\|^2\). In particular \(\mu=O(1)\) at \(E_b=O(\sqrt T)\). The same-floor mean argument of R259 gives \(\mu=O(G)\) without the critical-energy hypothesis.

## Fixed even moments of the true prime column

For an integer \(r\ge2\) fixed independently of \(p\), the [four-shift calculation](../roadmaps/delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) at order \(2r\) gives, in counting norms,
\[
 \|K F\|_{2r}\ll_r
 n^{-1/2+1/(2r)}
       \left(\|F\|+p^{-1/(4r)}\|F\|_1\right).
\]
Indeed, in the expanded normalized \(2r\)-th moment, each tuple of centers has its independent-angle main term and \(O_r(p^{-1/2})\) discrepancy. Use at most \(4r\) distinct Gauss twists from the two lifts and the fixed-degree bound in [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84). Trivial lifts occur at \(O_r(1)\) indices and cost \(O_r(p^{-1})\) by flatness. A tuple with nonzero independent-angle main term has every center of even multiplicity, so summing those terms costs \(O_r(\|F\|^{2r})\) by pairing positions. The discrepancy is \(O_r(p^{-1/2}\|F\|_1^{2r})\). This argument only uses fixed \(r\).

## Hinge mass on exceptional columns

For \(F=1_Ug\), \(s=|U|\), the exact identity \(A=-KA+\mu\mathbf1/\sqrt n+2\Pi_+A\) yields
\[
 \|F\|^2\le \langle F,A\rangle
 \le \|KF\|_{2r}\|A\|_{2r/(2r-1)}
     +\mu\sqrt{s/n}\|F\|+O(T^{-1/4}\|F\|).
\]
The interpolation \(\|A\|_{2r/(2r-1)}\le
(\mu\sqrt n)^{1-1/r}(E_b+2)^{1/(2r)}\) cancels the power of \(n\) in the displayed moment estimate. Cauchy gives \(\|F\|_1\le\sqrt s\|F\|\). Dividing when \(\|F\|>0\), then squaring, proves
\[
 \|1_Ug\|^2\ll_r
 \mu^{\,2-2/r}(E_b+2)^{1/r}\left(1+s/p^{1/(2r)}\right)
       +\mu^2 s/n+ T^{-1/2}.
\]
At \(E_b=O(\sqrt T)\), take \(r=2\) to get \(O(T^{1/4}+s/\sqrt T)\). Hence \(s=o(T)\) suffices to pay the complete hinge contribution of \(U\). Uniformly for \(E_b\le8T\), take \(r=3\); the main bound becomes \(O(G^{4/3}(T^{1/3}+s/T^{1/6}))\), so \(s=o(T^{2/3}/G^{4/3})\) suffices. The general formula also allows using the actual \(\mu,E_b\) to compare the two prices.

In the cold binary comparison, apply this with \(U=\{i\in S:m_{ti}=+1\text{ for some }t\in I\}\), choosing minus at exact zeroes if desired. Decompose every term linearly in the honest cold adjoint into \(1_Uv\) and \(1_{S\setminus U}v\). The complete signed contribution to \(H\) of the former has size exactly \(\|1_Ug\|^2/H\) when \(H>0\), and is at most \(\|1_Ug\|\). The first tail is therefore equivalent to its retained portion under the stated site-count conditions. There is a single static plus terminal, with every original debit on that terminal. Positive-phase donors, including those in \(U\), still participate in the remaining rectangle. The proof does not pay any exceptional term separately. Neither the uniform frequency count for actual positive visits nor the signed bound on the remaining rectangle follows from the moment estimate.
