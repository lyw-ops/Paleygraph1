# R302 independent mathematical audit

**Both prime estimates remain open. There is a one-way dependency that the blind review missed: the clipped short-prefix estimate in A implies the full-horizon signed budget in B.** The implication uses a mixed contact between the short prefix and the entire horizon. Passing through the terminal energy bound alone loses the marked-coordinate information needed for it. I found no converse.

The two workers still pursued different unpaid estimates. B investigates its budget directly and can succeed even if A’s stronger prefix condition fails. I would retain both calls and change the dependency record and closeout rule: **a proof of A settles B’s target; a proof of B leaves A open.** Neither report proves its prime premise. Both finite sign obstructions survived independent outward computation.

## Scope and integrity

I retained the zero-tool assessment before reading the pre-dispatch snapshot. I then read the workflow, both archived reports, their missions and briefs, the separate post-freeze clarification, the coordinator comparison, and the relevant frozen R237–R301 inputs. I used the isolated checkout, its sibling manifest, and the supplied Python environment. All computations ran read-only with bytecode writes disabled.

- **84 of 84 distinct files matched SHA-256 before and after replay.** The checkout contained exactly the 84 listed files. The sibling manifest digest was `dac6aaf7cfb896cb8dba1d5df1b12c6ea13bf870f762c3e87a89d9ad8bbf0f7a`.
- The two mission exports and the pre-dispatch snapshot bind the supplied `coordination/round-301.json` at `e74e9fbb7d2da20e7b01ed79ecd4a08d6c35d287f59e633531e78d4139a7f4e7`. The R300 acceptance digest agrees across references, but its bytes are absent. The workers’ 66-input statements concern their earlier isolates. The independently checked count here is 84.
- The single-column angular law and R237 four-column estimate enter as inherited mathematical inputs in their frozen scope. I checked their normalization and use here. Their underlying external proofs were outside the audit.

## Common orbit and time conventions

For a genuine prime \(p\equiv1\pmod4\), put \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lceil T^{3/4}\rceil\), and \(b=4T\). All norms use counting measure. With \(j=\mathbf1/\sqrt n\), the ordinary real symmetric multiplier \(K\) satisfies \(K^2=I-jj^*\). Set \(k=Ke_0\). On square controls the character is the quadratic character of the extension field.

Both lanes start from zero and use
\[
m_t=\phi_t(0)=\sqrt{4+x_t(0)^2},\qquad
\phi_t(i)=|x_t(i)|\quad(i\ne0),\qquad
x_{t+1}=(x_t+K\phi_t)/2 .
\]
Every state is centered. Changing \(K\) to \(-K\) negates every \(x_t\), preserves every \(\phi_t\), and preserves \(r_t=(Kx_t)(0)\). With \(2\mu_t=\langle j,\phi_t\rangle\), \(E_t=\|x_t\|_2^2\), and \(\delta_t=x_{t+1}-x_t\), the two exact recurrences are
\[
2r_{t+1}-r_t=m_t-\frac{2\mu_t}{\sqrt n},\qquad
E_{t+1}-E_t=2-2\mu_t^2-\|\delta_t\|_2^2 .
\]
The first follows by applying \(K\) to the update. The second uses the midpoint identity and \(\|\phi_t\|_2^2=E_t+4\).

## A. Clipped short prefix

**The first unpaid estimate** is \(\limsup B_{\rm keep}/\sqrt T\le0\) on the genuine primes, with the original signed receiver and the full orbit. It is equivalent to
\[
Q_\lambda=\frac n{a+1}\sum_{t=0}^{a}\sum_i
x_t(i)^2\min\{x_t(i)^2,\lambda^2\}=o(\sqrt T),
\qquad \lambda^2=T/n.
\]
The state at zero contributes zero. The one-step tests use \(0\le t<a\), retain the denominator \(a+1\), and include the receiver at \(x_a\).

### Displacement deletion and the signed test

