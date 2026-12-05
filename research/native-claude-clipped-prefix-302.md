# R302 · The clipped prime short prefix

Worker assessment by Codex. The orbit starts at zero and uses the full soft unit mark at every step. All coordinate norms below use counting measure. For each field of order $q$ put $n=(q-1)/2$. The question on primes $q=p\equiv1\pmod4$ is whether
\[
 Q_\lambda=\frac{n}{a+1}\sum_{t=0}^{a}\sum_i x_t(i)\psi_\lambda(x_t(i))=o(\sqrt T),
 \qquad \psi_\lambda(s)=s\min(s^2,\lambda^2).
\]

All 66 entries of the isolate's frozen input manifest passed SHA-256 verification. The R300 acceptance is referenced by digest in R301 but its file and the coordinator JSON are absent from this isolate. The local mission, lane brief, R301 acceptance, R301 audit and worker report, and the two frozen coordinator checkpoints supply the scope for this investigation.

## Paired replay

For each order use the unitary Fourier multiplier $s(h)=\chi(1-g^{2h})$ of the ordinary $K$, for a generator $g$ of the field's multiplicative group. In a square control this is the quadratic character of the extension field. Write $k=Ke_0$, $m_t=\sqrt{4+x_t(0)^2}$, $v_t=\mathbf1_{i\ne0}|x_t|$, $w_t=v_t-(\sum v_t/n)\mathbf1$, and $y_t=Kw_t=Kv_t$. The replay starts with $x_0=0$ and computes $x_{t+1}=(x_t+K(v_t+m_te_0))/2$. The reversed run starts over with multiplier $-s$. Evenness of the activation gives $x^-=-x^+$ by induction. Write $A f=(a+1)^{-1}\sum_{t=0}^{a-1}f_t$, with $T=\lceil n^{1/3}\rceil$, $a=\lceil T^{3/4}\rceil$, $b=4T$. All rows use $\lambda^2=T/n$.

From the isolate root, the replay command for all three pairs is

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-302-clipped-prefix-screen.py --large
~~~

The five observables are divided by $\sqrt T$. Both sides were independently iterated and agreed to the digits shown. The $Q_\lambda$ column sums states 1 through $a$ inclusive, with state 0 contributing zero. The other columns pair or test steps 0 through $a-1$. In particular $C_\lambda=n A\sum_i y_t(i)\psi_\lambda(y_t(i))$. The script prints a separate line per side.

| Field, both sides | $T$ | $a$ | $Q_\lambda$ | $B_\lambda$ | $B_{\lambda,\mathrm{full}}$ | $C_\lambda$ | $D_\lambda$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $10009$ | 18 | 9 | 6.50474720 | 1.84146180 | 6.94421726 | 0.52507298 | −0.02650631 |
| $103^2$ | 18 | 9 | 6.66660314 | 1.96223499 | 7.13310024 | 0.61038887 | +0.03297207 |
| $100049$ | 37 | 16 | 7.33568305 | 2.53750235 | 7.55901813 | 0.69666313 | −0.01602873 |
| $317^2$ | 37 | 16 | 7.76309705 | 2.89607499 | 8.01861052 | 0.97868766 | +0.19774098 |
| $1032193$ | 81 | 27 | 6.08084889 | 2.22994415 | 6.17542244 | 0.62653818 | −0.00954695 |
| $1009^2$ | 80 | 27 | 6.70043849 | 2.71211146 | 6.81899224 | 0.97119119 | +0.27787169 |

These are binary64 diagnostics. The first two pairs reproduce the dispatched digits. The last square $D_\lambda/\sqrt T$ differs from the brief by one unit in its last displayed decimal. All three prime/square sign comparisons reproduce.

For clarity about the last column, put $U_j=k^{\odot j}* w_t^{\odot j}$ in counting convolution. Newton's identity gives the repeated-index contribution
\[
 R_t=n\sum_i(6U_2 y_t^2-8U_3y_t-3U_2^2+6U_4)(i).
\]
The computation forms $D_t^{\rm inst}=n\sum y_t^4-R_t$ and subtracts **exactly** $H_t=n\sum_i y_t(i)^2(y_t(i)^2-\lambda^2)_+$ before averaging. In particular $D_\lambda=A(D_t^{\rm inst}-H_t)=C_\lambda-A R_t$. The sum over distinct inputs includes the centered weight at the marked site. Only the uncentered $v_t$ has its marked entry set to zero.

