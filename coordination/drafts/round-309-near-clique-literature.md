# Near-coherent subgroups: state of the literature and a prime scan

A Claude Fable 5.2 session completed this on 2026-12-05 at the user's request. This is an agent assessment, not an acceptance or coordinator record. The literature part is one limited search, not a survey; the entries marked "from a summary, not checked verbatim" were not checked word for word against the original text.

## The statement to look for

Let `p≡1 (mod 4)` be a prime, `n=(p−1)/2`, `U` a multiplicative subgroup of `F_p^×` of order `d`, and `χ` the quadratic character. Call `u∈U∖{1}` a defect if `χ(1−u)` is opposite to the majority sign.

**Proposition N.** For sufficiently large `p`, every subgroup whose order satisfies `√n<d≤√(2n)` has at least `ω(p^{1/6})` defects.

It comes from the [localization experiment](round-309-localization-experiment.md): the subgroup comb runs away only when `d>√n` and the number of defects is below about `d/T` (`T≈n^{1/3}`). `d/T≈p^{1/6}`. This threshold comes from the heuristic model with random defects and is not proved.

Proposition N is much weaker than a power saving. It is equivalent to `|Σ_{u∈U}χ(1−u)|≤d−ω(p^{1/6})`, whereas `d≈p^{1/2}`.

## Conclusions

1. **Proposition N is not in the literature, and neither is a stronger form of it.** I found no clique bound that allows exceptions, and no nontrivial bound for single character sums over shifted subgroups of order below `√p`.
2. **The known results give only "at least one defect".** Hanson–Petridis and its strengthenings all require the full containment `A−A⊆G∪{0}`. Used as black boxes, they do not give more than a constant number of defects.
3. **This position is right next to a recognized barrier.** Chang–Shparlinski wrote in 2014 that single sums of this kind "have been resisting all attempts to improve the classical bound"; the Paley graph conjecture is still open when the set sizes are below `p^{1/2}`.
4. **Numerically, primes are far from a counterexample, and increasingly far.** In the scan of all primes below ten million, the number of defects of the subgroups in the window is at least 33 times the danger level `d/T` (`p>10⁶`), and this multiple grows with `p`.
5. **This direction has been very active in the last two years.** From 2025 to 2026 there are three papers that treat the additive structure of multiplicative subgroups with Stepanov-type derivative methods. Proposition N can be put to these authors as a standalone question that does not depend on this project.

## Known results

| Result | Statement | For Proposition N |
| --- | --- | --- |
| Hanson–Petridis 2021 | if `A+B⊆G∪{0}` then <code>&#124;A&#124;&#124;B&#124;≤&#124;G&#124;+&#124;(−A)∩B&#124;</code>; if `A−A⊆G∪{0}` then <code>&#124;A&#124;(&#124;A&#124;−1)≤&#124;G&#124;</code> | Excludes zero defects with `m<d−1` |
| Kalmynin 2025 (arXiv 2504.10202) | `A−A=μ_d∪{0}` only for `d=2,6`; rigidity of critical pairs, with the exception `p=41,d=20` | Pushes the upper bound down to <code>&#124;A&#124;(&#124;A&#124;−1)≤&#124;G&#124;−1</code> (Kim–Yip–Yoo say it is implicit in the proof) |
| Cochrane–Yip–Yoo 2026 (arXiv 2608.02568, from a summary, not checked verbatim) | if `A−A⊆H∪{0}` then `n(n−1)≤d−2`, and down to `d−4` when `d` is large; `A−A=(H∖{h,−h})∪{0}` only for <code>&#124;H&#124;=4</code> | The "stability improvement" in the paper is still full containment |
| Kim–Yip–Yoo 2025, 2026 | Size bounds for product sets `AB+λ⊆S_d∪{0}`; multiplicative irreducibility of shifted subgroups | Statements about set sizes, no version with exceptions |
| Weil | <code>&#124;Σ_{λ∈G}χ(a+λ)&#124;≤√p</code> | Nontrivial only for `d>√p` |
| Chang–Shparlinski 2014 | Double sums over a subgroup and an interval, `T>p^{1/2−δ}`, `H>p^ε`; double sums over `G×G`, `T≥p^{13/33+ε}` | Does not include single sums |
| Paley graph conjecture | <code>&#124;Σ_{a∈A,b∈B}χ(a+b)&#124;≤p^{−δ}&#124;A&#124;&#124;B&#124;</code> | Known only for <code>&#124;A&#124;>p^{1/2+ε}</code> |

From the introduction of Chang–Shparlinski: the sums `Σ_{λ∈G}χ(a+λ)` "have been resisting all attempts to improve the classical bound".

## Why using Hanson–Petridis as a black box is not enough

Take `U` with only one defect `u=−1` (that is, `χ(2)=−1`, and `χ(1−u)=1` for the rest). A clique inside `U` is a subset that contains no pair `{u,−u}`, of size at most `d/2`. Hanson–Petridis gives `(d/2)(d/2−1)≤n`, which holds for `d<2√n`, so there is no contradiction. The bipartite form is the same: `A,B⊆U` satisfy `A+B⊆S∪{0}` if and only if `A∩B=∅`, hence <code>&#124;A&#124;&#124;B&#124;≤d²/4</code>, which does not exceed `n` inside the window.

