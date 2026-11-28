# A localized exterior flux with its centered local debit

The high-credit endpoint band can be compared to nonnegative time weights supported on an interval of length \(O(T/\kappa)\) next to its occupied endpoint. An even spatial split separates the output probe from the transported positive activation. The centered local debit survives this split, with the same required sign as the original endpoint change. The deductions await independent review.

## Nonnegative time weights near the occupied endpoint

Use the assumptions and notation of the [high-credit endpoint band](delayed-window-passage-temporal-band.md#a-fixed-high-credit-probe-and-its-endpoint). In particular \(R=T^{1/4}\), \(N=2(r-a)\), \(W\) is the fixed nonnegative probe on one polarity, \(C_i\ge\kappa M_*(i)\) there, and \(\kappa\to\infty\) with \(\kappa=O(\sqrt T)\). Write \(X(t)=\langle W,V_t\rangle\) and \(X_-(t)=\langle W,P_-V_t\rangle\). The occupied endpoint \(t_*\) has \(X(t_*)\gg R^2\). Take \(s=1\) for growth, with \(t_*=r\), and \(s=-1\) for decline, with \(t_*=a\). A distance \(j\) from that endpoint refers to time \(t_*-sj\).

Let \(J_K\) be the normalized positive fourth-power kernel of the [time-band calculation](delayed-window-passage-temporal-band.md#a-signed-band-with-an-exact-positive-activation-source), with \(K=\lceil A\sqrt T\rceil\). Fold the kernel to the distances \(0,\ldots,N/2\) and condition it on \(j<h\), with \(h=\lceil N/m\rceil\) and \(m=\lfloor\epsilon\kappa\rfloor\). Call the resulting probability \(\nu_{\rm near}\). Let \(\nu_{\rm far}\) be the uniform probability on \(h,\ldots,2h-1\), contained in this distance range for all sufficiently large primes. The discarded kernel mass is \(O((N/(Kh))^3)=O((m/K)^3)\). The time mean bound for \(X\), its nonnegativity, and \(\sup_t X(t)=O(R^2)\) give
\[
\begin{aligned}
\langle \nu_{\rm near},X\rangle
 &= (J_K*X)(t_*)+O(R^2(m/K)^3),\\
0\le\langle \nu_{\rm far},X\rangle
 &\ll \frac{N R^2}{h\kappa}
 \ll \frac{m}{\kappa}R^2 .
\end{aligned}
\]
Here a pairing with a distance probability reads \(X(t_*-sj)\), and the convolution uses the even reflection. The low-frequency correction \(J_K*L_m*X\) in the band is also \(O((m/\kappa)R^2)\). Hence this localized difference agrees with the band on \(X\) up to \(O(R^2((m/K)^3+m/\kappa))\). The comparison also holds on \(X_-\), with additional error \(O(T^{1/8}+\log(2+T))=o(R^2)\), since all the kernels have bounded first norm and \(X-X_-\) has this uniform bound.

For \(j\ge1\) put
\[
w_j=\sum_{0\le i<j}(\nu_{\rm near}(i)-\nu_{\rm far}(i)).
\]
The two ordered supports give \(0\le w_j\le1\), with \(w_h=1\) and \(w_j=0\) for \(j\ge2h\). Discrete summation by parts and \(P_-(V_t-V_{t-1})=P_-U_t\) give the exact identity
\[
\langle \nu_{\rm near}-\nu_{\rm far}, X_-\rangle
=s\langle P_-W,C_*\rangle,\qquad
C_*=\sum_{j=1}^{2h-1}w_j U_{t_*-sj+\mathbf1_{\{s=1\}}}.
                                                               \tag{1}
\]
Define \(w_j=0\) off its range. The displayed indices with \(w_j>0\) are all original charged times. Thus \(0\le C_*\le C\), and \(C_*\) uses only \(O(T/\kappa)\) times at the appropriate end. Taking \(A\) large and then \(\epsilon>0\) small against the critical lower bound yields \(s\langle P_-W,C_*\rangle\gg R^2\). This step trades the exact frequency cutoff for an explicit comparison with the signed band and a nonnegative localized source.

## An exterior source and the surviving centered debit

Independently put each coordinate orbit \(\{x,-x\}\) into \(A'\) with probability \(1/2\), and set \(W_{A'}=\mathbf1_{A'}W\), \(C_{A'^c}=\mathbf1_{A'^c}C_*\). Write \(J=\mathbf1\mathbf1^{\mathsf T}/n\). The two rows have disjoint spatial support. Consider
\[
\mathcal L(A')=
s\left(\frac12\langle W_{A'},(I-J)C_*\rangle
                  -\langle W_{A'},K C_{A'^c}\rangle\right).
                                                               \tag{2}
\]
The local debit is centered using the original localized source before the spatial split. The transported source has the actual coefficients of \(C_*\) on its chosen exterior set.

The first term averages to one quarter of the unsplit centered local pairing. For \(y\notin\{x,-x\}\) the inclusion probability in the second pairing is \(1/4\). The missed diagonal and reflected diagonal cost \(O(n^{-1/2}\langle W,C\rangle)\) by flatness, evenness, and \(0\le C_*\le C\). The upper relative-credit cut gives \(C\ll\sqrt T M_*\) on the probe, so \(\langle W,C\rangle=O(\sqrt T R^2)\). Consequently
\[
\mathbb E_{A'}\mathcal L(A')
=\frac{s}{4}\langle W,(I-J-K)C_*\rangle+O(T^{-1/2})
=\frac{s}{2}\langle P_-W,C_*\rangle+O(T^{-1/2})
\gg R^2 .
                                                               \tag{3}
\]
Thus some even split has \(\mathcal L(A')\gg R^2\). A sufficient estimate to exclude this branch is a prime-uniform upper \(o(R^2)\) for (2) on the specific localized sources and allowed even cuts. The sign of the centered debit can matter for either polarity.

## Removing the marked and constant sources before the spatial split

The same test can use a signed bulk source for every diverging \(\kappa\) above. In fact \(h\gg\sqrt T=R^2\), since \(\kappa=O(\sqrt T)\). If \(I=[u,u+L)\) has length \(L\asymp h\) or \(L\asymp T\), the [single-step mass identity](delayed-window-receiver-fourth-moment.md#bounded-terminal-mass-at-critical-energy) gives
\[
\sum_{t\in I}g_t^2\ll L+\|z_u\|^2=O(L),\qquad
\sum_{t\in I}g_t=O(L),\qquad g_t=\|U_t\|_1/\sqrt n .
\]
The root update and kernel flatness give \(|z_{t+1}(0)|\le |z_t(0)|/2+O(g_t)\). Summing this recursion within the interval gives \(\sum_{t\in I}|z_t(0)|=O(|z_u(0)|+\sum_{t\in I}g_t)=O(L)\). Thus \(\sum_{t\in I}(U_t(0)+V_t(0))=O(L)\) by the formula for the marked floor. On the full charged window, \(U_t(0)V_t(0)=1\) and Cauchy–Schwarz now give
\[
C(0)\sum_{a<t\le r}V_t(0)\ge (r-a)^2,\qquad C(0)\gg T.
\]
The localized interval gives \(C_*(0)=O(h)\), with the same estimate at either endpoint. Put
\[
\beta=\frac{C_*(0)}{C(0)}=O(1/\kappa)=o(1).
\]
The full-window telescope gives \(\langle P_-W,C\rangle=\langle P_-W,V_r-V_a\rangle=O(R^2)\). Consequently replacing \(C_*\) by \(C_*-\beta C\) removes its marked coordinate at \(o(R^2)\) pairing cost.

Let \(L=C_*-\beta C\), and put
\[
\bar L_{\rm bulk}=\frac{1}{n-1}\sum_{i\ne0}L_i,\qquad
\widetilde C=L-\bar L_{\rm bulk}\mathbf1_{i\ne0}.
\]
Before the split, \(\widetilde C\) has zero mark and zero mean. The first norm of \(L\) is \(O(h\sqrt n)\), using the same block mass bound for \(C_*\) and \(C\). Since \(W_0=0\), flatness gives \(|\langle W,P_-e_0\rangle|=O(\|W\|_1/\sqrt n)=O(1)\). Because \(P_-\mathbf1_{i\ne0}=-P_-e_0\), removing \(\bar L_{\rm bulk}\) costs \(O(h/\sqrt n)=o(R^2)\). In particular \(s\langle W,P_-\widetilde C\rangle\gg R^2\).

The same even partition now yields
\[
\boxed{\quad
s\left(\tfrac12\langle W_{A'},\widetilde C\rangle
             -\langle W_{A'},K(\mathbf1_{A'^c}\widetilde C)\rangle\right)
\gg R^2
\quad}                                                         \tag{4}
\]
for some split. Indeed the expectation is \(s\langle W,P_-\widetilde C\rangle/2+O(T^{-1/2})\) since \(J\widetilde C=0\). The two diagonal errors still cost \(O(n^{-1/2}\langle W,|\widetilde C|\rangle)=O(T^{-1/2})\), by \(|L|\le C_*+\beta C\) and \(|\bar L_{\rm bulk}|\|W\|_1=O(h)=o(T)\). The exterior source is supported off the mark and off the output probe. It is the contrast between the nonnegatively weighted endpoint activation and an explicitly scaled copy of the full-window activation, with the bulk mean subtracted before the split.

The receiver in the original credited tail continues to charge the entire original \(C\). The new time and spatial restrictions are on the test of a putative critical endpoint. The low-credit branch and the separate ordered Jacobi estimate remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-localized-debit-check.py) builds the ordered time weights on the original growth and decline probes. It verifies the sector telescope, the marked and bulk centering, and the spatial-partition expectation formula. It samples actual even spatial partitions to exercise the exterior comparison. Six primes through \(1000033\) and both orientations of two square orders passed. The largest telescope or centering residual was below \(9\times10^{-16}\).

At \(p=1000033\) the finite decline probe used at most \(35\) charged times. The uncentered projected flux was about \(0.00123548\), its marked-source factor \(\beta\) was about \(0.06424\), and the centered projected flux was about \(0.00107643\). The partition expectation was about \(0.00053822\). The finite growth probe had smaller flux and a centering correction that exceeded it in magnitude. These are floating-point comparisons at chosen finite widths.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-localized-debit-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-localized-debit-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --split-factor .6 \
  --distance-factor 3 --partitions 36 --primes 997 12553 100049
~~~
