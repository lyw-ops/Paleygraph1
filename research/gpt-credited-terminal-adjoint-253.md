# R253 · Pairing the credited terminal adjoint across opposite Legendre signs

The first credited tail remains open. An explicit prime-field change of variable permits the two signs of the surviving R218 input to be compared within the same interval, with the actual positive occupation charged before taking a positive part. The imbalance of those two populations costs \(o(n^{1/4})\). Even optimal pairing leaves a one-sided comparison of the *values of the adjoint* in those populations. Below is a critical-scale obstruction to deducing that comparison from sign counts, a bounded adjoint norm and the full credit. The obstruction concerns this method. The numerical tests on genuine prime trajectories are separate.

## The two trajectories and the scalar being tested

Fix \(\eta>0\). Take a prime \(p\equiv1\pmod4\), \(Q=(\mathbb F_p^\times)^2\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(\tau=1/T\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\). Let \(\mathcal U\) be the unitary inverse Mellin transform to \(Q\), \(c(x)=\chi_p(1-x)\) and \(K=\mathcal U^*c\mathcal U\). Inner products and norms use counting measure. For \(\rho=0,\tau\), the scaled trajectory is
\[
 y_0^\rho=0,\qquad
 \psi_t^\rho(i)=\sqrt{(y_t^\rho(i))^2+4n w_i^\rho},\qquad
 y_{t+1}^\rho=(y_t^\rho+K\psi_t^\rho)/2,
 \qquad w_0^\rho=1,\quad w_{i\ne0}^\rho=\rho/n .
\]
Put \(A_t=(\psi_t^\tau+y_t^\tau)/2\). Off the root set
\[
 x_i=(-y_b^0(i))_+,\quad C_i=|y_a^0(i)|+\sum_{a<t<b}A_t(i),\quad
 h_i=(x_i/d-C_i/d-\eta)_+,\quad H=\|h\|_2 .
\]
Set \(h_0=0\) before taking the norm. Use \(v=h/H\) for \(H>0\) and \(v=0\) otherwise. Thus \(v_0=0\). Write \(q=\langle C/d+\eta\mathbf1,v\rangle\), evaluating only on the bulk. R218 (A) gives the exact identity
\[
 H=-\langle y_b^0,v\rangle/d-q .                                      \tag{1}
\]
The R220 Section E/D2 counting-norm error is \(O(n^{1/6}\log(2+T))\) at the same threshold, with the mark eventually harmless. As \(d^2\sqrt n\sim16n^{7/6}\), the original first estimate is equivalent to \(H=o(n^{1/4})\) for every such fixed threshold. [R220 audit, §E](gpt-isolated-audit-220.md) · [R227 audit, transfer](gpt-damped-trial-audit-227.md)

For R218 (B), set \(D_t(i)=\operatorname{sgn}y_t^0(i)\) on the bulk, \(D_t(0)=0\), \(\operatorname{sgn}0=0\), and \(\gamma_t=\psi_t^0(0)\). From terminal test \(z\), run \(u_b=z,\ u_t=(u_{t+1}+D_t K u_{t+1})/2\). On \(Q\) put
\[
 f_z=\frac1{2\sqrt n\,d}\sum_{t<b}\gamma_t\Re(\mathcal Uu_{t+1}),
\]
extended by zero outside. Testing the actual updates from zero gives \(\sum c f_z=\langle y_b^0,z\rangle/d\), and R218 gives \(\|f_z\|_2\ll\|z\|_2\). In (J) the terminal test is \(z=w(v)=\mathbf1_{N_b}\mathcal T^*D^*\mathcal T v\), where \(N_b\) is the strictly negative cold bulk, \(\mathcal T\) extends \(\mathcal U\) by zero and \(D\) subtracts the R218 (G) positive-position mean in each terminal block. Its norm is bounded and the terminal substitution costs \(O(\sqrt n\log(2+T)/d)\). All debits below still use \(v\).

Let \(m\) be the orthogonal projection of \(c\) onto the Haar details retained for this actual \(w(v)\) in R218 (J). These are the details left after the block means and the largest \(M=\lfloor p^{1/10}\rfloor\) absolute products are removed. Orthogonality and R218 (C),(D) give, for \(0<\epsilon<1/80\),
\[
 \|c-m\|_2\ll \sqrt{\sqrt p/\log(2+p)}+
                  p^{1/20+3/16+\epsilon}=o(n^{1/4}).
\]
In particular \(\sum_x|(c-m)(x)f_w(x)|=o(n^{1/4})\), where \(f_w=f_{w(v)}\). This absolute error estimate matters for a nonlinear local pairing. Moving the projection to the **symbol** gives the literal surviving signed sum \(-\sum m f_w\) on genuine square positions. We may use \(-\sum c f_w\) there at the stated total price, including inside the paired positive parts below. Outside \(Q\) the source is zero. Thus \(H=-\sum c f_w-q+o(n^{1/4})\), with the signs in (1). [R218, (A), (B), (C)–(F), (G)–(J)](gpt-delayed-window-tail-prime-input-218.md)

## A local representation of the genuine credit

Use one nonnegative bulk array \(e\) for each of \(|y_a^0|/d\), the individual \(A_t/d\) for \(a<t<b\), and \(\eta\mathbf1\). Set their products with \(v\) to zero at the root. On square positions define
\[
 P(x)=\sum_e\left|(\mathcal U\sqrt{e\,v})(x)\right|^2 .
                                                                    \tag{2}
\]
The square root is entrywise. Plancherel gives \(\sum_Q P=q\) exactly. Different times contribute separate nonnegative squares. The frequency receiver, time weights, floor and endpoint debit are those of (1).

There is also uniform control of a single position. If \(S=\operatorname{supp}v\), cold energy gives \(\|y_b^0\|_2^2\le2nb\), so \(|S|\le2nb/(\eta d)^2=O_\eta(n/T)\) and \(H+q\le\sqrt{2nb}/d=O(\sqrt{n/T})\). Each Mellin entry has modulus \(n^{-1/2}\). Hence \(P(x)\le |S|q/n=O_\eta(1)\), including the physical identity \(x=1\). We retain its charge explicitly.

## A prime-field comparison that cancels the class imbalance

Parameterize \(Q\setminus\{1\}\) by
\[
 X(u)=\left(\frac{1-u}{1+u}\right)^2,\qquad
 u\in\mathbb F_p^\times\setminus\{1,-1\}.
\]
Every such square has the two preimages \(u,u^{-1}\), obtained by solving for its two square roots. Also \(1-X(u)=4u/(1+u)^2\), so \(c(X(u))=\chi_p(u)\). Write \(F(u)=f_w(X(u))\), \(P_u=P(X(u))\). Give \(u=\pm1\) zero values of both arrays and omit \(u=0\). Thus \(\|F\|_2\le\sqrt2\|f_w\|_2\). In these variables the signed objective before the R218 error is exactly
\[
 \tfrac12\sum_{u\ne0}[-\chi_p(u)F(u)-P_u]-P(1).                   \tag{3}
\]
Here \(P(1)\) is the physical identity charge. Opposite signs now correspond to two explicitly sampled populations of the *same* adjoint with its own credit.

Take \(k=\lfloor p^{2/5}\rfloor\) balanced consecutive cyclic intervals in \(\mathbb F_p\), of lengths \(l_B\asymp p^{3/5}\). Pick a common offset minimizing \(\sum_B\Delta_B^2/l_B\), with \(\Delta_B=\sum_{u\in B}\chi_p(u)\). Its value is at most \(k-1\). Indeed the complete inner product of two distinct translates of \(\chi_p\) is \(-1\) by the ratio substitution, and the self-inner product is \(p-1\). The offset average for a length \(l\) block is \(1-l/p\). In particular \(|\Delta_B|/l_B=O(p^{-1/10})\) in *every* selected block. This uses the additive prime field to order all parameters in one progression. The same elementary correlation identity in R218 (C) is used here **after** opening the two-to-one Cayley map.

Let \(N_\pm\) be the counts of the two signs in a block, \(l=N_++N_-\), and use bars for conditional means in those classes. Both counts are \(\asymp l\) for large primes. Define the actual credited values in that block by
\[
 Z_-(u)=F(u)-(2N_-/l)P_u,\qquad
 Z_+(u)=F(u)+(2N_+/l)P_u
\]
on the respective signs. The balanced signed result for the block is \(l(\overline Z_--\overline Z_+)/4\). Its credit equals the full charge in (3) exactly. The difference between the original and balanced terminal contributions is
\[
 -\frac{\Delta_B}{4}(\overline F_-+\overline F_+).
\]
Even the sum of its **absolute values over blocks** is \(O(\sqrt k\,\|F\|_2)=O(p^{1/5})\), by Cauchy–Schwarz, the offset estimate and \(N_\pm\asymp l_B\). In particular the two sides can be compared with equal probability weight. Every blockwise common adjoint level then cancels from the difference. Equivalently the projection of the lifted sign onto the block constants costs \(O(p^{1/5})\) against the bounded source. R218's input blocks were in the original \(x\)-variable. This comparison acts on the two sign populations in \(u\), without smoothing either occupation or time.

## Optimal pairing and the obstruction

Within each block allow **any** coupling of the two uniform populations. The proposed stronger test pays the actual credit, forms \(Z_-(u)-Z_+(u')\) on each matched pair, and only then takes a positive part. Write \(Q_-,Q_+\) for the increasing empirical quantiles of \(Z_-,Z_+\) on that block. The least possible total positive surplus is
\[
 L=\sum_B\frac l4\int_0^1(Q_-(s)-Q_+(s))_+\,ds .
\]
Indeed \((a-b)_+=\int\mathbf1_{b\le t<a}\,dt\). At each \(t\), any coupling incurs at least the positive difference of the two upper-tail probabilities. Coupling equal quantile ranks attains these lower bounds simultaneously, including at atoms and with unequal class counts. Define \(G\) by interchanging the two quantiles. Consequently
\[
 H=L-G-P(1)+o(n^{1/4}).                                               \tag{4}
\]
All signed terms within each proposed match have already combined in \(L\). The error in (4) consists of R218's terminal substitution and symbol deletion and the \(O(p^{1/5})\) class imbalance. To run on the literal surviving symbol, replace \(F(u)\) by \(\chi_p(u)m(X(u))f_w(X(u))\), including \(-m(1)f_w(1)\) externally at the physical identity. Under any coupling the change to the weighted positive costs is at most a constant times \(\sum_Q|(m-c)f_w|\), by the fixed marginals and comparable class counts. Taking the infimum preserves this bound. The checker evaluates this literal version as well.

Thus \(L=o(n^{1/4})\) is sufficient. Its excess over the signed quantity requires controlling \(G\), the opposite one-sided discrepancy. The hypothesis actually needed is only the signed estimate in (4). Explicitly, if \(D_B(t)=\Pr_B[Z_->t]-\Pr_B[Z_+>t]\) under the two respective uniform laws, the local method needs \(\sum_B(l/4)\int (D_B(t))_+\,dt=o(n^{1/4})\). The original problem only requires the signed integrals in (4). The prime interval estimate controls counts in both sign classes and gives no comparison of these conditional upper tails.

**Matched scale test of that missing implication.** Keep the actual receiver and all the actual nonnegative charges in (2) from a nonzero witness. Hold them fixed. On \(Q\cap\{c=-1\}\) choose disjoint inverse-stable sets \(E_1,E_2\) each of size \(\asymp n\). This is possible since the sector has \(n/2\) elements (\(\sum_Q c=-1\) by expanding the square indicator and the complete quadratic sum), and inversion preserves its sign. Set \(\lambda=n^{1/4}\). For a comparison adjoint place constant positive mass totaling \(q+h_*+\lambda\) on \(E_1\), constant negative mass totaling \(-\lambda\) on \(E_2\), and zero elsewhere. Here \(h_*\ge0\) with \(q+h_*=O(\sqrt{n/T})\). Its exact signed credited answer is \(h_*\), its norm is \(O((q+h_*+\lambda)/\sqrt n)=o(1)\), and it has the real inverse symmetry of the uncontrasted input. One can set \(h_*=H\) to preserve the actual terminal scalar as well, or \(h_*=0\) to test a vanishing signed answer.

On the favorable character class the comparison adjoint is identically zero. Every unit of positive mass on \(E_1\) must therefore meet a zero terminal value across signs. Even free redistribution of **all** \(q\) units of genuine credit leaves at least \(h_*+\lambda\) in local positive parts in the exact-count normalization. This applies even if matches may cross the whole field. Balancing the block counts costs \(O(\sqrt k\|F\|_2)\) also for these positive parts, by the Lipschitz inequality applied under the two marginals with \(|F|\) in the imbalance estimate. The R218 symbol deletion has subcritical cost by the same norm argument. This example isolates the dependence that a proof needs: the true backward products of \((I+D_tK)/2\) must exclude such distributions in the negative-symbol population, or the opposite discrepancies must cancel across pairs. The constructed adjoint is a comparison array, **not** the output of those products. It imposes no obstruction on the prime conjecture itself.

## Field and reflection controls

* **Opposite square order.** For \(q_0=r^2\) the Cayley algebra still holds; the reversed multiplier has sign \(-\chi_{q_0}(u)\). On \(\mathbb F_r^\times\setminus\{\pm1\}\) every parameter has that same negative sign. An additive step has period at most \(r\); it cannot supply the prime partition of length \(\asymp q_0^{3/5}\) or two local sign populations on the subfield line. The inverse-stable unit input on \(\mathbb F_r^\times\) has marked pairing of magnitude \((r-2)/\sqrt{r-1}\), of the decision scale. This particular input is a subfield control. The known *pinned* repair obstruction does not identify it as the unpinned D2 receiver. The table below separately tests genuine unpinned opposite-square trajectories at finite orders.
* **Coherent Walsh reflection.** Its true orbit admits (1) and the finite-dimensional Parseval allocation, with its own transform, but there is no identified Cayley parameter for its marked column. R218 proves the actual five-cell row lower bound \(\liminf \sum(E-U-\eta)_+^2/\sqrt n\ge(\sqrt2-1-\eta)^2/\sqrt2\) for \(0<\eta<\sqrt2-1\). The D2 endpoint comparison at this scale uses nonexpansiveness, the reflection identity, entry control and temporal bounds valid in that model. Equivalently one can absorb the uniform endpoint error at any slightly larger fixed threshold still below \(\sqrt2-1\). Hence the true credited norm there has positive liminf after division by \(n^{1/4}\). Any cost that upper bounds its signed defect by summing individual positive surpluses is therefore at least of that order. Sign counts or Parseval alone cannot imply the required saving. [R218 acceptance](round-218-acceptance.json) · [Signed-sector obstruction and model](../coordination/roadmaps/delayed-window-signed-sector-obstruction.md)

## Finite evidence and reproduction

Double precision, fixed \(\eta=0.005\). All numeric columns except support are divided by \(n^{1/4}\). “Global” optimizes over the entire Cayley sign populations with exact counts, before the separate physical-identity term. “Balanced” and “reverse” are the two quantile costs on the prime blocks. “Signed” includes the full credit and physical identity. B uses the true terminal test \(v\). J uses the actual \(w(v)\) and the literal retained Haar symbol. The finite terminal partitions use the first affine ordering found with every comparison set nonempty, as permitted for the finite algebraic identity. This search verifies nonemptiness only. The prime asymptotic argument uses R218 (G).

| Prime | Test | Support of \(v\) | \(H\) | \(q\) | Signed | Global | Balanced | Reverse |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|
| 53 | B | 4 | .131501 | .166310 | .131501 | .173981 | .197812 | .026613 |
| 997 | B | 40 | .062097 | .108877 | .062097 | .313890 | .351853 | .280131 |
| 9413 | B | 212 | .020714 | .081864 | .020714 | .079719 | .103189 | .078277 |
| 9413 | J | 212 | .020714 | .081864 | .024365 | .080708 | .104235 | .075782 |
| 65537 | B | 606 | .009164 | .045924 | .009164 | .035222 | .051330 | .041884 |
| 65537 | J | 606 | .009164 | .045924 | .008046 | .035624 | .051372 | .043064 |

At 65537, for example, the J balanced difference is .008309 after rounding. Adding the signed imbalance .000405 and the physical-identity term −.000668 gives .008046. Quantile optimization thus leaves a substantial reverse discrepancy on this actual receiver, even after all charges. These rows do not establish a cofinal lower bound for either discrepancy. At \(\eta=0.1\) both 9413 and 65537 have zero witness in floating point and all costs vanish. The search found terminal orderings \((h,\omega)=(10,0),(3,0)\) at the two larger orders; it skipped J at 53 and 997.

For the reverse squares \(r=47,97\) the genuine finite supports have sizes 29 and 58. The normalized triples \((H,q,\mathrm{global})\) are respectively \((.293579,.075387,1.013793)\) and \((.328231,.056539,1.109912)\). These use (B) and an unrestricted opposite-sign coupling; the prime interval and J reductions are not invoked there.

From the repository root:

```sh
python3 -B scripts/research_index.py
python3 -B scripts/round_review.py status
python3 -B scripts/round_review.py check --current
python3 -B scripts/round_review.py mission --call credited-terminal-adjoint | cmp - coordination/missions/round-253/credited-terminal-adjoint.md
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-253-credited-terminal-adjoint-check.py --primes 53 997 9413 65537 --square-roots 47 97
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-253-credited-terminal-adjoint-check.py --primes 9413 65537 --eta .1
shasum -a 256 research/paley-253-credited-terminal-adjoint-check.py research/gpt-credited-terminal-adjoint-253.md
```

The checker verifies Cayley multiplicities and signs exactly, and checks the adjoint, occupation mass, signed balance and endpoint scalar to floating tolerances. The computations include both true trajectories from zero, without fitted masks. Numerical signs near zero and Haar-product ties are ordinary double-precision choices. The program terminated and writes no evidence files. Checker SHA-256 is `b710e5b6d191fa0400a51cfc16ac2421ddcf777f6efa0ee5c9717e8da77a4164`. The checked mission matched the saved export byte for byte and all nine listed source digests matched. The parent coordinator record is `c776ec8cdd4bc78d29f9ac5b93c44e6a7da06953aff0db12ce45d68e85d5040d`.

## Verdict

**Open on the genuine primes.** After the subcritical R218 symbol-deletion error, the prime pairing removes the Cayley-block sign imbalance at \(O(p^{1/5})=o(n^{1/4})\) while charging the actual endpoint, each positive-floor occupation and the fixed threshold on the original receiver. Optimal local pairing still asks for a one-sided distribution estimate that the bounded adjoint norm, balanced signs and full budget cannot imply. The exact remaining requirement is \(L-G-P(1)=o(n^{1/4})\) on the true signed adjoint for every fixed \(\eta>0\), equivalently R220 D2. No prime-uniform gain on that requirement is claimed. Retain the R250 actual spectral window and the R252 equivalent fixed-bias scalar as backups. The ordered nonzero-frequency Jacobi estimate stays pending. This investigator report is not an acceptance or certification.
