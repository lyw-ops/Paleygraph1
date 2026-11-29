# R247 spectral localization of the actual secant root response

The genuine two-resolvent response admits a positive spectral estimate even though the centered symmetric pencil need not commute with the Paley reflection. A quantitative cutoff removes the relatively large singular values from the required estimate. A single inverse also gives a weaker spectral sufficient condition for the original first tail via the actual stationary energy. At small singular values, an exact identity reduces the rooted spectral mass to a weighted signed pairing with the Paley root column. The requisite prime-uniform bound on that pairing remains open. [R247 mission](../coordination/missions/round-247/secant-root-prime-estimate.md)

## Actual secant and centered pencil

Use eligible primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_*=\frac12\log(4T+1)\), \(I=[t_*-1/16,t_*]\), and \(r_*=e^{-2t_*}\asymp T^{-1}\). Use counting norms and the actual positive stationary floor \(\tau=T^{-2}\), fixed in width, with \(\omega_0=1\) and \(\omega_i=\tau/n\) off the root. The original orbit retains floor \(1/T\). On any edge \(s<t\) of a sufficiently fine fixed partition of \(I\), write \(h=t-s\), \(\delta_v=\tanh v\), and \(w_v=\delta_v K u_v\) with \(u_v^2=w_v^2+4\omega\) coordinatewise. Put \(j=\mathbf1/\sqrt n\), \(P=I-jj^{\mathsf T}\), and
\[
 D=\operatorname{diag}\left(\frac{w_t+w_s}{u_t+u_s}\right),\qquad
 W=I+r_*^{-1}(I-D^2),\qquad
 R_v=(I-\delta_v KD)^{-1}.
\]
Here \(K=K^{\mathsf T}\), \(K^2=P\), and \(Kj=0\). All inverses applied to centered vectors remain centered. The \(W\) norm is \(\|z\|_W^2=\langle z,Wz\rangle\). The constants below are independent of \(p\), of the edge, and of its length \(h\) when \(h\le1/16\), unless a fixed partition is explicitly used.

Let \(e=P e_0\), \(F=PDP|_{\operatorname{ran}P}\), \(A=K-\delta_s F\) on \(\operatorname{ran}P\), and \(L=A^{-1}\). Since \(\|F\|\le1\) and \(K\) is an involution on this space, \(\|Az\|\ge (1-\delta_s)\|z\|\asymp r_*\|z\|\). Also \(\|A\|\le2\). Thus the signed spectrum of \(A\) has a gap of order \(r_*\) at zero, although there need be no larger gap. The exact identities are \(R_s=L K\) on the centered space, \(R_s K e_0=L e\), and \(R_s^2 K e_0=L K L e\).

For arbitrary \(z=R_v b\), the contraction identity and \(K^2=P\) give
\[
\begin{aligned}
 2\langle b,z\rangle-\|b\|^2
 &=\|z\|^2-\delta_v^2\|KDz\|^2\\
 &=(1-\delta_v^2)\|z\|^2+\delta_v^2\|(I-D^2)^{1/2}z\|^2
       +\delta_v^2|\langle j,Dz\rangle|^2 .
\end{aligned}
\]
This bounds \(R_v\) by \(O(r_*^{-1})\) from counting norm to \(W\) norm. Since \(|\delta_t-\delta_s|\lesssim h r_*\), the resolvent identity implies
\[
 \|(R_tR_s-R_s^2)b\|_W
 \le |\delta_t-\delta_s|\,\|R_t K D R_s^2 b\|_W
 \lesssim h\|R_s^2 b\|_W.                                             \tag{1}
\]
For a sufficiently fine fixed partition the two response norms are therefore comparable, with the same actual secant throughout (1). In particular, the target on an edge is equivalent to \(\|L K L e\|_W^2=o(r_*^{-3/2})\). [R233 stationary family and width geometry](gpt-positive-floor-root-drift-233.md)

## Weighted estimate in symmetric-pencil spectral bands

Write \(P_\sigma=(P+\sigma K)/2\), \(\sigma\in\{+1,-1\}\), and introduce on \(\operatorname{ran}P\)
\[
 G=\frac{AK+KA}{2}
   =(1-\delta_s)I+\delta_s\sum_\sigma P_\sigma(I-\sigma D)P_\sigma .
\]
This is positive definite. For \(z_\sigma=P_\sigma z\), first split \((I-D^2)^{1/2}z\) into the two terms and then use \(1-D_i^2\le 2(1-\sigma D_i)\). It follows that \(G\succeq c r_* W\) as quadratic forms on the centered space. By the Paley entry and mass bounds, \(w_v(0)=O(1)\) uniformly on \(I\), since \(\|u_v\|_1\le2\sqrt{(1+\gamma\tau)n}\) for \(\gamma=1-1/n\). Thus \(D_0\), a weighted average of the two root ratios \(w_v(0)/u_v(0)\), stays uniformly away from \(\pm1\). The same comparison with \(W\) gives \(G\succeq c e e^{\mathsf T}\). This last lower bound uses the bounded root and the actual smoothing. With those facts it does not require a prime-specific spectral estimate.

