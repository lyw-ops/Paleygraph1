# A base-scale receiver mass forced by the actual cold lag

Use the genuine R294 decision class with original receiver \(v=g/H\), terminal hinge \(H\ge\varepsilon N\), both zero-start orbits, both signed lag windows and complete price. Write \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(q=\lfloor a/G\rfloor\) and \(\ell=b-a\). Take qualifying primes at each sufficiently large fixed \(M\) before the outer limit. This gives an explicit scalar necessary receiver test. It awaits independent review. [Original joint comparison](../../research/gpt-independent-audit-294.md) · [Common low-Gram receiver overlap](round-295-joint-cold-two-block-gram-overlap.md)

At a genuine aligned start \(s\le a\), use \(u_s=x_{s+\ell}-x_s\) and \(\mathcal E_s=-\langle u_s,u_{s+1}-u_s\rangle\). Write \(Q=Q_-^0\) for the original negative Fourier projector, \(f=Qv\), and \(Z=\{i\ne0:x_t(i)\le0\text{ for every } a<t<b\}\). As before \(S\subset Z\). Let \(\mathcal U_Z\) be the negative Fourier vectors supported on \(Z\) and \(P_Z^-\) their orthogonal projection. For each \(s\), let \(R_s\) indicate the positive sign of the actual cold secant between \(x_s,x_{s+\ell}\), restricted to sites outside \(Z\), and put \(G_s^-=Q R_s Q\) on the negative space. Then \(\mathcal U_Z\subset\ker G_s^-\) and
\[
 \langle Qu_s,G_s^- Qu_s\rangle\le2\mathcal E_s.                        \tag{1}
\]
The original receiver and all price rows are kept fixed. Adding observation times below does not change either original lag window in the first-gate score.

## A scalar inverse bound from the actual displacement

Let \(y_s=(I-P_Z^-)Qu_s\). At the exact pair \(a,b\), the original hinge gives \(-\langle v,u_a\rangle\ge H\). The common hard sign for that pair puts the whole receiver on its negative side, and the positive Fourier part there has norm \(O(T^{1/16})\) by the true lag mismatch estimate. Also \(\|P_Z^-Qu_a\|\le\|\delta_a\|\) by the exact cold occupation identity. Thus
\[
 -\langle f,y_s\rangle\ge H-O(T^{1/16}+\|\delta_a\|)-\|u_s-u_a\| .      \tag{2}
\]
Here \(\delta_a=x_{a+1}-x_a\), and \(\|f\|\le1\). Both removed components in (2) use the real cold signs, not a filtered receiver. [Actual hard sign and persistent-negative occupation](round-295-joint-cold-lag-sign-gram.md)

For \(\lambda>0\) put \(J_s(\lambda)=\lambda(G_s^-+\lambda I)^{-1}\) and
\[
 \Psi_s(\lambda)=\langle f,(J_s(\lambda)-P_Z^-)f\rangle .               \tag{3}
\]
This is a nonnegative scalar from a shifted positive Gram solve with the original receiver. On \(\mathcal U_Z^\perp\) the inverse of \(J_s(\lambda)\) is \(I+G_s^-/\lambda\). For any start where the right side of (2) is positive, Cauchy–Schwarz in this metric gives the exact estimate
\[
 \Psi_s(\lambda)
 \ge \frac{|\langle f,y_s\rangle|^2}{\|y_s\|^2+\lambda^{-1}\langle y_s,G_s^- y_s\rangle}
 \ge \frac{|\langle f,y_s\rangle|^2}{\|u_s\|^2+2\mathcal E_s/\lambda}.  \tag{4}
\]
In particular the test charges no mass of the persistent zero space. It needs neither the aggregate spectral projector nor a spectral gap on \(\mathcal U_Z^\perp\).

## Equivalent solve on the physical negative mask

Let \(M_s=I-R_s\) be the physical negative-side mask. It contains \(S\) and \(Z\) by construction. On its physical coordinate space set \(\mathfrak A_s=M_s(I-Q)M_s\), a positive semidefinite Gram operator. The map \(L_s=M_sQ\) from the negative Fourier space has \(L_s^*L_s=I-G_s^-\) and \(L_sL_s^*=I-\mathfrak A_s\) on the physical range of \(M_s\). Also \(f=L_s^*v\). The identity \(\mathfrak A_s L_s=L_s G_s^-\) yields the exact scalar formula
\[
 \Psi_s(\lambda)=(1+\lambda)\lambda\langle v,(\mathfrak A_s+\lambda I)^{-1}v\rangle
                 -\lambda-\|P_Z^-v\|^2 .                            \tag{4a}
\]
Indeed \(L_s J_s(\lambda)L_s^*=(I-\mathfrak A_s)\lambda(\mathfrak A_s+\lambda I)^{-1}\) and \(\|v\|=1\). Thus the same necessary mass can be evaluated by a real shifted solve on actual negative-mask coordinates, with the paid zero space subtracted once. In particular it is compatible with real receiver resolvents, though its mask uses the true two-time cold sign rather than just the terminal negative mask.

