# Cold terminal energy on finite fields, round 298

The field-uniform bound $E_{4T}\le C\sqrt T$ remains open. The marked column gives an explicit upper bound of order $T$ on every admitted field. The first missing estimate is a lower bound on the time average of the squared activation mean. A pointwise way to obtain it already fails at the first nonzero cold iterate.

## Physical orbit and first four controls

Let $q=p^h\equiv1\pmod4$ be an odd prime power, $h\ge1$, $n=(q-1)/2$, and let $g_*$ generate $\mathbb F_q^\times$. The symbols are indexed by $Q=(\mathbb F_q^\times)^2$. On the physical sites $\widehat Q\simeq\mathbb Z/n$, use the full counting norm and the unitary DFT $F$. The real circulant is

$$
 K_\epsilon=F^*\operatorname{diag}\big(\epsilon\chi_q(1-g_*^{2k})\big)_{k\bmod n}F,
 \qquad \epsilon\in\{+1,-1\}.
$$

The quadratic character is zero at zero. The symbol is even since $-1$ and $g_*^{2k}$ are squares. For $j=\mathbf1/\sqrt n$, $K_\epsilon j=0$ and $K_\epsilon^2=I-jj^*$. Both sides use the original unit weight at physical index zero, $w_i=\mathbf1_{i=0}$. With $K=K_\epsilon$ set

$$
 x_0=0,\qquad \phi_i(x)=\sqrt{x_i^2+4w_i},\qquad
 x_{t+1}=\tfrac12(x_t+K\phi(x_t)),\qquad E_t=\sum_i x_t(i)^2 .
$$

At time $t$ the bulk activation is exactly $|x_t(i)|$, and the marked activation is $\sqrt{x_t(0)^2+4}$. Take $T=\lceil n^{1/3}\rceil$, $b=4T$. The requested $C$ must be independent of characteristic, extension degree and side. The argument below uses only this cold orbit.

| First bounded binary64 checks | $n$ | $T$ | $b$ | $E_b$ | $E_b/\sqrt T$ |
|---|---:|---:|---:|---:|---:|
| $10009$, ordinary prime | 5004 | 18 | 72 | 5.462551 | 1.287536 |
| $103^2$, reverse square | 5304 | 18 | 72 | 12.722223 | 2.998657 |
| $10009$, reverse prime | 5004 | 18 | 72 | 5.462551 | 1.287536 |
| $103^2$, ordinary square | 5304 | 18 | 72 | 12.722223 | 2.998657 |

These are finite diagnostics. **The equality between sides is exact at every time.** Induction from zero using $\phi(-x)=\phi(x)$ gives $x_t^-=-x_t^+$. The marked value of $\phi$ stays positive on both sides. Translating the single mark translates the entire orbit by circulancy, so a shifted indexing convention gives the same energy after transporting the mark. Changing the square generator permutes sites by a unit modulo $n$ and fixes the zero mark. The signed first-gate observable has no corresponding energy symmetry.

## An exact criterion involving a single time average

Write $\phi_t=\phi(x_t)$, $\mu_t=\langle j,\phi_t\rangle/2$, $\delta_t=x_{t+1}-x_t$, and $V_b=\sum_{t<b}\|\delta_t\|^2$, with time sums starting at zero. Since $\|\phi_t\|^2=E_t+4$, $\|K\phi_t\|^2=E_t+4-4\mu_t^2$. The parallelogram identity at the midpoint gives

$$
 E_{t+1}-E_t=2-2\mu_t^2-\|\delta_t\|^2,\qquad
 E_b+V_b=2\left(b-\sum_{t<b}\mu_t^2\right).                       \tag{1}
$$

In particular $E_t\le 2t$. The total kinetic term is already bounded at the requested scale, without a terminal-energy hypothesis. Here is a finite-horizon version of the cold lag argument. For $A(x)=(x+K\phi(x))/2$, the map $2A-I$ is nonexpansive by the coordinatewise Lipschitz bound for $\phi$ and contraction of $K$. Thus
$\|Au-Av\|^2+\|(A-I)u-(A-I)v\|^2\le\|u-v\|^2$. Comparing iterates $\ell$ steps apart and telescoping gives

$$
 \sum_{t=0}^{b-\ell-1}\|\delta_{t+\ell}-\delta_t\|^2
 \le E_\ell\le 2\ell,\qquad
 \|x_{s+\ell}-x_s\|\le\sqrt{2\ell}.
$$

