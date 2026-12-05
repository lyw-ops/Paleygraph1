# R305 · Marked left singular source at the R303 prime horizon

The three supplied SHA-256 digests match the coordinator record and the R303 and R304 acceptances. The finite experiment below uses the ordinary cold side at genuine primes and both marked signs. The opposite physical side follows by simultaneous reflection. All norms and orthogonal projections use counting measure.

## The estimate that would pay the selected inverse

Take \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ L=\tfrac12\log(T+2),\ h=\lceil T^{3/4}L\rceil\), with \(p=1\bmod4\) prime and \(h\ge2\). Write \(\rho=1-1/h,\ \kappa=(h+1)/(h-1)\). Let \(D\) have the signs of the true infinite Abel state average off the unit soft mark, with an admissible choice at ties, and \(D_0=s\). For the R303 affine VI solution let \(I=\{0\}\cup\operatorname{supp} v\). The projection \(Q_I\) subtracts the mean on \(I\) from the restricted row and extends by zero. On its range let \(A=\kappa\mathrm{Id}-Q_IKD\), \(f=Q_IKe_0\). The VI on its selected face gives \(Av=f\). Off-face complementarity is essential to identifying that face.

With \(a=\kappa-1,\ b=\kappa+1\), all singular values lie in \([a,b]\), by contraction of \(Q_IKD\). If \(A r_j=\sigma_j\ell_j\) is an orthonormal singular system, then
\[
 v=\sum_j \sigma_j^{-1}r_j\langle\ell_j,f\rangle,\qquad
 W(u)=\sum_{\sigma_j\le u}|\langle\ell_j,f\rangle|^2,\qquad
 \|v\|^2=\int_{[a,b]}u^{-2}\,dW(u)
 =b^{-2}W(b)+2\int_a^b W(u)u^{-3}\,du .
\]
Here \(W(a^-)=0\). This formula includes any atom at either endpoint. With the strict cumulative convention \(W_{<}(u)=\sum_{\sigma_j<u}w_j\), where \(w_j=|\langle\ell_j,f\rangle|^2\), the ordinary integral is unchanged, but the boundary term still uses the full mass \(W_{<}(b)+\sum_{\sigma_j=b}w_j\). An atom at \(a\) contributes its full weight divided by \(a^2\). In particular the spectral projector acts on \(AA^*\) at squared threshold \(u^2\). A right-singular projection of the source computes the adjoint-inverse energy. The centered adjoint is \(A^*=\kappa\mathrm{Id}-Q_IDK\) on this space.

If \(W(u)\le C_p u^2\) on the closed interval, then \(\|v\|^2\le C_p(1+2\log h)\) since \(b/a=h\). Equivalently, each band starting at \(d=2^j a\) and ending at \(\min(2d,b)\) costs at most \(4C_p\). Use left-closed, right-open bands and close the final right endpoint. The bound also holds for right-closed bands if the first includes \(a\). Since \(\log h\sim(3/2)L\), even \(C_p=o(L)\) suffices, and a uniform constant pays \(O(L)=o(L^2)\). R303's nondegenerate scalar mark normalization then gives the same target for the inclusive prefix maximum \(M_h\). This is a sufficient arithmetic hypothesis.

## Which arithmetic is visible at the lower endpoint?

Let \(P_a\) be the left spectral projection at singular value \(a\). For \(z\in H_I\), the inequalities
\[
 \|A^*z\|\ge\kappa\|z\|-\|Q_IDKz\|\ge a\|z\|
\]
are equalities together exactly when \(DKz=z\). Indeed equality forces \(Q_IDKz=z\), and \(DK\) is isometric on \(H_I\), so the discarded orthogonal component vanishes. Conversely this identity gives equality. Since \(K^2z=z\), it also gives \(KDz=z\). Splitting \(z\) into \((z\pm Dz)/2\) shows
\[
 \operatorname{ran} P_a=\bigoplus_{t=\pm1}
 \{w:\operatorname{supp} w\subset I\cap\{D=t\},\ Kw=tw\}.
\]
Each summand is already centered because \(K\mathbf1=0\). For any endpoint vector \(\langle f,z\rangle=(Kz)_0=s z_0\). Thus \(W(a)=\|P_a e_0\|^2\) (projecting from the ambient space). It is the squared norm of root evaluation on the selected, marked-sign-supported Fourier eigenspace. In particular, a large kernel on the opposite sign block can have exactly zero source mass. In Fourier coordinates the endpoint test is the root diagonal of the nullspace projection of the Fourier restriction from the selected marked-sign sites to frequencies with symbol different from \(s\), including frequency zero. The proposed uniform bound already asks for this diagonal to be \(O((h-1)^{-2})\). It also needs all nearby positive distances from the endpoint.

