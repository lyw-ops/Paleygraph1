# Proposed research mission: gpt-crossratio-slice-341

Coordinator record: coordination/round-340.json
Record SHA-256: 0edc0ba655f8d1b0d95312e34c120c29e58f33f0b303156cc231aaa131b0aad2
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Line C. Continue the R340 target (sum over g in PGL_2(p) of (h_g)_4 <= 3.5 m^6 for |A| = m = floor(0.99 sqrt p), h_g = |A cap gA|, which implies RNC). First the audit's prove-or-barrier lemma for the slice just below Bourgain's range: prove that there are absolute constants eta' with 2 eta < eta' < 2/7 and epsilon > 0 such that the sum over m^(1-eta') <= h_g < m^(1-eta) of (h_g)_4 is at most m^(6-epsilon) for all large p (eta the constant of R340 Theorem (3)); or prove that no argument using Bourgain's Proposition 1 as a black box together with point-line incidence bounds can give o(m^6) on any such slice. Beyond that lemma the worker may choose its own next target inside cross-ratio energy and Bourgain-type expansion in F_p, with a quantitative statement and a stop rule.

## Why this call is worth making
R340 proved the high-overlap range negligible at primes and its audit located the open part: estimate (4), where known tools give m^(13/2) (Lemma P) against the needed m^6, and where the statement fails at squares (Proposition Q), so a prime-specific input is required. The audit named this slice as the one question it would dispatch. The user chose to keep this line among several.

## Current proof obligation
Estimate (4): the sum over 7 <= h_g < m^(1-eta) of (h_g)_4 at most 0.49 m^6, a cross-ratio energy bound at |A| about sqrt p with a power saving of m^(1/2) over the best F_p bound, prime-specific by Proposition Q; no named technique. RNC, M1, (G) open.

## Scope
Primes p = 1 mod 4, m = floor(0.99 sqrt p). Known: Lemma P gives m^(6+eta') on the slice. Stop rule fixed by the R340 audit (correction D1): the line continues only if the round proves o(m^6) on a fixed power-width slice of [sqrt m, m^(1-eta)); bounds that only improve the trivial K m^6 estimate do not count. Every step says where it fails at squares (Proposition Q construction with m^eta < t < m^(eta'/2)). Statements labelled proved, cited or numerical. The worker has no repository access; the dossier is inlined and hashed in the manifest. Output: research/gpt-crossratio-slice-341.md from the raw API output saved under coordination/drafts/.

## How the result changes the next decision
- If supported: The slice bound is proved: after the independent audit the line continues toward the range [7, m^(1-eta')) of estimate (4), with the user's authorization.
- If refuted: A barrier for the black-box class is proved, or the slice bound is refuted at primes: the Moebius-overlap line stops under its stop rule and is recorded with the barrier.
- If inconclusive: No o(m^6) bound on a fixed power-width slice: under the stop rule the line stops unless the audit finds a named technique; the partial estimate is recorded.

## Shared proof obligations

- `cand:robust-near-clique-rnc` — RNC (research/claude-robust-near-clique-326.md, Section 0, verbatim): There are eps_0, c_0 > 0 such that for all large p, every A with E(A) <= eps_0 n^2 has n <= (1 - c_0) sqrt(p). Here p is a prime with p = 1 mod 4, A is a subset of F_p, n = |A|, and E(A) is the number of ordered pairs (a,b) in A x A, a != b, with chi(a-b) = -1.

## Read these sources

- research/round-339-acceptance.json (SHA-256 58775fe78739ae5f5ef07ed97dafe012871b85893117e1048d546beb29ea35e7)
- research/round-340-acceptance.json (SHA-256 585512862d6b2927b3d38dc76773fb148342f5fe7b7b72558b21670401657725)
- research/gpt-campaign-target-340.md (SHA-256 8c664ddd53c94ccb5644dee5d171c6864f6f324920868b424ba9945d69810c80)
- research/claude-independent-audit-campaign-target-340.md (SHA-256 111b0fb26a57f3d18c74c95476ade46c696ca276809d6cf2be5b2cc57a479c1a)
- research/claude-robust-near-clique-326.md (SHA-256 f10c58cde9d6235535fcb4326e629735deb7d103f039ad6ca624e3e3e2ee007b)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