Write \(A u=(a+1)^{-1}\sum_{t<a}u_t\), \(v_t=\mathbf1_{i\ne0}|x_t|\), \(y_t=Kv_t\), \(f_t=\psi_\lambda(x_{t+1})\), and \(q(s)=s\psi_\lambda(s)\). The even primitive \(\Phi\) of \(\psi_\lambda\) satisfies \(q/4\le\Phi\le q/2\). Its supporting-line inequality at \(|x_{t+1}(i)|\), tested against \(|x_t(i-d)|\), gives
\[
nA\sum_i |f_t(i)|\,|x_t(i-d)|
\le Q_\lambda-\frac n{a+1}\sum_i\Phi(x_a(i))\le Q_\lambda .
\]
The displacement disappears in the spatial sum. The zero start fixes the sign of the time boundary.

Since \(K\phi_t=2x_{t+1}-x_t\), the full signed work lies between \(Q_\lambda\) and \(3Q_\lambda\). Removing its explicit \(m_tk\) contribution costs \(O(Q_\lambda^{3/4})\) by Hölder, \(|\psi_\lambda|^{4/3}\le q\), \(n\|k\|_4^4=O(1)\), and \(A m_t^4=O(1)\). The last bound uses the lag estimate: the variance of \(\mu\) on any time block is bounded by summing the squared lag differences. Dyadic subdivision gives a geometric tail about the block mean and a bounded prefix fourth moment, including time \(a\). The entry recurrence transfers this bound to the mark.

Deleting fixed physical displacements of total \(|k|\)-mass at most \(1/2\) therefore gives
\[
\tfrac12Q_\lambda-O(Q_\lambda^{3/4})\le B_{\rm keep}
\le\tfrac72Q_\lambda+O(Q_\lambda^{3/4}).
\]
Absorbing the error on the left proves the reverse implication from the one-sided test. The deletion changes only the tested convolution.

For each **fixed** \(L\ge1\), the limiting law \(\sqrt n|k(d)|\Rightarrow\sqrt2|\cos\theta|\) puts positive mass below \(1/(4L)\). Eventually the smallest \(\lfloor L\sqrt n\rfloor\) entries together cost at most \(1/4\). Thus the maximal sorted deletion has \(|S_p|/\sqrt n\to\infty\). No rate for a threshold varying with \(p\) follows. The three prime replays deleted \(405,2246,13032\) displacements.

### Exact clip subtraction and tensor obstruction

Center the input as \(w_t=v_t-\mathbf1\sum_i v_t(i)/n\), so \(Kw_t=y_t\). The centered marked entry participates in the distinct tuples. With \(U_j=k^{\odot j}*w_t^{\odot j}\), Newton’s identity gives the repeated-index contribution
\[
R_t=n\sum_i(6U_2y_t^2-8U_3y_t-3U_2^2+6U_4)(i).
\]
In particular the ordered distinct term is \(24e_4\) at each output, with the external factor \(n\). If \(H_t=n\sum_i y_t(i)^2(y_t(i)^2-\lambda^2)_+\), the exact identities are
\[
D_\lambda=A(D_t^{\rm inst}-H_t)=C_\lambda-A R_t,\qquad
C_\lambda=nA\sum_i q(y_t(i)).
\]

The entry bound and centering give \(|R_t|\ll\|y_t\|_2^4\). For example, \(\|U_2\|_\infty\ll\|w_t\|_2^2/n\), \(\|U_3\|_2\ll\|w_t\|_2^3/n\), and \(\|w_t\|_2=\|y_t\|_2\). On the low output, interpolation between \(\ell^1\) and \(\ell^4\), followed by time Hölder, costs \(O(C_\lambda^{2/3})\). On the high output, the mean squared norm is at most \(C_\lambda/T\) and the pointwise squared norm is at most \(2a\). Hence
\[
|C_\lambda-D_\lambda|\ll C_\lambda^{2/3}+(a/T)C_\lambda.
\]
Also \(1+C_\lambda\asymp1+Q_\lambda\). One direction uses \(y_t=2x_{t+1}-x_t-m_tk\) and doubling of \(\Phi\). The other uses the zero-start geometric expansion of \(x_{t+1}\), whose time weights have row and column sums at most one. The explicit mark costs \(O(1)\) in potential. Since \(a/T\to0\), these comparisons establish the claimed little-\(o\) equivalence with the **signed** \(D_\lambda\).

