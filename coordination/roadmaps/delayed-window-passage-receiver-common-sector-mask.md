# A common sector mask for the two receiver blocks

The two actual receiver blocks admit one fixed mask that separates their positive and negative activations in counting norm with a power saving. The same estimate holds at every actual time in the blocks. Critical receiver growth then requires overlap with the near-minus-one spectrum of one compressed Paley operator. The deductions await independent review.

## Local mass and two-block contact

Use the original positive-floor orbit at critical energy, with \(n=(p-1)/2\asymp T^3\), \(R=T^{1/4}\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(r=b-1\). The [short-block receiver comparison](delayed-window-passage-receiver-short-block-resolvent.md#the-fixed-receiver-and-its-synchronized-comparisons) supplies an actual pair \(u<v\), \(H=v-u=o(T)\), and a fixed receiver \(0\le f\le B_\eta\) of norm \(O(R)\) with \(\langle f,V_v-V_u\rangle\gg R^2\). Write \(G=\operatorname{supp}f\) off the mark. Keep the entire original positive credit \(C\), for which \(\|\mathbf1_G C\|=O(R)\).

Take a block \(I_0\) of length \(L=\lfloor T^{11/24}\rfloor\) in \([a,r-H]\) with \(u\) as one endpoint, and put \(I_1=I_0+H\). Use bars with block subscripts for the actual means. Lag contraction gives \(\|\bar V_1-\bar V_0-(V_v-V_u)\|=O(\sqrt L)=o(R)\), and the same bound compares individual rows to their own block mean. Thus the signed margin persists over both block means and every aligned pair of times.

The [local mass telescope](delayed-window-passage-receiver-short-block-resolvent.md#many-actual-pairs-with-a-common-input-band) gives
\[
 \|\bar U_j\|_1+\|\bar V_j\|_1\ll \sqrt n\,T^{1/48},\qquad j=0,1.
 \tag{1}
\]
Indeed the mean of \(g_t^2\), the squared normalized activation mass, is \(O(1+R^2/L)\). The marked recursion also gives \(\bar U_j(0)+\bar V_j(0)=O(T^{1/48})\). To see this, sum the squares for the recursion \(|z_{t+1}(0)|\le |z_t(0)|/2+O(g_t)\), with starting squared mark at most \(O(R^2)\), and use Cauchy–Schwarz over the block. The time-mean velocity has norm \(O(R/L)\) by the state-space telescope.

The same-floor loss at each relative offset, summed over the two blocks as in (2) of the short-block comparison, gives the bulk estimates
\[
 \langle\bar U_j,\bar V_k\rangle_{\rm bulk}
       \ll R^2/L+\tau=O(T^{1/24})\qquad(j,k\in\{0,1\}).    \tag{2}
\]
For each offset the loss is at most \(O(R^2)\), also for the opposite blocks at lag \(H\) plus the offset. Divide the \(O(L)\) loss bounds by \(L^2\). This estimate uses the actual same-floor activation product and the bulk floor.

## A single mask with small norm leakage at both endpoints

Use \(\lambda=T^{-31/48}\) and \(\nu=T^{-17/16}\). Off the mark, form \(N\) by including \(G\) and every point satisfying \(\max_j\bar U_j\le\lambda\) and \(\max_j\bar V_j\ge\nu\). Write \(E=N^c\). The mask is independent of the choice of aligned pair inside the blocks and has \(|N|/n=O(T^{-3/8})\). This follows from the second norms of the negative means, the lower threshold \(\nu\), and \(|G|=O(\sqrt n)\).

Inside \(N\setminus G\), (2) gives \(\|\mathbf1_{N\setminus G}\bar U_j\|_1\ll \nu^{-1}T^{1/24}\). Multiplying by the positive height cap gives squared norm \(O(T^{11/24})\). On \(G\), nonnegativity and the full original credit give \(\|\mathbf1_G\bar U_j\|\le O(R/L)\), including the possible one row at \(a\) outside the charged credit. Thus \(\|\mathbf1_N\bar U_j\|=O(T^{11/48})\).

For the negative row on \(E\), the part where both negative means are below \(\nu\) has squared norm \(O(\nu\sqrt n\,T^{1/48})=O(T^{11/24})\) by (1). On the part where a positive mean exceeds \(\lambda\), (2) gives negative first mass \(O(T^{1/24}/\lambda)\). To convert this to a squared-norm estimate, cap the negative means at \(C_0 T^{-23/96}\). Indeed \(P_+\bar V_j=P_+\bar v_j\), so the [four-shift height argument](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites), with (1) in place of bounded normalized mass, gives for \(0\le F\le\bar V_j\)
\[
 \|F\|^2\ll T^{13/96}\|F\|+T^{-23/96}\|F\|_1 .             \tag{3}
\]
Here \(\|\bar V_j\|_{4/3}\ll n^{1/4}T^{13/96}\), the constant sector contributes \(O(T^{1/48}\|F\|)\), and the positive sector is bounded by the mean velocity. On the part exceeding the cap the second term of (3) is absorbed for large fixed \(C_0\), leaving squared norm \(O(T^{13/48})\). The capped negative mass on the high-positive set costs \(O(T^{43/96})\) in squared norm. The marked mean is smaller by (1). Combining these estimates yields
\[
 \|\mathbf1_N\bar U_j\|+\|\mathbf1_E\bar V_j\|=O(T^{11/48}).    \tag{4}
\]
For every actual time in either block, the difference from its respective activation mean has norm \(O(\sqrt L)=O(T^{11/48})\). Thus (4) holds for the individual rows on both blocks with the same mask. This uses the original positive floor throughout. The gain over the critical size \(R\) is \(T^{-1/48}\).

## Which compressed modes can carry the signed growth

Put \(Q_0=K+J_0\), a real symmetric involution. Let \(A_N=(Q_0)_{N,N}\) and \(A_E=(Q_0)_{E,E}\), acting on the indicated coordinate spaces. Since \(P_+V_t=P_+v_t\), \(P_-U_t=-P_-v_t\), and normalized mass at every included time differs from the block mean by at most \(O(T^{11/48})\), (4) implies
\[
 \|(I_N+A_N)(V_t)_N\|+\|(I_E-A_E)(U_t)_E\|=O(T^{11/48}) .   \tag{5}
\]
For the first bound use \(Q_0V_t+V_t=2P_+V_t+2J_0V_t\) and subtract the contribution from \((V_t)_E\). For the second use \(Q_0U_t-U_t=-2P_-U_t\) and subtract the contribution from \((U_t)_N\). The same bounds hold for both averaged rows.

Let \(\Pi_N^-\) be the spectral projection of \(A_N\) onto \([-1,-1+T^{-1/96}]\). Equation (5) gives \(\|(I_N-\Pi_N^-)(V_t)_N\|\ll T^{23/96}=o(R)\) uniformly on the two blocks. Since \(f\) is supported on \(G\subset N\), every critical aligned comparison has
\[
 \langle\Pi_N^- f,(V_{t+H}-V_t)_N\rangle\gg R^2,
 \qquad \|\Pi_N^- f\|\gg R .                                \tag{6}
\]
The corresponding positive projection of \(A_E\) lies within \(T^{-1/96}\) of \(+1\) and contains the positive block rows up to \(o(R)\), by the second half of (5).

The near-extreme modes in (6) have small exterior coupling. For \(L_N=(Q_0)_{E,N}\), the involution identity is \(L_N^* L_N=I_N-A_N^2\). Thus \(\|L_N\Pi_N^-\|\le\sqrt2\,T^{-1/192}\). Replacing \(Q_0\) by \(K\) in this coupling adds at most \(\sqrt{|N|/n}\) from the constant column. In particular a probe of norm \(O(R)\) supported entirely outside \(N\) has subcritical transfer from \(\Pi_N^-(V_{t+H}-V_t)_N\). The remaining spectral question is the overlap in (6) on the actual credited sites inside \(N\), which is needed for a critical receiver growth. The original first tail remains open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-common-sector-mask-check.py) constructs the block means and the common mask on the original positive-floor orbit. It checks the two-block contact budgets, the compressed-sector residual bounds at each actual time, and the exterior leakage identity. It also evaluates the negative spectral projection directly when the finite compression is small. Both settings at \(p=997,12553,100049\) pass, with maximum residual in the exterior leakage identity below \(1.6\times10^{-15}\). The direct spectral check runs at \(p=997\). These are finite floating-point checks at chosen height factors. The marked component contributes order one to the measured finite negative leakage, and the samples do not estimate an asymptotic rate.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-common-sector-mask-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-common-sector-mask-check.py --primes 997 12553 100049 \
  --width-factor 1.25 --positive-factor .04 --negative-factor .42 --block 2 --credit-cap 1
~~~