An even-grid DCT-I cross-check on the last square gives $0.277871686203$. It uses counting weights one at both endpoints and two in the interior, updates via $y_t+m_tk$, and computes $C_\lambda-AR_t$. It shares the field symbol with the full-grid FFT. Both are floating-point calculations.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-302-clipped-prefix-screen.py --check-last-square
~~~

## A displacement reduction for the actual signed one-step test

Put $q_\lambda(s)=s\psi_\lambda(s)$, $f_t=\psi_\lambda(x_{t+1})$, and $\Phi(s)=\int_0^{|s|}u\min(u^2,\lambda^2)\,du$. Thus $q_\lambda/4\le\Phi\le q_\lambda/2$. For any fixed cyclic displacement $d$, convexity at $|x_{t+1}(i)|$ gives
\[
 |f_t(i)|\,|x_t(i-d)|
 \le q_\lambda(x_{t+1}(i))+\Phi(x_t(i-d))-\Phi(x_{t+1}(i)).
\]
Summing in space removes the translation from the potential. Summing in time leaves the nonpositive boundary $-n\sum_i\Phi(x_a(i))/(a+1)$, since $x_0=0$. In particular
\[
 n A\sum_i |f_t(i)|v_t(i-d)\le Q_\lambda.                     \tag{1}
\]
Taking $d=0$ with the entire $|x_t|$ in (1), the adjacent-state identity gives $Q_\lambda\le B_{\lambda,\mathrm{full}}=2Q_\lambda-n A\langle f_t,x_t\rangle\le 3Q_\lambda$. The explicit mark work costs $O(Q_\lambda^{3/4})$ since $|\psi_\lambda|^{4/3}\le q_\lambda$, $A m_t^4\ll1$ by the R266 lag estimate and the R301 prefix fourth-moment argument, and $n\sum k^4\ll1$ by the entry bound. This proves the stated equivalence with the signed $B_\lambda=n A\langle f_t,Kv_t\rangle$.

For any set $S$ of physical **displacements** fixed through the prefix, (1) bounds the work deleted from $B_\lambda$ by $Q_\lambda\sum_{d\in S}|k(d)|$. On each prime order sort the sites by increasing $|k(d)|$, breaking ties by index. Take $S_p$ to be the longest initial segment of this ordering with total $|k|$-mass at most $1/2$. Write
\[
 B_{\rm keep}=n A\sum_i f_t(i)\sum_{d\notin S_p} k(d)v_t(i-d).
\]
Throughout, the trajectory and every receiving weight are those computed with the original full $K$ and full soft mark. We get
\[
 \tfrac12 Q_\lambda-O(Q_\lambda^{3/4})\le B_{\rm keep}
 \le \tfrac72 Q_\lambda+O(Q_\lambda^{3/4}).                        \tag{2}
\]
Thus even the one-sided condition $\limsup_{p\to\infty}B_{\rm keep}/\sqrt T\le0$ is equivalent to the target. Indeed Young's inequality absorbs the mark cost into $Q_\lambda/4+O(1)$ on the left.

**How many displacements does this pay for?** The R298 single-column angular law used in the frozen prime inputs gives the limiting distribution of $\sqrt n\,|k(d)|$ as $\sqrt2|\cos\theta|$ for uniform $\theta$. For each fixed $L\ge1$, a positive proportion of entries have $\sqrt n\,|k(d)|<1/(4L)$. For all sufficiently large primes, the first $\lfloor L\sqrt n\rfloor$ entries therefore cost at most $1/4$. It follows that $|S_p|/\sqrt n\to\infty$. This uses the law only at a fixed threshold before the prime limit. It gives no specified power saving in the count. The argument works without a shape condition on any receive set. The actual signed sum on the complement is still needed. [Single-column law and normalization](gpt-finite-field-cold-terminal-energy-298.md)