I also recover both absolute-value obstructions.

- At \(t=1\), \(v_1=|k|\mathbf1_{i\ne0}\). Centering the two translates in \(|k|*v_1\) gives a uniform limiting lower bound \(16/\pi^2-1>0\). The marked recurrence gives \(r_2\ge3/2-o(1)\), hence the entry bound forces \(\|x_2\|_1\gg\sqrt n\) and \(\|\psi_\lambda(x_2)\|_1\gg n^{-1/2}\). This single step costs \(\gg\sqrt n/(a+1)\asymp T^{3/4}\) if all physical signs are dropped. Taking absolute values after convolution costs only \(O(T^{1/4})\) at that step.
- For the time-averaged tensor, take \(h=\lceil a/10\rceil\), \(g_i=n|k_i|/\sqrt p\le1\), and \(W_L=A_Lw_t^{\otimes4}\), retaining the original denominator. On \([h,a)\), \(r_t\ge2-o(1)\), and the ordinary tail mean of \(\mu_t\) is at most \(\sqrt{a/(a-h)}\). Subtracting the centering cost in \(\langle g,w_t\rangle\) leaves a positive multiple of \(\sqrt n\) in tail mean because \((2\sqrt2/\pi)\sqrt{10/9}<1\). Jensen gives a fourth-power test \(\gg n^2\) against this **single fixed product** for either the tail or the full prefix. Collisions cost at most \(6A_L\|w_t\|_2^2\|w_t\|_1^2=O(an)=o(n^2)\). The prefix fourth moment gives the matching upper bound. Thus \(\sum_{\rm distinct}|W_L|\asymp n^2\) even after temporal signs have been averaged.
- For \(M_I=n\sum_i\prod_j k(i-i_j)\), conversion from the normalized column mean multiplies by \(p^2/n^2\). The R237 envelope \(C p^{-1/2}\) consequently gives a tuplewise absolute majorant of order \(p^{3/2}\). The exact subtraction has \(A_LH_t=O(na)=o(p^{3/2})\). This proves failure of that majorization procedure. The actual contraction \(\sum_I M_IW_L(I)\) can still cancel.

### Conditional energy transfer and square controls

Choose \(r\in[\lceil a/4\rceil,\lfloor a/2\rfloor]\) with \(n\sum_i q(x_r(i))\ll Q_\lambda\). Write
\[
P=Q_\lambda^{1/4},\quad V=(Q_\lambda/T)^{1/2},\quad U=P+V,
\qquad M=\max_{a\le c\le b}\|x_c\|_2 .
\]
The low and high parts of \(x_r\) have \(\ell^4\) and \(\ell^2\) norms bounded respectively by \(O(n^{-1/4}P)\) and \(O(V)\). The corresponding average bounds hold on fixed-fraction prefix intervals.

For \(I=[0,r)\), \(J=[r,c)\), put \(d_I=x_r/r\), \(d_J=(x_c-x_r)/(c-r)\), and \(X_I=\bar x_I,\ X_J=\bar x_J\). The mixed contact error is exactly
\[
R_{IJ}=\langle d_I,X_J\rangle+\langle X_I,d_J\rangle+2\langle d_I,d_J\rangle.
\]
The two directed mark contacts total at least two by the reciprocal marked factors \((\phi_t(0)\pm x_t(0))/2\). With \(u=\bar\mu_I\le1\) and \(v=\bar\mu_J\), this gives \(2\le2uv+R_{IJ}\), hence \(1-v^2\le R_{IJ}\). The energy identity gives \(E_c\le E_r+2(c-r)R_{IJ}\), including when \(R_{IJ}<0\).

