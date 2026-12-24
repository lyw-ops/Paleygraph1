# Paley graph 1-localization

**[Randomstrasse101 Conjecture 26](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/) is open.** [Hanson and Petridis](https://arxiv.org/abs/1905.09134) showed that a clique in a Paley graph of prime order $p$ has at most $\sqrt{p/2}+1$ vertices. Can the ordinary Lovász theta number recover the same leading constant from the neighbors of a single vertex?

[Research site](https://lyw-ops.github.io/Paleygraph1/) · [Open estimates](https://lyw-ops.github.io/Paleygraph1/obstacles/) · [Results by topic](https://lyw-ops.github.io/Paleygraph1/highlights/) · [Chronology](https://lyw-ops.github.io/Paleygraph1/progress/) · [Run the examples](#reproduce-the-computations) · [How to cite](#how-to-cite)

## The problem

<img align="right" width="156" src="site/assets/paley-13.svg#gh-light-mode-only" alt="The six neighbors of zero in Paley(13) form a cycle. Dotted lines join them to zero.">

Let $p\equiv1\pmod4$ be prime. In the Paley graph $G_p$, two distinct residues are adjacent when their difference is a square modulo $p$. The graph $H_p$ induced by the neighbors of zero is the **1-localization**. Its vertices are the $n=(p-1)/2$ nonzero squares.

For $p=13$, the [six neighbors](https://lyw-ops.github.io/Paleygraph1/problem-26/#start-with-six-vertices) form the cycle $1,4,3,12,9,10,1$. Its theta number is $3$ and its complement has theta number $2$. The two values bracket $\sqrt{6}$.

**Conjecture 26** asks whether the following limit holds as $p$ grows through these primes.

$$
\frac{\vartheta(\overline{H_p})}{\sqrt{(p-1)/2}}\longrightarrow 1.
$$

Translating a clique to contain zero gives $\omega(G_p)\le 1+\vartheta(\overline{H_p})$. [Magsino, Mixon and Parshall](https://arxiv.org/abs/1907.05971) reduced the local theta problem to a linear program. We use [two Fourier programs](research/fourier.md), one for $\vartheta_+=\vartheta(\overline{H_p})$ and one for $\vartheta_-=\vartheta(H_p)$. Vertex transitivity gives $\vartheta_+\vartheta_-=n$, so a lower bound on either side gives an upper bound on the other.

## Where things stand

[Round 200](research/round-200-acceptance.json) gives a strict improvement over the optimized Hoffman bound for every eligible prime $p\ge13$. The relative gap could shrink with $p$. Our intermediate goal **(G)** is a fixed improvement, $\limsup_p\vartheta_+(p)/\sqrt p<1$. The conjecture asks for the precise limit $1/\sqrt{2}$ in this normalization.

The [open estimates](https://lyw-ops.github.io/Paleygraph1/obstacles/) separate the two sharp bounds from the high-energy and diffuse cases for (G). The [methods index](https://lyw-ops.github.io/Paleygraph1/routes/) explains what each approach would give. The [computations and data](https://lyw-ops.github.io/Paleygraph1/evidence/) distinguish certified examples from floating-point tests.

### Selected results through R433 · 24 December 2026

- [R429, reflected ratios](https://lyw-ops.github.io/Paleygraph1/reflections/). Under the stated Lewko and Xi assumptions, any feasible plus row sequence with sum asymptotic to $\sqrt p$ must have $\sum f^4=o(\sqrt p)$. This leaves both energy cases open.
- [R433, local positivity](https://lyw-ops.github.io/Paleygraph1/local-tests/). For any $k=o(\sqrt p)$, a relaxed example passes all $k$-site tests on the nonsquare Schur complement while retaining a negative Fourier coefficient. The example is infeasible for ordinary theta.
- [Working papers](https://lyw-ops.github.io/Paleygraph1/highlights/#highlights-groups) include Hoffman strictness, robust cliques, Fourier certificates and conditional sparse spectral gaps.

### How the Fourier approach could give (G)

A [feasible solution for the minus program](https://lyw-ops.github.io/Paleygraph1/repair/#repair-gain) with value at least $(1+\eta)n/(\sqrt p-1)$ would give $\vartheta_+\le(\sqrt p-1)/(1+\eta)$. We need some fixed $\eta>0$ that works for every sufficiently large eligible prime.

In the earlier [witness repair approach](https://lyw-ops.github.io/Paleygraph1/repair/#repair-step), the candidate starts with a positive margin over $n/(\sqrt p-1)$, but some Fourier entries are negative. We set them to zero, then project back to restore the support constraint. Projection can make entries negative again. How much margin survives all the corrections?

| Evidence | What it tells us |
| --- | --- |
| [Finite checks](https://lyw-ops.github.io/Paleygraph1/repair/#repair-panel) | At $p=6089$ the margin starts at $0.891488$ and ends at $0.450446$, rounded. It stays positive at all five tested primes. Over five fields of square order it ends within $4.1\times10^{-11}$ of zero. These examples give no uniform bound. |
| [Sufficient condition](https://lyw-ops.github.io/Paleygraph1/repair/#repair-tail) | Write $D_j$ for the margin after $j$ corrections. The tail estimate shows that $D_d>0.002$ at $d=\lceil5\sqrt p\rceil$ for every sufficiently large eligible prime would imply (G). |
| [Missing estimate](https://lyw-ops.github.io/Paleygraph1/repair/#repair-residual) | Under the stated assumptions on the starting row and character sums, any sequence of growing primes with $D_d\le0.002$ forces the residual cost to have limit inferior above $0.029318$. A limit superior at most $0.0293$ would rule this out. That upper bound is open. |

### A counting question from R381 · 14 December 2026

The analysis of late corrections raises a question about two multiplicative cosets. Take a subgroup $B$ of the nonzero squares with odd order $b$, where $16b\mid p-1$, $3\nmid b$ and $0.289\le b/\sqrt p\le0.299$. Let $zB$ have order eight in the quotient of the squares by $B$.

Write $A_0$ and $A_z$ for the counts of $x$ in $B$ and $zB$, respectively, for which $1-x$ is a nonsquare. Does $A_0+A_z\ge13$ hold in every remaining case for sufficiently large $p$? So far we have this bound only under extra arithmetic assumptions. A proof for all remaining cases would still leave us to bound the combined cost of the corrections.

### Scope of the public record

The [public research index](research/README.md) contains round records through R349. The [R350–R370 supplement](site/assets/repair-record.json) collects the hypotheses, evidence and corrections behind the [site summary](https://lyw-ops.github.io/Paleygraph1/progress/#earlier-fourier-witness-estimates). The [site chronology](https://lyw-ops.github.io/Paleygraph1/progress/) contains selected summaries through R433. The underlying round files after R349 remain outside this public archive. AI agents reviewed the arguments within the scopes recorded for each round. Human review is pending.

## Reproduce the computations

Use Python 3.12 and run the commands from the repository root. [Pinned dependencies](requirements.txt)

```sh
git clone https://github.com/lyw-ops/Paleygraph1.git
cd Paleygraph1
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

**Small theta certificates**

The output gives rational bounds for both values. At $p=13$ the columns `theta_complement` and `theta_local` approximate $2$ and $3$. At $p=5$ the bounds coincide at $1$ and $2$.

```sh
.venv/bin/python -B python/theta.py --certify 5 13 41
```

<details>
<summary>Check interval certificates, the floating-point census and archived hashes</summary>

**Fixed-cap interval replay**

This command verifies the [saved integer rows](research/paley-uncapping-cap-loss-witnesses.json) with Arb interval arithmetic. For cap 8, the `theta_minus_loss` lower endpoints at $997$ and $22{,}769$ are `0.0010962763816` and `0.0284556609135`.

```sh
PYTHONPATH=python:. .venv/bin/python -B research/paley-uncapping-cap-loss.py \
  --verify research/paley-uncapping-cap-loss-witnesses.json
```

**Floating-point census**

The [saved table](research/paley-220-pair-spread-census-rows.csv) covers all 1,372 eligible primes through 25,000. In this example the fourth column at $p=1213$ is the computed minimum squared distance, about `6.02841823`. [Full census replay](research/gpt-optimal-pair-spread-census-220.md#replay-and-integrity)

```sh
PYTHONPATH=python:. OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  .venv/bin/python -B research/paley-220-pair-spread-census-lp.py --test 1213
```

**Verify the R349 snapshot**

The [R349 record](research/round-349-acceptance.json) includes a hash of `coordination/user-hold.json`, which changed in the next round. Run the check on the recorded revision in a temporary directory. This verifies 28 hashes and the index, without changing your checkout.

```sh
(
  set -e
  snapshot=$(mktemp -d)
  trap 'rm -r "$snapshot"' EXIT
  git archive 1bd5221a801eb755210a282e7e760bf0ccd97f06 | tar -x -C "$snapshot"
  .venv/bin/python -B "$snapshot/scripts/research_index.py" --verify-latest --check
)
```

</details>

## How to cite

Yuwei Lyu (2026). *Paley graph 1-localization*. AI-assisted research record.

For a specific result, include the round number and link to the version you used. See the [R410 example](https://lyw-ops.github.io/Paleygraph1/about/#how-to-cite) for a bound with restricted hypotheses. Human review is pending.

[BibTeX](CITATION.bib) · [Citation metadata](CITATION.cff)

```bibtex
@misc{lyu2026paley,
  author = {Lyu, Yuwei},
  title = {{Paley} graph 1-localization},
  year = {2026},
  note = {AI-assisted research record},
  url = {https://lyw-ops.github.io/Paleygraph1/}
}
```

## Browse the archive

| Topic | Starting points |
| --- | --- |
| Other results | [Near-cliques and spectral gaps](https://lyw-ops.github.io/Paleygraph1/near-cliques/) · [Jacobi sums and Fourier rank](https://lyw-ops.github.io/Paleygraph1/side-results/) |
| Earlier approaches | [Methods by goal](https://lyw-ops.github.io/Paleygraph1/routes/) · [Delayed window](https://lyw-ops.github.io/Paleygraph1/first-gate/) · [Research ledger](research/ledger.md) · [Early milestones](docs/RESEARCH.md) |
| Computations | [Python catalogue](docs/PYTHON.md) · [Replay guide](docs/REPLAY.md) · [Shared code](python/) · [Round scripts](research/rounds/) · [Data](data/) |
| Research process | [Coordination records](coordination/) · [Round review guide](docs/ROUND_REVIEW.md) · [Workflow](docs/WORKFLOW.md) · [Site source](site/) |
