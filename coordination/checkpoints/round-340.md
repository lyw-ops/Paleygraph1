# Paley synthesis checkpoint after round 340

Scoped agent synthesis after an independent audit. First round of the campaign the user chose after 22 rounds without progress; the target was chosen by GPT Astra (one OpenAI API call), the auditor was a fresh Claude Opus subagent, and the dispatcher was the appointed brain e311941d. [Acceptance](../../research/round-340-acceptance.json) · [Report](../../research/gpt-campaign-target-340.md) · [Independent audit](../../research/claude-independent-audit-campaign-target-340.md)

## Report in three lines

- **Proved:** the campaign target, sum over g in PGL_2(p) of (|A cap gA|)_4 at most 3.5 m^6 for |A| = floor(0.99 sqrt p), implies RNC. Given Bourgain's modular Szemeredi-Trotter theorem and Stevens-de Zeeuw, the high-overlap range h_g >= m^(1-eta) is negligible at primes. The auditor added Lemma P (known tools give M_4 = O(m^(13/2))) and Proposition Q (the intermediate range also fails at squares).
- **Open:** estimate (4), the intermediate range, an F_p cross-ratio energy bound with a power saving of m^(1/2) and no named technique. RNC, M1, (G) and Conjecture 26 are as open as before. No obligation is removed or weakened (effect `reformulated`), so this is the 23rd round without progress.
- **Next:** the audit recommends stopping the campaign. If the user wants one more round, it would ask only the prove-or-barrier lemma for the slice just below Bourgain's range, with a stop rule requiring o(m^6) on a fixed power-width slice. The user decides; no round after 340 is authorized.

## Dispatch status

R340 is closed. Nothing is in flight. [Coordinator record](../round-340.json) · [Shared-obligation closeout](../shared-obligations/round-340-after.json) · [Manifest](../round-340-inflight.json)