Here \(\|X_J\|_1\ll\sqrt n\) and \(\|X_J\|_2\ll U+M\). Interpolating to \(\ell^{4/3}\) bounds the first contact after multiplication by \(c-r\) by \(O((b/a)[P(U+M)^{1/2}+V(U+M)])\). The other contacts cost \(O(U(U+M))\). Maximizing and applying Young gives
\[
M^2\ll U^2+((b/a)P)^{4/3}+((b/a)V)^2,\qquad
E_b\ll1+Q_\lambda+T^{1/3}Q_\lambda^{1/3}.
\]
Thus A would control the whole tail maximum as well as \(E_b\).

For \(q=\rho^2\), the centered indicator of the physical annihilator of \(\mathbb F_\rho^\times\) has ordinary eigenvalue \(+1\). Its size is \(m=(\rho+1)/2\asymp\sqrt n\). Summing the projected recurrence gives a comb sum at time \(t\) of at least \(t/4-\frac12\sum_{s<t}|x_s(0)|\) for large \(\rho\). The mean marked depth through \(a\) is at most \(\lambda+(Q_\lambda/T)^{1/2}\). If \(Q_\lambda\le cT\) for small fixed \(c\), the late-half comb sum is \(\gg a\). Low sites contribute at most \(m\lambda\asymp T^{1/2}=o(a)\). High sites therefore have squared norm \(\gg a^2/m\asymp1\), costing \(\gg n\lambda^2=T\) at each such time. The other branch already has \(Q_\lambda>cT\).

This verifies **\(Q_\lambda\gg T\) on growing square orders**, on both sides. The post-freeze clarification correctly replaces the earlier brief’s \(Q_\lambda/\sqrt T\) and \(T^{1/4}\) by \(Q_\lambda/T\) and \(T^{1/2}\) at the selected cap.

## B. Full-horizon signed budget

**The first unpaid estimate** is
\[
W_G+\frac b4\langle k,F^\circ\rangle^2
\le B_{\rm opp}+o(\sqrt T)
\]
on the genuine primes, with \(B_{\rm opp}=b\sum_{i\ne0}P_iN_i\) over all off-mark sites. It is equivalent to \(\limsup S_b/\sqrt T\le0\).

At \(t=0\), \(r_0=0\), \(2\mu_0=2/\sqrt n\), and \(x_1=k\). The sum \(S_b=\sum_{t=0}^{b-1}(r_t-2\mu_t)\) includes that negative first summand. Its last summand uses \(x_{b-1}\); the last update enters \(r_b,E_b\), and \(V_b=\sum_{t<b}\|\delta_t\|^2\). Write \(m=\bar\mu\) and \(J_0=2r_b+2bm/\sqrt n\). Summing the two recurrences gives
\[
S_b+J_0=b(F(0)-2m)
=\frac{E_b+V_b}{2}+\sum_{t<b}(1-\mu_t)^2+\sum_{t<b}(m_t-2),
\qquad F=\bar\phi .
\]

**Endpoint scale.** The midpoint loss for two orbits controls \(2(\Delta\mu)^2\) as well as the squared increment difference. Comparison with an \(h\)-step translate gives \(\sum_s(\mu_{s+h}-\mu_s)^2\le E_h/2\le h\) over the available range. Adjacent length-\(h\) block means differ by at most one. Doubling a block ending at \(t\) therefore changes its mean by at most \(1/2\) per doubling. The largest such dyadic block has mean at most \(\sqrt2\) by the prefix energy budget. This proves the stated logarithmic pointwise bound. The entry recurrence then gives \(\max_{t\le b}|x_t(0)|=O(\log(2+T))\), while summing that recurrence gives a bounded mean marked depth. Thus \(F(0)=O(1)\), \(2\le D_0=F(0)+2m=O(1)\), \(r_b=O(\log(2+T))\), and \(2bm/\sqrt n=O(T^{-1/2})\).

In particular \(\liminf S_b/\sqrt T\ge0\) unconditionally. B’s upper limit is equivalent to all four nonnegative budgets in the displayed identity being \(o(\sqrt T)\). Small \(E_b\) alone does not give the other three through this identity.

