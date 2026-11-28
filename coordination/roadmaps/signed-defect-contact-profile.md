# Contact spectra at the delayed-window defect scale

This draft continues the [signed defect test](optimal-pair-uncapping-signed-defect.md) for the first delayed-window estimate. It identifies the spectral support and effective size of an actual minimizing defect, evaluates the minus test exactly at prime-square orders, and encloses both signs at two primes and two nearby squares. Mathematical deductions in this draft await independent review.

## The exact contact spectrum

Use \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\) and \(a_d=r_\sigma-d/\sqrt T\). Work at a positive \(a_d<r_\sigma\) and let \(Y_d\in U_{-\sigma}\) minimize the Euclidean defect at \((Y_d)_0=\sqrt n\) and mean \(a_d\). Write \(b_d=(Y_d)_-\), \(B_d=\sum_i(b_d)_i\), and \(F(d)=\|b_d\|^2/\sqrt n\). This is the same defect as in the signed test, in the \(Y=\sqrt n\,v\) coordinates. The minimum is attained by projecting the polyhedron of nonnegative coordinatewise majorants of \(-Y\) onto the majorant coordinates and minimizing its squared norm. The norm is strictly convex in those coordinates, so \(b_d\) is unique.

Let \(P=P_{-\sigma}\), \(\ell=Pe_0\), and \(\kappa=P_{00}>0\). The tangent space of this affine slice has projector \(P-\ell\ell^{\mathsf T}/\kappa\). First variation of the squared defect gives

\[
w_d=b_d+\gamma_d e_0\in U_\sigma,qquad
\gamma_d=-\langle\ell,b_d\rangle/\kappa.
\]

Complementary pairing with \(Y_d\) gives

\[
\gamma_d\sqrt n-\|b_d\|^2=a_d(B_d+\gamma_d).
\]

Here \(\|b_d\|>0\), since pairing a nonnegative feasible \(Y_d\) with a theta optimizer would require \(a_d\ge r_\sigma\). The displayed equation implies \(\gamma_d>0\) for \(0<a_d<r_\sigma<\sqrt n\). With \(M_d=B_d+\gamma_d\), the normalized contact \(u_d=\sqrt n\,w_d/M_d\) lies in \(\mathcal C_\sigma\). Its unmarked support is exactly the negative set of the minimizing row, and

\[
u_{d,0}-a_d=\frac{\|b_d\|^2}{M_d},qquad
\|(u_d)_{\rm bulk}\|^2=\frac{\sqrt n\,(u_{d,0}-a_d)^2}{F(d)}.
\tag{1}
\]

