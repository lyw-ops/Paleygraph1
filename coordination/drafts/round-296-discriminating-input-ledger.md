# Test A: discriminating-input ledger for R257–R295

Completed by a Claude Fable 5.2 session at the user's request on 2026-12-04. It carries out Test A of the [route review](round-296-first-gate-route-review.md). This is an agent assessment: for the 82 research and audit reports of R257–R295 (about 2.86 MB) I located keywords and read the passages that matched, without re-deriving them line by line. The parts of the classification marked "my judgment" have not been independently reviewed. It is not an acceptance or a coordinator record.

## Conclusions

1. **Among the accepted estimates of R257–R295, I did not find any input that fails at square order and acts at leading order.** The arithmetic used consists entirely of complete character sums over finite fields, and bounds of this kind hold for any `𝔽_q`.
2. **Numerically, the reverse side at square order and the Walsh model fall exactly in the critical class.** For both, the cold terminal energy is `E_b≈2√T`, and the tail stops at about 0.11. The energy for primes stops at about 5.65.
3. **Therefore a proof of (7) must bring in an input that fails at square order, and it must act at leading order.** The only handle of this kind identified in the archive is the mixed character sum over subgroups of small order, `d≤√T≈(p/2)^{1/6}`. Both the audit and the research of R288 record that there is no known bound in this range.
4. **No step after R257 has been tested against a square-order control.** The only control in these rounds is the Walsh reflection model, and the Walsh model does not have the complete-character-sum property in the first place, so its discriminating power is weak.
5. By the rule for Test A in the route review, the result is negative: the current route has no identified mechanism that can give a constant-factor gain. The recommendation is to pause further payment-type dispatches on (7) and first run Test A2 below.

## Three classes of input

- **Class one, general reflection.** Uses only that `K` is real symmetric, `K²=P`, contraction, flatness of the entries, nonnegativity and the orbit dynamics. Holds both in the Walsh model and at square order.
- **Class two, complete character sums over a field.** The modulus of Jacobi sums, the Weil bound, the Hasse bound, Katz-type fixed-degree moments. These hold for any finite field, so they also hold at `q=p²`. The Walsh model does not have them.
- **Class three, specific to prime fields.** Needs `p` to be a prime, or needs incomplete sums over small subgroups or short intervals.

## Ledger

| Input | Rounds where it appears | Class | Notes |
| --- | --- | --- | --- |
| Orbit identities, contraction, velocity and energy bounds, Schur and adjoint algebra | All | One | The rounds themselves use the Walsh model to show that these are not enough to reach the conclusion |
| Entry bound `|K_ij|≤√p/n`, given by two Jacobi sums | R257–R295 | One, two | The R218 review records that at square order equality is attained to 10 digits |
| Hasse bound for the elliptic-curve cubic sum, used for the squared-column convolution | R257 | Two | A complete sum over a single translate |
| Weil bound with fixed roots, two-translate complete sums | R258, R281, R282, R290, R291 | Two | The R282 audit states explicitly that the pointwise two-translate bound does not give joint signed cancellation |
| Katz fixed-degree four-center estimate, and the bound `‖Kf‖₄≪n^{-1/4}(‖f‖+p^{-1/8}‖f‖₁)` obtained from it | R258, R275–R283, R288 | Two | A complete character average; the drafts call it the "prime fourth moment" |
| Count of Legendre-positive runs, of length up to `⌊(9/20)log₂p⌋`, by the Weil bound plus Möbius inversion | R286, R287 | Two | The proof only requires `L` to be smaller than the characteristic; my judgment is that it holds equally at `q=p²` |
| Quotient modes and class means, `d|n` | R287–R294 | Two | Exact algebra on the cyclic group of order `n`, present for any `𝔽_q` |
| The Legendre symbol `χ_p(1−ζ)` on `μ_d`, the invariants `Γ_d`, `M⁻` | R288–R290 | The definition is class two; the estimate needed is class three | Needs a one-sided saving in the mixed character sum at `d≍p^{1/6}`. R288 audit: none of Gong, Chang–Shparlinski, Hanson–Petridis gives an estimate in this range |
| Divisor gap: when `n` has no divisor in `(√T/(d(n)G⁴),√T]` the residual bank is empty; Ford's density estimate | R295 | Three (about the divisors of shifted primes) | Already used. Gives only ambient density one; qualification can concentrate on the exceptional primes |
| Hanson–Petridis | R288 | Three | Cited only to state that it is at the `√p` scale and does not apply |
| Burgess | None | — | Does not appear in R257–R295 |

**Coverage of the controls.** The Walsh model appears in the reports of R257–R273 and R286–R288. Square order is mentioned only in R257, R258 and R261, and all three places are statements that the Walsh construction used is neither the prime Paley operator nor a square-order finite-field Paley localization, and that no square-order counterexample is used. I did not find any step that was checked against a square-order field as a control. The R287 audit says that the Walsh group and planted kernel "do not provide the faithful cyclic Legendre-positive ordering"; this is true of Walsh and not true of square-order fields.

## Stored data: both controls are in the critical class