**Exact opposite-sign credit.** Set \(X=\bar x\). Summing the update gives \(KF=X+2x_b/b\). Off mark, \(F_i=P_i+N_i\) and \(X_i=P_i-N_i\), where \(P_i,N_i\) are the time means of the positive and negative parts. Hence \(F_i^2-X_i^2=4P_iN_i\). The credit pairs opposite signs at the same site in either chronological order. Squaring the summed update, restoring the missing constant mode, and factoring \(F(0)^2-4m^2\) gives
\[
S_b=\frac4{D_0}\left(\langle X,x_b\rangle+
\frac b4X(0)^2+\frac{E_b}{b}-B_{\rm opp}\right)-J_0 .
\]
The sign of the credit is negative. The marked square uses the signed mean \(X(0)\), and the denominator uses the actual mean soft activation.

**Truncation and signed mark.** For \(H=\sum_{t<b}2^{t-b}\phi_t\), one has \(x_b=KH\). Consequently
\[
\langle X,x_b\rangle+E_b/b
=\langle F,H\rangle-\langle j,F\rangle\langle j,H\rangle-E_b/b .
\]
Removing the marked product, constant-mode correction, and endpoint energy costs \(O(G)\), where \(G=\log(2+T)\). Keeping only off-mark sites with **both** \(\sqrt nF_i>G\) and \(\sqrt nH_i>G\) loses at most \(G(\langle j,F\rangle+\langle j,H\rangle)=O(G^2)\). All sites retain their opposite-sign credit.

Finally \(a_k=\langle k,F^\circ\rangle\) satisfies \(X(0)=a_k+k_0F(0)-2x_b(0)/b\). Since \(|k_0|=1/n\) and \(X(0),a_k=O(1)\), replacing \(bX(0)^2/4\) by \(ba_k^2/4\) costs \(O(G)\). This proves the report’s two-sided \(O(G^2)=o(\sqrt T)\) error. On ordinary primes \(a_k=n^{-1}\sum_h\chi_p(1-g^{2h})\widehat{F^\circ}(h)\) with the negative-phase DFT. The reverse side negates \(a_k\). Taking absolute values inside this pairing gives off-mark mass at least \(F(0)-J_0/b-O(1/n)\ge2-o(1)\), by the summed marked recurrence. Squaring that majorant costs at least \((1-o(1))b\). It cannot establish small signed imbalance.

## The dependency missed in the blind review

The short prefix can be tested against **the entire horizon**, including their overlap. This retains information that the energy transfer discards.

Keep A’s representative \(r\), let \(I=[0,r)\), and use \(X,F,m\) for means over \([0,b)\). Put \(F_I=\bar\phi_I\), \(u=\bar\mu_I\), \(d_I=x_r/r\), \(d=x_b/b\). Applying \(K\) to the two means and taking their inner product gives exactly
\[
\frac{\langle F_I,F\rangle-\langle X_I,X\rangle}{2}
=2um+R,\qquad
R=\langle d_I,X\rangle+\langle X_I,d\rangle+2\langle d_I,d\rangle .
\]
No disjointness is used. All off-mark contributions on the left are nonnegative. Since \(F_I(0)\ge2\), keeping the mark yields
\[
2um+R\ge F(0)-\tfrac12X_I(0)X(0).
\]
Set \(\Delta=F(0)-2m\). Both full and short means satisfy \(m,u\le1\). Jensen at the soft mark gives \(X(0)^2\le F(0)^2-4\le(F(0)+2)\Delta\). Thus
\[
0\le\Delta\le |R|+\tfrac12|X_I(0)|\sqrt{(F(0)+2)\Delta},
\qquad
b\Delta\le2b|R|+\tfrac b4(F(0)+2)X_I(0)^2 .
\]

Both costs on the right are controlled by A.

1. The short-block marked square satisfies
   \[
   X_I(0)^2\le\frac1r\sum_{t<r}x_t(0)^2
   \le\lambda^2+\frac{a+1}{r}\frac{Q_\lambda}{T}.
   \]
   Hence \(bX_I(0)^2=O(T^2/n+Q_\lambda)=o(\sqrt T)\) under A.
