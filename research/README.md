# Research index

Generated from the acceptance records present in this working tree. This index is navigation; the linked records retain their own scope, review history and limitations.

Refresh with `python3 scripts/research_index.py --write` from the repository root; check freshness with `python3 scripts/research_index.py --check`. Run the script without options for a live summary.

## Latest recorded acceptance

- Round: **219** — [round-219-acceptance.json](round-219-acceptance.json).
- Target status reported by this record: `open`.
- Acceptance timestamp in the record: `2026-11-27T11:17:03.002258+00:00`.
- Read the [latest ledger entries](ledger.md) alongside the record and its route notes.
- Files from later rounds may be in progress; their presence alone gives them no acceptance status.
- The working tree can contain unpublished records. Use Git status to distinguish local work from a committed snapshot.

### Route notes named in this record

- [gpt-isolated-audit-219.md](gpt-isolated-audit-219.md)
- [gpt-zero-floor-mass-trajectory-219.md](gpt-zero-floor-mass-trajectory-219.md)
- [native-claude-zero-floor-negative-part-219.md](native-claude-zero-floor-negative-part-219.md)

### Priorities recorded by the research session

1. Retain, with the audit's corrections: proposition D2 of the round-218 audit (now rederived by three agents of two models); the correspondence between zero-floor fixed points and theta-optimal pairs; the fixed-point budget identity (Theorem 5.1 of the proof report) and the bound hinge ≤ 4n·D_p²; the cone drift identity and the necessary condition limsup κ_p·ρ_b ≤ 1 for cand:zero-floor-negative-part; the Schur-square identities; the trajectory measurements as finite floating-point evidence.
2. Retain as derived by the GPT auditor and unchecked by a second party: the credited tail cand:delayed-window-negative-tail itself implies limsup κ_p·ρ_b ≤ 1, because the positive-floor mark m equals ρ_b+o(1) at this floor and window. Hence the first estimate together with liminf ρ_b ≥ 1 gives ϑ₋ ≤ (1+o(1))√n. A next call that relies on this should recheck it.
3. Continue the first estimate through the static condition (S), recorded as cand:optimal-pair-spread: existence of an even theta-optimal pair with ∑_{a≠1}(F₊(a)²+F₋(a)²)=o(n^(1/6)) at all primes p≡1 mod 4. It implies cand:zero-floor-negative-part and the tail and asks more than the tail needs.
4. Do not pursue the dynamic bound at time 4T from energy identities alone: every unconditional identity found reduces to the energy budget, which both failing comparison families also satisfy at the critical order.
5. The second user-specified estimate (nonzero-frequency Jacobi pairing) stays undispatched until the first is settled or the user reorders. The audit notes that it would supply the lower mark ρ_b ≥ 1−o(1).

## Acceptance record archive

Rows are ordered by round, not by filename. A record may cover one route or an entire round; multiple records in one round are listed separately. Earlier work without a separate acceptance record is introduced in the [background guide](../docs/RESEARCH.md) and the ledger.

