# Short pairing orders with bulk contact on most allowed shifts

Post-dispatch calculation for **cand:delayed-window-negative-tail**, pending independent review. Combine the [shifted occupation identity](round-286-spatially-translated-occupation-balance.md), (3)–(4), with the [adaptive short pairing order in R286](../../research/gpt-signed-persistent-positive-visits-286.md#an-exact-pairing-at-shrinking-distance-on-the-decision-family). Keep the genuine critical decision class, actual cold taper \(\gamma_h\), frozen original adjoint \(w'\), both signs of the retained R285 heights and the full \(P_M^*\). No variant of the visit gate is used for the signed score.

Fix \(0<\zeta<1/2\) and \(R=\lfloor nT^{-1/2+\zeta}\rfloor\). For \(D=J'\cup S\), let
\[
 \mathcal C_D(d)=\sum_{t\in I}\gamma_h(t)
                \langle\mathbf1_{D^c}C_t,\tau_d(\mathbf1_{D^c}A_t)\rangle,
 \qquad c_\gamma=\sum_{t\in I}\gamma_h(t).
\]
The event \(\mathcal B=\{d:|\mathcal C_D(d)-c_\gamma|>C T^{7/8}\}\), with sufficiently large fixed \(C\), has size \(O(nT^{-1/8})\). Here \(D\) is the actual spatial selection and may depend on the orbit. Allow \(d=0\) in \(\mathcal B\).

Use the same family \(\mathcal U_s\) of unit positive-run orders as R286 (10), with \(|\mathcal U_s|=n^{1-o(1)}\). For any \(d\ne0\bmod n\), put \(g=\gcd(d,n)\) and \(m_d=n/g\). The uniform units modulo \(n\) send \(d\) to the \(\varphi(m_d)\) residues with gcd \(g\), with exactly \(\varphi(n)/\varphi(m_d)\) units per fiber. This follows from the surjection of the unit reduction map modulo \(m_d\) and multiplication by \(d/g\) there. There are at most \(2\lfloor R/g\rfloor\) such residues with least absolute representative at most \(R\), including none if \(g>R\). Consequently
\[
 \operatorname{Prob}_{k\in\mathcal U_s}(|kd|_n\le R)
 \le \frac{2R}{n}\frac{\varphi(n)}{|\mathcal U_s|}
                         \frac{m_d}{\varphi(m_d)}
 \le (R/n)n^{o(1)} .                                                \tag{1}
\]
This is uniform in \(d\). Averaging the count of exceptional shifts in the short arc over \(\mathcal U_s\) gives
\[
 \mathbb E_k\,\#\{d\in\mathcal B:|kd|_n\le R\}
     \le 1+R T^{-1/8+o(1)}.                                         \tag{2}
\]
The additive one accounts for \(d=0\), whose location is fixed.

The same averaging that proves R286 (10) bounds the mean discrepancy of the two normalized actual adjoint signs by \(T^{-1/2+o(1)}\) on \(\mathcal U_s\). Apply Markov's inequality with factor four to this nonnegative discrepancy and to the exceptional count in (2). Some \(k\in\mathcal U_s\) satisfies both estimates simultaneously, with at most the constant factor four. Use this \(k\) for the windows and the equal-mass bins of R286 (11)–(13). Their proof needs the stated discrepancy upper bound and the exact positive-run moments, both of which hold for this choice. Its locality radius \(nT^{-1/2+o(1)}\) is at most \(R\) eventually. Thus the actual signed bins have their original exact marginals and preserve \(B_{\rm keep}\). At all but \(O(1+R T^{-1/8+o(1)})\) of the permitted geometric shifts \(d\), the original tapered positive–negative contact off \(J'\cup S\) is \(c_\gamma+O(T^{7/8})\).

The simultaneous choice uses both the true adjoint and the bulk contact profile. The contact compares \(C_t(i)\) with \(A_t(i+d)\) on raw tapered visits. The bins compare retained positive heights with both signs of the adjoint. To use this contact for a signed upper bound still requires a connection to the weighted pairs that the actual bins use. Counting the atypical shifts alone neither pays those pairs nor bounds the original excess at typical shifts.

## Finite counting checks

A deterministic check enumerated the unit fibers, positive-run units, and membership in three diagnostic radii for every nonzero shift at \(p=53,97,181,997\). It verified the bound by \(2\lfloor R/g\rfloor\) times the unit fiber size on 1,974 shift–radius instances. These are finite checks of the arithmetic enumeration in (1). The tapered contact identity and its finite orbit checks are in the linked calculation. The simultaneous discrepancy and exceptional-count estimates are asymptotic.