2. The full mean has \(\|X\|_1\le2\sqrt n\) and \(\|X\|_2\ll U+M\). The same low/high test at \(x_r\) as in A gives
   \[
   b|R|\ll (b/r)\{P(U+M)^{1/2}+V(U+M)\}+UM+(U/r)M.
   \]
   Under A, \(P=o(T^{1/8})\), \(V=o(T^{-1/4})\), \(U=o(T^{1/8})\), \(M=o(T^{1/4})\), and \(b/r=O(T^{1/4})\). Even the largest product is \(o(T^{1/4+1/8+1/8})=o(\sqrt T)\).

Since \(F(0)=O(1)\) and \(S_b+J_0=b\Delta\), this proves
\[
\boxed{Q_\lambda=o(\sqrt T)\quad\Longrightarrow\quad S_b=o(\sqrt T).}
\]
I also checked the mixed identity on all six fields and both sides. The largest binary64 residual was below \(9\times10^{-16}\). The implication rests on the displayed inequalities.

The snapshot records an assessed comparison with empty candidate lists. The reports indeed use no common unpaid estimate as an input at the same scope. The stronger closeout fact is that success in A would discharge B’s inequality as well. An asymptotic refutation of B would therefore refute A. Failure of A’s absolute-envelope argument says nothing against B. This is a dependency assessment of the proposed work; the snapshot establishes no launch chronology.

## Replay commands and outcomes

From the isolate root, I ran the archived commands with the supplied interpreter.

```sh
PY=/Users/lyuyuwei/Paley/.venv/bin/python
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1

"$PY" -B research/paley-302-clipped-prefix-screen.py --large
"$PY" -B research/paley-302-clipped-prefix-screen.py --large --diagnostics
"$PY" -B research/paley-302-clipped-prefix-screen.py --check-last-square
"$PY" -B research/paley-302-clipped-prefix-sign.py
"$PY" -B research/paley-302-signed-marked-budget-check.py
"$PY" -B research/paley-302-signed-marked-budget-check.py --extra-pair
"$PY" -B research/paley-302-signed-marked-budget-check.py --extra-pair --timeline
"$PY" -B research/paley-302-signed-marked-budget-enclose.py
```

All passed. Independently, I generated the field symbols by enumerating the cyclic square subgroup and testing membership of \(1-g^{2h}\), including in independently constructed quadratic extensions. I advanced each side from zero on the inversion-even grid by DCT-I, with counting weights one at each endpoint and two in the interior. This reconstruction covered **all three pairs, both signs, both horizons**. Each row below held on both sides. All six observable columns are divided by \(\sqrt T\).

| Field | \(T,a,b\) | \(Q_\lambda\) | \(B_\lambda\) | \(B_{\lambda,\rm full}\) | \(C_\lambda\) | \(D_\lambda\) | \(S_b\) |
|---|---|---:|---:|---:|---:|---:|---:|
| \(10009\) | 18, 9, 72 | 6.50474720 | 1.84146180 | 6.94421726 | .52507298 | −.02650631 | −.20543851 |
| \(103^2\) | 18, 9, 72 | 6.66660314 | 1.96223499 | 7.13310024 | .61038887 | +.03297207 | +.72072171 |
| \(100049\) | 37, 16, 148 | 7.33568305 | 2.53750235 | 7.55901813 | .69666313 | −.01602873 | −.01828823 |
| \(317^2\) | 37, 16, 148 | 7.76309705 | 2.89607499 | 8.01861052 | .97868766 | +.19774098 | +.91338372 |
| \(1032193\) | 81, 27, 324 | 6.08084889 | 2.22994415 | 6.17542244 | .62653818 | −.00954695 | +.03252970 |
| \(1009^2\) | 80, 27, 320 | 6.70043849 | 2.71211146 | 6.81899224 | .97119119 | +.27787169 | +.97610398 |

**Last-square discrepancy.** The frozen A brief prints `+.27787170`. The archived full-grid replay prints `+.27787169`; the archived DCT-I calculation gives `+.277871686203`, which rounds to `+.27787169`. The independent field reconstruction also gives `+.27787169` at eight places. This resolves which digits the supplied calculations reproduce. The packet does not establish the origin of the brief’s last digit or certify that large-square decimal outwardly.