More generally, for any \(z\) in the left spectral subspace for \([a,u]\), the source functional is the signed Jacobi pairing \(\langle f,z\rangle=\langle Ke_0,z\rangle=(Kz)_0\). Its squared operator norm there is exactly \(W(u)\). The arithmetic question is whether root evaluation after \(K\) is \(O(u)\) on unit vectors in these actual selected subspaces. The total mass bound \(\|f\|^2\le1-1/n\) pays every \(u\) bounded below. It leaves the scales tending to zero with the prime.

## Relation to the frozen calculations

The frozen R302 low-spectrum section uses a compression \(B=2E^*P_{-t}E\) to one bulk sign block and the physical occupation row \(g=E^*F\). Its Abel version uses \(H=B/2\) with shift \(1/(h^2-1)\), including constant and switching terms. In the rectangular \(p=149,h=4\) witness, a unit exact kernel vector has \(|\langle g,z\rangle|>.0209988\), and the old marked column is orthogonal to it. The rectangular witness does not certify an Abel occupation overlap. The common Fourier eigenspaces explain why kernel dimensions occur in both calculations. Passing to the R303 selected sites, including the root, changes the endpoint evaluation functional. At intermediate singular values both bulk signs and the centering projection enter.

R267, equations (3)–(6), uses a delayed terminal mask and a Schur pivot. Its positive operator is \(F=\mathcal Q_+P_N\mathcal Q_+\), with a regularized centered marked vector in the plus space. The real-part form weights the spectrum by \(\lambda/(\lambda^2+t^2)\), including zero weight at zero. Its variational root-evaluation formula and the endpoint calculation above share a restriction-of-Fourier-modes idea. Its shift, mask, tested space and weights differ, and its prime payment still requires additional hypotheses. Neither frozen calculation supplies a bound for \(W(u)\). R304's accepted first-step displacement multiplier estimate controls a different weighted sum.

## Verifying the finite inputs

The checker calls the prime-field, interval Fourier, mask and projection routines of the frozen R303 replay. The ordinary multiplier has symbol \(\chi_p(1-g^{2j})\) for a primitive root \(g\). Starting from zero, it iterates \(x_{t+1}=(x_t+K\Phi(x_t))/2\), where the bulk activation is absolute value and the marked activation is \(\sqrt{4+x_t(0)^2}\). At 160 bits it accumulates the unrenormalized first \(N=40h\) terms of \((1-\rho)\sum_{t\ge0}\rho^t x_t\). Each midpoint reset adds at most \(\sqrt n\) times the maximum coordinate radius to the counting-norm error, propagated by nonexpansiveness. From \(\|x_t\|^2\le2t\), the omitted tail has norm at most \(\rho^N\sqrt{2(N+h-1)}\). The reported minimum bulk margin subtracts both errors.

Starting from a floating-point face proposal, the checker repairs the trial to exact zero sum on a dyadic grid at the free mark. For \(y=K(Dv+e_0)/\kappa\) the projected mark is \(y_0-\tau\), and the projected bulk site is \(D_i[D_i(y_i-\tau)]_+\). For the trial face, \(\tau\) is the average of \(y\) on that face. Strict interval tests establish that its active and inactive assignments give this projection. If the fixed-point residual is bounded by \(\epsilon\), contraction gives distance \(d\le\epsilon/(1-1/\kappa)\) to the unique solution. The threshold is monotone in each coordinate and translation equivariant, hence 1-Lipschitz in the sup norm. Every pre-clipping signed slack changes by at most \(2d/\kappa\). Strict signs after this allowance identify the exact support. Inactive sites have positive \(-D_i(y_i-\tau)\); multiplying by \(\kappa\) gives the VI gradient slack relative to the free mark.