| Round | Acceptance record |
| --- | --- |
| 219 | [round-219-acceptance.json](round-219-acceptance.json) |
| 218 | [round-218-acceptance.json](round-218-acceptance.json) |
| 217 | [round-217-acceptance.json](round-217-acceptance.json) |
| 216 | [round-216-acceptance.json](round-216-acceptance.json) |
| 215 | [round-215-acceptance.json](round-215-acceptance.json) |
| 214 | [round-214-acceptance.json](round-214-acceptance.json) |
| 213 | [round-213-acceptance.json](round-213-acceptance.json) |
| 212 | [round-212-acceptance.json](round-212-acceptance.json) |
| 211 | [round-211-acceptance.json](round-211-acceptance.json) |
| 210 | [round-210-acceptance.json](round-210-acceptance.json) |
| 209 | [round-209-acceptance.json](round-209-acceptance.json) |
| 208 | [round-208-acceptance.json](round-208-acceptance.json) |
| 207 | [round-207-acceptance.json](round-207-acceptance.json) |
| 206 | [round-206-acceptance.json](round-206-acceptance.json) |
| 205 | [round-205-acceptance.json](round-205-acceptance.json) |
| 204 | [round-204-acceptance.json](round-204-acceptance.json) |
| 203 | [round-203-acceptance.json](round-203-acceptance.json) |
| 202 | [round-202-acceptance.json](round-202-acceptance.json) |
| 201 | [round-201-acceptance.json](round-201-acceptance.json) |
| 200 | [round-200-acceptance.json](round-200-acceptance.json) |
| 199 | [round-199-acceptance.json](round-199-acceptance.json) |
| 198 | [round-198-acceptance.json](round-198-acceptance.json) |
| 197 | [round-197-acceptance.json](round-197-acceptance.json) |
| 196 | [round-196-acceptance.json](round-196-acceptance.json) |
| 195 | [round-195-acceptance.json](round-195-acceptance.json) |
| 194 | [round-194-acceptance.json](round-194-acceptance.json) |
| 193 | [round-193-acceptance.json](round-193-acceptance.json) |
| 192 | [round-192-acceptance.json](round-192-acceptance.json) |
| 191 | [round-191-acceptance.json](round-191-acceptance.json) |
| 190 | [round-190-acceptance.json](round-190-acceptance.json) |
| 189 | [round-189-acceptance.json](round-189-acceptance.json) |
| 188 | [round-188-acceptance.json](round-188-acceptance.json) |
| 187 | [round-187-acceptance.json](round-187-acceptance.json) |
| 186 | [round-186-acceptance.json](round-186-acceptance.json) |
| 185 | [round-185-acceptance.json](round-185-acceptance.json) |
| 184 | [round-184-acceptance.json](round-184-acceptance.json) |
| 183 | [round-183-acceptance.json](round-183-acceptance.json) |
| 182 | [round-182-acceptance.json](round-182-acceptance.json) |
| 181 | [round-181-acceptance.json](round-181-acceptance.json) |
| 180 | [round-180-acceptance.json](round-180-acceptance.json) |
| 179 | [round-179-acceptance.json](round-179-acceptance.json) |
| 178 | [round-178-acceptance.json](round-178-acceptance.json) |
| 177 | [round-177-acceptance.json](round-177-acceptance.json) |
| 176 | [round-176-acceptance.json](round-176-acceptance.json) |
| 175 | [round-175-acceptance.json](round-175-acceptance.json) |
| 174 | [round-174-acceptance.json](round-174-acceptance.json) |
| 173 | [round-173-acceptance.json](round-173-acceptance.json) |
| 172 | [round-172-acceptance.json](round-172-acceptance.json) |
| 171 | [round-171-acceptance.json](round-171-acceptance.json) |
| 170 | [round-170-acceptance.json](round-170-acceptance.json) |
| 169 | [round-169-acceptance.json](round-169-acceptance.json) |
| 168 | [round-168-acceptance.json](round-168-acceptance.json) |
| 167 | [round-167-acceptance.json](round-167-acceptance.json) |
| 166 | [round-166-acceptance.json](round-166-acceptance.json) |
| 165 | [round-165-acceptance.json](round-165-acceptance.json) |
| 164 | [round-164-acceptance.json](round-164-acceptance.json) |
| 163 | [round-163-acceptance.json](round-163-acceptance.json) |
| 162 | [round-162-acceptance.json](round-162-acceptance.json) |
| 161 | [round-161-acceptance.json](round-161-acceptance.json) |
| 160 | [round-160-acceptance.json](round-160-acceptance.json) |
| 159 | [round-159-acceptance.json](round-159-acceptance.json) |
| 158 | [round-158-acceptance.json](round-158-acceptance.json) |
| 157 | [round-157-acceptance.json](round-157-acceptance.json) |
| 156 | [round-156-acceptance.json](round-156-acceptance.json) |
| 155 | [round-155-acceptance.json](round-155-acceptance.json) |
| 154 | [round-154-acceptance.json](round-154-acceptance.json) |
| 153 | [round-153-acceptance.json](round-153-acceptance.json) |
| 152 | [round-152-acceptance.json](round-152-acceptance.json) |
| 151 | [round-151-acceptance.json](round-151-acceptance.json) |
| 150 | [round-150-acceptance.json](round-150-acceptance.json) |
| 149 | [round-149-acceptance.json](round-149-acceptance.json) |
| 148 | [round-148-acceptance.json](round-148-acceptance.json) |
| 147 | [round-147-acceptance.json](round-147-acceptance.json) |
| 146 | [round-146-acceptance.json](round-146-acceptance.json) |
| 145 | [round-145-acceptance.json](round-145-acceptance.json) |
| 144 | [round-144-acceptance.json](round-144-acceptance.json) |
| 143 | [round-143-acceptance.json](round-143-acceptance.json) |
| 142 | [round-142-acceptance.json](round-142-acceptance.json) |
| 141 | [round-141-acceptance.json](round-141-acceptance.json) |
| 140 | [round-140-acceptance.json](round-140-acceptance.json) |
| 139 | [round-139-acceptance.json](round-139-acceptance.json) |
| 138 | [round-138-acceptance.json](round-138-acceptance.json) |
| 137 | [round-137-acceptance.json](round-137-acceptance.json) |
| 136 | [round-136-acceptance.json](round-136-acceptance.json) |
| 135 | [round-135-acceptance.json](round-135-acceptance.json) |
| 134 | [round-134-acceptance.json](round-134-acceptance.json) |
| 133 | [round-133-acceptance.json](round-133-acceptance.json) |
| 132 | [round-132-acceptance.json](round-132-acceptance.json) |
| 131 | [round-131-acceptance.json](round-131-acceptance.json) |
| 130 | [round-130-acceptance.json](round-130-acceptance.json) |
| 129 | [round-129-acceptance.json](round-129-acceptance.json) |
| 128 | [round-128-acceptance.json](round-128-acceptance.json) |
| 127 | [round-127-acceptance.json](round-127-acceptance.json) |
| 126 | [round-126-acceptance.json](round-126-acceptance.json) |
| 125 | [round-125-acceptance.json](round-125-acceptance.json) |
| 124 | [round-124-acceptance.json](round-124-acceptance.json) |
| 123 | [round-123-acceptance.json](round-123-acceptance.json) |
| 122 | [round-122-acceptance.json](round-122-acceptance.json) |
| 121 | [round-121-acceptance.json](round-121-acceptance.json) |
| 120 | [round-120-acceptance.json](round-120-acceptance.json) |
| 119 | [round-119-acceptance.json](round-119-acceptance.json) |
| 118 | [round-118-acceptance.json](round-118-acceptance.json) |
| 117 | [round-117-acceptance.json](round-117-acceptance.json) |
| 116 | [round-116-acceptance.json](round-116-acceptance.json) |
| 115 | [round-115-acceptance.json](round-115-acceptance.json) |
| 114 | [round-114-acceptance.json](round-114-acceptance.json) |
| 113 | [round-113-acceptance.json](round-113-acceptance.json) |
| 112 | [round-112-acceptance.json](round-112-acceptance.json) |
| 111 | [round-111-acceptance.json](round-111-acceptance.json) |
| 110 | [round-110-acceptance.json](round-110-acceptance.json) |
| 109 | [round-109-acceptance.json](round-109-acceptance.json) |
| 108 | [round-108-acceptance.json](round-108-acceptance.json) |
| 107 | [round-107-acceptance.json](round-107-acceptance.json) |
| 106 | [round-106-acceptance.json](round-106-acceptance.json) |
| 105 | [round-105-acceptance.json](round-105-acceptance.json) |
| 104 | [round-104-acceptance.json](round-104-acceptance.json) |
| 103 | [round-103-acceptance.json](round-103-acceptance.json) |
| 102 | [round-102-acceptance.json](round-102-acceptance.json) |
| 101 | [round-101-acceptance.json](round-101-acceptance.json) |
| 100 | [round-100-acceptance.json](round-100-acceptance.json) |
| 99 | [round-99-acceptance.json](round-99-acceptance.json) |
| 98 | [round-98-acceptance.json](round-98-acceptance.json) |
| 97 | [round-97-acceptance.json](round-97-acceptance.json) |
| 96 | [round-96-acceptance.json](round-96-acceptance.json) |
| 95 | [round-95-acceptance.json](round-95-acceptance.json) |
| 94 | [round-94-acceptance.json](round-94-acceptance.json) |
| 93 | [round-93-acceptance.json](round-93-acceptance.json) |
| 92 | [round-92-acceptance.json](round-92-acceptance.json) |
| 91 | [round-91-acceptance.json](round-91-acceptance.json) |
| 90 | [round-90-acceptance.json](round-90-acceptance.json) |
| 89 | [round-89-acceptance.json](round-89-acceptance.json) |
| 88 | [round-88-acceptance.json](round-88-acceptance.json) |
| 87 | [round-87-acceptance.json](round-87-acceptance.json) |
| 86 | [round-86-acceptance.json](round-86-acceptance.json) |
| 85 | [round-85-acceptance.json](round-85-acceptance.json) |
| 84 | [round-84-acceptance.json](round-84-acceptance.json) |
| 83 | [round-83-acceptance.json](round-83-acceptance.json) |
| 82 | [round-82-acceptance.json](round-82-acceptance.json) |
| 81 | [round-81-acceptance.json](round-81-acceptance.json) |
| 80 | [round-80-acceptance.json](round-80-acceptance.json) |
| 79 | [round-79-acceptance.json](round-79-acceptance.json) |
| 78 | [round-78-acceptance.json](round-78-acceptance.json) |
| 77 | [round-77-acceptance.json](round-77-acceptance.json) |
| 76 | [round-76-acceptance.json](round-76-acceptance.json) |
| 75 | [round-75-acceptance.json](round-75-acceptance.json) |
| 74 | [round-74-acceptance.json](round-74-acceptance.json) |
| 73 | [round-73-acceptance.json](round-73-acceptance.json) |
| 72 | [round-72-acceptance.json](round-72-acceptance.json) |
| 71 | [round-71-acceptance.json](round-71-acceptance.json) |
| 70 | [round-70-acceptance.json](round-70-acceptance.json) |
| 69 | [round-69-acceptance.json](round-69-acceptance.json) |
| 68 | [round-68-acceptance.json](round-68-acceptance.json) |
| 67 | [round-67-acceptance.json](round-67-acceptance.json) |
| 66 | [round-66-acceptance.json](round-66-acceptance.json) |
| 65 | [round-65-acceptance.json](round-65-acceptance.json) |
| 64 | [round-64-acceptance.json](round-64-acceptance.json) |
| 63 | [round-63-acceptance.json](round-63-acceptance.json) |
| 62 | [round-62-acceptance.json](round-62-acceptance.json) |
| 61 | [round-61-acceptance.json](round-61-acceptance.json) |
| 60 | [round-60-acceptance.json](round-60-acceptance.json) |
| 59 | [round-59-acceptance.json](round-59-acceptance.json) |
| 58 | [round-58-acceptance.json](round-58-acceptance.json) |
| 57 | [round-57-acceptance.json](round-57-acceptance.json) |
| 56 | [round-56-acceptance.json](round-56-acceptance.json) |
| 55 | [round-55-acceptance.json](round-55-acceptance.json) |
| 54 | [round-54-acceptance.json](round-54-acceptance.json) |
| 53 | [round-53-acceptance.json](round-53-acceptance.json) |
| 52 | [round-52-acceptance.json](round-52-acceptance.json) |
| 51 | [round-51-acceptance.json](round-51-acceptance.json) |
| 50 | [round-50-acceptance.json](round-50-acceptance.json) |
| 49 | [round-49-acceptance.json](round-49-acceptance.json) |
| 48 | [round-48-acceptance.json](round-48-acceptance.json) |
| 47 | [round-47-acceptance.json](round-47-acceptance.json) |
| 46 | [round-46-acceptance.json](round-46-acceptance.json) |
| 45 | [round-45-acceptance.json](round-45-acceptance.json) |
| 44 | [round-44-acceptance.json](round-44-acceptance.json) |
| 43 | [round-43-acceptance.json](round-43-acceptance.json) |
| 42 | [round-42-acceptance.json](round-42-acceptance.json) |
| 41 | [round-41-acceptance.json](round-41-acceptance.json) |
| 40 | [round-40-acceptance.json](round-40-acceptance.json) |
| 39 | [round-39-acceptance.json](round-39-acceptance.json) |
| 38 | [round-38-acceptance.json](round-38-acceptance.json) |
| 37 | [round-37-acceptance.json](round-37-acceptance.json) |
| 36 | [phase-endpoint-36-acceptance.json](phase-endpoint-36-acceptance.json) |
| 35 | [averaged-complex-35-acceptance.json](averaged-complex-35-acceptance.json) |
| 34 | [repair-response-34-acceptance.json](repair-response-34-acceptance.json) |
| 34* | [parallel-schur-response-34-acceptance.json](parallel-schur-response-34-acceptance.json) |
| 33 | [source-ui-33-acceptance.json](source-ui-33-acceptance.json) |
| 33 | [parallel-prime-ui-33-acceptance.json](parallel-prime-ui-33-acceptance.json) |
| 32 | [nested-joint-32-acceptance.json](nested-joint-32-acceptance.json) |
| 31 | [nested-lift-31-acceptance.json](nested-lift-31-acceptance.json) |
| 30 | [top-tail-transfer-30-acceptance.json](top-tail-transfer-30-acceptance.json) |
| 29 | [root-coupled-tail-29-acceptance.json](root-coupled-tail-29-acceptance.json) |
| 28 | [source-tail-28-acceptance.json](source-tail-28-acceptance.json) |

* Round inferred from the filename because the record has no `round` field.

## Reading and replaying

- [Repository overview](../README.md)
- [Research background and early milestones](../docs/RESEARCH.md)
- [Replay guide and historical command catalogue](../docs/REPLAY.md)
- [Continuing the research and preparing a handoff](../docs/WORKFLOW.md)
- [Round-36 handoff](../HANDOFF.md) and [round-36 coordinator prompt](../BRAIN_PROMPT.md): historical snapshots.

Proof notes, exact or interval computations, and floating-point diagnostics carry different kinds of evidence. Indexing a record does not independently validate its mathematics or turn its evidence into a proof of the target.
