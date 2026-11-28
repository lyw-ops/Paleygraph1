# A persistent gain and decline split at the original endpoints

At critical total energy, the signed endpoint test can be retained on fixed spatial rows for every pair from two growing time blocks. A bulk coordinate with original mean positive credit above \(T^{-5/8}\) can be deleted from all three transport rows. The original receiver still uses every charged time. The deductions await independent review.

## Fixed rows for two time blocks

Use the [original positive-floor orbit](delayed-window-endpoint-change.md), with \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(m=b-a-1\), \(q=(b-a)/\sqrt n\), \(C=\sum_{a<s<b}U_s\), and \(\bar U=C/m\). All norms are counting norms. Assume \(\mathcal M=1+\max_{t\le b}\|z_t\|^2=O(\sqrt T)\), and put \(\ell=\log(2+T)\). The exact spectral projections are \(J=jj^{\mathsf T}\) and \(P_\pm=(I-J\pm K)/2\). Choose

\[
h=\lfloor T^{7/16}\rfloor,\qquad I=[a,a+h),\qquad H=[b-h,b).
\]

For \(A=I,H\), let \(l_A(i)=\min_{s\in A}V_s(i)\) and \(u_A(i)=\max_{s\in A}V_s(i)\). Define

\[
 G=(l_H-u_I)_+,\qquad D=(l_I-u_H)_+,\qquad L=\min(l_I,l_H),\qquad
 \Delta_{s,t}=V_t-V_s\quad(s\in I,\ t\in H).
\]

On each coordinate these are lower envelopes of \((\Delta_{s,t})_+\), \((-\Delta_{s,t})_+\) and \(\min(V_s,V_t)\), respectively. In particular the supports of \(G\) and \(D\) are disjoint. Set \(\Lambda=T^{7/32}\ell\). Uniformly over the two time blocks,

\[
 \|(\Delta_{s,t})_+-G\|+\|(-\Delta_{s,t})_+-D\|
       +\|\min(V_s,V_t)-L\|=O(\Lambda).                         \tag{1}
\]

For the early block use \(\|z_{r+k}-z_r\|\le\|z_k\|\le\sqrt{2Wk}\) where \(W=\sum_iw_i\). The first inequality follows by comparing the two trajectories starting at \(z_k\) and zero under the same nonexpansive map. To bound the coordinatewise maximum deviation, take all dyadic edges on an interval of length the least power of two \(N\ge h\) starting at \(a\). At edge length \(2^j\), the squared norm of the coordinatewise maximum absolute edge difference is bounded by the sum of the \(N/2^j\) squared norms, hence by \(2WN\). Each prefix of length less than \(h\) admits a path using at most one edge of each length. The triangle inequality gives \(\|\max_{s\in I}|z_s-z_a|\|=O(\sqrt h\log(2+h))\). Every state used here is before \(b\). For the late block, summing the absolute velocities bounds the coordinatewise maximum deviation from \(z_{b-1}\), or from \(z_b\) for \(z_{t+1}\), in counting norm by \(O(hT^{-1/4})\). The scalar negative activation is 1-Lipschitz. Together these bounds control the widths \(u_I-l_I\), \(u_H-l_H\) and prove (1).

## Removing high original credit from the persistent rows

