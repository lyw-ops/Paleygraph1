# Exterior negative differences for the common receiver probe

The positive-floor common probe has an exterior representation using the first differences of the actual negative activations at both endpoints. A spatial inverse on the receiver removes the entire internal term. The construction works at every \(H=o(T)\) from the receiver-growth comparison and requires no receiver persistence beyond the hypotheses of the original paired-probe lower bound. The directional local switching alternative is unnecessary for this representation. The deductions await independent review.

## An instantaneous spatial inverse

Use the [common-probe lower bound](delayed-window-passage-receiver-paired-probes.md#a-common-probe-for-the-aligned-displacement) on the original positive-floor orbit. Retain its actual receiver \(f\), \(\|f\|_1=\beta T\), \(R=T^{1/4}\), comparison lag \(H\), direction \(\sigma\), scale weights \(w_j(t)\), and current probe \(p_t=f\psi(|V_{t+H}-V_t|/f)\). Let \(I\) be the time interval of order \(H\) containing the weights and \(J_*\) the number of scales. Here \(J_0\) denotes the spatial constant projection and \(\nabla\) the backward time difference. The lower bound is
\[
 -\sigma\sum_{j,t}w_j(t)\langle p_t,P_-\Delta_H U_t\rangle\gg R^2.
 \tag{1}
\]
Partition the support of \(f\) into a bounded number of fixed pieces \(G\) of size at most \(c\sqrt n\) for sufficiently small fixed \(c\). For one piece and time let \(p=\mathbf1_Gp_t\) and \(E=\operatorname{supp}p\), and set
\[
 L_E=I_E+K_{E,E},\qquad \widehat p=L_E^{-1}p_E .
\]
Here \(I_E\) is the identity on coordinates in \(E\). By flatness \(K_{E,E}\) has \(1\)-, \(2\)- and \(\infty\)-operator norms at most \(1/4\), so the inverse is bounded in these norms. In particular \(\|\widehat p\|_1\ll\|f\mathbf1_G\|_1\) and \(\|\widehat p\|\ll R\). The identity below uses the same \(E\) at both endpoints, even if \(E\) changes with \(t\).

Put \(B_s=\nabla V_s\) and \(r_s=2P_+\nabla v_s+J_0 B_s\). The actual sector identities give \(P_-B_s=P_-U_s\) and \(KB_s=-B_s+r_s\), since \(P_+V_s=P_+v_s\). Hence
\[
 K_{E,E^c}(B_s)_{E^c}=-L_E(B_s)_E+(r_s)_E.
\]
Using the symmetry of \(L_E\) and the sector identities again yields the exact formula
\[
 \langle p,P_-U_s\rangle
 =-\langle\widehat p,K_{E,E^c}(B_s)_{E^c}\rangle
  +\langle\widehat p,(r_s)_E\rangle
  -\langle p,P_+\nabla v_s+J_0 B_s\rangle .
 \tag{2}
\]
Take the difference of (2) at \(s=t+H\) and \(s=t\). The aggregate absolute error over scales and pieces is \(O(RH^{1/4})=o(R^2)\). Indeed the one-lag loss bounds the sum of norms of velocity and normalized mass differences by \(O(H^{1/4})\) on each of the two intervals, as in the paired-probe estimate. This bound does not depend on how the current supports change. Thus (1) gives
\[
 \sigma\sum_{j,t,G}w_j(t)
 \langle \widehat p_{t,G},K_{E_{t,G},E_{t,G}^c}
                    (\Delta_H\nabla V_t)_{E_{t,G}^c}\rangle\gg R^2.
 \tag{3}
\]
Only exterior negative activations occur in (3). In particular the internal positive-source debit from the common-probe comparison has canceled through the exact sector and spatial identities. The transformed probe can be signed. The same formula applies separately to the matched probes and to their common or difference pieces, with the original signs in the paired contrast.

## A joint positive-height cut on the four negative rows

Write the source in (3) as \(V_{t+H}-V_{t+H-1}-V_t+V_{t-1}\). Fix \(1\le P=o(\sqrt T)\). For each of the four actual centers \(s\in\{t-1,t,t+H-1,t+H\}\), let \(\overline U_P(s)\) be the mean of \(U_{s+\ell}\) for \(|\ell|\le P\) among the actual times \([a,r]\). All four centers are in this range. Use one mask \(N_t\) for all four negative rows, excluding the mark and keeping only bulk sites with
\[
 \max_{s\in\{t-1,t,t+H-1,t+H\}}\{U_s,\overline U_P(s)\}\le\lambda .
 \tag{4}
\]
The complement of \(E\) remains in the exterior operator. By flatness and the first-norm bound on \(\widehat p\), a unit of deleted first mass costs at most \(O(\|f\mathbf1_G\|_1/\sqrt n)\).

Each pairing of one removed negative row with one tested positive mean uses offsets of size at most \(P+1\) about lag zero or lag \(H\). In the across-endpoint case, for each offset the valid \(t\) form a subinterval of \(I\). At the boundary pairs replace each shifted state by its unshifted endpoint at cost \(O(R A_{P+1})\) in squared distance, with \(A_d=\max_{0\le h\le d}\|z_h\|\). Monotonicity bounds the unshifted loss on that subinterval by \(\mathcal D_H(I)\). The within-endpoint comparison costs \(O(A_{P+1}^2)\). Thus the same argument as for the [common positive-source mask](delayed-window-passage-receiver-paired-persistence.md#charging-auxiliary-lags-to-the-original-lag), now with \(U,V\) interchanged, bounds the aggregate deleted first mass by
\[
 O\!\left(\frac{\mathcal D_H(I)+R A_{P+1}+A_{P+1}^2}{\lambda}
                 +\frac{H\tau R^2}{n\lambda^3}\right).
 \tag{5}
\]
For the floor term, the set where a mean or instantaneous positive row exceeds \(\lambda\) has size \(O(R^2/\lambda^2)\) at each time. Averaging the nonnegative pair losses over the available offsets gives no factor of \(P\), and the combined triangular weights are bounded. The mark costs \(O((\beta/\sqrt T)\sqrt{H E_{P+1}})=o(R^2)\) separately, where \(E_{P+1}\) is the ordinary velocity energy on the enlarged endpoint intervals. This uses the Lipschitz negative activation and \(E_{P+1}=O(\sqrt H)\).

Take \(\lambda=\max(T^{-3/4},C\beta(\mathcal D_H(I)+R A_{P+1}+A_{P+1}^2)/T)\) with large fixed \(C\). At late times the shifted-lag increment term \(R A_{P+1}+A_{P+1}^2\) in the estimates can be replaced by \(O(P+1+(P+1)^2/R^2)\) by the late speed bound. Combining (3)–(5) gives a scale and piece with
\[
 \sigma\sum_t w_j(t)\langle\widehat p_{t,G},K_{E_{t,G},E_{t,G}^c}
      (N_t\Delta_H\nabla V_t)_{E_{t,G}^c}\rangle\gg R^2/J_* .
 \tag{6}
\]
The four rows have a single mask, so their differences are taken before any decomposition into signs. The root, the entire local debit and the exterior sites with high positive activation in the four specified neighborhoods have been removed. The earlier positive-source formulation has a different height condition on its sources. A prime-uniform signed bound on the actual double difference in (6) would exclude this receiver-growth alternative. The other first-tail branches and the original credited tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-negative-resolvent-check.py) constructs the receiver, current overlapping-time probes, and four negative rows from the original positive-floor orbit. It compares (2) on the synchronized difference against a direct negative-sector projection, and checks the joint-mask mass bound with the floor term and the flat transport error. The maximum absolute identity residual over both settings at \(p=997,12553,100049\) was below \(6.6\times10^{-18}\). At \(p=100049\) in the default early pair \((7,20)\), the weighted projected score was about \(6.93\times10^{-4}\), the exterior score before the cut was \(6.63\times10^{-4}\), and the pruned score was \(6.64\times10^{-4}\). These are floating-point checks with finite parameter choices. They do not establish the prime-uniform signed bound.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-negative-resolvent-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-negative-resolvent-check.py --primes 997 12553 100049 \
  --source-radius 4 --height-factor .02 --theta .005 --block 2 --credit-cap 1
~~~
