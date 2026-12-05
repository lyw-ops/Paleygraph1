# Dense receiving cosets force aligned exterior work or a prefix cancellation

Work on the original genuine qualifying primes with \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(a=a_0\), and \(b=4T\). Use the unchanged cold and warm trajectories, receiver \(S\), and full price \(\pi\). Set \(m_{\rm cr}=n/\sqrt p\). The prime limsup is at fixed sufficiently large \(M\), before \(M\to\infty\). This draft gives an upper bound for work from exterior sets with low density in the receiving subgroup's cosets. It awaits independent review. [Previous prime gap and signed work](round-296-mixed-coset-terminal-exterior-return.md)

## An exact probe and a bound for exterior sets

Let \(C\) be a coset of a physical cyclic subgroup \(L\), with \(m=|L|\) and \(c_m m_{\rm cr}\le m\le(1+\gamma)m_{\rm cr}\) for fixed \(c_m>0\) and sufficiently small fixed \(\gamma>0\). Write \(e_C=\mathbf1_C/\sqrt m\), \(h=Ke_C\), and \(\kappa_C=\langle e_C,h\rangle\). Since convolution commutes with shifts by \(L\), \(h\) is constant on every \(L\)-coset and \(\mathbf1_C h=\kappa_Ce_C\). For any real physical field \(V\),
\[
-\langle h,\mathbf1_{C^c}V\rangle=(1+\kappa_C)\langle e_C,V\rangle-\langle e_C,(I+K)V\rangle. \tag{1}
\]
The single-coset prime gap gives \(1+\kappa_C\ge c_*>0\) in a fixed window around \(m_{\rm cr}\). Below that size window use \(|\kappa_C|\le m/m_{\rm cr}\) from entrywise flatness. Choosing the stated upper window smaller than the prime gap window yields a common \(c_*\) throughout. This is the arithmetic step in the argument. [R20 within-set deficit](../../research/parallel-rectangle-20.md#3-consequence-for-within-set-rectangles) · [Mit'kin's prime-field estimate](https://arxiv.org/abs/1701.06192)

For a set of sites \(F\) and each coset \(C'\) of \(L\), put \(d_F(C')=|F\cap C'|/m\). For all signed inputs \(V\),
\[
\begin{aligned}
 \sum_{i\in F}|h_i V_i|&\le \|\mathbf1_F V\|_2
   \left(\sum_{C'}d_F(C')\|\mathbf1_{C'}h\|_2^2\right)^{1/2}\\
 &\le \|\mathbf1_F V\|_2\sqrt{\max_{C'}d_F(C')} . \tag{2}
\end{aligned}
\]
Indeed the sum in parentheses is exactly \(\|\mathbf1_F h\|_2^2\) and \(\|h\|_2\le1\). The estimate controls the absolute work on \(F\), uniformly for sets chosen from the trajectory. In particular if \(F\subseteq\bigcup_j(b_j+L_j)\), every intersection of \(C'\) with \(b_j+L_j\) is empty or has size \(|L\cap L_j|\). Thus the square root in (2) is at most
\[
 \left(\min\left\{1,\ m^{-1}\sum_j |L\cap L_j|\right\}\right)^{1/2}. \tag{3}
\]
This bound permits arbitrary amplitudes and signs inside the donor cosets. On the cyclic grid each intersection size in (3) is the gcd of the two subgroup orders.

## The original endpoints force one of two geometric conditions

Suppose \(|S\cap C|\ge\tau m\) for some fixed \(\tau>0\). The hinge forces \(A_b(i)=-x_b(i)>\theta\) on \(S\). Here \(\theta=\eta(b-a)/\sqrt n\), so \(\theta\sqrt m\asymp_{c_m,\eta}N\). In particular \(\langle e_C,A_b\rangle\ge\tau\theta\sqrt m\). The late phase and mean give \(\|(I+K)A_b\|=O(1)\), since \(Q_+A_b=Q_+\delta_b\) and \(\|JA_b\|=O(1)\). By (1) the terminal negative factor must obtain positive exterior work of order \(N\) against the fixed unit probe \(e_C\).

For the price comparison let \(U=A_b-A_a\). The terminal energy hypothesis and zero-start bound \(\|x_a\|^2\le2a\) give \(\|A_b\|_2+\|U\|_2=O(N)\), including the soft mark. On \(S\), the original identity is \(U_i=g_i+\theta+\Omega_i+[x_a(i)]_+\). Thus \(\sum_{i\in C}[U_i]_+\ge\tau m\theta\). If \(\sum_{i\in C}[-U_i]_+\ge\tau m\theta/2\), the same coset contains \(\gg m\) sites with
\[
                     c_1/\sqrt T\le A_a(i)-A_b(i)\le L_1/\sqrt T . \tag{4}
\]
Indeed the negative increments have first mass \(\gtrsim T\). Removing heights below \(c_1/\sqrt T\) costs at most \(mc_1/\sqrt T\), and removing heights above \(L_1/\sqrt T\) costs at most \(\sqrt T\,\|U\|^2/L_1\). Take \(c_1\) small and \(L_1\) large with the fixed hypotheses, then use the remaining height cap. The unique marked site contributes at most \(O(N)\) in first mass and can be omitted from (4).

Otherwise \(\langle e_C,U\rangle\ge\tau\theta\sqrt m/2\). The exact phase gives \((I+K)U=JU+2Q_+(\delta_b-\delta_a)\) of norm \(O(N^{1/4}+1)=o(N)\). By (1) there is a fixed \(c_W>0\) such that \(-\langle h,\mathbf1_{C^c}U\rangle\ge c_W N\) at large primes. The actual negative-factor difference, including its entire prefix on \(C\), enters this bound. [Endpoint phases and speeds](../../research/gpt-independent-audit-276.md#cold-transport-and-the-warm-allocation)

For \(V=A_b\) or for \(V=U\) in the positive-mean branch, choose a fixed small \(c_2>0\) and a fixed large \(L_2\). The signed work stays of order \(N\) on exterior sites with \(c_2/T\le |V_i|\le L_2/\sqrt T\). At the lower cut use \(\sum A_b=O(\sqrt n)\) for \(A_b\), giving discarded norm \(O(\sqrt{c_2}N)\). For \(U\), put \(U_0=\mathbf1_{\{|U|\le c_2/T\}}U\) and take the actual joint cold lag reference \(U_l\) at a length \(l\asymp c_2^{4/5}N^2\). Its bounds are \(\|U-U_l\|_2=O(\sqrt l)\) and \(\|U_l\|_1=O(\sqrt n\,N^{1/2}l^{-1/4})\). Then
\[
 \|U_0\|_2^2=\langle U_0,U-U_l\rangle+\langle U_0,U_l\rangle
 \ll \|U_0\|_2\sqrt l+(c_2/T)\sqrt n\,N^{1/2}l^{-1/4},
\]
which gives \(\|U_0\|_2=O(c_2^{2/5}N)\) for all sufficiently large primes at each fixed \(c_2\). At the upper cut the first mass discarded is \(O(T/L_2)\), while \(\|h\|_\infty\le\sqrt m/m_{\rm cr}=O(T^{-3/4})\). After these cuts retain the favorable sites \(F=\{i\notin C:-h_iV_i>0,\ c_2/T\le |V_i|\le L_2/\sqrt T\}\). Their total work is still \(\gtrsim N\), as the omitted opposite-sign sites in the same aperture contribute nonpositive work. [Actual joint lag reference](round-296-price-weighted-receiver-first-norm.md#replace-the-two-state-samples-with-one-jointly-selected-physical-lag)

Choose a fixed \(\rho>0\) so small that \(\sqrt\rho\|V\|_2\) is less than half this lower bound. By (2) the union of all \(F\)-sites in cosets with \(d_F(C')<\rho\) can be discarded at that cost. Write \(F_*\) for what remains. Then
\[
-\langle h,\mathbf1_{F_*}V\rangle\gtrsim N,\qquad
 |F_*\cap C'|\ge\rho m\quad\text{on every contributing exterior }C'. \tag{5}
\]
For the difference \(U\), the same frozen set \(F_*\) retains work of order \(N\) at each of the original lags and on both floors. Indeed the genuine lagged difference \(A_{b-k}^{r}-A_{a-k}^{r}\) for \(r\) either floor differs from \(U\) by \(O(\sqrt k+k/N+1)=o(N)\) in counting norm, uniformly through \(1\le k\le\lfloor a/G\rfloor\). This controls the signed sum on the frozen set, even if a contribution there changes sign at another clock. [Lagged exterior transport](round-296-shallow-donor-return-and-lag-loss.md#separate-direct-return-from-the-other-inputs)

For the common physical sender the same work transfers at a cost \(O_\eta(N/M)+o_M(N)\) in the qualifying-prime limsup, by \(\|\widetilde\psi-U\|_2\) and \(\|h\|_2\le1\). Write \(\widetilde\psi=\psi-C_\pi+u_H\), where \(u_H\) is the original high-set restoration. With \(Y=-K\psi\), the exact row comparison is \(Y-\pi=-K\widetilde\psi-(\pi+KC_\pi-Ku_H)\) on \(S\). Thus the original full price accompanies the transfer. The unit coset probe itself includes the whole coset, and (5) is a constraint on the common sender. It does not identify that probe with the original receiver \(v\) or equate the exterior work to the signed R287 excess. [Full price and common correction](round-296-common-sender-price-contrast.md#the-source-left-after-subtracting-the-common-correction)

## Which exterior support mechanism remains possible

For a dense receiver as above, the terminal field forces (5). The priced endpoint difference forces (4) or (5). By (3), in the latter branch a family of proposed donor cosets with \(\sum_j |L\cap L_j|=o(m)\) carries only \(o(N)\) work, even if it covers most of the donor energy. In particular a bounded number of critical-size donor cosets can carry the required work only if a contributing subgroup has intersection of order \(m\) with the receiving subgroup. For that subgroup both indices over the intersection are bounded. This rules out a transverse collection of combs as the only explanation of the return in the positive-mean branch. For a dense receiver covered by a fixed number of comparable cosets of size at most \((1+\gamma)m_{\rm cr}\), apply the statement to one coset meeting the receiver with a fixed density. The comparison gives no upper bound on the contribution of aligned dense donor cosets and leaves the prefix alternative (4) open. A structural reduction to these covered receivers and the signed comparison on the unrestricted original family are still needed.

## Finite replay

The companion replay uses the genuine \(p=181\) orbit, 29 receiver-containing cosets of orders 5, 6 and 9, and four comparison masks per coset. It checks the constant coset response, (1) on both actual endpoint fields, the weighted density identity in (2), and 232 endpoint and donor-mask bounds from (3) with 1024-bit Arb interval arithmetic. The finite signed works take both signs, as the exact phase correction in (1) is retained. The growing-prime alternatives use its subscale analytical bound. [Replay script](round-296-coset-aligned-exterior-return-check.py)