Inversion \(i\mapsto-i\) commutes with \(K\) by evenness of its symbol. The zero start, activation, exact bulk signs without ties and cone projection preserve that symmetry. Uniqueness makes the affine solution even, the support inversion invariant, and both \(A\) and \(A^*\) preserve parity. All odd left singular modes have zero weight. On the even restriction each orbit indicator is divided by the square root of its multiplicity (one at either fixed point, two elsewhere). A Householder reflection takes the within-support constant to one coordinate, which is deleted on both sides. The SVD then uses a counting-orthonormal basis. Under physical-side reflection \(K,D,f,v\mapsto-K,-D,-f,-v\) with the marked sign exchanged, so all reported masses and energies apply to the reflected row.

## Finite results

The following mask margins are lower bounds. The error column bounds the sum of weighted propagation error and omitted tail in counting norm. Positive bulk counts exclude the free mark.

| \(p\) | \(n\) | \(T\) | \(h\) | Positive bulk | Error below | Minimum absolute bulk entry above | Selected sites, either mark | Inactive |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 149 | 74 | 5 | 4 | 36 | \(1.85\,10^{-19}\) | .0360268 | 74 | 0 |
| 1009 | 504 | 8 | 6 | 269 | \(2.20\,10^{-18}\) | .00117144 | 494 | 10 |
| 10193 | 5096 | 18 | 14 | 2544 | \(3.21\,10^{-17}\) | .0000569610 | 5028 | 68 |

Both marked signs selected exactly the same sites at each prime. The active column bounds \(\min_{i\in I\setminus\{0\}} D_i v_i\) below for the exact solution. The inactive column bounds \(\min_{i\notin I}-D_i(y_i-\tau)\) below after the threshold perturbation allowance. All six trial sums were exactly zero. Values in the final column are rounded from Arb enclosures of absolute radius below \(6\,10^{-15}\) before display rounding.

| \(p\) | \(s\) | Residual below | Distance below | Active above | Inactive above | Direct \(\|v\|^2\) |
|---:|:---:|---:|---:|---:|---:|---:|
| 149 | + | \(4.06\,10^{-19}\) | \(1.02\,10^{-18}\) | .0177372 | empty | .328480519 |
| 149 | − | \(4.78\,10^{-19}\) | \(1.20\,10^{-18}\) | .0181733 | empty | .344830487 |
| 1009 | + | \(5.06\,10^{-18}\) | \(1.77\,10^{-17}\) | .00047544 | .00033904 | .534310621 |
| 1009 | − | \(7.65\,10^{-18}\) | \(2.68\,10^{-17}\) | .00048397 | .00034512 | .553647080 |
| 10193 | + | \(1.97\,10^{-16}\) | \(1.48\,10^{-15}\) | .000016802 | .000006814 | .933604710 |
| 10193 | − | \(1.88\,10^{-16}\) | \(1.41\,10^{-15}\) | .000016690 | .000006769 | .921178563 |

At 10193 the two energies, after multiplying by \(4/((1+2s v_0)\sqrt T)\), both reproduce R303's .87433360 to the displayed precision of that control (within \(10^{-8}\)). The 68 inactive sites also match. A rigorous finite consequence independent of spectral rounding is \(W(u)/u^2\le\|v\|^2<.934\) at every threshold on all six rows, by the positive inverse-weighted sum.

The remaining numbers are binary64 diagnostics. The maximum occurs at a singular value since \(W\) is constant between jumps. All singular values in the even space were included. Coincident singular values contribute their combined mass. The midpoints of the direct energy enclosures and the left sums agreed to within \(2\,10^{-15}\) in all six rows. The maximum centered compressed equation residual was below \(6.4\,10^{-16}\), and the largest counting-norm discrepancy between the SVD-reconstructed vector and the direct trial was below \(1.5\,10^{-14}\).

