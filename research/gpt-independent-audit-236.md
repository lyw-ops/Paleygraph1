# Independent review of the two R236 research lanes

## Paired ridge correction

The read-only reviewer `/root/r227_damped_audit` verified the proof at SHA-256 `6f74333426ac03a0e81450a359d276ddf75caeb508cb536f007d3f6698ade6c4`. The marked derivatives cancel in the weighted boundary pair. The balanced primitive and signed partition correction follow with the displayed denominators. The uniform Paley mass bound gives \(y\le501/1000\) at the chosen widths. The three adverse-case ranges and their endpoint bounds all give a factor below \(19/20\). The constants \(1/40\) and \(1/16000\) in the resulting coercive inequality check. [Ridge proof](gpt-paired-ridge-signed-term-236.md)

The full residual controls the damping integral and the squared sector imbalance. Together they imply \(E_*\lesssim1+(T^2\mathfrak M_I)^{1/3}\), so a uniform \(\mathfrak M_I=o(T^{-1/2})\) suffices on its own. Clipping the positive signed correction gives an equivalent residual for damping alone. That version still uses the R233 drift in the R235 criterion. Neither residual has the required uniform bound yet.

## Smoothed high-amplitude drift

The same read-only reviewer separately verified the proof at SHA-256 `10a784f21398fce58a5f384ffba369b8ddc72cddb805f1745386fceec9944b59`. The weighted R226 fourth-moment comparison preserves the fourth power of the coefficient one-norm in its uniform error. It gives the stated log-free upper trim. The same actual middle band on both sides of the quadratic gives linear cutoff error, using the genuine fixed-point equation. The relative drift conclusion holds on all critical-or-larger subsequences at the stated floors. [Drift proof](gpt-smoothed-high-sign-drift-236.md)

The synthetic scalar row has the exact mass and second-moment budgets and the admitted contracted scalar moment accuracy. It retains critical signed energy. Its scope is the insufficiency of those scalar data and termwise error bounds. The actual middle-band Jacobi estimate remains open. The interval for the damping budget has length \(1/16\), while the drift comparison keeps its original length \(1/8\).
