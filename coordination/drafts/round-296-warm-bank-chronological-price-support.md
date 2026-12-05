# Enforce warm chronology inside the joined exterior-price support

Use the genuine R295 warm occupation on \(I=[l,r)=[a_0+1,m)\), the same adjusted exterior probe \(k_s\), and the original receiver vector \(v\) extended by zero. The preceding reduction makes \(h_s=k_s-v\) the signed linear test on the warm positive factors \(c_s=C_s^y\), up to the explicitly paid \(O_\eta(1+N/G)\) warm-price replacement. Keep the remaining selected-site debit, marked work and Gram term in their original positions. Qualifying primes are taken first at sufficiently large fixed \(M\). [Joined price reduction](round-296-warm-bank-joint-warm-price-support.md#bound-the-exterior-and-the-original-receiver-price-with-one-support-function) · [Original first-gate expression](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Add the exact chronological equation to the support test

Let \(F_i=1/(nT)\) off the mark and \(F_0=1\), so the true warm factors obey \(a_s(i)=F_i/c_s(i)\). Write \(P=Q_+^0\), \(Q=Q_-^0\), \(J=I-P-Q\) for the genuine three projectors. The actual anchor \(y_l\) and the eliminated midpoint identity give
\[
 \mathcal L c-a=b,\qquad
 (\mathcal L u)_s=u_s-\mathbf1_{s>l}P u_{s-1}+Q\sum_{t<s}u_t,\qquad
 b_s=Qy_l+\mathbf1_{s=l}Py_l.
\]
The sum begins at \(l\). This identity is on the same clocks as the joined price. [Eliminated warm chronology](round-296-chronological-occupation-residual.md#eliminate-the-states-from-the-positive-activation-recurrence)

Use valid positive boxes \([L_{si},U_{si}]\), actual off-mark first masses \(M_s\), and the previous combined lag contact bound
\[
 \mathcal C(c)=\sum_{s,i}(\alpha_{si}c_{si}+\gamma_{si}F_i/c_{si})\le B .
\]
Here \(\alpha,\gamma\ge0\) come from the true cold factors and lag allowances, and are extended by zero at the mark. The price coefficient \(h\) and the first-mass multiplier \(\kappa\) are also zero at the mark. The mark interval may be pinned to the actual value, if used as an observation. For any real array \(\lambda\), adding \(\langle\lambda,a+b-\mathcal L c\rangle=0\) gives the joined support upper bound
\[
 \boxed{\quad
 B+\sum_s\kappa_s M_s+\langle\lambda,b\rangle
 +\sum_{s,i}\sup_{L_{si}\le z\le U_{si}}
   \left((h-\alpha-\kappa-\mathcal L^*\lambda)_{si}z+
                  \frac{F_i(\lambda-\gamma)_{si}}{z}\right).\quad}      \tag{1}
\]
The mass multiplier in the array is repeated only off the mark. Setting \(\lambda=0\) recovers the previous support. A positive reciprocal coefficient has its maximum at a box endpoint. A negative reciprocal coefficient has the usual clipped square-root maximizer when the linear coefficient is also negative. This retains both contact orientations and charges the original price once.

## Choose the test by a backward recursion at a positive reference

Take any positive reference occupation \(w\), and put \(H_s(i)=F_i/w_s(i)^2\), \(D_s=(I+H_s)^{-1}\) on the diagonal. Choose \(\lambda\) by the backward triangular equation
\[
       (\mathcal L^*+H)\lambda=h-\alpha-\kappa+H\gamma.                 \tag{2}
\]
It has a unique solution because its diagonal blocks are \(I+H_s\). For a direct recursion set \(z_r=0\) and iterate
\[
 \lambda_s=D_s(h_s-\alpha_s-\kappa_s+z_{s+1})+(I-D_s)\gamma_s,\qquad
 z_s=Qz_{s+1}+K\lambda_s .
\]
Indeed \(z_{s+1}=P\lambda_{s+1}-Q\sum_{t>s}\lambda_t\), with a zero next row at the right boundary. The homogeneous operator for \(z\) is
\[
 Q+KD_s=\tfrac12\{I-J+K(2D_s-I)\},
\]
the same centered midpoint form as the physical divided-difference evolution. Its norm is at most one. The recursion needs only applications of the genuine projectors and diagonal multiplications.

Let \(\mathfrak r(w)=\mathcal Lw-F/w-b\) be the exact chronological residual of the reference, and \(M_s(w)=\sum_{i\ne0}w_{si}\). Write
\[
 E_{si}^{\rm box}(w)=\max\left\{\frac{(L_{si}-w_{si})^2}{L_{si}},
                                     \frac{(U_{si}-w_{si})^2}{U_{si}}\right\}.
\]
The scalar maximization in (1) can now be paid by a single signed center and a nonnegative remainder. In fact (2) makes its linear coefficient \(H_s(i)(\lambda-\gamma)_{si}\), and for every \(z>0\) its difference from the value at \(w_{si}\) is exactly
\[
 H_s(i)(\lambda-\gamma)_{si}\frac{(z-w_{si})^2}{z}.
\]
The bracket is nonnegative and convex in \(z>0\). If \((\lambda-\gamma)_{si}\le0\), the value at the reference upper bounds the entire box. If \((\lambda-\gamma)_{si}>0\), the maximum increment is at an endpoint. Substituting \(w\) in the center gives the explicit upper bound
\[
 \boxed{\begin{aligned}
 \langle h,c\rangle\le{}&
   \langle h,w\rangle-\langle\lambda,\mathfrak r(w)\rangle
   +B-\mathcal C(w)+\sum_s\kappa_s(M_s-M_s(w))\\
 &+\sum_{s,i}(1-D_s(i))
    [\,h_{si}-\alpha_{si}-\kappa_{si}+z_{s+1}(i)-\gamma_{si}\,]_+
                                         E_{si}^{\rm box}(w).
 \end{aligned}}                                                       \tag{3}
\]
The sign comes from \(H(\lambda-\gamma)=(I-D)(h-\alpha-\kappa+z_{s+1}-\gamma)\). The exact difference identity uses \(\mathcal C(c)\) in place of \(B\) and the signed coefficient with \((c-w)^2/c\) in place of the last product. Thus one can test the chronology and the debit jointly without comparing their absolute values. If \(w\) lies in every box, (3) gives the exact scalar supremum in (1) for the choice (2). The reference is allowed to violate chronology; its signed residual then enters the first line once.

For \(h_s=g\in\operatorname{ran}Q\) constant through the interval and \(\alpha=\gamma=\kappa=0\), the recursion simplifies to \(z_s+g=(Q+KD_s)(z_{s+1}+g)\) with terminal value \(g\). Thus the scalar remainder in this branch is controlled by the positive part of a genuine centered homogeneous propagation, multiplied by the reference negative-to-total factor \(1-D_s\) and the box error. For a changed exterior probe the same recurrence keeps its actual time variation rather than replacing it by the constant test.

## Restart on the warm floor to obtain a contact budget without boxes

At the actual first clock \(l\), start a reference orbit \(u_l=x_l\) from the genuine cold state and run the same warm update used for \(y\). Write \(w_s=C_F(u_s)\), \(a_s^w=F/w_s\), and \(d=u_l-y_l\). The chronological residual on the same interval is just \(Qd+\mathbf1_{s=l}Pd\). In particular, with the adjoint from (2),
\[
 -\langle\lambda,\mathfrak r(w)\rangle
 =-\left\langle P\lambda_l+Q\sum_{s=l}^{r-1}\lambda_s,d\right\rangle.   \tag{4}
\]
The exact difference version of (3) now has a remainder \(\sum_{s,i}\rho_{si}\mathcal D_{si}\), where
\[
 \rho_{si}=\frac{(\lambda-\gamma)_{si}}{w_{si}},\qquad
 \mathcal D_{si}=a^w_{si}c_{si}+w_{si}a_{si}-2F_i
               =\frac{F_i(c_{si}-w_{si})^2}{w_{si}c_{si}}\ge0.       \tag{5}
\]
For two orbits with identical floor \(F\), the midpoint loss identity at each step pays twice this contact. Summing over the actual window gives
\[
  2\sum_{s,i}\mathcal D_{si}\le \|x_l-y_l\|^2-\|u_r-y_r\|^2.          \tag{6}
\]
This retains the marked contact and follows by dropping the nonnegative velocity and mean costs. The true cold and warm starts are both zero. At each clock before \(l\), the cross-floor midpoint loss bounds the increase of their squared distance by \(2(n-1)/(nT)\). Indeed the bulk contact is nonnegative and the two marked products sum to at least two. Thus \(\|x_l-y_l\|^2\le 2l(n-1)/(nT)\), and the right side of (6) is \(O(T^{-1/2})=O(N^{-2})\) for \(l=a_0+1\). This bound uses only the two original trajectories through the restart and the warm update from the same first clock. It is independent of receiver-mass exclusion. [Audited cross-floor loss](../../research/gpt-independent-audit-289.md)

For any \(R\ge0\), the signed remainder is bounded above by
\[
 \sum_{s,i}\rho_{si}\mathcal D_{si}
 \le \frac R2\big(\|x_l-y_l\|^2-\|u_r-y_r\|^2\big)
      +\sum_{s,i}[\rho_{si}-R]_+\mathcal D_{si}.                         \tag{7}
\]
For example, \(R=N^3/G\) pays the first term at \(O(N/G)\). The signed boundary work (4) and the original price comparison still have to be kept in the subsequent estimate. The boundary vector in (4) has norm \(\|z_l\|\), since \(z_l=P\lambda_l-Q\sum_s\lambda_s\) and the sectors are orthogonal. In particular the absolute boundary pairing is at most \(O(N^{-1})\|z_l\|\). For the exact chronological comparison alone, choose \(\alpha=\gamma=\kappa=0\) in (2). The incoming signed price then stays in \(h\) and the exact linear readout is
\[
 \langle h,c\rangle=\langle h,w\rangle
   -\left\langle P\lambda_l+Q\sum_{s=l}^{r-1}\lambda_s,d\right\rangle
   +\sum_{s,i}\rho_{si}\mathcal D_{si}.                                 \tag{8}
\]
The original adjusted coefficient \(h=k-v\) is the test in both occurrences. A proof of a small tail in (7) can precede any estimate of (4) or of the reference readout. To use a one-sided estimate for (8), keep the sign of (4) and any cancellation with the reference readout.

## First-gate criterion

Insert the upper bound (3) for \(\langle h,c\rangle\) in the previous expression with the original bare marked work, threshold, Gram term and remaining selected-site debit. The signed residual \(-\langle\lambda,\mathfrak r(w)\rangle\), contact reserve \(B-\mathcal C(w)\), and the positive weighted box remainder are now separate measured or bounding quantities. This can be used with the actual warm reference on a finite replay or with a candidate based on the cold history in an asymptotic argument. An admissible reference and multipliers that give the required uniform signed upper bound remain to be found. [Original final price insertion](round-296-warm-bank-joint-warm-price-support.md#bound-the-exterior-and-the-original-receiver-price-with-one-support-function)

## Independent estimates for the restarted orbit

- **Positive weighted contact.** With \(h\), \(w\) and the exact \(\alpha=\gamma=\kappa=0\) adjoint fixed, bound \(N^{-1}\sum_{s,i}[\rho_{si}-N^3/G]_+\mathcal D_{si}\) on the genuine qualifying primes. A vanishing iterated limsup, primes first at fixed \(M\), pays the positive remainder in (8) without a claim about the sender or the boundary. A finite witness or a counterexample for arbitrary input constrains only the corresponding finite claim or auxiliary inequality.
- **Signed restart boundary.** With the same adjoint, seek a one-sided subscale estimate for (4), or prove the sufficient bound \(\|z_l\|=o_M(N^2)\). A time-constant \(g\in\operatorname{ran}Q\) can be separated at this step: its contribution to \(z_l\) has norm at most \(2\|g\|\) by the contraction formula above. The remaining bound must use the actual time-dependent correction and the full receiver coefficient in \(h-g\). This can be studied with (5) left symbolic. A positive boundary that is only paid by cancellation with the restarted readout must be carried into that joint estimate.

After either estimate, the first-gate comparison still uses the restarted readout \(\langle h,w\rangle\), the bare mark, Gram term, threshold, selected-site debit and original paid price conversion. On exceptional primes retain the sector and full-mask corrections in the original score.

The genuine common sender's translated-pair bracket is a separate prospect for class-specific exclusion. Its missing deep-overlap and masked-energy estimate does not enter either proof above. A result for any one estimate retains its own hypotheses until the full comparison is reassembled. [Physical sender's translated test and scope](../../research/gpt-physical-sender-squared-receiver-mass-296.md#verdict)

## Finite replay

The 1024-bit Arb replay at \(p=97,2069\) uses the genuine receiver and warm and cold histories on the indicated clocks, with an auxiliary time-dependent negative Fourier probe for \(k_s\). It checks the chronological and adjoint equations, (3) against the scalar suprema, (4) and (8) with their signs, and the full loss identity behind (6). These are finite tests of the accounting. The auxiliary probes are not the full residual bank. [Replay script](round-296-warm-bank-chronological-price-support-check.py)