There is also a direct obstruction to discarding **all physical signs** in the original $B_\lambda$. It already occurs at its first nonzero bulk input $v_1=|k|\mathbf1_{i\ne0}$. At every output $i$,
\[
 (|k|*v_1)(i)\ge 2\|k\|_1^2/n-\|k\|_2^2-|k(0)|\|k\|_\infty\ge c>0
\]
for large primes. To see this, subtract the mean from each of the two translates of $|k|$ in the convolution and bound their covariance below by minus their common squared norm. The limiting lower bound is $16/\pi^2-1>0$. Also $r_2\ge 3/2-o(1)$ by the marked recurrence below, so $\|x_2\|_1\ge c_1\sqrt n$ by the entry bound. Sites with $|x_2(i)|\ge c_1/(2\sqrt n)$ carry at least $c_1\sqrt n/2$ first norm. The clip there satisfies $\min(x_2(i)^2,\lambda^2)\ge c_1^2/(4n)$ for large primes. Hence $\|\psi_\lambda(x_2)\|_1\gg n^{-1/2}$. The all-absolute version of $B_\lambda$ therefore costs $\gg\sqrt n/(a+1)\asymp T^{3/4}$ from $t=1$ alone. Taking the absolute value **after** the convolution at this same time costs at most $T\|x_2\|_2\|v_1\|_2/(a+1)=O(T^{1/4})$, which is below the target scale. One may handle this early step separately. The next obstruction survives dropping an entire initial fraction of the prefix.

## Why averaging the genuine input signs first still leaves the R237 envelope too large

There is a witness for the size of the four-distinct coefficient tensor **after** averaging in time. It uses the ordinary prime column and the true soft mark. In the following $A_L$ denotes the same division by $a+1$ restricted to a time set $L$. Take either $L=[0,a)$ or $L=[h,a)$ with $h=\lceil a/10\rceil$. Define
\[
 W_L(i_1,i_2,i_3,i_4)= A_L\prod_{j=1}^4 w_t(i_j),\qquad
 g_i=\frac{n}{\sqrt p}|k(i)|\in[0,1].
\]
For all sufficiently large genuine primes,
\[
 \sum_{i_1,i_2,i_3,i_4\ {\rm distinct}} |W_L(i_1,i_2,i_3,i_4)|
                 \asymp n^2 .                                         \tag{3}
\]
The signs inside $W_L$ matter. A lower bound on $A_L\|w_t\|_1^4$ alone would not prove (3).

To see the alignment that persists after centering, let $r_t=\langle k,x_t\rangle$, $2\mu_t=\|\phi_t\|_1/\sqrt n$, $\alpha_p=\|k\|_1/\sqrt n\to2\sqrt2/\pi$ and $\ell_p=\sqrt{p/n}$. The exact identities $K^2=I-\mathbf1\mathbf1^*/n$ and $E_{t+1}-E_t=2-2\mu_t^2-\|x_{t+1}-x_t\|_2^2$ give
\[
 r_{t+1}=r_t/2+m_t/2-\mu_t/\sqrt n,\qquad \sum_{t<a}\mu_t^2\le a,
 \qquad E_t=\|x_t\|_2^2\le2t .
\]
In particular $r_t\ge2(1-2^{-t})-2\sqrt{a/n}$. On the entire tail $[h,a)$ this is $2-o(1)$. Since $|k(0)|=1/n$ and $\|v_t\|_1\le2\sqrt n\,\mu_t$,
\[
 \frac{\ell_p}{\sqrt n}\langle g,w_t\rangle
   =\langle |k|,v_t\rangle-\frac{\|v_t\|_1}{n}\|k\|_1
   \ge r_t-\frac{\sqrt{2a}}n-2\alpha_p\mu_t.                        \tag{4}
\]
The ordinary mean of $\mu_t$ on this tail is at most $\sqrt{a/(a-h)}$. Its limiting upper bound is $\sqrt{10/9}$, and $(2\sqrt2/\pi)\sqrt{10/9}<1$. It follows that the tail mean of $\langle g,w_t\rangle$ is at least $c\sqrt n$ for an absolute $c>0$. Jensen and the positive tail length fraction give $A_L\langle g,w_t\rangle^4\gg n^2$ for **either** choice of $L$. This uses no prior estimate on the prime energy. [Marked recurrence and single-column law](gpt-finite-field-cold-terminal-energy-298.md)

