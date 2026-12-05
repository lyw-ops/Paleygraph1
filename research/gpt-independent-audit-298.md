# Independent audit of Paley R298

**R298 proves a stronger field-uniform upper bound at the original horizon.** For the zero-start cold orbit on either side of every odd prime power \(q\equiv1\pmod4\), it improves \(E_{4T}\le 8T\) to
\[
E_{4T}\le 4T+4+\frac{8T}{\sqrt q+1},\qquad T=\lceil n^{1/3}\rceil,\quad n=(q-1)/2.
\]
The best unconditional exponent established in the report remains **one**. The first unpaid estimate is a lower bound of \(4T-O(\sqrt T)\) on the sum of the squared activation means. R298 proves that this estimate is equivalent to \(E_{4T}=O(\sqrt T)\). It also refutes a sufficient pointwise inequality at the first nonzero iterate. The averaged estimate, the growing-energy branch, and original R287 (7) remain open.

## Reviewed scope

I checked all **613 distinct paths** against the sibling manifest before and after replay. The isolate had exactly the listed files. All **594 paths** from the frozen R297 audit retained their recorded bytes. The mathematical comparison used the R298 report and checker, the independent R297 audit and checkpoint, original R287 (6)–(7), and the copied sources for the midpoint loss, lag estimate, marked recurrence, and Jacobi-column law. The angular equidistribution theorem enters through its statement in the frozen sources. Its published proof was outside the packet.

| Reviewed item | SHA-256 |
|---|---|
| `audit-frozen.json` | `8f19bc259e58e80fc4011f418e37a5a5c27a151830f559b9180655973f74f4e5` |
| `research/gpt-finite-field-cold-terminal-energy-298.md` | `4d2f33dc1374d62c252c03e1d3b51c462d764a90c51f7eecb678966782388516` |
| `research/paley-298-finite-field-cold-terminal-energy-check.py` | `4b478f1d0f3e234f3dc74058a532001d632c8fb8dd9a2995b2c9af7829d51d05` |
| `research/gpt-independent-audit-297.md` | `9fd501c77c2127471b4584b9d91abf3948118c4d7fed266464c9e050d5609c9d` |
| `research/gpt-signed-high-component-crossings-287.md` | `1eaf7324994f661c53023d06bf6ff7c60088831772dd4a5f67dcf1eb8ea47be4` |

## Energy identity and the first unpaid estimate

Take \(q=p^h\equiv1\pmod4\), with \(p\) odd and \(h\ge1\). On the \(n\) physical sites of \(\widehat{(\mathbb F_q^\times)^2}\), use the full counting norm, the unitary DFT, and the multiplier
\[
s_\epsilon(k)=\epsilon\chi_q(1-g_*^{2k}),\qquad \epsilon\in\{+1,-1\},
\]
where \(g_*\) is primitive and \(\chi_q(0)=0\). The symbol is even, vanishes only at \(k=0\), and has modulus one elsewhere. Thus \(K=F^*\operatorname{diag}(s_\epsilon)F\) is real symmetric, \(Kj=0\), and \(K^2=I-jj^*\) for \(j=\mathbf1/\sqrt n\).

The mark has weight one at physical site zero, and every bulk weight is zero. Start at \(x_0=0\) and set
\[
\phi_t(i)=\sqrt{x_t(i)^2+4\mathbf1_{i=0}},\qquad
x_{t+1}=(x_t+K\phi_t)/2,\qquad b=4\lceil n^{1/3}\rceil=4T.
\]
Evenness of the activation gives \(x_t^-=-x_t^+\) by induction, so the two energies agree at **every** time. Translating the mark translates the orbit. Changing the square generator permutes sites by a unit modulo \(n\) and fixes the mark.

