# Threshold dependence of the credited receiver covariance

This draft continues the [shifted weight comparison](delayed-window-shifted-covariance.md) on the original positive-floor orbit. All thresholds on the same orbit use a single signed sum of piecewise linear functions. At critical orbit energy, the scaled covariance has a uniform modulus in the logarithm of the threshold. A positive gap of fixed scaled size within a bounded interval therefore persists at a fixed threshold along a subsequence. The asymptotic bound remains open.

## All thresholds on one orbit

Keep \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and the floor \(1/T\). Fix one of the positive reflected time filters from the [temporal-mode reduction](delayed-window-temporal-modes.md). Let \(V_i\) be the centered spatial quadratic contribution in (10) of the shifted covariance draft. It is independent of \(\eta\). Off the root put
\[
C_i=\sum_{a<t<b}A_{+,t}(i),\qquad
r_i=\frac{\sqrt n}{d}(-z_b(i)-|z_a(i)|-C_i),\qquad
\theta_i=\frac{\sqrt n}{d}(-z_b(i)+z_a(i)).
\]
On \(r_i>0\), \(\theta_i\ge r_i>0\). For positive thresholds the genuine masked difference is therefore
\[
G_p(\eta)=P\bigl(\rho_\chi(m_\eta)-\rho_{\mathrm{triv}}(m_\eta)\bigr)
=\sum_{r_i>0}\frac{V_i}{\theta_i}(r_i-\eta)_+ .
\tag{1}
\]
The original positive credit is part of \(r_i\) throughout. Sorting \(r_i>0\) in decreasing order evaluates the whole curve with two prefix sums. Between consecutive distinct breakpoints its derivative is
\[
G_p'(\eta)=-\sum_{r_i>\eta}\frac{V_i}{\theta_i}.
\tag{2}
\]
In particular the supremum on any fixed threshold interval occurs at a breakpoint or an endpoint. This also gives a direct test of the stronger condition that every tail sum in (2) is nonpositive.

## Uniform control of threshold variation at critical energy

Write \(\mathcal M=1+\max_{t\le b}\|z_t\|^2\). Let \(U_i=\sum_j\lambda_j^2(|(K\Phi_j)(i)|^2-|\Phi_j(i)|^2)\) be the local covariance with the original spatial input. For every fixed \(0\le m_i\le1\), (2), (3) and (5) of the temporal-mode draft give
\[
\left|\sum_i m_i U_i\right|
\le \frac{2}{d^2}\sum_{h=1}^{d-1}\|z_h\|^2
 + \frac6d\sum_{h=1}^{d-1}c_h\|z_h\|^2
\le \frac{5\mathcal M}{d}.
\tag{3}
\]
Here \(c\) is the even probability kernel obtained by convolving the filter kernel with itself, so \(\sum_{h=1}^{d-1}c_h\le1/2\). Test (3) separately on the positive and negative supports of \(U\) to obtain \(\sum_i|U_i|\le10\mathcal M/d\). These masks may depend on the actual orbit.

For fixed \(\eta_0>0\), write \(R_0=\{i\ne0:r_i>\eta_0\}\), so \(|R_0|/n\le\mathcal M/(\eta_0^2d^2)\) by the terminal state. The difference between \(V_i\) and \(U_i\) comes from subtracting the spatially constant component of \(\Phi_j\) in the input. Its squared norm on \(R_0\), summed with the weights \(\lambda_j^2\), is \(O_{\eta_0}(\mathcal M^2/T^3)\). Indeed the spatial mean of \(\phi_t\) is \(2g_t/\sqrt n\) and the rectangular variance of \(g_t\) is \(O(\mathcal M/T)\) as in the shifted weight estimate. By Cauchy–Schwarz with \(\sum_j\lambda_j^2\|\Phi_j\|^2=O(\mathcal M)\) we get
\[
L_p(\eta_0):=\sum_{i\in R_0}|V_i|
\le \frac{10\mathcal M}{d}
+O_{\eta_0}\!\left(\frac{\mathcal M^{3/2}}{T^{3/2}}+\frac{\mathcal M^2}{T^3}\right).
\tag{4}
\]
This bounds the signed density in (1) in absolute value before any summation in threshold.

