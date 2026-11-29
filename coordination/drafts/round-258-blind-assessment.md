**R258 establishes a subcritical cost for two replacements on the same partition, at every allowed energy.** R257 already gave a subcritical signed local transfer and a sharper singleton arithmetic estimate. R258’s advance is to allow pieces with arbitrary internal offsets, select one partition for the whole time window, and identify the part of the *actual* transverse Schur correction that survives this selection. The signed estimate needed for the prime tail remains open.

### What R258 inherits

- **Local algebra and signs.** The centered terminal \(P(1_Bv)\), backward contraction and midpoint loss, identity \(h=KMh+2K\Delta\), and transposed inverse \(g_B=(I-M_BK_{BB})^{-1}\ell_B\) are all in R257. So are the positive signs of the exterior, marked, and increment terms in the bulk-source convention, the negative sign in the hinge, and the inclusion of \(S\setminus B\) in the exterior. The marked Abel estimate is paid once on the unsplit terminal.
- **Prime arithmetic.** R257 supplies \(K^2=P\), \(k_0=-1/n\), entry flatness, and the quadratic–cubic character-sum calculation giving \(\|\operatorname{diag}A_t\|_2=O(1)\) for \(A_t=K(M_t-\bar m_tI)K\). R257 already used this to replace the singleton column-parallel term at total absolute cost \(O(T/\sqrt n)\). Its deterministic piecewise Schur substitution cost \(O_\eta(\rho\sqrt{E_b})\). The distinct-column slope and its mean-slope partner were already explicit there.

### What the random partition adds

R258 extends the singleton projection to the span of the columns \(KI_B\), with exact Gram matrix \(G_B=I-\mathbf1\mathbf1^*/n\). Two different estimates then make a common partition possible. Conditioning on a receiver’s color gives the exact second moment of \(K_{BB}\ell_B\), which controls a reusable upper bound for the Schur substitution. The centered parallel return requires a cubic indicator calculation: the proof separates three distinct labels, two equal labels, and all three equal. The inherited arithmetic diagonal bound pays the all-equal term, which receives no saving from coloring. Selecting on the **sum of the two nonnegative error bounds** gives both prices on one draw without assuming independence across times or colors.

The signed pair estimate goes further. Applied to \(KU_t\), it controls the difference between the original inside pairing and its singleton inside contribution. Applied to \(A_tU_t\), after completing the intermediate index and paying the marked, local, and centered parallel subtractions, it gives equation (2). The surviving scalar on a site-colored piece is
\[
\sum_{i\in B}\ell_i(A_tU_t)_{ii}v_i.
\]
The product is formed on the **full space** before restricting its endpoints. This is the decisive distinction in the arithmetic: R257 bounds the diagonal of \(A_t\), whereas the diagonal above pairs an entire row of \(A_t\) with a propagated column of \(U_t\). Neither report proves a comparable diagonal saving for that product.

### Hypotheses and proof dependencies

For fixed \(\eta>0\), \(\log n=o(L)\) ensures the occupancy union bound and \(L=o(\sqrt n)\) ensures inverse control and \(T\sqrt{L/n}=o(T^{1/4})\). The claim is existential **for each realized orbit and terminal**, with its selected partition fixed over \(I\). The orbit, \(S,v,q_t,U_t\), and any prescribed atoms must be fixed before the independent color draw. They may depend on the entire trajectory. Replacing the common propagator by one recomputed from each colored piece would invalidate the indicator calculation. Simultaneous selection covers the stated finite collection of error bounds. When \(s\le L\), a direct one-piece estimate applies. The sparse-retention conclusion requires \(s/L\to\infty\).

Bounded atoms preserve their internal signed response. For arbitrary such atoms, the stated total price relies on an additional **uniform four-distinct-shift moment** cited by R258. The supplied reports give the Gram row-sum deduction from that moment, but do not reproduce its proof. The bounded-internal-offset route likewise cites a whole-diagonal estimate beyond R257’s displayed offset-zero calculation. The abstract matching-permutation example pinpoints the need for extra input: operator norms and main-diagonal control alone permit a large all-equal-atom term. It is a coefficient example only. Reflection pairs eliminate the odd response exactly by symmetry, while leaving the even signed response to be estimated.

### What remains open

The first transverse exterior \(\langle(1+m_F)k_F,r_F^B\rangle\) still has uncontrolled sign. Equation (2) also leaves the propagated diagonal, or the full within-atom block return for forced atoms. These enter \(Z\) with the distinct-column term \(w_{t,B}^*\alpha_B\) and the mean-slope term \(\bar m_t\ell_B^*(u_{t+1}^B)_B\). The required estimate is still
\[
[-B_0-D-C_v-Z]_+=o(T^{1/4}),
\]
with the original signed prefix, the threshold using \(d\), and all \(d-1\) occupation terms. The transverse-energy lower bound requires persistence, \(N/\max_t q_t\to\infty\), and supplies no sign. Typical loss of cross-site credit under independent coloring also leaves open exceptional favorable partitions. Only \(E_b=o(\sqrt T)\) closes directly from \(H\le\sqrt{E_b}\). Critical and larger energies through \(8T\), the first D2 tail, and the ordinary prime Lovász theta limit remain unresolved.

R257’s six-cell counterexample refutes model-uniform completed-mask and charged-tail savings for its **flat Walsh-based reflection class** with the original charging rule at \(\eta=.005\). It gives no counterexample for prime Paley operators or square-order finite-field Paley operators. R258’s four-prime replay provides finite floating-point checks on selected draws. The two texts support this mathematical dependency assessment, but establish neither actual dispatch nor prior recognition of the new steps.
