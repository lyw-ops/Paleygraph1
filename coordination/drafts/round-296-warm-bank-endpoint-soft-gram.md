# Genuine warm endpoint sources occupy low soft-Gram directions

Use the original R294–R295 bank, its actual receiver, both gathered windows, the exact-order injections and the original whole-grid warm quotient slopes. All estimates are for qualifying primes at sufficiently large fixed \(M\) before the outer limit. The spatial Gram and marked comparison retain their original arguments. This draft restricts the signed endpoint bank using the actual soft Grams. It awaits independent review. [Exact warm readout](../../research/gpt-independent-audit-294.md) · [Soft Gram and block contraction](round-296-warm-bank-block-contraction.md)

## A pointwise estimate using the two true physical activations

At a time \(s\) on a period-\(e\) grid, set
\[
 a=\mathcal A_e A_s,\quad c=\mathcal A_e C_s,\quad
 A_s=(\phi^w(y_s)-y_s)/2,\quad C_s=(\phi^w(y_s)+y_s)/2.
\]
These averages are nonnegative and \(z=\mathcal A_e y_s=c-a\). Write \(t_0=|z|-\beta\), with \(\beta\in[0,2\sqrt f]\) the original quotient floor deficit and \(f=1/(nT)\), and \(d=zt_0/\max(z^2,t_0^2)\) with its double-zero convention. Componentwise,
\[
 \tfrac12(1+d)a^2\le 2a(c+\beta),\qquad
 \tfrac12(1-d)c^2\le 2c(a+\beta).                                       \tag{1}
\]
For the first bound, if \(c\ge a/2\), the left side is at most \(a^2\le 2ac\). Otherwise \(z<0\) and \(|z|>a/2\). When \(\beta\le |z|\), the exact slope is \(-1+\beta/|z|\). When \(\beta>|z|\), the left side is at most \(a^2<2\beta a\). The second bound follows by interchanging \(a,c\), since this negates \(z,d\) and leaves \(\beta,t_0\) unchanged. The proof includes the near-unit branch \(t_0<0\).

Let \(\delta_s=y_{s+1}-y_s\), \(\mu_s=j_*^*A_s=j_*^*C_s\), and \(j_*=\mathbf1/\sqrt n\). The true warm step gives \(Q_+^0A_s=Q_+^0\delta_s\) and \(Q_-^0 C_s=-Q_-^0\delta_s\). Class averaging commutes with these projectors. The counting norm on the whole grid thus gives
\[
 \langle a,c\rangle\le
 \mu_s^2+\|\delta_s\|_2(\|A_s\|_2+\|C_s\|_2),\qquad
 \langle a,\beta\rangle\le 2\mu_s/\sqrt T.                               \tag{2}
\]
The mean bound charges the full \(A_s,C_s\), including the mark. The state and activation norms are \(O(N)\) on both original short endpoint windows, where \(N=T^{1/4}\). The early and late speeds are \(O(T^{-1/8})\) and \(O(N^{-1})\).

## Two common subwindows for every order

Write \(G=\log(2+T)\), \(d_{\rm win}=\lceil\sqrt T/G^2\rceil\), \(m=b-\lfloor a_0/G\rfloor\), and \(\ell=\lfloor T^{3/16}\rfloor\). Choose one common early consecutive block \(B_a\) of length \(\ell\) in \([a_0-d_{\rm win},a_0)\) with average \(\mu_s^2=O(G)\). The genuine paired-lag mean estimate ensures one exists: the squared mean differences between \(s\) and \(s+b-a_0\), summed through the original early window, are \(O(N\sqrt{d_{\rm win}})\). The corresponding true late means are \(O(1)\). Hence the original early average is \(O(G)\). Partition the early window into full \(\ell\)-blocks and a remainder of length below \(\ell=o(d_{\rm win})\), and take a block minimizing the average. The estimate itself follows by telescoping the same-floor lag loss and using the \(O(\sqrt{d_{\rm win}})\) lag drift and \(O(N)\) endpoint norms. Take the late block \(B_m=[m-\ell,m)\), whose \(\mu_s^2\) are uniformly \(O(1)\). [Paired-lag mean estimate and late speed](round-295-warm-bank-two-guarded-negative-endpoints.md)

