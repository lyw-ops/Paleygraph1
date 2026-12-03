# R295 · Signed work of the surviving recent warm sites

Independent investigator draft by Codex for `cand:delayed-window-negative-tail`. The reference is the [R294 independent audit](gpt-independent-audit-294.md) and its [checkpoint](../coordination/checkpoints/round-294.md). All ten coordinator, checkpoint and source digests in the mission matched the initial checkout.

**Result.** All surviving recent sites can be removed for \(\ell\le s<D_*=\lfloor T/(k^2h^8G^4)\rfloor=T^{1-o(1)}\). Later, any whole class with centered-adjoint loss at least \(1/D_*\) is paid for its recent sites, irrespective of their number. Long isolated passages satisfying (7) and a further number of sites per class are also paid. The total change is \(O_M(N/G)\). The unresolved signed sum (10) is confined to crowded late cells with nearly unit centered slopes.

## Physical data and deletion order

Use counting norms, the genuine symmetric Paley kernel at primes \(p\equiv1\pmod4\), \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ N=N_T=T^{1/4},\ G=\log(2+T)\). The cold and warm midpoint orbits \(x,y\) start at zero, with a common unit mark and bulk floors \(0,1/(nT)\). Fix \(\eta,\varepsilon,c_*,C_*>0\), impose \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\) and the original off-mark hinge \(H=\|g\|\ge\varepsilon N\) at \(x_b\). Take qualifying primes first at each sufficiently large fixed \(M\), then \(M\to\infty\). Write \(a_0=\lfloor\sqrt T\rfloor,\ b=4T,\ q=\lfloor a_0/G\rfloor,\ m=b-q,\ S=\operatorname{supp}g\).