Since \(\eta/\theta_i\le1\) on \(r_i>\eta\), (2) gives
\[
|G_p(\eta_2)-G_p(\eta_1)|
\le L_p(\eta_0)\left|\log(\eta_2/\eta_1)\right|
\qquad(\eta_1,\eta_2\ge\eta_0).
\tag{5}
\]
Each weight \((r_i-\eta)_+/\theta_i\) is also decreasing from a value at most one to zero, so the total variation of \(G_p\) on \([\eta_0,\infty)\) is at most \(L_p(\eta_0)\). In the critical-energy regime \(\mathcal M=O(\sqrt T)\), (4) gives \(L_p(\eta_0)=O_{\eta_0}(T^{-1/2})\), uniformly in the filter family.

Consequently on each compact subinterval of \((0,\infty)\), checking \(\sqrt T(G_p)_+\to0\) on a fixed dense subset is equivalent to uniform convergence of the positive part to zero on that interval, for a given choice of time filters. Conversely, a sequence with \(\sqrt T G_p(\eta_p)\ge\epsilon>0\) for thresholds in such an interval yields a fixed threshold and a subsequence with \(\sqrt T G_p(\eta)\ge\epsilon/2\). To see this, take a subsequence for which \(\eta_p\) converges to \(\eta\), then use (5). This precludes positive gaps of the required asymptotic size disappearing into increasingly narrow threshold intervals on compact subsets. The same regularity bound holds for the original unfiltered covariance by the first term of (3).

## Time curvature in the original unfiltered covariance

Let \(D_i=z_a(i)-z_b(i)\), \(v_t(i)=z_{t+1}(i)-z_t(i)\), and \(O_i=\overline A_+(i)\overline A_-(i)\). The bars and variances in this section are over \(a\le t<b\) with uniform weight. Define the signed temporal second difference sum
\[
\mathscr C_i=\sum_{j=1}^{d-1}j(d-j)\bigl(z_{a+j+1}(i)-2z_{a+j}(i)+z_{a+j-1}(i)\bigr).
\]
Summing by parts gives \(\mathscr C_i=(d-1)(z_a(i)+z_b(i))-2\sum_{a<t<b}z_t(i)\). The state equation \(K\phi_t=z_t+2v_t\) gives the exact balance
\[
\operatorname{Var}_t((K\phi_t)(i))-\operatorname{Var}_t(\phi_t(i))
=4(O_i-w_i)+2\operatorname{Var}_t(v_t(i))-\frac{2D_i}{d^2}\mathscr C_i .
\tag{6}
\]
To verify it, \(\operatorname{Var}_t(z_t(i))-\operatorname{Var}_t(\phi_t(i))=4(O_i-w_i)\) by \(\phi_t=A_{+,t}+A_{-,t}\), \(z_t=A_{+,t}-A_{-,t}\) and \(A_{+,t}A_{-,t}=w_i\). The additional terms in the variance of \(z_t+2v_t\) are \(4\operatorname{Cov}_t(z_t,v_t)+4\operatorname{Var}_t(v_t)\). The telescoping difference of squares yields
\[
4\operatorname{Cov}_t(z_t(i),v_t(i))
=\frac2d\bigl((z_b(i)-\bar z_i)^2-(z_a(i)-\bar z_i)^2\bigr)
-2\,\overline{v_t(i)^2}.
\]
The endpoint difference equals \(D_i(2\bar z_i-z_a(i)-z_b(i))\), and the curvature formula gives \(2\bar z_i-z_a(i)-z_b(i)=(D_i-\mathscr C_i)/d\). Using \(\overline v_i=-D_i/d\) completes (6).

Thus the original covariance is
\[
\Gamma(m_\eta)=
\sum_i m_{\eta,i}\bigl(4(O_i-w_i)+2\operatorname{Var}_t(v_t(i))\bigr)
-\frac{2}{d^2}\sum_i B_\eta(i)\mathscr C_i .
\tag{7}
\]
The first two terms are nonnegative. In the threshold derivative, divide (6) by \(D_i\) on \(r_i>\eta\). The curvature term then becomes an unweighted sum of \(\mathscr C_i\) over the actual nested sets. It is sufficient to prove that this curvature pays for the two terms \(4(O_i-w_i)/D_i\) and \(2\operatorname{Var}_t(v_t(i))/D_i\) in those tail sums. More generally (7) requires a lower bound on the hinge-weighted curvature up to \(o(T^{-1/2})\) in the original covariance units. This test does not pass through a time filter.