Expand the fourth power against $g^{\otimes4}$. Terms with an equal input pair have total absolute cost at most
\[
 6 A_L\|w_t\|_2^2\|w_t\|_1^2\ll an.
\]
Indeed $\|w_t\|_2^2\le E_t\le2a$ and $\|w_t\|_1\le 2\|v_t\|_1\le4\sqrt n\,\mu_t$. Thus the distinct tensor tested against this **one fixed bounded product** is $\gg n^2$. This implies the lower bound in (3). The matching upper bound follows from $A\mu_t^4\ll1$ and $A_L\|w_t\|_1^4\ll n^2$. The lower bound survives discarding the first tenth of the prefix.

For a distinct ordered tuple $I$, let $M_I=n\sum_i\prod_{j=1}^4 k(i-i_j)$. The prime four-column estimate of R237 supplies $|M_I|\le C p^{-1/2}$ in this normalization. Indeed $nk/\sqrt p$ is the normalized Jacobi column and the conversion from its mean product multiplies by $p^2/n^2$. Replacing every $M_I$ by that uniform envelope after the time sum gives the numerical majorant $C p^{-1/2}\sum_{I\ {\rm distinct}} |W_L(I)|\asymp p^{3/2}$ for each fixed $C>0$. Keeping the **exact** high-output subtraction cannot rescue this majorant. We have
\[
 0\le A_L H_t\le n A_L\|y_t\|_\infty^2\|y_t\|_2^2\ll na=o(p^{3/2}),
\]
because $\|y_t\|_\infty\le\|k\|_\infty\|v_t\|_1\ll\mu_t$ and $\|y_t\|_2^2\le2a$. The resulting upper expression is therefore still of order $p^{3/2}$, far above $\sqrt T\asymp p^{1/6}$. This proves failure of this particular sufficient step on the original prime orbit, including when all temporal signs are retained before the tuplewise majorization. It gives no lower bound of this order for the signed arithmetic contraction $\sum_I M_I W_L(I)$ or for $Q_\lambda$. [R237 four-column estimate](gpt-middle-band-bilinear-237.md)

For a numerical check of (2) and the bounded product used in (3), run

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-302-clipped-prefix-screen.py --large --diagnostics
~~~

The last column is $n^{-2}\sum_{I\ {\rm distinct}}g^{\otimes4}(I)W_{[h,a)}(I)$, evaluated by the fourth elementary symmetric polynomial of $g_i w_t(i)/\sqrt n$ at each time. The signed work removed by (2) is computed separately by convolution with $k\mathbf1_{S_p}$.

| Ordinary prime | $\#S_p$ | $\#S_p/\sqrt n$ | $(B_\lambda-B_{\rm keep})/Q_\lambda$ | Tail tensor test |
|---:|---:|---:|---:|---:|
| 10009 | 405 | 5.7253 | +0.00004923 | 0.0015288642 |
| 100049 | 2246 | 10.0420 | −0.00001707 | 0.0015623056 |
| 1032193 | 13032 | 18.1404 | +0.00000783 | 0.0014458438 |

## An exact-prime test of the sign after clipping

The strengthening $D_\lambda\le0$ on every ordinary prime fails even when the high-output subtraction is strictly positive. A small-prime scan suggested $p=37$, and a direct 192-bit Arb computation encloses the orbit there. Here $n=18$, $T=a=3$, $\lambda^2=1/6$. The generator 2 has order 36. The companion forms the column by its defining cosine sum, advances the full marked orbit in physical coordinates, and obtains the ordered distinct term at each output as $24$ times the coefficient of $u^4$ in $\prod_j(1+u k(i-j)w_t(j))$, with the external factor $n$. This check uses neither FFTs nor the Newton subtraction in the screen.

