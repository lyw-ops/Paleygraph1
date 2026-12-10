# Proposed research mission: fable-weighted-stepanov-341

Coordinator record: coordination/round-340.json
Record SHA-256: 0edc0ba655f8d1b0d95312e34c120c29e58f33f0b303156cc231aaa131b0aad2
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Line A. Within the family of exception-tolerant or weighted Hanson-Petridis/Stepanov polynomial methods, choose one target lemma toward RNC (R326 Section 0: there are eps_0, c_0 > 0 such that for all large primes p = 1 mod 4 every A in F_p with at most eps_0 n^2 bad ordered pairs has n <= (1 - c_0) sqrt p) or toward its minimal instance M1 (R327: the bad graph is a perfect matching). State it as an inequality with explicit constants or exponents, give a first step that one round can prove or refute and a stop rule, then attack the first step to a proof, a refutation or proved barrier, or the strongest partial estimate with the exact failing inequality.

## Why this call is worth making
The user chose several parallel lines after 23 rounds without progress. R326 and R327 bar only a scoped method class (auxiliary polynomials sum of G_a (t-a)^d + H with vanishing chi-free part: each exception costs its full multiplicity); the record states that paired schemes, products of characters and weighted or non-polynomial variants are not covered, and that the multiplicity cost is not fatal at the level of counts given a nonvanishing statement (NV, UNV). The R339 audit calls the weighted form the most concrete candidate. Claude Fable is available again.

## Current proof obligation
Estimate (4): the sum over 7 <= h_g < m^(1-eta) of (h_g)_4 at most 0.49 m^6, a cross-ratio energy bound at |A| about sqrt p with a power saving of m^(1/2) over the best F_p bound, prime-specific by Proposition Q; no named technique. RNC, M1, (G) open.

## Scope
Primes p = 1 mod 4; A in F_p; notation of R326 Section 0. The worker chooses the target and must stay outside the method class barred by R326 Proposition 2 and Lemmas 3 to 5 and R327 Proposition R, or say exactly how the new scheme escapes it. Every step says where it fails at squares q = r^2 (RNC is false there). Statements labelled proved, cited or numerical. A reformulation of RNC, M1 or UNV is not an answer (filter 13 of the R332 table). Output: research/claude-weighted-stepanov-341.md.

## How the result changes the next decision
- If supported: The first step is proved: after the independent audit, the line's plan and next step go to the user; a proof of RNC or M1 itself would be assessed against the C24 structured half.
- If refuted: The first step is refuted or a barrier for the stated method class is proved: the line is recorded with its barrier and scope; the user decides whether the line gets another target or stops.
- If inconclusive: The strongest partial estimate and the exact failing inequality are recorded as the line's open lemma; after the audit has checked the stop rule against known bounds, the user decides on a further round.

## Shared proof obligations

- `cand:robust-near-clique-rnc` — RNC (research/claude-robust-near-clique-326.md, Section 0, verbatim): There are eps_0, c_0 > 0 such that for all large p, every A with E(A) <= eps_0 n^2 has n <= (1 - c_0) sqrt(p). Here p is a prime with p = 1 mod 4, A is a subset of F_p, n = |A|, and E(A) is the number of ordered pairs (a,b) in A x A, a != b, with chi(a-b) = -1.

## Read these sources

- research/round-339-acceptance.json (SHA-256 58775fe78739ae5f5ef07ed97dafe012871b85893117e1048d546beb29ea35e7)
- research/round-340-acceptance.json (SHA-256 585512862d6b2927b3d38dc76773fb148342f5fe7b7b72558b21670401657725)
- research/claude-robust-near-clique-326.md (SHA-256 f10c58cde9d6235535fcb4326e629735deb7d103f039ad6ca624e3e3e2ee007b)
- research/claude-matching-near-clique-327.md (SHA-256 ff5e6233b589cc0c138b53049da0621d0fd05d1bcf545bdbb294175b9b981793)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/gpt-campaign-target-340.md (SHA-256 8c664ddd53c94ccb5644dee5d171c6864f6f324920868b424ba9945d69810c80)
- research/claude-independent-audit-campaign-target-340.md (SHA-256 111b0fb26a57f3d18c74c95476ade46c696ca276809d6cf2be5b2cc57a479c1a)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

