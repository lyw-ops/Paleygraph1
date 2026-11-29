# Negative mass drift for a centered reflection

There is a real centered reflection on 15 coordinates for which the canonical damped mass has negative derivative on an open interval of damping widths. The example applies to the abstract moving-width identities with \(K=K^{\mathsf T}\), \(K^2=H\), and \(Kj=0\). The eligible-prime monotonicity question remains open. [Outward checker](codex-width-monotonicity-control-232.py)

## Exact construction

Take \(j=\mathbf1/\sqrt{15}\), \(H=I-jj^{\mathsf T}\) and \(a=9413/10000\). Set \(u_0=a+a^{-1}\), \(w_0=a-a^{-1}\), and take \(w_1,\ldots,w_{13}\) from the integer list in the checker divided by \(10^5\). Choose \(w_{14}\) so \(\sum_i w_i=0\) and set \(u_i=|w_i|\) for \(i\ne0\). Thus \(u=\Phi(w)\) exactly. Define

\[
h=Hu,\qquad \delta=\|w\|/\|h\|,\qquad b_\pm=h\pm w/\delta.
\]

The two centered vectors \(b_+,b_-\) are orthogonal. Let \(S\) be spanned by \(b_+\) and the four listed integer columns projected onto \(\{j,b_-\}^\perp\). The checker proves that their Gram matrix is invertible, \(b_-\ne0\), \(0.9699<\delta<0.9701\), and \(\min_{i\ne0}|w_i|>0.048\). The matrix \(K=2P_S-H\) has \(K=K^{\mathsf T}\), \(Kj=0\) and \(K^2=H\). It maps \(b_+\) to itself and \(b_-\) to its negative, so \(\delta Ku=w\). The contraction shows that this is the unique canonical state at the specified \(\delta\).

## Certified derivative

Hold this same \(K\) fixed while changing the real damping parameter. At the constructed state \(D=\operatorname{diag}(w_0/u_0,\operatorname{sgn}(w_1),\ldots,\operatorname{sgn}(w_{14}))\) is the derivative of \(\Phi\). The implicit function theorem applies because the bulk values are nonzero and \(\|\delta KD\|<1\). The derivative and its mass component are

\[
\frac{dw}{d\delta}=(I-\delta KD)^{-1}w/\delta,
\qquad \frac{dg}{d\delta}=\frac12j^{\mathsf T}D\frac{dw}{d\delta}.
\]

Outward Arb arithmetic at 192 bits encloses the derivative between \(-0.0091\) and \(-0.0088\). It follows by continuity that the derivative is negative on an open interval. Both changes of variable \(t=\operatorname{atanh}\delta\) and \(\beta=\operatorname{atanh}g\) preserve this derivative sign. The state is exact by the construction of \(K\), including the zero-floor activation and the moving root. The center reflection in this example is outside the Paley family.

Replay with `.venv/bin/python -B research/codex-width-monotonicity-control-232.py`.
