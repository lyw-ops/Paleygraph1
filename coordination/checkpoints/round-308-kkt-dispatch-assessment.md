# R308 · Generation-49 KKT route assessment

2026-12-05, assessment by the generation-49 Codex coordinator. R308 is the latest limited acceptance; coordination is ready/hold, with zero formal calls in flight and zero awaiting dispatch. [Acceptance](../../research/round-308-acceptance.json) · [Coordination](../round-308.json) · [Actual start and terminal state](../round-308-inflight.json)

## What we learned · Normalization and existing scope

- Checked the 23 file hashes of R308. The replay evidence for the width, Fejér and LP runs records exit 0 and byte-for-byte agreement on 18, 24 and 12 lines respectively. This check covered the hashes and line counts of the three archived scripts, the three stdout files and the five source dependencies. The width run is a binary64 diagnostic; the signs, orders and energies of the Fejér run use integers and rationals; the LP run provides a finite feasible lower bound. [Replay evidence](../drafts/round-308-static-screen-replay/replay.json)
- The zero-bulk floor, unit-soft-mark fixed point of R250 takes \(r=(b+1)^{-1}\) and the ordinary sign \(+K\); in the R308 parameters this is \(t=r\), \(h=(b+1)/2\). The R227 reverse comparison and damping monotonicity put the energy at this point and the energy at \(h=b\) into the same full prefix equivalence. The low-spectrum pairing of R250 has already located this energy obligation. The true sign mask and the spectral filter in the pairing vary with the damping; when they are used, the actual data at the current width should be taken. [R250 two-sided spectral window](../../research/gpt-prime-mixed-boundary-saturation-250.md#a-signed-arithmetic-test-on-a-two-sided-window) · [R308 width comparison](round-308-terminal-width-reassessment.md#%E5%89%8D%E7%BC%80%E7%AD%89%E4%BB%B7%E4%B8%8E%E5%AE%BD%E5%BA%A6%E9%80%89%E6%8B%A9)
- Formulas (6)–(9) of R307 use the projection variance of the true complementary row and the inversion Kloosterman bound. The damping condition needed for its extension lower bound is that \(\kappa=(1-t)/(1+t)\) has a uniform positive lower bound, and \(h=b\) satisfies this condition. Hence for the current \(w=x_-+d_-\), the same additive Fourier extension norm satisfies \(A_p(w)\gtrsim p^{1/4}\). The termwise Gauss upper bound combined with the \(\ell^1\) mass gives an upper bound of \(O(1+A_p(w))\) on the squared load, and this budget does not reach the required \(o(n^{1/6})\). This obstruction constrains the extension budget. [R307 formulas (4)–(9)](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-additive-extension-of-the-actual-prime-optimizer)

## What resists · The same genuine-prime obligation

We continue to use cand:delayed-window-negative-tail. For all sufficiently large genuine primes \(p\equiv1\bmod4\), let \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and fix \(h=b=4T\), \(t=1/(2b)\). Take the true root-one nonnegative soft optimizers on both sides at the same \(t\) and their KKT duals; what must be proved, in the counting norm, is
\[
 \|(d_-)_{\rm bulk}\|_2^2+\|(d_+)_{\rm bulk}\|_2^2=o(\sqrt T).
\]
In the reciprocal normalization of R308, \(M=M_-(t)\asymp1\), \(X=x_-/\sqrt M\), \(D=d_-/\sqrt M\), and the non-root coordinates have pointwise complementarity. For \(g=\langle j,X\rangle=\langle j,D\rangle\), the energy formula gives the condition \(1-g^2=o(T^{-1/2})\) at the same scale. Combined with R227/R220, this budget gives the sufficient direction for the original first credited tail term. The first credited tail, the original wider genuine-prime price gap of R306, R298, the original logarithmic width of R303, the two R302 items, R287 (7) and the ordinary Lovász theta limit remain open. [R308 reciprocal energy formula and prefix](../../research/gpt-review-direct-optimizer-energy-308.md#both-soft-optimizers-and-the-inclusive-prefix) · [Original credited term](../../research/gpt-review-direct-optimizer-energy-308.md#transfer-to-the-original-first-credited-tail)

## Proposed next step · Dispatch judgment

This generation maintains hold. An effective new input should be able to handle the weights selected by the current complementarity condition, for example by giving, at the current damping, an \(o(\sqrt T)\) estimate for the true signed pairing on an R250-type low-spectrum window, and by checking the error outside the window. If a candidate mechanism can produce a uniform saving of that magnitude, it goes into a genuine-prime draft. If a candidate gives cancellation only on fixed columns or at fixed degrees, or has an obstruction of critical magnitude on the true weights, it is withdrawn to its range of applicability. The long width \(h=4T^2\) is used for the square control; normalization or finite controls can use an independent check.

| Shelved route | Current gap |
|---|---|
| Redo the root or mean resolvent of the actual mask | R248–R250 have already located the low-spectrum weights. An arithmetic saving aimed at the true spectral selection is still needed. |
| Control the actual weights by the fixed-column Gauss angle distribution | Katz's average runs over the multiplicative characters. The true mask and the filter vector vary with the same column data, and the required weighted estimate is still missing. |
| Use the Paley matrix RIP directly | The theorem checked takes an additive-difference conjecture for Paley graphs as its premise and acts on additive Fourier columns. The indices of the current \(K\) are multiplicative characters of the square subgroup, and a transfer to the current operator and the actual weights is still missing. |
| Uniformly control the static radius of the strictly nonnegative sector | A fairly strong sufficient formula and a finite feasible lower bound already exist; the uniform genuine-prime upper bound remains to be proved. |

## Reading path · Basis for the checks

[R248 true low-spectrum selection](../../research/gpt-prime-hard-root-gap-248.md) · [R250 signed weights of the actual mean](../../research/gpt-prime-mixed-boundary-saturation-250.md) · [Katz §9.5–9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84) · [Satake Theorem 10](https://arxiv.org/abs/2011.02907) · [Static strong condition and finite controls](round-308-terminal-width-reassessment.md#%E8%A1%A5%E5%85%85%E9%9D%99%E6%80%81%E7%95%8C%E4%B8%8E%E5%9B%BA%E5%AE%9A%E5%AE%BD%E5%BA%A6)
