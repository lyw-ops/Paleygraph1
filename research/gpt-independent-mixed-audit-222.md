# Independent review of R222 mixed contacts

The isolated Codex reviewer `/root/r222_independent_review` reviewed [the frozen mixed-contact report](gpt-mixed-contact-222.md) at SHA-256 `d2197b0cad3c38b34aee3fb5fa17ae457158c05633d730f6565c02df46779651` and checked the hashes of all five roadmap notes in the brief. This record summarizes that review, not human certification.

## Reviewed results

- Equations (1)–(3) pass with the counting-convolution and unitary transform conventions as written. The exact opposite sectors yield constant convolution. The removed mark contributes a negative semidefinite term to the product Gram; the convolution of the defect and contact is positive semidefinite with norm at most the product of their counting norms. Covariance yields the one-sided global bound. The two-sided compressed comparison is for the product Gram, not the weighted Gram.
- Equations (4)–(6) pass: the signed cross-block follows by centering the operator at half the normalized mean, and the constant mode is excluded by the sector pairing. The low-amplitude donor expression extends to every actual earlier minimizer under the explicitly stated mask assumptions. A cancellation result there would exclude only that mask regime.
- The moving-receiver integral retains its factor \(1/F(D)\) when the defect tends to zero. The later marked test and either the earlier marked or the clipped difference test give the other equivalent criterion across fixed offsets and both signs.
- If \(F(D)=o(T^{-1/2})\), conditional on such an eligible prime subsequence, the completed and difference tests are negligible relative to contact energy while the marked test is not. The equivalent pair still includes the later marked test, and this faster-vanishing case makes the high-mode mask empty.

## Replay and limits

The reviewer did not run computation. Separately, the coordinator ran the archived two-offset checker at \(p=997\) on both signs, with the recorded outward residuals below \(1.6\times10^{-9}\). A new [coordinator replay](paley-222-coordinator-complement-gram.py), with its [saved output](paley-222-coordinator-complement-gram.jsonl), tests the convolution symbol of (1) and the translated energy sample against the actual early positive row. Both signs at early offset \(1/16\) and later offset \(1/2\) pass; the symbol discrepancies are below \(1.1\times10^{-10}\). These are finite interval checks with certified input enclosures.

The prime-uniform mixed estimate, divergence of the bilateral defect, and the first credited tail all remain open.
