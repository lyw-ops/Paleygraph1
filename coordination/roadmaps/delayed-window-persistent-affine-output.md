# A persistent late output for the retained quadratic character

The clipped quadratic-character pairing can be forced on a single set of output sites that stay negative across a late time block. These sites can also be selected by their cumulative positive credit from the original window. The exact evolution of the retained pairing on this fixed set is an exterior positive-activation flux. A signed endpoint distance controls the cost of the output selection. The deductions await independent review.

## A signed overlap bound for two actual time windows

Keep the original positive-floor orbit \(z_t\) and \(T,a,b,d,\tau,q=d/\sqrt n\). Let \(U_t=A_{+,t}\), \(V_t=A_{-,t}\), \(\phi_t=U_t+V_t\), \(g_t=\langle\phi_t,j\rangle/2\), and \(v_t=z_{t+1}-z_t\). On the charged times \(I=\{a+1,\ldots,b-1\}\) put \(D=|I|\), \(C=\sum_{s\in I}U_s\), \(\bar U=C/D\), and \(Z=D^{-1}\sum_{s\in I}z_s\). We use \(M=1+\|w\|^2=O(\sqrt T)\), so all state norms through \(b\) are \(O(T^{1/4})\). The [mixed-floor comparison](delayed-window-stationary-phase-credit.md#exact-loss-and-terminal-speeds) gives \(\|v_t\|=O(T^{-1/4})\) on the last half, including the outgoing velocity at \(b\).

For a block \(J=\{r,\ldots,r+L-1\}\subseteq[0,b)\) define \(\bar V_J=L^{-1}\sum_{t\in J}V_t\) and
\[
 D_J=\|z_r-Z\|^2-\|z_{r+L}-Z\|^2.
\]
Then
\[
 \boxed{\quad
 \langle\bar U,\bar V_J\rangle_{\rm bulk}
 \le 2\tau+\frac{D_J}{2L}+O(M/D),\qquad D_J\ge -O(LM/D).
 \quad}                                                          \tag{1}
\]
For the proof write \(q_{s,t}=\langle\phi_s,\phi_t\rangle-\langle z_s,z_t\rangle-4\sum_i W_i\), with the same floors \(W_i\) on both times. This is the nonnegative same-floor switching loss. Off the mark \(2\langle U_s,V_t\rangle_{\rm bulk}\le q_{s,t}+4\tau\). The exact two-time energy loss reads
\[
 \|z_s-z_t\|^2-\|z_{s+1}-z_{t+1}\|^2
 =\|v_s-v_t\|^2+2(g_s-g_t)^2+q_{s,t}.
\]
Summing on \(I\times J\), with \(a'=a+1\) and \(Z_J=L^{-1}\sum_{t\in J}z_t\), the left side expands to
\[
 D D_J+L\big(\|z_{a'}\|^2-\|z_b\|^2+2\langle Z_J,z_b-z_{a'}\rangle\big)
       +2\langle z_b-z_{a'},z_{r+L}-z_r\rangle.
\]
The last two terms cost \(O(LM)\). This proves (1) with the signed distance, rather than bounding the overlap by an unsigned lag sum.

For \(L\asymp\sqrt T\) and a partition of the last half into blocks of length \(L\), the sum of the positive parts of \(D_J\) is \(O(M)\). The signed sum telescopes, and (1) bounds the entire sum of negative parts by \(O(M)\). Thus the mean of the mixed overlaps in (1) across these blocks is \(O(T^{-1/2})\), and at most \(O(1/\lambda)\) blocks can have overlap above \(\lambda\) when \(\lambda\gg T^{-1/2}\). In the terminal block with \(L\asymp\sqrt T\), an overlap bounded below by a fixed positive constant forces a signed decrease \(D_J\gg\sqrt T\) toward the actual charged-window mean \(Z\).

## A single negative output set for the entire terminal block

Take an amplitude-pruned subrow \(0\le F\le B_\eta\) of the actual credited receiver on a critical subsequence, as in the [receiver restriction](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites). Thus \(R=\|F\|\asymp T^{1/4}\), \(u=F/R\), \(\|u\|_\infty^2=O(T^{-1})\), and \(\|u\|_1=O_\eta(T^{3/4})\). Keep \(X=\sqrt n K u\), \(Y=(-X)_+\), \(\Lambda=\gamma R\), and \(H_\Lambda(y)=y^2-(y-\Lambda)_+^2\) from the [clipped pairing](delayed-window-negative-square-pairing.md#retaining-only-the-negative-sector-of-a-weighted-square). As there, \(n^{-1/2}\langle V_b,Y\rangle\ge R-O(T^{-1/4})\).

Take \(L=\lfloor\delta\sqrt T\rfloor\), \(r=b-L\), with sufficiently small fixed \(\delta>0\). Let \(V_{\min},V_{\max}\) be the coordinatewise minimum and maximum of \(V_t\) for \(r\le t\le b\). The activation is 1-Lipschitz in the state, so
\[
 \|V_{\max}-V_{\min}\|\le\sum_{t=r}^{b-1}\|v_t\|=O(\delta R).       \tag{2}
\]
Replacing \(V_b\) by \(V_{\min}\) in the linear pairing, and then deleting sites with \(V_{\max}>2V_{\min}\), each costs \(O(\delta R)\), using \(\|Y\|_{2,n}\le1\). The earlier cuts \(Y\ge\sigma R\), \(V_{\min}\le C_1 q\) and the deletion of any \(o(\sqrt n)\) sites, including the mark, still leave a linear pairing \(\gg R\) for fixed small \(\sigma\) and large \(C_1\). Indeed these cuts cost \(O(\sigma R)\), \(O(R/C_1)\) and \(o(R)\), respectively, by the same mass and flat-entry bounds as in the [joint clipped calculation](delayed-window-clipped-affine-groups.md#the-actual-clipped-weight). Taking \(\gamma>0\) small and fixed, the bound \(H_\Lambda(y)\ge\Lambda y-\Lambda^2\) then makes the clipped pairing \(\gg\sqrt T\).

Now delete \(V_{\min}<\varepsilon R^2/\sqrt n\), for small fixed \(\varepsilon>0\). The clipped pairing loses at most \(\varepsilon R^2\), because \(\mathbb E H_\Lambda(Y)\le1\). A second deletion charges the actual full credit on these **output** sites. For any \(\kappa>0\), deleting \(\bar U>V_{\min}/\kappa\) removes at most
\[
 \|V_{\min}\mathbf1_{\{\bar U>V_{\min}/\kappa\}}\|_{\rm bulk}^2
 \le\kappa\langle\bar U,\bar V_J\rangle_{\rm bulk}                 \tag{3}
\]
in squared norm, since \(V_{\min}\le\bar V_J\). At the terminal block (1)–(2) give \(\langle\bar U,\bar V_J\rangle_{\rm bulk}=O(1)\). With \(\kappa=T^{1/4}\), or more generally any \(\kappa=o(\sqrt T)\), (3) changes the clipped pairing by \(o(\sqrt T)\). The floor and the input credit in \(B_\eta\) have been kept throughout. If \(D_J=o(L)\), (1) gives \(o(1)\) overlap, permitting some \(\kappa/\sqrt T\to\infty\) while retaining the same conclusion.

Let \(S_{\rm out}\) be the resulting fixed set. It has a clipped pairing of order at least \(\sqrt T\) against \(V_{\min}\), and satisfies, for every \(r\le t\le b\),
\[
 \varepsilon R^2/\sqrt n\le V_t\le2C_1 q,
 \qquad C_i\le (D/\kappa)V_{\min,i}\quad(i\in S_{\rm out}).          \tag{4}
\]
Thus on this same set the true state stays negative throughout the late block, because \(U_t V_t=\tau/n\) off the mark and \(U_t=O(T^{-3})\) there. The original charged credit in (4) includes all its times. The output selection does not require a separate hypothesis of small energy at the start of the original window.

For each \(t\) on the block, take the actual weight \(W_t=\mathbf1_{S_{\rm out}}V_t H_\Lambda(Y)/Y^2\), with zero weight off the set. It retains a critical pairing for every such \(t\), since \(V_t\ge V_{\min}\) there. The support, cap, and norms are uniform. After the same Fejér input-difference cutoff as in the [affine calculation](delayed-window-clipped-affine-groups.md#a-positive-matrix-and-a-difference-cutoff-that-preserves-its-trace-bound), the discarded term is \(o(\sqrt T)\) uniformly in \(t\). Thus the same quadratic character gives \(\nu_\chi(E(W_t))\gg T^{-5/2}\) at **every** time of this block, with the same fixed output set and cutoff. This also holds for the time average of these matrices. The affine-ratio and additive parameter deletions of the [fiber bound](delayed-window-affine-fiber-energy.md#the-improved-additive-mean-square-and-the-quadratic-character) can be used uniformly on the block.

There is a longer-block version under the independent early energy estimate \(E_0(a)=o(\sqrt T)\). The [early velocity budget](delayed-window-zero-floor-curvature.md#the-early-energy-controls-the-whole-velocity-charge), the cross-floor estimate and monotonicity of the speed then give \(\sup_{t\ge2T,\,t\le b}\|v_t\|=o(T^{-1/4})\). Choose \(L=\lfloor\lambda_T\sqrt T\rfloor\) with \(\lambda_T\to\infty\) sufficiently slowly that \(L=o(T)\) and the right side of (2) is \(o(R)\). One may now require \(V_{\max}\le(1+o(1))V_{\min}\), choosing the relative tolerance to tend to zero sufficiently slowly. Equation (1) gives overlap \(O(1/\lambda_T)\), since \(D_J=O(M)\). Taking \(\kappa=\sqrt T\sqrt{\lambda_T}\) in (3) retains the pairing and gives \(C_i/V_{\min,i}=O(\sqrt{T/\lambda_T})\) on the selected output. The early energy estimate is needed for this extension to more than order \(\sqrt T\) times.

## The time evolution of the retained coefficient

For the fixed input \(u\), define \(X_z\) by dilating \(\widehat u(x)\) to \(\widehat u(zx)\) before applying the multiplier \(s\) and the inverse transform, using the same normalization as for \(X=X_1\). For the fixed Fejér probability \(\mu\), put \(\mathcal X_\mu=\mathbb E_\mu |X_z|^2\) and
\[
 h_* = \mathbf1_{S_{\rm out}}\frac{H_\Lambda(Y)}{Y^2}(X^2-\mathcal X_\mu),
 \qquad \mathcal F_t=(p-1)\nu_\chi(E(W_t))=n^{-1/2}\langle V_t,h_*\rangle .
\]
The quotient is used only on \(S_{\rm out}\). For a Fejér multiplier supported on \(o(T^{3/4})\) input differences the [pair-difference estimate](delayed-window-negative-square-pairing.md#deleting-a-growing-family-of-pair-differences), now over all nonidentity transform coordinates, gives \(\|\mathcal X_\mu\|_{2,n}\le1+O(\sqrt{|D_0|\vartheta_{D_0}})=1+o(R)\), where \(D_0\) is the support of that multiplier. Its identity term has magnitude at most one. Hence \(\|h_*\|_{2,n}=O(R)\) and \(\mathbb E|h_*|\le2\). The definitions retain the clipping throughout the signed difference.

For \(r\le s<t\le b\) the exact update yields \(P_-(V_t-V_s)=P_-\sum_{s<j\le t}U_j\). Let \(C_{s,t}^{\rm ext}=\mathbf1_{S_{\rm out}^c}\sum_{s<j\le t}U_j\). The positive sector of each \(V_t\) is \(P_+v_t\), and the constant at each late time is bounded. The resulting endpoint errors in the pairing with \(h_*\) are \(O(1)\). On \(S_{\rm out}\), (4) gives \(\|\mathbf1_{S_{\rm out}}\sum_{s<j\le t}U_j\|\ll L\sqrt{|S_{\rm out}|}T^{-3}\), and \(|S_{\rm out}|\le n/(\sigma R)^2\) by \(\mathbb E X^2\le1\). The cost of deleting this interior input in the pairing is \(O(T^{-1})\). Since \(h_*\) is supported on \(S_{\rm out}\), the exterior identity is therefore
\[
 \boxed{\quad
 \mathcal F_t-\mathcal F_s=-\frac1{2\sqrt n}\langle(K+J)h_*, C_{s,t}^{\rm ext}\rangle+O(1).
 \quad}                                                          \tag{5}
\]
This gives the time development of the retained quadratic-character coefficient in terms of the actual exterior positive activation. Equations (1)–(5) sharpen the required structure of a critical failure. A uniform upper bound for this persistent negative output, and control outside the critical energy regime, remain open. The second ordered Jacobi step has its separate status.

## Finite replay

The [checker](../../research/paley-delayed-persistent-affine-output-check.py) uses the original positive-floor orbit. It verifies (1) through the exact two-time energy loss, applies the same output mask throughout the late block, and compares the time differences of the retained values with the exterior flux and its explicit endpoint and interior terms. In six prime cases through \(1000033\) and both orientations of three square orders, the maximum loss identity residual was below \(3.4\cdot10^{-15}\) and the maximum flux identity residual was below \(2.1\cdot10^{-15}\). At \(p=1000033\) the retained value using one mask over five states was about \(-0.00420\) at all five times. At the reverse square \(997^2\) it increased from about \(5.294\) to \(5.359\). The exterior flux was about \(0.06455\) on that block. These diagnostics use floating-point arithmetic and finite block choices.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-persistent-affine-output-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
```
