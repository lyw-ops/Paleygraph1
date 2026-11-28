# Endpoint changes in the compensated first-tail test

The two-pass scalar at the higher critical cap measures the full difference between two actual negative activations up to a prime-uniform error below the tail scale. The growth and decline in this difference have a separate signed Jacobi interaction. Large interaction requires a common endpoint component, while small interaction forces the growth in a critical tail to reach the \(\sqrt n\) support scale. The deductions await independent review.

## The endpoint terms remaining after compensation

Use the original positive-floor orbit and the notation of the [centered compression](delayed-window-centered-compression-filter.md#a-compensated-test-using-two-applications-of-the-compression). Thus \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(\mathcal M=1+\max_{t\le b}\|z_t\|^2\), \(q=(b-a)/\sqrt n\), \(\tau=1/T\), \(m=b-a-1\), and \(C=\sum_{a<s<b}U_s\). Work at \(\mathcal M=O(\sqrt T)\). Use the higher critical cap
\[
 E=\{0\}\cup\{i:(C/m)_i>L T^{-1/4}\},
 \qquad \Omega=E^c,\qquad x=\Pi C^\circ,
\]
with \(L\) a sufficiently large fixed constant, \(C^\circ=\mathbf1_\Omega C\), and \(\Pi\) centering on \(\Omega\). Set \(V^0=V_a\), \(V^1=V_{b-1}\), \(D=V^1-V^0\), and write \(P=P_-\). Then \(PC=PD\) exactly. The two-pass scalar \(\mathcal Z\) satisfies \(\mathcal Z=\|Q_E x\|^2+O(1)\) at this cap. Orthogonality gives the exact endpoint identity
\[
 \boxed{\quad
 \|Q_E x\|^2=\|D\|^2-\|JD\|^2-\|P_+D\|^2
          -(I_E P D)^* P_{EE}^{-1}(I_E P D).
 \quad}                                                           \tag{1}
\]
Indeed \(Q_E x=Q_E D\) and the projection removed from \(P\) is \(P I_E^*P_{EE}^{-1} I_E P\). All the decrements in (1) are nonnegative. This removes the charged-source terms from the compensated scalar before any asymptotic estimate.

Let \(\ell=\log(2+T)\). The [instantaneous mass bound](../../research/astra-iterate-8.md#a-logarithmic-bound-for-instantaneous-mass) gives \(g_a=O(\ell)\) at the actual floor for \(g_s=\langle V_s,j\rangle\). At the terminal endpoint \(g_{b-1}=O(1)\) by the single-step norm identity and \(\sqrt{\mathcal M}\|v_{b-1}\|=O(1)\). The uniform speed bound gives \(\|P_+ V_a\|\le\|v_a\|=O(T^{-1/8})\) and \(\|P_+ V_{b-1}\|=O(T^{-1/4})\). The root recursion gives \(\|z_t\|_\infty=O(\ell)\), since the entry bound controls \(\|K\phi_t\|_\infty\) by \(O(g_t)\) and the preceding geometric weights have bounded sum. Hence the root contribution to \(\|D_E\|^2\) is \(O(\ell^2)\).

To bound the bulk contribution, put \(E'=E\setminus\{0\}\). The [charged two-time overlap](delayed-window-schur-credit-tail.md#negative-projection-and-endpoint-errors) and the defining height of \(E'\) give
\[
 \|\mathbf1_{E'}V_a\|_1=O(T^{3/8}),\qquad
 \|\mathbf1_{E'}V_{b-1}\|_1=O(T^{1/4}).
                                                                    \tag{2}
\]
For instance, the former is bounded by \(O(T^{1/4})\) times \(\sqrt{\mathcal M}\|v_a\|+\mathcal M/T+\tau\). To convert these bounds to energy, take \(F=\mathbf1_I V_t\) for either endpoint and any set \(I\). The [fixed-degree prime moment comparison](delayed-window-mixed-difference-spikes.md#a-lower-moment-outside-the-exceptional-shifts) gives
\(\|KF\|_{2r}\ll_r n^{-1/2+1/(2r)}(\|F\|+p^{-1/(4r)}\|F\|_1)\).
Use \(V_t=JV_t-KV_t+2P_+V_t\), pair with \(F\), and apply Hölder with \(\|V_t\|_{2r/(2r-1)}\le\|V_t\|_1^{1-1/r}\|V_t\|^{1/r}\). For fixed \(r\ge2\), writing \(G_t=\max(1,g_t)\), this yields
\[
 \|F\|^2\ll_r
 T^{1/(4r)}G_t^{1-1/r}\|F\|
       +T^{-1/(2r)}G_t^{1-1/r}\|F\|_1 .
                                                                    \tag{3}
\]
The constant-sector term \(G_t\|F\|\) is covered since \(G_t=O(\ell)\), and the velocity term is smaller. With \(r=3\) at \(a\) and \(r=4\) at \(b-1\), (2) gives
\[
 \|\mathbf1_{E'}V_a\|^2
   =O(T^{1/6}\ell^{4/3}+T^{5/24}\ell^{2/3}),\qquad
 \|\mathbf1_{E'}V_{b-1}\|^2=O(T^{1/8}).
\]
The inverse \(P_{EE}^{-1}\) has \(O(1)\) operator norm, and restriction of \(D-PD=JD+P_+D\) costs \(O(\ell)\) in norm. Thus (1) proves the prime-uniform estimate
\[
 0\le \|D\|^2-\|Q_E x\|^2\ll T^{5/24}\ell^{2/3},
 \qquad
 {\cal Z}=\|V_{b-1}-V_a\|^2+O(T^{5/24}\ell^{2/3}).                 \tag{4}
\]
The scalar criterion is therefore equivalent to a bound on the whole uncharged endpoint difference in this regime. A large scalar alone leaves both directions of endpoint change and the local positive debit to be accounted for in the actual tail.

## Growth, decline and their common endpoint part

Write \(D_+=(V^1-V^0)_+\), \(D_-=(V^0-V^1)_+\), and \(L_*=\min(V^0,V^1)\), so \(V^1=L_*+D_+\) and \(V^0=L_*+D_-\). The supports of \(D_\pm\) are disjoint. Set \(\mathcal X=\langle D_+,K D_-\rangle\). Since \(K=2P_++J-I\), there is an exact identity
\[
 \mathcal X=\|P_+D_+\|^2+\|P_+D_-\|^2-\|P_+D\|^2
       +\langle D_+,J D_-\rangle .                                 \tag{5}
\]
Also \(P_+D_\pm=-P_+L_*+P_+V^{1,0}\), respectively. The endpoint velocity and mass bounds therefore give
\[
 \mathcal X=2\|P_+L_*\|^2+O(T^{1/8}+\ell).                         \tag{6}
\]
In particular an order-\(\sqrt T\) positive transfer between the disjoint gain and loss rows requires order-\(\sqrt T\) energy in the positive-sector projection of their common part. Equation (5) is a signed identity rather than an absolute bound on two separate transport terms.

The high endpoint amplitudes can be dropped from both rows in (5) at \(o(\sqrt T)\) pairing cost. In fact (3) at \(r=3\), applied to \(I_t=\{i:V_t(i)>H_0T^{-1/6}\ell^{2/3}\}\) with fixed sufficiently large \(H_0\), gives \(\|\mathbf1_{I_t}V_t\|^2=O(T^{1/6}\ell^{4/3})\) by absorbing the first-norm term. On \(I_a\cup I_{b-1}\) the absolute difference is bounded by the larger endpoint, so \(\|D\mathbf1_{I_a\cup I_{b-1}}\|=o(T^{1/4})\). The mark costs \(O(\ell)\). One may also delete \(D_\pm\) below \(\epsilon_T T^{-1}/\ell\) for any \(\epsilon_T\to0\), since \(\|D\|_1=O(\sqrt n\,\ell)\). The squared norm removed there is \(O(\epsilon_T\sqrt T)\). Write \(D_\pm^{\rm keep}\) for these medium rows. Both deletions preserve \(\mathcal X\) up to \(o(\sqrt T)\), by contraction of \(K\).

If the original tail fails at fixed \(\eta>0\), choose \(F\le B_\eta\) supported where \(D>0\), neither endpoint is in its high set, and \(i\ne0\). This can preserve \(\|F\|\asymp T^{1/4}\). Indeed \(D-(z_a)_+-( (-z_b)_+-|z_a|)\) is \(O(T^{-1/4})\) in counting norm off the mark by the scalar floor bound and \(\|v_{b-1}\|\), so the discarded receiver energy is \(o(\sqrt T)\). At those remaining sites the full credit occurs in the signed inequality
\[
 -\langle F,K D_+^{\rm keep}\rangle+\langle F,K D_-^{\rm keep}\rangle
 \ge \|F\|^2+\langle F,C+(z_a)_++\eta q\rangle-o(\sqrt T).
                                                                    \tag{7}
\]
To see this, pair the exact identity \(D=JD-KD+2P_+D\) with \(F\), use the endpoint scalar error, and apply the cut bounds. Here \(|\langle F,JD\rangle|=O(T^{-1/2}\ell)\) since \(|\operatorname{supp}F|=O_\eta(\sqrt n)\), and the \(P_+\)-error is \(O(T^{1/8})\).

There is an additional restriction when the positive growth is spatially thin, even if the mixed transfer is large. One may keep \(F\) inside the support of \(D_+^{\rm keep}\): the added lower cutoff is \(o(q)\) and the omitted part of \(B_\eta\) is bounded by the scalar endpoint error there. If \(|\operatorname{supp}D_+^{\rm keep}|=o(\sqrt n)\), the entry bound gives \(|\langle F,KD_+^{\rm keep}\rangle|=o(\sqrt T)\). Therefore the decline term alone in (7) must be \(\gg\sqrt T\), and
\[
 \|D_-^{\rm keep}\|_1\gg T^2/\|F\|_1,\qquad
 |\operatorname{supp}D_-^{\rm keep}|\gg
 \frac{n}{|\operatorname{supp}D_+^{\rm keep}|}.
\]
The second bound follows by Cauchy–Schwarz on both supports and the \(O(T^{1/4})\) second norms. In particular both directions cannot be confined to \(o(\sqrt n)\) medium sites. If the stronger first-norm condition \(\|D_+\|_1=o(T)\) holds on the full positive drift, then \(\|F\|_1=o(T)\) by the endpoint comparison on its \(O_\eta(\sqrt n)\) sites. The same lower bound forces \(\|D_-\|_1/T\to\infty\). The mass identity
\[
 g_a-g_{b-1}=(\|D_-\|_1-\|D_+\|_1)/\sqrt n
\]
then forces \((g_a-g_{b-1})/T^{-1/2}\to+\infty\). This last restriction uses the full first norms before cutting, since a low-amplitude tail can change first norms without carrying critical energy.

Along a subsequence with \(\mathcal X=o(\sqrt T)\), (5) implies \(\|P_+D_\pm^{\rm keep}\|=o(T^{1/4})\). Because \(F\) and \(D_-^{\rm keep}\) are disjoint, their Jacobi pairing in (7) is \(o(\sqrt T)\) and the full signed credit condition falls on \(D_+^{\rm keep}\). This positive growth row itself has \(\|D_+^{\rm keep}\|\gg T^{1/4}\), by the receiver contact. Its near-negative sector relation gives
\[
 \|D_+^{\rm keep}\|^2
 \le (\sqrt p/n)\|D_+^{\rm keep}\|_1^2+o(\sqrt T),
\]
using \(\|JD_+^{\rm keep}\|=O(1)\). Thus its first norm is \(\gg T\), and its support has size \(\gg\sqrt n\). This excludes a critical tail driven by a positive endpoint increment on \(o(\sqrt n)\) sites when the mixed transfer is small.

In the other case a further subsequence has \(\mathcal X\gg\sqrt T\). The medium rows retain this positive signed pairing, and (6) gives \(\|P_+L_*\|^2\gg\sqrt T\). The fourth-moment and \(L^{4/3}\) bounds applied in the two orientations of the pairing give
\[
 \|D_+^{\rm keep}\|_1\gg T^{3/4}/\sqrt{\ell},
 \qquad \|D_-^{\rm keep}\|_1\gg T^{3/4}.
\]
The first follows by pairing \(\|K D_+^{\rm keep}\|_4\) with \(\|D_-^{\rm keep}\|_{4/3}\le\|V_a\|_{4/3}\), whose mass factor contributes \(\sqrt{\ell}\). The reverse uses \(g_{b-1}=O(1)\). The term using only the second norms is \(O(T^{3/8}\sqrt{\ell})=o(\sqrt T)\) in both orientations. The signed estimate on the diffuse growth row and the positive mixed transfer estimate with a critical common part remain open. The original first tail and the ordered nonzero-frequency Jacobi step remain open.

## Finite replay

The [checker](../../research/paley-delayed-endpoint-change-check.py) computes the two-pass scalar and replays (1), the exact mixed pairing underlying (5)–(6), and the signed pairing before the cutoff error in (7). Six primes through \(1000033\) and both orientations of three squares passed with maximum identity residual below \(5.4\cdot10^{-15}\). At \(1000033\) the endpoint energy was about \(0.258212\), the two-pass scalar \(0.249699\), and the mixed transfer \(0.0597603\). At the reverse \(997^2\) the corresponding energies were about \(15.8358\) and \(15.8267\), with mixed transfer \(0.0981769\). On each of the six sampled primes the early instantaneous mass was lower than the late one. These are finite floating-point comparisons.

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-endpoint-change-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-endpoint-change-check.py \
  --cap 0.15 --height 0.075 --primes 12553
~~~
