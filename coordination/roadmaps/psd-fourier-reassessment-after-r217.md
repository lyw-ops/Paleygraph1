# Full PSD and direct Fourier reassessment after R217

2026-11-26, route assessment by the Codex coordinator. The baseline is the R217 acceptance. This note adds one finite-certificate experiment; the original θ conjecture, the scope of the R217 acceptance and the existing `hold` decision remain as stated in their own records. [R217 acceptance](../../research/round-217-acceptance.json) · [R217 coordinator record](../round-217.json)

## What each of the two routes can deliver

Let $Q=(\mathbb F_p^\times)^2$, $n=(p-1)/2$, and let $H$ be the Paley local graph on $Q$. Write $\theta_+=\vartheta(\overline H)$, $\theta_-=\vartheta(H)$. The ordinary Fourier LP allows a real even position row $f$ to take negative values inside its support and requires only that its spectrum be nonnegative. Take $f(1)=1$; then $w=\widehat f/n$ is a probability and $\theta_+=n\max w(0)$. The dual of the full codegree completion, after averaging over multiplication by squares, also optimizes over the same positive-side feasible cone, but its main objective term is the two-ended spectral deficit $\sum w_k(1-X_k^2)$ at the nonzero frequencies. Raising the lower bound on this deficit and controlling the root atom are two different goals. [Magsino–Mixon–Parshall, Proposition 2](https://arxiv.org/html/1907.05971) · [R202 full dual formula](../../research/native-claude-audit-202.md#consequence-for-subsequent-work)

**The full PSD completion is suited to an intermediate upper bound.** For a fixed edge-codegree prescription, the verified corollary is $\theta_+\le2+\sqrt{p/2+4c}$, where $c$ is a spectral upper bound of the corresponding real symmetric completion. The ordinary mathematical argument of the public entry gives $c>p/192$ on eligible primes ($p\ge1024$). Hence the upper bound produced by this one formula, after division by $\sqrt n$, has an asymptotic floor of at least $\sqrt{25/24}$ even at its optimum. This computation limits the right-hand side of the formula; the value of the original $\theta_+$ remains open. $\limsup c_{\rm free}(p)/p<1/8$ can still provide a fixed-ratio improvement; if in the future a new separation certificate can be derived from the simultaneous non-edge zero constraints, the route can be reopened at this milestone. R202 has already given the two-ended dispersion equivalence, and R207 has already tested adding dense square codegree columns. [Jig #7 statement 6](https://jig.so/p/7?s=6) · [The linear obstruction of statement 18](https://jig.so/p/7?s=18) · [R207 synthesis](../checkpoints/round-207.md)

**Direct Fourier centers first on the original one-sided bound.** $\theta_+\theta_-=n$. If one can construct a positive-side feasible row with $\widehat f\ge0$, $f(1)=1$, satisfying $\widehat f(0)\ge(1-o(1))\sqrt n$, this directly proves $\theta_-\le(1+o(1))\sqrt n$. This one-sided target is also compatible with square order. Below we first test an exactly computable restriction on the construction and use the result to decide whether to put it into the next round. [Ordinary Fourier conventions](../../research/fourier.md) · [Square-order control](../../research/square-order-control.md)

## Finite-certificate experiment for triangle rerooting

The positive-side allowed set $D_+=\{t\in Q:1-t\in Q\}$ is closed under $t\mapsto t^{-1}$ and $t\mapsto1-t$, because $-1\in Q$. The two maps generate a six-element triangle rerooting action; short orbits are included as well. First set the row coefficients within each orbit to one common free real number; then allow each orbit to be split into groups by $\chi(1+t)$, with one real coefficient per group. The latter still preserves $f(t)=f(t^{-1})$. Both restrictions keep the diagonal, the allowed support and the full spectral nonnegativity constraints. In the repository, R189 used the same action in the intercept and correlation counts; here we only found its use on different objects, and this experiment is not treated as a first proposal relative to the external literature. [The existing action in R189](../../research/native-claude-ordinary-prime-intercept-fibre-t0-189.md)

Let the coefficient of group $O$ be $z_O$, and $B_{kO}=\sum_{t\in O}\operatorname{Re}\eta_k(t)$. The nontrivial frequencies give $-Bz\le\mathbf 1$, and the objective is $1+\sum_O |O|z_O$. From $f(1)=1$ and spectral nonnegativity one gets $|z_O|\le1$. So any nonnegative frequency weight $y$ gives an exactly replayable upper bound

$$1+\sum_k y_k+\sum_O\big|\,|O|+(B^{\mathsf T}y)_O\,\big|.$$

HiGHS only proposes candidates. The checker takes $y$ and the constructed row as rational numbers and encloses all residuals outward using the rational cosine intervals of `theta.py`. The lower certificate repairs the tiny negative spectrum by adding to the diagonal and then renormalizes. No floating-point optimality or floating-point feasibility needs to be assumed. [Checker program](triangle-rerooting-fourier-check.py)

There is also a direct lower bound on the spectral loss. If the unconstrained feasible row has value $V$ and after orbit averaging the minimum spectral value is $-d$, then the value after adding to the diagonal and normalizing is $(V+d)/(1+d)$. Given an upper bound $R>1$ for the hard invariant family, when $V>R$ one must have $d\ge(V-R)/(R-1)$. Rerooting averaging preserves the value of the original row, so pure averaging cannot remove this negative spectrum.

**The square-order distinction.** If $q=r^2$, the exact optimal row $\mathbf 1_{\mathbb F_r^\times}$ is already in the hard invariant family. The elements of the small field that are nonzero and not equal to $1$, together with their complementary points, stay in the small field, and the six rerooting maps preserve this support. It is the indicator of a subgroup, so its Fourier spectrum is nonnegative. Square order passes this restriction exactly. [Square-order optimal row](../../research/square-order-control.md)

### Interval results

The first three numerical columns are all divided by $\sqrt n$. The last column is a lower bound on the magnitude of the negative spectrum when that unconstrained constructed row is orbit-averaged; it is not divided by $\sqrt n$.

| $p$ | Optimum interval under the hard rerooting restriction | Optimum interval after relaxing by $\chi(1+t)$ | Lower bound on the unconstrained feasible value | Lower bound on the negative-spectrum magnitude after averaging |
|---:|---:|---:|---:|---:|
| 101 | [0.793554, 0.793555] | [0.815059, 0.815060] | 0.889576 | 0.147242 |
| 401 | [0.831094, 0.831095] | [0.879442, 0.879443] | 0.984764 | 0.202095 |
| 1009 | [0.824158, 0.824159] | [0.903071, 0.903072] | 0.990939 | 0.213926 |
| 4001 | [0.831496, 0.831497] | [0.892747, 0.892748] | 0.997803 | 0.205536 |
| 9413 | [0.826529, 0.826531] | [0.888205, 0.888206] | 1.000430 | 0.214175 |

From the repository root, run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B coordination/roadmaps/triangle-rerooting-fourier-check.py`. The exit code of this run was zero; checker SHA-256 `adfa6abf4a08979612af106dcb6c4b2f25eb7fa2f7a2c3dc2835a9284eb75216`, stdout SHA-256 `2605a79f9daabbcfcb18582a0b4b3d2a782e059e1192099c16093326862d2ab4`. These are outward intervals at five finite primes, with no review by an independent agent, and the uniform loss along the primes has not been tested.

## Decision

**R218 remains on hold.** Both restrictions cause a strict loss at every prime tested, and even relaxing by the existing antipodal-point character did not recover the unconstrained feasible value. The exact pass at square order shows that testing square order alone cannot screen out this loss. The current evidence is not enough to dispatch an attempt to prove that either of these two constructions attains the main constant; if later there really is a uniform asymmetric construction, or a positivity repair that preserves the support and the marks, it will then be assessed against the direct Fourier one-sided bound. The full completion continues as a separate intermediate milestone.
