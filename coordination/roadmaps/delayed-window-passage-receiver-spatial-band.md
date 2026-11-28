# Spatial frequency deletion in the receiver time band

The receiver-growth alternative survives removal of a fixed set of its largest spatial frequencies on each time block of length \(O(\sqrt T)\). Each retained block still comes from a source in the same temporal band. The resulting localized power must be supplied by off-diagonal negative-sector frequency pairs. This gives quantitative deletion budgets for their spatial relations. The deductions await independent review.

## An exact band source from the zero-extended negative states

Use the [receiver time band](delayed-window-passage-receiver-time-band.md) at critical total energy, with \(R=T^{1/4}\), comparison length \(H\gg\sqrt T\), \(H=o(T)\), and the inward-trimmed interval \(I\) of length comparable to \(H\). Keep the original positive floor and the same moving probe \(w_t=f\psi(V_t^{\rm sm}/f)\). Let \(G\) be its fixed receiver piece, \(|G|=O(\sqrt n)\). The temporal circle has size \(N=16T\). Its Jackson and low Fejér filters are \(\mathsf J_k\) and \(\mathsf L_m\), with \(k\asymp\sqrt T\), \(\ell=N/k\asymp\sqrt T\), and \(m=\lfloor\epsilon N/H\rfloor\), for the fixed constants of that test.

Let \(V^{(0)}\) equal the actual \(V_s\) on \(a\le s\le r\) and zero elsewhere on the circle. Set
\[
\mathsf C=\mathsf J_k-\mathsf L_m*\mathsf J_k,\qquad
\nu_t=P_-\nabla(\mathsf C*V^{(0)})_t.
\]
The exact identity \(P_-(V_t-V_{t-1})=P_-U_t\) at charged times gives
\[
\nu_t=P_-B_t+\mathsf C(t-a)P_-V_a-\mathsf C(t-r-1)P_-V_r ,
                                                               \tag{1}
\]
with all indices understood in the translated time embedding. Here \(B=\mathsf C*\widetilde U\) is the original signed contrast. The two extra terms are the physical endpoint jumps of \(V^{(0)}\). The Jackson part of their weight over \(I\) is \(O((\ell/b_0)^3)\), where \(b_0=\lceil\gamma\sqrt T\rceil\) is the original inward trim. The other part has weight \(O(Hm/N)=O(\epsilon)\), using the low-kernel supremum. Since the probe and the endpoint rows have norms \(O(R)\), the jumps can be charged at an arbitrarily small fixed fraction of \(R^2\) by choosing the Jackson width and low cutoff in the original proof. In particular the choice of one fixed receiver piece can include these errors. One obtains
\[
\sum_{t\in I}\langle \mathbf1_G w_t,\nu_t\rangle\gg R^2 .
                                                               \tag{2}
\]
The source \(\nu\) lies in the negative spatial sector and has temporal support \(m<|h|\le 2(k-1)\) exactly.

## Uniform sizes and a spatial cutoff constant within a time block

For \(j=1,2\) the geometric-sum formula for the Jackson kernel gives
\[
|\nabla^j\mathsf J_k(x)|
\ll \ell^{-1-j}\min\{1,(\ell/|x|_N)^4\},
\qquad
\sum_x|\nabla^j\mathsf J_k(x)|\,|x|_N^{1/2}\ll\ell^{1/2-j}.
                                                               \tag{3}
\]
For the first two derivatives of the exponential sum, use \(O(k^{1+j}/N^j)\) at distances at most \(\ell\). Beyond \(\ell\), differentiate the quotient for the geometric sum to get \(O((N/|x|_N)(k/N)^j)\). Apply the product rule to its fourth power, divide by the normalization of order \(Nk^3\), and integrate over the one or two unit intervals for a finite difference. Distances within two units of the kernel center use the short-distance bound. Both derivative kernels have zero sum. For \(t\in I\), one can therefore subtract \(V_t\) and apply the lag bound to any physical shifted row. If a shifted row is zero because it lies outside \([a,r]\), its distance from \(t\) is at least \(b_0\), and \(\|V_t\|\ll R\ll_\gamma\sqrt{b_0}\). Thus (3) bounds the first two differences of \(\mathsf J_k*V^{(0)}\) on \(I\) by \(O(\ell^{-1/2})\) and \(O(\ell^{-3/2})\), respectively.

