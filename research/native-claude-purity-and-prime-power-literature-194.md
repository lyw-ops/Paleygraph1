# Round 194 literature call: purity of Gauss and Jacobi sums in odd-degree extensions, and prime-power sources

- **call_id:** `purity-and-prime-power-literature`
- **Author:** Claude research session started by the Round 194 coordinator (2026-11-24). This is an agent literature report. It is not an audit, not human acceptance and not a mathematical certification.
- **Mission:** `coordination/missions/round-194/purity-and-prime-power-literature.md` (exported from `coordination/round-193.json`).
- **Inputs.** The four SHA-256 values in the mission match (`shasum -a 256`, start of session).
  - `research/round-192-acceptance.json`, `research/round-193-acceptance.json`: `target_status` (open), `goal_status`, the opening of `proof_scope`, and a keyword scan of `failed_paths_and_open_bounds` (no entry on purity or prime powers). Not read in full; nothing below depends on them.
  - `research/joint-law-32.md`: read in full.
  - `research/native-claude-ordinary-gp-sector-constancy-literature-191.md`: §2.1–2.4, §2.9, §6 and the Verdict (its clique-bound quotations are reused in (b) and marked as such).
  - Also read: `AGENTS.md`, `docs/WORKFLOW.md`, `coordination/roadmaps/roadmap-v2-2026-11-24.md`, `research/fourier.md`, `research/square-endpoint-uniqueness.md`.
- **Files written:** this report and `research/paley-194-purity-checks.py`. Nothing else was edited; nothing was committed.

## Result summary

**Verdict for (a): supported for Jacobi sums, with one correction to the roadmap.**

