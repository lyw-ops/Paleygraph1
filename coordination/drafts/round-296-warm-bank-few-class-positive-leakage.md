# Few-class warm endpoints must leak onto sufficiently many positive frequencies

Use the genuine R294–R295 warm bank, the original exact-order probes, both signed endpoint clocks and the full pooled price. The existing endpoint reduction uses the actual negative quotient depth \(v\ge0\) on a grid of order \(e\mid n\), in orthonormal class coordinates. At the true endpoints its whole-grid positive-sector norm is \(O(N^{1/4}+\sqrt G)\), with \(N=T^{1/4}\), \(G=\log(2+T)\). The argument below excludes a class of concentrated endpoint profiles using only a positive sign count on a coarser grid. It awaits independent review. [Original signed endpoint reduction](round-296-warm-bank-sparse-negative-endpoints.md) · [Original joint comparison](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## A discrete lower bound on any set of sampled frequencies

Let \(F(u)=\sum_{i=1}^s a_i\exp(2\pi i c_i u/q)\) on \(\mathbb Z/q\), with one distinguished nonzero atom \(a_1\). Let \(J\subseteq\mathbb Z/q\) have density \(\rho>0\). For \(s\ge2\), define \(\rho_0=\rho/2\), \(\rho_{j+1}=\rho_j^2/2\) and suppose the additive order of each \(c_i-c_1\), \(i\ne1\), is at least \(4/\rho_{s-2}\). Then
\[
 \boxed{\quad
 \left(\frac1q\sum_{u\in J}|F(u)|^2\right)^{1/2}
 \ge K_s(\rho)|a_1|,\qquad
 K_s(\rho)=\sqrt{\rho/2}\prod_{j=0}^{s-2}(\rho_j/4).
 \quad}                                                            \tag{1}
\]
For one atom take \(K_1=\sqrt\rho\). Only the orders relative to the distinguished atom matter. The frequency set may depend arbitrarily on the coefficients and supports.

To prove (1), put \(B^2=q^{-1}\sum_{J}|F|^2\). At least half of \(J\) has \(|F|\le B\sqrt{2/\rho}\). In one elimination step let \(E\) be the current small-value set, of actual density \(\delta\ge\rho_j\), and remove the last remaining atom \(c_i\ne c_1\). For a uniform shift \(t\), the mean density of \(E\cap(E-t)\) is \(\delta^2\). At most \(\rho_j/4+1/\operatorname{ord}(c_1-c_i)\le\rho_j/2\) of shifts have \(|\exp(2\pi i(c_1-c_i)t/q)-1|<\rho_j/2\). This uses \(|\exp(2\pi i x)-1|\ge4\|x\|_{\mathbb R/\mathbb Z}\) and counts equally spaced points on the root circle. Such shifts lose at most \(\rho_j\delta/2\) from the overlap average. Some remaining shift thus has overlap density at least \(\delta^2/2\ge\rho_{j+1}\) and changes the distinguished atom's factor by at least \(\rho_j/2\). Replace the polynomial by \(F(u+t)-\exp(2\pi i c_i t/q)F(u)\) on that overlap. This kills the indicated atom and at most doubles the small-value bound. Iterating leaves a single exponential, which proves (1). No equidistribution assumption on the character signs is used.

## Apply the bound to a genuine coarser grid

Let \(v_{\mathrm{core}}\) keep at most \(s\) class coordinates of the actual endpoint depth and put \(R=\|v-v_{\mathrm{core}}\|\). Choose \(d\mid e\), put \(q=e/d\), and group the core positions modulo \(q\), **summing** their nonnegative amplitudes. On the frequencies \(u=d k\) of the original grid, this is exactly the original core transform. Take \(J=\{k:\chi_p(1-\zeta_q^k)=1\}\), where \(\zeta_q\) is the genuine quotient generator, and write \(\rho=|J|/q\). If the distinguished merged atom meets the separation hypothesis of (1) from the other merged atoms, then
\[
 \|P_e^-v\|\le\|v\|
 \le R+\frac{\sqrt{ds}}{K_s(\rho)}\big(\|P_+^{\rm grid}v\|+R\big).        \tag{2}
\]
Here one may use the number of merged atoms in the exponent of \(K_s\), with \(s\) still bounding the original support in the prefactor. The factor \(\sqrt d\) converts the coarser unitary Parseval normalization to the original grid. Choose as distinguished atom any merged class containing a largest original core atom. Its coefficient is at least \(\|v_{\rm core}\|/\sqrt s\) by nonnegativity. The full positive-sector norm on the original grid upper bounds the norm on \(J\), with a contraction error at most \(R\) for the outside depth. This proves (2).

For fixed \(s\), if \(d=T^{o(1)}\), \(\rho\ge T^{-o(1)}\), and \(R=O(NT^{-\eta})\) for any fixed \(\eta>0\), the factors in (2) are subpower. Thus the original signed endpoint contribution is subcritical over any such collection of orders satisfying the separation test. The conclusion uses the actual aggregate probe norm and the subpower order count. It applies separately to each endpoint, keeping its original time sign. [Actual endpoint defect and probe bounds](round-296-warm-bank-sparse-negative-endpoints.md#replace-endpoint-activations-by-the-negative-part-of-the-class-state)

The same inference allows a growing number of atoms when \(2^s(1+\log(1/\rho))=o(\log T)\). This follows from the explicit formula \(\rho_j=2(\rho/4)^{2^j}\), which makes the separation requirement and the inverse lower factor subpower under that condition. For fixed positive frequency density this admits, for example, \(s\le (1-\varepsilon)\log_2\log T\) with fixed \(\varepsilon>0\).

For instance, on a genuine retained even order \(e=2q\) with \(q\) odd, take \(d=2\) and merge opposite pairs. The genuine identity \(\chi_p(1-x^2)=\chi_p(1-x)\chi_p(1+x)\) on the subgroup of size \(q\) bounds the count of negative exact-order-\(e\) signs by twice the positive count on \(q\). The original negative multiplicity cutoff thus gives \(\rho\ge T^{-o(1)}\). A fixed number of merged pairs, with polynomially small depth outside the core and with polynomially growing additive orders relative to the distinguished pair, has a subcritical signed contribution. This mechanism estimates the entire endpoint depth on this branch. [Exact-order count and opposite-class relation](round-295-warm-bank-coarser-divisor-payment.md#a-separate-arithmetic-constraint-on-opposite-class-pairs)

## A uniform fixed-core bound on grids with a large two-part

For every fixed \(s\) there are constants \(D_s,C_s<\infty\) such that for any even \(e\mid n\) with \(2^{v_2(e)}>D_s\) and any nonnegative \(v\),
\[
 \|v\|\le C_s\big(\|P_+^{\rm grid}v\|+\|v-v_{\rm core}\|\big)           \tag{3}
\]
for any core of size at most \(s\). Here is a finite choice of the constants. Take \(B_s=\binom{s}{2}\) and let \(R_s\ge2\) bound the order requirement of (1) for \(\rho\ge1/8\) and at most \(s\) atoms. For \(s=1\), take \(d=1\) directly. Otherwise choose \(L_0=2\), \(L_{j+1}=(R_s+1)L_j^{B_s}\) through \(j=B_s\). Among the \(B_s+1\) gaps \((L_j,L_{j+1}]\) one contains no pair-difference order from the core. Let \(d\) be the least common multiple of the pair orders at most \(L_j\), or one if none. Then \(d\mid e\) and \(d\le L_j^{B_s}\). On reduction modulo \(q=e/d\) all those short differences disappear. Every other difference that remains has order at least its old order divided by \(d\), hence above \(R_s\). Take \(D_s=L_{B_s}^{B_s}\) for \(s\ge2\), with an enlargement if needed to have \(q\ge4\). In fact \(q\) is even when the two-part of \(e\) exceeds \(D_s\); if \(q=2\) there is only one merged atom by the separation, and one may instead impose \(2^{v_2(e)}>4D_s\) by enlarging the constant.

On any even genuine subgroup of size \(q\ge4\), pairing \(x,-x\) gives at least \(q/4-1/2\ge q/8\) positive signs. For each pair other than \(\{1,-1\}\), either one factor has positive sign or its distinct square does. Thus (2) applies with \(d\) bounded in terms of \(s\) and a fixed positive density, proving (3). For a collection of actual orders from this branch with fixed-size cores, it suffices that their total squared outside depth is \(o(N^2)\). The genuine endpoint positive-sector bounds already sum to \(o(N^2)\) over the subpower number of orders. This removes a polynomial tail rate from the branch with bounded core size and sufficiently large two-part. The endpoint work on other orders and the full signed first-gate comparison remain open.

## Finite replay

On the genuine symbol at \(p=65537\), a prescribed nonnegative four-class profile on the grid of order 1024 merges to three atoms on order 512. The coarser grid has 259 positive frequencies. The 1024-bit Arb replay checks the exact Fourier restriction, then performs two shift eliminations with overlap sizes 104 and 48. The measured sampled norm is about \(0.436868\), with the explicit lower certificate about \(0.000127151\). The profile is a prescribed finite input on a genuine symbol. The same replay separately verifies the folded positive energy and primitive sign count on the actual warm endpoint depths at \(p=181\), from order 18 to order 9 on the illustrative clocks 1 and 17. These checks concern the arithmetic and the actual folding identities at finite orders. [Replay script](round-296-warm-bank-few-class-positive-leakage-check.py)