Take consecutive full blocks of $h=\lceil\sqrt b\rceil$ increments, with one possible shorter remainder. The mean increment on a full block contributes at most $2$ to its sum of squares by the displacement bound. The within-block variance is $h^{-1}$ times the sum of squared differences over unordered pairs. Summing full blocks and using the lag bound once per lag costs at most $h^{-1}\sum_{\ell=1}^{h-1}2\ell=h-1$. Each remainder increment has norm at most $\|\delta_0\|=\|Ke_0\|\le1$ by nonexpansivity. Hence

$$
 V_b\le 2b/h+2(h-1)\le 4\sqrt b=8\sqrt T .                         \tag{2}
$$

The midpoint identity and the lag loss have earlier proofs in the repository. This calculation makes their combined error explicit at the original horizon. [Energy identity](gpt-independent-audit-263.md) · [Cold lag budget](gpt-independent-audit-276.md)

**First unpaid inequality.** The field-uniform target is equivalent to the existence of an absolute $A_0$ such that

$$
 \boxed{\displaystyle\sum_{t=0}^{4T-1}\mu_t^2\ \ge\ 4T-A_0\sqrt T.} \tag{3}
$$

Indeed (3) implies $E_b\le 2A_0\sqrt T$ by (1). Conversely $E_b\le C\sqrt T$ implies (3) with $A_0=(C+8)/2$. This uses the signed time sum of $1-\mu_t^2$ as it stands, allowing times with $\mu_t>1$.

## What the marked column proves uniformly

Let $k=Ke_0$, $r_t=(Kx_t)(0)$ and $L=\sqrt{q/n}$. The two-lift Jacobi bound is $|k_i|\le\sqrt q/n=L/\sqrt n$ on either side. Indeed $n k_i$ up to the side sign is the half-sum of $J(\alpha,\chi_q)$ and $J(\alpha\chi_q,\chi_q)$ over the two lifts of the quotient character. The nondegenerate terms have modulus $\sqrt q$. Both exceptional sums at the trivial quotient character equal $-1$. This includes $k_0=-\epsilon/n$. Therefore $r_t\le2L\mu_t$ by $|x_t|\le\phi_t$. [Field-general entry and exceptional characters](gpt-independent-affine-coset-review-297.md)

Applying $K$ to the true update and keeping its missing constant mode gives

$$
 r_{t+1}=\tfrac12r_t+\tfrac12\phi_t(0)-\mu_t/\sqrt n
       \ge\tfrac12r_t+1-\mu_t/\sqrt n .
$$

Starting with $r_0=0$, the lower bound at time $t$ is $2(1-2^{-t})-n^{-1/2}\sum_{s<t}2^{-(t-1-s)}\mu_s$. The geometric coefficients of each nonnegative $\mu_s$ sum to at most $2$ over $t<b$. Summing, using $\sum_{t<b}2^{-t}\le2$, and comparing to the upper bound yields

$$
 (L+n^{-1/2})\sum_{t<b}\mu_t\ge b-2.
$$

This is a time-integrated use of the [marked-column recurrence](../coordination/drafts/round-296-full-marked-mean-energy-boundary.md). Cauchy–Schwarz, (1), and $2n=q-1$ give the unconditional rate proved here, including the small orders:

$$
 \boxed{\displaystyle
 E_b+V_b\le 2b-\frac{\sqrt q-1}{\sqrt q+1}\,\frac{(b-2)^2}{b}
 \le b+4+\frac{2b}{\sqrt q+1}.}                                    \tag{4}
$$

In particular $E_{4T}\le4T+4+8T/(\sqrt q+1)$, whose last summand tends to zero as the field order grows. This improves the $8T$ energy bound. The exponent is still one. The coefficient of $b$ in the resulting lower bound on $\sum\mu_t^2$ tends to $1/2$. Equation (3) requires coefficient one with additive loss $O(\sqrt T)$.

## A pointwise strengthening fails on the true orbit

In the same recurrence argument, replacing $r_t\le2L\mu_t$ by $r_t\le2\mu_t$ at every time would give $\sum_{t<b}\mu_t\ge(b-2)/(1+n^{-1/2})$. That would be more than sufficient for (3). The replacement is false on both sides, including along arbitrarily large admissible fields.