Write \(\mu_t=\langle j,\phi_t\rangle/2\), \(\delta_t=x_{t+1}-x_t\), \(E_t=\|x_t\|^2\), and \(V_b=\sum_{t=0}^{b-1}\|\delta_t\|^2\). The full norm gives \(\|\phi_t\|^2=E_t+4\), and removing the constant mode gives \(\|K\phi_t\|^2=E_t+4-4\mu_t^2\). The midpoint identity therefore yields
\[
 E_{t+1}-E_t=2-2\mu_t^2-\|\delta_t\|^2,\qquad
 E_b+V_b=2\left(b-\sum_{t=0}^{b-1}\mu_t^2\right). \tag{1}
\]
In particular \(E_\ell\le2\ell\). This identity and its \(8T\) consequence already appear in the frozen R263 audit.

The kinetic allowance in R298 is valid without a terminal-energy assumption. For the update map \(A\), \(2A-I=K\phi\) is nonexpansive. Firm nonexpansivity of \(A\), applied to two iterates \(\ell\) steps apart and telescoped, gives
\[
 \sum_{t=0}^{b-\ell-1}\|\delta_{t+\ell}-\delta_t\|^2\le E_\ell\le2\ell,\qquad
 \|x_{s+\ell}-x_s\|^2\le2\ell .
\]
For full blocks of \(m=\lceil\sqrt b\rceil\) increments, the squared mean contributes at most \(2\) per block. The total within-block variance is at most \(m^{-1}\sum_{\ell=1}^{m-1}2\ell=m-1\), since each within-block pair appears in its corresponding lag budget. The remainder contributes at most \(m-1\), since \(\|\delta_t\|\le\|\delta_0\|=\sqrt{1-1/n}\le1\). Hence
\[
 V_b\le 2b/m+2(m-1)\le4\sqrt b=8\sqrt T. \tag{2}
\]

Together, (1) and (2) prove the claimed equivalence with explicit constants:
\[
 \boxed{\sum_{t=0}^{4T-1}\mu_t^2\ge 4T-A_0\sqrt T.} \tag{3}
\]
An absolute \(A_0\) gives \(E_b\le2A_0\sqrt T\). Conversely, an absolute bound \(E_b\le C\sqrt T\) gives (3) with \(A_0=(C+8)/2\). The constants are independent of characteristic, extension degree, and side. The deficit is the **signed sum** \(\sum_t(1-\mu_t^2)\), so times with \(\mu_t>1\) count in full. Equation (3) identifies exactly what remains to prove.

## What the marked column actually bounds

Let \(k=Ke_0\), \(r_t=(Kx_t)(0)\), and \(L=\sqrt{q/n}\). In the two-lift formula, the nonexceptional Jacobi sums have modulus \(\sqrt q\). At the trivial quotient character the two values are \(J(1,\chi_q)=-1\) and \(J(\chi_q,\chi_q)=-\chi_q(-1)=-1\). Thus \(k_0=-\epsilon/n\) and \(\|k\|_\infty\le\sqrt q/n\) for both signs. In particular,
\[
 r_t\le\|k\|_\infty\|x_t\|_1\le2L\mu_t .
\]
Applying \(K\) to the physical update gives the other side of the comparison,
\[
 r_{t+1}=\tfrac12r_t+\tfrac12\phi_t(0)-\mu_t/\sqrt n
 \ge\tfrac12r_t+1-\mu_t/\sqrt n .
\]
This recurrence already appears in the frozen R296 marked-mean draft. R298 obtains a stronger bound by summing it over the full horizon. Starting from \(r_0=0\), the forcing contributes at least \(2(b-2)\) to \(\sum_{t<b}r_t\), and each previous \(\mu_s/\sqrt n\) has total geometric weight at most \(2\). Consequently
\[
 (L+n^{-1/2})\sum_{t<b}\mu_t\ge b-2.
\]
Cauchy–Schwarz and \(2n=q-1\) now give
\[
 \sum_{t<b}\mu_t^2
 \ge \frac{\sqrt q-1}{2(\sqrt q+1)}\,\frac{(b-2)^2}{b}.
\]
Substitution in (1) proves the stronger, joint form of the reported bound,
\[
 \boxed{E_b+V_b\le
 2b-\frac{\sqrt q-1}{\sqrt q+1}\frac{(b-2)^2}{b}
 \le b+4+\frac{2b}{\sqrt q+1}.} \tag{4}
\]
This includes the smallest admissible field \(q=5\). At the specified horizon the last summand tends to zero as \(q\to\infty\). **The improvement is quantitative:** the leading upper coefficient falls from \(8T\) to \(4T\). The lower bound on \(\sum\mu_t^2\) has leading coefficient \(1/2\) per time step, whereas (3) requires coefficient one up to a total \(O(\sqrt T)\) loss.