An empty bank gives zero recent work. Otherwise use the real \(k>0\) surviving orders, \(\ell=\lfloor N^2/(kG^2)\rfloor,\ h=\lceil G\rceil,\ R_e=\lfloor n/(e k G^2h^2 T)\rfloor,\ A=\lfloor N/(G\sqrt k)\rfloor\). For each \(\ell\le s<m\) and each class \(C\bmod e\), remove positives on \(C\cap S\) when \(s>a_0\), then the largest \(R_e\) remaining recent magnitudes of each sign, then the largest \(A\) remaining magnitudes of each sign, taking all if fewer. Use increasing site index to break an exact magnitude tie at a cutoff. The estimates apply to any fixed permitted tie rule. Write \(P_\sigma\) for the persistent surviving mass and \(D_\sigma\) for the recent surviving mass, in physical counting units, \(\sigma=+,-\). Thus \(U'=\min_\sigma(P_\sigma+D_\sigma)\) and \(U''=\min_\sigma P_\sigma\). Every probe below is computed once on the original full warm input.

For clarity, \(z=\mathcal A_e y_s\) on the whole periodic grid, \(f=1/(nT)\), \(t_0=|z|+\mathcal A_e(\sqrt{y_s^2+4f}-|y_s|)-2\sqrt f\), and \(D_s^e\) has diagonal \(zt_0/\max(z^2,t_0^2)\) with double zero assigned zero. Use the complete R294 bank injections from the two windows. Keep each \(b_j\) at \(j<m\) and gather only the tests with \(j\ge m\) by sum at \(m\). With their exact-order injections \(b'_{e,j}=\Pi_e\widetilde b_j\), propagate \(\lambda_{e,m}=b'_{e,m}\), \(\lambda_{e,s}=b'_{e,s}+(I+D_s^e K)\lambda_{e,s+1}/2\), \(Q_{e,s}=K\lambda_{e,s+1}\). R294 gives \(\|Q_{e,s}\|_2\le B_e\), \(\sum_eB_e^2=O_M(1)\), \(k\le T^{o(1)}\). The raw minority mass is already in the normalization in which its contraction has coefficient \(Q_{e,s}(C)\).

## The exact reversed sum

On one cell put \(Z_0=P_+-P_-\), \(Z_1=Z_0+D_+-D_-\). Let \(a=(|Z_1|-|Z_0|)/(Z_1-Z_0)\) for unequal endpoints, and \(a=\operatorname{sgn}(Z_0)\) for equal endpoints, including \(\operatorname{sgn}(0)=0\). Assign \(\omega_+=(1-a)/2,\ \omega_-=(1+a)/2\) separately on each cell. The formula for a minimum in terms of the absolute difference gives the exact identity
\[
 U'-U''=\omega_+D_++\omega_-D_-,\qquad 0\le\omega_\pm\le1.                 \tag{1}
\]
It includes a change of minority during the deletion.

At a surviving recent site set \(\sigma=\operatorname{sgn} y_s(i)\), \(u=\max\{t<s:\sigma y_t(i)\le0\}\), so \(1\le s-u\le h\). For \(\delta_r=y_{r+1}-y_r\), put
\[
 c_{sir}=
 \begin{cases}
 y_{u+1}(i)/\delta_u(i),& r=u,\\
 1,&u<r<s,\\
 0,&\text{otherwise}.
 \end{cases}
\]
The denominator is nonzero and the first coefficient lies in \((0,1]\), also when \(y_u(i)=0\). Thus \(|y_s(i)|=\sigma\sum_r c_{sir}\delta_r(i)\), even if later increments reverse direction. Write \(E_{e,s}\) for the surviving recent sites, with the three earlier deletions frozen, and \(C_e(i)=i\bmod e\). The exact coefficient and the test are
\[
 V_r(i)=\sum_{s=\max(\ell,r+1)}^{\min(m-1,r+h)}\ \sum_{e:\ i\in E_{e,s}}
 Q_{e,s}(C_e(i))\,\omega_{\sigma,e,s,C_e(i)}\,\sigma\,c_{sir},
 \qquad
 \boxed{\left|\sum_{r=(\ell-h)_+}^{m-2}\langle\delta_r,V_r\rangle\right|\stackrel{?}{=}o_M(N).}       \tag{2}
\]
Here \(\sigma\) is evaluated at \((s,i)\). Finite interchange gives equality of the scalar inside the bars with \(\sum Q(U'-U'')\), including increments before \(\ell\). There is no projection of a site mask back onto its grid. Below a restriction of (2) always keeps the same secant weights. If one instead actually deletes a chosen subset and recomputes the two minima, its change is also bounded by the total removed magnitude on both signs.

Taking the triangle inequality in (2) and only using the R294 speed \(\|\delta_r\|\ll(1+r)^{-1/4}\) costs \(O_M(h\sqrt{k}T^{3/4})\) without a density restriction. Restricting at each time to fraction \(\rho\) per class inserts \(\sqrt\rho\), by periodicity of the probe. This is precisely the old restriction argument at \(\rho\asymp1/(kG^2h^2T)\). The estimates below gain from comparing a physical orbit to its own time translate.

## A squared-height estimate uniform in the number of recent sites

For an integer lag \(j\) put \(u_v=y_{v+j}-y_v\), \(d_v=\phi^w(y_{v+j})-\phi^w(y_v)\). The physical midpoint rule and \(\|K\|\le1\) give
\[
 \|u_v\|^2-\|u_{v+1}\|^2
 =\|u_{v+1}-u_v\|^2+\tfrac12(\|u_v\|^2-\|K d_v\|^2)
 \ \ge\ \|u_{v+1}-u_v\|^2+2\sum_i[-y_v(i)y_{v+j}(i)]_+.             \tag{3}
\]
Indeed each coordinate floor, including the unit mark, is fixed through time, and \(t\mapsto\sqrt{t^2+4w_i}\) is 1-Lipschitz in \(|t|\). The scalar difference of the two candidate squares is at least \((x-y)^2-(|x|-|y|)^2=4[-xy]_+\). Summing (3) on any interval starting at \(v_0\) costs at most \(\|u_{v_0}\|^2\le j^2\|\delta_{v_0}\|^2\) by decreasing single-step speed. This is loss of the physical orbit, independent of all marked price rows.

Here is a deterministic scalar bound. Take \(s\ge2h\) with \(s+2h\le m\), suppress the coordinate, and put \(A_s^2=\sum_{j=s-2h}^{s+2h-2}|\delta_{j+1}-\delta_j|^2\). The line through \(y_s\) of slope \(\delta_s\) approximates \(y_{s+d}\) for \(|d|\le2h\) with error at most \(E=(2h)^{3/2}A_s\), by summing slope differences and Cauchy–Schwarz. Orient the line by the current sign so \(Y=|y_s|>0\). A closed opposite-side visit \(d_0\in[1,h]\) steps back implies \(d_0\sigma\delta_s\ge Y-E\). If \(Y>4E\), the oriented left endpoint at \(s-2h\) is at most \(-Y+3E<-Y/4\) and the right endpoint at \(s+2h\) is at least \(Y\). Otherwise \(Y^2\le16E^2\). In both cases
\[
 |y_s|^2\mathbf1_{\rm recent}\le 4[-y_{s-2h}y_{s+2h}]_+ +16(2h)^3 A_s^2 .       \tag{4}
\]

On \(D\le s<2D\) with \(D\ge\ell\gg h\), sum (4) over times and physical sites, restricting to \(s+2h<m\). Apply (3) with lag \(4h\) to the first term and lag 1 to the second. Each second difference occurs at most \(4h\) times. Both telescopes start at or after \(D-2h\), where \(\|\delta_{D-2h}\|^2\ll D^{-1/2}\). Thus
\[
 \sum_s\|y_s\mathbf1_{\rm recent}\|^2\ll h^4 D^{-1/2}.                            \tag{5}
\]
The last \(2h\) times cost altogether \(O_M(\sqrt{k}\,h^2/N)\) by the R294 speed and the lookback of length \(h\). This endpoint convention keeps every lag test inside the shortened horizon.

For an arbitrary subset of surviving recent sites occupying at most fraction \(\rho\le1\) of *each whole class* at each selected time and order, the restricted probe has norm at most \(\sqrt\rho B_e\). Cauchy–Schwarz in space and time in (5) bounds the sum of the absolute site works (using their actual heights) on the dyadic interval by
\[
 O_M\!\left(\sqrt{k\rho}\,h^2D^{1/4}\right).                                     \tag{6}
\]
This includes the secant-weighted share in (1), and also bounds an actual deletion with freshly evaluated minima. The order sum used \(\sum_eB_e\ll_M\sqrt{k}\). Dyadic lengths doubling from \(\ell\) sum geometrically in (6).

Two consequences hold simultaneously, charging their union by disjoint pieces.

* Through \(s< D_* =\lfloor T/(k^2 h^8 G^4)\rfloor\), **all** surviving recent sites cost \(O_M(N/G)\). Indeed (6) with \(\rho=1\) gives \(O_M(\sqrt k h^2D_*^{1/4})\). Here \(D_*=T^{1-o(1)}\gg\ell\) and can include fully crowded classes.
* At **all** later times one can select up to \(\lfloor n/(e k h^4G^2)\rfloor\) additional surviving recent sites **in total** per class, in any fixed order, for another \(O_M(N/G)\) including the endpoint estimate. This also covers every survivor in a cell whose remaining recent count meets that threshold. Relative to the former per-sign cap the new count scale increases by a factor \(T/h^2\) before rounding. The gain comes from (3)–(5), without a hypothesis about the signs of different orders' probes.

## A late region with unrestricted class occupancy

There is a second use of (3) in which a long sign transition can pay many recent heights at once. Take \(J=\lceil k h^3G^2\rceil=T^{o(1)}\). The entire strip \(m-2J\le s<m\) costs \(O_M(\sqrt{k}Jh/N)=o_M(N/G)\) by the speed and lookback, so consider \(\ell\le s<m-2J\). Then \(\ell\gg J\) eventually. For a surviving recent site with last visit \(u\) and sign \(\sigma\), use the following explicit physical tests:

1. \(\sigma y_v(i)<0\) throughout \([u-2J,u)\) and \(\sigma y_v(i)>0\) throughout \((u,u+2J]\). At the visit itself \(\sigma y_u(i)\le0\).
2. The opposite-side products satisfy
   \[
   \frac1{J+1}\sum_{v=u-2J}^{u-J}[-y_v(i)y_{v+3J}(i)]_+
                 \ \ge\ (J/h)^2 |y_s(i)|^2 .                                   \tag{7}
   \]

These conditions use only the physical orbit. For example an affine passage with zero at \(u\) across the indicated interval passes (7) for every \(1\le s-u\le h\): the two sampled distances to the zero are each at least \(J\). The analytic bound applies to every actual site satisfying the tests. No positive density of such sites is assumed.

For a fixed site, different passing visit times are at least \(2J\) apart: all values immediately after a passing visit have the same strict sign through \(u+2J\), so an intervening index cannot itself be the last opposite-side visit for another such transition. Consequently the integer intervals \([u-2J,u-J]\) are disjoint at that site (eventually \(J>1\)). At most \(h\) tested times use a given visit. On \(D\le s<2D\), (7) now gives
\[
 \sum_{s,i\ {\rm passing}} |y_s(i)|^2
 \le \frac{h^3}{J^2(J+1)}
         \sum_{v,i}[-y_v(i)y_{v+3J}(i)]_+
 \ll \frac{h^3}{J}D^{-1/2}.                                                      \tag{8}
\]
In the middle sum take the range of start times from \(D-h-2J\) up to the last sampled start, with \(v+3J<m\). The last estimate is the physical lag-\(3J\) telescope (3); its initial squared displacement is at most \((3J)^2\|\delta_{D-h-2J}\|^2\). This multiplicity argument is made on physical sites *before* summing over the grids. On every order the selected set is a subset of the same passing physical sites. Cauchy–Schwarz and the dyadic sum therefore bound the entire absolute work by
\[
 O_M(\sqrt{k h^3/J}\,T^{1/4})=O_M(N/G).                                         \tag{9}
\]
Even a late class filled with surviving recent sites obeys (9) on its passing portion. No class-count factor was used here.

## Combining the two dissipations on late classes

For \(D_*\le s<m-2J\) sum (5) on dyadic intervals starting at \(D_*\). The negative exponent gives
\[
 \sum_s\|y_s\mathbf1_{\rm recent}\|^2\ll h^4 D_*^{-1/2}.
\]
Write \(d_{e,s,C}=(D^e_s)_{CC}\). The R294 centered-adjoint loss is
\(\sum_{e,s}\|\sqrt{I-(D_s^e)^2}\,Q_{e,s}\|^2=O_M(1)\) on the full grids. Remove every surviving recent site on the cells where \(1-d_{e,s,C}^2\ge D_*^{-1}\). In the space-time-order Cauchy–Schwarz inequality put the square root of the loss on the probe, and its reciprocal on the selected physical heights. This bounds their absolute work by
\[
 O_M(1)\big(kD_* h^4D_*^{-1/2}\big)^{1/2}
 =O_M(\sqrt{k}\,h^2D_*^{1/4})=O_M(N/G).                                          \tag{9a}
\]
The factor \(k\) counts each physical height at most once per grid. Either the actual reduction of the minimum or the secant-weighted part of (2) is covered. This combines the centered quotient computed on the full trajectory with the distinct physical lag inequality (3).

The surviving cells have an explicit scalar restriction. Put \(\beta=|z|-t_0\), so \(0\le\beta\le2\sqrt f\). A double zero has loss one and is paid. Otherwise the remaining slopes must satisfy
\[
 \beta\,\big|2|z|-\beta\big| < D_*^{-1}\max\{z^2,(|z|-\beta)^2\}.
\]
This follows from \(1-d^2=|z^2-t_0^2|/\max(z^2,t_0^2)\). It keeps both ways the loss can be small, including the branch near \(\beta=2|z|\).

## The unpaid signed coefficient and the original comparison

For definiteness delete all the early times' recent survivors, all recent survivors in the terminal strip, the late sites passing (7) and test 1, and all late cells covered by (9a). In each remaining class-time delete up to \(\lfloor n/(e k h^4G^2)\rfloor\) further recent survivors, largest magnitudes first across signs with the same site tie break. Denote the sites still present and recent by \(E^{\rm rem}_{e,s}\). All these operations act after the three R294 deletions and preserve every persistent site. The bounds on removed magnitudes apply to this ordering. Reusing the original full secant weights in (2), the necessary and sufficient remaining subtest at fixed \(M\) is
\[
 \left|\sum_r\langle\delta_r,V_r^{\rm rem}\rangle\right|\stackrel{?}{=}o_M(N),
 \qquad V_r^{\rm rem}=V_r\text{ with }E_{e,s}\text{ replaced by }E^{\rm rem}_{e,s}.           \tag{10}
\]
Indeed the two signed scalars differ by \(O_M(N/G)\). One can also form the actual minimum \(U^*\) after these partial deletions. This gives \(\sum |Q|\,(U'-U^*)=O_M(N/G)\). The individual weights in a secant from \(U^*\) to \(U''\) could change. Both ways of computing the remaining signed work differ by at most the paid error.

Here is exactly where the new argument stops. Late surviving dense cells can use visits with another zero or reversal in the longer interval, or have small opposite-side products relative to the current height. Equation (7) supplies no payment there, and a slope with loss below \(D_*^{-1}\) gives no uniform reciprocal-loss bound in (9a). With \(D\asymp T,\rho=1\), (6) gives \(O_M(\sqrt{k}\,h^2N)\). Even before the logarithmic and order factors the power is critical. This identifies a missing inequality (10) without asserting that actual qualifying primes saturate the estimates.

The full comparison still uses \([W'-(L-e_J[\tau]-\sum_{s<b}w_s)]_+\), with the adjusted bank obtained from \(U^*\) at the stated cost. Both original successor windows and both positive endpoint differences at \(a_0,b\), with opposite window signs, entered the gathered bank. Each of the two physical lag legs retains its own inclusive block \(B_f=[1,\lfloor q/4\rfloor]\), \(B_h=[\lceil3q/4\rceil,q]\) and both endpoints of its difference. The complementary probe uses full \(t=\nu K\mathbb E_{j\in B_f}a(x_{a_0-j}-x_{b-j})\) and the full bank. Only the bank pairing uses \(\tau=t\mathbf1_{\theta<r\le G\sqrt{k}\theta}\), with the actual Gram coefficient on \(aK\tau\) at the full-input sites. The original marked total is exactly \(D_{\rm sep}=\sum_{s<b}w_s-L\) by homogeneous suffix pullback in R294. No part of it or of the gated warm occupation is spent in (3)–(9a).

Keep the original \(g=[-x_b-|x_{a_0}|-\sum_{a_0<s<b}c_s-\theta]_+\) off the mark, \(g(0)=0\), \(c_s=(\phi^w(y_s)+y_s)/2\), \(\theta=\eta(b-a_0)/\sqrt n\), \(v=g/H\), \(r_i=-x_b(i)\) on \(S\). The three strict warm gates in \(V\) are the original time cut \(s<b-\lfloor\sqrt T/G\rfloor\), cold depth \(|x_s(i)|<G^2r_i/\sqrt T\), and forward mean \(J_0^{-1}\sum_{j=0}^{J_0-1}|x_{s+j}(i)|<r_i/G\), \(J_0=\max(1,\lfloor\sqrt T/G^3\rfloor)\), on the original occupation interval. Retain both gross height crossings and their signed quotient debit, one full \(P_M^*=\Theta+V-\langle A_{a_0},l_B\rangle+\langle A_b,l_D\rangle\) with the clipped prefix and signed deep rectangle, and the slack on all original rows, including zero, negative, deep and trimmed rows. The donor residual keeps \(+2E_{\rm few}+2E_{287}\). The inherited activity, pre-\(3T\) drift, first rectangle and exterior Schur conditions remain in force. Even a full payment of (10) would leave \(\sum Q U''\) against the original pooled credit. [R293 independent audit](gpt-independent-audit-293.md) · [Original R287 (7)](gpt-signed-high-component-crossings-287.md)

## Evidence and bounded replay

**Analytic evidence.** Equations (1)–(2) are finite identities when (2) is read as the representation of the tested scalar. Its asserted little-oh rate is the research question. Equations (5), (6), (8), (9) and (9a) are inequalities on the prescribed genuine family. They allow the actual growing order count. The argument supplies a uniform price for the specified regions. The fraction of full recent work they carry along qualifying primes is unknown.

**Exact scalar and model checks.** The checker exhausted 625 integer-mass secant cases in rational arithmetic, including changes of minority, and 19,896 finite scalar paths with a recent nonzero central site. On each such path it verified the crossing-step fraction, the telescope, and (4). The paths range over \(\{-3,\ldots,3\}^5\) at \(h=1\) and \(\{-1,0,1\}^9\) at \(h=2\), retaining exactly the eligible centers. These are scalar model tests.

**Outward interval evidence.** The checker replays the pinned R294 forward-quotient reconstruction at 1024-bit Arb precision. At \(p=181,n=90,T=5,M=2,\eta=119/1000\) the prescribed finite bank is empty. The nonzero results below use the physical orbit with the R294 *enlarged* order list and shallow cutoff, illustrative lags and windows, \(\ell=2,m=18,b=20\), and caps \(R_e=A=1\). Only order two injects. Both parity classes propagate, and the coefficient on class \(c\) is its signed forward impulse response \(-(-1)^c\,{\rm response}[s]/n\), using the Paley eigenvalue \(-1\) at frequency \(n/2\). The second row changes the illustrative lookback alone and recomputes the masks and minima. Inversion partners have equal physical heights by evenness and use the stated site tie break.

| Lookback | Surviving recent site-times | \(W'\) | \(\sum Q U''\) | \(\sum Q(U'-U'')\) | \(\sum \lvert Q\rvert(U'-U'')\) |
|---:|---:|---:|---:|---:|---:|
| 1 (R294 control) | 4 | \(+0.000853227428095435\) | \(+0.000853243147867992\) | \(-1.57197725573\,10^{-8}\) | \(1.57197725573\,10^{-8}\) |
| 2 (lookback control) | 90 | \(+0.000853324820267292\) | \(+0.000853450496557747\) | \(-1.25676290455\,10^{-7}\) | \(7.94338560960\,10^{-7}\) |

The table shows rounded values from the interval enclosures. The same orbit verified all 68 single-step inequalities (3) at lags \(1,3,4,6,8\) through \(m\), with smallest excess greater than \(9.81\cdot10^{-5}\). No cell switched minority in these two controls. The scalar replay exercises that case. In both physical runs the direct-minus-reversed enclosure contains zero with absolute upper bound \(3\cdot10^{-272}\). The original lookback gives a concrete obstruction to using the whole crossing increment. It changes the signed scalar by \(-5.83823726224\cdot10^{-8}\), with an enclosure strictly below zero. The enlarged bank therefore need not give exact cancellation even with the correct weights. These observations concern the finite controls only. No binary64 estimates or asymptotic extrapolations enter the bounds.

From the repository root the first command uses only the Python standard library. The second also runs the fixed-size Arb orbit and the inherited forward replay.

~~~sh
python3 -B research/paley-295-signed-recent-warm-increments-check.py
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-295-signed-recent-warm-increments-check.py --interval
~~~

## Verdict

**Partial subscale deletion.** The original cap can be dropped throughout \([\ell,D_*)\), on the terminal strip, on the long passages in (7), and on every cell with \(1-d^2\ge1/D_*\) in the intervening time range. The admissible further count on other cells increases by order \(T/h^2\) relative to the old count scale. These deletions together cost \(O_M(N/G)\) without drawing on the warm debit. Equation (10) on the remaining crowded, nearly unit-slope cells is open. So are the persistent-sign comparison against the full pooled credit, the qualifying cofinal family, growing energy, ordered Jacobi and the ordinary prime theta limit. This is an investigator assessment.

**Rank 1 next test.** Bound the variation between residue classes of the remaining recent work on each actual quotient. More precisely, form the *physical class averages*
\[
 H_{e,s}(C)=\frac en\sum_{i\in C\cap E^{\rm rem}_{e,s}}
                 \omega_{\operatorname{sgn}y_s(i),e,s,C}|y_s(i)|,\qquad
 \overline H_{e,s}=\frac1e\sum_C H_{e,s}(C).
\]
Each \(Q_{e,s}\) has mean zero because \(K\mathbf1=0\). Hence (10) pairs exactly with the lift of \(H_{e,s}-\overline H_{e,s}\). A concrete sufficient test beyond (6) and (9a) is
\[
 \left[\sum_e\left(\sum_s
   \sqrt{\frac ne\sum_C|H_{e,s}(C)-\overline H_{e,s}|^2}\right)^2\right]^{1/2}=o_M(N).
\]
Indeed apply Cauchy–Schwarz against \(B_e\) over the real order set. This measures a contrast between classes after the low-loss and visit cuts, even when the absolute recent mass is large. A proof pays (10). If the contrast is too large, (10) can still benefit from its signed pairing with the probe.
