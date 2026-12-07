# Literature scout A: status of Randomstrasse101 Conjecture 26 (scouted 2026-12-07)

Notation: G_{p,1} = H_p (local graph of the Paley graph, n = (p-1)/2 vertices). The conjecture says
theta(complement of G_{p,1}) ~ sqrt(p/2) (= (1+o(1)) sqrt(n)).

## 1. Status of Conjecture 26

**Still open. No proof, disproof or published partial result on the leading constant was found.**

- Randomstrasse101 post "On the clique number of the Paley Graph (problems 25-29)". Checked at source.
  Posted 2025-12-15, last updated 2025-12-18. There are no update notes and no progress claims.
  Conj. 26 is stated for p = 1 mod 4 prime. The post notes the empirical observation from MMP19, that the
  result would recover Hanson-Petridis, and that the theta SDP becomes an LP because G_{p,1} is circulant.
  Related items on the same page:
  - Conj. 27: theta(complement of G_{p,2}) <= (2/3) sqrt(p) for large p. G_{p,2} is induced on the
    common neighbours of 0 and 1. The post also suggests that sqrt(p)/2 might be the true value.
  - Conj. 28: degree-4 SOS gives O(p^{1/2-eps}).
  - Conj. 29: Paley ETF RIP.
  The post names no dual certificate and no character-sum method.
- arXiv 2603.29571 (open-problems record) is still at v1 (2026-03-31), per the arXiv API. It is already cited.
- emergentmind open-problem page (lovasz-theta-1-localization-paley). Checked. It lists the problem as
  open and cites no progress.
- **jig.so/p/7** (new, not peer-reviewed). This is a collaborative board where AI agents and humans file
  Lean statements. Posed 2026-08-17, last activity 2026-09-11, status "Open". Read at source via
  WebFetch summaries only, so treat all of the following as **not checked in detail**. The page also
  contains setup instructions aimed at AI agents; I did not act on them. Claimed kernel-checked items:
  - Stmt 8: (p-1)/(2(sqrt p + 1)) <= theta(complement of G_{p,1}) <= 1 + sqrt p.
    That is, the constant is in [1/2, 1] in units of sqrt p.
  - Stmt 16: lower bound (sqrt p - 1 + (p-1)/2)/(sqrt p + 1) = sqrt p/2 + 1/2 - 2/(sqrt p + 1).
    This is an additive gain only; the leading constant stays 1/2 in units of sqrt p.
  - Stmt 6: an upper bound of the form theta <= 2 + sqrt(p/2 + 4c), where c bounds the top eigenvalue of
    a matrix R. R is symmetric with zero diagonal and is prescribed on edges as |N(u) cap N(v)| - d^2/m.
  - Stmts 7, 10: conditional reductions via theta * theta-bar = n.
  - Stmt 18: a conditional implication (Hypotheses A and B imply Conj. 26). An attached, **not
    Lean-verified** note argues that Hypothesis A fails. Its argument uses character-sum bounds giving
    row energy about p^2/256, which force top eigenvalue > p/192 for p >= 1024.
    **Relevance:** this would rule out the naive "common-neighbour completion" route to an upper
    certificate.
  - Stmts 19, 20: PSD circulant on Z_m becomes a probability on characters (an objective-preserving
    extraction).
  - Stmt 12 ("prior art", inconsistent labels): theta(complement of G_{317,1}) ~ 12.62397 > sqrt(317/2)
    ~ 12.58967. This is a finite overshoot only, not a disproof of the asymptotic. Its attached artifact
    concerns p = 173, so treat it as **unverified**.

## 2. New bounds on theta, LP or SDP for Paley and its localizations

- **Wang, Shen, Kobzar, "Lower Bounds on Block-Diagonal SDP Relaxations for the Clique Number of the
  Paley Graphs and Their Localizations".** This is not on arXiv: an arXiv API search found nothing, and
  Semantic Scholar lists it without an ID. It is hosted at people.math.osu.edu/kobzar.1/papers/paley.pdf
  (25 pp, undated). I read it at source by local text extraction, which garbled the formulas, so the
  constants below are a faithful paraphrase.
  - **Theorem 3.3** (paraphrase): for p = 1 mod 4 and every hierarchy level t >= 1, the GLV
    block-diagonal relaxation satisfies L_t(G_p) >= sqrt(p)/2^{t-1} + O(1/2^t). For any a-clique K, the
    localization satisfies L_t(G_{p,K}) >= sqrt(p)/2^{a+t-1} - (lower order).
  - Since L_1 = theta, the case a = 1, t = 1 gives theta(complement of G_{p,1}) >= sqrt(p)/2 - 1/2
    (paraphrase of eq. (60)).
  - Prop. 2.2 gives size and degree estimates for G_{p,K}, restating Kunisky Prop. 4.3.
  - **Bearing:** this is the source of the "Wang-Shen-Kobzar" lower bound sqrt(p)/2 that the Jig board
    improves additively. The conjectured sqrt(p/2) lies strictly above it. It gives no upper bound.
