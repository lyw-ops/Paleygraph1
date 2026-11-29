# Centered Gram coefficients in the joint endpoint and hinge field

Post-dispatch calculation pending independent review. Use the genuine R277 (8) comparison on its original critical class, at each fixed \(M\) through primes. Put
\[
 f=U_{\rm mid}+\mathbf1_{S_0}(g+\theta\mathbf1_S+\beta)
\]
with the exact R277 masks and physical definitions. It has \(\|f\|\ll T^{1/4}\) and \(\|f\|_\infty\le h^+=\ell^2T^{-1/4}\), \(\ell=\log(2+G)\). The second bound uses \(0\le g+\theta+\beta\le r\) on \(S\). Keep the complete original \(V\), \(B_{\rm th}\), and \(\langle u_0,y\rangle\). The receiver rows and \(\Gamma_R\) always come from the original depth cuts.

## Reducing the joint field to the symmetric product

Uniformly at fixed \(M\),
\[
 -\langle f,k\rangle=
       \sum_R\langle f,K\Gamma_RK w_R\rangle
       +O_{\eta,M}(T^{1/4}/\ell).                                 \tag{1}
\]
To prove this, write \(U=A_b-A_a\). The midpoint gives
\((I+K)U=2Q_+(\delta_b-\delta_a)+(\mu_b-\mu_a)j\).
Since \(y\) is supported on \(\mathcal A=\{|F|>h_0\}\) of size \(O(M^6T^{5/2})\), the constant term tested on \(y\) costs
\(O(M^3T^{-3/16}\ell)\), using \(\mu_a=O(T^{1/16})\).
The speed term costs \(O(T^{-1/8}\ell)\).

To replace \(U\) by \(f\) against \((I+K)y\), first use the small endpoint bound \(O(T^{1/4}/\ell^2)\) in counting norm on the lower exterior tail. On \(S_0\) the difference is \(\beta-\Omega-(x_a)_+\), whose norm is \(O_\eta(1+T^{1/4}/G)\) by R277 (7) and the first honest empty visit. Both are priced by \(\|y\|=O(\ell)\). The union of the upper exterior tail and the deep hinge has size \(O(T/\ell^4)\), and \(\|U\|=O(T^{1/4})\). On this many sites \(\|y_D\|\ll_\eta T^{-3/4}\sqrt{|D|}\) by flatness. For \((Ky)_D\), duality and the genuine fourth moment give
\[
 \|(Ky)_D\|\ll M^{3/2}T^{-1/8}\ell(1+p^{-1/8}\sqrt{|D|})
        =O_{\eta,M}(1/\ell).
\]
This is the same direct and once-transported localization that appears in the R277 proof of the \(k_D\) estimate. It bounds the upper and deep changes against both summands separately. Finally \(|(j^*f)(j^*y)|\ll_{\eta,M}\ell\) by the size of \(\mathcal A\). The identity \(2Q_-=I-K-jj^*\) now gives (1). Every uncut \(K\Gamma_RK\) is symmetric and positive semidefinite.

## Paying the large entries of the actual centered products

Put \(\rho_R=|\operatorname{supp}\Gamma_R|/n\), \(\bar\Gamma_R=n^{-1}\sum_i\Gamma_R(i)\), and \(D_R=K\Gamma_RK-\bar\Gamma_R P\). Then \(\rho_R\le C M^6T^{-1/2}\). The averaged projection costs \(O_{\eta,M}(T^{-1/4}\sqrt G)\) after summing its pairings. The diagonal of \(D_R\) costs \(O_{\eta,M}(T^{-1/4})\) in total, using its entry bound \(O(\rho_R)\) and the disjoint \(w_R\).