For each dyadic shell \(\lambda\le |A|<2\lambda\) between the absolute gap and \(2\), write \(Q_\lambda\) for its spectral projector, including both signs of the eigenvalues. The smallest dyadic scale is comparable to \(r_*\). The compression obeys \(\|Q_\lambda G Q_\lambda\|\le 2\lambda\), by the anticommutator formula and \(\|K\|=1\). Positivity gives
\[
 \|Q_\lambda G Q_\mu\|\lesssim\sqrt{\lambda\mu}.
\]
If \(\lambda\ge4\mu\), let \(X=Q_\lambda K Q_\mu\). On these two spectral spaces the equation \(A_\lambda X+X A_\mu=2Q_\lambda G Q_\mu\) gives
\[
 \|X\|\le 2\lambda^{-1}\|Q_\lambda G Q_\mu\|
                 +(2\mu/\lambda)\|X\|,
\]
because the larger signed block has inverse norm at most \(\lambda^{-1}\). The adjoint handles \(\mu\ge4\lambda\), and \(\|K\|=1\) handles nearby scales. Thus
\[
 \|Q_\lambda K Q_\mu\|\lesssim
       \sqrt{\frac{\min(\lambda,\mu)}{\max(\lambda,\mu)}}.              \tag{2}
\]
This derivation uses spectral separation in absolute value. It makes no assumption that either \(K\) or the two sector blocks commute with \(A\).

For any centered \(b\), put \(z=L K L b\). Since \(A z=K L b\) and \(K^2=I\) on the centered space, there is the exact positive identity
\[
 \langle z,Gz\rangle=\langle A z,Kz\rangle
                    =\langle L b,z\rangle=\langle L^2 b,K L b\rangle .
\]
Combining it with (2), and using
\(\lambda^{-2}\mu^{-1}\sqrt{\min(\lambda,\mu)/\max(\lambda,\mu)}
 \le(\lambda\mu)^{-3/2}\), proves
\[
 \boxed{\quad
 \|L K L b\|_W^2
 \lesssim r_*^{-1}
       \left(\sum_\lambda \lambda^{-3/2}\|Q_\lambda b\|\right)^2 .
 \quad}                                                              \tag{3}
\]
In particular, this is an estimate for a truncated input as well as the full root. It does not assert a diagonal spectral formula for \(L K L\).

Define \(\mu_e(u)=\|\mathbf1_{[-u,u]}(A)e\|^2\). By the compression of \(G\) to this spectral interval and \(G\succeq c e e^{\mathsf T}\), one has \(\mu_e(u)\lesssim u\). If \(b=\mathbf1_{\{|A|\ge a\}} e\), (3) gives \(\|L K L b\|_W^2\lesssim r_*^{-1}a^{-2}\) for \(a\gtrsim r_*\). Thus for any fixed \(0<\epsilon<1/4\), the input with \(|A|\ge r_*^{1/4-\epsilon}\) contributes \(o(r_*^{-3/2})\) in squared \(W\) norm, also in the exact two-resolvent response by (1). Only the actual rooted input below this cutoff needs the estimate. For example, a uniform bound
\[
 \mu_e(u)\lesssim u^{5/2+\eta}
 \qquad (r_*\lesssim u\le 2 r_*^{1/4-\epsilon})                         \tag{4}
\]
for any fixed \(\eta>0\) would suffice for the remaining input, by dyadic summation in (3). At the smallest scale the range in (4) starts at the actual gap \(1-\delta_s\asymp r_*\). One may decrease \(\eta\) below \(1/2\) so that the sum is dominated by that scale. This gives \(O(r_*^{-3/2+\eta})\) for the retained squared norm. No uniform improvement of the generic bound \(\mu_e(u)\lesssim u\) to (4) has been proved here.

## A weaker one-inverse spectral route to the first tail

The same pencil gives a separate sufficient energy test. Define the actual nonnegative cross loss and the common linear forcing by
\[
 \mathcal L_{st}=\sum_i \ell_i,\qquad
 \ell_i=\frac{u_t(i)u_s(i)-w_t(i)w_s(i)-4\omega_i}{4},\qquad
 b_{\rm act}=u_v-Dw_v=\tfrac12(I-D^2)(u_t+u_s)\quad(v=s,t).
\]
The second identity uses \(u_t-u_s=D(w_t-w_s)\). A coordinate computation then gives
\(b_{{\rm act},i}^2/(1-D_i^2)=4\omega_i+2\ell_i\).
The ratio is defined everywhere at the positive floor. The root value of \(b_{\rm act}\) is bounded above and below by positive constants. Let \(b_{\rm bulk}\) be \(b_{\rm act}\) with its root set to zero.