At $t=1$, $x_1=k$ and $r_1=1-1/n$ exactly. Let $\lambda_i=n k_i/\epsilon$. The difference between $2\mu_1$ and $\|k\|_1/\sqrt n$ is the marked correction $(\sqrt{k_0^2+4}-|k_0|)/\sqrt n$, between $0$ and $2/\sqrt n$. For a nontrivial quotient character the two Jacobi lifts are conjugate, so $\lambda_i/\sqrt q$ is their common real part after normalization. The one-character angular equidistribution theorem gives the limiting mean of $|\lambda_i|/\sqrt q$ as the circle average of $|\cos\theta|$, namely $2/\pi$. Both lifts are counted equally, and the exceptional quotient site has weight $1/n$. This is the fixed single-column law already used over finite fields in the repository. [Two-lift formula and equidistribution input](critical-sets.md#repeated-differences-are-necessary) · [Finite-field theorem scope](native-claude-audit-199.md)

$$
 2\mu_1=\sqrt{q/n}\,\frac1n\sum_i\frac{|\lambda_i|}{\sqrt q}
            +O(n^{-1/2})\ \longrightarrow\ \frac{2\sqrt2}{\pi},\qquad
 r_1-2\mu_1\ \longrightarrow\ 1-\frac{2\sqrt2}{\pi}>0.              \tag{5}
$$

The absolute marked-correction error in this formula is at most $2/\sqrt n$. The limiting gap refutes the unit-coefficient pointwise bound even with a field-uniform additive $o(1)$ error. It occurs at a single time. It costs only a bounded amount in the time sum and leaves (3) open.

## Finite evidence and bounded replay

The checker constructs the signs by exact field arithmetic. The prime and quadratic fixtures use the repository's generator and quadratic norm routines. The additional extension fixtures use Euler's criterion in FLINT after checking the generator order against every prime divisor of $q-1$. The two sides are evolved directly. The binary64 path checks the energy identity, (2), (4), the side negation and, on the first four rows, the translate with mark at $n/2$.

- **Binary64 diagnostics.** The larger matched pair gives $E_b/\sqrt T=0.928831$ at $100049$ and $2.725815$ at $317^2$, both with $T=37$. The examples $3^4,5^3,3^6,3^8,3^{10}$ cover proper subfield and odd-extension cases with respective ratios $3.443558,2.246951,3.038608,2.868696,2.735719$. These samples supply neither a uniform cap nor a diverging sequence.
- **Outward intervals for the exact orbit.** A separate 768-bit Arb/Acb run propagates the full DFT, real activation and midpoint directly from zero, independent of the binary64 iterate. At $1009$ and $31^2$ on both sides, $T=8$ and $b=32$. The energy ratios lie respectively in $(1.77446,1.77448)$ and $(3.05869,3.05871)$. The first-step gaps in (5) lie in $(0.01379,0.01380)$ and $(0.01209,0.01210)$. At $3^4$, $n=40,T=4,b=16$, the ratio lies in $(3.44355,3.44357)$. Consequently any constant covering every field must exceed $3.44355$.
- **Analytic and model evidence.** Identities (1) and the two side/mark symmetries are exact. Bounds (2), (4) and the obstruction (5) are analytic. All numerical rows above use physical finite-field operators. No surrogate model enters the conclusions.

Run from the repository root. The first command ends at the listed bounded fields. The second runs five interval fixtures.

~~~sh
.venv/bin/python -B research/paley-298-finite-field-cold-terminal-energy-check.py
.venv/bin/python -B research/paley-298-finite-field-cold-terminal-energy-check.py --interval
~~~

## Verdict

1. **Keep the growing-energy branch open.** For all odd prime powers $q\equiv1\pmod4$, both signs, the unit mark and zero bulk, (4) is the best field-uniform rate obtained here at $b=4\lceil n^{1/3}\rceil$. It is $O(T)$. The remaining estimate is exactly (3). A proof on the ordinary side of every field would also close the reverse-square growing-energy branch by the exact side symmetry. The interval lower bound on $C$ and the pointwise obstruction (5) do not decide whether such a $C$ exists.
2. **Retain the critical comparison.** A bound $E_b\le C\sqrt T$ allows $E_b\asymp\sqrt T$ on either side. The original R287 (7) still asks for $\limsup_{M\to\infty}\limsup_{p\to\infty\ {\rm qualifying}}[U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}(y)\,dy-P_M^*]_+/T^{1/4}=0$ on the specified ordinary prime class, with the full price and signed terms. The branch bound would make no first-gate payment there. The growing-energy question imposes none of the critical energy, hinge, visit or structured-support premises of that comparison. Reverse-square (7) has its separate unchecked hypotheses. [Original comparison](gpt-signed-high-component-crossings-287.md) · [R297 checkpoint](../coordination/checkpoints/round-297.md)
3. **Stop at the terminal-energy question.** The main conjecture $\vartheta(\overline H_p)/\sqrt{(p-1)/2}\to1$ through primes $p\equiv1\pmod4$ remains open. This local investigator assessment records no round acceptance. [Mission](../coordination/round-297.json) · [Latest scoped acceptance used](round-297-acceptance.json)
