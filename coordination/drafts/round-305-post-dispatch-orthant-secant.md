# R305 post-dispatch candidate · fixed-width common-penalty chord difference

Registered from a post-dispatch message of session 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5. The arguments, computations and intervals below are all as reported by the submission; they have not been replayed by the generation-46 coordinator side, have not entered the R305 frozen inputs, the two-line independent review or the limited acceptance, and there is no new dispatch.

## Relation to the existing routes

The early formulas (1)–(3) already give, at \(r=\eta\), the root-one positive-orthant quadratic program for \(B_\sigma(1)\), the KKT complementarity and the reciprocal pairing. The damped fixed point and (8)–(9) are also already given, and they allow any two independent root-one nonnegative trial rows to bracket the regularized objective value through two Parseval computations. Round 9 (1)–(8) already writes the fixed-width optimal row as the sum of the squared mean and the total energy of the two sectors, and tracks the signed chord difference and the total energy along the original reciprocal penalty path \(r,r^{-1}\). [Reciprocal quadratic regularization](../../research/quadratic-theta.md) · [The reciprocal quadratic path](../../research/parallel-quadratic-limit-9.md)

R227 has reviewed the damped energy equivalence at the original width \(b=4T\). R232 has reviewed the mass variation as the original width varies. R219 has reviewed the theta-optimal pair corresponding to the undamped fixed point. [R227](../../research/round-227-acceptance.json) · [R232](../../research/round-232-acceptance.json) · [R219](../../research/gpt-isolated-audit-219.md)

The candidate newly added this time is restricted to fixing the R303 value \(\eta=1/h\) and scaling the two non-constant penalty terms by the same \(\alpha\). It proposes to use \(F_\sigma(1)-F_\sigma(1/2)\) or \(F_+(2)F_-(2)-1\) to measure the total energy of the two sectors directly. What remains to be advanced is the same R303 obligation \(M_h=o(L^2)\). The specific gap is to construct, on true primes, feasible rows that meet the doubled-penalty product budget \(1+o(L^2/h)\).

## Candidate equivalence