## What fails at the first iterate

The proposed shortcut \(r_t\le2\mu_t\) would replace \(L\) by one in the summed comparison. It would imply
\[
 \sum_{t<b}\mu_t^2\ge\frac{(b-2)^2}{b(1+n^{-1/2})^2}.
\]
Its deficit from \(b\) is at most \(4+2b/\sqrt n\), uniformly bounded at this horizon. Thus it really would suffice for (3).

At \(t=1\), however, \(x_1=k\) and \(r_1=(K^2e_0)(0)=1-1/n\). The marked activation changes \(\|k\|_1/\sqrt n\) in \(2\mu_1\) by exactly \((\sqrt{k_0^2+4}-|k_0|)/\sqrt n\), between zero and \(2/\sqrt n\). For \(\lambda_i=nk_i/\epsilon\), the two normalized Jacobi lifts at each nontrivial quotient character are conjugates. Their common real part is \(\lambda_i/\sqrt q\). Counting both lifts equally and discarding the single exceptional quotient site at weight \(1/n\), the frozen one-character equidistribution theorem gives the circle average of \(|\cos\theta|\), namely \(2/\pi\). Therefore, as \(q\) grows through admissible prime powers,
\[
 2\mu_1\longrightarrow\frac{2\sqrt2}{\pi},\qquad
 r_1-2\mu_1\longrightarrow1-\frac{2\sqrt2}{\pi}>0. \tag{5}
\]
This rules out the pointwise shortcut on both sides even with a uniform additive \(o(1)\) allowance. A single time contributes only \(O(1)\) to the deficit in (3). The obstruction gives no lower bound on how often such a loss occurs or on the terminal ratio \(E_b/\sqrt T\).

## Replay evidence

I ran the frozen R298 checker in its default and `--interval` modes with `/Users/lyuyuwei/Paley/.venv/bin/python -B`. Both exited successfully.

**Exact field arithmetic.** I independently enumerated the multiplicative cycles and classified \(1-g_*^{2i}\) by square membership for all 15 distinct field orders in the two replays. All **144,854 symbol entries** matched. At each order I checked evenness, the unique zero, \(\sum s=-1\), and \(\sum s^2=n-1\) for the ordinary symbol. These give the stated \(k_0\) and \(r_1\) exactly on both sides.

**Binary64 trajectories.** The first four controls reproduced as follows. Direct evolution on the opposite side and transport of the mark to \(n/2\) passed the checker's \(10^{-12}\) terminal-vector tolerance.

| Physical control | \(n\) | \(T\) | \(b\) | \(E_b\) | \(E_b/\sqrt T\) |
|---|---:|---:|---:|---:|---:|
| \(10009\), ordinary prime | 5004 | 18 | 72 | 5.4625507627 | 1.2875355623 |
| \(103^2\), reverse square | 5304 | 18 | 72 | 12.7222232832 | 2.9986567851 |
| \(10009\), reverse prime | 5004 | 18 | 72 | 5.4625507627 | 1.2875355623 |
| \(103^2\), ordinary square | 5304 | 18 | 72 | 12.7222232832 | 2.9986567851 |