## Consequences for the two original windows and for the base scale

For every \(a-q\le s\le a\), nonexpansiveness from zero gives \(\|u_s-u_a\|=O(\sqrt q)=o(N)\), and \(\|u_s\|\le C_0 N\). Therefore \(|\langle f,y_s\rangle|\ge\varepsilon N/2\) eventually. The average \(\mathbb E\mathcal E_s\) is \(O(\sqrt G)\) in each of the original early and late blocks, by the squared-norm lag telescope. Applying the convexity of \(t\mapsto1/(C_0^2N^2+2t/\lambda)\) to (4) gives, in **each** original block,
\[
 \mathbb E_s\Psi_s(\lambda)
 \ \,\ge\ \frac{\varepsilon^2}{4(C_0^2+C_1\sqrt G/(\lambda N^2))}.       \tag{5}
\]
At \(\lambda=\sqrt G/N^2\) this forces a positive average of fixed size. At the base scale \(\lambda=N^{-2}=T^{-1/2}\) it forces an average \(\gg_\varepsilon G^{-1/2}\) on both original windows. [Physical lag-loss average](round-295-joint-cold-lag-average-gram.md)

The base scale also forces a nonvanishing average over an auxiliary interval of actual aligned starts of length proportional to \(a\). Fix \(c=c(\varepsilon)>0\) sufficiently small, with \(c<1/8\), put \(L=\lfloor c a\rfloor\) and \(I_c=[a-L,a-1]\). The displacement changes by at most \(2\sqrt{2L}\) in norm. Choose \(c\) so this is at most \(\varepsilon N/4\). Then (2) gives \(|\langle f,y_s\rangle|\ge\varepsilon N/2\) throughout \(I_c\) for large \(T\), and \(\|u_s\|\le C_0 N\) after increasing \(C_0\) if needed. Because \(\mathcal E_s\le\|u_s\|^2-\|u_{s+1}\|^2\), the full telescope gives \(\sum_{I_c}\mathcal E_s\ll N\sqrt L\), so the average is \(O_c(1)\). Applying (4) with \(\lambda=N^{-2}\) now gives
\[
 \boxed{\displaystyle\mathbb E_{s\in I_c}\Psi_s(N^{-2})\ge c_\varepsilon>0.}                \tag{6}
\]
In (6) all evaluations are on genuine cold states. The constants depend on the fixed energy and hinge parameters. This is an auxiliary necessary test for the same qualifying family. It does not replace either original signed window in the decision comparison.

There is also a hard spectral statement at this base scale. For any fixed \(L_0>0\), by the scalar multiplier \(\lambda/(t+\lambda)\) and \(\|f\|\le1\),
\[
 \Psi_s(N^{-2})\le
 \|\mathbf1_{[0,L_0/N^2]}(G_s^-)(I-P_Z^-)f\|^2+(1+L_0)^{-1}.
\]
Choose \(L_0\) a sufficiently large fixed constant depending on the lower bound in (6). Then the average hard receiver mass on \([0,L_0T^{-1/2}]\), with the persistent zero modes removed, is bounded below by a positive constant. A uniform upper estimate tending to zero for the scalar in (6), or for this hard mass, would exclude the qualifying class. The signed first-gate inequality against the original complete price remains open.

## Finite replay

On the \(p=181\), \(T=5\) control, use the two illustrative aligned starts \(s=1,0\) of the previous two-window replay. The compression of \(I-Q\) to its 40 persistent negative coordinates has strictly positive interval elimination pivots, certifying \(\mathcal U_Z=0\) on this fixture. At \(\lambda=1/\sqrt5\), the shifted receiver masses are \(0.4263184880376\) and \(0.4259193486403\). The corresponding lower bounds from the actual lag and its dissipation in (4) are \(0.06818351847095\) and \(0.03094392017570\). The mean mass is \(0.4261189183389\), greater than the mean lower bound \(0.03032399118913\) from the common amplitude floor and Jensen's inequality. The 1024-bit Arb replay also solves on the physical negative coordinates and checks the two exact identities (4a), with equality residuals enclosing zero below \(10^{-50}\) in absolute value. [Replay script](round-295-joint-cold-receiver-base-gram-mass-check.py)
