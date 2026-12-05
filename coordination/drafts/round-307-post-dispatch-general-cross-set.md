# One-sided cross-set candidate for general receiver sets

Received from session 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5. This formula was submitted after the R307 dispatch was frozen, and its mathematical status awaits independent review. It continues to use, from the [first submission](round-307-post-dispatch-top-mass-cross-set.md), the fixed ordinary negative sign, \(t=(2h)^{-1}\), \(m=\lfloor n/(2\sqrt q)\rfloor\) and \(L=2h^2/T^{3/2}\).

From the spectral decomposition the submission writes \((\gamma I-K-\kappa J)d=\lambda x\), where \(\gamma=(1+t^2)/(1-t^2)\), \(\lambda=2t/(1-t^2)\). For any non-root set \(A\) with \(|A|\le m\), let \(S_A=\sum_{i\in A}d_i\) and \(R_A=\sum_{j\notin A\cup\{0\}}d_j(K\mathbf1_A)_j\). The candidate identity is
\[
R_A=\gamma S_A-\kappa a|A|/\sqrt n-\lambda\sum_{i\in A}x_i-M(K\mathbf1_A)_0-\langle K\mathbf1_A,d\mathbf1_A\rangle.
\]
Since \(x\ge0\), the new term only lowers \(R_A\), while the internal term is at most \(S_A/2\) in absolute value, hence \(R_A\le(\gamma+1/2)S_m+O(1)\). When the actual \(m\) largest positive non-root coordinates are taken, the new term vanishes by complementarity, giving \(R_A\ge(\gamma-1/2)S_m-O(1)\). The candidate conclusion is
\[
 S_k(d_-)=o(L)\quad\Longleftrightarrow\quad
 \sup_{\substack{A\subseteq\widehat H\setminus\{0\}\\|A|\le m}}(R_A)_+=o(L).
\]
This formula requires only the positive-direction cross-set sum over general receiver sets. If the square comb makes \(S_k(d_-)\gtrsim L\), the candidate equivalence gives a positive-direction lower bound for the same-width true squares.

The candidate belongs to the positive budget of `cand:delayed-window-negative-tail`, and still uses the same actual \(d_-\) and the same width. The earlier replay covered only the actual sorted set or the designated full-top-sum set, and did not take the supremum over the general receiver sets in the formula above. True primes need a new one-sided signed estimate. The opposite-side energy remains the second budget of the same price difference.

Recorded at (UTC) 2026-12-05T01:25:53.972320+00:00
