# The velocity term is supported on common cold and warm sign runs

Use the original full marked comparison, genuine cold and warm orbits \(x_s,y_s\) and cross-floor diagonal \(D_s\). Write \(a=a_0\), \(m=b-q\), \(N=T^{1/4}\), and \(G=\log(2+T)\). The physical lag probes, actual receiver and full price are fixed. Take qualifying primes at fixed sufficiently large \(M\) before the outer limit. This draft gives a common sign localization and a quantitative bound on the disagreement of the two velocity chords. It awaits independent review. [Original signed velocity comparison](round-296-full-marked-velocity-mean-blocks.md) · [Cross-sector identity](round-296-full-marked-velocity-cross-sector.md)

## One actual cold–warm loss controls both time traces

Let \(\delta_s=x_{s+1}-x_s\), \(\varepsilon_s=y_{s+1}-y_s\), and \(d_s=y_s-x_s\) here as a state difference. Set \(v_s=\phi^w(y_s)-\phi^0(x_s)\), \(\mu_s^0=j_*^*\phi^0(x_s)/2\), and \(\mu_s^w=j_*^*\phi^w(y_s)/2\). With the audited cross-floor deficit \(\delta_{si}^{\rm cw}=d_s(i)^2+4(w_i-u_i)-v_s(i)^2\), the exact midpoint loss is
\[
 \|d_s\|^2-\|d_{s+1}\|^2+2\sum_i(w_i-u_i)
 =\|\varepsilon_s-\delta_s\|^2+
        2|\mu_s^w-\mu_s^0|^2+\tfrac12\sum_i\delta_{si}^{\rm cw}.
\]
The floor difference has total at most \(1/T\) per step and both starts are zero. On the bulk \(\delta_{si}^{\rm cw}=2(|x_s(i)|\phi^w(y_s)(i)-x_s(i)y_s(i))\ge4[-x_s(i)y_s(i)]_+\). Consequently,
\[
 \sum_{s<b}\|\varepsilon_s-\delta_s\|^2+
 \sum_{s<b}|\mu_s^w-\mu_s^0|^2+
 \sum_{s<b,i\ne0}[-x_s(i)y_s(i)]_+=O(1).                                \tag{1}
\]
In particular either of the two true velocity traces, and either mean trace, may be used in the signed time readouts against \(u_{s+1}-u_s\) and \(j_*^*D_su_s\), with total absolute change \(O_M(1)\). The trace choices can vary by time (or spatial coordinate for the velocity) by applying Cauchy–Schwarz to (1) and the homogeneous probe loss. The upper comparison still keeps its original gated warm debit. [Actual midpoint deficit](../../research/gpt-independent-audit-289.md#1-divided-difference-adjoints-and-receiver-price)

## Discard rows where either orbit fails the common sign test

Use an integer \(J\ge1\), with \(2J\le a/2\) and \(m+2J\le b\). For either same-floor orbit \(f_s\) (\(x_s\) or \(y_s\)), write \(\delta_s^f=f_{s+1}-f_s\). Its lag \(4J\) controls opposite-side products and lag one controls curvature, with total at most the squared initial lag or velocity. The local line through \(f_s(i)\) with slope \(\delta_s^f(i)\) has error at most
\[
 E_{s,i}^f=(2J)^{3/2}
     \left(\sum_{r=s-2J}^{s+2J-2}
          |\delta_{r+1}^f(i)-\delta_r^f(i)|^2\right)^{1/2}
\]
on this two-sided interval. If \(|f_s(i)|<J|\delta_s^f(i)|\), the two endpoints have opposite signs with product in absolute value at least \(J^2|\delta_s^f(i)|^2/4\) whenever \(J|\delta_s^f(i)|>4E_{s,i}^f\). Otherwise the curvature pays this squared velocity at a cost \(16(E_{s,i}^f)^2/J^2\). The same argument applies if a sign or zero witness exists within \(J\) steps of \(s\), since then \(|f_s(i)|\le J|\delta_s^f(i)|+E_{s,i}^f\). Summing the two branches using the actual lag losses gives
\[
 \sum_{\substack{a\le s<m,\ i\ne0:\\
    |f_s(i)|<J|\delta_s^f(i)|\ {\rm or\ a\ sign\ witness}}|\delta_s^f(i)|^2
       \ll J^2 a^{-1/2}.                                                 \tag{2}
\]
Here the squared loss of the lag \(4J\) starts at \(a-2J\) and is \(O(J^2 a^{-1/2})\). Dividing its product bound by \(J^2\) pays the first branch. The curvature term has multiplicity \(O(J)\); since \((E_{s,i}^f)^2/J^2\) has another factor \(O(J)\), its lag-one payment gives the displayed bound. Both real orbits have the required decreasing speed \(O(s^{-1/4})\). [Same-floor near-zero velocity](round-296-full-marked-velocity-cross-sector.md) · [Warm speed and lag loss](../../research/gpt-signed-recent-warm-increments-295.md)

For a site-time with \(x_s(i)y_s(i)\le0\), first pay the two fast sets in (2). On the warm fast set the cold squared velocity is bounded by twice the warm squared velocity plus twice the square of their difference, using (1). On the other rows \(|x_s(i)|\ge J|\delta_s(i)|\) and \(|y_s(i)|\ge J|\varepsilon_s(i)|\). If \(|\varepsilon_s(i)|\ge|\delta_s(i)|/2\), then
\(J^2|\delta_s(i)|^2/2\le[-x_s(i)y_s(i)]_+\).
Otherwise \(|\delta_s(i)|^2\le4|\varepsilon_s(i)-\delta_s(i)|^2\). Thus the whole simultaneous sign mismatch costs \(O(1+J^2 a^{-1/2})\) in cold squared velocity.

Let \(\mathcal H_J\) consist of the bulk site-times for which **both** orbits have one common strict sign throughout \([s-J,s+J]\). Its complement is covered by the two sign-witness sets and the simultaneous mismatch. It follows that
\[
 \sum_{(s,i)\notin\mathcal H_J,\ i\ne0}|\delta_s(i)|^2
       \ll 1+J^2a^{-1/2}.                                                \tag{3}
\]
The same bound holds for the warm velocity by (1). With \(J=\lfloor N a^{1/4}/G\rfloor\), the original **spatial** signed velocity pairing can be restricted to \(\mathcal H_J\) at cost \(O_M(1+N/G)\), including the mark by the previous marked-velocity estimate. The required time range lies within the original orbit because \(J=o(a)\), \(2J\le q\) eventually. In particular a positive admitted warm visit on an original receiver at a time \(t\) in its cold-negative interval excludes that row from the retained velocity pairing at clocks \(|s-t|\le J\). For the simultaneous mismatches alone one may take \(J=1\) in (2) and get \(O_M(1)\). The nonlocal cross-sector expression is obtained from the full pairing; (3) does not assert that one can mask the two sector terms independently.

## The two velocity chords are close on the actual physical velocity

Let \(B_s\) be the cold same-floor secant of \(x_s,x_{s+1}\), and let \(\delta_s^\sigma=Q_\sigma^0\delta_s\). Use (2) with \(J_0=\lfloor a^{1/8}\rfloor\) and the fast sites only. On the remaining bulk \(B_s(i)=\sigma=\operatorname{sgn}x_s(i)\), and
\[
 |(D_s(i)-B_s(i))\delta_s(i)|\le J_0^{-1}r_s^{\rm bulk}(i),\qquad
 (1-\sigma D_s(i))|\delta_s(i)|^2\le J_0^{-2}\delta_{si}^{\rm cw}/2.
\]
The first uses \(r_s^{\rm bulk}(i)=(1-\sigma D_s(i))|x_s(i)|\); the second uses the audited scalar residual identity. The fast part of the first estimate costs \(O(J_0^2 a^{-1/2})\) in squared norm by (2). For the sector-weighted estimate on the fast part, the squared sum of the two sector velocities is controlled by the squared sum of the physical velocity and the opposite same-floor sector, at cost \(O(J_0^2 a^{-1/2}+a^{-1/2})\). This uses the previous same-floor sector loss bound \(\sum_{s,\sigma}\|\sqrt{I-\sigma B_s}\delta_s^\sigma\|^2=O(a^{-1/2})\).

At the mark write \(B_s(0,0)=\tanh c_s\) and \(D_s(0,0)=\tanh \tilde c_s\) in the two actual hyperbolic midpoints. Their distance is \(O(1)\), since \(\|y_s-x_s\|=O(1)\), the lag-one speed is bounded, and \(d\,\operatorname{arsinh}(x/2)/dx\le1/2\). For each sign the ratio \((1-\sigma\tanh \tilde c_s)/(1-\sigma\tanh c_s)\) is bounded by \(\exp(2|\tilde c_s-c_s|)\). Thus the weighted sector estimate uses the same-floor loss there. Also \(|D_s(0,0)-B_s(0,0)|\ll1-|B_s(0,0)|\), by choosing \(\sigma=\operatorname{sgn}B_s(0,0)\) in that bound. The same-floor diagonal loss pays its squared velocity discrepancy. Combining the true bulk and marked estimates gives
\[
 \boxed{\displaystyle
 \sum_s\|(D_s-B_s)\delta_s\|^2+
 \sum_{s,\sigma}\|\sqrt{I-\sigma D_s}\delta_s^\sigma\|^2
          \ll J_0^{-2}+J_0^2a^{-1/2}\ll a^{-1/4}.}                       \tag{4}
\]
In particular the same-sector correction discarded in the earlier cross-sector formula is \(O_M(a^{-1/8})\). The first summand in (4) quantifies agreement on the physical velocity, and supplies no operator-norm estimate on \(D_s-B_s\) for arbitrary propagated probes. The first gate still compares the signed cross-sector work, mean readout and terminal term with the original price.

## Finite replay

The 1024-bit Arb replay checks the exact cross-floor loss, the scalar sign-window estimates, and the warm-minus-cold changes in the propagated velocity and mean pairings on the genuine \(p=181\) full marked fixture. The signed changes there are about \(-0.00592892\) and \(+0.00472875\). The run also checks the bulk relative-speed inequality for the difference of the two chords. These finite values use the illustrative original lag two.

On the genuine \(p=2069\) receiver control the replay reconstructs both admitted warm-positive site-times under all three original strict gates. Both lie in the excluded simultaneous-sign set, and their original weighted charge is about \(4.37964\cdot10^{-5}\). This finite orbit tests the nonzero warm debit and the sign localization. Its prescribed early lag block is empty. [Replay script](round-296-full-marked-common-sign-velocity-check.py)
