# R301 · Positive marked-column windows in the genuine prime cold orbit

Research worker report by Codex. The assignment is the single exported R300 call `prime-cold-marked-window` and its cold-window reassessment. The coordinator record and the four mission source digests match the export.

## Orbit and scope

For every prime $p\equiv1\pmod4$, let $n=(p-1)/2$, $T=\lceil n^{1/3}\rceil$, and $b=4T$. Write $j=\mathbf1/\sqrt n$, $k=Ke_0$, $r_t=\langle k,x_t\rangle$, $2\mu_t=\langle j,\phi_t\rangle$. In counting coordinates the original map is $x_{t+1}=(x_t+K\phi_t)/2$ from zero, with $\phi_t(0)=\sqrt{4+x_t(0)^2}$ and $\phi_t(i)=|x_t(i)|$ elsewhere. The unitary Fourier multiplier of $K$ is $s(h)=\chi_p(1-g^{2h})$ for a primitive generator $g$. Square controls use the same formula over the quadratic field. Reversing the sign of the multiplier negates every iterate by induction, preserves every activation, and preserves $r_t$ because both factors in its scalar product change sign. The question asks for one absolute constant for every integer $1\le m\le2T$, without any energy, visit or hinge qualification.

Let $I_m=[m,2m)\cap\mathbb Z$, $d=2m-1$, and $A_m=\sum_{t\in I_m}[r_t-2\mu_t]_+$. Freeze $z_i=\operatorname{sgn}(x_d(i))$ off mark (zero at a zero), $z_0=x_d(0)/\phi_d(0)$, and $c=4/\phi_d(0)$. Convexity gives $\sum_i\phi_t(i)\ge\langle z,x_t\rangle+c$, with equality at $d$. Thus the second screen is $B_m=\sum_{t\in I_m}[r_t-(\langle z,x_t\rangle+c)/\sqrt n]_+\ge A_m$. This supporting affine functional includes the marked intercept even when the endpoint mark vanishes. Changing side negates $z$ and keeps $c,A_m,B_m$ fixed.

## Reproduced screens before the correlation test

Binary64 values, with positive parts taken separately at every time. Each row covers both sides. All integer windows were evaluated in both columns, including the previously unscanned interior windows at the largest size. The prime and square of the last pair have different horizons.

| Field | $n,T$ | $\max A_m$ (argmax) | $\max B_m$ (argmax) | $B_4$ | $A_{2T}, B_{2T}$ | Times $t<b$ with true excess |
|---|---|---|---|---:|---|---|
| $10009$ | 5004, 18 | .34374866 (4) | .38866315 (4) | .38866315 | 0, 0 | 1–11 |
| $103^2$ | 5304, 18 | 1.97932766 (36) | 2.22208029 (36) | .40261760 | 1.97932766, 2.22208029 | 1–71 |
| $100049$ | 50024, 37 | .41164163 (4) | .45509308 (5) | .45275479 | 0, 0 | 1–16 |
| $317^2$ | 50244, 37 | 3.64796707 (74) | 3.85192442 (74) | .46503050 | 3.64796707, 3.85192442 | 1–147 |
| $1032193$ | 516096, 81 | .43244854 (4) | **.48076436 (5)** | .47474961 | 0, 0 | 1–23 |
| $1009^2$ | 509040, 80 | 5.89884382 (160) | 6.04392161 (160) | .48209324 | 5.89884382, 6.04392161 | 1–319 |

The dispatch statement “below .475” is reproduced on its stated subset. At $p=1032193$ the all-window maximum exceeds .475. This changes the finite comparator maximum only. The screen uses the unit mark and all physical sites. It advances the ordinary orbit by DCT-I on the even grid with endpoint counting weights one and interior weights two, and advances the reversed orbit separately by full-grid real FFT. The marked row was independently sampled by the defining cosine sum at $i=0,1,7,\lfloor n/3\rfloor,n/2$. Direct spatial marked readouts also agree with a full-grid multiplier readout on the independent orbit, including $t=b$. For example, on the largest prime $r_1,r_2,r_{163},r_{324}$ are .999998062, 1.499370518, 1.997216897, 1.997216916. All six pointwise energy residual maxima are below $5\cdot10^{-15}$ in this run. These are floating-point checks.