## A separate persistence condition for excess negative occupation

The other term in (7) of the [masked covariance draft](delayed-window-masked-covariance.md) has a direct expression in the mean state. Since \(A_{+,t}-A_{-,t}=z_t\), it is \(Q_\eta(i)=(-2\bar z_i-C_i-\eta d/\sqrt n)_+\). On the genuine receiver define
\[
H_t(i)=\mathbf1_{\{r_i>\eta\}}
\left(-z_t(i)-C_i/2-\eta d/(2\sqrt n)\right)_+ .
\]
Convexity gives the pointwise bound \(Q_\eta\mathbf1_{\{r_i>\eta\}}\le2\overline H\), and Jensen in time gives
\[
\|Q_\eta\mathbf1_{\{r_i>\eta\}}\|^2
\le\frac4d\sum_{t=a}^{b-1}\|H_t\|^2 .
\tag{8}
\]
Every time-slice hinge charges half of the same full-window credit \(C_i\). If the left side exceeds \(\epsilon\sqrt T\) along a critical-energy sequence, then a positive fraction of times have \(\|H_t\|^2\ge\epsilon\sqrt T/8\). Indeed \(\|H_t\|^2\le\mathcal M\), and (8) forces their average squared norm to be at least \(\epsilon\sqrt T/4\). The selected times may lie a fixed positive fraction of \(d\) away from both ends after choosing that fraction small enough. This forces the occupation obstruction to persist on earlier negative states of the same final receiver, with the actual positive credit retained. The prime-uniform bound on those time slices is still required.

## All-breakpoint scans and an interval certificate

The floating-point scan checks every breakpoint, including the continuous extension to \(\eta=0\), on all 1,372 target primes through 25,000. There are 1,367 orbits with at least one positive height. With \(\ell=\min(\lfloor d/4\rfloor,\operatorname{round}(\sqrt T))\), the shifted filtered comparison has positive values at two primes. The listed values are maxima of \(\sqrt T G_p\) on the computed curves.

| \(p\) | Maximizing \(\eta\) | Maximum |
| ---: | ---: | ---: |
| 12553 | \(0.0221095242\) | \(4.0749133\cdot10^{-6}\) |
| 17761 | \(0.0215353610\) | \(9.3387038\cdot10^{-10}\) |

The original unfiltered covariance has no positive maximum in this scan at tolerance \(10^{-12}\) in scaled units. Every original tail sum in (2), with the unfiltered local contributions substituted for \(V_i\), was also nonpositive at that tolerance. The unfiltered replay independently computes the curvature balance (6) on each orbit.

At \(p=12553,\eta=23/1000\), the actual receiver is exactly the two indices \(863,5413\) in the cyclic ordering. At that threshold the interval replay gives the following disjoint signs.

| Quantity multiplied by \(\sqrt T\) | Outward interval |
| --- | --- |
| Original covariance \(\Gamma(m_\eta)\) | \((-7.37,-7.36)\cdot10^{-6}\) |
| Filtered covariance \(\Gamma_S(m_\eta)\) | \((2.77,2.78)\cdot10^{-6}\) |
| Shifted filtered difference \(G_p(\eta)\) | \((2.56,2.57)\cdot10^{-6}\) |

The certificate uses \(n=6276,\ T=19,\ a=4,\ b=76,\ \ell=4\) and the exact positive floor. It evaluates the Paley update on dyadic trial states using Arb balls and adds the successive counting-norm local defects, using nonexpansiveness to enclose the exact trajectory from its zero start. The last-state error bound is below \(9.75\cdot10^{-14}\). The masks and positive credit are evaluated with the corresponding enclosures at all times. The time-filter eigenvalues are rational, computed from the integer coefficients of \(D_\ell^3\) by integrating \(\sin u D_\ell(u)^3\), then dividing the nonconstant cosine coefficients by twice the constant coefficient.

The certificate disproves the exact aggregate nonpositivity of the filtered comparison on prime fields. The asymptotic filtered bound, the original covariance bound and the occupation estimate remain open.

```sh
.venv/bin/python -B research/paley-delayed-threshold-covariance-check.py --through 25000 --certify-positive-gap
.venv/bin/python -B research/paley-delayed-threshold-covariance-check.py --through 25000 --unfiltered
```
