# The warm debit survives only through shallow cold neighborhoods

Use the genuine R294 decision family, both physical zero starts, the unchanged receiver, and the complete original price. Let \(N=T^{1/4}\), \(G=\log(2+T)\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(I=[a+1,b)\cap\mathbb Z\). On \(S=\operatorname{supp}v\) write \(r_i=-x_b(i)\), with \(v=g/H\) and \(H\ge\varepsilon N\). Use the actual empty positive cold visits, so \(x_s(i)\le0\) for \(s\in I\), \(i\in S\). Put \(c_s=(\phi^w(y_s)+y_s)/2\), and keep the exact three original gates in \(V=\sum_i v_i\beta_i\). This calculation awaits independent review. [Original full price](../../research/gpt-independent-audit-294.md) · [Cross-floor occupation identity](../../research/gpt-signed-real-mark-warm-ledger-274.md)

For \(J=\lfloor T^{1/3}\rfloor\) and \(\kappa=T^{-1/240}\), define \(V_{\mathrm{near}}\) by keeping only the following site-times in the original \(V\):
\[
 [s-J,s+J]\cap\mathbb Z\subset I,
 \qquad \max_{|h|\le J}|x_{s+h}(i)|<\kappa r_i.
\]
Then, uniformly on the same qualifying family with fixed parameters,
\[
 0\le V-V_{\mathrm{near}}\ll_{\varepsilon} N T^{-1/240}.                 \tag{1}
\]
The comparison uses actual cold depth at every integer time in the neighborhood, in both directions, with a power saving relative to the original terminal depth. Constants also depend on the fixed terminal energy bound. The receiver and every coefficient built from the original \(V\) or its rows stay evaluated at the original inputs.

## Compare actual points on two shifted trajectories

Let \(I_J=\{s:[s-J,s+J]\cap\mathbb Z\subset I\}\). For any fixed integer \(|h|\le J\), apply the cross-floor midpoint identity to the matched times \((y_s,x_{s+h})\). Start at \(s=0\) if \(h\ge0\), and at \(s=-h\) if \(h<0\). The initial squared distance is respectively \(\|x_h\|^2\le2h\) or \(\|y_{-h}\|^2\le 2(1+1/T)|h|\) by the true zero-start bounds. Up to the last comparison used, the additive floor cost is at most \(2b/T\). The single-site activation deficit on \(S\) for \(s\in I_J\) is \(4|x_{s+h}(i)|c_s(i)\), because the shifted cold value is nonpositive there. All other deficits are nonnegative. Telescoping and retaining these rows gives
\[
 \sum_{s\in I_J,i\in S}c_s(i)|x_{s+h}(i)|\ll 1+|h| .                    \tag{2}
\]
In particular the past comparison starts from a warm physical state and cold zero. Equation (2) uses no extension of the cold sign condition outside \(I\).

## Recover the maximum between sampled shifts

For any integer \(1\le L\le J\), sample shifts from \(-J\) to \(J\), with both endpoints included and successive gaps at most \(L\), using at most \(2+2J/L\) shifts. At a fixed \((s,i)\) let \(q_h=x_{s+h}(i)\). On a mesh interval \([u,v]\), for \(u\le h\le v\), subtract the linear interpolation \(q_u+(h-u)(q_v-q_u)/(v-u)\). The error is a partial sum of deviations of the first differences from their mean on the interval. Every such deviation is bounded by the sum of the absolute second differences on that interval. By Cauchy–Schwarz the interpolation error is therefore bounded by
\[
 L^{3/2}\left(\sum_{t=u}^{v-2}|q_{t+2}-2q_{t+1}+q_t|^2\right)^{1/2} .
\]
The bound is zero on an interval of length one. Bounding the maximum of the interpolation by the maximum of the sampled absolute values, then by their sum, proves
\[
 \max_{|h|\le J}|x_{s+h}(i)|
 \le \sum_{h\ \mathrm{sampled}} |x_{s+h}(i)|+L^{3/2}
    \left(\sum_{t=s-J}^{s+J-2}|\delta_{t+1}(i)-\delta_t(i)|^2\right)^{1/2},             \tag{3}
\]
where \(\delta_t=x_{t+1}-x_t\). After multiplication by \(c_s(i)\) and summation, the mesh values in (3) cost \(O(J+J^2/L)\) by (2).

For the interpolation error, split \(I_J\) into its intersections with the integer slabs \([R,2R)\), \(R=2^j(a+1)\), \(j\ge0\). In a slab, nonnegativity and the original hinge give \(\sum_{s,i\in S}c_s(i)^2\le \|\mathbf1_S\sum_I c_s\|^2\le\|x_b\|^2=O(N^2)\). Also the same-time cross-floor bound gives \(\|y_s-x_s\|^2\le2s/T\). Since \(x_s\le0\) on \(S\), \(c_s(i)\le[y_s(i)-x_s(i)]_++1/\sqrt{nT}\) there. The squared \(\ell^2\) norm of \(c_s(i)\) across the slab and \(S\) is thus \(O(\min(N^2,R^2/T))\).

Every curvature time in that slab is at least \(\lfloor R/2\rfloor\), for all sufficiently large primes, since \(J=o(a)\). Each curvature time occurs at most \(2J+1\) times in (3). The true lag-one cold midpoint telescope and physical speed give
\[
 \sum_{t\ge\lfloor R/2\rfloor}^{b-2}\|\delta_{t+1}-\delta_t\|^2
 \le \|\delta_{\lfloor R/2\rfloor}\|^2\ll R^{-1/2} .
\]
Consequently Cauchy–Schwarz bounds the slab's weighted interpolation error by \(O(L^{3/2}J^{1/2}R^{-1/4}\min(N,R/\sqrt T))\). The dyadic sum of \(R^{-1/4}\min(N,R/\sqrt T)\) is \(O(T^{1/16})\). It increases geometrically up to \(R\asymp T^{3/4}\) and decreases geometrically afterwards. This uses the early small-floor comparison and the terminal hinge in the same estimate. [True cold speed](../../research/gpt-independent-audit-276.md)

With \(L=\lceil T^{7/40}\rceil\), both the mesh part and the curvature part are \(O(T^{59/120})\). We obtain
\[
 \sum_{s\in I_J,i\in S} c_s(i)\max_{|h|\le J}|x_{s+h}(i)|
 \ll J+J^2/L+L^{3/2}J^{1/2}T^{1/16}\ll T^{59/120}.                     \tag{4}
\]

## Pay the new cut with the unchanged receiver

At a site-time of \(I_J\) that fails the new depth test, \(\kappa r_i\le\max_{|h|\le J}|x_{s+h}(i)|\). The original hinge gives \(H v_i\le r_i\) and \([y_s(i)]_+\le c_s(i)\). Hence the cost on the original gated positive events failing the depth test is at most \((H\kappa)^{-1}\) times (4), which is \(O_\varepsilon(NT^{-1/240})\). Ties are included in this estimate.

The original warm time gate, \(s<b-\lfloor\sqrt T/G\rfloor\), already puts every admitted time at least \(J\) steps inside the right endpoint. For the first \(J\) times of \(I\), the same-time gap bounds \(\|[y_s]_+\mathbf1_S\|\le\sqrt{2s/T}=O(1/N)\). Their total work against the unit receiver is \(O(J/N)\), smaller than the bound in (1). This proves (1).

In the bare marked-probe representation, set \(D_{\mathrm{near}}=\sum_j\langle u_j^0,F_j\rangle-(\Theta+V_{\mathrm{near}})\), for the original probes and response. Then \(D_{\mathrm{near}}-D_{\mathrm{sep}}=V-V_{\mathrm{near}}\). Thus the original first-gate expression admits this explicit debit substitution at the error in (1), including on the bank-empty subfamily. The signed prefix, deep rectangle, both lag terms, residual bank term and original inputs to all test coefficients are taken from the R294 expression. A signed upper bound for the resulting scalar remains open. [Bare probe representation, R294 (2)](../../research/gpt-warm-class-signed-mixing-294.md)

## Finite replay

On the genuine R274 warm-positive witness \(p=2069\), \(T=11\), use illustrative radius \(3\) and shifts \(-3,-1,1,3\) for the mesh. A 2048-bit Acb/Arb replay checks the exact shifted norm-loss telescope for each of seven offsets, the cold curvature telescope, and the scalar interpolation bound on all 66 receiver sites at each of 34 interior clocks. The full maximum exceeds the largest mesh sample at 278 site-times. The weighted full depth in (4) is about \(0.22612849\), bounded by the mesh sum \(0.85566277\) plus curvature allowance \(0.00902408\). The two original warm-positive events both lie in the left strip for this illustrative radius. Their price is about \(4.37964\cdot10^{-5}\), reproducing the full original finite debit. The checks cover the two-sided depth bound and the early strip allowance. The prime-uniform rate in (1) follows from the analytic estimate. [Replay script](round-295-warm-debit-two-sided-cold-depth-check.py)