## What the frozen row must recover from the history

Use the *actual* time mask $D=\{t\in I_m:r_t>2\mu_t\}$. Put
\[
 \beta_s(D)=\sum_{t\in D,\ s<t}2^{s-t},\qquad
 H=\sum_{0\le s<d}\beta_s(D)\phi_s,\qquad a=Kz/\sqrt n .
\]
Here $H$ denotes the activation history in this section. Every prefix time down to zero contributes when selected by the geometric weight. Unrolling the true midpoint gives $\sum_{t\in D}x_t=KH$. By self-adjointness and $K^2=I-jj^*$, the frozen spatial row acting on this history is
\[
 K(k-z/\sqrt n)=e_0-\mathbf1/n-a,\qquad
 a_0=\langle k,z\rangle/\sqrt n,\qquad \sum_i a_i=0 .
\]
Define the marked work $P=(1-a_0)H(0)$, off-mark signed work $C_D=\sum_{i\ne0}a_i H(i)$, and
\[
 U_D=\|H\|_1/n+c|D|/\sqrt n,\qquad
 L_D=\frac1{\sqrt n}\sum_{t\in D}\big(\|\phi_t\|_1-\langle z,x_t\rangle-c\big)\ge0 .
\]
Summing the affine gap on $D$ gives $P-C_D-U_D$. Each of these time summands is positive by the supporting inequality. Restoring the tangent loss gives the exact identity
\[
                         A_m=P-C_D-U_D-L_D . \tag{1}
\]
For the full comparator $B_m$, instead use its own active set $D'=\{t\in I_m:r_t>(\langle z,x_t\rangle+c)/\sqrt n\}$ in $H,P,C,U$ and omit $L$. In particular $D\subseteq D'$. Testing $D$ suffices for the original upper bound and can retain substantially more information. On the three primes respectively, $m=12,17,24$ give $A_m=0$ but $B_m=.05733093,.21799813,.25237442$. These windows begin immediately after the last observed true positive time. Frozen endpoint agreement at $d$ does not preserve the positive-time mask.

**Two terms are uniformly small.** The energy identity below gives $\sum_{s<b}\mu_s\le b$. Since $0\le\beta_s\le1$ and $0<c\le2$,
\[
 0\le U_D\le (2b+2m)/\sqrt n=O(T^{-1/2}).
\]
Split $L_D=L_D^{\rm bulk}+L_D^0$ by sites. The exact bulk loss is $\sum_{t\in D,i\ne0}(|x_t(i)|-z_i x_t(i))/\sqrt n$, including endpoint zeros. The marked summand is $\big(\phi_t(0)-z_0x_t(0)-c\big)/\sqrt n$. For $q=p$ or a square control, the R298 bound $\|k\|_\infty\le L/\sqrt n$ with $L=\sqrt{q/n}$ gives
\[
 |x_{t+1}(0)|\le |x_t(0)|/2+L\mu_t,\qquad
 \sum_{t<b}|x_t(0)|\le2Lb.
\]
Consequently $0\le L_D^0\le(4L+2)b/\sqrt n=O(T^{-1/2})$. The small curved-mark tangent loss does not remove $H(0)$ from $P$.

**The first unpaid inequality in this representation** is the one-sided estimate
\[
 C_D+L_D^{\rm bulk}\ \ge\ (1-a_0)H(0)-O(1) \tag{2}
\]
on every genuine ordinary prime and every allowed $m$, for the physical $D$ above. By (1) and the two uniform error bounds, (2) is equivalent at this accuracy to the original window bound. Proving $C_D\ge P-O(1)$ on $D$ alone is a sufficient frozen-row approach. Proving it on $D'$ would bound the whole comparator. These implications need no prior assumption on the number or location of the active times.

