# Small negative warm work forces synchronized cold concentration on short windows

Use the genuine cold and warm zero starts, the original receiver \(S\), and the combined retained negative exact-order probe \(g\) on the physical sites. Keep the R295 marked comparison and full price, with the qualifying prime limit at fixed sufficiently large \(M\). The existing occupation representation uses the actual warm positive factor on \(S^c\setminus\{0\}\), up to \(O_M(1+N/G)\), with \(N=T^{1/4}\) and \(G=\log(2+T)\). The following refines the reciprocal debit on a negative part of that same probe. [Original occupation representation](round-296-warm-bank-reciprocal-occupation-dual.md) · [Original comparison](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## A common small set for all sampled shifts

Let \(q\mid n\) be a genuine quotient order, let \(V\subset S^c\setminus\{0\}\) be a set where \(g_i\le-\sigma\sqrt{q/n}\) for a fixed \(\sigma>0\), and let \(J\subset[a_0+1,m)\) be consecutive, of length \(h\). Write \(f=1/(nT)\), \(c_{si}=C_s^y(i)>0\), and \(d_{ti}=C_t^x(i)=[x_t(i)]_+\). For an integer \(L\ge0\), all shifts \(|j|\le L\) are taken at real clocks. Require \(J+[-L,L]\subset[0,b)\). Then
\[
 D_V=\sum_{s\in J,i\in V}(-g_i)c_{si},\qquad
 \delta=\frac{D_V}{\sigma h/\sqrt{qT}},\qquad
 \alpha_{si}=\frac1{2L+1}\sum_{j=-L}^L d_{s+j,i}.
\]
Use a single upper bound \(B\) on \(\sum_{s\in J,i\in V} f\alpha_{si}/c_{si}\). The true cross-floor lag losses give \(B\ll L+1\), by averaging their separate \(O(1+|j|)\) bounds. One may use smaller bounds that deduct the mark and the already priced receiver contact. The reciprocal identity is physical: \(A_s^y(i)c_{si}=f\) for \(i\in V\). [Cross-floor lag loss on the original clocks](round-296-full-marked-near-time-warm-debit.md#sum-the-genuine-cross-floor-loss-at-every-small-lag)

In a late interval starting at \(s_0\ge c_0 T\), with \(s_0-L\ge c_0 T/2\) for a fixed \(c_0>0\), one can instead use \(B\ll_{c_0}1+L^2/N^2\). In fact the true warm--cold gap is \(O(1)\) at the first clock, and the cold one-step speed there and at the shifted clocks is \(O_{c_0}(N^{-1})\). The initial lag-\(j\) squared gap is therefore \(O_{c_0}(1+j^2/N^2)\). The exact loss telescope bounds the reciprocal cost on \(J\) by half this initial square plus the floor injection \(h(n-1)f=O(1)\). Average over \(j\). In particular sampling the whole range \(|j|\lesssim N\) on a late interval retains a bounded contact allowance.

For \(a>0\) put \(E=\{(s,i)\in J\times V:c_{si}\ge a\sqrt f\}\), and put \(\Lambda=Bq\sqrt T/h\). Counting and reciprocal contact respectively give
\[
 \frac{|E|}{hn/q}\le\frac{\delta}{a},\qquad
 \frac{\displaystyle\sum_{(s,i)\in(J\times V)\setminus E}\alpha_{si}}
      {h\sqrt n/q}\le\Lambda a.                                      \tag{1}
\]
The first inequality uses the minimum negative weight on \(V\). For the second, on the complement of \(E\) one has \(\alpha_{si}\le (a/\sqrt f) f\alpha_{si}/c_{si}\). On that complement the actual warm state satisfies \(y_s(i)<(a-a^{-1})\sqrt f\). In particular a small debit forces most of the selected site-times to be warm negative on any region \(V\) of size comparable to \(n/q\), when \(a<1\) and \(\delta/a\) is small.

## Localize the literal cold mass to frequent warm visits

For simplicity take \(J\) to be a union of consecutive blocks \(J_j\) of equal length \(h_0\ge 4L+1\). Trimming fewer than \(h_0\) clocks in an application only restricts the negative debit to a subset. Let \(J_j^\circ\) remove \(L\) clocks from each end, and suppose
\[
 \sum_{t\in J_j^\circ,i\in V}d_{ti}\ge\kappa h_0\sqrt n/q                \tag{2}
\]
on each block, for some \(\kappa>0\). This hypothesis follows on a fixed-radius negative-band neighborhood from the genuine Fejér occupation bound, when \(h_0\) is a sufficiently large constant times \(q\), the cores lie in the original interior, and the neighborhood remains in a negative height band of the combined probe after deleting \(S\) and the mark. It can also be tested directly, without a band hypothesis. Here \(q\le\sqrt T\), and the mark contribution \(O(T)\) on the entire trajectory is \(o(h_0\sqrt n/q)\) for \(h_0\gtrsim q\). The cold factor on \(S\) vanishes on these clocks. [Fejér occupation lower bound](round-296-warm-bank-fejer-occupation-transfer.md#a-genuinely-negative-band-forces-nearby-positive-occupation-off-the-receiver)

For \(t\in J_j^\circ\), define
\[
 \omega_j(t,i)=\frac{\#\{s:|s-t|\le L,\ (s,i)\in E\cap(J_j\times V)\}}{2L+1},
 \qquad F_j=\{(t,i)\in J_j^\circ\times V:\omega_j(t,i)\ge 1/2\}.
\]
Each exceptional warm site-time contributes total weight at most one to the sum of \(\omega_j\). Nonnegativity and the full lag window in the core therefore give both
\[
 |F_j|\le 2|E\cap(J_j\times V)|,\qquad
 \sum_{(t,i)\in(J_j^\circ\times V)\setminus F_j}d_{ti}
 \le 2\sum_{(s,i)\in(J_j\times V)\setminus E}\alpha_{si}.                 \tag{3}
\]
For the second inequality, a cold visit in the core appears with weight \(1-\omega_j(t,i)\) in the sum on the right before its factor two. Boundary visits also enter that sum with nonnegative weights. This uses the literal cold height and one common exceptional warm set for all lags.

Fix \(0<\xi<1/2\) and choose \(a=\min(1/2,\kappa\xi/(4\Lambda))\). Under (2) the actual reciprocal cost is positive, so an admissible \(B\) is positive. Markov applied to the two sums in (1) gives, outside at most a \(2\xi\) fraction of blocks,
\[
 \begin{aligned}
 |F_j|&\le \frac{2\delta}{a\xi}\,h_0 n/q,\\
 \sum_{(t,i)\in F_j}d_{ti}&\ge \frac{\kappa}{2}h_0\sqrt n/q,\\
 \sum_{t\in J_j^\circ,i\in V}d_{ti}^2&\ge
       \frac{\kappa^2 a\xi}{8\delta}\,\frac{h_0}{q}.                 \tag{4}
 \end{aligned}
\]
Indeed at most a fraction \(\xi\) of the blocks has more than \(\delta h_0n/(a\xi q)\) exceptional warm visits. At most a fraction \(4\Lambda a/\kappa\le\xi\) has complementary \(\alpha\)-mass exceeding \(\kappa h_0\sqrt n/(4q)\). Apply (2)–(3) on the other blocks and then Cauchy–Schwarz. If \(q\asymp\sqrt T\) and \(h\asymp T\), the normalization of \(D_V\) is of order \(N\). If \(D_V=o(N)\), choose a valid \(B\ge1\) with \(B\delta=o(1)\), and take \(4L+1\le h_0\). For example use \(\xi=(B\delta)^{1/3}\) eventually. On late intervals one may take \(L\asymp N\) with \(B\) bounded. On a fraction \(1-o(1)\) of the blocks, a positive fraction of the cold first mass then lies on a set of \(o(h_0 n/q)\) cold site-times. Each such site-time has at least half of its nearby warm visits in the same exceptional set.

## A payable subclass stated using observed short-window tails

For any \(A_0>0\) the first two bounds in (4) also give
\[
 \sum_{t\in J_j^\circ,i\in V}(d_{ti}-A_0/\sqrt n)_+
 \ge \left[\frac{\kappa}{2}-\frac{2 A_0\delta}{a\xi}\right]_+
       h_0\sqrt n/q .
\]
Indeed the part of the cold mass on \(F_j\) below the cap costs at most \(A_0|F_j|/\sqrt n\). If a fraction \(\zeta\) of the cores has this tail at most \(\kappa h_0\sqrt n/(4q)\) for a fixed \(A_0\), take \(\xi=\zeta/4\). Some such core obeys (4), which forces \(\delta\ge\kappa a\zeta/(32A_0)\). This criterion allows unbounded squared height in every core. For bounded reciprocal allowance, it suffices to have truncated first-mass regularity on a fixed positive fraction of the mesoscopic windows.

Suppose (2) holds and that at least a fraction \(\zeta>0\) of the blocks has cold squared height at most \(A h_0/q\) on its core in \(V\), for fixed \(A\). Use \(L=0\), \(\xi=\zeta/4\), and the same-clock \(B=O(1)\). At least one of these blocks obeys (4), so
\[
 D_V\ge \frac{\sigma h}{\sqrt{qT}}\,
        \frac{\kappa^2 a\zeta}{32A}.                                    \tag{5}
\]
This is a debit of order \(N\) for the stated \(q,h\) scales. The test permits the other windows to have arbitrarily large squared height. With \(\mathcal U\) an upper bound for all signed off-receiver work outside \(J\times V\), the first-gate expression before the positive part is at most
\[
 \mathcal U+e_J[\tau]+\sum_{s<b}w_s-L_{\rm old}-D_V+O_M(1+N/G),
\]
where \(L_{\rm old}\) is the original shortage, distinct from the lag radius \(L\) here. The warm occupation being subtracted is part of the original signed bank. The original row price, both marked windows, and the other contributions remain at their original inputs. A prime-uniform proof of enough negative-probe geometry and short-window energy regularity, or a signed bound paying the resulting concentration directly, is still needed.

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=97\) trajectories on the two windows \([3,9)\) and \([9,15)\), on the previously used auxiliary order-eight negative band. It verifies the reciprocal contact against the exact cross-floor loss, the warm depth at the threshold, the core multiplicities in (3), and the literal cold mass and squared height estimates. For radius \(L=1\) and threshold \(a=1\), the synchronized sets contain \(43\) and \(44\) of \(72\) core site-times and carry cold first masses about \(9.39988\) and \(9.33105\), out of \(9.43381\) and \(9.35881\). The finite probe is an auxiliary exact-order cosine. The concentration implication on prime sequences follows from (1)–(4).