Under the true zero start, the unit soft mark, the zero bulk floor and the counting norm, fix \(h=\lceil T^{3/4}L\rceil\), \(L=\tfrac12\log(2+T)\), \(\rho=1-1/h\), \(\kappa=2/\rho-1\). Take the unmasked, genuinely nonlinear damped point \(V=K\Phi(V)/\kappa\); it is proposed to obtain \(\|V\|^2\asymp M_h\) from [R303 §2](../../research/gpt-review-abel-sign-cone-303.md#2-projected-fixed-point-and-exterior-normal--proved), taken with the full center space and zero normal. Let \(J=jj^*\), \(P_\pm=(I-J\pm K)/2\), \(D_\sigma=\eta P_\sigma+\eta^{-1}P_{-\sigma}\), and define
\[
 B_\sigma(\alpha)=J+\alpha D_\sigma,\qquad
 F_\sigma(\alpha)=\min_{u\ge0,\ u_0=1}\langle u,B_\sigma(\alpha)u\rangle .
\]
Continue to use the existing fixed-width KKT representation. \(U^\pm=(\Phi(V)\pm V)/2\) are nonnegative, complementary off the root, with root product 1, and \(U^-=B_+(1)U^+\). After normalization by the root, \(u_1=U^+/U_0^+\) is the strictly convex minimizer on the positive orthant, and \(F_+(1)=(B_+(1)u_1)_0\asymp1\); the two sides are analogous. The energy candidate is \((1-\eta)^2\|u_1\|_{D_+}^2/(\eta F_+(1))\). Comparing optimality at the two penalty coefficients, it is proposed to obtain
\[
 \tfrac12\|u_1\|_{D_\sigma}^2
 \le F_\sigma(1)-F_\sigma(1/2)
 \le 2\|u_1\|_{D_\sigma}^2 .
\]
For positive definite \(B\), nonnegative root-one \(u,v\) satisfy \(\langle u,v\rangle\ge1\). The submission uses KKT to get equality for \(v=Bu/c(B)\), where \(c(B)=\min_{u\ge0,u_0=1}u^\top Bu\), hence \(c(B)c(B^{-1})=1\). Since \(B_\sigma(\alpha)^{-1}=B_{-\sigma}(1/\alpha)\), this gives the candidate \(F_+(2)F_-(2)-1\asymp M_h/h\). The proposed task is to construct two nonnegative root-one feasible rows, which need not be \(B\)-images of each other and need not have the actual Abel mask or VI support, such that the product of their respective \(B_\pm(2)\) objectives is at most \(1+o(L^2/h)\). The equivalence, the uniformity of the constants in the width, and any feasible construction on true primes still await independent review.

## Finite report and the discrimination boundary

\(h[F_\sigma(1)-F_\sigma(1/2)]/L^2\) for four same-width pairs (each cell: positive side / opposite side):

| True prime / true square | True prime | True square |
|---|---:|---:|
| \(1009/31^2\) | 1.42236 / 1.36689 | 1.37134 / 1.47231 |
| \(10193/103^2\) | 1.22511 / 1.24335 | 1.25906 / 1.29409 |
| \(100049/317^2\) | .99336 / 1.00350 | 1.06767 / 1.05768 |
| \(1032193/1009^2\) | .77386 / .77027 | .86234 / .83920 |

The submission states that for the 16 cells the binary64 fixed-point residual divided by the contraction margin is less than \(3.5\cdot10^{-11}\), and that it cross-checked complementarity, root normalization, the actual \(M_h\) and the secant. For the smallest same-width pair it additionally reports 160-bit outward results: for \(1009\) the two sides are \(1.4223593848451\pm7.46\cdot10^{-14}\), \(1.3668914160603\pm5.13\cdot10^{-14}\); for \(31^2\) the two sides are \(1.3713422478150\pm4.27\cdot10^{-14}\), \(1.4723147791503\pm2.66\cdot10^{-14}\). This is the submitter's interval report on the trial-point residuals and the exact radical expressions, not a certificate that has been collected. This finite ordering does not support a simple threshold separation applied uniformly to the one-sided readings, nor does it decide asymptotic truth or falsity. What is worth distinguishing in follow-up work is whether there is an independently constructible pair of positive rows or an effective-constant mechanism, rather than adding more readings of the same kind.

## Construction limits for sparse projected columns (pending review)

A submission from the same session gives the following limits. Let \(q\to\infty\) along qualifying true-prime or true-square fields, keeping the R303 width \(h\), \(n=(q-1)/2\) and the counting norm. For either side \(\sigma\), let \(P=I-J\), and consider rows with \(u\ge0\), \(u_0=1\), \(\langle u,B_\sigma(2)u\rangle=O(1)\), and
\[
 u=a j+(P+\sigma K)g+e,\qquad e\perp j,\qquad \|e\|_2=O(h^{-1/2}).
\]
\(g\) may take arbitrary real coefficients, and \(e\) is allowed to be signed and may have full support. The submission first uses a degree-four tilt to obtain the single-row lower bound \(32/25-o(1)\) when \(|\operatorname{supp}g|\le(\log q)/6\). It later extends the support range to \(|\operatorname{supp}g|\le(\log_2 q)/4\), and at the same time gives \(a\ge\sqrt2-o(1)\) and the single-row objective lower bound \(2-o(1)\). The single root column paired with a constant attains the limit \(2\). When both sides use this class, the best product tends to \(4\).

The strengthened version first uses a degree-one tilt at all centers, obtaining \(\|g\|_1=O(1)\). Within the above support range, the tilted mean satisfies \(G\gtrsim q^{-1/4}\), and the correction error \(\|e\|_2/\sqrt G\lesssim L^{-1/2}\), controlled through \(W^2\le W\), tends to zero. Then a tilt of arbitrary fixed degree \(k\) is taken at the root center only; the independent-angle main terms at the other centers are zero, and the moment error is counted in terms of \(\|g\|_1\). From this the submission obtains \(\liminf a\ge\sqrt2\,k/(k+1)\). Using the root tilt alone also gives a version with no restriction on the support. Under the same correction budget, \(\|g\|_1=o(\sqrt n)\) already implies \(\liminf a\ge\sqrt2\). Hence the target mean \(a\le 1+o(1)\) requires the total variation of the coefficients to be at least of order \(\sqrt n\).

The quantitative joint angle moments of R199 and the signed corner tilt of R226 are existing tools. The \(\sqrt n\) variation conclusion of R226 concerns the actual contact sources and an additional fast-branch condition. Here the submission concerns pure Paley projected columns and any signed small correction allowed by the actual logarithmic width, and it applies to both kinds of field. The product gap constrains only these constructions. [R199 quantitative angle moments](../../research/native-claude-audit-199.md#a-growth-rate-from-theorem-96-auditors-addition-c1) · [R226 weighted corner estimate](../../research/gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns)

## Dense marked-column truncation trial (pending replay)

The same session tested the following subspace on four same-width pairs of fields. For each side \(\sigma\), write \(k=Ke_0\). Take \(e_0\) and 21 vectors which on the non-root coordinates are respectively \((\sigma\sqrt n\,k_i-t)_+/\sqrt n\), with the root coordinate set to zero, \(t=-1.30,-1.17,\ldots,1.30\). Project these vectors onto \(P_\sigma\) and add \(j\), obtaining a real space spanned by 23 vectors. Within it, impose \(u\ge0\) on all coordinates and \(u_0=1\), and minimize the original doubled-penalty objective \(\langle u,B_\sigma(2)u\rangle\).

| Same-width true prime / true square | Two-sided product, true prime | Two-sided product, true square |
|---|---:|---:|
| \(1009/31^2\) | 4.63465 | 4.96547 |
| \(10193/103^2\) | 4.49858 | 4.62093 |
| \(100049/317^2\) | 4.30916 | 4.45746 |
| \(1032193/1009^2\) | 4.14968 | 4.23509 |

The table shows binary64 optimization readings; the submission reports that for the 16 one-sided problems the difference between the dual and primal objectives is in every case less than \(2.1\cdot10^{-9}\). For the smallest same-width pair it additionally reports a 160-bit outward certificate. For \(p=1009\) the two within-class minimal objectives are at least \(2.20248795864\) and \(2.10428020264\) respectively. For \(q=31^2\) the corresponding lower bounds are \(2.01771495226\) and \(2.46093749999\). The products of the lower bounds in the two pairs are greater than \(4.63465\) and \(4.96547\) respectively. The readings for the other six fields come from floating-point solves.

The submission computes \(G=V^*B_\sigma(2)V\) from the original interval basis matrix \(V\), and converts the multipliers \(\mu_i\ge0\) of the nonnegativity constraints and the root multiplier \(\lambda\) into exact dyadic rationals. Taking \(f=\lambda V_0+\sum_i\mu_iV_i\), completing the square gives the within-class lower bound \(2\lambda-f^*G^{-1}f\). The submission computes outward using the Acb DFT and Arb's Gram matrix and linear solve. The scope of the certificate is the four restricted one-sided problems for \(1009\) and \(31^2\). This lower bound rules out the possibility that these two fields reach product \(4\) within the subspace tried. Arbitrary dense nonlinear constructions and the full-space objective are still not subject to this limit.

## Square-field lower bound for the strict-sector subclass (pending review)

A control newly added by the same session requires the root-one nonnegative rows on the two sides each to satisfy \(P_{-\sigma}u_\sigma=0\). It still takes the original R303 width \(h\), \(\eta=1/h\) and the doubled penalty. The submission gives, on sufficiently large true squares \(q=r^2\), the product-gap lower bound
\[
 \Delta=\prod_{\sigma=\pm}\langle u_\sigma,B_\sigma(2)u_\sigma\rangle-1
 \gtrsim h^{-2/3}.
\]
Along the square fields this lower bound covers arbitrary feasible rows in this subclass; the physical-side reflection exchanges the two signs. At the original width, \(h^{-2/3}/(L^2/h)=h^{1/3}/L^2\to\infty\). The conditions of this conclusion include that each of the two rows lies exactly in its allowed sector.

Write \(a_0=(r+1)/(2\sqrt n)\), \(a=\langle j,u_+\rangle\), \(b=\langle j,u_-\rangle\) and \(\lambda_i=n(Ke_0)_i/r\). The R305 negative-sector witness gives the exact root deficit
\[
 \frac1{\sqrt n}\sum_{i\ne0}(1-\lambda_i)u_{+,i}
    =(1+1/r)(a-a_0).
\]
The true-square subfield comb gives \(a_0 b\ge1\). On the strict sectors the product is \((a^2+2\eta\|(I-J)u_+\|^2)(b^2+2\eta\|(I-J)u_-\|^2)\), so a small gap \(\Delta\) constrains both \(a-a_0\) and \(\eta\|(I-J)u_+\|^2\). In the branch \(\Delta\le\eta^{2/3}\) the submission takes \(\varepsilon=C\eta^{2/3}\) and uses the root deficit to concentrate mass at least \(c\sqrt n\) on the non-root column cap \(\lambda_i\ge1-\varepsilon\). The R305 quantitative angle moments give the cap size \(O(n(\sqrt\varepsilon+(r\varepsilon)^{-1}))=O(n\sqrt\varepsilon)\), where the original width satisfies \(r\eta\to\infty\). Cauchy gives \(\|u_+\|^2\gtrsim\varepsilon^{-1/2}\). This step extends the square-field control from the designated finitely generated subspace to the whole strict-sector subclass. The candidate argument awaits independent review. [The two R305 witnesses and the column-cap estimate](../../research/gpt-review-square-prefix-energy-305.md#the-two-rows)

### Same-width certificates and the leakage-allowed control

| True prime / true square | \(h\) | Strict-sector optimal product, true prime | Strict-sector optimal product, true square | Leakage-allowed product, true prime / true square |
|---|---:|---:|---:|---:|
| \(1009/31^2\) | 6 | \([3.06361999612143,3.06361999612146]\) | \([4.17557937857402,4.17557937857407]\) | 2.08846454 / 2.12438241 |
| \(10193/103^2\) | 14 | \([1.87818936864486,1.87818936864496]\) | \([3.00701879302840,3.00701879302867]\) | 1.55389750 / 1.58050951 |
| \(100049/317^2\) | 28 | 1.4226821 | 2.5273680 | 1.2902864 / 1.3132046 |
| \(1032193/1009^2\) | 60 / 59 | 1.19248415 to 1.19257345 | 2.24155953 to 2.24156001 | 1.13854083 / 1.15625900 |

The 160-bit check for the first two pairs has been replayed by the coordinator side; the 12 lines are byte-for-byte identical to the submission. The strict-sector products in the table use outward rounding; after the replay the two right endpoints for \(h=14\) were corrected. The leakage-allowed column keeps approximate values. The last two pairs are binary64 floating-point diagnostics; the original widths for the largest pair are \(60\) and \(59\) respectively. The strict-sector trial for \(p=1032193\) gives a floating-point-repaired two-row product of about \(1.192573453\). The submission's 12-line large-sample output and the products of the one-sided values have been checked; the outward replay receipt covers the first two pairs. [Original large-sample floating-point output](round-305-strict-sector-replay/reported-large-binary64.jsonl) [Replay receipt](round-305-strict-sector-replay/replay.json) · [Checker](round-305-strict-sector-replay/check.py) · [Interval output](round-305-strict-sector-replay/coordinator-interval.jsonl)

The submission takes the inverse on the allowed sector, \(H_\sigma^{-1}=J+(h/2)P_\sigma\), and sets \(k=H_\sigma^{-1}e_0\), \(x^{(0)}=k/k_0\), \(R=H_\sigma^{-1}-kk^\top/k_0\). The nonnegative dual multipliers found are taken to be an arbitrary exact dyadic rational vector satisfying \(\lambda\ge0,\lambda_0=0\), and it sets \(x=x^{(0)}+R\lambda\). The dual lower bound is \(1/k_0-\langle\lambda,x+x^{(0)}\rangle\). Adding a nonnegative constant to \(x\) to make it pointwise nonnegative, and then dividing by the new root coordinate, gives a strict-sector feasible upper bound. The submission reports rechecking the two formulas and the leakage-allowed fixed point outward with Acb/Arb.

### Closed-form value for the true-square negative sector (pending independent review)

With the sign convention of the ordinary-side \(K\), the submission gives the strict negative-sector optimal value
\[
 2\frac{r-1}{r+1}+4\eta\left(\frac{r-1}{r+1}\right)^2.
\]
The subfield comb gives \(b\ge b_0=(r-1)/\sqrt n\). The root coordinate and \(\|P_-e_0\|^2=1/2\) give \(\|(I-J)u_-\|^2\ge2(1-b/\sqrt n)^2\). The combined lower bound \(b^2+4\eta(1-b/\sqrt n)^2\) is increasing for \(b\ge b_0\). The R305 negative-sector witness, after normalization by the root, is \(b_0j+2(1-b_0/\sqrt n)P_-e_0\), and attains this value. Substituting exact rationals into the formula, \(r=31,h=6\) gives \(315/128=2.4609375\), which agrees with the earlier finite-subspace negative-side lower bound. [R305 negative-sector witness](../../research/gpt-review-square-prefix-energy-305.md#the-two-rows)

### Signed subfield-comb estimate when leakage is allowed (pending review)

The same session extends the scope to any two root-one nonnegative rows on true squares. Keeping the original \(h,\eta\) and the doubled-penalty product gap \(\Delta\), let
\[
 S=\bigl(\langle\mathbf1_C,P_+u_-\rangle\bigr)_+,
 \qquad \Delta^2(\Delta+S)\gtrsim\eta^2
 \quad\text{(pending review)}.
\]
\(C\) is the actual subfield comb, and \(P_+u_-\) is the projection of the ordinary-side negative row onto the wrong sector. The submission uses \(B_+(2)^{-1}=B_-(1/2)\) and \(\langle u_+,u_-\rangle\ge1\) to control the \(D_\sigma\) energies on both sides, obtaining \(\Delta\gtrsim\eta\). After pairing with the subfield comb one has \(b\ge(1-S)/a_0\). The original root deficit of the positive row gains an extra \(2\sqrt n\,(P_-u_+)_0/r\), whose absolute value is paid by \(O(\sqrt{\eta\Delta})\). Taking the column-cap threshold \(C_1(\Delta+S)\), the submission obtains \(\|u_+\|^2\gtrsim(\Delta+S)^{-1/2}\) by the same Katz cap estimate, and then compares it with the upper bound given by the penalty term.

The strict sector gives \(S=0\). If \(\Delta=o(\eta^{2/3})\), the candidate inequality requires \(S\gtrsim(\eta/\Delta)^2\). Using only the Cauchy upper bound \(S\lesssim\sqrt{r\eta\Delta}\), at the original logarithmic width one only gets back to the order \(L^{2/5}\) of the R305 soft-response lower bound. The original leakage-allowed upper-bound obligation remains to be resolved.

### Primal–dual construction for the half-penalty strict sector (pending review)

Fix the original \(h,\eta\) and a sign \(\sigma\). Over \(u\ge0,\ u_0=1,\ u\in\operatorname{ran}(J+P_\sigma)\), minimize
\[
 f=\langle u,(J+(\eta/2)P_\sigma)u\rangle .
\]
The submission uses KKT to obtain \(d=f e_0+\lambda\ge0\), where \(\lambda_0=0\), \(\lambda_i u_i=0\), and \((J+P_\sigma)d=(J+(\eta/2)P_\sigma)u\). This optimal row \(u\) and the root-normalized dual row \(d/f\) can serve as a pair of trial rows for the leakage-allowed doubled-penalty problem. The product of the objectives of the two rows is
\[
 \left(1+\frac{3\eta\,\|P_\sigma u\|_2^2}{2f}\right)
 \left(1+\frac{2\eta\,\|P_{-\sigma}d\|_2^2}{f}\right).
\]
Here \(Jd=Ju\) and \(P_\sigma d=(\eta/2)P_\sigma u\), so the sum of the constant term and the forbidden-sector penalty term in the dual cost is exactly \(f\). The submission gives \(f\asymp1\); thus, for this construction, as soon as one can choose on true primes the optimal primal row for one sign and some KKT dual such that \(\|P_\sigma u\|_2^2\) and \(\|P_{-\sigma}d\|_2^2\) are both \(o(L^2)\), the target product budget is reached. A uniform estimate of these two energies is currently still awaited.

For true squares take \(\sigma=-\) for the ordinary \(K\). The primal optimal row of the half penalty continues to be the root-normalized closed-form negative-sector witness. Complementarity forces \(d\) to be supported only on the root and on the non-root positions with \(n(Ke_0)_i/r=1\). A preliminary column-cap estimate gives support \(O(nq^{-1/6})\); the Fejér test below tightens it to \(O(nq^{-1/4})\). Since \(\|d\|_1\asymp\sqrt n\), and the squared norms of the constant and of the negative sector are bounded, the submission gives \(\|P_+d\|_2^2\gtrsim q^{1/4}\) for every such dual. The scope is the half-penalty KKT construction for the ordinary-side strict negative sector. The finite primal–dual certificates are in the next section. [R305 quantitative column cap](../../research/gpt-review-square-prefix-energy-305.md#jacobi-column-and-the-moving-cap)

### Finite feasible products for the half-penalty pairing

Fix the ordinary side \(\sigma=-\). The 4096-step floating-point iteration only proposes exact dyadic rational nonnegative multipliers. The checker recomputes the positive dual root \(\beta\) in outward arithmetic, repairs the small amount of negative values in the primal row and rescales by the root, so that the primal row stays in the strict sector. The other trial row is taken to be \(d/\beta\). The energies in the table come from the primal row before repair and the unnormalized dual row, whereas the products are computed directly from the repaired feasible rows. The complementarity residual being close to zero is used only as a diagnostic. The 8 lines in total over the two signs have been replayed byte-for-byte on the coordinator side.

| Field | \(h\) | Primal counting energy | Dual allowed-sector counting energy | Two-row product of the construction |
|---|---:|---:|---:|---:|
| \(1009\) | 6 | 2.29578 | 3.16920 | 2.81277616 |
| \(31^2\) | 6 | 1.75781 | 54.38568 | 12.13488938 |
| \(10193\) | 14 | 2.72474 | 3.01982 | 1.76175831 |
| \(103^2\) | 14 | 1.92382 | 198.11774 | 16.45729147 |

On the two true-prime examples, the outward intervals confirm that the product of this pair of feasible rows is below the lower bound for the double-strict-sector optimum and at the same time above the leakage-allowed full-space optimum. The numerical rows for the squares show the behavior with the negative sign fixed; the positive-sign results are also in the original output. [Half-penalty intervals](round-305-strict-sector-replay/half-penalty/coordinator-half-interval.jsonl) · [Replay receipt](round-305-strict-sector-replay/half-penalty/replay.json)

The original binary64 output for the same-width \(h=28\) has also been archived. With \(\sigma=-\) fixed, for \(p=100049\) the two energies are about \(2.75147,3.00235\), and the product of the construction is about \(1.371506\). The corresponding readings for \(317^2\) are \(1.97492,626.03836,24.3164\). [Original mid-range floating-point output](round-305-strict-sector-replay/half-penalty/reported-half-medium.jsonl)

### Mass and energy ledger breakdown for the double strict rows

For the two repaired root-one nonnegative rows in the strict sectors, the mean coefficients are \(a,b\) and the centered squared norms are \(E_+,E_-\). The product gap splits into \((ab)^2-1\), \(2\eta(a^2E_-+b^2E_+)\) and \(4\eta^2E_+E_-\). Orthogonality of the positive and negative sectors gives \(ab-1=\sum_{i\ne0}u_{+,i}u_{-,i}\). Hence the first term comes from the nonnegative overlap of the two rows off the root. Under exact KKT, the half-penalty construction eliminates this independent mass term through the dual root normalization.

The 160-bit check of the double-strict-row ledger breakdown has 12 lines in total and has been replayed byte-for-byte. For \(p=1009,10193\) the pure mass terms are about \(0.11260,0.04571\), and the linear energy terms are about \(1.46731,0.71147\). For \(31^2,103^2\) the pure mass terms are about \(0.83228,0.93929\). The submission's floating-point mass term and linear energy term for \(p=100049\) are about \(0.01409,0.37409\). [Interval ledger breakdown for the double strict rows](round-305-strict-sector-replay/half-penalty/coordinator-ledger-interval.jsonl) · [Floating-point ledger breakdown](round-305-strict-sector-replay/half-penalty/reported-ledger-medium.jsonl)

### The Fejér test and the full optimal face for true squares (pending review)

Take \(\lambda_i=\operatorname{Re} z_i\) after absorbing the fixed Gauss sign. The submission uses the nonnegative test
\[
 {\cal F}_D(z)=\frac{|1+z+\cdots+z^{D-1}|^2}{D^2}.
\]
It takes the value \(1\) at \(z=1\), has Haar mean \(1/D\), and its Laurent coefficients are nonnegative with total sum \(1\). Using the registered Katz 9.6 degree bound, the mean over the non-root rows is at most \(1/D+O(D/\sqrt q+1/q)\). Taking \(D\asymp q^{1/4}\) gives
\[
 \#\{i\ne0:\lambda_i=1\}\ll n q^{-1/4}.
\]
For the near-end cap \(\lambda_i\ge1-\varepsilon\) one can take \(D\asymp\varepsilon^{-1/2}\) with a sufficiently small proportionality constant, which gives relative density \(O(\sqrt\varepsilon+(\sqrt\varepsilon\sqrt q)^{-1})\). [R305 Gauss ratio and variable-degree moments](../../research/gpt-review-square-prefix-energy-305.md#jacobi-column-and-the-moving-cap)

On true squares, the non-root coordinates of the negative-side theta-optimal witness \(B\), with mass normalized to \(\sqrt n\), are proportional to \(1-\lambda_i\). Any positive-side theta-optimal row \(A\) with the same mass normalization is complementary to \(B\), and therefore likewise has mass only on the root and on the exact cap, giving \(\|A\|^2\gtrsim q^{1/4}\). This scope covers the whole positive-side optimal face. The inner product of any normalized optimal pair is \(1\), so its squared distance is at least \(\|A\|^2-2\), and hence the R219 minimal squared distance satisfies \(D_q^2\gtrsim q^{1/4}\). This rules out the extension of the sufficient condition \(D_q^2=o(n^{1/6})\) to square fields. The R219 condition on true primes and the original first gate remain open. [R219 condition (S) and the optimal face](../../research/gpt-isolated-audit-219.md)

### Finite integer comparison of the exact column cap and the subfield comb

The original session reports checking 21 square base fields. The coordinator side separately rechecked the four fields listed in the submission. Generate the true-square signs \(s_j\) in integers; for each nontrivial mode order \(m\mid n\), merge the coefficients by exponent modulo \(m\), and compute in \(\mathbb Z[X]\)
\[
 \left(\sum_{j=0}^{n-1}s_jX^j-r\right)\bmod\Phi_m(X).
\]
When this remainder is zero, all \(\varphi(m)\) modes of order \(m\) belong to the exact cap. The subfield comb corresponds to the modes whose order divides \((r+1)/2\). The table below excludes the root coordinate throughout.

| \(q\) | Exact-cap point count | Subfield-comb point count | Mode orders in the cap but outside the comb |
|---|---:|---:|---|
| \(31^2\) | 29 | 15 | 6, 10, 30 |
| \(103^2\) | 101 | 51 | 6, 34, 102 |
| \(317^2\) | 158 | 158 | none |
| \(1009^2\) | 512 | 504 | 30 |

All four fields verify that the subfield comb is contained in the exact cap; in three of them the containment is strict. The Fejér–Katz upper bound for the exact cap directly counts all modes inside the cap, and this containment is needed only to understand the scope of the subfield witness. [True-square integer sign generator](../../python/square_control.py)

### Assessment of the independent-review scope

This side branch now has well-defined limited recheck questions. One can check the \(h^{-2/3}\) gap on square fields, the negative-sector closed-form value and the two pairs of finite certificates. The checker, the input digests and the byte-for-byte replay for the two pairs of finite certificates have been saved. The true-prime question that currently has discriminating power can fix the ordinary side \(\sigma=-\). Along all true primes \(p\equiv1\bmod4\), at the original \(h=\lceil T^{3/4}L\rceil\), solve the strict-sector problem for \(J+(1/(2h))P_-\), and ask whether, for the unique primal optimal row \(u_p\), a KKT dual \(d_p\) can be chosen such that
\[
 \|P_-u_p\|_2^2+\|P_+d_p\|_2^2=o(L^2).
\]
This is a sufficient condition for the construction to reach the R303 product budget. The square lower bound concerns every such KKT dual, and relies on the variable-degree angle moments of the Fejér test at \(D\asymp q^{1/4}\). A formal recheck should verify this column cap, the primal–dual product identity, and whether the two energies have any prime-specific entry point for control. The strict-sector and leakage-allowed trials both serve the same R303 energy obligation, and coordination maintains the hold.

