# A narrower spectral sufficient test for the critical hinge

Post-dispatch calculation under `cand:delayed-window-negative-tail`, pending independent review. This uses the original R279 physical class and transfer through \(H\). Use the actual sender partition \(E,C,L\), and the Schur compression \(B_E\) of \(I+K\) from the [R280 working calculation](../../research/gpt-signed-common-mask-payment-280.md). Statements here concern sufficiently large fixed \(M\), with the qualifying prime limit taken first. No matching coefficients, thresholds or time charges are recomputed.

Let \(Z_E=(m_0 Kv)_E\), \(Q_{M,\lambda}=\mathbf1_{[0,\lambda]}(B_E)\), and retain the original lower envelope \(b_i^{\rm lo}\) of the actual signed threshold from R279 (10). Put
\[
 P_M=V+\frac12\sum_i v_i(b_i+b_i^{\rm lo}),\qquad
 \mathcal B_{M,\lambda}=-\langle D_E,Q_{M,\lambda}Z_E\rangle .
\]
For every \(0<\lambda\le1/2\) fixed through the prime limit,
\[
 \limsup_p T^{-1/4}[H+P_M-\mathcal B_{M,\lambda}]_+
 \ll_\eta M^{-1}\bigl(1+\lambda^{-1/2}\bigr).                       \tag{1}
\]
For example \(\lambda_M=M^{-2}\log^2(2+M)\) makes the right hand side tend to zero. It suffices to control the positive part of \(\mathcal B_{M,\lambda_M}-P_M\) at scale \(T^{1/4}\). This is a one-sided sufficient test for \(H=o(T^{1/4})\), and a positive upper score has no reverse implication. The narrower spectral interval is available because this inequality tests \(H\) at its own scale. It does not divide a new error by \(1-c_M\) or replace R280's two-sided comparison.

## Keeping the full matched payment

Write \(J_0=\sum_i v_i\sum_{j\in\mathcal P}m_0(j)f_{ij}\) with the real product-of-heights cut. The [independently restored R279 (12)](../../research/gpt-independent-audit-279.md) gives
\[
 \mathcal R_M+c_MH+P_M\le J_0+\langle u_0,y\rangle+\mathrm{err}_M,
 \qquad \limsup_p T^{-1/4}|\mathrm{err}_M|\ll_\eta M^{-1}.
\]
In the exact R278 (7) comparison \(\mathcal R_M+c_MH=\mathcal J_M-L_D-E_{\rm cut}-\sum_i v_i t_i e_i\). All three signed errors are \(o_{\eta,M}(T^{1/4})\). R278 gives \(\limsup_p T^{-1/4}|H-\mathcal J_M|\ll_\eta M^{-1}\), and the original shallow return is subcritical by the small \(u_0\) norm and R278 (10). Inserting the full comparison therefore gives
\[
 \limsup_p T^{-1/4}[H+P_M-J_0]_+\ll_\eta M^{-1}.                   \tag{2}
\]
This step uses the original timed debit in full and just the one half of the excluded deep-field surplus allowed by R279 (10). The exact correction through \(H\) is used before any limit. In particular it is neither an extra debit nor a credit for the observed \(c_M\).

## Projecting the baseline alone

The R280 upper-height bound and lower counting-norm payment both apply to the \(m_0\) term by itself. Replacing the product-cut adjoint by \(m_0 Kv\) costs \(O(T^{1/4}/\ell)\) by R280 (B) (or the weighted edge sum in R278 (3)). Thus \(\limsup_p T^{-1/4}|J_0+\langle D_E,Z_E\rangle|\ll_\eta M^{-1}\). The R280 Schur variational argument gives \(\limsup_p T^{-1/2}\langle U_E,B_EU_E\rangle\ll_\eta M^{-2}\), since the actual \(U_C\) is an admissible completion and \(\|U_L\|=O(T^{1/4}/M)\). Also \(\|D_E-U_E\|=o_{\eta,M}(T^{1/4})\). On eigenvalues above \(\lambda\) and against \(\|Z_E\|\le1\), the projection therefore costs \(O_\eta(T^{1/4}/(M\sqrt\lambda))\) in prime limsup. This proves (1) using (2).

In particular on any genuine failing sequence \(H\ge \varepsilon T^{1/4}\), for every sufficiently large fixed \(M\), the spectral space for \(\lambda=C_{\eta,\varepsilon}/M^2\) must carry \(\|Q_{M,\lambda}(m_0Kv)_E\|\gg_\eta\varepsilon\) on all sufficiently large primes of that sequence, with fixed \(C_{\eta,\varepsilon}\). Choose the constant so that the normalized error in (1) is smaller than \(\varepsilon/2\), use \(P_M\ge0\) and \(\|D_E\|\ll T^{1/4}\). This forces a nontrivial actual masked Paley overlap with the near-null space at inverse-square width. Merely proving that the space has small relative rank does not bound that overlap. Proving its uniform vanishing at \(\lambda_M=M^{-2}\log^2(2+M)\) would be stronger than the signed sufficient comparison.

## Finite checks

An in-memory extension of the [R279 interval checker](../../research/paley-279-signed-retention-rate-gap-check.py) verified the two exact signed ledger identities before inequalities (1)–(2) on all 15 original finite allocations. It kept the measured signed gate, edge, lift and row errors, and verified that the signed time correction minus the allowed half-threshold surplus was nonpositive. A separate floating-point diagonalization on the same physical fields verified the cut-adjoint reconstruction and orthogonal split at the illustrative width \(M^{-3/2}\) wherever the finite complement block was invertible. At \(p=97,M=2\) the finite band had 18 sites and six directions at this width. The unprojected baseline, projected baseline and \(P_M\) were approximately \(0.24378542,0.10298900,0.01101761\). These check the decomposition at those finite inputs. They do not estimate the prime limit or verify a critical sequence.