There is an obstruction to dropping the weighted off-mark work in the sufficient approach. For any endpoint slopes, $|a_0|\le \|k\|_1/\sqrt n$. The single-column law already used in R298 gives $\|k\|_1/\sqrt n\to 2\sqrt2/\pi<1$ on the primes. Also $H(0)\ge 2\sum_{t\in D}(1-2^{-t})\ge2|D|-2$. Thus on any sequence of ordinary prime windows with unbounded $|D|$, the mark requires a positive constant times $|D|$ of payment, up to $O(1)$. Meanwhile replacing $H(i)$ for $i\ne0$ by its mean on those same sites gives exactly
\[
 C_D^{\rm flat}=-a_0\,\frac{\sum_{i\ne0}H(i)}{n-1}=O(b/\sqrt n).
\]
The last bound follows from $\|H\|_1\le2\sqrt n\,b$ and $|a_0|\le1$ by Cauchy–Schwarz. Thus a flat history with the correct off-mark first norm cannot supply this payment on a long active set. Existence of unbounded active sets on the primes is itself undecided. The exact target can also use $L_D^{\rm bulk}$. [R298 single-column law and entry estimate](gpt-finite-field-cold-terminal-energy-298.md)

## Prime arithmetic on actual positive times

For $p$ prime, set $H^\circ(0)=0$ and $H^\circ(i)=H(i)$ elsewhere. Use the unitary length-$n$ Fourier transform $F$ with negative phase. For $Q=(\mathbb F_p^\times)^2$, form the weight on $\mathbb F_p$
\[
 W(g^{2h})=\overline{(Fz)(h)}(FH^\circ)(h),\qquad W(u)=0\quad (u\notin Q).
\]
Parseval gives $C_D=n^{-1/2}\sum_{u\in\mathbb F_p}\chi_p(1-u)W(u)$. Both transforms in $W$ are real in the even orbit. With $e_p(v)=\exp(2\pi i v/p)$ and $\widehat W(v)=\sum_u W(u)e_p(-uv)$, additive inversion gives
\[
 C_D=\frac{1}{\sqrt{pn}}\sum_{v\ne0}\chi_p(v)e_p(v)\widehat W(v). \tag{3}
\]
Indeed $\sum_u\chi_p(1-u)e_p(vu)=e_p(v)\chi_p(-v)\sqrt p$ for $v\ne0$, using $p\equiv1\bmod4$, and the zero mode vanishes. This is an evaluation of the complete character factor. The orbit-dependent sign and size still reside in its pairing with $\widehat W$. [Quadratic Gauss sum evaluation, equation (1.2)](https://people.math.wisc.edu/~sgurevich/QR-IMRN.pdf)

The companion contracts the spatial row against $H$, forms $W$ with the actual endpoint and all geometrically weighted earlier activations, and independently sums both prime-field expressions. The prime windows below have the largest $m$ whose final time is at or before the last observed positive time. Every time in each chosen window is truly active. The square rows are the final windows, also entirely active. “Flat” preserves the total off-mark history mass. All entries are binary64.

| Field, $m$ | $a_0$ | Mark $P$ | True weighted $C_D$ | Flat | $U_D$ | $L_D$ | $A_m$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $10009$, 6 | .799195 | 2.39735 | 1.75421 | −.12223 | .32493 | .09299 | .22522 |
| $100049$, 8 | .794319 | 3.28770 | 2.80482 | −.05448 | .14044 | .13633 | .20611 |
| $1032193$, 12 | .789404 | 5.05411 | 4.69405 | −.02610 | .06651 | .20389 | .08965 |
| $103^2$, 36 | .774543 | 16.24874 | 12.08890 | −.72607 | 1.93776 | .24275 | 1.97933 |
| $317^2$, 74 | .784689 | 31.87857 | 26.72512 | −.50126 | 1.30153 | .20396 | 3.64797 |
| $1009^2$, 160 | .784258 | 69.05292 | 62.12085 | −.34442 | .88814 | .14508 | 5.89884 |

On the three prime rows, restricting (3) to $1\le |v|\le8$ (symmetric representatives mod $p$) gives $+.006879,-.001293,+.000353$. Summing absolute values over *all* modes gives $8.68877,30.61960,21.93425$, respectively. Thus this low-frequency truncation misses the observed positive work, and the triangle estimate has the wrong direction to supply the near-mark lower bound. Even the large positive work on the square controls leaves a visible remainder. What is missing in (3) is a signed lower estimate to **absolute additive error** against the true $P-L_D^{\rm bulk}$ in (2). A marginal law of $k$, a complete-sum modulus, or qualitative positivity of $C_D$ supplies no such comparison. These computations assert no limiting spectral distribution for $W$.

## Conditional energy transfer and the boundary times

Here $Kj=0$ and $K^2=I-jj^*$ since the multiplier is zero at frequency zero and has square one elsewhere. Applying $K$ to the update and evaluating at the mark, then applying the midpoint norm identity using $\|\phi_t\|^2=E_t+4$, gives the two exact recurrences
\[
 r_{t+1}=\tfrac12 r_t+\tfrac12\phi_t(0)-\mu_t/\sqrt n,\qquad
 E_{t+1}-E_t=2-2\mu_t^2-\|x_{t+1}-x_t\|^2 .
\]
In particular $\sum_{t<b}\mu_t^2\le b$ and $\sum_{t<b}\mu_t\le b$. Let $u_t=[2-r_t]_+$ and $g_t=[r_t-2\mu_t]_+$. Since $\phi_t(0)\ge2$, $u_{t+1}\le u_t/2+\mu_t/\sqrt n$. Summing, using $u_0=2$ and dropping the nonnegative terminal deficit, gives
\[
 \sum_{t<b}u_t\le4+2b/\sqrt n,\qquad
 [1-\mu_t^2]_+\le 2[1-\mu_t]_+\le u_t+g_t .
\]
The latter estimate also covers $\mu_t>1$. At $t=0$ one has $r_0=0$, $\mu_0=1/\sqrt n$ and $g_0=0$.

If every integer window on every ordinary prime has $A_m\le C$, use $I_{2^j}$ for all $j\ge0$ with $2^j<2T$, and add $I_{2T}=[2T,4T)$. The power-of-two windows reach at least $2T-1$, and the last window includes $b-1$. When $2T$ is itself a power of two the windows abut. In the other cases they overlap, which gives an upper bound because $g_t\ge0$. Thus
\[
 E_b\le 2\sum_{t<b}[1-\mu_t^2]_+
 \le 8+4b/\sqrt n+2C(1+\lceil\log_2(2T)\rceil).
\]
The finite small primes obey the same boundary argument. This implication uses the last update into $x_b$ and requires no extension past $b$. It yields $E_b/\sqrt T\to0$, excluding both an unbounded normalized-energy family and the critical lower bound $E_b\ge c_*\sqrt T$ for fixed $c_*>0$. The genuine decision hinge has $0\le g_i^{\rm hinge}\le |x_b(i)|$, so its norm divided by $T^{1/4}$ also tends to zero. The implication is one-way. The R298 unconditional linear energy envelope and the genuine first-iterate failure of $r_t\le2\mu_t$ remain the baseline. [R298 audit](gpt-independent-audit-298.md) · [R300 scoped acceptance](round-300-acceptance.json)

## Replay

From the repository root, the first command runs both screens with all integer $m$ and checks the recurrences, direct samples, independent reversed orbit, pointwise tangent majorization, and dyadic cover. The second also prints the actual-time history contractions, marked and off-mark losses, tangent-only mass, and the three prime additive completions. Both commands use the existing field generators. Full even-grid histories at the largest prime occupy about 640 MiB. The checks use NumPy 2.3.5 and SciPy 1.16.3 in the repository environment.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-301-marked-window.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-301-marked-window.py --history
~~~

[Exported mission](../coordination/missions/round-301/prime-cold-marked-window.md) · [Reassessment](../coordination/checkpoints/round-300-cold-marked-window-reassessment.md) · [Replay companion](paley-301-marked-window.py)

## Verdict

**Inconclusive for the uniform prime window bound.** The all-window replay confirms the prime/square separation and raises the largest observed prime tangent maximum to .48076436. The frozen tangent gives a positive sum on a prime window whose true sum vanishes. On the actual positive-time mask, the marked curvature loss and the constant-mode and intercept terms are paid uniformly. The outstanding quantity is the signed off-mark history correlation in (2), allowing the exact off-mark tangent loss. The prime additive Fourier expansion evaluates the character factor. The signed lower bound matching the marked work to bounded additive error remains open. The growing-energy and decision-hinge branches remain open. This is a worker diagnosis of the single assignment.