In general, the defect set `B` gives a Cayley graph on `U`; with `k` defects the independence number is at least `d/(k+1)`, and from this one can only get `k≥d/√n−1`, which is a constant.

So Proposition N requires going inside the Stepanov argument: when every point has a defect, the auxiliary polynomial does not reach the required multiplicity at any point. This is my inference; I have not seen a corresponding discussion in the literature.

On the other hand, the recursion of the localization experiment shows that a single defect is not enough to stop the runaway: the mode corresponding to `u=−1` accounts for only `1/d` of the comb.

## Prime scan

For all primes with `p<10⁷` and `p≡1 (mod 4)`, and for every divisor of `n` satisfying `√n<d≤2√n`, written `d`, the number of defects was counted in integer arithmetic. In total there are 146039 primes and 445768 subgroups. `λ` is the mean of the signs on `U∖{1}`, and the number of defects is taken to be `min(k,d−1−k)`.

| Range of `p` | Window | Subgroups | Max <code>&#124;λ&#124;</code> | Max <code>&#124;λ&#124;√d</code> | Min defects | Min defects `/(d/T)` |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `<10³` | `√n<d≤√(2n)` | 49 | 1.000 | 2.59 | 0 | 0 |
| `10³–10⁴` | same as above | 352 | 0.576 | 3.74 | 6 | 1.85 |
| `10⁴–10⁵` | same as above | 2758 | 0.468 | 5.01 | 25 | 5.28 |
| `10⁵–10⁶` | same as above | 23077 | 0.340 | 6.04 | 91 | 13.5 |
| `10⁶–10⁷` | same as above | 196556 | 0.190 | 6.50 | 310 | 33.5 |
| `<10³` | `√(2n)<d≤2√n` | 44 | 0.667 | 2.74 | 2 | 0.73 |
| `10³–10⁴` | same as above | 347 | 0.509 | 4.02 | 10 | 2.35 |
| `10⁴–10⁵` | same as above | 2705 | 0.421 | 5.08 | 40 | 6.04 |
| `10⁵–10⁶` | same as above | 23178 | 0.258 | 6.37 | 132 | 13.9 |
| `10⁶–10⁷` | same as above | 196702 | 0.154 | 6.18 | 450 | 34.6 |

- Subgroups with fewer than `d/T` defects occur only for `p≤313`. Zero defects occur only for `p=5` (`d=2`) and `p=13` (`d=3`), and both satisfy `d(d−1)≤n`.
- The maximum of <code>&#124;λ&#124;√d</code> stays between 5 and 6.5, consistent with the order of magnitude of the extreme value for random signs. At this order of magnitude the number of defects is about `d/2−O(√(d log p))`, far above `p^{1/6}`.
- This is finite evidence. It shows that Proposition N holds below ten million and that the margin is growing; it does not show that it holds for all primes.

## Implications for the first gate

- For the only concrete gap found by the localization experiment there is at present no ready-made theorem to fill it, and it is not a direct corollary of Hanson–Petridis. Continuing to have the coordinator rewrite on the existing inputs will not produce this theorem.
- Proposition N is in itself a cleanly stated number-theoretic question with ample numerical support, and it can be posed on its own, apart from this project.
- Proposition N covers only subgroup-type obstructions. Even if it holds, the first gate still requires excluding coherent structures of other shapes and turning "no coherent subgroup" into an upper bound on the energy. Neither of these two steps has been done.
- The threshold `p^{1/6}` in Proposition N depends on the random-defect model. When the defects have structure the threshold may be different; this point should first be tested on genuine fields, and only then should the question be asked outside.

## Not done

- The search was run for only a few rounds, mainly on arXiv. MathSciNet was not consulted, and the citation relations were not followed systematically.
- The last third of arXiv 2608.02568 was not read; some of the statements of it and of 2504.10202 are from a summary, not checked verbatim.
- No attempt was made to prove Proposition N, and no attempt was made to adapt the Stepanov argument.
- The scan goes only up to `10⁷`, and the window is taken only up to `2√n`.

## Replay

~~~sh
.venv/bin/python -B coordination/drafts/round-309-near-clique-subgroup-scan.py --limit 10000000
~~~

About 100 seconds. [Script](round-309-near-clique-subgroup-scan.py) · [Output](round-309-near-clique-subgroup-scan.json) · [Localization experiment](round-309-localization-experiment.md)

Literature: [Hanson–Petridis](https://arxiv.org/abs/1905.09134) · [Kalmynin](https://arxiv.org/abs/2504.10202) · [Cochrane–Yip–Yoo](https://arxiv.org/abs/2608.02568) · [Kim–Yip–Yoo 2025](https://arxiv.org/abs/2309.09124) · [Kim–Yip–Yoo 2026](https://arxiv.org/abs/2602.20919) · [Chang–Shparlinski](https://arxiv.org/abs/1401.6611) · [Shkredov–Volostnov](https://arxiv.org/abs/1606.00358) · [Di Benedetto–Solymosi–White](https://arxiv.org/abs/2001.06994)
