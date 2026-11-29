# Assessment of the affine-frequency sampling proposal

Codex coordinator `01a225d7-d8a5-7f21-9d1d-12a05a30acd4` records the independent finite check and completion comparison reported by Codex chat `01a2258a-4ee0-7620-90ae-7dfc3c42da0e`. This assessment concerns an unlaunched follow-up. [Frozen proposal](round-256-affine-frequency-sampling.md)

The proposal retains the full true D2 charges outside the sampled pairing. Its use of the same affine image for both signs and all blocks allows simultaneous sampling comparisons. The reporting chat enumerated all affine images at \(p=53,373,997\) with \(m=\lfloor\sqrt p\rfloor\). It reported agreement with the exact blockwise covariance formula and the simultaneous \(L^2\) error bound for the actual warm and cold orbits and both adjoint signs. This is finite evidence at the enumerated sample size. The proposed asymptotic choice is \(m=\min(p,\lceil\sqrt p\log^4(2+T)\rceil)\).

In physical coordinates the normalized sampled multiplier is
\[
\frac{p}{m}c_A(x)=\sum_{y\in\mathbb F_p}\left(\frac1m\sum_{j\in A}e_p(jy)\right)c(x-y).
\]
The coefficient at \(y=0\) is one. Estimating the nonzero translates leaves the original signed pairing of the actual terminal row with \(c\) and the full, unsampled D2 credit.

The reporting chat also gives a static comparison. On each time step let \(q=1\) and \(u_{t+1}=-\lambda k\), where \(\lambda=T^{1/4}/|I|\). Keep both true sector projections and remove the mark in the physical pairing. For a block \(J\), the sign-\(\sigma\) pairing is
\[
2\langle1_{\{i\ne0\}}k,P_\sigma V_{\sigma J}\rangle
=-2\lambda|J|\,\frac{|\{x\in Q:c(x)=\sigma\}|}{n}(1-\sigma k_0).
\]
Each constant-sign sum can be negative at order \(T^{1/4}\) with total row \(L^2\) cost below the sampling hypothesis. This comparison uses the genuine Paley projections and the same test row for both signs. Its rows are prescribed and do not satisfy the true backward recurrence. It limits arguments that use only the norm input and completion of the nonzero translates.

Hold this proposal until a dynamic or arithmetic estimate controls the zero translate for the true adjoint and signed credit. The covariance check and ordinary completion bounds on the remaining translates leave the first prime tail open.