Let \(F_r\) be the actual mean of \(A_s\) on \(B_r\) for \(r=a,m\). With \(g_e=P_e^-h_e\) the original negative exact-order probe, the signed warm bank is
\[
 W'=\sum_e\langle g_e,F_m-F_a\rangle+O_M(N/G).                           \tag{3}
\]
Indeed the warm identity \(Q_-^0 A_s=-Q_-^0 y_{s+1}\) converts the original negative successor window at \(a_0\) to minus its activation mean. The late positive boundary tests cancel at \(m\) once \(d_{\rm win}<b-m\), leaving the test \(-\sum_e g_e\) at \(m\) and hence plus \(A_{m-1}\). The early positive boundary difference is \(O_M(d_{\rm win}^{-1/2})\) by zero-start lag. Changing the negative tests to \(F_a,F_m\) uses counting-norm costs \(O(\sqrt{d_{\rm win}})\) and \(O(\ell/N)\), respectively. These changes occur before splitting orders, using the bounded norm of the combined original probe. The exact original warm readout and the trimmed \(W'\) differ by the R294 \(O_M(N/G)\) error. No separate price is charged in (3).

## Project the actual sources before the exact-order pairing

For each \(e,r\), let \(P^-_{\rm grid}\) be the negative nonconstant Paley projector on the whole period-\(e\) grid. Define
\[
 u_{e,r}=P^-_{\rm grid}\mathcal A_e F_r,\qquad
 G^-_{e,r}
  =P^-_{\rm grid}\Big(\frac1{|B_r|}\sum_{s\in B_r}\frac{I+D^e_s}{2}\Big)P^-_{\rm grid}
 \quad\text{on }\operatorname{ran}P^-_{\rm grid}.
\]
For every \(s\) on \(B_r\), the norm of \(u_{e,r}-\mathcal A_e A_s\) is bounded by
\(\|F_r-A_s\|_2+\|(I-P^-_{\rm grid})\mathcal A_e F_r\|_2\).
The first term is \(O(\ell T^{-1/8})\) early and \(O(\ell/N)\) late. The square of the second is \(O(G)\) early and \(O(1)\) late, by the constant and positive components of the true mean \(F_r\). Its positive-sector estimate follows either from the warm midpoint or from the telescope over \(B_r\). Since the soft weight lies in \([0,1]\), applying (1)–(2) and the squared triangle inequality before averaging in \(s\) gives
\[
 \sum_e\langle u_{e,a},G^-_{e,a}u_{e,a}\rangle=O(kT^{1/8}),\qquad
 \sum_e\langle u_{e,m},G^-_{e,m}u_{e,m}\rangle=O(k),                     \tag{4}
\]
where \(k\le T^{o(1)}\) is the original residual order count. At the chosen \(\ell\), the early squared drift \(\ell^2T^{-1/4}\) is \(O(T^{1/8})\). The true mean does not need a pointwise early first-norm bound.

For \(\lambda=T^{-1/8}\) put \(L_{e,r}=\mathbf1_{[0,\lambda]}(G^-_{e,r})\) on the negative grid sector. Equation (4) shows that replacing \(u_{e,r}\) by \(L_{e,r}u_{e,r}\) in (3) costs \(O_M(\sqrt{k}\,T^{1/8})=o_M(N/G)\) in aggregate. To check exact-order coupling, compress \(L_{e,r}\) to the original negative exact-order space, and put
\[
 \Pi_{e,r}=\mathbf1_{[\lambda,1]}(P_e^-L_{e,r}P_e^-)
       \quad\text{on }\operatorname{ran}P_e^- .
\]
The nonzero eigenvalues of the compression are the squared singular values of \(P_e^-L_{e,r}\). The contribution of \(P_e^-L_{e,r}u_{e,r}\) in the discarded directions has squared norm at most \(\lambda\|u_{e,r}\|_2^2\). In aggregate that is at most \(O(\lambda kN^2)\). Therefore both filters, and the restoration of \(u_{e,r}\) on the retained part, give
\[
 \boxed{\displaystyle
 W'=\sum_e\left(\langle\Pi_{e,m}g_e,P_e^-F_m\rangle
                -\langle\Pi_{e,a}g_e,P_e^-F_a\rangle\right)+O_M(N/G).}    \tag{5}
\]
The filters measure negative-sector compatibility over the actual early and late subwindows and include proper-divisor modes before the exact-order test. The source change and the two signs in (5) are part of the signed estimate against the original \(L-e_J[\tau]-\sum_{s<b}w_s\).

