# Proposed research mission: moving-mask-damping-budget

Coordinator record: coordination/round-234.json
Record SHA-256: abfe683b614b775ab88d0197f7598feee68c191973f2eafffe9dc6e1a65e88b0
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Prove or correct a quantitative first-tail criterion using ∫_(t_*−1/16)^t_* max_σ D_σ(t) dt=o(T^−1/2) and a single R233 drift. Obtain an exact combination of the actual rooted height and constant fit that remains continuous through sign switches. Determine whether it gives a quantitative integral estimate or identify the remaining signed term.

## Why this call is worth making
R234 relaxes the pointwise damping threshold to o(T^−1/2). The R232 sector direction is uniformly Lipschitz, hence the high-energy balanced branch should force a fixed-width interval of large damping. Root height itself may jump when a zero coordinate changes mask; the constant fit update is coupled to the same stationary activation.

## Current proof obligation
Test a fixed interval damping integral on the actual changing masks, and derive its exact relation to the root and constant ridge fits when bulk signs switch.

## Scope
Actual zero-floor moving canonical solution at t near t_*, T fixed for each eligible prime. Define r=e^(−2t), ρ=1−r, κ=1−r², h=2r for each width. Hard masks are the true solutions at their own widths with consistent zero assignments. R233 root drift uses its specified positive-floor family; first credited tail only.

## How the result changes the next decision
- If supported: Record the exact interval cap and switch cancellation, keeping any unproved prime damping integral explicit.
- If refuted: Locate the exact obstruction in the width persistence or the sign-switch comparison and give a proved narrower statement.
- If inconclusive: Isolate a specific remaining signed ridge correction and its necessary scale after accounting for all mask changes.

## Read these sources

- research/round-233-acceptance.json (SHA-256 eedc1b344d13b8ffd203810b051411b2815c387dee34661bf8db223cc34c4ba5)
- research/round-234-acceptance.json (SHA-256 7744acef2b387b715c5f0246c89bd881c7f81fb7e5650ebda83c6408d3e1a4bd)
- research/gpt-adaptive-paired-damping-234.md (SHA-256 5dd9c438d30148ab1ea90aac1bf05158df0db3a013d27f3210bb6f0a2f289c67)
- research/gpt-moving-width-mass-growth-232.md (SHA-256 3e08f033cb1fcc205210900e2010822e38ed2e6bd42e1386928b9b0dcd1cd5cf)
- research/gpt-positive-floor-root-drift-233.md (SHA-256 c0aac94298f8c4e963b0c12f414853eea21b6d911b9415216d837a40ad237b39)
- coordination/roadmaps/delayed-window-root-band.md (SHA-256 dfbe553d18b713bc43781d7dd3a0a4064f3f01c57549060f031116d885f44d30)
- coordination/roadmaps/delayed-window-paired-root-observation.md (SHA-256 befc5ea6af6b89414c701613f59694f9b51194749fa72d884d6385e86dc4423b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

