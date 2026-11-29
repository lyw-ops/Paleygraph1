# Completing the activation mask with paid cells

Follow-up to the R256 projected activation-band calculation and the R257 split coherent control. Keep the original receiver \(v\), its bulk support \(S\), both floors, every fixed threshold and the full signed debit. In the critical range, fix a medium band \([u,U]\) and marked cutoff \(Q\) as in R256. Let \(A_t\) be that actual band in \(S\) when \(q_t\le Q\); discard the \(q_t>Q\) inside rows with the existing \(O(T^{1/4}/Q)\) bound.

At other times allow a weight \(\omega_{ti}\in[0,1]\) supported on \(S\), with \(\omega_{ti}=1\) on \(A_t\). The exact vector identity for \(a_t=\omega_t k\) still holds. The difference between its signed inside contribution and the full signed inside lies in the already priced low and high activation tails. Their bounds are on individual absolute values and apply to \(1-\omega_t\) as well. The projected form therefore needs only a choice of these completions with
\[
 \sum_{t:q_t\le Q}\|P_+(\omega_t k)\|^2=o(T^{-1/2})
\]
for the required fixed cutoffs. At noncritical energy the same reasoning uses the moving low and high cutoffs proved in R256 and all marked factors. Block averaging may be applied to the completed masks using the R257 temporal estimate. The exterior and debit terms remain in their original quantities.

For a single time this is the finite convex minimization of \(\|P_+f\|^2\) over \(f_i=k_i\) on \(A_t\), \(f_i=0\) off \(S\), and \(f_i\) between \(0\) and \(k_i\) elsewhere, with the endpoints ordered for negative \(k_i\). Choosing \(f=1_{A_t}k\) recovers the fixed-band test; choosing \(f=1_S k\) allows the full receiver to contribute to cancellation between bands. In the split coherent control, the single-half projection is critical on the selected interval, while the admissible full-cell completion has subcritical projected mass. Thus the half-cell obstruction does not obstruct this completed test.

This is a proposal for how to use the genuine negative sector when there is no small raw count. A quantitative prime argument would still have to exploit the chosen support and the actual \(k_i\) to construct such completions or prove a signed lower bound directly. Nothing here bounds the completed norm for the primes or excludes a primary obstruction in the exterior.
