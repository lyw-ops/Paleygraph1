# R343 route notes of the coordinator (draft, before the R342 closeout)

Author: Claude Fable 5.2, coordinator generation 8 (Claude Code session 5515173f-feea-44ff-b917-b9c75237c34c), 2026-12-11, written while the line A2 audit of R342 was running. These are heuristic planning notes of an agent. Nothing here is proved, audited or accepted. They are to be revised once the A2 audit is in. The user authorized rounds 343 to 345 ("Authorize 343-345.", English rendering, 21:44 CST, this session) after writing "Carry on with the attack once the audit is done."; the target stays U(c).

## 1. What R342 changes for route choice

- Line B2 (audited): for every prime p = 1 mod 4, every A in F_p with |A| <= 1.03 sqrt p and every complex f on A, |<f, T f>| <= (199/200)||f||^2. Mechanism: the R341 Redei minor (1') in the Moebius chart of each anchor gives a bound on the signed triangle sum, and at this support scale tr T_A^2 <= 1.0609, so the third trace decides the edge. The audit records U(c) as unchanged: the remaining statement is U(c) up to constants.
- Line A2 (worker verdict, audit pending): the degree-profile Wronskian class cannot prove the two-level statement at |A| = |B| = sqrt p.
- Both workers and the B2 auditor say the same thing about scale: a gap on supports of size K sqrt p for every K does not give U(c). The constant decays with K (already sqrt(1 - 1/(4K^2)) for flat vectors), and at primes the computed near-top eigenvectors of M are delocalized (R325 Section 7). The step from K sqrt p to |D| = (p-5)/4 is listed as an inverse-theorem form of U(c) (filter 13).

## 2. A heuristic the next round should settle first [heuristic]

Every prime-specific input that has paid so far (Hanson-Petridis, Theorem W, the Redei minor) is a statement about sign statistics of sets of size about sqrt p, possibly in another chart. Question: can any family of such statements, together with the field-general identities of T (T^2 = I - J/p up to the diagonal, exact low traces), imply U(c)?

Planted-model heuristic for "no": take a symmetric sign pattern on D with P(sign_xy = +1) = 1/2 + 2 s_x s_y / sqrt p for a fixed balanced sign vector s on D. The matrix has an approximate eigenvector s with eigenvalue about 1 after division by sqrt p, since n = |D| is about p/4 and the planted rank-one part is (4/sqrt p) s s^T / sqrt p with norm 4n/p = 1. On a set V of K sqrt p points the planted bias moves the sum of signs by at most 4K^2 sqrt p against K^2 p pairs, a relative change of order p^(-1/2). So no sign statistic of sets of size O(sqrt p) sees it. What is not checked: whether such a pattern can be completed to a matrix on F_p with the conference identity T^2 = I - J/p, with the Moebius-chart versions of the statistics, and with the exact low traces of M. If it can, this is a barrier for the whole class "square-root-scale inputs plus field-general identities", and the U(c) campaign needs a prime-specific input at density scale. If it cannot, the obstruction to the completion is itself the bridge from the square-root scale to density scale and should be isolated as a lemma.

This is the decidable first question I would give a worker with repository access: prove the barrier (exact statement of the class, an explicit model family, every listed constraint verified) or find the constraint that kills the model and say what it implies for delocalized vectors.

## 3. Density-scale prime-specific inputs on record or in the literature [to be checked by the worker, not by memory]

Three-reflection form, for orientation only (R325 and the Jacobi-angle rows of the R332 table cover parts of it; do not re-derive as a result): with S_0 = diag chi(x), S_1 = diag chi(x - 1) and T, a unit f on D with <f, T f> >= 1 - c is an approximately common fixed vector of the three reflections. Multiplicative characters diagonalize S_0 T with eigenvalues J(chi, psi)/sqrt p, so the pair (S_0, T) has no gap (density 1/2, angles equidistribute, filter 10); the gap must come from S_1, that is, from the actual set D (filter 3).

Candidate inputs that are prime-specific and live at density scale, for a worker to rank and test against the filters:

1. Directions determined by the graph of a function on F_p (Redei and Megyesi; Lovasz and Schrijver; Ball, Blokhuis, Brouwer, Storme and Szonyi) and the Carlitz and McConnel rigidity theorem for maps preserving the quadratic character of differences. These hold for point sets of size p, not sqrt p, and fail at squares through Frobenius. Is there a weighted or robust form whose specialization bounds <f, M f> for a delocalized f?
2. The uncertainty principle at primes (Chebotarev; Tao): |supp f| + |supp f^| >= p + 1. U(c) is its robust form for the pair (D, residues), and the robust form is recorded as a restatement (filter 13); intervals show that a robust form cannot hold for all pairs of sets. The question that is not a restatement: which property of the pair (D, Q) beyond sizes a proof could use, in a form that fails at squares.
3. Redei polynomials of sets larger than sqrt p with weights or multiplicities (multiset direction theorems, arXiv:2411.19201 and its references): the degree stays below p for point sets of size below p.

## 4. Draft plan for rounds 343 to 345 (to be fixed after the A2 audit)

- R343, two lines. Line S (Claude Fable subagent, repository access): the scale question of Section 2, prove the barrier or isolate the bridging constraint; stop rule checked against R342 line B2, R341 Theorem W and (1'), filter 3 and filter 4. Line N (GPT Astra, one API call with web search): choose one density-scale prime-specific input from Section 3 or a better one, state a first step toward U(c) that is not a restatement under filter 13, and attack it to a proof, a refutation or a proved barrier.
- The two-anchor lemma (6) of line B2 (fourth trace at twice the square-root scale) is a sound and decidable question, and the finite evidence is far from the bound (0.205 of it at p = 4001). I rank it below the scale question: by both audits its proof would extend the small-support class and leave U(c) unchanged. It becomes the first choice if Line S shows that square-root-scale statements can reach delocalized vectors.
- R344 and R345 follow the audited outcome of R343: one independent audit per line with a route judgment by the auditor; stop and report to the user if R343 and R344 both end without a removed or weakened obligation.