| \(p\) | \(s\) | Even dimension | Peak \(W(u)/u^2\) | \(u\) at peak | \(u/a\) | \(W(u)\) at peak | Left sum | Right-source sum |
|---:|:---:|---:|---:|---:|---:|---:|---:|---:|
| 149 | + | 37 | .167341 | 1.434746 | 2.152 | .344470 | .328481 | .406815 |
| 149 | − | 37 | .175787 | 1.234542 | 1.852 | .267916 | .344830 | .428297 |
| 1009 | + | 247 | .264767 | 1.056310 | 2.641 | .295424 | .534311 | .731379 |
| 1009 | − | 247 | .278661 | 1.053728 | 2.634 | .309409 | .553647 | .755352 |
| 10193 | + | 2514 | .383131 | .735980 | 4.784 | .207529 | .933605 | 1.441793 |
| 10193 | − | 2514 | .367684 | .785078 | 5.103 | .226621 | .921179 | 1.413348 |

For the dyadic breakdown, the two entries in each cell give source mass and inverse-weighted energy, in that order. Bands run from the bottom upwards in units of \(a=2/(h-1)\). The last band includes \(b=ha\).

| \(p\) | \(s\) | \([a,2a)\) | \(2a\) to \(\min(4a,b)\) | \(4a\) to \(\min(8a,b)\) | \(8a\) to \(b\) |
|---:|:---:|---:|---:|---:|---:|
| 149 | + | .035136 / .039321 | .951350 / .289160 | — | — |
| 149 | − | .267916 / .187559 | .718570 / .157272 | — | — |
| 1009 | + | .027824 / .069602 | .316013 / .303390 | .648381 / .161318 | — |
| 1009 | − | .029772 / .073248 | .320408 / .323689 | .642038 / .156710 | — |
| 10193 | + | .002416 / .047001 | .059480 / .211145 | .246377 / .448765 | .687254 / .226694 |
| 10193 | − | .002743 / .053596 | .053991 / .197918 | .253148 / .442096 | .685644 / .227569 |

At 1009 the bottom even cluster numerically coincides with \(a=.4\). Its multiplicities for \(+,-\) are 4 and 3, while its masses are .00123160 and about \(2.5\,10^{-30}\), respectively. These are aggregate weights within \(10^{-10}\) of the smallest singular value. The second number is at numerical zero. At 10193 the first band \([2/13,4/13)\) contains 208 even modes for either mark. The smallest singular values are .154517 and .154521 with individual weights \(2.43\,10^{-6}\) and \(1.08\,10^{-6}\). In contrast the common largest-payment band \([8/13,16/13)\) contains 501 modes. Its weights of .246377 and .253148 pay .448765 and .442096. From 1009 to 10193, the larger peak ratio for each mark comes with **less** cumulative mass at the maximizing threshold and a smaller absolute threshold. The inverse-square factor accounts for this increase. The first-band payments decrease for both marks. The data distinguish concentration of the actual source from simple mode counts.

The reproduction command, run from the isolate, is
```sh
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-305-prime-selected-source-diagnostic-check.py
```

## Verdict

The dyadic criterion is sufficient at the exact R303 logarithmic horizon. The three-prime screen supports a bounded payment on these six selected inverses. Its largest single-band payment is .448765 and its largest cumulative ratio is .383131, both at \(p=10193,s=+\). The masks, strict VI margins and a common finite bound of .934 are interval-certified. The sharper spectral values are numerical.

The first unpaid shrinking band is \([2/(h-1),4/(h-1))\). For an absolute payment it needs \(O(h^{-2})\) total **marked left-source mass** there, including the root diagonal of the exact endpoint projection. At higher dyadic cutoffs \(u\to0\), the proposed estimate needs \(O(u^2)\) cumulative mass, or a sufficiently small total logarithmic loss as above. No uniform estimate for the prime-dependent Fourier restrictions on the actual VI supports follows from these samples. This is the finite stop.

R287 (7) retains both directed crossings, the signed quotient, the complete receiver price once, the exceptional-prime corrections and the qualifying-prime limit first at fixed \(M\). The genuine-prime R303 asymptotic estimate and the ordinary prime Lovász theta limit remain open.