For any \(b=(I-D^2)^{1/2}a\) and \(y=R_s Kb\), the vector \(y\) is centered and \(Ky=\delta_s P D y+P b\). Squaring, and using weighted Cauchy–Schwarz on \(\langle D y,b\rangle\) and the separate mean term \(\langle j,Dy\rangle\langle j,b\rangle\), gives
\[
 r_*\|y\|_W^2
 \lesssim (1-\delta_s^2)\|y\|^2+\delta_s^2\|(I-D^2)^{1/2}y\|^2
                       +\delta_s^2|\langle j,Dy\rangle|^2
 \lesssim \|a\|^2 .                                                  \tag{5}
\]
For the last inequality, the preceding three terms equal
\(2\delta_s\langle P D y,P b\rangle+\|P b\|^2\); split the projection term and absorb half of the corresponding squares. Applying this to \(b_{\rm bulk}\) bounds the counting norm of \(R_s K b_{\rm bulk}\) by
\(C\sqrt{(\tau+\mathcal L_{st})/r_*}\).

The R233 crossed width identity gives
\(\mathcal L_{st}\le(\cosh h-1)\langle q_t,q_s\rangle\lesssim h^2r_*E_s\), where \(E_s=\|w_s\|^2\). The last bound uses norm comparability on \(I\). Since \(w_s=\delta_s R_s K b_{\rm act}\), the difference between \(\|w_s\|\) and \(\delta_s b_{{\rm act},0}\|L e\|\) is bounded by \(C h\sqrt{E_s}+C\sqrt{\tau/r_*}\). Choose the fixed partition short enough to absorb the first term. The second is \(o(1)\) at \(\tau=T^{-2}\), and \(E_s\gtrsim1\), since \(\|P u_s\|\ge u_s(0)-2g_s/\sqrt n\) with \(u_s(0)\ge2\) and bounded \(g_s=\langle j,u_s\rangle/2\). Consequently \(\|L e\|^2\asymp E_s\) on these actual edges. The endpoint comparison in R233 and the first-tail transfer in R227–R220 then show that \(\|L e\|^2=o(\sqrt T)\) on any one such edge suffices for the original one-sided credited tail, with the original \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), floor \(1/T\) and fixed threshold. This implication does not require a bound for the scalar increment \([B]_I\) of R246. [R233 crossed identity and floor estimate](gpt-positive-floor-root-drift-233.md) · [R227 transfer to R220](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)

The generic \(\mu_e(u)\lesssim u\) gives counting squared contribution \(O(a^{-1})\) to \(\|L e\|^2\) from \(|A|\ge a\). One can discard \(a=r_*^{1/2-\epsilon}\) for any fixed \(0<\epsilon<1/2\). The condition \(\mu_e(u)\lesssim u^{3/2+\eta}\) for \(1-\delta_s\le u\le 2a\), with some fixed \(\eta>0\), would then give \(o(\sqrt T)\) directly by dyadic summation. This exponent is weaker than (4). The conclusion concerns the original first tail rather than the proposed two-resolvent bound.

## Actual Paley root-column test at small singular values

For \(a\) below a fixed sufficiently small absolute constant, let \(v=\mathbf1_{[-a,a]}(A)e\) and \(k_0=K e\). All quantities here depend on the genuine secant. Since \(F e=D_0 e-n^{-1/2}P D j\), there is the exact identity
\[
 K e=Ae+\delta_s D_0 e-\delta_s n^{-1/2}P D j .
\]
Use \(K A=I-\delta_s K F\) on the centered space and \(\langle e,v\rangle=\|v\|^2\) to obtain
\[
 \boxed{\quad
 \delta_s\langle k_0,Dv\rangle
   =\|v\|^2-\|Av\|^2-\delta_s D_0\langle Av,v\rangle
      +\frac{\delta_s}{\sqrt n}\langle Av,P D j\rangle .
 \quad}                                                              \tag{6}
\]
In particular, up to \(O(a\,n^{-1/2}\|v\|)\), the right side is positive and comparable to \(\|v\|^2\). For example, a uniform signed estimate
\[
  |\langle k_0,Dv\rangle|\lesssim a^{3/4+\eta/2}\|v\|
\]
at the retained cutoffs for the single inverse would imply \(\mu_e(a)\lesssim a^{3/2+\eta}\), after reducing \(\eta\) if needed, since \(a^2/n\) is negligible for \(a\gtrsim r_*\). The explicit Paley bound \(\|k_0\|_\infty\le\sqrt p/n\) gives a related effective-support test from (6):
\[
 \mu_e(a)\lesssim n^{-1}
       \left(\frac{\|D v\|_1^2}{\|v\|^2}+a^2\right)                   \tag{7}
\]
whenever \(v\ne0\); if \(v=0\) the spectral mass is zero. At \(a\asymp r_*\), the support scale \(n a^{3/2}\) in the corresponding single-inverse test has order \(\sqrt n\). The ratio in (7) is for the actual projected rooted vector. A small effective support or stronger signed saving has not been established for this vector. The comparison uses the precise Paley entry bound but (7) also holds under general incoherence. In (6) the arithmetic issue is cancellation against the actual signed weight \(Dv\); complete moments of the unweighted root column do not give a bound for this correlated choice of weights.

The two-resolvent criterion and the weaker rooted one-inverse energy criterion thus both have a reduced near-zero spectral question. No polynomial-floor prime-uniform bound for either actual low-frequency measure is proved in this report. The first credited tail and the ordered nonzero-frequency pairing remain open. No numerical evidence enters the argument.