There is also an obstruction to requiring large gaps on both selected endpoint blocks. If \(|W'|\ge\delta N\) for \(\delta>0\) along sufficiently large qualifying primes, then (3) and exact-order orthogonality of \(g_e\) imply \(\sum_e\|u_{e,r}\|^2\gg_{M,\delta}N^2\) at at least one endpoint. Equation (4) forces a nonempty negative sector at some order on that endpoint with minimum soft Gram eigenvalue \(O_{M,\delta}(kT^{-3/8})\) early or \(O_{M,\delta}(kT^{-1/2})\) late. This conclusion concerns the selected endpoint blocks. It gives no bound on the cumulative gaps along the original full propagation. A sign bound on the surviving exact-order pairing in (5) against its full comparator remains open. [Original signed comparison](../../research/gpt-independent-audit-295.md)

## Order-weighted gaps on the full endpoint windows

Let \(F_r^0\) be the activation mean on the full original-width window ending at \(a_0\) or \(m\), as appropriate. For \(r=m\) this agrees with the terminal single-source readout up to the \(O(d_{\rm win}/N)\) lag cost. Partition each window into full blocks of length \(\ell\), dropping the last incomplete block. Let \(F_B\) be the activation mean on a full block \(B\) and \(\gamma_{e,B}^-=\lambda_{\min}(G^-_{e,B})\). On each block,
\[
 \gamma_{e,B}^-\|P_e^-F_r^0\|^2
 \le 2\left\langle P^-_{\rm grid}\mathcal A_eF_B,\,
              G^-_{e,B}P^-_{\rm grid}\mathcal A_eF_B\right\rangle
       +2\|P_e^-(F_r^0-F_B)\|^2 .
\]
This uses the exact-order component inside the full negative grid and \(0\le\gamma_{e,B}^-\le1\). The first term has the bound of (4) in the block average. In the early case keep the block average of \(\mu_s^2\) in the proof of (4) and average that term across blocks, using the original \(O(G)\) estimate. For the second term sum in \(e\) by exact-order orthogonality before estimating the physical differences. These are \(O(\sqrt{d_{\rm win}})\) early and \(O(d_{\rm win}/N)\) late. Thus, writing \(\overline\gamma_{e,r}^-\) for the average over full blocks of a given window,
\[
 \sum_e \|P_e^-F_r^0\|^2\,\overline\gamma_{e,r}^-
 \ll \begin{cases}
       kT^{1/8}+N^2/G^2,&r=a,\\
       k+N^2/G^4,&r=m .
     \end{cases}                                                       \tag{6}
\]
In particular if the signed bank has magnitude at least \(\delta N\), the same Cauchy–Schwarz argument for the full means gives one endpoint with total exact-order source energy \(\gg_{M,\delta}N^2\). On that endpoint at least half its exact-order source energy belongs to orders with average gap \(O_{M,\delta}(G^{-2})\) early or \(O_{M,\delta}(G^{-4})\) late. Here the weight of an order is \(\|P_e^-F_r^0\|^2\). The conclusion uses each order's own gaps through the same physical time window. It shows why a uniform orderwise gap across both endpoints would also pay the bank in absolute value.

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=181\) warm orbit, illustrative endpoint blocks \([0,2)\) and \([16,18)\), and the original gathered parity probe of the enlarged bank. It checks the scalar inequalities, the three-sector product bound and the compressed energies. The parity soft eigenvalues in those two windows are about \(0.49494\) and \(0.48744\). An illustrative cutoff between them gives retained signed work about \(+0.00521717\) and discarded work about \(-0.00387569\), summing to the unfiltered \(+0.00134148\). At order nine the Gram applied to the exact-order negative source has a nonzero proper-divisor component, with counting norm about \(0.01102\) early and \(0.02010\) late. This checks the need for the whole-grid compression before the exact-order filter. Both tests use the stated finite widths. The prescribed bank is empty at this prime. [Replay script](round-296-warm-bank-endpoint-soft-gram-check.py)