The numbers below come from the three tables saved in R218, with `E_b` taken to be the square of `y0_l2`. There is no new computation. The two sides at square order share the same zero-floor orbit (the reverse side is its negative), so the energy is the same and the difference is only in the tail.

| Family | Size | `T` | `E_b` | `E_b/√T` | Tail at η=0.005 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Primes | 10009 | 18 | 5.462 | 1.287 | 0.0002 |
| Primes | 1000033 | 80 | 5.645 | 0.631 | 0.0000 |
| Primes | 10000121 | 171 | 5.655 | 0.432 | 0.0000 |
| Reverse side at square order | 97² | 17 | 12.465 | 3.023 | 0.0915 |
| Reverse side at square order | 1009² | 80 | 22.118 | 2.473 | 0.1103 |
| Reverse side at square order | 3167² | 172 | 30.457 | 2.322 | 0.1137 |
| Walsh | n=2¹⁹ | 81 | 20.923 | 2.325 | 0.1112 |
| Walsh | n=2²⁹ | 813 | 58.840 | 2.064 | 0.1170 |
| Walsh | n=2³⁷ | 5161 | 142.969 | 1.990 | 0.1179 |

A linear fit over the 17 square orders with `q≥9000` gives `E_b≈4.36+2.00√T`. For Walsh, `E_b/√T` is 1.990 at `T=5161`. On the positive side at square order the energy is the same and the tail is zero.

Sources: [square-order table](../../research/paley-218-tail-scaling-squares.csv) · [prime table](../../research/paley-218-tail-scaling-primes.csv) · [Walsh table](../../research/paley-218-tail-scaling-walsh.csv) · [R218 scaling report](../../research/native-claude-delayed-window-tail-scaling-218.md)

These are finite floating-point data. They show three things:

- The critical energy `E_b≍√T`, together with a hinge of size `N_T`, occurs on a genuine Paley-type field multiplier. By the D2 equivalence, the tail plateau corresponds to `H≍N_T`.
- Neither control enters the growing-energy branch. The general `O(T)` bound is far from the actual value for any known family.
- At the `√T` scale, primes and square order differ in order of magnitude: 5.65 against `2√T`.

## The inference and its conditions

If the class-two inputs hold at square order, and the reductions of R257–R287 hold as they stand on the reverse side at square order, then the statement corresponding to (7) is necessarily false on the reverse side at square order. Hence:

- It is impossible to prove (7) using only inputs of classes one and two.
- The payments of R288–R295 all belong to classes one and two, so they hold equally at square order and will not narrow the difference between primes and square order.
- On the class of divisor-gap primes the bank is empty, and the inputs left in the archive are all of classes one and two. Unless the failure at square order is carried entirely by the bank, (7) on this class also needs a new class-three input.

This inference depends on three points, none of which I have verified:

1. That the class-two inputs hold at `q=p²` is my judgment, on the ground that they are all complete sums. At square order the Katz four-center estimate has about `√q` exceptional lifts corresponding to pure Gauss sums, whose contribution is of the same order as the error term; this deserves a separate check.
2. Whether the inherited premises of the qualifying class (empty positive cold visits, the activity and the first-rectangle premises) hold on the reverse side at square order has not been checked.
3. Keyword location may miss inputs that were not written using these words.

## The relation between square order and the bank

At `q=p²`, for `d|(p−1)` one has `μ_d⊂𝔽_p`, and the elements of `𝔽_p` are all squares in `𝔽_{p²}`, so `χ_q(1−ζ)=+1` for every `ζ≠1`. These quotient modes all have the same sign, and on the reverse side they are all negative. R288 interprets `s_d≡−1` as saying that `μ_d` is a coclique of the Paley graph, and points out that for fixed `d` it occurs for a positive density of primes. This is my observation: the "bad bank" of R287–R290 is exactly the projection of the subfield structure onto small orders. Whether it carries the main part of the failure at square order has to be answered by computation.

## Recommended next step: Test A2

The row-level part of Test A2 was completed on 2026-12-04; see the [square-order control](round-296-square-order-control.md). The result corresponds to the third case below: the excess is not in the bank.

Run the R287 worked-example pipeline (the existing `p=181` archive) on the reverse side at square order, for example `31²`, `59²`, `97²`, and check the accepted inequalities of R257–R295 one by one.

- **If some accepted inequality fails at square order**: it is the genuine prime input. It should be taken out on its own, to see whether it can be strengthened to leading order.
- **If all of them hold, and the excess is concentrated in the bank term `S_Λ`**: the prime input needed is then located as the subgroup mixed character sum with `d≤√T`. This is a number-theoretic problem that can be stated directly, but at present there is no result in the literature.
- **If all of them hold, and the excess is still there when the bank is empty**: on the class of divisor-gap primes, (7) cannot be proved from the existing inputs. The (7) route should be marked as shelved.

In addition, there is one correction to Test B of the route review: the energies of both controls are near `2√T`, so "`E_b=O(√T)` holds for any field" may be a statement that can be proved using only class-two inputs. It would directly close the growing-energy branch, and it is not obstructed by square order.
