# Positive-spectrum leakage from a one-sided warm depth profile

Use the original warm bank, early and late endpoint signs, and full pooled price. On a grid of order \(e\mid n\), use the actual nonnegative negative depth \(v=[-\mathcal A_e y]_+\) in orthonormal class coordinates. The genuine endpoint bounds give \(\|P_+^{\rm grid}v\|=O(N^{1/4}+\sqrt G)\), with \(N=T^{1/4}\), \(G=\log(2+T)\). This draft controls a class of endpoint profiles by a spatial moment of their actual depth. It awaits independent review. [Original signed endpoint reduction](round-296-warm-bank-sparse-negative-endpoints.md) · [First gate and complete price](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## A sampled Fourier lower bound with no support-count condition

Let \(q\ge2\) and \(P(z)=\sum_{\ell=0}^{q-1}a_\ell z^\ell\), where \(a_\ell\ge0\) and \(m=\sum_\ell a_\ell>0\). Let \(J\subseteq\mathbb Z/q\) have density \(\rho>0\), and put \(B=(q^{-1}\sum_{u\in J}|P(e^{2\pi i u/q})|^2)^{1/2}\). Define
\[
 H_1=\sum_\ell \ell a_\ell,\qquad H_2=\left(\sum_\ell \ell^2a_\ell^2\right)^{1/2},\qquad
 E_\sigma=\min\!\left(\frac{\pi\sigma H_1}{\sqrt3 q},\frac{\pi\sqrt\sigma H_2}{\sqrt{2\rho}\,q}\right)
\]
for \(0<\sigma\le1\). If \(a_j>0\), choose \(0<r<1\), or \(r=0\) when \(j=0\) with \(r^j=1\). Then
\[
 \boxed{\quad
 B\ \ge\ \sqrt\rho\left[m\left(\frac{a_j r^j}{m}\right)^{\frac{1+r}{(1-r)\sigma\rho}}-E_\sigma\right]_+ .\quad}       \tag{1}
\]
Both moments are computable on the whole nonnegative profile, including an arbitrary number of small atoms.

For the proof give each \(u\in J\) the centered circle arc of length \(\sigma/q\) about \(u/q\); their disjoint union up to endpoints is \(I\), of normalized length \(\sigma\rho\). Put \(p(t)=P(e^{2\pi i t})\). The step function equal to the sampled value on each arc has root mean square \(B/\sqrt\rho\) on \(I\). The derivative bound \(\|p'\|_\infty\le 2\pi H_1\) gives the first error in \(E_\sigma\) by integrating squared distance from the arc center. For the second, on either half of an arc with half-width \(l=\sigma/(2q)\), Cauchy–Schwarz followed by integration gives
\[
 \int_0^l|p(t_0+u)-p(t_0)|^2\,du\le\frac{l^2}{2}\int_0^l|p'(t_0+u)|^2\,du.
\]
Use the corresponding negative half and \(\|p'\|_2=2\pi H_2\) on the circle. Thus the root mean square of \(p\) on \(I\) is at most \(B/\sqrt\rho+E_\sigma\).

On \(|z|=r\) there is a point \(z_0\) where \(|P(z_0)|\ge a_jr^j\) by the coefficient formula, including \(z_0=0\) for the constant term. On the unit circle \(\log(|p|/m)\le0\). Its Poisson integral at \(z_0\) bounds \(\log(|P(z_0)|/m)\) from above. This follows by factoring the polynomial: for a root \(\alpha\) in the closed disk, \(\log|z-\alpha|\le\log|1-\overline\alpha z|\) in the disk with equality on the circle away from the root, and roots outside the disk give harmonic terms directly. The Poisson kernel is bounded below by \((1-r)/(1+r)\). Keep only \(I\) in the nonpositive boundary integral, then bound its average log by the log of its root mean square. Rearranging gives (1). This argument permits position-dependent or orbit-dependent frequency sets.

## Transfer to a genuine coarse grid with arbitrary orientation

Let \(d\mid e\), \(q=e/d\). If desired, retain part \(v_0\) of the physical endpoint profile, with \(0\le v_0\le v\), and put \(R=\|v-v_0\|\). Sum the retained depths over fibers modulo \(q\). Label the resulting class masses \(a_0,\ldots,a_{q-1}\) in the order \(c_0+g\ell\pmod q\), where \(\gcd(g,q)=1\). The parameter \(\ell\) is a **one-sided** distance in this order. The root set of the polynomial is tested at the genuine positive frequencies of quotient \(q\), permuted by multiplication by \(g\); the translate \(c_0\) contributes only a unit phase. If \(\rho\) is the positive sign density on this quotient, the fine-grid Parseval normalization gives
\[
 \sqrt d\big(\|P_+^{\rm grid}v\|+R\big)\ge B.                             \tag{2}
\]
All omitted amplitudes are charged in \(R\). One can instead take \(v_0=v\) and use the second moment in (1) directly, even when a dispersed tail has substantial first mass. [Genuine quotient restriction and normalization](round-296-warm-bank-few-class-positive-leakage.md#apply-the-bound-to-a-genuine-coarser-grid)

In particular take the true late endpoint, bounded \(d\), and \(\rho\) bounded below. The latter holds on every even genuine quotient \(q\ge4\) by pairing \(x,-x\) in its subgroup. At this endpoint \(m\le\|v\|_1=O(N)\). If \(R=o(N)\) and one of the first bounded number of atoms in the chosen order satisfies \(a_j\ge cN\) for fixed \(c>0\), (1)–(2) require \(H_2/q\gg N\). In fact for some \(\lambda>0\) independent of the prime, the folded depth on \(\ell\ge\lambda q\) has norm \(\gg N\): the part \(\ell<\lambda q\) in \(H_2/q\) has norm at most \(\lambda m\), and \(\ell/q\le1\) elsewhere. The analogous early conclusion applies at a common early reference with bounded physical mean under the existing endpoint transfer. This excludes confinement close to the chosen starting edge, even if arbitrarily many classes are occupied there.

More generally, choose the starting edge so a largest retained fine-grid atom is in one of the first bounded number of folded classes. Then \(\|v_0\|^2\le m a_j\). Taking \(\sigma=1\) and fixed \(r\in(0,1)\) in (1), set
\[
 \eta_e=m^{-1}\left[\sqrt{d/\rho}\big(\|P_+^{\rm grid}v\|+R\big)+E_1\right],
 \qquad \kappa=\frac{1-r}{1+r} .
\]
It follows that \(\|v\|^2\ll R^2+m^2\eta_e^{\kappa\rho}\), with a constant depending on \(r\) and the allowed edge offset. The result can be summed over orders before pairing against the original signed probe. Thus a sum of the right sides of size \(o(N^2)\) pays the corresponding endpoint terms, keeping their original signs. This criterion leaves the other orders and their joint comparison with the complete price in the first gate.

## Two-sided tightness alone permits exact spectral cancellation

For a cyclic control let \(L=\lfloor q/4\rfloor\) and put
\[
 a_\ell=\frac1{qL}\left|\sum_{b=0}^{L-1}e^{2\pi i b\ell/q}\right|^2 .
\]
Then \(a\ge0\), \(\sum a_\ell=1\), and \(a_0=L/q\). Expanding the square gives the exact transform \([1-|k|_q/L]_+\), where \(|k|_q\) is the least absolute representative. The sampled norm is zero on the entire complement of the frequency band, of density at least one half. There is a uniform two-sided spatial tail bound \(\|\mathbf1_{|\ell|_q>A}a\|=O(A^{-3/2})\), since \(a_\ell\le q/(4L|\ell|_q^2)\) for \(\ell\ne0\). However \(a_{q-1}\to2/\pi^2\), which gives a fixed contribution to the one-sided moment \(H_2/q\) starting at zero. Even taking \(q\) prime, so distinct fixed core positions have differences of growing additive order, the two-sided tail bound by itself leaves exact cancellation possible for a general positive-density sample set. The sample set of this cyclic control is prescribed independently of prime Paley signs.

## Finite replay

On the genuine symbol at \(p=65537\), the order-512 test has 259 positive frequencies. A prescribed profile with mass \(0.52\) at the edge and the remaining \(0.48\) spread uniformly over the other classes has sampled norm about \(0.369176\). The first-moment certificate gives zero, and the second-moment certificate gives \(0.168034\). A separate interior-atom input checks the translated and permuted frequency readouts and the fine-to-coarse normalization. On the actual \(p=181\) warm endpoints of the illustrative order-18 fixture, the strongest bound among the tested order-9 generator orientations is zero at both clocks. The replay also checks the exact zero band of the cyclic control. [Replay script](round-296-warm-bank-one-sided-depth-leakage-check.py)
