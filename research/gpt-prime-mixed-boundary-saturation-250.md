# Round 250 · Localizing the mixed boundary deficit through the actual mean column

Agent research assessment for the checked prime mixed boundary saturation call. The shared candidate is **cand:signed-mixed-boundary-saturation**.

At the actual zero-floor hard endpoint, the centered sign-weighted mean alone detects the full critical endpoint energy. Its response is comparable to the marked response over the entire a priori range \(E=O(T)\). The signed mixed deficit is consequently equivalent to a signed Paley pairing on a two-sided spectral window of the true frozen mask. The prime-uniform bound on that pairing remains open.

## Setting

Use the eligible primes, physical branch, marked coordinate, and normalization of R248–R249. Write
\[
n=(p-1)/2,\quad T=\lceil n^{1/3}\rceil,\quad r=(4T+1)^{-1},
\quad \rho=1-r,\quad \delta=\rho/(1+r),\quad \gamma=1-\delta.
\]
Here \(w=\delta Ku\), \(u_i=|w_i|\) on the bulk and \(u_0^2=w_0^2+4\). Put \(E=\|w\|^2\), \(j=\mathbf 1/\sqrt n\), \(P=I-jj^\top\), \(g=\langle j,u\rangle/2\), \(q=Pe_0\), and \(v=PDj\). The diagonal entries of \(D\) are the actual bulk signs of \(w\) and \(D_0=w_0/u_0\). Either fixed choice of sign at exact bulk zeros preserves the identities below. In particular \(\|v\|_\infty\le 2/\sqrt n\). Set
\[
F=PDP,\quad \varepsilon=1-D_0^2,\quad V=[\sqrt\varepsilon q,v],
\quad L=K-F,\quad A=K-\delta F,\quad c=1-\delta^2.
\]
All operator identities are on the centered space. Use \(K^2=I\), \(I-F^2=VV^\top\), \(g^2=1-rE/\rho^2\) and the R248 bounds \(g\gtrsim1\), \(E=O(r^{-1})\). Since \(\|F\|\le1\), the spectrum of \(|A|\) starts at or above \(\gamma\).

## The mean response detects the endpoint energy

Write
\[
X=V^\top A^{-2}V=\begin{pmatrix}x&z\\z&y\end{pmatrix}.
\]
R248 gives \(w=2\delta A^{-1}Ve_1\) and
\[
A^{-1}v=\frac{Kw-cA^{-1}w}{2\delta^2 g}.
\]
Thus \(x=E/(4\delta^2)\), \(cx=1-g^2\). For \(t=A^{-1}w\), use
\[
AK+KA=A^2+cI+\delta^2VV^\top
\]
to compute
\[
\begin{aligned}
\|Kw-ct\|^2
&=E+c^2\|t\|^2-c\langle t,(AK+KA)t\rangle\\
&=\delta^2(E-c\|V^\top t\|^2).
\end{aligned}
\]
Now \(V^\top t=2\delta X e_1\). It follows that
\[
\boxed{\quad y=x-\frac{c z^2}{g^2},\qquad g^2x\le y\le x.\quad}
\]
The lower bound follows from \(z^2\le xy\) and \(g^2+cx=1\). This also implies
\[
\det(I-cX)=g^4,\qquad \lambda_{\min}(I-cX)\ge g^4/2.
\]
Indeed the top-left entry of \(I-cX\) is \(g^2>0\), the determinant is positive and its trace is at most 2.

At \(\eta_0^2=\gamma^2/\delta\), let \(\mathcal J=V^\top(L^2+\eta_0^2)^{-1}V\). The R249 relation can now be inverted as
\[
\mathcal J=\delta X(I-\delta\gamma X)^{-1}.
\]
The preceding stability bound and \(0<\delta\gamma<c\) give \(\mathcal J\asymp X\) in quadratic form order and \(\mathcal J_{22}\asymp E\). The ordering of the diagonal entries also survives exactly:
\[
\mathcal J_{11}-\mathcal J_{22}
=\frac{\delta(x-y)}{\det(I-\delta\gamma X)}\ge0.
\]

For completeness, write \(C=C_{\eta_0}\) for the signed R249 boundary block. With \(a_1=\sqrt\varepsilon q\) and \(R=(L^2+\eta_0^2)^{-1}\), the stationary equations give
\[
Lw=2a_1-\gamma Pu,\qquad L(Pu)=\frac{\gamma}{\delta}w+2g v,\qquad
2g LRv=Pu-\frac{2\gamma}{\delta}Ra_1.
\]
The last identity follows by applying \(LR\) to the second identity and substituting the first. Since \(\langle a_1,Pu\rangle=2-2g\sqrt\varepsilon/\sqrt n\), the signed marked and mean mixed entry satisfies
\[
C_{12}=\frac{1-(\gamma/\delta)\mathcal J_{11}}{g}.
\]
Here \(\mathcal J_{11}=\delta x+O(rE^2)\) by the inverse formula and its uniform stability. Also \(\gamma x-(1-g)=cx(g-\delta)/[(1+\delta)(1+g)]\) and \(g-\delta=O(r(1+E))\). These give \(1-C_{12}=O(r^2 E(1+E))\). For the reverse inequality, the R249 identity yields
\[
4(1-C_{12})\ \ge\ \operatorname{tr}(I-C^2)
=\eta_0^2\operatorname{tr}(\mathcal J+\mathcal J^2)
\ \gtrsim\ r^2E(1+E).
\]
This uses \(C\) symmetric and contractive. Thus \(1-C_{12}=o(r)\) is equivalent to \(E=o(\sqrt T)\) on eligible primes.

## A signed arithmetic test on a two-sided window