For the \(\mathsf L_m*\mathsf J_k\) part, \(\|\nabla\mathsf L_m\|_1\ll m/N\ll H^{-1}\) by the Fejér calculation. Its first and second differences after convolution with \(V^{(0)}\) cost \(O(R/H)\) and \(O(R/(H\ell))\) in supremum norm. The second estimate puts one difference on each kernel. Since \(H\gg\ell\) and \(R\asymp\sqrt\ell\), we have
\[
\sup_{t\in I}\|\nu_t\|\ll\ell^{-1/2},\qquad
\sup_{t,t-1\in I}\|\nabla\nu_t\|\ll\ell^{-3/2}.
                                                               \tag{4}
\]
This bound applies to both endpoint cases.

Use the unitary spatial Fourier transform on the character coordinates, indexed by \(x\in Q\). Set
\[
D=\frac{T^{5/2}}{H^2},\qquad M=\lfloor c_1D\rfloor
\]
for a sufficiently small fixed \(c_1>0\). We have \(D\to\infty\). Any choice of at most \(M\) spatial frequencies per time can be deleted in (2). Indeed \(\|\widehat{\mathbf1_Gw_t}\|_\infty\le\|f\|_1/\sqrt n\ll T^{-1/2}\). The summed absolute cost is at most
\[
O(H T^{-1/2}\sqrt M\,\ell^{-1/2})=O(\sqrt{c_1}R^2).
                                                               \tag{5}
\]
Partition \(I\) into intervals \(I_j\) of length at most \(\lceil\ell\rceil\). On each such interval telescoping the absolute squares, summing over spatial frequencies, and using (4) give
\[
\sum_{x\in Q}\max_{t\in I_j}|\widehat\nu_t(x)|^2
\le \|\nu_{\min I_j}\|^2
 +\sum_{\substack{t,t-1\in I_j}}(\|\nu_t\|+\|\nu_{t-1}\|)\|\nabla\nu_t\|
\ll\ell^{-1}.
                                                               \tag{6}
\]
Choose \(\Omega_j\) to contain the \(M\) frequencies with largest maximum over \(I_j\). Write \(\alpha_t=\mathbf1_{\Omega_j^c}\widehat\nu_t\) for \(t\in I_j\). It follows that
\[
\|\alpha_t\|\ll T^{-1/4},\qquad
\|\alpha_t\|_\infty\ll(\ell M)^{-1/2}\ll H/T^{3/2}.
                                                               \tag{7}
\]
For each \(j\), the fixed spatial cut \(\Omega_j^c\) applied to the entire temporal source \(\nu\) preserves its temporal band. The test of this cut is restricted to \(I_j\). The sum in (2) after these deletions is still \(\gg R^2\).

## The off-diagonal correlations required at the receiver

Write \(\nu_t^\circ\) for the inverse spatial transform of \(\alpha_t\), and
\(\mu_G(d)=n^{-1}\sum_{i\in G}i(d)\). By Cauchy–Schwarz in the retained sign test, since \(\sum_{t\in I}\|\mathbf1_G w_t\|^2=O(HR^2)\), the required power satisfies
\[
\sum_{t\in I}\|\mathbf1_G\nu_t^\circ\|^2
=\sum_{t\in I}\sum_{x,y\in\Gamma_-}
       \mu_G(y/x)\alpha_t(x)\overline{\alpha_t(y)}
\gg R^2/H ,
                                                               \tag{8}
\]
where \(\Gamma_-=\{x\in Q:\chi(1-x)=-1\}\). The factors retain the actual phase of the band source. The diagonal is \(O((|G|/n)H/\ell)=O(H/T^2)=o(R^2/H)\).

Two further deletions are available. For a relation \(\Lambda_t\subseteq\Gamma_-^2\), let \(A_{\Lambda_t}\) be its \(0\)-\(1\) adjacency matrix. Its absolute contribution to (8), using \(\|\mu_G\|_\infty\ll T^{-3/2}\) and (7), is bounded by either
\[
O\!\left(T^{-2}\sum_{t\in I}\|A_{\Lambda_t}\|_{2\to2}\right)
\quad\text{or}\quad
O\!\left(\frac{H^2}{T^{9/2}}\sum_{t\in I}|\Lambda_t|\right).
                                                               \tag{9}
\]
The first bound is the operator estimate on the nonnegative magnitudes of the coefficients, and the second uses their cap. Thus one may remove relations of average adjacency norm \(o(D)\) or average cardinality \(o(D^2)\), even when the relations depend on time. In particular any \(o(D)\) prescribed spatial frequency differences per time can be removed. Each difference is a permutation relation. One may also remove all power relations \(x^a y^b=1\) with \(1\le |a|,|b|\le L\) for \(L^3=o(D)\). Each row and column has degree at most \(L\) for one exponent pair, and there are \(O(L^2)\) pairs.

