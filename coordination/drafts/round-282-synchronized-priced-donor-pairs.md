# Receiver-priced donor products of synchronized actual lags

Post-dispatch calculation for `cand:delayed-window-negative-tail`, pending independent review. Use the true class of [R282](../../research/gpt-signed-retained-displacements-282.md), fixed sufficiently large \(M\) through qualifying primes, and an actual sequence \(H\ge\varepsilon T^{1/4}\). Use the original signed charge \(P_M^*=\sum_S v_i\pi_i\), where \(\pi_i=\beta_i+b_i-d_i^*\ge\theta/4\). Keep all original definitions, including the full warm debit and the original time correction on its actual rectangle.

Use the R282 small-entry matrix \(L\), with the physical centered Gram and any of its permitted \(o(T)\) whole-displacement removals. Let \(U^{\rm loc}=\mathbf1_{E\cup C}U\), \(z=L^*U^{\rm loc}\), and \(S_0=\{i\in S:r_i\le B_*T^{-1/4}\}\) with the fixed terminal-height constant from R281. Define one receiver observation for every lag below,
\[
 \omega_i=\mathbf1_{S_0\cap\{z_i>0\}}\,v_i/\pi_i.                  \tag{1}
\]
The positive-row convention uses the physical endpoint source once. It is held fixed when probing different actual times. The receiver, its charge, the masks and the matrix \(L\) are all the original ones. The truncation to \(S_0\) acts on the tested flux only.

## A confirmed excess would pay the full charge in the square test

The R282 direct comparison and true-lift estimate (6) give a decision-size excess with the physical source in the linear test. On the complement of \(S_0\), \(\|v\|=O_{\eta,\varepsilon}(T^{-1/8})\) in restricted norm, by the terminal fourth-moment height bound of R281. The full centered Gram is contractive. The matrix \(L\) differs from it in norm by \(o_{\eta,M}(1)\), since the diagonal, exceptional coefficient Frobenius bound, and discarded displacement row and column sums from R282 (4)–(5) all tend to zero. It follows that for sufficiently large fixed \(M\), and then sufficiently large primes on the sequence,
\[
 F_0-P_M^*\ge \tfrac12\varepsilon T^{1/4},\qquad F_0=\sum_{i\in S_0}v_i z_i .
\]
For \(P_0=\sum_{S_0}v_i\pi_i\) and \(P_1=P_M^*-P_0\), the exact R282 square expansion on \(S_0\) gives
\[
 2(F_0-P_M^*)=\|\sqrt\omega z\|^2-P_0-2P_1-\sum_{S_0}v_i
 \left(\frac{([z_i]_+-\pi_i)^2}{\pi_i}+2[-z_i]_+\right).             \tag{2}
\]
In particular \(\|\sqrt\omega z\|^2\ge P_M^*+\varepsilon T^{1/4}\). The actual omitted receivers still supply the full charge and appear with coefficient two in (2). The multiplier \(\omega\) is bounded in sup norm by a constant depending on \(\eta,\varepsilon\), since \(\|v\mathbf1_{S_0}\|_\infty=O_{\eta,\varepsilon}(T^{-1/2})\) and \(\pi_i\ge\theta/4\). Also \(P_M^*=O_\eta(T^{1/4})\), by \(V\le\langle r,v\rangle\), \(b_i,|d_i^*|=O(\theta)\) and \(\theta\|v\|_1\le\langle r,v\rangle\).

## A shorter synchronized window preserves the quadratic threshold

Use the construction of the [endpoint-strip draft](round-282-low-occupation-endpoint-strips.md) with \(q=\lfloor T^{1/6}\rfloor\) in place of its longer window. This still fits inside both original endpoint sums of \(W\). The same proof gives \(\|\mathbf1_{\mathcal P}e\|=O_{\eta,M}(T^{1/12}G)\), using \(T^{1/4}/q+\sqrt q\log(2+q)+qT^{-1/4}+1\). At tolerance \(G^{-1}\), the discarded actual sender norm is \(O_{\eta,M}(T^{1/12}G^2)\). With its one good set \(R\), put
\[
 u^{(k)}=\mathbf1_{(E\cup C)\cap R}(x_{a-k}-x_{b-k}),\qquad 1\le k\le q.
\]
The sup over \(k\) of \(\|u^{(k)}-U^{\rm loc}\|\) is \(O_{\eta,M}(T^{1/12}G^2)=o_{\eta,M}(T^{1/8})\). On \(R\) use the exact endpoint identity and the uniform state-variation bound by \(e\). On the discarded part use its mass price. These are actual synchronized state differences with the cold sign and warm error of (2) in the endpoint-strip draft. In particular the local exact cold positive-factor difference has opposite sign to \(U\) there, apart from zero. This constraint does not determine the sign of the transported squares.

Since \(\omega\) is bounded and \(L\) has bounded operator norm, replacing \(U^{\rm loc}\) by \(u^{(k)}\) in the receiver-weighted **square root** changes it by \(o_{\eta,M,\varepsilon}(T^{1/8})\) uniformly in \(k\). Using \(P_M^*=O_\eta(T^{1/4})\) and the lower bound following (2) gives
\[
 \|\sqrt\omega L^*u^{(k)}\|^2\ge P_M^*+(\varepsilon/2)T^{1/4}       \tag{3}
\]
eventually for every \(k\). This step only squares a known lower bound of size \(O_\eta(T^{1/8})\) after subtracting the error. It does not require an upper bound of that size on the actual quadratic observation. In particular the much larger error of the earlier Schur-to-physical lift is only used in the linear equation, before (2).

As in R282, discard any symmetric set \(\Xi\) of donor separations containing zero and of size \(o(\sqrt T)\) at fixed \(M\). Uniformly in \(k\), the absolute price per removed separation is at most the squared coefficient cap times \(\|u^{(k)}\|^2\sum_i\omega_i=O_{\eta,M,\varepsilon}(T^{-1/4})\). Thus (3) forces the signed sum over the remaining donor products of the **same actual lag** to exceed \(P_M^*+(\varepsilon/3)T^{1/4}\), at every one of the \(q\) times. An upper bound \(P_M^*+o(T^{1/4})\) in the iterated sense for one such actual time, or for their average, would suffice to contradict the assumed family. The sign and size of these surviving mixed products remain open.

## Finite check

A 1024-bit in-memory replay formed the true physical source, actual price and R282 finite coefficient and displacement cuts at \(p=53,97,181\), \(M=2\). With a single actual receiver chosen as an illustrative finite test and the other original receiver charge kept, it verified (2) exactly in all three cases. At \(p=97\), the one-site squared observation, its own charge and the complement charge had midpoints \(0.00302635,0.00550881,0.00550881\). The finite endpoint-strip controls are given in the earlier draft. These are checks of the inequalities' input conventions and identities, with no asymptotic sign conclusion.