The larger pair \(100049,317^2\) gave ratios \(0.9288307715,2.7258151101\) at \(T=37\). The small orders \(5,13,3^2,5^2\) gave \(0.7069266256,1.7764820455,1.0610533569,2.1452458182\). The extension orders \(3^4,5^3,3^6,3^8,3^{10}\) gave \(3.4435582101,2.2469508974,3.0386080883,2.8686964212,2.7357194440\). These are finite floating-point diagnostics.

**Outward intervals for the exact zero-start orbit.** All five 768-bit Arb/Acb fixtures passed. The displayed intervals below enclose the replayed balls.

| Field and directly replayed sides | \(n,T,b\) | \(E_b/\sqrt T\) | \(r_1-2\mu_1\) |
|---|---|---:|---:|
| \(1009\), both | \(504,8,32\) | \((1.77446,1.77448)\) | \((0.01379,0.01380)\) |
| \(31^2\), both | \(480,8,32\) | \((3.05869,3.05871)\) | \((0.01209,0.01210)\) |
| \(3^4\), ordinary | \(40,4,16\) | \((3.44355,3.44357)\) | \((-0.22746,-0.22745)\) |

The first two fields give rigorous finite violations of the pointwise shortcut. The \(3^4\) fixture has the opposite first-step sign and supplies a different conclusion: **any field-uniform terminal constant must exceed \(3.44355\)**.

One checker detail matters. The supplied binary64 assertion for (4) tests \(E_b\) alone. I separately propagated all five interval fixtures, checked the one-step energy and marked-column recurrence residuals at every step, and tested (4) with **\(E_b+V_b\)**. All passed. The three distinct joint values were approximately \(6.67154193999\), \(10.4495619920\), and \(8.61930702170\), respectively.

## Effect on the R297 reduction and original R287 (7)

R297's structured receiver argument forces a **lower** bound on exterior work when the restriction has an appropriate support or weighted affine margin. Excluding such a restriction requires an independently proved upper bound on that same signed work. R298 supplies neither that upper bound nor a structural premise for general receivers. The R296 closed bad-mass estimate \(O_\eta((\delta\varepsilon M)^{-2})\), the complementary substitution cost \(O_{\eta,\varepsilon}(M^{-1}+1/\log(2+M))\), and the missing positive cofinal translated-pair margin all retain their audited status.

Original R287 (7) still requires
\[
 \limsup_{M\to\infty}\limsup_{p\to\infty\ {\rm qualifying}}
 \frac{\left[U_{\mathcal R}-V_{\mathcal R}
 +\int_{\mathcal C} b_{d(y)}(y)\,dy-P_M^*\right]_+}{T^{1/4}}=0 .
\]
The inner limit uses qualifying ordinary primes at sufficiently large fixed \(M\), the critical energy window, and a decision-scale hinge with the original visit conditions. Both crossing orientations use the original height-sorted matches, including zero-height partners. The quotient contribution is signed, and \(P_M^*=\sum_S v_i\pi_i\) is the full receiver price. I also reran the original R287 checker. Its **eight records matched the frozen JSONL byte for byte**, SHA-256 `acc8938b6b37e95779ced21da87b3b82841bb9857d13eca674c7903ce24fa956`.

Even a proof of (3) would allow \(E_b\asymp\sqrt T\) on the critical branch. It would close the growing-energy branch on both sides while paying no fixed fraction of (7). The side symmetry applies to the cold energy. The signed reverse-square score and its activity, pre-\(3T\) drift, and first-rectangle premises remain unverified.

**Audit judgment.** The integrated marked-column estimate (4) is a genuine improvement in the unconditional bound. Equation (3) is an equivalent formulation of the open target using the controlled kinetic loss. Equation (5) is an obstruction to one sufficient route. R298 establishes no new coupling among the original signed crossing terms and their price. The ordinary prime theta limit remains open. This mathematical assessment assigns no dispatch chronology or round acceptance.