Every remaining summand in (8) has magnitude \(O(H^2/T^{9/2})\). Its positive real parts must therefore occur on at least \(\gg T^5/H^3=H D^2\) space-time pairs in total, even after the diagonal and the stated relations have been removed. At \(H\asymp T/\kappa\) this requires order at least \(\kappa^4T\) favorable pairs per time on average. An upper \(o(R^2/H)\) on the remaining signed correlation would rule out receiver growth in the high-credit branch. Its prime-uniform arithmetic estimate and the first delayed tail remain open.

## Keeping the receiver's actual first norm

One can keep the weight \(f_G=\mathbf1_G f\) in the power estimate. Define \(\beta=\|f_G\|_1/T\). The selected piece has \(\|f_G\|\gg R\). Indeed its raw derivative pairing in the time-band proof is \(\gg R^2\), and the squared Taylor remainder for its convex potential is \(O_\theta(H/\ell)=o(R^2)\), using the uniform derivative bound for \(V^{\rm sm}\). Thus its boundary potential change is \(\gg R^2\), which costs at most \(O(R\|f_G\|)\). The [terminal fourth-moment bound](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites) applies to \(f_G\le V_{4T}\) and gives \(\beta\gg T^{-1/4}\).

In (5) keep the factor \(\|\widehat{\mathbf1_G w_t}\|_\infty\ll\beta T^{-1/2}\). The blockwise frequency cutoff can now have size a sufficiently small constant times \(D_\beta=D/\beta^2\). Formula (6) gives the cap \(O(\beta H/T^{3/2})\) on the retained frequencies. Weighted Cauchy–Schwarz uses \(\sum_{t,i}(\mathbf1_G w_t(i))^2/f_G(i)\le H\|f_G\|_1\), with zero contribution where \(f_G=0\). Consequently the same cut satisfies
\[
\sum_{t\in I}\sum_i f_G(i)|\nu_t^\circ(i)|^2
=\sum_{t\in I}\sum_{x,y\in\Gamma_-}
 \mu_{f_G}(y/x)\alpha_t(x)\overline{\alpha_t(y)}
\gg \frac{1}{\beta H},
\qquad
\mu_{f_G}(d)=\frac1n\sum_i f_G(i)i(d).
\]
Here \(\|\mu_{f_G}\|_\infty=\beta T/n\), and the diagonal is \(O(\beta H/T^{5/2})\). The bounds in (9) become \(O(\beta T^{-5/2}\sum_t\|A_{\Lambda_t}\|)\) and \(O(\beta^3 H^2 T^{-5}\sum_t|\Lambda_t|)\). Hence the deletion budgets in the weighted power are \(o(D_\beta)\) in average adjacency norm and \(o(D_\beta^2)\) in average cardinality. This keeps the same comparison length and gives stronger budgets for a receiver piece with smaller first norm.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-spatial-band-check.py) uses the original orbit, evaluates (1) by independently filtering the positive source and the zero-extended negative states, and checks the blockwise squared maximum and the signed deletion cost. It computes the fixed-receiver power both in coordinates and from all spatial frequency differences. It checks the indicator and \(f_G\)-weighted powers, the diagonal, and the contributions of five explicit ratios. The largest boundary identity and correlation residuals were below \(6.0\times10^{-16}\) and \(5.5\times10^{-17}\), respectively.

At \(p=1000033\), on the finite early pair \((9,25)\), deleting six spatial frequencies kept the signed pairing near \(3.77\times10^{-4}\). The localized power was about \(6.88\times10^{-5}\), with diagonal \(1.51\times10^{-5}\). The stronger-cut replay at \(p=100049\) exercises two time blocks with fourteen deletions in each. These finite comparisons check the identities and deletion bounds. Their fixed small cut sizes are chosen for replay, and the samples do not establish the prime-uniform signed estimate.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-spatial-band-check.py \
  --primes 997 12553 100049 1000033
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-spatial-band-check.py \
  --primes 997 12553 100049 --block 2 --credit-cap 1 --pieces 6 \
  --frequency-cut 14 --upper-factor 14
~~~