~~~sh
.venv/bin/python -B research/paley-302-clipped-prefix-sign.py
~~~

At $t=0$ both terms vanish. At $t=1$ the ordered distinct term lies in $(0.01163,0.01165)$ and $H_1=0$. At $t=2$ it lies in $(0.42424,0.42426)$ and $H_2\in(0.20551,0.20553)$. With the assigned denominator **four**, the outward bounds give
\[
 0.05137 < A H_t < 0.05139,\qquad
 0.03325 < D_\lambda/\sqrt3 < 0.03326.
\]
Thus the three negative prime readings in the paired screen cannot serve as a universal sign rule. This finite result is compatible with the proposed asymptotic.

## Scope of the instantaneous and energy reductions

For the instantaneous comparison, convexity and $\Phi(2s)\le16\Phi(s)$ bound $\Phi$ of a sum of a fixed number of terms by a constant times the sum of their potentials. Apply this to $y_t=2x_{t+1}-x_t-m_t k$. Conversely $x_{t+1}=\sum_{s=0}^t 2^{s-t-1}(y_s+m_s k)$, with row and column sums of geometric weights at most one. Jensen applies with a zero term filling the missing mass. Since $nA\sum_i\Phi(m_tk_i)\ll A m_t^4\ll1$, this gives $1+C_\lambda\asymp1+Q_\lambda$ with the indicated finite time ranges.

The repeated-index formula in the replay gives $|R_t|\ll\|y_t\|_2^4$. In detail $\|w_t\|_2=\|y_t\|_2$ by centering. The entry and column bounds give $\|U_2\|_\infty\ll\|w_t\|_2^2/n$, $\|U_2\|_1\le\|w_t\|_2^2$, $\|U_3\|_2\ll\|w_t\|_2^3/n$, and $\|U_4\|_1\ll\|w_t\|_2^4/n$. The adjacent-state identity and $A\mu_t^4, A m_t^4\ll1$ also give $A(\|y_t\|_1/\sqrt n)^4\ll1$, including the shifted state $x_a$ by the prefix moment bound through $a$. On the low part $|y_t|\le\lambda$, interpolation gives $\|y_{t,\rm lo}\|_2^4\le\|y_t\|_1^{4/3}\|y_{t,\rm lo}\|_4^{8/3}$. On the high part $\|y_{t,\rm hi}\|_2^2\le 2a$ and $A\|y_{t,\rm hi}\|_2^2\le C_\lambda/T$. Hence
\[
 |C_\lambda-D_\lambda|\ll C_\lambda^{2/3}+(a/T)C_\lambda .
\]
Since $a/T\to0$, Young's inequality gives $C_\lambda\ll 1+[D_\lambda]_+$ for large $T$ and $|D_\lambda|\ll 1+C_\lambda$. This yields the claimed little-o equivalence while keeping $A H_t$ exactly. [Frozen repeated-index and time-moment arguments](../coordination/checkpoints/round-301-prefix-fourth-moment-screen.md)