This is the normalized witness behind the Euclidean case of [R24](../../research/pinned-penalty-24.md#exact-scalar-formula-for-the-minimum-defect). The first identity also gives the sharp ratio formula

\[
F(d)=\sqrt n\max_{u\in\mathcal C_\sigma}
\frac{(u_0-a_d)_+^2}{\|u_{\rm bulk}\|^2}.
\tag{2}
\]

The upper bound on the ratio follows by pairing any \(u\) with \(Y_d\) and applying Cauchy–Schwarz. Equality uses the contact spectrum. Both sign subspaces are nontrivial in the field orders under consideration, so a root-only vector is excluded.

## Two offsets determine the effective support scale

Fix \(0<d_1<d_2\), and let \(m_{\rm eff}(b)=\|b\|_1^2/\|b\|^2\). Since \(a_{d_1}\le u_{d_1,0}\le r_\sigma\), (1) bounds the contact energy above. Pairing \(u_{d_1}\) with the minimizing \(Y_{d_2}\) gives the other bound:

\[
\frac{\sqrt n\,(d_2-d_1)^2}{T F(d_2)}
\ \,\le\ \,\|(u_{d_1})_{\rm bulk}\|^2
\ \,\le\ \,\frac{\sqrt n\,d_1^2}{T F(d_1)} .
\]

Since \(m_{\rm eff}(b_{d_1})=(\sqrt n-u_{d_1,0})^2/\|(u_{d_1})_{\rm bulk}\|^2\), this becomes

\[
(1-O(n^{-1/2}))\frac{F(d_1)}{d_1^2}\,\sqrt n\,T
\ \le\ m_{\rm eff}(b_{d_1})\ \le\
\frac{F(d_2)}{(d_2-d_1)^2}\,\sqrt n\,T .
\tag{3}
\]

A bounded-defect subsequence at \(d_2\) on which the defect at \(d_1\) is bounded away from zero has effective support of order \(n^{5/6}\) at \(d_1\). More generally, start with any subsequence where \(F(D)\) stays bounded at some \(D>0\). Since \(F\) is convex and \(F(0)=0\), it is nondecreasing on positive \(d\). Pass to a further subsequence where it has limits at every rational \(d\in(0,D)\). If a limit is positive, choose that offset and apply (3) with \(d_2=D\). If all those limits are zero, any fixed \(d_1<D\) then has \(m_{\rm eff}(b_{d_1})=o(n^{5/6})\) by choosing a larger rational \(d_2<D\) in (3).

The smaller-support branch still has \(m_{\rm eff}(b_d)\ge(\sqrt n-u_{d,0})/r_\sigma\), of order at least \(\sqrt n\). Every coordinate of a feasible spectrum is at most \(r_\sigma\), by translating that coordinate to the root and averaging with reflection to restore evenness. Therefore \(\|(u_d)_{\rm bulk}\|^2\le r_\sigma(\sqrt n-u_{d,0})\), yielding this lower bound.

There is a separate exact prime-field restriction even in the latter branch. The contact has full support size \(|\operatorname{supp}b_d|+1\). Applying the [affine prime support bound](../../research/parallel-low-energy-7.md#a-missing-interval-and-an-affine-rank-bound) gives

\[
|\operatorname{supp}b_d|\ge
\left\lceil\frac{\sqrt{1+4n}-1}{2}\right\rceil-1.
\tag{4}
\]

Also, for a coset \(C\) of \(A\le\widehat Q\), if \(A^\perp\) has a point of sign \(-\sigma\), every nonnegative \(U_\sigma\) vector places at most half its mass on \(C\). At that positional point, the transform of the contribution from \(C\) has absolute value equal to its full mass, while the rest must cancel it. Applied to the contact, this bounds \(b_d(C)\) by \(M_d/2\), or \((1/2+O(n^{-1/2}))B_d\). At primes, \(|A^\perp|(|A^\perp|-1)>n\) guarantees such a forbidden point for either sign, by the clique bound after a nonsquare dilation if needed. This excludes majority defect mass on these cosets. The result concerns the exact minimizing defect and still permits widely spread negative mass. [Hanson–Petridis, Corollary 1.5](https://arxiv.org/pdf/1905.09134)

## The minus defect at prime-square orders

Let \(q=h^2\) for an odd prime \(h\ge5\), and now \(n=(q-1)/2\). The known least-norm minus optimum in mass \(\sqrt n\) units is \(X=j+cP_-e_0\), where \(j=\mathbf1/\sqrt n\), \(c=(h-1)/\sqrt n\), \(r_-=X_0=(h+1)/(2\sqrt n)\), and \(\|X\|^2=2h/(h+1)\). The same source proves the exact subfield optimum and its uniqueness on the plus side. [Square endpoint and least norms](../../research/square-endpoint-uniqueness.md#least-norms)

Put \(E=\|X_{\rm bulk}\|^2\). For any \(u\in\mathcal C_-\) let \(g=r_--u_0\). Because \(u-X\) lies in the mean-zero minus space,

\[
\langle X_{\rm bulk},u_{\rm bulk}\rangle=E-(c-r_-)g.
\]

For a mean \(a=r_- -\delta\) with \(0<\delta<r_-\), we have \(\delta(c-r_-)<E\). Indeed \(c-r_-\ge0\) and \(E-r_-(c-r_-)=1-c/\sqrt n>0\). If \(0\le g<\delta\), Cauchy–Schwarz gives \(\|u_{\rm bulk}\|\ge [E-(c-r_-)g]/\sqrt E\). Then \((\delta-g)/\|u_{\rm bulk}\|\le\delta/\sqrt E\). A trial with \(g\ge\delta\) contributes zero in (2), and \(X\) attains the upper bound. Thus the exact value on this side is

\[
F_{h^2,-}(d)=\frac{\sqrt n\,d^2}{T}
\left[\frac{2h}{h+1}-\frac{h+1}{2(h-1)}\right]^{-1}
\sim\frac23d^2 n^{1/6}
\quad\text{for each fixed }d>0.
\tag{5}
\]

The plus subfield witness gives \(F_{h^2,+}(d)\ge\sqrt n d^2/[T(h-1-r_+^2)]\). The certified square runs below approach this lower bound very closely. Extending that agreement to an asymptotic upper bound on the plus defect at the specified mean requires a separate argument.

## Finite outward comparisons

The verifier encloses the true endpoint using the saved capped lower witnesses on both signs and complementary theta. It projects rounded integer positional coefficients onto the correct sign and sets the mean and mark exactly in the upper trial. It rounds the contact on the other sign separately, adds a constant for nonnegativity, and evaluates its pairing lower bound. The optimization proposes trials. Only the outward verification enters the intervals.

| Order | \(d\) | Plus defect | Minus defect |
| ---: | ---: | ---: | ---: |
| 997 | \(1/2\) | \([0.281118,0.281120]\) | \([0.266346,0.266347]\) |
| \(31^2\) | \(1/2\) | \([0.024343,0.024344]\) | \([0.487586,0.487587]\) |
| 22769 | \(1/2\) | \([0.414535,0.414675]\) | \([0.416620,0.416765]\) |
| \(151^2\) | \(1/2\) | \([0.007840,0.007841]\) | \([0.784063,0.784064]\) |

The saved output includes \(d=1/4\) and the finer intervals. Replaying at 256-bit Arb precision produced the same displayed intervals. The four exact square-minus values from (5) lie inside their respective intervals. These are finite certificates at the actual endpoints. The remaining prime estimate is divergence on both signs for every fixed \(d>0\). Equations (3) and (4) identify specific consequences of any bounded-defect family to test by prime arithmetic.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-signed-defect-profile.py \
  --primes 997 22769 --square-roots 31 151 --steps 2048
```

[Verifier](../../research/paley-signed-defect-profile.py) · [Outward records](../../research/paley-signed-defect-profile.jsonl)
