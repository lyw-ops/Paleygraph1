**R252 adds a finite-bias transfer theorem.** Its new claim is that two marked stationary values, at biases \(0\) and \(1\), detect the unbiased energy \(E\) at the scale \(E/T\). R250 already identified the target \(E=o(\sqrt T)\) and proved its equivalence to the unbiased susceptibility bound and the signed spectral-window estimate. R252 supplies another way to prove that same target. The prime-uniform saving remains open.

**What makes the transfer new.** The stationary identity (2) already gives \(1-g\asymp E/T\). The difficulty is recovering \(1-g\) from the marked entries alone. For \(R_h=1-2\sinh(\xi_h-\xi_0)/h\), the crossed identity (3) gives
\[
R_h=1-g+\frac{B_{h0}-B_{0h}}{h}.
\]
At fixed bias, the switch bound from (4) is too coarse to give a positive lower comparison. The new step is the rescaled unbiased trial in (5). It preserves every bulk sign and gives an exact weighted bound on switches between the actual endpoints. For either sign of \(h\), the switch term that could reduce \(R_h\) receives the larger weight \(e^{|t|}\). Together with \(g\ge g_*>1/3\), this gives
\[
R_h\asymp_H 1-g\asymp E/T
\qquad (0<|h|\le H),
\]
uniformly over eligible primes, including as \(h\) tends to zero. This comparison uses stationary identities and the lower bound on \(g\). R250 enters when identifying the resulting rate with its susceptibility and spectral criteria. It also supplies the norm bounds in (9) after R252 identifies the one-sided tangent at each fixed prime.

**Obstruction and missing estimate.** The direct secant argument (10) needs the counting norm of the *new amplitudes* on switched sites. Equations (4) and (5) control products of old and new amplitudes. An old value \(a>0\) switching to \(-b<0\) gives squared linearization error \(4b^2\) against switch product \(ab\), with unbounded ratio \(4b/a\). This identifies a specific gap in that argument and leaves stronger Paley-specific norm estimates open. The inherited Walsh example gives a separate limitation: on that different kernel the fixed-bias deficit has critical size \(T^{-1/2}\).

For the actual primes, the missing estimate can now be stated as \(\xi_1-\xi_0=\operatorname{asinh}(1/2)+o(T^{-1/2})\). The \(p=5\) example checks one genuine switch, and the Picard bounds specify how accurately to measure the deficit for a given prime. Neither establishes its asymptotic rate. A proof of that rate would give \(E=o(\sqrt T)\), then the credited first-tail bound through the cited R227/R220 transfer. Necessity for the tail remains open.

**Implications for the work.** The scalar estimate can be pursued immediately as an alternative to bounding R250’s pairing. A proof of either estimate would settle the other through their common energy criterion, so neither has to be proved first. The ordered nonzero-frequency Jacobi phase is still listed as pending. These are mathematical dependencies. The texts do not establish that work was reassigned, reordered, or stopped, or who had previously recognized the fixed-bias route. The reported digest matches concern provenance and cannot settle those historical questions.

**Priority checks for detailed audit**

- Re-derive (3)–(5), tracking the residual \(cS\,Pu\), the factor \(16\) at the mark, and the assignment of \(e^{-t}\) and \(e^t\) to the two switch directions. These are the steps on which the finite-bias result turns.
- Check (7) for both signs of \(h\), including the strict lower margin from \(g_*>1/3\), its validity at \(p=5\), and uniformity after division by \(h\) near zero.
- Check the fixed-prime tangent construction at exact bulk zeros and the use of R250 for the resulting mask. Separately verify the R248 marked-resolvent substitution and error absorption in (10)–(11), which belong to the auxiliary secant argument.
- For the downstream tail claim, verify the cited transfer with its original floor, interval, and thresholds. The pasted texts state that implication without reproducing its proof.
