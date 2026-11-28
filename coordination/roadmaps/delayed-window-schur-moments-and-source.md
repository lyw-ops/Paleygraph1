# Schur kernel moments and an opposite-occupation source cut

The effective centered reflection in the same-threshold capped tail preserves the fixed-degree prime Jacobi moment comparison, uniformly over the deleted sets used in that tail. The actual charged row also permits a further source cut based on its opposite activation on the same window. The deductions await independent review.

## Fixed-degree moment comparison after the Schur projection

Keep the notation of the [same-threshold capped tail](delayed-window-schur-credit-tail.md#the-same-threshold-capped-tail). Thus \(P=(I-J-K)/2\), \(\Omega=E^c\), and
\[
 L_E=K_{\Omega\Omega}
       +2P_{\Omega E}P_{EE}^{-1}P_{E\Omega}
       +J_{\Omega\Omega}-J_\Omega .
\]
The moment argument below holds for any \(E\) with \(|E|=O(\sqrt n)\) and \(\|P_{EE}^{-1}\|_{\infty\leftarrow\infty}=O(1)\). Both bounds hold for the actual high-credit set in the capped tail, including at the upper end of the orbit's energy range.

Write \(k_i(h)=\sqrt nK_{hi}\) and \(\ell_i(h)=\sqrt n(L_E)_{hi}\). For \(i\in\Omega\) put \(b_i=P_{EE}^{-1}P_{Ei}\). The entry bound off \(E\) and the inverse bound give
\[
 \|b_i\|_\infty\ll n^{-1/2},\qquad
 \|b_i\|_1\ll |E|/\sqrt n,\qquad
 \|b_i\|_2\ll (|E|/n)^{1/2}.
\]
Since \(2P_{\Omega E}=-(K+J)_{\Omega E}\), the exact column formula is
\[
 \ell_i(h)=k_i(h)-\sum_{v\in E}b_i(v)k_v(h)+c_i
 \quad(h\in\Omega),\qquad
 c_i=\sqrt n(1/n-1/|\Omega|)-\frac{\sum_{v\in E}b_i(v)}{\sqrt n}.
                                                                    \tag{1}
\]
In particular \(|c_i|=O(|E|/n)\), and the right side, viewed on all of \(\widehat Q\), is uniformly bounded.

Let \(Z_i=\sqrt{p/n}\cos\Theta_i\) for independent uniform angles \(\Theta_i\) at the distinct input positions. For each fixed \(r\ge1\) and any list \(i_1,\ldots,i_r\in\Omega\), including repeats, the [prime moment comparison for the uncapped Jacobi kernel](delayed-window-mixed-difference-spikes.md#a-lower-moment-outside-the-exceptional-shifts) gives
\[
 \boxed{\qquad
 \mathbb E_{h\in\Omega}\prod_{j=1}^{r}\ell_{i_j}(h)
 -\mathbb E_{h\in\widehat Q}\prod_{j=1}^{r}k_{i_j}(h)
     =O_r(|E|/n) .
 \qquad}                                                           \tag{2}
\]
To prove this, first average the right side of (1) over all rows, at a cost \(O_r(|E|/n)\). In the expansion of the difference from the uncapped moment, every remaining term contains a \(b_i\) or \(c_i\). The total absolute coefficient sum is therefore \(O_r(|E|/\sqrt n)\). Replacing each remaining product of \(k_v\)'s by its independent-angle moment costs \(O_r(p^{-1/2}|E|/\sqrt n)=O_r(|E|/n)\). In that model \(Y_i=\sum_{v\in E}b_i(v)Z_v\) is centered and independent of all the \(Z_{i_j}\) with \(i_j\in\Omega\). All terms with exactly one \(Y_i\) and no constant correction vanish. Terms with at least two \(Y_i\)'s cost \(O_r(|E|/n)\): expansion of an even moment retains only repeated indices and gives \(\|Y_i\|_{L^{2s}}\ll_s\|b_i\|_2\), then Hölder applies to each mixed product. Terms using any \(c_i\) also cost \(O_r(|E|/n)\). This proves (2), so the comparison with \(\mathbb E\prod_j Z_{i_j}\) still has error \(O_r(p^{-1/2})\).

For a weighted fourth moment with normalized input \(u\), the difference caused by the projection is \(O((|E|/n)\|u\|_1^4)\). In particular it is \(o(\sqrt T)\) if \(\|u\|_1^2=O(T)\) and the cap constant in the actual high-credit set tends to infinity slowly, so that \(|E|=o(\sqrt n)\). The same estimate holds for the sum restricted to any fixed class of ordered tuples, including the distinct-center sum.

For example, the fourth moment inequality
\[
 \|L_E u\|_4\ll n^{-1/4}(\|u\|+p^{-1/8}\|u\|_1)
\]
holds in counting norms for any real \(u\) on \(\Omega\). The [four-shift pair cutoff](delayed-window-four-shift-dilation.md#a-weighted-bound-for-an-input-pair-deletion) also carries over with \(k_i\) replaced by \(\ell_i\), since its proof only uses the termwise comparison. With normalized output counting measure on \(\Omega\), the cutoff cost has the same bound
\[
 \left\|\sum_{i,j\in\Omega}d_{ij}\ell_i\ell_j\right\|_{2,\Omega}
 \ll \sum_i|d_{ii}|+\|d_{\rm off}\|_{\rm F}
                 +p^{-1/4}\sum_{i\ne j}|d_{ij}|.
\]
This supplies weighted deletions on the cap-dependent reflection without assuming it is translation invariant.

## Deleting sources with large opposite time average

Let \(I=\{a+1,\ldots,b-1\}\), \(m=|I|\), and use the actual averages \(\bar U=C/m\) and \(\bar V=m^{-1}\sum_{s\in I}V_s\) on that same window. The [same-floor switching loss](delayed-window-persistent-affine-output.md#a-signed-overlap-bound-for-two-actual-time-windows), summed on \(I\times I\), gives
\[
 \langle\bar U,\bar V\rangle_{\rm bulk}
       \ll \tau+\mathcal M/T,\qquad
 \langle C^\circ,\bar V\rangle\ll\mathcal M .                        \tag{3}
\]
Indeed the sum of distance losses is the difference of the two sums of squared distances on \(I\times I\) and \((I+1)\times(I+1)\). Their common rows and columns cancel in the difference, leaving \(O(m)\) boundary pairs each of size \(O(\mathcal M)\). The one-sided switching inequality bounds the desired bulk overlap by this loss divided by \(2m^2\), plus \(2\tau\). The marked coordinate is outside \(\Omega\).

For \(h>0\), put \(H=\{i\in\Omega:\bar V_i>h\}\). Equation (3) gives \(\|\mathbf1_H C^\circ\|_1\ll\mathcal M/h\). Delete this input from the transported term, keeping the actual local credit, spatial mean debit, and early positive height:
\[
 \widehat B_\eta
 =\mathbf1_\Omega\left[
     -\tfrac12\big(C^\circ+J_\Omega C^\circ+
                         L_E(\mathbf1_{H^c}C^\circ)\big)
       -(z_a)_+-\eta q
                    \right]_+ .                                    \tag{4}
\]
The raw argument changes from that of \(\widetilde B_\eta\) by a vector of sup norm \(\ll\mathcal M/(h\sqrt n)\), by (1) and the source mass bound. If \(h\gg\mathcal M/T\) with a ratio tending to infinity, this change is \(o(q)\). The original support argument then applies also to (4), giving a union of size \(O_\eta(\mathcal M n/T^2)\). Hence
\[
 \|\widehat B_\eta-\widetilde B_\eta\|
          \ll_{\eta,A} \frac{\mathcal M^{3/2}}{Th}.                  \tag{5}
\]
In the critical regime \(\mathcal M=O(\sqrt T)\), taking \(h=L_Tq\) for any \(L_T\to\infty\) gives \(O_{\eta,A}(T^{1/4}/L_T)\). The removed set then has \(O(T^{3/2}/L_T^2)\) sites by \(\|\bar V\|^2=O(\mathcal M)\). More generally (5) preserves the original tail criterion when \(h/\max(\mathcal M/T,\mathcal M^{3/2}T^{-5/4})\to\infty\).

There is also an independent deletion for sites where \(\bar V_i>\kappa\bar U_i\). By (3) their squared positive charged mass is \(O(T\mathcal M/\kappa)\), so contraction by \(L_E\) controls the hinge difference in counting norm by \(O((T\mathcal M/\kappa)^{1/2})\). This is negligible at the target scale if \(\kappa/(T^{1/2}\mathcal M)\to\infty\), and can be combined with \(H\) by applying it only to the remaining input sites. These cuts preserve the same-threshold first tail. The signed prime-uniform estimate for the retained source and the ordered nonzero-frequency Jacobi step remain open.

## A lower occupation cutoff for thinner receivers

At critical energy take a nonnegative \(F\le B_\eta\) with \(R=\|F\|\asymp T^{1/4}\) and use \(u=F/R\). On its actual support the raw argument of the capped tail equals \(B_\eta+w+e\), where \(\|(w+e)\mathbf1_{\{B_\eta>0\}}\|=O_{\eta,A}(T^{-1/8})\) by the [same-threshold estimate](delayed-window-schur-credit-tail.md#the-same-threshold-capped-tail). Thus the capped transport satisfies the signed lower bound
\[
 -\tfrac12\langle u,L_E C^\circ\rangle
 -\left\langle u,\tfrac12(C^\circ+J_\Omega C^\circ)
                        +(z_a)_++\eta q\right\rangle
 \ge R-O_{\eta,A}(T^{-1/8}).
\]
The cost of cutting \(H\) from this pairing is \(O_A(\mathcal M\|u\|_1/(h\sqrt n))\) by the entry bound and (3). Consequently the same lower bound holds up to \(o(R)\) for the retained source whenever \(h/(\|u\|_1 T^{-5/4})\to\infty\). In particular, if \(\|u\|_1^2=O(T)\), one may use \(h=L_T T^{-3/4}\), with \(L_T\to\infty\) slowly. This lower cutoff applies to the signed pairing with the specified receiver. The full hinge comparison (5) applies at its own cutoff.

## Finite replay

The [checker](../../research/paley-delayed-schur-moments-and-source-check.py) tests the exact Schur column formula, samples joint moments up to degree four, and checks the full charged-square loss and both source-deletion inequalities. Six primes through \(1000033\) and both orientations of three squares passed the algebraic checks. The maximum column and rectangle residuals were below \(2.1\cdot10^{-15}\) and \(7.6\cdot10^{-15}\), respectively. For the sampled prime tuples, the largest measured moment change divided by \(|E|/n\) was about \(12.28\). With the tighter finite cap at \(12553\), the Schur set had five sites, and the two subsequent transport cuts deleted \(258\) and \(2132\) sites. The finite choices \(h=0.05q\) and \(\kappa=T\) exercise the estimates without imposing the asymptotic small-error regimes. The computations are floating point. The prime moment claim in (2) uses the original prime comparison.

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-schur-moments-and-source-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-schur-moments-and-source-check.py \
  --cap 0.3 --primes 12553
~~~