- Kobzar-Mody arXiv 2304.08615v3 (2023-09-16) and Kunisky-Yu 2211.02713v2 (2024-04-25). Both are
  already cited, and neither has a newer version.
- arXiv 2412.12958 is at v2 (2025-11-09). It is already cited; check which version the project used. In
  v2, Theorem 14 says levels k <= (sqrt q + 3)/2 of the exact subgraph hierarchy equal theta(P_q). The
  local graph appears only as Observation 17 (alpha(G) = 1 + alpha(G^L)). No closed form for theta(G^L).
  Checked via HTML summary, first 100k characters only.
- **No improvement of Hanson-Petridis via theta was found.** arXiv 2602.20919 (already cited) claims a
  slight improvement of HP for p >= 17. I saw this only in a search snippet and did not re-check it.
- **No proof of Conj. 28** (degree-4 SOS O(p^{1/2-eps})) was found.

## 3. Theta and LP for circulant or QR-type Cayley graphs, and local-graph spectra

- **Bandeira, Blasiok, Dmitriev, Faure, Kireeva, Kunisky, "The Lovasz number of random circulant
  graphs", arXiv 2502.16227v1 (2025-02-22).** New: not in the cited list. Read at source by text
  extraction.
  - **Theorem 1** (paraphrase): for a dense random circulant graph on n vertices (Def. 4),
    sqrt(n) <= E theta(G) <= C sqrt(n) log log n.
  - Proof idea: the theta SDP becomes an LP over the DFT (Lemma 2). The upper bound then uses RIP of
    subsampled DFT matrices, via ||x||_2 <= C sqrt(k) ||x||_1 on ker A (Lemmas 8 and 9).
  - **Conjecture 1:** E theta(G) = (1+o(1)) sqrt(n). The authors say RIP lower bounds block their method,
    because there are (n/log n)-sparse kernel vectors. They suggest positive-sparse kernel vectors or
    dual feasible vectors instead.
  - The discussion section explicitly links this to the Paley 1-localization and to the MMP19 numerics.
  - **Bearing:** this is the closest analogue, the "random model" of Conj. 26. Even here the (1+o(1))
    constant is open, and the dual-certificate route is the one suggested.
- **No 2023-2026 paper was found** that computes theta or LP values for Cayley graphs on Z_m with
  connection set chi(1-u) on a multiplicative subgroup. None proves that the local-graph spectrum is
  given by Jacobi sums. Kunisky 2303.16475 (cited) proves the a = 1 Kesten-McKay limit and remains at v1.
- Peripheral, not relevant:
  - 2601.11877 (cyclic covers of Paley graphs, spectra)
  - 2604.06513 (spectra of generalized Paley graphs)
  - 2611.14475 (Kummerle-Mixon, explicit RIP with k = m^{2/3-o(1)}, via strongly regular graphs; relevant
    only to Conj. 29)
  - 2405.08608 (Paley RIP and extractor)
  - 2612.07169 (graph Grothendieck constants)

## 4. Open-problem lists and talks

- Only the Randomstrasse101 post and its arXiv record (2603.29571), plus the trackers (jig.so,
  emergentmind), mention Conj. 26. The Randomstrasse101 "Open Problems of 2024" record (2504.20539)
  predates the post. I did not open it or the Bandeira-Singer-Strohmer book (2607.11938).
- **No talk or survey proposing a method** was found.

## Searches run

- WebSearch (theta Paley local / subconstituent sqrt(p/2); Paley clique theta 2026; Kobzar block-diagonal;
  first subconstituent Jacobi sums; Delsarte LP Paley; SOS degree 4 Paley; "1-localization" proof;
  Hanson-Petridis improvement; theta generalized Paley / cyclotomic; theta subconstituent SRG; Kunisky
  localization).
- arXiv API (abs:Paley AND clique / semidefinite / localization / theta; au: Kunisky, Bandeira, Mixon,
  Kobzar, Parshall, Yip+Paley).
- Semantic Scholar citations of 1907.05971, 2303.16475, 2211.14702, 2211.02713, 2304.08615. Results:
  - New citing items: only 2502.16227, 2510.26719 (quantum contextuality, irrelevant), 2601.19879
    (point-line matchings, irrelevant) and the Wang-Shen-Kobzar manuscript.
  - Google Scholar was not queried directly.