1. **Jacobi sums: no purity in non-square fields.** For $q=p^k$ with $k$ odd and every character $\psi\notin\{1,\chi\}$ of $\mathbb F_q^\times$ ($\chi$ quadratic), $J(\psi,\chi)/\sqrt q$ is not a root of unity. In particular $J(\psi,\chi)\ne\pm\sqrt q$, so $|\lambda_k|<\sqrt q$ strictly for every $k\ne0$.
   - Sourced: Akiyama 1996, Remark on p. 98 (read verbatim, published version and author's copy); Aoki 1997, Corollary 3.2 (read verbatim from a page image); Shiratani–Yamada 1997, §2 and Theorem 1 (rationality only).
   - None of these prints the proof. A complete five-line proof is in §(a).3: $p$ is unramified in $\mathbb Q(\zeta_{q-1})$, and purity would force valuation $k/2$.
2. **Gauss sums: the roadmap's sentence is false as stated.** "Odd-degree extensions have no pure Gauss sums" (roadmap §7) fails in two ways.
   - Quadratic Gauss sums are pure in every field (Evans 1981, (6)).
   - Pure Gauss sums of order $>2$ exist in odd degree: order 14 over $\mathbb F_{p^3}$ for $p\equiv 9,11\pmod{14}$ (Evans 1981, Corollary 4 and the table on p. 246; Aoki 1997, Theorem 2.2). Example with $q\equiv1\pmod4$: $q=37^3=50653$, which is in the Round 194 certified list. Verified exactly: $G^{14}=q^7$ there.
   - This does **not** refute the non-square hypothesis. In the same fields the Jacobi sum $J(\psi,\chi)$ with $\psi$ of order 7 is not pure; at $q=37^3$ it equals $37(3-2\sqrt{-7})$.
3. **Scope of the project's classification.** Akiyama's theorem classifies pure $J(\chi,\psi)$ only for $q=p^2$, $p$ an odd prime. `research/square-endpoint-uniqueness.md` uses it in exactly that scope ($h$ an odd prime). For $q=p^{2s}$, $s\ge2$ (for example the roadmap's control $3^6$) I found no published classification.
4. **What this does not give.** Exact non-purity is not a quantitative statement. Jacobi-sum angles equidistribute in every field, so near-aligned sums are abundant in non-square fields (floating check: $1-\max_k|\lambda_k|/\sqrt q=6.5\times10^{-7}$ at $q=5^5$). Nothing here excludes anything about the critical branch.

**(b)** Best published clique bounds for $q=p^{2s+1}$ are Yip's (2004.01175v4, Theorem 1.7). They are $(1+O(p^{-1/2}))\sqrt{q/2}$, so the constant $1/\sqrt2$ is reached only as $p\to\infty$. For fixed $p$ the published constant is larger (ratio 1.18 to $\sqrt{q/2}$ for $p=5$). No published bound is below $\sqrt{q/2}$.

**(c)** I found no published theorem on the Lovász theta or the Delsarte LP of local graphs of Paley or generalised Paley graphs over non-prime fields. The one published data point is Gaar–Pucher's table entry $1+\vartheta(P^L_{125})=8.5700$.

**(d)** Condition (4.10) of arXiv:2610.22971v1 is **not** a deterministic condition on a sign sequence. It is a limit of expectations over the random signs. The deterministic statements are (4.3)–(4.8) of Proposition 4.2 and Proposition 4.3; the deterministic analogue of (4.10) is equivalent to $\theta/\sqrt n\to1$, so it restates the target.

## (a) Purity in odd-degree extensions

### (a).1 The sums and the definitions

Notation of `research/fourier.md`: $q\equiv1\pmod4$, $Q$ the nonzero squares, $n=|Q|$, $\chi$ the quadratic character, $s(x)=\chi(1-x)$, $\lambda_k=\widehat s(k)=\sum_{x\in Q}\eta_k(x)\chi(1-x)$.

- **Gauss sums** $g(\psi)=\sum_{x\ne0}\psi(x)\zeta_p^{\operatorname{Tr}x}$, $\psi$ a character of $\mathbb F_q^\times$.
- **Jacobi sums** $J(\psi,\chi)=\sum_{x\ne0,1}\psi(x)\chi(1-x)$. For $\psi\notin\{1,\chi\}$: $|J|^2=q$ and $J=g(\psi)g(\chi)/g(\psi\chi)$.
- **Pure** (Evans 1981, p. 239): "Call a Gauss or Jacobi sum pure if some non-zero, integral power of it is real." Equivalently the sum divided by $\sqrt q$ is a root of unity (Evans p. 240 for Gauss sums; Akiyama's definition for Jacobi sums).

**Link to $\lambda_k$.** Let $\psi$ be either extension of $\eta_k$ to $\mathbb F_q^\times$, $k\ne0$. Then $\lambda_k=\tfrac12\bigl(J(\psi,\chi)+J(\psi\chi,\chi)\bigr)$, and the substitution $x\mapsto x^{-1}$ gives $J(\psi\chi,\chi)=\chi(-1)\overline{J(\psi,\chi)}$ (this is Akiyama's Lemma 1 computation). With $\chi(-1)=1$:

$$\lambda_k=\operatorname{Re}J(\psi,\chi),\qquad |\lambda_k|\le\sqrt q,\qquad \lambda_k=\pm\sqrt q\iff J(\psi,\chi)=\pm\sqrt q .$$

So the mission's question is about $J(\psi,\chi)$ being pure with root of unity $\pm1$. Purity of the Gauss sums $g(\psi)$, $g(\psi\chi)$ is neither necessary nor sufficient for that; see (a).4.

### (a).2 Sources read

Read-status key: **V** = I read the statement in the source text or page image; **S** = retrieved and read by a delegated subagent, quotes relayed to me and not re-read; **N** = not retrieved.

| Source | Status | What it says |
|---|---|---|
| R. J. Evans, *Pure Gauss sums over finite fields*, Mathematika 28 (1981) 239–248. Author's scan `https://mathweb.ucsd.edu/~revans/PureGauss.pdf` (SHA-256 `6c53c020…a06bfbc7`) | V, all 10 pages | see below |
| S. Akiyama, *On the pure Jacobi sums*, Acta Arith. 75 (1996) 97–104. Author's private copy `https://www.math.tsukuba.ac.jp/~akiyama/papers/Jacobi_priv.pdf` (SHA-256 `aff692eb…128fb533`) | V, all 9 pages | see below |
| Same, published version (Wayback copy of the publisher PDF) | V for p. 98 (page image); S for p. 100 | Remark and sign table agree with the private copy |
| N. Aoki, *On the purity problem of Gauss sums and Jacobi sums over finite fields*, Comment. Math. Univ. St. Pauli 46 (1997) 223–233. Rikkyo repository scan | V for p. 229 (page image); S for the rest | see below |
| N. Aoki, *A finiteness theorem on pure Gauss sums*, same journal 53 (2004) 145–168 | S | Theorem 1.2: "If f is odd, then ord_2 m = 1 and m/2 \| 2^{4f} − 1." |
| N. Aoki, *On pure Gauss sums*, same journal 61 (2012) | S | Proposition 4.9 (criterion by Dirichlet characters) |
| K. Shiratani, M. Yamada, 「Jacobi 和の有理性問題について」, RIMS Kôkyûroku 998 (1997) 153–160. Kyoto repository | V, all 8 pages (Japanese) | see below |
| Same authors, *On rationality of Jacobi sums*, Colloq. Math. 73 (1997) 251–260 (Wayback copy) | S | Theorems 1–3 as in the Kôkyûroku; sufficiency remark for even $f$ |
| K. Momihara, *Pure Gauss sums and skew Hadamard difference sets*, arXiv:2011.14523 (TeX source, latest version) | V | secondary: restates Evans, Aoki |
| Ş. Alaca, G. Millar, arXiv:1602.05888 (TeX source) | V | secondary; contains a misstatement, see (a).4 |
| Berndt–Evans–Williams, *Gauss and Jacobi sums* (1998), §11.6 | N | — |

**Evans 1981** (setting: $e>2$, $e\mid p^r-1$, $q=p^r$, $\chi$ of order $e$; (6) concerns $e=2$).

- (6): "$G_r(\chi)=-(-i_pp^{1/2})^r$ when $e=2$ … In particular, Gauss sums of order $\le2$ are pure."
- (8): "$\frac{q-1}{(p-1)e}\equiv r/2\pmod 1$, if $G(\chi)$ is pure." (9): then $\chi|_{GF(p)}$ has order 2 if $2\nmid r$ and 1 if $2\mid r$.
- Theorem 1: for given $e,p,r$ the following are equivalent: (12) "$-1$ is a power of $p\pmod e$"; (15) "$G_r(\chi^j)$ is pure for all $j$"; (16) "$J_r(u,v)$ is pure for all $u,v$". This is about **all** sums of orders dividing $e$ at once.
- Inside its proof (p. 241), from $J_r(u,v)=\theta p^{r/2}$, $\theta=\pm1$: "By (17), $p^{r/2}\in\mathbb Q(\zeta_e)\cap\mathbb Q(\zeta_{4p})\subset\mathbb Q(i)$, so $p^{r/2}\in\mathbb Z$ and $r=2n$."
- Theorem 2: "Suppose that $e$ is a prime power and that $G(\chi)$ is pure. Then $-1$ is a power of $p\pmod e$."
- p. 243: "The condition that $e$ be a prime power in Theorem 2 cannot be dropped."
- Corollary 4, (28): $G(\chi)$ is pure and $-1\notin\langle p\rangle\pmod e$ if "$e=2E$, where $E$ is odd and divisible by a prime $c\equiv7\pmod 8$, $p$ is a square $\pmod c$, and $2\in\langle p\rangle\pmod E$".
- Table p. 246, first column: $e=14$, $p\equiv9,11\pmod{14}$. (The order of 9 and of 11 modulo 14 is 3.) "For a pair $e,p$ in $V$, $o_e(p)\ge3$."
- Corollary 8: if $e=2E$, $E$ odd, $(E,p-1)=1$ and $2\in\langle p\rangle\pmod E$, then "$G(\chi)=-(-i_p)^rq^{1/2}$".
- Numerical example p. 248: "$e=42$, $p=67$, $r=3$ … $\theta=-i\zeta_3^{\epsilon}$" (a pure Gauss sum of order 42 over $\mathbb F_{67^3}$).

**Akiyama 1996** (setting, first lines: "Let $p$ be an odd prime and $\mathbb F_q$ be the field of $q=p^2$ elements"; "ord($\psi$) = 2 and ord($\chi$) = $n\ge3$"; pure means $J(\chi,\psi)/p$ is a root of unity).

- Theorem: "$J(\chi,\psi)$ is pure if and only if one of the following four conditions holds: 1. $n$ is a divisor of $p+1$; 2. $n=2(p-1)/k$ with an odd integer $k$; 3. $n=24$ and $p\equiv17,19\pmod{24}$; 4. $n=60$ and $p\equiv41,49\pmod{60}$. Further, $J(\chi,\psi)=\pm p$ in all four cases."
- Signs (private copy p. 4; published p. 100 by status S): $J=p$ in cases 1 and 3; $(-1)^{(p+1)/2}p$ in case 2; $\pm\left(\frac p3\right)p$ in case 4.
- **Remark** (published version, p. 98, read from the page image): "Consider the Jacobi sum on the general finite field $\mathbb F_q$ with $q=p^f$, for a while. Then, similarly to the above proof, we can easily show that, if the extension degree $f$ is odd, then there are no $\chi$ for which $J(\chi,\psi)/\sqrt q$ is a root of unity. Our Theorem concerns the first non-trivial case."
  - This is the strongest sourced statement for (a). It is stated without proof ("we can easily show").

**Aoki 1997** ($f$ is the order of $p$ modulo $m$, $q=p^f$).

- Corollary 3.2 (p. 229, read from the page image): "If $\alpha\in A_m^n$ and $J_\alpha$ is pure, then either $n$ or $f$ is even." Followed by: "Let us now consider the simplest (but non-trivial) case $n=1$. In this case $f$ must be even by Corollary 3.2." ($n=1$ is the ordinary two-character Jacobi sum.)
- Theorem 2.2 (S): "Suppose $f=3$ and $g_1$ is pure. Then $m=14$, 42 or 78" with $p\equiv9,11\pmod{14}$, $p\equiv25,37\pmod{42}$, or the $m=78$ classes. So pure Gauss sums with $f=3$ exist and are classified.
- Lemma 2.3 (S): "If $f$ is odd and $g_1$ is pure, then ord$_2\,m=1$".
- The Jacobi classification in this paper is for $f=2$ only (S: "we consider the problem when $n=1$ and $f=2$").

**Shiratani–Yamada 1997** (Kôkyûroku, read in Japanese; my translation). Setting: $q=p^f$ odd, $\eta=\omega^{(q-1)/2}$, $\chi\ne1,\eta$.

- §2: assume $J(\omega^{-i},\omega^{(q-1)/2})\in\mathbb Q$; "then $f\equiv0\pmod 2$ is necessary, from the absolute value $|J|=\sqrt q$".
- Theorem 1: $J\in\mathbb Q$ if and only if (i) $f\equiv0\pmod2$, (ii) $s_p(i)=s_p(i+\frac{q-1}2)$, (iii) an identity of $p$-adic Gamma products up to sign.
- Theorem 3 ($f=2$): the non-trivial rational cases are order 24 with $p\equiv17,19\pmod{24}$ and order 60 with $p\equiv41,49\pmod{60}$. This agrees with Akiyama.
- Last line: by the Davenport–Hasse relation the conditions of Theorem 3 are sufficient in a general extension. (No necessity statement for $f>2$.)
- **Discrepancy noted.** Theorem 4 of the Kôkyûroku gives $J=-p$ for the orders 24 and 60. Akiyama gives $J=+p$ for order 24. The exact computation in (a).5 gives $+p$ for order 24 at $p=17,19,41$ and $-p$ for order 60 at $p=41$, which matches Akiyama. I did not trace the cause (a convention or a misprint). The project's replay tests these cases by exact reduction and does not rely on the printed sign.

### (a).3 Derivations in full

Let $q=p^k$, $N=q-1$, $\mathcal O=\mathbb Z[\zeta_N]$. Every multiplicative character of $\mathbb F_q^\times$ takes values in $\mu_N\cup\{0\}$, so $J(\alpha,\beta)\in\mathcal O$ for all characters $\alpha,\beta$.

**Proposition A (no pure Jacobi sum in a non-square field).** Let $k$ be odd and let $J\in\mathcal O$ satisfy $J\bar J=q$. Then no non-zero integral power of $J$ is real. In particular this holds for $J=J(\alpha,\beta)$ whenever $\alpha$, $\beta$, $\alpha\beta$ are non-trivial, hence for $J(\psi,\chi)$ with $\psi\notin\{1,\chi\}$.

*Proof.* Suppose $J^M\in\mathbb R$ for some integer $M\ne0$; replacing $M$ by $-M$ we may take $M\ge1$. Then $J^M=\overline{J^M}$, so $J^{2M}=J^M\overline J^{\,M}=(J\bar J)^M=q^M=p^{kM}$. Since $p\nmid N$, the prime $p$ is unramified in $\mathbb Q(\zeta_N)$. Let $\mathfrak P$ be a prime of $\mathcal O$ above $p$; then $v_{\mathfrak P}(p)=1$ and $2M\,v_{\mathfrak P}(J)=kM$, so $v_{\mathfrak P}(J)=k/2$. This is not an integer when $k$ is odd. $\square$

- Hypotheses used: $J\in\mathbb Z[\zeta_{q-1}]$; $|J|^2=q$; $k$ odd. No condition on $p$ beyond $p\nmid q-1$, which always holds.
- The excluded characters $\psi\in\{1,\chi\}$ give $J=-1$ (Evans (2)); they correspond to $k=0$, $\lambda_0=-1$.

**Corollary A′.** For non-square $q\equiv1\pmod4$ and every $k\ne0$: $\lambda_k\ne\pm\sqrt q$, so $|\lambda_k|<\sqrt q$. No frequency is saturated.

**Proposition A″ (the special case $\pm\sqrt q$, by Evans's field argument).** If $J(\psi,\chi)=\pm\sqrt q$ then $\sqrt q\in\mathbb Q(\zeta_N)$. For $k$ odd, $\sqrt q=p^{(k-1)/2}\sqrt p$, so $\sqrt p\in\mathbb Q(\zeta_N)$. But $\mathbb Q(\sqrt p)$ is ramified at $p$ and $\mathbb Q(\zeta_N)$ is not. Contradiction. This is the step "$p^{r/2}\in\mathbb Q(\zeta_e)\cap\mathbb Q(\zeta_{4p})\subset\mathbb Q(i)$, so … $r=2n$" in Evans's proof of Theorem 1, applied to one sum.

**Relation to the sources.** Akiyama's Remark and Aoki's Corollary 3.2 assert the conclusion of Proposition A (for quadratic second character, and in general for $n=1$). Aoki's proof goes through the Stickelberger element; Proposition A is a shorter route to the same statement. I regard Proposition A as proved here; it has had no independent review.

**Proposition B (pure Gauss sums in odd degree).** Let $E>1$ be odd, $\psi$ a character of order $E$ of $\mathbb F_q^\times$, $\chi$ quadratic, and suppose $2\equiv p^j\pmod E$ for some $j$. Then $g(\psi\chi)=\bar\psi(4)\,g(\chi)$, which is pure.

*Proof.* The Hasse–Davenport product formula for $m=2$ is $g(\psi)g(\psi\chi)=\bar\psi(4)\,g(\psi^2)g(\chi)$ (the form used in `research/fourier.md`). Frobenius invariance of the trace gives $g(\psi^{p})=g(\psi)$, hence $g(\psi^2)=g(\psi^{p^j})=g(\psi)$. Divide by $g(\psi)\ne0$. $\square$

- This is Evans's Corollary 8 when $(E,p-1)=1$ (then $\psi(4)=1$).
- It needs $E\mid q-1$, so $k$ is a multiple of $f=\operatorname{ord}_E(p)$, and $2\in\langle p\rangle$ forces $\operatorname{ord}_E(2)\mid f$. Odd $k$ occurs: $E=7$, $p\equiv2,4\pmod7$, $f=3$. It never occurs for $k=1$ (then $p\equiv1\pmod E$). This is consistent with Chowla's theorem as quoted by Evans: "Gauss sums (mod $p$) of order $e>2$ are never pure".

**Corollary B′ (purity of $J$ versus purity of the Gauss sums).** In the situation of Proposition B, $J(\psi,\chi)=g(\psi)g(\chi)/g(\psi\chi)=\psi(4)\,g(\psi)$. So $g(\psi\chi)$ and $g(\chi)$ are pure, $g(\psi)$ is not (by Proposition A applied to $J$ when $k$ is odd), and $J(\psi,\chi)$ is not pure.

- In the other direction, at $q=p^2$ a pure $J(\psi,\chi)$ only needs $g(\psi)/g(\psi\chi)$ to be a root of unity; neither Gauss sum needs to be pure. This is why Akiyama's list (orders 24, 60 and $2(p-1)/k$) is not the Stickelberger list.

### (a).4 Corrections to statements in circulation

- **Roadmap §7** ("odd-degree extensions have no pure Gauss sums", flagged there as from memory). False for Gauss sums: Evans (6), Corollary 4, the $e=14$ column, the $e=42$, $p=67$, $r=3$ example; Aoki 1997 Theorem 2.2. True for Jacobi sums (Proposition A). The roadmap's use of the statement (§4 call 4, §5 NS branch) concerns the Jacobi sums $\lambda_k$, so the plan is unaffected, but the sentence should be replaced.
- **Alaca–Millar, arXiv:1602.05888, Theorem 2.9** states, citing Berndt–Evans–Williams §11.6: "$G(\epsilon)$ is pure if and only if there exists a positive integer $x$ such that $p^x\equiv-1\pmod n$." As an "if and only if" for a single character this contradicts Evans's Corollary 4. Evans's Theorem 1 has this equivalence only for all $G(\chi^j)$ together. I could not read BEW §11.6. The same paper's sentence "if $m$ is odd, then no Jacobi sum defined on $\mathbb F_{p^m}$ can be pure" is correct by Proposition A.
- **The mission's wording** "characters trivial on the subfield" is right for $q=h^2$: Akiyama's case 1 ($n\mid h+1$) is exactly the characters trivial on $\mathbb F_h^\times$. The square-order saturated set also contains case 2 for $h\equiv3\pmod4$ and the orders 24 and 60; `square-endpoint-uniqueness.md` handles these.

### (a).5 How `research/square-endpoint-uniqueness.md` uses the classification

- It takes $q=h^2$ with $h$ an **odd prime**, which is Akiyama's setting.
- It needs: saturation $\widehat s(i)=h$ forces $J=+h$; then the three types (order $\mid h+1$; order $2(h-1)/k$ with sign $+h$ only for $h\equiv3\pmod4$; orders 24 and 60 with the stated congruences). Each of these matches the theorem and the sign table as I read them. "Sign $+h$ only for $h\equiv3\pmod4$" is $(-1)^{(h+1)/2}=+1$.
- Akiyama's hypothesis $n\ge3$ is the note's "nontrivial restriction to $Q$".
- The note's closing sentence ("At prime order it does not control approximate saturation on growing frequency sets") is the correct limitation and agrees with (a).6.
- Not covered by the cited theorem: square orders $q=r^2$ with $r$ a proper prime power. The note does not claim them.

### (a).6 Finite exact checks (`research/paley-194-purity-checks.py`)

Evidence label: exact integer arithmetic in $\mathbb Z[\zeta_m]$, finite cases only. The purity test is "$q$ divides $J^2$ in $\mathbb Z[\zeta_m]$", which is equivalent to purity by Kronecker's theorem (explained in the script header). $|J|^2=q$ is verified exactly for every sum tested.

| Part | Field | Result |
|---|---|---|
| S | $7^2,13^2,17^2,19^2,41^2$ | All Frobenius orbits of characters (25, 88, 150, 187, 858). The pure set equals Akiyama's four cases with no mismatch. Every pure sum equals $\pm p$. Signs: case 1 $+$; case 2 $(-1)^{(p+1)/2}$; case 3 $+$ ($p=17,19,41$); case 4 $-$ ($p=41$, where $\left(\frac{41}3\right)=-1$ and $A=5$). |
| N | $5^3,13^3,5^5$ | All orbits (42, 738, 626): **no pure $J(\psi,\chi)$**. |
| N | $37^3$ | The 334 orbits of characters of order $\le400$: none pure. |
| G | $23^3$, $37^3$, order 14 | $G^{14}=-q^7$ at $23^3$ and $+q^7$ at $37^3$, exactly; both equal Evans's Corollary 8. $J(\psi,\chi)$ for $\psi$ of order 7 is not pure: coordinates $23(-4-\sqrt{-7})$ and $37(3-2\sqrt{-7})$. $J(\psi,\chi)^7=g(\psi)^7$ exactly (Corollary B′). |
| E | $3^4,5^4,3^6,7^4$ | Exploratory list of orders of pure $J(\psi,\chi)$; see below. |

Part E (exploratory, exact). With $r=\sqrt q$, pure orders found:

- $3^4$: 4, 5, 10, 16. $5^4$: 3, 6, 8, 13, 16, 26, 48. $3^6$: 4, 7, 14, 28, 52. $7^4$: 4, 5, 8, 10, 12, 25, 32, 50, 60, 96.
- All sums found pure are $\pm r$.
- Every order is of one of these kinds: $-1\in\langle p\rangle\pmod n$; $n=2(r-1)/k$ with $k$ odd; a lift from $\mathbb F_{p^2}$ of Akiyama's case 2 (order 8 at $5^4$, order 12 at $7^4$); and order 60 at $7^4$, where $r=49\equiv49\pmod{60}$. The last looks like case 4 with $p$ replaced by $r$. I have no source and no proof for that pattern.

### (a).7 What exact purity does not say

- Proposition A is an exact, field-theoretic statement. It gives $|\lambda_k|<\sqrt q$ with no margin.
- `research/fourier.md` (Katz, Theorem 9.5, as cited there; not re-read by me) and `research/joint-law-32.md` ("The limit is the same through all primes and through square orders (indeed all odd prime powers satisfying the congruence)") give the same limiting law of $\lambda_k/\sqrt q$ in every field. So a positive proportion of frequencies has $|\lambda_k|\ge(1-\epsilon)\sqrt q$ in non-square fields too.
- Floating diagnostic (Part F, numpy FFT, not certified):

| $q$ | type | $n$ | $1-\max_k\lvert\lambda_k\rvert/\sqrt q$ | #$\{\lvert\lambda_k\rvert>0.99\sqrt q\}$ | #$\{\lambda_k=+\sqrt q\}$ (to $10^{-9}$) |
|---|---|---:|---:|---:|---:|
| $47^2$ | square | 1104 | 0 | 125 | 45 |
| $13^3$ | non-square | 1098 | $1.8\times10^{-4}$ | 96 | 0 |
| $5^5$ | non-square | 1562 | $6.5\times10^{-7}$ | 130 | 0 |
| $17^3$ | non-square | 2456 | $3.0\times10^{-6}$ | 234 | 0 |

- The count above $0.99\sqrt q$ is about 9% of $n$ in both kinds of field (the arcsine law gives $2\arccos(0.99)/\pi\approx9.0\%$). The difference at square order is the coherent set of about $\sqrt{2n}$ frequencies that are exactly saturated and form (mostly) a subgroup.
- Consequence for the roadmap's NS branch (agent assessment, for the coordinator): a "repulsion from purity" statement about individual Jacobi sums cannot hold. A usable statement would have to concern a structured family of about $\sqrt n$ frequencies at once. I did not find such a statement in the literature.

## (b) Clique bounds for Paley graphs of non-square prime-power order

Throughout $q=p^{2s+1}$, $p\equiv1\pmod4$. Sources are arXiv TeX sources (latest version on 2026-11-24), read by me unless marked.

| Source | Statement | Against $\sqrt{q/2}$ |
|---|---|---|
| Yip, arXiv:2004.01175v4, Lemma 1.2 | "If $q=p^r\equiv1\pmod4$, then $\omega(P_q)\le\sqrt q$." | factor $\sqrt2$ |
| Bachoc–Matolcsi–Ruzsa, as quoted in Yip 2004.01175v4, Theorem 1.5 | "If $[\sqrt q]$ is even then $\omega^2+\omega-1\le q$. If $[\sqrt q]$ is odd then $\omega^2+2\omega-2\le q$." | factor $\sqrt2$ |
| **Yip, arXiv:2004.01175v4, Theorem 1.7** | "$\omega(P_q)\le\min\Bigl(p^s\bigl\lceil\sqrt{p/2}\bigr\rceil,\ \sqrt{q/2}+\frac{p^s+1}4+\frac{\sqrt{2p}}{32}p^{s-1}\Bigr)$" | $\sqrt{q/2}\,(1+O(p^{-1/2}))$ |
| Yip, arXiv:2304.13213v5, Theorem 1.2 (quoted in the Round 191 report; re-read here) | for $S=-S$, $S/S\ne\mathbb F_q^*$, $q\ne p$: $\omega(\operatorname{Cay}(\mathbb F_q^+;S))<\sqrt{\lvert S/S\rvert}+\sqrt{q/p}-1$ | weaker than Theorem 1.7 for Paley ($\sqrt{q/2}+\sqrt{q/p}$) |
| Yip, arXiv:2010.01784v2, abstract | "for a cubic Paley graph, we improve the trivial upper bound $\sqrt q$ to $0.769\sqrt q+1$"; "$\sqrt q-h(p)$ for almost all non-squares $q$" | generalised Paley graphs |
| Hanson–Petridis; Cochrane–Yip–Yoo arXiv:2608.02568v3 Cor. 4.6 (both from the Round 191 report, not re-read) | $q=p$: $\omega\le(\sqrt{2p-1}+1)/2$; $\le(1+\sqrt{2p-17})/2$ for $p>41$ | $\sqrt{p/2}+O(1)$ |

- Yip on the method (2004.01175v4, introduction): "both the polynomial method used in the proof of Theorem 1.3 and the key lemma [DSW, Lemma 6] used to prove Theorem 1.4 only work on the prime field $\mathbb F_p$." His extension uses hyper-derivatives and a binomial-coefficient condition (Theorem 1.6).
- Yip states "Theorem 1.7 implies that $\omega(P_q)\le\sqrt{q/2}+o(\sqrt q)$". The second and third terms are $\sqrt{q/p}\,(1/4+o(1))$, so this $o(\sqrt q)$ needs $p\to\infty$. For fixed $p$ the constant is larger. Arithmetic (mine): the bound divided by $\sqrt{q/2}$ is 1.20 at $5^3$, 1.18 at $5^5$, 1.17 at $5^7$, 1.11 at $13^3$, 1.03 at $17^3$, 1.06 at $37^3$.
- Yip's Conjecture 1.8: "$\omega(P_q)\le\sqrt{q/2}+cp^{s-1}$" for some constant $c$.
- **No published bound below $\sqrt{q/2}$** for any non-square family. Search: arXiv listings for Paley and cyclotomic clique numbers by date through 2026-11-19, and titles containing "Paley graph" through 2026-11-19.
- **Subfield cliques and the word "non-square".** A subfield $\mathbb F_{p^a}\subset\mathbb F_{p^k}$ lies in the squares together with 0 iff $(p^a-1)\mid(q-1)/2$, iff $(q-1)/(p^a-1)=\sum_{i<k/a}p^{ai}$ is even, iff $k/a$ is even. So for Paley graphs subfield cliques exist exactly at square order. For generalised Paley graphs this fails: Yip, arXiv:2304.13213v5, Theorem 1.5: "Let $q=p^3$ and $d$ be a divisor of $p^2+p+1$. If $d>p$, then $\omega(GP(q,d))=p$." There $\mathbb F_p$ is a clique in a field of non-square order. "Non-square" is the right hypothesis for $d=2$ only.
- **Observation for the coordinator (depends on another call's unreviewed file).** `research/paley-194-nsuniv-lp-small.csv` (call `ns-universality-certified`) lists $\theta_+(5^5)\in[40.0595650,\,40.0595653]$. If that stands, $\omega(P_{3125})\le\lfloor1+\theta_+\rfloor=41$, against 46 from Yip's Theorem 1.7. So at small fixed $p$ the localised LP bound is numerically below the best published closed-form bound. I did not verify that file.

## (c) Lovász theta / Delsarte LP of local graphs of (generalised) Paley graphs over prime powers

| Source | Field | What it states about local graphs |
|---|---|---|
| Magsino–Mixon–Parshall, arXiv:1907.05971v1 | "defined for every prime $p\equiv1\pmod 4$" | Abstract: "In the case of the Paley graph, the local graph is circulant, and so this bound reduces to a linear programming bound"; "We conjecture that this linear programming bound improves on the Hanson–Petridis bound infinitely often". Numerics for primes $<3000$ (as described by Gaar–Pucher). |
| Kunisky, arXiv:2303.16475v1 | primes | Defines localisation; "$\alpha(G_p)\le1+\vartheta(G_{p,\{0\}})\approx\frac1{\sqrt2}\sqrt p$ with degree 1 localization (empirically)". |
| Randomstrasse101, post "PaleyGraph" (fetched 2026-11-24) | primes | "Conjecture 26 (1-Localization of the Paley Graph) We have, for $p\equiv1\pmod 4$ prime, $\vartheta(\overline{G_{p,1}})\sim\sqrt{p/2}$". |
| **Gaar–Pucher, arXiv:2412.12958v2** | prime powers $q<200$, non-squares | Defines the local graph $P_q^L$ for all prime powers and $b_M(P_q)=1+\vartheta(P_q^L)$. Table 3 has the row $q=125$: $\vartheta(P_q)=11.1803$, $b_M=b_{M^*}=8.5700$. "the bound $b_H(P_q)$ is valid only for $P_q$ where $q$ is a prime". No theorem on $\vartheta(P_q^L)$. Squares are excluded from the computation because $\alpha(P_q)=\sqrt q=\vartheta(P_q)$ there. |
| Kobzar–Mody, arXiv:2304.08615v3 | defines $G_q$ for prime powers | "less is known about $\omega(G_q)$ when $q$ is a prime power that is a non-square". No local-theta statement found by keyword search. |
| Wang–Shen–Kobzar, author PDF (text via Ghostscript) | "Paley graphs of prime order" | Lower bounds on block-diagonal SDP relaxations for $G_p$ and its localisations. |
| Kunisky–Yu, arXiv:2211.02713v2 | defines $G_q$; Theorem 1.1 for primes | Degree-4 SOS lower bound $cp^{1/3}$; global, not local. |
| Naslund, arXiv:2203.01293 | generalised Paley over $\mathbb F_q$ | Global only: $\vartheta(\mathrm{Paley}_k(\mathbb F_q))\le q^{1-1/k}$ and $\vartheta(\overline{\mathrm{Paley}_k(\mathbb F_q)})\ge q^{1/k}$. |

- The single published non-square prime-power value, $1+\vartheta(P^L_{125})=8.5700$, agrees with the roadmap's floating $\theta_+(5^3)=7.56997$ and with the interval in the other call's file.
- **Not found:** any theorem, conjecture or asymptotic statement on $\vartheta$ or the Delsarte LP of the local graph at non-prime order; the square-order value $r-1$ of the project; any statement for local graphs of generalised Paley graphs ($d\ge3$).
- Search: arXiv API (Paley with theta, Delsarte, linear programming bound), one general web search, keyword scans of the TeX sources above. Read by title only: De Bruyn et al. arXiv:2611.25727 (eigenfunctions, square order); Brouwer–Goryainov–Shalaginov–Yip arXiv:2503.09914; Brouwer–Martin arXiv:2109.03654. A statement in one of these would not show up here.

## (d) Condition (4.10) of Proposition 4.2 in arXiv:2610.22971

Source: X. Chen, H. Hu, Y. Hu, W. Wang, L. Yang, *Sharp asymptotics for the Lovász number of random circulant graphs*, arXiv:2610.22971v1 (16 Oct 2026), TeX source. Read by me: §1–2, Propositions 3.3 and 3.4 with proofs, all of §4, all of §11. Sections 5–10 by headings, statement titles and a keyword scan only.

**Setting.** $n\ge3$ odd; $D=-D\subseteq\mathbb Z_n\setminus\{0\}$, $N$ its complement in $\mathbb Z_n\setminus\{0\}$; $\theta(G)$ is the edge-zero Lovász number (2.1); $K_0=H_N-H_D=\frac1nF\operatorname{diag}(a)F^*$ with $a_j=a_{n-j}=\epsilon_j$ independent fair signs in the random model (Setup 2.3). Definition 4.1: $w_{\tau,0}=1$, $w_{\tau,k}=\tau/n$, $W_\tau=1+\tau(1-1/n)$, $\Phi_\tau(v)_k=\sqrt{v_k^2+4w_{\tau,k}}$.

**Proposition 4.2 (Interior complementary smoothing)**, as printed, in order:

- (4.3)–(4.4): a unique pair of strictly positive real even vectors with $H_Dp_\tau=0$, $H_Nq_\tau=0$, equal sums $\sqrt{nW_\tau}$, $p_{\tau,k}q_{\tau,k}=w_{\tau,k}$.
- (4.5): "$f_{\mathrm{int},\tau}=p_\tau-q_\tau$ is the unique real even mean-zero solution of $f_{\mathrm{int},\tau}=K_0\Phi_\tau(f_{\mathrm{int},\tau})$".
- (4.7)–(4.8): "For $X=\theta(G_D)/\sqrt n$, $\ \frac{p_{\tau,0}}{\sqrt{W_\tau}}\le X\le\sqrt{W_\tau}\,p_{\tau,0}$, $\ \bigl|\log X-\operatorname{arsinh}\bigl(\frac{f_{\mathrm{int},\tau,0}}2\bigr)\bigr|\le\frac12\log W_\tau$."
- (4.9): "In the fair distance-bit model, complementation swaps $p_\tau$ and $q_\tau$, and … $1\le\mathbb EX\le\sqrt{W_\tau}\bigl(1+\frac12\mathbb E|f_{\mathrm{int},\tau,0}|\bigr)$."
- **(4.10), exactly:**

$$\lim_{\tau\downarrow0}\ \limsup_{\substack{n\to\infty\\ n\ \mathrm{odd}}}\ \mathbb E\,|f_{\mathrm{int},\tau,0}|=0$$

  "is sufficient for Theorem 1.1. The proposition does not assert (4.10)."

**Answer.** (4.10) is a condition on the expectation over the random signs. It is not a deterministic condition on a sign sequence. The proposition labels it as a hypothesis it does not prove.

**What is deterministic.**

- (4.3)–(4.8) hold for every odd $n$, every symmetric $D$ and every $\tau>0$; their proof uses no randomness.
- Proposition 4.3 ("Deterministic residual certificate"): for any real even mean-zero $v$, with $u=\Phi_\tau(v)$, $r_v=v-K_0u$ and $D_{\mathrm{rel}}(v)$ as defined there,
  - (4.14): $0\le D_{\mathrm{rel}}(v)\le\bigl(\lVert v\rVert_2+\tfrac12\lVert f^*\rVert_2\bigr)\lVert r_v\rVert_2$;
  - (4.15): $\bigl|\log\frac{\theta(G_D)}{\sqrt n}-\operatorname{arsinh}\bigl(\frac{v_0}2\bigr)\bigr|\le\frac12\log W+\sqrt{D_{\mathrm{rel}}(v)}$.
- **Deterministic analogue of (4.10) (my one-line deduction from (4.8)).** For a deterministic sequence $(n,D_n)$: $\theta(G_{D_n})/\sqrt n\to1$ if and only if $\lim_{\tau\downarrow0}\limsup_n|f_{\mathrm{int},\tau,0}(D_n)|=0$. Both directions follow from (4.8) and $W_\tau\le1+\tau$. So this condition is equivalent to the target. It moves the problem to the root coordinate of the fixed point $f=K_0\Phi_\tau(f)$; it does not reduce it.
- A usable deterministic route is Proposition 4.3: exhibit $v$ with $v_0\to0$ and $(\lVert v\rVert_2+\frac12\lVert f^*\rVert_2)\lVert r_v\rVert_2\to0$. The a priori bound on $\lVert f^*\rVert_2$ is where the paper uses probability (next list).

**Steps that use independence of the distance bits** (from the text read, and for §5–10 from statement titles and the keyword scan):

1. Proposition 3.3, (3.10)–(3.12): uses that complementing every bit preserves the law. This needs the fair product law, not more.
2. Proposition 3.4 (tail of $\theta$ and the exceptional-event integral): "Independence in (3.16) gives $\mathbb Ee^{t(g_k-1)}\le e^{t^2S_k/2}$", where (3.16) is $g_k=1+2\sum_d\epsilon_d\cos(2\pi kd/n)$. (Equation numbers in §3–4 were recomputed from the TeX source by counting; they agree with the (4.10) of the mission.)
3. §5, Lemmas 5.2–5.3 and Proposition 5.4 (paired Fourier kernel estimate): a restricted-isometry bound for independently sampled Fourier rows, transferred to the distance-bit sample by Poisson splitting. This gives, with probability $\ge1-2e^{-c(\log n)^2}$, $\lVert f^*\rVert_2\le2C\sqrt W(\log n)^{3/2}$ (used in §11, Step 1).
4. §6 (sign hypercontractivity, Walsh expansions, Lindeberg replacement of signs by Gaussians), §7–8 (tree-flow and growing-degree Gaussian comparison), §10 (moments of the approximants $v_{D_n,n}$ on the original signs): all are expectations over independent fair signs. §9 is a Gaussian fixed-point analysis.
5. Proposition 11.1 and the proof of Theorem 1.1: second moments, Markov's inequality, and the tail integral of item 2.

Steps that do not use independence: Propositions 3.1–3.2 (Fourier formulations; proofs not read line by line), the product identity (3.9), Proposition 4.2 up to (4.8), Proposition 4.3.

**Hypothesis check against the Paley local graph (agent assessment).**

- The paper assumes $n$ odd throughout. The Paley local graph has $n=(p-1)/2$, which is even for $p\equiv1\pmod4$. In the proofs I read (3.3, 4.2 to (4.8), 4.3) I saw no use of oddness; the text says "Only the reflected-pair transfer requires $n$ to be odd" about §5, and the tail proof uses oddness for $2k\ne0$. I did not verify Propositions 3.1–3.2 for even $n$. Any transfer is an unverified adaptation.
- $K_0$ is the roadmap's operator $K$ (§3.1), with $a=s$ on $Q\cong\mathbb Z_n$.
- Square-order control: at $q=r^2$, $X\to\sqrt2$, so by (4.8) $f^*_0\to\sqrt2-1/\sqrt2\ne0$. Any $v$ with $v_0\to0$ must then have $\sqrt{D_{\mathrm{rel}}(v)}\ge\log\sqrt2-\frac12\log W$. So a certificate of this form fails at square order, as the roadmap's admission rule 3 requires.

## What could not be retrieved, and what was not read by me

- **Not retrieved:** Berndt–Evans–Williams §11.6 (so the origin of the Alaca–Millar statement is unchecked); Bachoc–Matolcsi–Ruzsa and Hanson–Petridis originals (quoted through Yip and the Round 191 report); Di Benedetto–Solymosi–White; Katz's Theorem 9.5 (cited through `fourier.md`).
- **Read only through a subagent (status S):** Aoki 2004 and 2012; Aoki 1997 apart from p. 229; the Colloq. Math. version of Shiratani–Yamada; p. 100 of the published Akiyama. Its report also lists two 2008 papers of Aoki (Comment. Math. Univ. St. Pauli 57, nos. 1 and 2) on purity of $J_\alpha$ for $m=2^e,3l,4l$; I did not read them.
- **Not found:** a classification of pure $J(\chi,\eta)$, $\eta$ quadratic, over $\mathbb F_{p^f}$ for even $f>2$, or a paper calling it open. Shiratani–Yamada give sufficiency only.
- **2610.22971:** §5–10 were not read in full; the list of independence steps there rests on statement titles and a keyword scan.
- A literature search cannot prove absence. The "not found" items in (b) and (c) are limited to the searches listed.

## Replay

```bash
.venv/bin/python -B research/paley-194-purity-checks.py           # Parts S, N, G, E, F; about 13 s
.venv/bin/python -B research/paley-194-purity-checks.py --quick   # small cases, under 1 s
```

- Run of 2026-11-24 (numpy from the existing `.venv`): all assertions passed; values as in (a).6 and (a).7. The option `--extra` (all orbits at $17^3$) was not run.
- Parts S, N, G, E are exact integer computations. Part F is floating.
- `research/paley-194-purity-checks.py` SHA-256: `d9752d73484196c35062be43a75b1ab560fb34946c2267bdd01ac7c555c5066c`.
- The script has not been reviewed by anyone else.

## Verdict

**(a): supported**, in the mission's sense: exact purity of the Jacobi sums $J(\psi,\chi)$ is confined to even-degree extensions.

- **Strongest sourced statement.** Akiyama, Acta Arith. 75 (1996), Remark on p. 98: for $q=p^f$ with $f$ odd "there are no $\chi$ for which $J(\chi,\psi)/\sqrt q$ is a root of unity" ($\psi$ quadratic). Aoki 1997, Corollary 3.2, gives the same for all ordinary Jacobi sums. Neither prints a proof in the form needed; Proposition A in (a).3 is a complete proof (unreviewed), and the exact checks at $5^3$, $13^3$, $5^5$ agree.
- **Correction that must travel with it.** The statement is false for Gauss sums: pure Gauss sums of order $>2$ exist over $\mathbb F_{p^3}$ (Evans 1981, Corollary 4; Aoki 1997, Theorem 2.2), including at $q=37^3\equiv1\pmod4$. This does not give a pure Jacobi sum and is not a counterexample to the non-square hypothesis. I found no published or computed reason to think the non-square hypothesis is wrong for Paley graphs ($d=2$). For generalised Paley graphs it is the wrong hypothesis (Yip 2304.13213v5, Theorem 1.5).
- **Exact case left open.**
  1. Nothing is open about exact purity in non-square fields.
  2. Open on the square side: the classification of pure $J(\psi,\chi)$ over $\mathbb F_{p^{2s}}$, $s\ge2$. Akiyama covers $s=1$ only; this matters only for square controls with $r$ not prime.
  3. Open and not addressed by any source here: a quantitative statement. Exact non-purity gives $|\lambda_k|<\sqrt q$ with no margin and says nothing about near-aligned sums or about the critical branch.

**(b)–(d):** answered above; no verdict was requested for them. For (d) the answer to the mission's question is no: (4.10) is an expectation condition, and its deterministic analogue is equivalent to the target.