For each soft mask, the genuine four-shift estimate gives
\[
 \sum_{\substack{i\ne j\\ |D_R(i,j)|>u}}|D_R(i,j)|
       \ll \rho_R/u
 \quad\text{if}\quad
 u\ge C\sqrt{\rho_R}\,p^{-1/4}+2\rho_R/n .                          \tag{2}
\]
Here is the counting step. For \(d\) signed off-diagonal ordered pairs, the normalized counting \(L^2\) norm of their signed sum of \((\sqrt nK_{\cdot i})(\sqrt nK_{\cdot j})\) is \(O(\sqrt d+p^{-1/4}d)\). This follows by expanding the complete fourth moment. The independent angular expectation survives only for repeated unordered pairs, giving \(O(d)\) in the squared norm. The uniform genuine \(O(p^{-1/2})\) error per term gives \(O(p^{-1/2}d^2)\). Cauchy–Schwarz against \(\Gamma_R\) now bounds the sum of the largest \(d\) absolute entries of \(D_R\) by \(O(\sqrt{\rho_R}[\sqrt d+p^{-1/4}d]+d\rho_R/n)\). Absorb the linear term at the stated cutoff and integrate the bound \(O(\rho_R/u^2)\) on the resulting count. The case \(\rho_R=0\) is exact zero. [Genuine column moments](../../research/gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns) · [Earlier soft-mask calculation](../roadmaps/delayed-window-passage-velocity-gram-cutoff.md#four-shift-counting-for-the-soft-mask)

For a sufficiently large constant \(C_M\), set \(u=C_M \sqrt G\,\ell^3/T\). Formula (2), with \(\|f\|_\infty\le h^+\) and \(\sum_R\|w_R\|_\infty\le O_\eta(\sqrt G)\), pays the whole large off-diagonal signed pairing at \(O_{\eta,M}(T^{1/4}/\ell)\). The diagonal and large-coefficient exclusions leave a single comparison
\[
 \mathcal J_M
  =\sum_{\substack{R,i\ne j\\ |D_R(i,j)|\le u}}
        f_iD_R(i,j)w_R(j)-V-B_{\rm th}+\langle u_0,y\rangle
     +O_{\eta,M}(T^{1/4}/\ell).                                    \tag{3}
\]
The original exterior and hinge weights are both present. Centering and deleting entries consume none of the original charges.

On a putative failing sequence \(H\ge c T^{1/4}\), the fixed-order cutoff \(u=C_M/T\) suffices in (3). Indeed every nonzero mask has \(h_R>h_0\) and hence \(R<M^{5/2}T^{-1/4}\). On that original receiver block \(w_R\le r/H\le 2 M^{5/2}c^{-1}T^{-1/2}\). Thus the removed off-diagonal cost is \(O_{\eta,M,c}(G\ell^2 T^{-1/4})\). This sharper price retains the original \(v\) and all its charges, including at other depths. In this branch a decision-scale positive score with sufficiently large fixed \(M\) requires order \(T^{5/4}\) of total \(|f_i|w_R(j)\) over retained coefficients with the adverse product sign \(f_iD_R(i,j)>0\). Since each such product weight is \(O_{M,c}(\ell^2T^{-3/4})\), at least order \(T^2/\ell^2\) ordered pairs are needed. This condition uses the signs of the actual entries after the deletions. The required uniform signed bound on them remains open.

## A single symmetric product in the iterated limit

Let \(L=\gamma\mathbf1_{\{W\le G^3|F|\}}\mathbf1_{\{|F|>h_0\}}\), and \(y_L=LKv\). The following estimate also appears in the R278 working calculation. For each block the discarded part of \(y_L-y\) is bounded in norm by
\[
 C T^{-5/8}h_R^{-1/2}\big(\|w_R\|+T^{-3/8}\|w_R\|_1\big).
\]
This follows from \(\#\{|F|>h_R\}\ll \sqrt T/h_R^2\), Hölder, and the genuine fourth moment. Combining blocks at the common floor \(h_R=h_0\), summing the first terms geometrically, and using \(\sum R\|w_R\|_1\le \langle r,v\rangle\) for the second terms gives
\[
   \|y_L-y\|\ll_\eta M^{3/2}T^{-1/8}+M^{-1}.
\]
In particular \(y\) is bounded through primes at each fixed \(M\) with a bound uniform as \(M\to\infty\) after that prime limit.

Take \(B=M^3\) and \(f_B\) formed as \(f\) above with exterior endpoints \(T^{-1}B^{-3}\), \(BT^{-1/4}\), and the shallow hinge cut \(r_i\le BT^{-1/4}\). The endpoint estimates used in (1) now give a lower exterior-tail norm \(O(T^{1/4}/B)\), and the upper and deep set has size \(O(T/B^2)\). Both \(y\) and \(y_L\) have the same support bound, pointwise flat bound, and bounded norm through primes. Thus on that upper set the localized direct and once-transported errors are \(O(M^{3/2}/B)+o(1)\) in counting norm, at fixed \(M\). It follows that the old joint pairing against \(k\) can be replaced by the \(f_B\) pairing against \(K L K v\) at normalized prime-limsup cost \(O_\eta(M^{-1})\). This uses the same joint endpoint relation and pays the difference between the depth rows and \(y_L\) at \(O_\eta(M^{-1})\). All scalar charges are still those of the original depth masks.

Define \(D_L=KLK-\bar L P\), where \(\bar L=n^{-1}\sum_i L_i\). Its support density in (2) is \(O(M^6 T^{-1/2})\). With a sufficiently large absolute cutoff constant depending only on the fixed class bounds, set \(u_M=C M^6 B^2/T\). This dominates the cutoff in (2) and makes the absolute sum of larger entries \(O(T^{1/2}/B^2)\). Multiplying by \(\|f_B\|_\infty\le BT^{-1/4}\), \(\|v\|_\infty\le1\), and pricing the original diagonal and averaged projection gives
\[
 \limsup_{p\to\infty}T^{-1/4}
 \left|\mathcal J_M-
    \left[
     \sum_{\substack{i\ne j\\ |D_L(i,j)|\le u_M}}
          (f_B)_iD_L(i,j)v_j-V-B_{\rm th}+\langle u_0,y\rangle
    \right]\right|\ll_\eta M^{-1}.
\]
The sum uses one symmetric real off-diagonal kernel. For fixed \(M\) both its coefficient bound and the chosen height endpoints are fixed multiples of their corresponding powers of \(T\). This comparison therefore suffices in the prescribed iterated limit, with the original exact \(V\), \(B_{\rm th}\), and \(y\). A signed estimate of the retained paired coefficients is still needed.

## Finite spot checks

An in-memory extension of the archived [R277 outward replay](../../research/paley-277-signed-warm-transport-check.py) checked the exact signed difference in (1), the omitted depth rows in \(LKv-y\), and the average, diagonal, and off-diagonal reconstruction of the single Gram field. The checked inputs were \(p=13,53,97,181\) at their archived nonempty-hinge parameters and \(M=2\). The finite coefficient cut was \(3/7\) of the maximum tested off-diagonal magnitude. At \(p=53,97,181\), the signed removed pairings had midpoints \(0.08422556,0.05726512,0.08396521\), and the retained off-diagonal pairings had midpoints \(0.06468138,0.02599097,0.03559230\). At \(p=13\) these midpoints were \(0.01851852,0\), respectively. These fixed-input identities exercise coefficient deletion and its exact sign accounting.
