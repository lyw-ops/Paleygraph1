# Time blocks with separated positive sources and negative outputs

The two signs of the retained endpoint transfer can be tested using nested output masks on a common time grid. Each output is selected after its last near-zero visit for growth, or before its first near-zero visit for decline. The positive source is exterior to the active output in each block. This holds on the actual positive-floor orbit with subcritical error, and on the zero-bulk-floor orbit with exact separation. The deductions await independent review.

## Maximal velocity on the delayed window

Use \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(r=b-1\), \(\tau=1/T\), \(R=T^{1/4}\), and \(\ell=\log(2+T)\). Let \(\rho=\tau\) or \(0\) denote the bulk floor, keeping the marked weight one on both orbits. Superscript \(\rho\) is suppressed when an identity holds for both. Put \(Q=K+J\), \(P_-=(I-Q)/2\) and \(P_+=(I-J+K)/2\).

The [pointwise-in-time speed bound](delayed-window-terminal-occupation.md#%E6%9C%AB%E7%AB%AF%E9%80%9F%E5%BA%A6) is \(\|v_s\|^2\ll (s+1)^{-1/2}\). Firm nonexpansiveness from time \(s\) gives \(\sum_{t=s}^{u-1}\|\Delta v_t\|^2\le \|v_s\|^2\) for any \(u>s\). On \(s\le t\le\min(2s,r)\) we have \(\sum_t\|v_t\|^2\ll s^{1/2}\). Apply the telescoped squares bound of the [prefix record draft](delayed-window-prefix-record.md#a-discrete-reflection-formula-with-the-actual-floor) on this interval, first to \(v_t\) and then to \(P_+v_t\). Each squared coordinatewise maximum has norm sum \(O(1)\), since the product of the square roots of the two time budgets is bounded. Covering \([a,r]\) by \(O(\ell)\) such intervals yields

\[
\left\|\max_{a\le t\le r}|v_t|\right\|
+\left\|\max_{a\le t\le r}|P_+v_t|\right\|=O(\sqrt\ell).           \tag{1}
\]

The constant mode in the sector remainder is \(J(V_t-V_a)\); its maximal counting norm is \(O(\ell)\) by the instantaneous mass bound. Consequently (3)–(4) of the prefix record draft hold with \(O(\ell)\) error in place of \(O(T^{1/16}+\ell)\). The same right-rounding argument approximates its record on a time grid of gaps at most \(h\) at cost \(O(h\sqrt\ell+\ell)\) in counting norm. In particular choose \(h=\lfloor R/\ell\rfloor\) for large \(T\), retain both \(a,r\), and use \(O(T^{3/4}\ell)\) grid times. This costs \(o(R)\) without a critical total-energy premise.

## Selecting the first and last visits

Now work at critical energy on the [retained low-height outputs](delayed-window-low-height-transfer.md#relative-changes-and-the-full-positive-occupation-on-the-output), with the original positive-floor receiver and its actual credit. For one sign let \(W\ge0\) be the fixed probe restricted to that output set, \(M_*\) the two-block maximum there, and \(\sigma=+1\) for growth and \(\sigma=-1\) for decline. A critical paired contribution gives

\[
W_i\asymp M_*(i)\ge c/T,\quad \|M_*\|=O(R),\quad
\sigma(V_r^\tau-V_a^\tau)_i\ge c M_*(i),\quad
\langle W,M_*\rangle\gg R^2                                    \tag{2}
\]

on the support of \(W\). For \(\rho=0\), the [cross-floor bound](delayed-window-zero-floor-transport.md#1-charging-the-actual-positive-occupation-to-the-zero-floor-orbit) controls the counting norm of both endpoint differences \(V_{a,r}^\tau-V_{a,r}^0\) by \(O(1)\). Remove the sites where their total absolute difference exceeds \(cM_*/2\); their squared \(M_*\)-mass is \(O(1)\), so this costs \(O(1)\) in the paired contribution. After this cut \(V^\rho\) has the same signed endpoint margin with constant \(c/2\), and the occupied endpoint (late for growth, early for decline) has \(V^\rho\gg M_*\).

Set \(\delta=1/\ell\). For growth take the last \(s\in[a,r-1]\) with \(V_s(i)\le\delta M_*(i)\), or \(a\) if the set is empty. Round forward to a grid point \(g_i\). For decline take one step before the first such \(s\in[a+1,r]\), or \(r\) if the set is empty. Round backward to \(g_i\). The active interval on coordinate \(i\) is \(g_i<t\le r\) for growth and \(a<t\le g_i\) for decline. At every active time \(V_t(i)>\delta M_*(i)\).

Write \(W^{(t)}\) for \(W\) restricted to the active coordinates at \(t\). These masks are increasing for growth and decreasing for decline. They are constant on each grid block \(I\), denoted by \(W_I\), with support \(E_I\). Each coordinate of \(E_I\) is negative in the state throughout \(I\) for large \(T\), since \(\delta M_*\gg\sqrt{\tau/n}\). Its activation satisfies \(U_t=w_i/V_t\le \rho/(n\delta M_*(i))\) in the positive-floor case, and \(U_t=0\) in the zero-bulk-floor case.

The paired endpoint change is preserved with its sign. In growth, \(V_r-V_{g_i}\ge V_r-V_a\) on the sites with no visit (where \(g_i=a\)). On the other sites \(V_{g_i}\le\delta M_*(i)+h\max_t|v_t(i)|\). In decline the same argument bounds \(V_{g_i}\) by \(\delta M_*+(h+1)\max_t|v_t|\) when a visit occurs. Without a visit \(g_i=r\). Consequently the weighted positive changes

\[
\sum_i W_i(V_r-V_{g_i})(i)\quad\text{in growth},\qquad
\sum_i W_i(V_a-V_{g_i})(i)\quad\text{in decline}                 \tag{3}
\]

are each at least their original signed endpoint pairing minus \(O(\delta R^2+R(h+1)\sqrt\ell)=o(R^2)\). On the sites with a visit the growth comparison also gains the initial \(V_a\), and the decline comparison gains the final \(V_r\), before the same error.

## Signed exterior transport on the grid

Let \(C_I^\rho=\sum_{t\in I}U_t^\rho\). Telescope \(P_-\Delta V_t=P_-U_{t+1}\) over the respective active intervals. The endpoint projection terms at the varying \(g_i\) have pairing \(O(R\ell)\) by (1) and the mass bound. In \(P_-=(I-Q)/2\), both the local term and the part of the transported source on \(E_I\) can be deleted. Indeed

\[
\sum_I\|\mathbf1_{E_I} C_I^\rho\|
\le \sum_{t=a+1}^r \|U_t^\rho\mathbf1_{\operatorname{supp}W^{(t)}}\|
\ll R/(\delta T),                                               \tag{4}
\]

since on active outputs \(\tau/n\ll T^{-4}\) and \(M_*\gg1/T\), so \(U_t^\tau\ll T^{-2}M_*/\delta\). The sum is exactly zero for \(\rho=0\). Because \(\|Q\|\le1\) and \(\|W_I\|\le\|W\|\), (4) costs \(o(R^2)\) in both terms. Thus (3) implies the signed bound

\[
\boxed{\qquad
-\sigma\sum_I\left\langle W_I,\,
                Q(\mathbf1_{E_I^c} C_I^\rho)\right\rangle
 \gg R^2 .\qquad}                                               \tag{5}
\]

In the positive-floor version the source is the actual positive activation on the original times; in the zero-bulk-floor version its bulk entries are the ordinary positive states. The root and constant terms in \(Q C_I^\rho\) remain part of the pairing. All masks for the receiver remain from the original positive-floor orbit; the two orbit choices can have different passage times. Equation (5) avoids a time-maximal comparison of the two different floors.

Intervals ending or starting within \(L=\lfloor\sqrt T/\ell^4\rfloor\) of the occupied endpoint can be dropped at \(o(R^2)\) cost. At the late endpoint, the coordinatewise envelope of the changes in that interval has norm \(O(LT^{-1/4})\) by the terminal speed. At the early endpoint, the [dyadic lag envelope](delayed-window-persistent-endpoint-split.md#fixed-rows-for-two-time-blocks) gives \(O(\sqrt L\log(2+L))\); both are \(o(R)\). Use these bounds in (3) and then repeat the telescope on the remaining sites.

On the high relative-credit part \(C_i>T^{1/12}M_*(i)\), the active intervals can also be localized to a sublinear neighborhood of the occupied endpoint. The [mean activation bound](delayed-window-output-interior-occupation.md#high-relative-credit-and-endpoint-intervals) is \(\sum_{a<t<b}\langle W,V_t^\tau\rangle\ll T^{11/12}R^2\). It holds for \(V^0\) too, since the fixed-time error costs \(O(TR)=o(T^{11/12}R^2)\). If a site has no visit within \(H=\lceil T^{23/24}\rceil\) of the occupied endpoint, its activation exceeds \(\delta M_*\) at all those \(H\) charged times. Such sites therefore have weighted \(M_*\)-mass \(O(\ell T^{-1/24}R^2)=o(R^2)\). Deleting them leaves active intervals of length at most \(H\), since the rounding is toward the occupied endpoint. The signs in (5) are unchanged after the deletion.

The remaining estimate is a prime-uniform bound on (5) for these nested exterior block pairs, with their stated output amplitudes and original credit. The net transfer is still measured before any temporal centering, and the full first tail remains open.

## Finite replay

The [checker](../../research/paley-delayed-passage-blocks-check.py) constructs its base probes from the original credited orbit, finds grid visits for both floors, and tests the squared maximal-velocity bound on each dyadic interval. It checks the telescoped sign and endpoint correction for every probe and verifies zero interior positive activation on all zero-bulk-floor blocks. The default replay covers six primes and both orientations of three square orders, with maximum flux identity residual below \(3.3\cdot10^{-13}\).

A second replay uses seven-step blocks on a high-credit selection with a wider height band. At \(p=100049\), the zero-bulk-floor growth probe contains 4,520 sites, including 1,036 with a near-zero visit. The signed half-flux is about \(0.006879\) for growth and \(0.004956\) for decline. The positive-floor growth half-flux for this finite choice is about \(-0.001639\). At this size the interior and endpoint error terms can affect the sign after deleting the interior source. These are floating-point diagnostics.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-blocks-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-blocks-check.py \
  --block 1 --credit-cap .35 --band-factor 512 --contact-fraction .2 \
  --grid-stride 7 --credit-side high --split-factor .1 \
  --primes 997 12553 100049 --square-roots 31 313
~~~