For the two-block implication, take $r\in[\lceil a/4\rceil,\lfloor a/2\rfloor]$ with $n\sum q_\lambda(x_r)\ll Q_\lambda$, which exists for all sufficiently large $a$. Put $P=Q_\lambda^{1/4}$, $V=(Q_\lambda/T)^{1/2}$, $U=P+V$ and $M=\max_{a\le c\le b}\|x_c\|_2$. At $r$ the low part has $\ell^4$ norm at most $C n^{-1/4}P$ and the high part has $\ell^2$ norm at most $C V$. The corresponding time-averaged norm bounds hold on intervals covering a fixed fraction of the prefix by Hölder. In particular $\|x_r\|_2,\|\bar x_I\|_2\ll U$ for $I=[0,r)$. For $J=[r,c)$ write $j=c-r\ge r$. Its portion $[r,a)$ costs $O(U)$ in the mean over $J$, and $[a,c)$ costs at most $M$. Also $\|\bar x_J\|_1\ll\sqrt n$ since $\bar\mu_J^2\le1+E_r/(2j)\le2$. Thus
\[
 |\langle x_r,\bar x_J\rangle|\ll P(U+M)^{1/2}+V(U+M)
\]
by $\|\bar x_J\|_{4/3}\le\|\bar x_J\|_1^{1/2}\|\bar x_J\|_2^{1/2}$. In the frozen two-block contact, $d_I=x_r/r$, $d_J=(x_c-x_r)/j$. The two directed mark contacts sum to at least two because $(\phi_t(0)-x_t(0))(\phi_t(0)+x_t(0))/4=1$. The contact identity and the energy identity give $E_c\le E_r+2j(\langle d_I,\bar x_J\rangle+\langle\bar x_I,d_J\rangle+2\langle d_I,d_J\rangle)$. The last two terms after multiplication by $j$ are $O(U(U+M))$. Taking the maximizing $c$ and applying Young gives
\[
 M^2\ll U^2+((b/a)P)^{4/3}+((b/a)V)^2,\qquad
 E_b\ll 1+Q_\lambda+T^{1/3}Q_\lambda^{1/3}.
\]
This concerns the original $b=4T$. It implies $E_b=o(\sqrt T)$ conditionally on the prime estimate. [Two-block contact identity](../coordination/checkpoints/round-301-two-block-prefix-assessment.md)

For the square control at $q=\rho^2$, use the physical annihilator $J$ of the subfield multiplicative group, $m=|J|=(\rho+1)/2\asymp\sqrt n$. Its centered indicator has ordinary multiplier $+1$, since every nonzero subfield element is a square in the extension. Therefore, writing $A_s^-=(\phi_s-x_s)/2$ and using the centered state,
\[
 \sum_{i\in J}x_t(i)=\sum_{s<t}\left(\sum_{i\in J}A_s^-(i)-m\mu_s/\sqrt n\right)
 \ge t/4-\tfrac12\sum_{s<t}|x_s(0)|
\]
for large $\rho$. Here $m/\sqrt n\le3/4$, $\sum_{s<t}\mu_s\le t$, all $A_s^-(i)\ge0$, and $A_s^-(0)\ge1-|x_s(0)|/2$. At the **selected** cap the mean of $|x_t(0)|$ over $0\le t\le a$ is at most $\lambda+(Q_\lambda/T)^{1/2}$, by splitting at $\lambda$. If $Q_\lambda\le cT$ for sufficiently small absolute $c$, the comb sum is $\gg a$ at every $\lceil a/2\rceil\le t\le a$. The low sites contribute at most $m\lambda\asymp T^{1/2}=o(a)$ in absolute first norm. The high sites therefore have squared norm $\gg a^2/m\asymp1$ by Cauchy–Schwarz. Their contribution to the clipped moment at each such time is at least a constant times $n\lambda^2=T$. Averaging proves $Q_\lambda\gg T$ in this branch, and $Q_\lambda>cT$ gives the other branch directly. Side reversal preserves the result. The $T^{1/4}$ comb cost mentioned earlier in the brief pertains to the smaller cap. [Square comb and cold projection](../coordination/checkpoints/round-301-prefix-fourth-moment-screen.md)

## Verdict

**Inconclusive for $Q_\lambda=o(\sqrt T)$ on the genuine primes.** The first unpaid estimate can be written $\limsup B_{\rm keep}/\sqrt T\le0$ in (2), on the full original orbit with its actual signed receiver and input. The deleted displacements have total absolute column mass at most $1/2$ and their count divided by $\sqrt n$ tends to infinity. Equivalently one still needs the signed four-column contraction $\sum_I M_I W_{[0,a)}(I)-A H_t=o(\sqrt T)$ over ordered distinct inputs. The tensor witness (3) proves that the uniform R237 absolute envelope fails on these very weights even after averaging their signs first. At $p=37$ the exact clipped contraction is positive, ruling out universal nonpositivity as a sufficient shortcut. The square lower bound and the conditional transfer to $E_b$ retain their separate field hypotheses. No prime asymptotic counterexample or unconditional terminal energy improvement follows.
