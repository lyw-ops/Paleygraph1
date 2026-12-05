# The exterior price test with a reciprocal occupation constraint

Use the genuine cold and warm zero starts, original receiver \(S\), and full R287–R295 comparison. Put \(l=a_0+1\), \(I=[l,b)\), \(N=T^{1/4}\), and \(E=S^c\setminus\{0\}\). The previous spatial test bounded the exterior contribution by placing all warm first mass at its most favorable site. The same physical displacement instead permits a bound that charges the cost of such concentration in the actual cold–warm contact. It awaits independent review. [Priced receiver vector](round-296-priced-receiver-positive-sector-extension.md#all-receiver-rows-give-one-priced-vector-before-testing-against-v) · [Contact on the actual clocks](round-296-warm-bank-reciprocal-occupation-dual.md#keep-both-contact-orientations-on-the-physical-complement)

## Collapse the physical reciprocal terms by site

Write \(F=1/(nT)\), \(c_{si}=C_s^y(i)\), \(H_i^y=\sum_{s\in I}c_{si}\), \(H_E=H^y|_E\), and \(m_E=\sum_{i\in E}H_i^y\). On the bulk \(A_s^y(i)=F/c_{si}\), with \(c_{si}>0\). Use the same-clock genuine two-floor contact on \(I\) and subtract its marked excess and the contact of the already gated receiver summands. Let \(B>0\) be the remaining certified available contact for the bulk exterior. In particular that telescope gives a uniform \(B=O(1+|I|/T)\). One can further subtract any certified nonnegative lower bound on the exterior contact in the other orientation.

For each \(i\in E\), set
\[
 q_i=\sqrt F\sum_{s\in I}\sqrt{C_s^x(i)}.
\]
Cauchy–Schwarz in time at that **one physical site** gives
\[
 \boxed{\displaystyle
  \sum_{i\in E}\frac{q_i^2}{H_i^y}
  \le\sum_{s\in I,i\in E}\frac{F C_s^x(i)}{c_{si}}
  \le B .}                                                           \tag{1}
\]
Only actual cold factors and the genuine contact allowance enter \(q_i\) and \(B\). The left side depends on the same single occupation vector used by the priced receiver. Separate time blocks are allowed, provided their contact budgets are charged on their own clocks or summed in one common allowance. A certified replacement for \(q_i\) is \(\sqrt{F/u}\sum_{s\in I}\min(C_s^x(i),u)\) for any cap \(u>0\). This lower bound follows from \(\min(d,u)^2\le ud\) and requires only a clipped first norm. [Exact contact and the clipped-mass test](round-296-warm-bank-negative-class-tail-test.md#subtract-the-certified-negative-work-from-the-same-signed-score)

A two-orientation variant retains a linear term. For any of the genuine lag combinations write \(\sum_{s,i}(\alpha_{si}c_{si}+F\gamma_{si}/c_{si})\le B\) on the interval, taking absent coefficients as zero. Then \(\sum_i a_i H_i^y+q_i^2/H_i^y\le B\) holds with \(a_i=\min_{s\in I}\alpha_{si}\) and \(q_i=\sqrt F\sum_{s\in I}\sqrt{\gamma_{si}}\). A previously subtracted linear lower payment must be taken into account when using this variant.

## An exact support for the cumulative exterior occupation

For a real exterior weight \(w\), define
\[
 U_B(w)=\max\left\{\langle w,c\rangle:\ c_i\ge0,\ \sum_{i\in E}c_i=m_E,\
                                          \sum_{i\in E}q_i^2/c_i\le B\right\}.
\]
Use \(q_i^2/0=+\infty\) for \(q_i>0\), and \(0\) for \(q_i=0\). The true exterior occupation is feasible. This relaxation has the exact scalar dual
\[
 \boxed{\displaystyle
 U_B(w)=\inf_{\kappa\ge\max_i w_i}
 \left[\kappa m_E-\frac{1}{B}
                  \left(\sum_{i\in E}q_i\sqrt{\kappa-w_i}\right)^2\right].} \tag{2}
\]
For each \(\kappa\) the deduction follows directly from Cauchy–Schwarz, pairing the sum with \(\sum_i(\kappa-w_i)c_i\). For sharpness add multipliers \(\rho\ge0\) and \(\kappa\in\mathbb R\) for contact and the first mass. The support is the infimum of
\[
 \kappa m_E+\rho B-2\sqrt{\rho}\sum_i q_i\sqrt{\kappa-w_i},
 \qquad \kappa\ge\max_i w_i .
\]
This is obtained by maximizing \((w_i-\kappa)c_i-\rho q_i^2/c_i\) separately. For sharpness form the convex set of achievable triples of contact allowances, masses, and lower work values. It is closed because convergence of the masses bounds every nonnegative input coordinate, and the contact is lower semicontinuous. Separate a triple with the specified allowance and mass and work strictly above the feasible maximum. There is a feasible triple at the same allowance and mass, so the work coefficient of a strict separator is positive and can be normalized to one. This proves the dual, including budgets on the boundary. When \(\rho=0\), the same scalar supremum follows by taking positive-coordinate inputs. Optimizing \(\rho\) gives (2). Zero \(q_i\) and vanishing square-root terms at \(\kappa=\max w\) are allowed. The infimum can occur at infinity, for instance when the contact equals its minimum under the mass constraint.

There is a matching lower certificate for the relaxation at any \(\kappa>\max w\) for which
\[
 s(\kappa)r(\kappa)\le Bm_E,\qquad
 s(\kappa)=\sum_i q_i\sqrt{\kappa-w_i},\quad
 r(\kappa)=\sum_i q_i/\sqrt{\kappa-w_i}.
\]
Start with \(c_i=s(\kappa)q_i/(B\sqrt{\kappa-w_i})\). It uses contact \(B\) when some \(q_i>0\) and mass \(s(\kappa)r(\kappa)/B\). Assign the surplus mass to a maximizing weight \(w_{\max}\), which can only decrease the contact. The gap between (2)'s trial upper and this feasible work is exactly
\[
 (\kappa-w_{\max})\bigl(m_E-s(\kappa)r(\kappa)/B\bigr).
\]
The product \(s(\kappa)r(\kappa)\) is nonincreasing by Cauchy–Schwarz, so an interior optimum can be bracketed by a one-dimensional search. This also gives arbitrarily small gaps at a boundary optimum by approaching the left endpoint when the mass inequality holds there.

More generally retaining the linear term \(a_i c_i\) uses the same two-scalar dual with \(\kappa-w_i\) replaced by \(\kappa+\rho a_i-w_i\), and requires all these arguments to be nonnegative. Thus empty cold support at a maximizer can carry additional warm mass, while shifting mass away from every site of positive cold reciprocal weight incurs the quantified deduction in (2).

## Use the same exterior field in the original priced comparison

Let \(f\ge0\) be a test on \(S\) extended by zero. Write \(p=(I-Q_-^0)I_S f\), \(\Omega=H^y|_S\), and \(e\) for the same vector error in the previous priced restriction, with \(\|e\|=O_\eta(1)\). If \(u\in\operatorname{ran}Q_-^0\) is any real auxiliary test, then \(\langle u,H^y\rangle=-\langle u,y_b-y_l\rangle\). The exact priced scalar therefore satisfies
\[
 \begin{aligned}
 \langle f,g\rangle+\theta\|f\|_1
 \le{}& U_B\big(-(p+u)|_E\big)
       -\langle (p+u)|_S,\Omega\rangle
       -(p+u)(0)H^y_0\\
     &-\langle u,y_b-y_l\rangle+\langle f,e\rangle .
 \end{aligned}                                                         \tag{3}
\]
The bound follows by substituting (2) into the exact identity for the whole price. The mark contribution uses its actual sign and clock sum. The same shift that changes the exterior probe has its own exact endpoint term and its receiver and mark coefficients are restored. In particular the frozen warm debit has not been dropped or used twice in the exterior bound. When \(u=0\), \(\kappa=\max(-p|_E)\), and the reciprocal deduction is suppressed, this reduces to the single-site bound on exterior leakage. The complementary choice \(u=Q_-^0 I_S f\) makes the exterior coefficient zero, with the original endpoint work then fully visible in (3).

Taking \(f=v\) recovers \(H+\theta\|v\|_1\) on the left. In particular an independent upper bound of \(o(N)\) on (3) minus \(\theta\|v\|_1\) excludes cofinal qualification. The inherited transfer to the complete first-gate score keeps its original gated warm debit, prefix, deep signed rectangle and all corrections. The scalar contact constraints can be sharp as an occupation relaxation without giving a uniform signed upper bound on the real priced operator.

## Finite replay

The 1024-bit Arb replay checks (1) and the exact price identity on the genuine \(p=389\) and \(p=2069\) cold and warm trajectories. At \(p=389\), the optimized exterior upper bound is about \(6.65895\), against \(12.49890\) from concentration at a single site. The measured exterior pairing is about \(-2.28902\). At \(p=2069\) the corresponding two bounds are \(23.74032\) and \(43.67776\), with measured pairing about \(-3.19940\). Feasible occupation vectors attain the upper bounds for this relaxation to gaps below \(10^{-12}\), and their hypothetical priced scores are positive in both fixtures. Thus the gap to the actual exterior pairing on these tests persists even after optimizing the cumulative reciprocal constraint. The script also checks two exact models exercising an interior and a boundary optimum of (2). The feasible relaxed vectors are separate from the two genuine trajectories. [Replay script](round-296-priced-exterior-reciprocal-support-check.py)
