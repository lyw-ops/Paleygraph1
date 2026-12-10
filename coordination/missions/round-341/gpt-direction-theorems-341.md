# Proposed research mission: gpt-direction-theorems-341

Coordinator record: coordination/round-340.json
Record SHA-256: 0edc0ba655f8d1b0d95312e34c120c29e58f33f0b303156cc231aaa131b0aad2
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Line B. Using direction theorems at primes (Redei, Lovasz-Schrijver, Blokhuis, Ball, Szonyi's extension with the Stohr-Voloch range, and direction-set bounds for Cartesian products such as Di Benedetto, Solymosi and White), choose one target lemma toward C18 (an independent code in the strong square of H with (1/2 + eps) n words, or a barrier for general codes) or toward C25 (the capped direction-multiplicity inequality for near-cliques, where order p is known against the needed p^(3/2)). State it with explicit constants or exponents, give a first step that one round can prove or refute and a stop rule, then attack the first step to a proof, a refutation or proved barrier, or the strongest partial estimate with the exact failing inequality.

## Why this call is worth making
The user chose several parallel lines. Direction theorems at primes are known to fail at squares (Baer subplanes and subfield sets determine few directions) and the R339 audit lists them as not exhausted on record. C18 and C25 are open rows of the R332 table whose obstructions are stated in terms of lines, slopes and direction multiplicities, so this family addresses them directly.

## Current proof obligation
C18: a code with (1/2 + eps) n words at primes, or a barrier for general codes; cand:partial-matching-prime-gain or cand:matching-conflict-fractional-gain. C25: a direction-multiplicity bound at order p^(3/2) with the cap. Either needs an input that fails at squares.

## Scope
Primes p = 1 mod 4. The worker chooses between C18 and C25 and the exact target. Every step says where it fails at squares. The known caps are respected: R203 (at most (1+o(1)) n words), R204 (curves of degree o(p^(1/4)) capped at n/2 + 1), R339 (codes near a line), A7 (restrictions of maximum ambient codes). Statements labelled proved, cited or numerical; a reformulation of a recorded obligation is not an answer. The worker has no repository access; the dossier is inlined and hashed in the manifest. Output: research/gpt-direction-theorems-341.md from the raw API output saved under coordination/drafts/.

## How the result changes the next decision
- If supported: The first step is proved: after the independent audit, the line's plan and next step go to the user.
- If refuted: The first step is refuted or a barrier for the stated method class is proved: the line is recorded with its barrier and scope; the user decides whether the line gets another target or stops.
- If inconclusive: The strongest partial estimate and the exact failing inequality are recorded as the line's open lemma; after the audit has checked the stop rule against known bounds, the user decides on a further round.

## Read these sources

- research/round-339-acceptance.json (SHA-256 58775fe78739ae5f5ef07ed97dafe012871b85893117e1048d546beb29ea35e7)
- research/round-340-acceptance.json (SHA-256 585512862d6b2927b3d38dc76773fb148342f5fe7b7b72558b21670401657725)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/gpt-partial-matching-gain-204.md (SHA-256 c8aea9d29b445ecc4f60c935d5cd248d67798f20bf0f8015773dbe3fe5f019fd)
- research/native-claude-audit-204.md (SHA-256 42a3895b0f0a140ccb6348efdd7b25e4bddbcecd3d205b976a7618245a60ac75)
- research/gpt-prime-step-339.md (SHA-256 16d4b947ba9777631f2ee054c40184cf14f42330508623191cfa104cdaceb8ec)
- research/claude-independent-audit-prime-step-339.md (SHA-256 4c63ddc517c99c2161511e76858fa9eeff26f4eeb9780759377e369e5dc1c69d)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

