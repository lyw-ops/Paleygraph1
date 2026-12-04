# Paley graph 1-localization

An open, AI-assisted search for a proof of [Randomstrasse101 Conjecture 26](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/). **The conjecture is open.**

**[Read the research site](https://lyw-ops.github.io/Paleygraph1/)** for the problem, the approaches tried, and the estimate still missing. This repository holds the arguments, countermodels, scripts and saved evidence behind it.

## The problem

Let $p\equiv1\pmod4$ be prime. Let $H_p$ be the graph induced by the nonzero squares in the Paley graph on $\mathbb F_p$, and write $n=(p-1)/2$. The two ordinary Lovász theta values are

$$
\vartheta_+=\vartheta(\overline{H_p}),\qquad \vartheta_-=\vartheta(H_p).
$$

**Conjecture.** $\vartheta_+/\sqrt n\to1$ through these primes.

Vertex transitivity gives $\vartheta_+\vartheta_-=n$, so the conjecture needs an upper bound $(1+o(1))\sqrt n$ on **both** values. Magsino, Mixon and Parshall reduced theta for this graph to a linear program and observed the proposed scale numerically. [Prior LP work](https://arxiv.org/abs/1907.05971) · [Fourier formulation](research/fourier.md)

## Where things stand

R295 is the latest round with a scoped agent acceptance. It narrows the signed comparison on the critical-energy branch. R296 is a draft that sharpens one receiver-mass estimate. [Research ledger](research/ledger.md) · [R295 checkpoint](coordination/checkpoints/round-295.md) · [R296 draft](research/gpt-physical-sender-squared-receiver-mass-296.md)

Reviews recorded here are made by independent AI agents within a stated scope. They are not human refereeing.

| Kind | Result | Record |
| --- | --- | --- |
| Reduction | With $T=\lceil n^{1/3}\rceil$, the negative spectrum of the delayed positive-floor window is expressed through the zero-floor iterate at time $4T$, a nonnegative credit and a controlled error. So $\lVert z^0_{4T}\rVert_2^2=o(n^{1/6})$ suffices for the tail. | [R218](research/round-218-acceptance.json) · [R219](research/round-219-acceptance.json) · [Credited equivalence](research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate) |
| Sufficient criterion | $\lVert z^0_{4T}\rVert_2^2\le4\mathcal E_p(8T)$ for the zero-floor orbit started at zero, where $\mathcal E_p$ is a static minimum over pairs of spectra, defined below. So $\mathcal E_p(8T)=o(n^{1/6})$ would give the tail. | [R220 bound and audit](research/gpt-isolated-audit-220.md#b-proof-report) · [R220 checkpoint](coordination/checkpoints/round-220.md) |
| Pointwise result | $\vartheta_+$ is strictly below the Hoffman bound at every eligible prime $p\ge13$, with equality at $p=5$. An improvement in the leading constant is open. | [R200](research/round-200-acceptance.json) |
| Finite evidence | A floating-point census covers all 1,372 eligible primes through 25,000. Outward interval certificates show strict loss in $\vartheta_-$ at cap 8 for $p=997$ and $p=22{,}769$. | [Census and methods](research/gpt-optimal-pair-spread-census-220.md) · [Cap-loss certificates](coordination/roadmaps/optimal-pair-uncapping-signed-defect.md#certified-fixed-cap-losses) |

The static minimum is taken over nonnegative spectra $u,v$ in the two opposite Fourier cones, each of total mass $\sqrt n$. The subscript $0$ is the zero frequency and the norm is the counting norm.

$$
\mathcal E_p(\lambda)=\min_{u,v}
\bigl[\lVert u-v\rVert_2^2+\lambda(1-\sqrt{u_0v_0})\bigr].
$$

## What is still missing

1. **The prime-uniform negative tail.** Set $a=\lfloor\sqrt T\rfloor$ and $b=4T$. For the orbit started at zero with floor $1/T$, average the positive activation over $a\le t<b$. Project it onto the sum of the constant and plus Fourier subspaces, then multiply by $\sqrt n$ to obtain $R_+$. The needed estimate, through all primes $p\equiv1\pmod4$ and with $(x)_+=\max(x,0)$, is

   $$
   \sum_i(-R_+(i)-\eta)_+^2=o(\sqrt n)
   \qquad\text{for every fixed }\eta>0.
   $$

   The site follows the current attempt at this estimate. [The first gate](https://lyw-ops.github.io/Paleygraph1/first-gate/) · [Window normalization](research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate) · [Equivalent signed-defect test, R221](research/codex-static-signed-defect-221.md)

2. **A Jacobi pairing estimate.** Let $\rho_b$ be the mean of the positive root activation in the zero-floor orbit over $0\le t<b$. The tail implies $\limsup_p(\vartheta_-/\sqrt n)\rho_b\le1$. The Jacobi estimate is intended to give $\liminf_p\rho_b\ge1$, which would establish the upper bound for $\vartheta_-$. [Ordered estimates](coordination/checkpoints/round-219.md) · [Implications for theta](research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

3. **The upper bound for $\vartheta_+$.** It still needs an argument.

## Reproduce the computations

Use Python 3.12 and run the commands from the repository root. [Pinned dependencies](requirements.txt)

```sh
git clone https://github.com/lyw-ops/Paleygraph1.git
cd Paleygraph1
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

**Small theta certificates.** Prints both theta values with rational lower and upper bounds. At $p=5$ the bounds coincide at $\vartheta_+=1$ and $\vartheta_-=2$.

```sh
.venv/bin/python -B python/theta.py --certify 5 13 41
```

**Fixed-cap interval replay.** Verifies the saved integer rows with Arb interval arithmetic. For cap 8, the printed `theta_minus_loss` lower endpoints at $997$ and $22{,}769$ are `0.0010962763816` and `0.0284556609135`. [Witnesses](research/paley-uncapping-cap-loss-witnesses.json)

```sh
PYTHONPATH=python:. .venv/bin/python -B research/paley-uncapping-cap-loss.py \
  --verify research/paley-uncapping-cap-loss-witnesses.json
```

**One row of the floating-point census.** The fourth output column at $p=1213$ is the computed minimum squared distance, about `6.02841823`. [Full census replay](research/gpt-optimal-pair-spread-census-220.md#replay-and-integrity) · [Saved table](research/paley-220-pair-spread-census-rows.csv)

```sh
PYTHONPATH=python:. OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  .venv/bin/python -B research/paley-220-pair-spread-census-lp.py --test 1213
```

**Verify the archived sources.** Compares the latest acceptance's recorded file hashes and its previous-record pointer with the checkout. [Replay guide](docs/REPLAY.md)

```sh
.venv/bin/python -B scripts/research_index.py --verify-latest
```

## Browse the archive

| To find | Read |
| --- | --- |
| Accepted rounds, scopes and evidence | [Research index](research/README.md) |
| Approaches tried, including obstructions | [Route map](coordination/roadmaps/README.md) · [Research ledger](research/ledger.md) · [Early milestones](docs/RESEARCH.md) |
| Computation scripts and saved outputs | [Python catalogue](docs/PYTHON.md) · [Replay guide](docs/REPLAY.md) · [Data tables](data/) |
| Python sources | [`python/`](python/) (shared) · [`research/rounds/`](research/rounds/) (by round) |
| Assessments, checkpoints and workflow | [Coordination records](coordination/) · [Round review guide](docs/ROUND_REVIEW.md) · [Workflow](docs/WORKFLOW.md) |
| Site source | [`site/`](site/) |
