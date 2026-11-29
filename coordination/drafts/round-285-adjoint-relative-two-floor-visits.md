# Adjoint-relative visit restriction and the tapered warm ledger

Post-dispatch calculation for **cand:delayed-window-negative-tail**, pending independent review. Use the cold and warm zero starts, actual \(I,B_f,B_h\), frozen receiver and full charge of [R284 (10)](../../research/gpt-signed-lag-two-shift-284.md). Write \(N_T=T^{1/4}\), \(q=\lfloor a_0/G\rfloor\), \(\gamma=\gamma_h\). The signed adjoint \(w\) may be \(w_J=R_JaK(\nu Kf)\) itself or its appropriately compensated refinement, provided \(w\in\mathrm{ran}\,Q_-\), \(w|_J=0\) and \(\|w\|=O_{\eta,\varepsilon}(1)\). Keep the qualifying-prime limsup at sufficiently large fixed \(M\) first.

## Two-floor restriction against the actual adjoint amplitude

Write \(A_t^w\) for the warm negative factor on the genuine warm orbit and \(C_t\) for the cold positive factor. The off-mark hard/soft loss identity of [R274](../../research/gpt-signed-real-mark-warm-ledger-274.md#which-warm-occupation-can-pay-at-decision-scale) gives
\[
 \sum_{t<b}\sum_{i\ne0} C_t(i)A_t^w(i)=O(1).
 \tag{1}
\]
Specifically the nonnegative scalar loss in the one-step difference of the two floors is \(4(C_t A_t^w+A_t c_t)\), before division by two in the midpoint norm identity. The bulk floor contributes at most \(2/T\) per step to the whole squared distance. The marked term has the common unit floor and is nonnegative by Lipschitz continuity. Summing from the common zero start gives (1), including all times that can enter the taper.

Let
\[
 L_t^0(i)=\frac{N_T\sqrt t}{G^4}\sum_{s=1}^{q}
       \frac{\mathbf1_{t-s\in I}A_{t-s}(i)+\mathbf1_{t+s\in I}A_{t+s}(i)}{s^3}.
\]
This is the cold detector independently explored in the [R285 study](../../research/gpt-signed-cold-bulk-occupation-285.md). For completeness, for a fixed \(s\) and \(u,u+s\in I\), let \(e_u(s)=\|x_{u+s}-x_u\|^2\). The exact same-floor two-point loss is at least \(2\sum_{i\ne0}(C_u A_{u+s}+C_{u+s}A_u)(i)\), since the cold bulk factors at any single time have zero product. On any dyadic start block \(m\le u<2m\) the energy at the first included time is \(O(s^2/\sqrt m)\) by the cold speed and \(s\le q\le a_0\). Thus the weighted loss \(\sqrt t\,C_t A_{t\pm s}\) costs \(O(s^2)\) on that block, counting both orientations. The \(O(G)\) blocks and \(\sum_{s\le q}s^{-1}=O(G)\) show \(\sum_{t\in I,i\ne0}C_t(i)L_t^0(i)=O(N_T/G^2)\).

Set \(D_t=L_t^0+(N_T/G^2)A_t^w\). Now restrict the original **cold** visits by \(D_t(i)\le |w_i|/G\). Off this event,
\[
  \sum_{t\in I}\gamma(t)\sum_{i\ne0} C_t(i)|w_i|
           \mathbf1_{D_t(i)>|w_i|/G}
       \le G\sum_{t\in I,i\ne0} C_t(i)D_t(i)
       \ll N_T/G .                                                    \tag{2}
\]
Thus both signed parts of the exact score can use this event simultaneously, with the same actual adjoint and full comparison charge. The bound uses \(w_i\) itself in the detector threshold. In particular it works on the original \(J\) of R284, and works in combination with any independently paid additional compression. At a retained visit, \(L_t^0(i)\le |w_i|/G\) and \(A_t^w(i)\le (G/N_T)|w_i|\). On the small-\(U\) portion of the [endpoint-relative compression](round-285-endpoint-relative-adjoint-compression.md), (3), these are \(O(T^{-3/4}/G)\) and \(O(G/T)\), respectively. The restriction prices the discarded visits. It leaves the surviving signed comparison open.

## Full tapered warm pairing with the exact hinge charge

As a separate equivalent way to organize the **full** tapered sum, set \(O_h^w=\sum_{t\in I}\gamma(t)c_t\) and \(e_t=x_t^w-x_t\). Then the midpoint gives the exact identity
\[
 \langle w,O_h-O_h^w\rangle
      =\sum_{t\in I}\gamma(t)\langle w,e_{t+1}-e_t\rangle .
 \tag{3}
\]
The same-start bound \(\sup_{t\le b}\|e_t\|=O(1)\) and the total variation at most one of \(\gamma\) price (3) by \(O_{\eta,\varepsilon}(1)\), including both end terms. This uses the full time taper and spatial pairing. The separate site-time restriction in (2) is not used in (3).

The support in time of \(\beta_i\) is \(t<b-\lfloor\sqrt T/G\rfloor\). Here \(\gamma(t)=1\) since \(\max B_h=q\le\lfloor\sqrt T/G\rfloor\). Therefore \(0\le\mathbf1_S O_h^w-\beta\le\mathbf1_S\Omega-\beta\) pointwise. The counting-norm estimate [R277 (7)](../../research/gpt-signed-warm-transport-277.md) gives
\[
 \langle w,O_h\rangle-P_M^*
    = \langle w,\mathbf1_{S^c}O_h^w\rangle
       +\sum_{i\in S}\beta_i(w_i-v_i)
       -\sum_{i\in S}v_i(b_i-d_i^*)+O_{\eta,\varepsilon}(1+N_T/G).
 \tag{4}
\]
All \(S\) terms are present, including original charges on any further spatially compressed sites. In particular a warm comparison must pay the signed term \(\sum_S\beta_i(w_i-v_i)\) together with the exterior term in (4). The exact identity (3) applies equally to the two separated tapered rows with the same \(w\).

## Finite checks

An in-memory 1024-bit control used the frozen R283 receiver and the R284 one-column compensated adjoint on five archived allocations at \(p=53,97,181\), including one with zero measured adjoint. It tested the exact (3), the pointwise hinge squeeze and (2) with a finite taper whose last lag was within the actual warm suffix length. Nonzero scored visits were removed in four allocations. The timed \(\beta\) vanished on these finite allocations. Its nontrivial prime-limit comparison in (4) uses R277 (7) and the taper support argument.
