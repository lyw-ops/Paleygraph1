# R248 localized Schur test and an adaptive root-column obstruction

The actual hard endpoint reduces to one signed, resolvent-weighted root-column pairing below a prescribed spectral cutoff. The same cutoff removes the high input from the full two-dimensional correction, including the constant column. Prime Jacobi moments give a centered adaptive test that saturates the critical signed bound even with the actual mask and the marked scalar identity imposed. The required extra information is the true low spectral selection. [R248 mission](../coordination/missions/round-248/prime-hard-root-gap.md)

## The two actual defect directions

Use counting units at the hard endpoint \(t_*=\tfrac12\log(4T+1)\) through \(p\equiv1\pmod4\), with \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(r=(4T+1)^{-1}\), \(\delta=(1-r)/(1+r)\), and \(\gamma=1-\delta\asymp r\). Write \(j=\mathbf1/\sqrt n\), \(P=I-jj^{\mathsf T}\), and \(q=Pe_0\). The true state obeys
\[
 w=\delta Ku,\qquad u_0=\sqrt{w_0^2+4},\qquad u_i=|w_i|\ (i\ne0).
\]
Let \(D_0=w_0/u_0\) and \(D_i=\operatorname{sgn}(w_i)\) off the mark, assigning either sign where \(w_i=0\). Set \(F=PDP\), \(A=K-\delta F\) on \(\operatorname{ran}P\), \(f=P D j\), \(\varepsilon=1-D_0^2\), and \(V=[\sqrt\varepsilon q,f]\). Here \(D\) is the corresponding diagonal operator. Write \(E=\|w\|^2\) and \(g=\langle j,u\rangle/2\). The mass identity gives \(g\le1\), and the Paley entry bound gives \(u_0=O(1)\) and \(g\gtrsim1\). For the latter use \(\delta(u_0-2g/\sqrt n)=(Kw)_0\) and \(\|w\|_1\le 2g\sqrt n\). In particular \(\varepsilon\asymp1\). [R234 endpoint estimates](gpt-adaptive-paired-damping-234.md#stationary-quantities-and-uniform-sector-comparison)

The hard bulk signs give the exact identity \(I-F^2=VV^{\mathsf T}\) on the centered space. Put \(z=\gamma^2\), \(M_z=A^2+zI+\delta^2VV^{\mathsf T}\), and \(S_z=I_2-\delta^2 V^{\mathsf T}M_z^{-1}V\). Both \(M_z\) and \(S_z\) are positive definite. In fact \(A^2+zI>0\) since \(\|Ax\|\ge\gamma\|x\|\) for centered \(x\), and the Schur complements of
\[
 \begin{pmatrix}M_z&\delta V\\ \delta V^{\mathsf T}&I_2\end{pmatrix}
\]
give the exact inverse identity
\[
 S_z^{-1}=I_2+\delta^2V^{\mathsf T}(A^2+zI)^{-1}V.
 \tag{1}
\]
In particular the marked gap \(s_z=S_{11}-S_{12}^2/S_{22}\) has reciprocal \((S_z^{-1})_{11}\).

There is direct control of the constant column by the actual marked response. Since \(D w=u-(4/u_0)e_0\) and \(D u=w\), the hard equations give
\[
 A w=(4\delta/u_0)q,\qquad
 A(Pu)=\frac{1-\delta^2}{\delta}w+2\delta g f,\qquad
 A^{-1}f=\frac{K w-(1-\delta^2)A^{-1}w}{2\delta^2g}.
 \tag{2}
\]
The last identity uses \(Pu=K w/\delta\). Hence \(\|A^{-1}f\|\lesssim\sqrt E\) by the singular gap. The regularized squared inverse lies between \(\tfrac12 A^{-2}\) and \(A^{-2}\), since \(z=\gamma^2\). Consequently
\[
 (S_z^{-1})_{11}\asymp 1+E,\qquad
 \|S_z^{-1}\|\asymp 1+E,\qquad
 s_z\asymp \lambda_{\min}(S_z).
 \tag{3}
\]
This uses the whole two-by-two correction. In particular no uniform separate lower bound for \(S_{22}\) is assumed. The required marked gap \(s_z/\sqrt r\to\infty\) is equivalent to \(E=o(r^{-1/2})\), which suffices for the original first credited tail by R227 and R220 D2. [R227 transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)

## A cutoff for the full correction and the integrated signed test

The exact hard anticommutator is
\[
 G=\frac{AK+KA}{2}
   =\frac12\left(A^2+(1-\delta^2)I+\delta^2 V V^{\mathsf T}\right).
\]
If \(\Pi_b=\mathbf1_{[-b,b]}(A)\), then \(\|\Pi_b G\Pi_b\|\le b\), so \(\|\Pi_b V\|^2\lesssim b\). This controls the spectral input from both actual defect columns. Fix any \(0<\theta<1/2\) and put \(a=r^{1/2-\theta}\). A dyadic summation, including any partially filled shell at the cutoff, gives
\[
 \left\|V^{\mathsf T}\mathbf1_{\{|A|>a\}}(A^2+zI)^{-1}V\right\|
 \lesssim a^{-1}.
\]
Indeed the positive two-by-two contribution on \(b<|A|\le2b\) has norm \(\lesssim b^{-1}\). Equation (1) now yields
\[
 \sqrt r\, S_z^{-1}
 =\delta^2\sqrt r\, V^{\mathsf T}\Pi_a(A^2+zI)^{-1}V+o(1)
 \tag{4}
\]
in two-by-two operator norm. Thus the high spectral input makes a vanishing contribution to the required normalized bound even when the mean channel is included.

For a scalar test, put \(k=Kq=Ke_0\), \(b_a=\Pi_a(A^2+zI)^{-1}q\), and
\(J_a=\langle q,b_a\rangle\). Centering gives \(Fq=D_0q-f/\sqrt n\). The hard counterpart of the R247 marked identity follows for every centered row \(b\) from
\[
 \delta\langle k,Db\rangle=\langle q,b\rangle-\langle k,Ab\rangle,\qquad
 k=Aq+\delta D_0q-\frac{\delta}{\sqrt n} f.
\]
For the actual \(b_a\), with \(\mu_q\) the spectral measure of \(A\) at \(q\), this is
\[
 \delta\langle k,D b_a\rangle
 =
 J_a-\int_{|\lambda|\le a}\frac{\lambda^2+\delta D_0\lambda}{\lambda^2+z}
                  \,d\mu_q(\lambda)
     +\frac{\delta}{\sqrt n}\langle f, A b_a\rangle.
 \tag{5}
\]
The generic mass bound \(\mu_q([-b,b])\lesssim b\) controls the term with \(\lambda^2\) by \(O(a)\) and the term with \(|\lambda|\) by \(O(1+\log(a/\gamma))\). Also \(\|A b_a\|\le\sqrt{J_a}\) and \(J_a\lesssim r^{-1}\) from the same mass bound and the singular gap. Therefore
\[
 \delta\langle k,D b_a\rangle=J_a+O(\log(2T)).
 \tag{6}
\]
Combining (3), (4), and (6), the exact remaining signed target can be written as
\[
 \boxed{\displaystyle
    \big|\langle Ke_0,D\,\Pi_a(A^2+\gamma^2 I)^{-1}q\rangle\big|
       =o(\sqrt T),\qquad a=r^{1/2-\theta}.}
 \tag{7}
\]
It is equivalent to the marked gap estimate and retains the actual sign and spectral selection. An all-scales power law for the mass is a sufficient route to this cutoff estimate. [R247 marked identity and mass criteria](gpt-secant-root-prime-estimate-247.md#actual-paley-root-column-test-at-small-singular-values)

## What the single root-column law alone permits

Here is an actual-prime relaxation at exactly the critical support scale. Set \(\phi_i=n k_i/\sqrt p\). The one-column special case of the R226 moments, followed by a fixed polynomial approximation to continuous bump functions, supplies positive proportions of nonmark coordinates in both \(\{|\phi_i|\ge3/4\}\) and \(\{|\phi_i|\le1/4\}\). To see this, choose continuous nonnegative functions supported respectively on \(3/4<|x|<1\) and \(|x|<1/4\), each of positive arcsine mean. The fixed-moment comparisons apply to their polynomial approximations, and boundedness on \([-1,1]\) controls the approximation error before the prime limit. The proportions therefore hold independently of the bulk sign mask. [R226 actual-column moments](gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns)

For any \(s\in[\gamma,a]\), choose \(m\asymp n s^{3/2}\) with a sufficiently small fixed proportional constant. It is possible to choose \(m\) distinct high sites \(H'\) on which the actual \(D_i k_i\) have one sign \(\sigma\), and \(m\) low sites \(L'\). All sites exclude the mark. If the sign convention is inversion-even, the sets can be taken inversion-even by grouping complete pairs and choosing even \(m\). The high set is available by picking the larger signed half of the high-amplitude sites, since \(|D_i|=1\) off the mark. The low set has \(|D_i k_i|\le \sqrt p/(4n)\). Here \(m\to\infty\) and \(m=o(n)\) uniformly in the given range. Set
\[
 x_{\rm base}=\frac{\sigma(\mathbf1_{H'}-\mathbf1_{L'})}{\sqrt{2m}},
 \qquad \zeta=e_0-m^{-1}\mathbf1_{L'}.
\]
Both rows are centered and \(x_{{\rm base},0}=0\). The two modulus ranges imply
\(\langle k,D x_{\rm base}\rangle\asymp\sqrt{m/n}\), with positive sign. The entry bound gives \(|\langle k,D\zeta\rangle|\lesssim n^{-1/2}\). Thus with
\[
 c=\frac{\delta\langle k,Dx_{\rm base}\rangle}
         {1-\delta\langle k,D\zeta\rangle},
 \qquad
 x=\frac{x_{\rm base}+c\zeta}{\|x_{\rm base}+c\zeta\|},
\]
the centered unit row \(x\) satisfies
\[
 x_0=\delta\langle k,D x\rangle\asymp s^{3/4},\qquad
 \big|\operatorname{supp}x\big|\le2m+1,\qquad
 \|D x\|_1^2\asymp m .
 \tag{8}
\]
The normalization is \(1+o(1)\) since \(c\asymp s^{3/4}\) and \(\|\zeta\|\le\sqrt2\). In particular for \(\widetilde v=x_0x\), one has \(\widetilde v_0=\|\widetilde v\|^2=\delta\langle k,D\widetilde v\rangle\asymp s^{3/2}\). Thus the centered marked conditions and the critical effective-support scale permit saturation of the signed scalar estimate, even using the actual prime root column and actual \(D\).

This is a relaxation of the actual spectral test. At \(s=\gamma\) the constructed row is separated from the low band. Its support \(J\) has size \(O(\sqrt n)\) with an arbitrarily small fixed coefficient, by the choice of \(m\). By the Paley entry bound one can ensure \(\|K_{J,J}\|\le 1/2\) for all large primes. Moreover \(\|Dx\|=1-o(1)\) since only the root is damped and \(x_0=o(1)\), and restricting the mean subtraction \(j\langle j,Dx\rangle\) to \(J\) has norm \(o(1)\). It follows that \(\|\mathbf1_J A x\|\ge \delta(1-o(1))-\|K_{J,J}\|\gg1\). The genuine near-zero projector vector does not follow from this construction. Rather, it shows the need to use its spectral selection when seeking a saving from the prime column law, even after imposing centering and the leading marked scalar relation. It gives no exception to the original prime target.

The uniform cutoff pairing (7) and the first credited tail remain open. No numerical evidence is used, and the later ordered nonzero-frequency Jacobi pairing is outside this argument.