Let \(\mu_v\) denote the spectral measure of \(A\) against the actual \(v\), with \(M_v(s)=\mu_v([-s,s])\). If \(\gamma\le s\le1\) and \(f\) is a centered unit vector in \(|A|\le s\), the anticommutator gives
\[
\delta^2\|V^\top f\|^2
=2\langle Af,Kf\rangle-\|Af\|^2-c
\le(s-\gamma)(2-\gamma-s).
\]
Here \(2b-b^2\) is increasing for \(b=\|Af\|\le s\le1\). Taking the operator norm on the restricted subspace gives \(M_v(s)\lesssim s-\gamma\) in this interval and \(M_v(s)\lesssim s\) at all scales. Fix \(0<\theta<1/2\), \(\beta>0\), and put
\[
a=r^{1/2-\theta},\qquad h=r^{3/2+\beta},\qquad
\Pi=\mathbf 1_{\{\gamma+h<|A|\le a\}},\qquad
b=\Pi(A^2+\gamma^2)^{-1}v .
\]
Dyadic summation above \(a\) and the improved mass estimate at \(\gamma+h\) give
\[
0\le\langle v,(A^2+\gamma^2)^{-1}v\rangle-\langle v,b\rangle
\lesssim a^{-1}+h/\gamma^2.
\]
Both errors are \(o(r^{-1/2})\).

Set \(\bar d=\langle j,Dj\rangle\). The defect identity \(Fv=-\bar d\,v-\varepsilon q/\sqrt n\) follows by expanding \(PDP\,PDj\) and using \(D^2=I-\varepsilon e_0e_0^\top\). Since \(Kv=Av+\delta Fv\) and \(b\) is centered, the exact signed equality is
\[
\begin{aligned}
\delta\langle KDj,D b\rangle
&=\langle v,b\rangle
-\int_{\gamma+h<|\lambda|\le a}
 \frac{\lambda^2-\delta\bar d\,\lambda}{\lambda^2+\gamma^2}\,d\mu_v(\lambda)
+\frac{\delta\varepsilon}{\sqrt n}\langle q,Ab\rangle .
\end{aligned}
\]
The integral is \(O(a+\log(2+a/\gamma))\), by the mass bound and a dyadic sum of \(1/|\lambda|\). Also \(\|Ab\|^2\le\langle v,b\rangle\le y=O(r^{-1})\), so the last term is \(O(n^{-1/2}r^{-1/2})=O(r)\). In particular
\[
\boxed{\quad
\delta\langle KDj,D b\rangle
=\langle v,(A^2+\gamma^2)^{-1}v\rangle
+O\bigl(a^{-1}+h/\gamma^2+\log(2+a/\gamma)\bigr).
\quad}
\]
The positive term is between \(y/2\) and \(y\) by the true gap \(|A|\ge\gamma\). Therefore the candidate is equivalent to the prime-uniform estimate
\[
|\langle KDj,D\,\mathbf 1_{\{\gamma+h<|A|\le a\}}(A^2+\gamma^2)^{-1}PDj\rangle|
=o(r^{-1/2}).
\]
The inputs here are the actual bulk signs in \(Dj\) and the actual spectrally filtered sign-weighted mean in \(D b\). This displays the weight that a signed Paley estimate would have to handle. As a separate sufficient condition, a bound \(M_v(s)\ll s^{3/2+\xi}\) throughout \([\gamma+h,a]\) for a fixed \(\xi>0\) gives \(o(r^{-1/2})\) by dyadic summation, together with the two discarded-window errors. Neither prime-uniform estimate has been established here.

## Why flatness alone leaves critical-size mass

There is a relaxation using the actual sign sets of each eligible prime. The centered \(w\) has \(\|w\|_1=2g\sqrt n+O(1)\), since \(u_0-|w_0|\le2\). Thus both bulk sign sets carry \(\ell^1\) mass \(\gtrsim\sqrt n\) for sufficiently large \(n\), even after deleting the \(O(1)\) root value. Cauchy–Schwarz gives each set size \(\gtrsim n/E\). These sizes exceed \(m=\lfloor c_*\sqrt n\rfloor\) for any fixed \(c_*>0\) at large \(n\). Choose \(m\) positions \(H_+\) and \(m\) positions \(H_-\) in the respective sets, put \(S=H_+\cup H_-\), and define
\[
f=\frac{\mathbf 1_{H_+}-\mathbf 1_{H_-}}{\sqrt{2m}},
\qquad |\langle v,f\rangle|^2=\frac{2m}{n}\asymp r^{3/2}.
\]
This gives the critical mass in the relaxation that retains the true flat vector and permits an arbitrary one-dimensional orthogonal projection. The same vector fails the low-spectrum gate quantitatively. Indeed \((F f)|_S=(1-2m/n)(Df)|_S\), and the Paley entry bound gives \(\|K_{SS}\|\le 2m\sqrt p/n\). Taking \(c_*\) sufficiently small,
\[
\|Af\|\ge \|(Af)|_S\|\ge\delta(1-2m/n)-2m\sqrt p/n\gtrsim1.
\]
Any estimate using flatness to discard a mass of order \(r^{3/2}\) must therefore use more than the scalar overlap available from an arbitrary projection. The actual spectral constraint is essential.

## Remaining proof obligation

The signed localized Paley pairing remains to be bounded uniformly over eligible primes. Unweighted Jacobi column moments do not estimate the displayed post-selected response. This call supplies identities, errors and a relaxation obstruction. There is no finite computation in the argument. The original credited first-tail claim has its original floor, normalization and thresholds. The endpoint bound would suffice through the previously recorded transfer, and no converse for the original tail is claimed. The ordered nonzero-frequency Jacobi phase remains pending.
