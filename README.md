# Paley graph 1-localization

[Paley research site](https://lyw-ops.github.io/Paleygraph1/) · [MyST source](site/)

Let $p\equiv1\pmod4$ be prime and let $H_p$ be the graph induced by the nonzero squares in the Paley graph on $\mathbb F_p$. Write $n=(p-1)/2$, $\vartheta_+=\vartheta(\overline{H_p})$ and $\vartheta_-=\vartheta(H_p)$ for the two ordinary Lovász theta values. The conjecture is $\vartheta_+/\sqrt n\to1$ through these primes. **It remains open.** [Randomstrasse 101, Conjecture 26](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/)

Magsino, Mixon and Parshall reduced theta for this circulant localization to a linear program and observed the proposed scale numerically. This repository records an AI-assisted search for a uniform proof, along with the arguments, countermodels, computation scripts and saved evidence. Vertex transitivity gives the standard product identity $\vartheta_+\vartheta_-=n$, so the conjecture requires upper bounds $(1+o(1))\sqrt n$ on **both** values. [Prior LP work](https://arxiv.org/abs/1907.05971) · [Fourier formulation](research/fourier.md)

## What we have established

Rounds 218–220 give the endpoint reduction used below. R295 is the latest scoped agent acceptance and narrows the signed comparison on the critical-energy branch. The R296 draft sharpens one receiver-mass estimate. The full negative tail and the ordinary theta limit remain open. [Current research ledger](research/ledger.md) · [R295 checkpoint](coordination/checkpoints/round-295.md) · [R296 draft](research/gpt-physical-sender-squared-receiver-mass-296.md)

- **Window to terminal state.** With $T=\lceil n^{1/3}\rceil$, R218–R219 express the negative spectrum of the delayed positive-floor window using the zero-floor iterate at time $4T$, a nonnegative credit and a controlled error. Keeping the credit gives an equivalent terminal tail. In particular, $\|z^0_{4T}\|_2^2=o(n^{1/6})$ suffices for the tail. The zero-floor fixed points correspond to pairs of theta optimizers. [R218 acceptance](research/round-218-acceptance.json) · [R219 acceptance](research/round-219-acceptance.json) · [Credited equivalence](research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)
- **A static bound with near-optimal pairs.** R220 proves the following inequality for the zero-floor orbit started at zero. The minimum is over nonnegative spectra $u,v$ in the two opposite Fourier cones, each of total mass $\sqrt n$. The subscript $0$ denotes the zero frequency and the norm is the counting norm. [R220 static bound and audit](research/gpt-isolated-audit-220.md#b-proof-report)

  $$
  \|z^0_{4T}\|_2^2\le 4\mathcal E_p(8T),\qquad
  \mathcal E_p(\lambda)=\min_{u,v}
  \bigl[\|u-v\|_2^2+\lambda(1-\sqrt{u_0v_0})\bigr].
  $$

  Thus pairs with squared distance $o(n^{1/6})$ and root product deficit $1-u_0v_0=o(n^{-1/6})$ suffice. An abstract Walsh reflection has $\mathcal E(8T)$ of order $T$, so the general reflection identities alone cannot give the needed rate. [R220 checkpoint](coordination/checkpoints/round-220.md)
- **Pointwise spectral result.** R200 shows that $\vartheta_+$ is strictly below the Hoffman bound at every eligible prime $p\ge13$, with equality at $p=5$. A uniform improvement in the leading constant remains open. [R200 acceptance](research/round-200-acceptance.json)
- **Finite evidence.** The R220 floating-point census covers all 1,372 eligible primes through 25,000. The largest computed minimum squared distance of an optimal pair is about $6.02841823$ at $p=1213$. Separately, outward interval certificates from saved integer witnesses show strict loss in $\vartheta_-$ at cap 8 for $p=997$ and $p=22{,}769$. The cap applies to unnormalized off-root Fourier coefficients. [Census and methods](research/gpt-optimal-pair-spread-census-220.md) · [Cap-loss certificates](coordination/roadmaps/optimal-pair-uncapping-signed-defect.md#certified-fixed-cap-losses)

## What remains

### 1. Prove the prime-uniform negative tail

Set $a=\lfloor\sqrt T\rfloor$ and $b=4T$. For the orbit started at zero with floor $1/T$, average the positive activation over $a\le t<b$. Project it onto the sum of the constant and plus Fourier subspaces, then multiply by $\sqrt n$ to obtain $R_+$. The needed estimate through all primes $p\equiv1\pmod4$ is

$$
\sum_i(-R_+(i)-\eta)_+^2=o(\sqrt n)
\qquad\text{for every fixed }\eta>0,
$$

where $(x)_+=\max(x,0)$. [Window normalization and equivalent credited tail](research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

The static criterion $\mathcal E_p(8T)=o(n^{1/6})$ would give this bound. R221 shows that the static criterion is equivalent to a divergence test on **both** signs. For each sign $\sigma$ and each fixed $d>0$, take real even signed rows $v$ in the sum of the constant and opposite Fourier subspaces, with root $1$ and scaled mean $\sqrt n\,\operatorname{mean}(v)=\vartheta_\sigma/\sqrt n-d/\sqrt T$. The minimum of $\sqrt n$ times the squared norm of the off-root negative part must diverge. [R221 derivation](research/codex-static-signed-defect-221.md)

A bounded-defect prime subsequence would force a signed interaction of order at least $n^{-1/6}$ between weights from the actual minimizing row and its opposite-sector contact. The missing step is to exclude such a subsequence, for example by bounding that interaction by $o(n^{-1/6})$ using the sector and translated-overlap constraints. A separate sufficient route uses a common cap $1\le c_p=o(n^{1/6})$ with relative capped product loss $1-\vartheta_+(c_p)\vartheta_-(c_p)/n=o(n^{-1/6})$. [Contact continuation](research/codex-static-contact-interaction-221.md) · [Cap comparison](coordination/checkpoints/round-220.md#what-resists)

### 2. Control the root mean by nonzero-frequency Jacobi pairing

Let $\rho_b$ be the mean of the positive root activation in the zero-floor orbit over $0\le t<b$. The tail implies $\limsup_p(\vartheta_-/\sqrt n)\rho_b\le1$. The next Jacobi estimate is intended to give $\liminf_p\rho_b\ge1$, which would establish the upper bound for $\vartheta_-$. The upper bound for $\vartheta_+$ still needs an argument. The stronger static criterion would give $(\vartheta_-/\sqrt n)\rho_b\to1$, so proving $\rho_b\to1$ would then establish both bounds. [Ordered estimates](coordination/checkpoints/round-219.md) · [Implications for theta](research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

## Reproduce the computations

Clone the repository and run the commands from its root with Python 3.12. [Pinned dependencies](requirements.txt)

```sh
git clone https://github.com/lyw-ops/Paleygraph1.git
cd Paleygraph1
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

**Small theta certificates.** The command prints both theta values and rational lower and upper bounds. At $p=5$, the bounds coincide at $\vartheta_+=1$ and $\vartheta_-=2$.

```sh
.venv/bin/python -B python/theta.py --certify 5 13 41
```

**Fixed-cap interval replay.** This verifies the saved integer rows with Arb interval arithmetic. For cap 8, the printed `theta_minus_loss` lower endpoints at $997$ and $22{,}769$ are respectively `0.0010962763816` and `0.0284556609135`. [Witnesses](research/paley-uncapping-cap-loss-witnesses.json) · [Certificate derivation](coordination/roadmaps/optimal-pair-uncapping-signed-defect.md#certified-fixed-cap-losses)

```sh
PYTHONPATH=python:. .venv/bin/python -B research/paley-uncapping-cap-loss.py \
  --verify research/paley-uncapping-cap-loss-witnesses.json
```

**One row of the R220 floating-point census.** The fourth output column at $p=1213$ is the computed minimum squared distance, about `6.02841823`. The census report gives the full run commands and links to the saved results. [Census replay](research/gpt-optimal-pair-spread-census-220.md#replay-and-integrity) · [Saved table](research/paley-220-pair-spread-census-rows.csv)

```sh
PYTHONPATH=python:. OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  .venv/bin/python -B research/paley-220-pair-spread-census-lp.py --test 1213
```

**Verify the archived sources.** This compares the latest acceptance's recorded file hashes and its previous-record pointer with the checkout. Use the acceptance record and replay guide to select the computations behind each claim. [Acceptance index](research/README.md) · [Replay guide](docs/REPLAY.md)

```sh
.venv/bin/python -B scripts/research_index.py --verify-latest
```

## Browse the archive

| To find | Read |
| --- | --- |
| Accepted rounds, scopes and evidence | [Research index](research/README.md) |
| Current and earlier approaches, including obstructions | [Route map](coordination/roadmaps/README.md) · [Research ledger](research/ledger.md) · [Early milestones](docs/RESEARCH.md) |
| Computation scripts and archived outputs | [Python catalogue](docs/PYTHON.md) · [Replay guide](docs/REPLAY.md) · [Data tables](data/) |
| Shared mathematical Python sources | [`python/`](python/) |
| Research Python sources by round | [`research/rounds/`](research/rounds/) |
| Assessments, checkpoints and research workflow | [Coordination records](coordination/) · [Round review guide](docs/ROUND_REVIEW.md) · [Workflow](docs/WORKFLOW.md) |
