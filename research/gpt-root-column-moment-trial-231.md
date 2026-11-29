# R231 quartic root-column trial and its bulk defect

The two quartic densities give a nonnegative even trial with the exact canonical mass and both exact marked factor values, and with bounded counting energy. A fixed test on one side of the root Jacobi column detects a bulk violation of order one in normalized first norm, uniformly through sufficiently large eligible primes. Every majorant in the R227 repair inequality therefore pays either a root deficit of order one or a centered repair norm of order at least \(\sqrt T\).

## Exact mass and root match

Use the [R231 mission](../coordination/missions/round-231/root-column-moment-trial.md) with eligible primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(\delta=4T/(4T+2)\), \(\alpha=(1-\delta^2)/4\), \(j=\mathbf1/\sqrt n\), and \(H=I-jj^{\mathsf T}\). The Paley operator \(K\) is real self-adjoint with \(K^2=H\), \(Kj=0\), and \(\max_{ij}|K_{ij}|\le\sqrt p/n\). All norms are counting norms. Write \(u=u_*\), \(w=\delta Ku\), \(g=g_*\), \(E=\|Hu\|_2^2\) for the actual damped zero-floor solution. Then \(u=|w|\) off root, \(u_0^2=w_0^2+4\), \(\langle j,u\rangle=2g\), \(u_0>0\), and \(1-g^2=\alpha E\) with \(0<g<1\). [R229 canonical identities](gpt-canonical-factor-autocorrelation-229.md#canonical-mass-budget)

Let \(a_p=\sqrt{p/n}\), \(x_i=\sqrt n K_{0i}\), and \(\gamma_i=x_i/a_p\) for all \(i\). The canonical equation gives \(Kw=\delta Hu\), and \(\|w\|_1\le 2g\sqrt n\). At the root this implies
\[
\frac{u_0}{2g}\le \frac{a_p}{\delta}+\frac1{\sqrt n},\qquad
g\ge \frac1{a_p/\delta+1/\sqrt n},\qquad
\left|\frac{w_0}{2g}\right|^2
=\left(\frac{u_0}{2g}\right)^2-\frac1{g^2}\le 1+O(T^{-1}).
\]
Here the mass bound uses \(u_0\ge2\), and \(a_p^2=2+1/n\). In particular \(u_0=O(1)\). Use the bulk average \(A(F)=n^{-1}\sum_{i\ne0}F_i\) and set
\[
 M=2g-u_0/\sqrt n,\qquad m=\frac{(Ku)_0-K_{00}u_0}{M}.
\]
Then \(M\) is bounded below for large primes, and \(|m|\le1+O(T^{-1})\) by the marked bound, \(w=\delta Ku\), and the entry bound.

Set \(d_\pm(t)=(1\pm t)^4\), \(Z_\pm=A(d_\pm(\gamma))\), and \(q_\pm=A(xd_\pm(\gamma))/Z_\pm\). The degree-five one-column moments of [R226](gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns) give
\[
 Z_\pm=\frac{35}{8}+O(p^{-1/2}),\qquad
 q_\pm=\pm \frac45 a_p+O(p^{-1/2}).
\]
Indeed, for \(C=\cos\Theta\) with \(\Theta\) uniform, \(\mathbb E d_\pm(C)=1+6/2+3/8\) and \(\mathbb E[C d_\pm(C)]=\pm(4/2+4(3/8))\). Removing the root changes each bounded average by \(O(n^{-1})\). Since \(4\sqrt2/5>1\), for all sufficiently large eligible primes
\[
 t_p=\frac{m-q_-}{q_+-q_-}
\]
lies in an absolute closed subinterval of \((0,1)\). With \(c_+=Mt_p/Z_+\), \(c_-=M(1-t_p)/Z_-\), define the polynomial \(F(t)=c_+d_+(t)+c_-d_-(t)\). Put \(v_0=u_0\) and \(v_i=F(\gamma_i)/\sqrt n\) off root. Both coefficients are positive, bounded and bounded away from zero. The two nonnegative quartics have no common zero on \([-1,1]\), so \(v_i\gg n^{-1/2}\) off root. The symmetry of the column makes \(v\) even, and \(\|Hv\|_2^2\le\|v\|_2^2=O(1)\). The moment match is exact:
\[
 A(F(\gamma))=M,\qquad A(xF(\gamma))=Mm,\qquad
 \langle j,v\rangle=2g,\qquad
 (Kv)_0=K_{00}u_0+Mm=(Ku)_0 .
\]
Thus the trial factors \(X'=(v+\delta Kv)/2\), \(Y'=(v-\delta Kv)/2\) have equal mass \(g\), exact canonical marked entries \(X'_0=(u_0+w_0)/2\), \(Y'_0=(u_0-w_0)/2\), and \(X'_0Y'_0=1\).

## A scalar necessary condition

Put \(V_i=\sqrt n\,v_i\) and \(W_i=\delta\sqrt n(Kv)_i\). Self-adjointness and \(K^2=H\) give
\[
 A(xW)=\delta(u_0-2g/\sqrt n)-\frac{x_0 w_0}{\sqrt n}
      =\delta u_0+O(n^{-1/2}).
\]
Bulk positivity would require \(V\ge |W|\) off root and therefore \(A(xW)\le A(|x|V)\). Fixed-degree approximation gives the arcsine law for \(\gamma\), so
\[
 A(|x|V)=2g\sqrt2\,\frac{1328}{525\pi}+o(1).
\]
The even numerator uses \(\mathbb E |C|=2/\pi\), \(\mathbb E |C|^3=4/(3\pi)\), and \(\mathbb E |C|^5=16/(15\pi)\); the odd part has zero limiting contribution. The estimate is uniform in the bounded coefficients of the two quartics. Consequently \(u_0/(2g)\le 1328\sqrt2/(525\pi)+o(1)\) would be necessary for bulk positivity. The signed test below gives a violation even in the range where this scalar inequality can hold.

## Signed test on a fixed band

The [archived Chebyshev compression estimate](smoothing.md#compression-to-functions-of-the-first-fourier-field) gives, for fixed nonnegative degrees \(k,\ell\),
\[
 \frac{1}{n}\langle T_k(\gamma),K T_\ell(\gamma)\rangle
       =O_{k,\ell}(p^{-1/2}),
 \tag{1}
\]
where \(T_k\) are Chebyshev polynomials of the first kind. The degree-zero cases follow from \(K\mathbf1=0\). Here is the arithmetic argument for the other cases and its prime-uniform scope. Write \(s(a)=\chi(1-a)\) on \(Q=\mathbb F_p^{\times 2}\). Let \(g_\ell\) be the inverse multiplicative transform of \(T_\ell(\gamma)\) with the \(1/n\) factor. The two lifted Jacobi sums on each nontrivial character are reciprocal unit phases after division by \(\sqrt p\), so \(T_\ell(\gamma_i)\) is the mean of their \(\ell\)th powers. At the trivial character the associated bounded error changes each \(g_\ell(a)\) by \(O_\ell(p^{-1})\). On \(Q\setminus\{1\}\) this gives \(g_\ell(a)=-p^{-\ell}H_\ell(a)+O_\ell(p^{-1})\), where \(H_\ell\) is the trace of the balanced hypergeometric sheaf with \(\ell\) trivial upstairs characters and \(\ell\) quadratic downstairs characters. The normalization follows by expanding the two Gauss sums and enforcing multiplicative character orthogonality, as in the [archived trace calculation](parallel-graph-shapes-23.md#a-fixed-number-of-path-columns-gives-no-leading-gain).

By Parseval the left side of (1) is \(\sum_{a\in Q}s(a)\overline{g_k(a)}g_\ell(a)\); the coefficients on \(Q\) are real by inversion symmetry. Since \(s(1)=0\), only the smooth locus contributes. The weight \(2\ell-1\) bounds \(p^{-\ell}H_\ell(a)\) by \(\ell/\sqrt p\) there. Replacing both inverse transforms accordingly costs \(O_{k,\ell}(p^{-1/2})\) in total. On \(\mathbb A^1\setminus\{0,1\}\), expansion of \(1_Q\) leaves two quadratic twists of the tensor product. The normalized factors have weight \(-1\) each. Geometric irreducibility of the disjoint-parameter hypergeometric sheaves and their distinct ranks exclude coinvariants for \(k\ne\ell\). For \(k=\ell\), inertia at \(1\) has semisimplified eigenvalue multiset \(\{1^{k-1},(-1)^k\}\). Each of the twists is quadratic at \(1\) and swaps the two multiplicities. They differ for every \(k\ge1\), so the twisted factor cannot be isomorphic to the dual. The tame Euler characteristic bounds the dimension of \(H_c^1\) by \(k\ell\), with \(H_c^0=H_c^2=0\). The weight bound for the compactly supported trace yields \(O_{k,\ell}(p^{-1/2})\), proving (1) with constants independent of the prime at each fixed pair of degrees. [Katz, hypergeometric sheaves and the local pseudoreflection, §2](https://web.math.princeton.edu/~nmk/g2hyper62finalcorr.pdf#page=3)

For each fixed continuous function \(b\) on \([-1,1]\), it follows that \(A(b(\gamma)K F(\gamma))=o(1)\) uniformly in the trial coefficients. Here \(F(\gamma)\) is extended to the root by its polynomial value. Approximate \(b\) uniformly by a fixed polynomial, use (1) on the two fixed quartics, then let the approximation error decrease. The error in the pairing is bounded by \(\|K\|_{2\to2}\le1\) and \(\|F(\gamma)\|_\infty=O(1)\), while omitting the root costs at most \(O(n^{-1/2})\) by Cauchy–Schwarz. This proof uses fixed polynomial degrees before taking the prime limit.

Choose \(\sigma\in\{-1,1\}\) with \(\sigma(c_+-c_-)\le0\). Set \(b_\sigma(t)=(1-100|\sigma t-1/2|)_+\). On its support the odd part of \(F\) is nonpositive. Also \(c_++c_-=M/(35/8)+O(p^{-1/2})\le16/35+O(p^{-1/2})\). Hence throughout this support,
\[
 V_i\le (16/35)(1+6(0.51)^2+(0.51)^4)+o(1),\qquad
 \sigma\delta u_0 x_i\ge 2\delta a_p(0.49).
\]
The two bounds have limits at most \(1.202\) and at least \(1.385\), respectively, so their gap exceeds \(1/8\) for all sufficiently large primes. The exact bulk response is \(W=\delta[u_0x+KF(\gamma)-F(\gamma_0)Ke_0]\). The last term contributes \(O(n^{-1/2})\) on the band and the middle term has signed weighted average \(o(1)\) by (1). The arcsine law gives \(A(b_\sigma(\gamma))\to\mathbb E b_\sigma(C)\ge 1/(100\pi)\), using the area of the triangular bump and the lower bound \(1/\pi\) for the arcsine density. These estimates are uniform over the two choices of sign. Thus, for large primes,
\[
 A\big((|W|-V)_+\big)\ \ge\
 A\big(b_\sigma(\gamma)(\sigma W-V)\big)
 \ \ge\ \frac18 A(b_\sigma(\gamma))+o(1)\ \ge\ \frac1{1600\pi}.
 \tag{2}
\]
This is a fixed signed test of the actual projected trial against its quartic cap.

## Cost at the R227 scales

Off root, the maximum of \(-X'_i,-Y'_i,0\) equals \((|W_i|-V_i)_+/(2\sqrt n)\). Therefore every nonnegative majorant \(m_{\rm rep}\) as in R227 has \(\mu=\langle j,m_{\rm rep}\rangle\ge c\), where \(c=1/(3200\pi)\). The two negative parts are disjoint because \(v\ge0\), and their summed counting squared norms are at least \(c^2\) by Cauchy–Schwarz and (2).

Normalize the trial and majorant by \(g+\mu\). The exact root match gives \(d_0=(1-1/(g+\mu))_+\), and the R227 priced norm is
\[
 L=\frac{\|Hv+Hm_{\rm rep}/(2\alpha)\|_2}{g+\mu}.
\]
Apply the [R227 bulk-violation inequality](gpt-damped-trial-audit-227.md#positive-activation-trial-and-mass-one-dual), \(E/2\le L\sqrt E+d_0/\alpha\). If \(d_0<c/4\), then \(g+\mu\le 1/(1-c/4)\le1+c/3\), hence \(g\le1-2c/3\). Now \(1-g^2=\alpha E\ge2c/3\) and \(\sqrt E\le1/\sqrt\alpha\), so
\[
 L\sqrt E\ge \frac{c}{12\alpha},\qquad L\ge \frac{c}{12\sqrt\alpha}\asymp\sqrt T .
\]
In all cases either \(d_0\ge c/4\) or this lower bound for \(L\) holds. This excludes the simultaneous R227 repair requirements \(d_0=o(T^{-1/2})\) and \(L=o(T^{1/4})\) for this trial. A bulk-positive replacement \(v+\Delta v\) with the same marked data would have to supply the signed change
\[
 A\big(b_\sigma(\gamma)\sqrt n\,(\Delta v-\sigma\delta K\Delta v)\big)
 \ge \frac1{1600\pi}.
\]
This follows by subtracting its nonpositive signed bulk average from the violating average in (2).

## Relation to the earlier scalar correction obstruction

[R25](scalar-seed-25.md) gives a macroscopic defect for fixed continuous scalar corrections projected into a prescribed undamped Fourier sector. It uses the full joint compact-group law from [R23](parallel-graph-shapes-23.md#a-fixed-number-of-path-columns-gives-no-leading-gain). The shared arithmetic input here is cancellation against tests of the root column. This proof needs only the signed first-moment compression (1). Its conclusions concern the moving canonical mass and root values of the damped pair, the uniform first-norm witness for the specified quartic mixture, and the priced dichotomy in the R227 normalization.

The deductions hold for sufficiently large eligible primes with the actual damped activation, regardless of the size of \(E\) on those primes. They use no finite orbit replay. The bound \(E=o(\sqrt T)\), the first credited tail and the ordinary theta limit remain open. Ordered nonzero-frequency Jacobi pairing was outside this trial.

The exported mission, brief, and all five listed acceptance and research hashes matched. The Chebyshev estimate is in [smoothing.md](smoothing.md), SHA-256 `cb2490c00d5bf8a01e41a0c86ff8facdf27d990dec2859a3019092b6a5140d95`. The archived trace normalization is in [parallel-graph-shapes-23.md](parallel-graph-shapes-23.md), SHA-256 `53e5a612bb2b00e14de44bb9d0a332de14ffed6ffa2e560c39b114add7cf0236`.