Let \(E=\{0\}\cup\{i:\bar U_i>T^{-5/8}\}\). The [signed two-window loss](delayed-window-persistent-affine-output.md#a-signed-overlap-bound-for-two-actual-time-windows) applies to \(I\) and gives

\[
 \langle\bar U,D\rangle_{i\ne0}\le\langle\bar U,\bar V_I\rangle_{i\ne0}
       =O(\mathcal M/h+\tau)=O(T^{1/16}).                       \tag{2}
\]

Here \(\bar V_I\) is the time average of \(V_s\) on \(I\). The endpoint \(V_{b-1}\) bounds both \(G\) and \(L\). By the [charged endpoint overlap](delayed-window-schur-credit-tail.md#negative-projection-and-endpoint-errors), \(\langle\bar U,V_{b-1}\rangle_{i\ne0}=O(1)\). Thus the bulk first norms on \(E\) are \(O(T^{11/16})\) for \(D\) and \(O(T^{5/8})\) for \(G,L\).

The [prime moment estimate for an endpoint restriction](delayed-window-endpoint-change.md#the-endpoint-terms-remaining-after-compensation) applies to any \(0\le f\le V_a\) or \(0\le f\le V_{b-1}\). In its proof use \(\|f\|^2\le\langle f,V_s\rangle\) and take \(r=2\). In both cases it gives

\[
 \|f\|^2\ll T^{1/8}\sqrt\ell\,\|f\|+T^{-1/4}\sqrt\ell\,\|f\|_1 .  \tag{3}
\]

Use \(D\le V_a\) and \(G,L\le V_{b-1}\). Equation (3) bounds the squared norm removed by \(E\setminus\{0\}\) by \(O(T^{7/16}\sqrt\ell+T^{1/4}\ell)\) for all rows. The marked values are \(O(\ell)\). The same estimate lets us delete values above \(A_0 T^{-1/4}\sqrt\ell\) for sufficiently large fixed \(A_0\), since their first norm is at most their squared norm divided by the cutoff. Deleting values below \(\rho=T^{-17/16}\) costs at most \(\rho O(\sqrt n\ell)=O(T^{7/16}\ell)\) in squared norm. Write \(G',D',L'\) for the three rows on \(E^c\) with both height cuts. The total counting-norm error for each row is \(O(\Lambda)\).

On \(\operatorname{supp}G'\) the state stays negative throughout \(H\), on \(\operatorname{supp}D'\) it stays negative throughout \(I\), and on \(\operatorname{supp}L'\) it stays negative throughout both. In each case \(V_s\ge\rho\) at the indicated times and \(U_s=w_i/V_s=O(T^{-47/16})\) off the mark. The cutoff in (2) uses time averaging on the early block. The single endpoint bound \(O(T^{1/8})\) for this overlap gives \(O(T^{1/2}\sqrt\ell)\) in (3) at the same credit height.

## Signed transport with the full receiver debit

Let \(B_\eta=[(-z_b)_+-|z_a|-C-\eta q]_+\) off the mark. Form the coordinatewise error

\[
 e=\max_{s\in I}|z_s-z_a|+\max_{t\in H}|z_{t+1}-z_b|
             +\max_{t\in H}|v_t|+2\sqrt{\tau/n}\,\mathbf1_{i\ne0} .
\]

The maximum of the squared velocities is bounded coordinatewise by their sum, so \(\|\max_{t\in H}|v_t|\|=O(\sqrt h T^{-1/4})\). Thus \(\|e\|=O(\Lambda)\). At a coordinate where \(F_0=[B_\eta-e]_+>0\), every pair \((s,t)\in I\times H\) satisfies

\[
 V_t-V_s\ge F_0+C+(z_s)_++\eta q.                              \tag{4}
\]

This uses \(|V_r-(-z_r)_+|\le\sqrt{w_i}\) and the displacement from \(z_t\) to \(z_{t+1}\). In particular \(F_0\le G\), with \(G\ge \eta q\) on its support. Take \(F=F_0\mathbf1_{\operatorname{supp}G'}\). Equations (1)–(3) imply \(\|B_\eta-F\|=O(\Lambda)=o(T^{1/4})\). Equation (4) keeps the full \(C\). The original receiver itself is disjoint from \(E\), for large \(T\), because \(C_i\le(-z_b(i))_+=O(\ell)\) there.

For \(s\in I,t\in H\), \(\|P_+\Delta_{s,t}\|\le\|v_s\|+\|v_t\|=O(T^{-1/8})\) and \(\|J\Delta_{s,t}\|=O(\ell)\). Using \(K=2P_++J-I\), pair (4) against \(F\), then use (1) and the cuts. Uniformly for every such pair,

\[
 \boxed{\quad -\langle F,KG'\rangle+\langle F,KD'\rangle
 \ge \|F\|^2+\langle F,C+(z_s)_++\eta q\rangle-O(T^{15/32}\ell). \quad} \tag{5}
\]

The mixed interaction is also uniform over the block pair. For each \(s,t\) the identity for the disjoint splitting is

\[
 \langle(\Delta_{s,t})_+,K(-\Delta_{s,t})_+\rangle
       =2\|P_+\min(V_s,V_t)\|^2+O(T^{1/8}+\ell).
\]

It follows by expanding against \(2P_++J-I\) as in the [two-endpoint split](delayed-window-endpoint-change.md#growth-decline-and-their-common-endpoint-part). Replacing all three rows by the persistent cut versions costs \(O(T^{1/4}\Lambda)\), so

\[
 \langle G',KD'\rangle=2\|P_+L'\|^2+O(T^{15/32}\ell).              \tag{6}
\]

Consequently, in the critical mixed-transfer case the common component carrying positive-sector energy can be selected on the same low-credit negative sites throughout the two blocks. A subcritical mixed transfer still leaves the signed growth interaction in (5). Estimating these interactions uniformly through the primes is open, as is the first tail outside the critical energy regime. The subsequent Jacobi step remains open.

## A lower credit cap with logarithmic losses

The same argument reaches the scale \(T^{-3/4}\) up to a logarithmic factor. For large \(T\), set \(h=\lfloor\sqrt T/\ell^4\rfloor\), delete \(\bar U>T^{-3/4}\ell^7\), and use the lower height \(\rho=T^{-1}\ell^{-3}\). Keep the same upper height as before. The early maximum deviation is \(O(T^{1/4}/\ell)\) and the late deviation is \(O(T^{1/4}/\ell^4)\). The early average overlap is \(O(\ell^4)\), so the bulk first norm removed from \(D\) is \(O(T^{3/4}/\ell^3)\). The corresponding bound for \(G,L\) is \(O(T^{3/4}/\ell^7)\). By (3), deleting high credit costs at most \(O(T^{1/2}/\ell^{5/2}+T^{1/4}\ell)\) in squared norm. The low height cut costs \(O(T^{1/2}/\ell^2)\) in squared norm, and \(\rho\) still exceeds the bulk negative activation at \(z=0\). Therefore the same uniform conclusions (4)–(6) hold with \(O(T^{1/4}/\ell)\) receiver norm error and \(O(\sqrt T/\ell)\) pairing error. In particular the retained transport uses only sites with full cumulative credit \(C_i=O(T^{1/4}\ell^7)\), including on the common negative component.

## Finite replay

The [checker](../../research/paley-delayed-persistent-endpoint-split-check.py) tests the two-time loss after averaging on the early block and the exact mixed-sector identity at every pair of times. It also checks (4) and the finite error terms in (5). The first replay covers six primes through \(1000033\) and both orientations of three square orders. The largest loss and mixed identity residuals were below \(3.0\cdot10^{-15}\) and \(6.0\cdot10^{-17}\), respectively. At \(1000033\) the default cuts give an empty retained receiver and the endpoint mixed interaction before cutting is about \(0.05976\). A second replay with a smaller height cutoff and a stricter credit cap gives a nonzero retained interaction in seven of eight cases. At \(12553\) it deletes 546 bulk sites, with mixed interaction \(0.03683\) and retained receiver energy \(0.0005603\). At the reverse \(313^2\) the readings are 36 sites, \(0.08997\) and \(8.6096\). These are finite floating-point comparisons.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-persistent-endpoint-split-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-persistent-endpoint-split-check.py --eta 0.001 --cap 0.25 --height-floor 0.02 \
  --primes 29 997 12553 100049 --square-roots 31 313
~~~