**B’s third pair.** The independent normalized splits on \([0,T)\) and \([T,4T)\) were approximately \(+.10716565,-.07463595\) for the prime and \(+.16509704,+.81100695\) for the square. The positive prime **total** agrees with the clarification. The independently reconstructed \(W_G\) values were \(0.946212867\) and \(9.402910365\), with opposite-sign credits \(0.418179201\) and \(0.405114045\). The archived square replay places \(8.838665342\) of its high-site product on the subfield shell. These are finite binary64 diagnostics.

### Independent outward checks

**A, \(p=37\).** I checked the order of 2, rebuilt the character using Euler’s criterion, formed the column by inverse Acb DFT at 192 bits, and directly enumerated all \(\binom{18}{4}\) subsets at each output. Multiplication by \(24n\) restores ordered tuples and counting normalization. This uses neither the archive’s elementary-symmetric recurrence nor the screen’s Newton subtraction. The full physical update gives:

| \(t\) | Ordered distinct term, approximate center | \(H_t\), approximate center |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | .011639855983247179 | 0 |
| 2 | .424250901220945644 | .205517095197865885 |

With \(T=a=3\), \(\lambda^2=1/6\), and denominator **four**, the independent outward balls verify
\[
0.05137<A H_t<0.05139,\qquad
0.03325<D_\lambda/\sqrt3<0.03326 .
\]
This refutes \(D_\lambda\le0\) at every prime, with strictly positive clip subtraction.

**B, \(p=209953\).** I checked the archived 128-bit propagation. If \(z\) is the point center and the exact state lies within counting-\(\ell^2\) radius \(\rho\), nonexpansiveness carries this uncertainty through one update at cost at most \(\rho\). A real interval image of \(z\) with maximal coordinate radius \(e\) therefore permits recentering at radius \(\rho+\sqrt n\,e\). Both \(m_t\) and \(2\mu_t\) are 1-Lipschitz in this norm. Inflating each by the current radius before applying the marked recurrence encloses the signed sum. The archived final radius was \(6.554734\times10^{-29}\) rounded upward to the shown precision, below the claimed \(6.56\times10^{-29}\).

I independently ran 144-bit arithmetic with primitive generator 11, inversion-even transforms, and a different readout. I summed \(m_t-(1+1/\sqrt n)2\mu_t\) and subtracted \(2\langle k,x_b\rangle\) at the end. The accumulated readout error is bounded by \((2+1/\sqrt n)\sum_{t<b}\rho_t+2\rho_b\). After all 192 updates the independent state radius was below \(5.07\times10^{-34}\). The resulting balls were
\[
\begin{aligned}
S_b&=0.010637440776125225754582882686\ \pm 2.28\times10^{-31},\\
S_b/\sqrt{48}&=0.0015353823238961501766719235484\ \pm 3.72\times10^{-32}.
\end{aligned}
\]
They verify both reported outward inequalities. This refutes \(S_{4T}\le0\) at every admissible prime. A single positive value is compatible with the proposed limsup.

## Verdict

The analytic reductions, square obstruction, and two finite prime counterexamples hold in their stated scopes. The audit adds the conditional implication **A ⇒ B**, with no established reverse implication. The remaining arithmetic work is A’s signed clipped prefix contraction, or, for the weaker B target, the full-horizon high-site and signed-mark comparison against opposite-sign credit.

**The first gate remains open.** Neither asymptotic prime estimate, the R301 uniform positive-window bound, exclusion of growing normalized energy, nor exclusion of a cofinal decision-scale hinge has been proved. Either prime target would give \(E_{4T}=o(\sqrt T)\) and hinge norm \(o(T^{1/4})\). That would exclude the corresponding qualifying fibers by their hypotheses.

**Original R287 (7) remains unpaid.** It retains both directed crossings, the signed quotient, the full receiver price once, the exceptional-prime corrections, and the qualifying-prime limit first at fixed \(M\). Neither lane pays a fixed fraction of that signed comparison. **The ordinary prime Lovász theta limit remains open.**
