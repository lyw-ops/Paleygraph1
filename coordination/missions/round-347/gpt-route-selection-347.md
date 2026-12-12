# Proposed research mission: gpt-route-selection-347

Coordinator record: coordination/round-346.json
Record SHA-256: 6c33567d30ad5e55475fd66252b0ce3b11dfde10227e4ebb096299711f1854ea
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Choose a new campaign target toward the fixed-gain milestone (G), limsup theta_+(p)/sqrt p < 1 along primes p = 1 mod 4 (theta_+ = theta of the complement of the Paley local graph on the nonzero squares), or toward Conjecture 26, that is neither U(c) (row B3, the a = 2 spectral edge) nor JR (the Jacobi rectangle target of R345 and R346) nor a restatement of either, and attack its first step in this call. The target is one barrier lemma: an inequality with explicit exponents or constants whose proof would pay toward (G) or Conjecture 26 through a stated chain of implications on record, which needs an input known to fail at squares q = r^2, and which passes filters 1 to 13 of the R332 route table. New requirement, from the three campaigns since R340: a scale test. State the prime-specific input the target would use, the number of points or the density at which that input is proved or conjectured to act, and the scale at which the target needs it; a target whose only available prime-specific inputs are the square-root-scale statements of R341 and R342 while the target lives at density scale or at the bilinear scale |A||B| of order p loses by scale as R344 and R346 did and is not acceptable unless the gap is bridged explicitly. Give the campaign plan (target, implication chain, why it avoids the obstructions met by the fourth-moment target of R340, by U(c) in R342 to R344 and by JR in R345 and R346, first step, next two steps, a budget of at most four further rounds, a stop rule checked against known bounds), then push the first step to a proof, a refutation, or the strongest partial estimate with the exact failing inequality. If no candidate on record passes the filters and the scale test, say so with the reason for each candidate named open on record instead of choosing a weak target.

## Why this call is worth making
Three campaigns have ended at the same place. R340 (a fourth moment of Moebius overlaps): the intermediate range has no technique and fails at squares. R342 to R344 (U(c)): square-root-scale inputs hold verbatim for the quartic block and its square dilates, and pair counts lose a factor of about N/sqrt p. R345 and R346 (JR): the high-energy end is excluded by R342 Corollary F and the diffuse end by a field-general theorem (Theorem 2 of R346), but the remaining Fourier-peaked class contains every square-shaped rectangle, repeats the JR problem on subgroups at the same scale, and the one prime-specific test available (R342 line B2 through the product identity) loses by scale. The R346 auditor finds no one-round question toward JR that would change the assessment. The user stopped the JR campaign and asked for a new route selection by GPT. The proved prime-specific results on record are those of R341 (RNC, M1, C25) and R342 (line B2, Corollary F), all at about sqrt p points; R346 adds field-general tools (the Chebyshev-harmonic multiplier bound of Lemma 3, the product identity (40)-(41), the exact classification of maximal rectangles at prime squares).

## Current proof obligation
JR itself, now needed only for the Fourier-peaked class: rectangles with 10^5 m^2 < min(E(A), E(B)), max(E(A), E(B)) < 0.501 m^3, the almost-period conditions of Theorem R345, and for both X in {A, B}: E|P_X|^3 > 5 and no decomposition P_X = U + V with ||U||_4 <= 4 and ||V||_2 <= 10^(-6). Typical members: unions of cosets of a subgroup of order h with h = o(m), sets containing a positive proportion of such a structure, Bohr-type and progression-type sets of characters; on unions of cosets of one subgroup the problem reproduces JR on the dual subgroup at the same scale. Equivalent target with Theorem R345: the field-general statement that |R(A, B)| >= 1 - 10^(-40) forces max(E(A), E(B)) >= 0.501 m^3 over every finite field of order q = 1 mod 4; an input that fails at squares is required only if squares carry near-maximal rectangles of energy below 0.501 m^3, which is open (Proposition 1 excludes exact ones at large prime squares). No technique for the Fourier-peaked class is on record, and the auditor finds no one-round question that would change the assessment.

## Scope
A target choice plus a proof attempt, not a survey: at most 30 lines for the campaign plan, then the attack. Controls every step must pass: failure at squares q = r^2 (theta_+ = r - 1 attains Hoffman; |R| = 1 on the norm-one circle); if the target is spectral on a subset of Q, failure with D replaced by the quartic block X_4 or a square dilate aX_4, and an interval of (p - 5)/4 points as a third control; if the target lives on the character group, the norm-one circle at squares and unions of cosets of a subgroup of order h = o(m). Excluded by the R332 filters: field-general term-by-term trace or moment proofs as the step that gives (G) (filter 4), gaps for all sets of a given size (filter 3), per-sum Jacobi statements (filter 10), restatements of U(c), of JR, of S1 or of (G) (filter 13). Excluded as targets: U(c); JR, its low-energy or Fourier-peaked remainder, JR45 and the square-stability statement for Jacobi rectangles. Statements labelled proved, cited, numerical or heuristic. Single call without repository access; the cited material is inlined and hashed in the manifest. Output: research/gpt-route-selection-347.md from the raw API output saved under coordination/drafts/. Later campaign rounds need the user's authorization.

## How the result changes the next decision
- If supported: The first step is proved: after an independent audit the campaign plan and its next step go to the user with a proposed round budget for authorization.
- If refuted: The first step is refuted, or the worker shows that no candidate on record passes the filters and the scale test: the result is recorded with its barrier or the per-candidate reasons, and the user decides between a pause and a different kind of round.
- If inconclusive: The exact failing inequality is recorded as the campaign's open lemma; after the audit the user decides whether to authorize rounds on it under the stated stop rule.

## Read these sources

- research/round-345-acceptance.json (SHA-256 d7b7edf3c67832a65df8aab5e31bc34f32b9bf310769fd305794a0b040206257)
- research/round-346-acceptance.json (SHA-256 21722daba914b19bd5476e162e3c3f0f19be37075d85bddd4f2843c0ce4dba64)
- research/claude-a2-spectral-edge-325.md (SHA-256 8d065181b422b32418dbf746444560d34f596775f5bf632105375366d61f2d23)
- research/claude-dispersion-proof-route-324.md (SHA-256 1db15382f6dc6ba867694e5c9df61b61c87316cc23f406705c6cbb14915bcf0e)
- research/claude-independent-audit-campaign-target-345.md (SHA-256 8aa5863aed01a50369a27cec7b472dcc376db43291ef455a91fe858a64d5a47a)
- research/claude-independent-audit-jr-low-energy-346.md (SHA-256 54b3d38020c31da9610f54ed815235568758da585e4b279d81960c4cc8950c36)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/claude-weighted-wronskian-342.md (SHA-256 38b699b2a34d37f934f021f7427c846a73793d81a4b3fcef45fe702b42c60572)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/gpt-campaign-target-345.md (SHA-256 006b41303d78629e97db28275139b9928e7a1444f9060dc3a946654c14e7e0d5)
- research/gpt-jr-low-energy-346.md (SHA-256 eb491d6456c8768f7c5a3f2fcdd6efee2030c2b8ee223d39d1ba37b5f91063ae)
- research/gpt-weighted-redei-342.md (SHA-256 e38bfbc80f84abbb73dff2645b09fb36f016cc65c3aab5080da270f4e587cc6e)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

