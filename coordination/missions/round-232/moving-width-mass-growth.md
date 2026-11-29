# Proposed research mission: moving-width-mass-growth

Coordinator record: coordination/round-231.json
Record SHA-256: dbe0853bab20e14ecd6693fdd6fe1e86b7640d672c9cd6502c577eb0ae1511a2
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
At two widths in the actual damped fixed point family, prove the comparative signed bulk and root identities. Use them to test a concrete lower bound on the growth of β(t) over a controlled interval leading to t_* or identify the exact obstruction. Address whether β′ has a fixed sign on a genuine interval, or prove an integrated bound on the relevant energy-direction rotation.

## Why this call is worth making
The canonical equalities apply at each width. With q(t)=sqrt(1−δ(t)^2)Hu(t)/2 and ξ(t)=log X_0(t), the proposed same-mask derivative identities are ξ′=⟨q,Kq⟩ and β′²+||d(q/||q||)/dt||²+||q||²⟨e,Ke⟩², where e=q/||q||=1. Check identities, signs at coordinate zeros, and uniformity; quantify what survives nonlocal width changes.

## Current proof obligation
At the prescribed damping, prove E=o(√T), equivalently β(t_*)−t_*/2→+∞ for β=atanh(g(t)), t=atanh(δ), t_*=(log(4T+1))/2. Verify the moving-width cross-pair identities and determine whether a signed derivative or rotation estimate restricts the slow-growth branch.

## Scope
Eligible primes, actual zero-floor damped activation, t_*=atanh(4T/(4T+2)), counting norms. Vary the damping with the sign mask allowed to change. The earlier fixed-mask two-width inverse is a separate comparison. Finite diagnostics may distinguish derivative possibilities but are not a prime-uniform estimate. Only the first credited tail is in scope.

## How the result changes the next decision
- If supported: Determine whether the proved growth or rotation bound meets β(t_*)−t_*/2→+∞ or gives a strict reduction of the needed estimate.
- If refuted: Record a rigorously justified obstruction or an actual finite sign-change diagnostic with its exact scope. Keep the true prime-uniform mass-growth question explicit.
- If inconclusive: Prove the finite-width signed identity and isolate one specific weighted rotation or sign-switch statistic whose estimate would settle a nontrivial growth interval.

## Read these sources

- research/round-230-acceptance.json (SHA-256 7f6a2dc9c307ccfb3401eb7af2a1bb97e9ee70a56dd15a8b64e0da5c2f71391e)
- research/round-231-acceptance.json (SHA-256 913229c0315eebde0e3da87e281eb94f34573e1621c225de587ad43a47b71b27)
- research/gpt-root-column-moment-trial-231.md (SHA-256 4911264e0aa531fd7bd1ca7ded099681db55e78bb5ac08a6a7e860498ca51e74)
- research/gpt-independent-audit-231.md (SHA-256 d022bf15a948a7ee593b3ebc03e7c4fddde4d4b11b2339b9faf75e70256f66fb)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

