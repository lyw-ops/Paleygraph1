# Prime Jacobi columns in the credited exterior test

Work throughout in real counting norm on \(G=\widehat H\), where \(H=(\mathbb F_p^\times)^2\), \(p\equiv1\pmod4\) is prime and \(n=(p-1)/2\). The marked site \(0\in G\) is the trivial character. The identity \(1\in H\) indexes the constant Fourier mode. Put \(T=\lceil n^{1/3}\rceil,\ a=\lfloor\sqrt T\rfloor,\ h=b=4T,\ t=1/(2b),\ D=b-a\). The ordinary orientation is \(K'=K\). Formulas with \(K'=\sigma K\) also describe the reverse orientation \(\sigma=-1\) using that orientation's own orbits, inverse and receivers. Write \(J=\mathbf1\mathbf1^*/n\). Then \((K')^2=I-J\) and \(K'J=0\).

## What the block test measures

Write \(z_s,y_s\) for the cold and warm zero-start iterates of \(x\mapsto(x+K'\Phi_\tau(x))/2\), at \(\tau=0,1/T\) respectively. The activation is \(\sqrt{x_i^2+4\omega_i}\), with \(\omega_0=1\) at both floors and \(\omega_i=\tau/n\) elsewhere. Write \(\Phi=\Phi_0\). The cold damped point satisfies \(K'\Phi(w)=\kappa w\), \(\kappa=(1+t)/(1-t)\). Use counting-unit depths and prices
\[
 L_i=(-z_b(i))_+,\quad C_i=|z_a(i)|+\sum_{a<s<b}(\Phi_{1/T}(y_s)_i+y_s(i))/2,\quad
 \theta=\eta D/\sqrt n,\quad R_i=[L_i-C_i-\theta]_+\quad(i\ne0).
\]
Fix \(\eta>0\) before passing to primes, \(0<\gamma\le1/8\) fixed, and any positive integer \(\ell=o(\sqrt T)\). Restrict \(R\) to \(|w_i|<\gamma R_i\) and \(y_s(i)\le-R_i/2\) for *every* \(b-\ell\le s<b\), extending by zero to give \(r\). Use disjoint blocks of these sites of size at most \(\lfloor n/(4\sqrt p)\rfloor\). Compress \(K'\) separately on each block to obtain \(A\), invert \(I_S+A_S\) on each block to obtain \(B\), and extend by zero. Put \(f=Br,\ \psi=K'f-Af\). Each column deletes only its own block. Entries from the other blocks are exterior. The Jacobi entry bound below gives \(\|A\|\le1/4,\ \|B\|\le4/3,\ \|\psi\|\le(5/3)\|r\|\).

Let \(H_b=\Phi(z_b)-\Phi(w),\ \delta=z_{b+1}-z_b\). On a block \(S\), \(H_{b,S}=L_S-|w_S|\) and \(K'H_b=z_b+2\delta-\kappa w\). Subtraction of the inside columns gives
\[
 (K')_{S,S^c}H_{b,S^c}=-(I_S+A_S)L_S+g_S,\qquad
 g_S=2\delta_S-\kappa w_S+A_S|w_S|.
\]
Define \(e_s=\Phi_{1/T}(y_s)-\Phi(w)\), \(e=\ell^{-1}\sum_{s=b-\ell}^{b-1}e_s\), \(P=\langle r,C+\theta\mathbf1\rangle\ge0\). Multiplying the preceding identity by \(f_S\), using self-adjointness and \(L=r+C+\theta\mathbf1\) on the support, gives the signed test exactly:
\[
 \mathcal Q=-\langle e,K'f\rangle+\langle e,Af\rangle-P
 =\|r\|^2-\langle f,g\rangle-\langle\psi,e-H_b\rangle .                 \tag{1}
\]
The root contributes \(-e_0(K'f)_0\), with the true soft activations. There is no root price or root block. The activation difference need not be centered. Adding a constant to it leaves the full-column pairing invariant but changes the block correction in general.

The term containing \(g\) has absolute value at most \(3\gamma\|r\|^2+(8/3)\|r\|\|\delta\|\), by the block norm bounds and weakness. Nonexpansiveness gives \(\|\delta\|\le1\). Cross-floor comparison to time \(s\le b\) costs \(O(1)\) in activation norm. Comparing cold times \(s,b\) costs at most \(\|z_{b-s}\|\le\sqrt{2(b-s)}\). Thus the final error in (1) is \(O((1+\sqrt\ell)\|r\|)\). Since \(1+\sqrt\ell=o(T^{1/4})\) and \(3\gamma<1\), Young's inequality in both directions shows that \(\limsup\mathcal Q/\sqrt T\le0\) is equivalent to \(\|r\|^2=o(\sqrt T)\), including subsequences above critical size.

For the persistence deletion, the archived late-increment estimate is \(\|y_{s+1}-y_s\|\ll T^{-1/4}\) near \(b\). It follows by comparing two orbits with lag up to \(a\) by firm nonexpansiveness, summing squared increment differences, and using \(\max_{u\le a}\|y_u\|^2=O(a)\). Cross floors once at \(b\), then sum the late speeds. The squared counting norm of the coordinatewise maximum discrepancy from \(z_b\) is \(O(1+\ell^2/\sqrt T)\). A failed persistence test needs discrepancy at least \(R_i/2\), so the removed squared mass is \(o(\sqrt T)\). On retained sites warm complementarity gives \(0\le P-P_{\rm early}\le2\ell/T\) if the last \(\ell\) activation terms alone are omitted. In (1) this difference enters with a minus sign. We keep the full \(P\). [Archived block test](../coordination/drafts/round-308-one-sided-endpoint/blocked-late-window/block-test.md) · [R220, §E](gpt-isolated-audit-220.md) · [R227 transfer](gpt-damped-trial-audit-227.md)

## Where two columns enter

There are two different calculations. In (1) the full-column term is **linear** in the actual signed activation difference. A signed two-column identity can be obtained by retaining the activation secants. With \(v_s=y_{s+1}-y_s\), let
\[
 D_s(i)=\frac{y_s(i)+w_i}{\Phi_{1/T}(y_s)_i+\Phi(w)_i},\quad
 F_s(i)=\frac{4(\omega_i^{1/T}-\omega_i^0)}{\Phi_{1/T}(y_s)_i+\Phi(w)_i},\quad
 c_s=\Phi_{1/T}(y_s)-\kappa^{-1}\Phi(w).
\]
The denominator is positive, \(|D_s|\le1\), \(F_s\ge0\), \(F_s(0)=0\), and \(\|F_s\|\le2/\sqrt T\). Since \(y_s-w=K'c_s-2v_s\), subtraction of the squares gives \(e_s=D_s K'c_s-2D_s v_s+F_s\), with diagonal multiplication understood. Write \(E_{ij}=K'_{ij}\mathbf1_{i\notin S(j)}\) for columns \(j\) in the blocks. Thus \(Ef=\psi\). The signed expansion is
\[
 \mathcal Q=-\frac1\ell\sum_s\sum_{j,k} f_j c_s(k)
  \sum_i \mathbf1_{i\notin S(j)}D_s(i)K'_{ij}K'_{ik}
 +\frac2\ell\sum_s\langle\psi,D_s v_s\rangle
 -\frac1\ell\sum_s\langle\psi,F_s\rangle-P .                        \tag{2}
\]
Here \(k\) runs over **all** of \(G\), including the root. The two residuals together cost \(O((T^{-1/4}+T^{-1/2})\|r\|)\). Equivalently use \(c_s=\sum_{m<s}2^{m-s}\Phi_{1/T}(y_m)-\kappa^{-1}\Phi(w)\) in (2) and omit the velocity term, by the exact zero-start recursion. The output orientation occurs twice in the kernel but still enters the orbits, masks, secant and weights. A constant row weight in the unrestricted product gives \(I-J\), including its negative constant column. In particular, writing a centered vector as \(K'c\) is legitimate on its range. The actual \(e\) satisfies \(e=Je+K'(K'e)\); replacing it by just its second summand in (1) loses \(+\langle Je,Af\rangle\). No such replacement is used here.

The diagnostic instead takes Cauchy–Schwarz. For \(f\ne0\) put \(u_j=f_j/\|f\|\), \(m_i=|e_i|\), \(L_m=\sum_i m_i\), and \(V=Eu\). The zero receiver gives zero test directly. For the full test,
\[
 \mathcal Q\le\|f\|\sqrt{L_m M_E}-P,\qquad
 M_E=\sum_i m_i |V_i|^2
 =\sum_{j,k} u_j u_k\sum_i m_i\mathbf1_{i\notin S(j)\cup S(k)} k(i-j)k(i-k).             \tag{3}
\]
Here \(k\) as a function denotes the ordinary Jacobi kernel. If only the first term of (1) is bounded, both indicators are absent and \(+\langle e,Af\rangle-P\) must still be added. In particular a small full-column Gram alone does not price an arbitrary block correction. In the signed secant (2) only **one** column is masked. Its diagonal is signed with coefficient \(-f_jc_s(j)\) and row weight \(D_s\); the nonnegative square diagonal calculation below applies to (3). These distinctions matter for either orientation.

## Fourier transform, the singular fiber and the two lifts

Index \(G\) additively, write its characters on \(H\) as \(\eta_j\), and define \(s(v)=\chi(1-v)\),
\[
 k(i-j)=n^{-1}\sum_{v\in H}s(v)\eta_{i-j}(v),\qquad
 \widehat a(x)=n^{-1/2}\sum_{i\in G}a_i\overline{\eta_i(x)}\quad(x\in H).
\]
Inversion leaves \(s\) invariant since \(\chi(-1)=1\) and \(v\) is a square. Hence \(k\) is real even. For a lift \(\lambda\) of \(\eta_i\), \(n k(i)=[J(\lambda,\chi)+J(\lambda\chi,\chi)]/2\), so \(|k(i)|\le\sqrt p/n\) and \(k(0)=-1/n\). For any **real**, possibly signed, row weight \(a\), set \(G_a(j,k)=\sum_i a_i k(i-j)k(i-k)\). Expanding both columns, set \(x=vw\) and \(d=j-k\). The site sum contributes \(\sqrt n\,\overline{\widehat a(x)}\), the column phase is \(\overline{\eta_k(x)\eta_d(v)}\), and \(s(v)s(x/v)=\chi((1-v)(v-x))\) on \(H\). Consequently
\[
 G_a(j,k)=n^{-3/2}\sum_{x\in H}\overline{\widehat a(x)\eta_k(x)}\,B_d(x),\qquad
 B_d(x)=\frac{\sqrt p}{2}\{T_\nu(x)+T_{\nu\chi}(x)\},                        \tag{4}
\]
where \(\nu|_H=\eta_d\) and \(T_\nu(x)=p^{-1/2}\sum_{v\ne0}\bar\nu(v)\chi((1-v)(v-x))\). The factor \(1/2\) comes from extending the inner square sum to all units. Interchanging the lifts has no effect. Reversing \(j,k\) changes both the lift and the outside phase. In (2) insert \(a=D_s\mathbf1_{S(j)^c}\), in (3) insert \(a=m\mathbf1_{(S(j)\cup S(k))^c}\).

At \(x=1\), the inner square sum is \(B_d(1)=n\mathbf1_{d=0}-1\). Its contribution is \((\sum a_i)/n\,(\mathbf1_{j=k}-1/n)\). This is the exact common-translation mean for a fixed row weight. It includes the negative off-diagonal constant. A physical reflected pair \(j=-k\) is off-diagonal unless \(2j=0\). In (3) both the diagonal and the reflected pairs separately have absolute total at most \(pL_m/n^2\), by \(\|u\|=1\) and Cauchy on \(u_j u_{-j}\). No block symmetry is needed; count their intersection only once. There is no universal reflected-diagonal identity for (2).

Take all multiplicative characters, including \(1\), to vanish at zero. Use unnormalized Mellin coefficients \(\mathcal M_\nu(\rho)=\sum_{x\ne0}\rho(x)T_\nu(x)\); inversion divides by \(p-1\) and uses \(\bar\rho(x)\). Put \(x=vz\) and factor \(\chi(v-x)=\chi(v)\chi(1-z)\). The two independent unit sums give
\[
 \mathcal M_\nu(\rho)=p^{-1/2}J(\rho\bar\nu\chi,\chi)J(\rho,\chi)
 =p^{-3/2}G(\rho\bar\nu\chi)G(\rho)\overline{G(\rho\bar\nu)G(\rho\chi)} .           \tag{5}
\]
Here \(J(A,B)=\sum_z A(z)B(1-z)\), \(G(A)=\sum_{z\ne0}A(z)\xi(z)\) for a common nontrivial additive character. For \(A\chi\ne1\), multiply the Gauss quotient for \(J(A,\chi)\) by \(\overline{G(A\chi)}/\overline{G(A\chi)}\). When \(A=\chi\), the same expression gives \(-\chi(-1)\), since \(G(1)=-1\) and \(G(\chi)^2=p\chi(-1)\). Also \(J(1,\chi)=-1\). Thus (5) includes all exceptions. For \(d\ne0\), the four Mellin parameters \(1,\chi,\nu,\nu\chi\) have modulus **one** in (5), the others modulus \(\sqrt p\). For \(\nu=1,\chi\), each of \(\rho=1,\chi\) has modulus \(p^{-1/2}\), the others \(\sqrt p\).

At \(d=0\) the lifts are \(1,\chi\). For \(x\ne0,1\), the complete quadratic sum with distinct roots is \(-1\) and removal of \(v=0\) gives \(T_1(x)=(-1-\chi(x))/\sqrt p\). At \(1\), \(T_1(1)=(p-2)/\sqrt p\) and every nontrivial lift gives \(-1/\sqrt p\). The quadratic lift is the Legendre cubic sum \(p^{-1/2}\sum_v\chi(v(v-1)(v-x))\); its generic rank-two description survives, while the trivial lift degenerates. The full diagonal in (3) is paid by flat entries without applying a generic trace bound at this spike.

Inverting (5) gives \(p^{-3/2}\) times the four-variable sum with \(v_1v_2/(w_1w_2)=x\), additive phase \(\xi(v_1+v_2-w_1-w_2)\), upper characters \((\bar\nu\chi,1)\) on \(v_1,v_2\) and conjugates of lower characters \((\bar\nu,\chi)\) on \(w_1,w_2\). There is no dilation or inverse of the argument with this convention. Katz's sheaf trace has the additional conventional sign \((-1)^3\), absorbed by a constant twist. For \(d\ne0\) the tuples are disjoint, with equal products. Katz gives an irreducible rank-two middle extension, lisse of weight zero after normalization off \(0,1,\infty\), tame at the three punctures. At \(1\) there is a nonidentity pseudoreflection of determinant one. Its unipotent one-parameter closure fixes a unique line. If the geometric group were solvable, its connected identity component would be triangularizable, contain this unipotent subgroup, and therefore have a unique invariant line. Normality would make that line invariant for the whole group, contradicting irreducibility. This verifies non-solvability separately for each lift, including order-four lifts above \(d=n/2\). The rank, singularity count and Swan conductors are bounded uniformly. The trace at \(1\) is a stalk value, already evaluated above. All sums in (4) avoid \(0\). [Katz, §2, pp. 3–5](https://web.math.princeton.edu/~nmk/g2hyper62finalcorr.pdf#page=3) · [Fouvry–Kowalski–Michel–Sawin, Definition 1.2 and §11.8](https://arxiv.org/pdf/2511.09459)

## What a Type II estimate would buy after summation

For clarity, price the method already in its favorable critical energy regime \(\|w\|^2=O(\sqrt T)\). R308's nonexpansive comparison at this \(t\) gives \(\max_{s\le b}\|z_s\|=O(T^{1/4})\), and cross-floor comparison gives the same warm bound. In particular \(\|e\|_2=O(T^{1/4})\). For \(g_s=\|\Phi_{1/T}(y_s)\|_1/(2\sqrt n)\), the parallelogram identity gives \(g_s^2=1+(1-1/n)/T-\langle y_s,v_s\rangle-\|v_s\|^2=O(1)\) near \(b\). Stationarity gives \(\|J\Phi(w)\|^2=4-(\kappa^2-1)\|w\|^2\le4\). Thus \(L_m=O(\sqrt p)\). Positivity of the original hinge implies \(L_i>\theta\) on its support, hence \(|\operatorname{supp}u|\le\|z_b\|^2/\theta^2=O_\eta(\sqrt p)\) and \(\|u\|_1^2=O_\eta(\sqrt p)\). The root activation is bounded in this regime since \(|(K'\Phi_{1/T}(y_s))_0|\le(\sqrt p/n)2\sqrt n\,g_s\) and \(y_s=K'\Phi_{1/T}(y_s)-2v_s\); the same bound uses stationarity for \(w_0\). These arguments use the prescribed width, independent of the different damping parameter in the older fourth-moment roadmap. [R308 fixed point and prefix](gpt-review-direct-optimizer-energy-308.md) · [Receiver fourth moment](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md)

In this regime \(M_E=o(p^{-1/3})\) would give \(\sqrt{L_m M_E}=o(p^{1/12})\), sufficient in (1),(3), since \(T^{1/4}\asymp p^{1/12}\). The diagonal of (3) costs \(O(p^{-1/2})\) after summation, and the off-diagonal \(x=1\) terms cost \(O(L_m\|u\|_1^2/n^2)=O(p^{-1})\) including all masks. Absolute bounds have only been used on these pieces. More generally (3) keeps its actual \(L_m,\|f\|,P\) on every prime. None of the critical norm estimates is needed for (1), (2), (4) or (5).

For one nonnegative row weight \(a\), put \(b_a=\widehat{\sqrt a}\). Then \(\widehat a=n^{-1/2}(b_a*b_a)\) with **multiplicative** convolution on \(H\). One lift in (4) is exactly
\[
 \frac{\sqrt p}{2n^2}\sum_{x,y\in H}
 \overline{b_a(x)\eta_k(x)}\,\overline{b_a(y)\eta_k(y)}\,T_\nu(xy).                  \tag{6}
\]
The norm of either coefficient row is \(\|a\|_1^{1/2}\). The two field variables range over squares, with field product \(xy\). Neither variable is a receiver index, a column index, the late time, or the character difference \(d\). A short interval of exponents in a generator of \(H\) gives a geometric progression in the field. For (2) the real signed row weight can instead be factored into \(\sqrt{|a|}\) and \(\operatorname{sgn}(a)\sqrt{|a|}\); the norms in (6) use \(\sum|a_i|\). Block masks in general change these coefficient rows with the pair.

On \(H\), the unnormalized Mellin multipliers of \(T_\nu|_H\) are the half-sums of (5) at the two full-field lifts of each testing character. The product-kernel operator (convolution composed with inversion) consequently has \(2\)-norm at most \(\sqrt p\). After (6) and both lifts, this gives \(O(p^{-1}\|a\|_1)\) per entry, also immediate from flatness. Absolute summation in (3) gives \(O(p^{-1}L_m\|u\|_1^2)=O(1)\). It misses \(o(p^{-1/3})\) by a factor \(p^{1/3}\) at the permitted scales. Alternatively a hypothetical saving \(p^{-\delta}\) over the **dense trivial** bound \(p\|a\|_1\) before the prefactor in (6) would produce \(O(p^{1/2-\delta})\) after the absolute column sum. A bare power bound therefore needs \(\delta>5/6\), or a little-oh at equality. The Plancherel gain on this comparison scale is only \(\delta=1/2\). This is an obstruction to the deduction from those norm bounds, not a lower bound for the actual signed test.

For a common \(a\), grouping *before* estimating gives the coefficient
\[
 W_d(x)=\sum_{k\in G}u_{k+d}u_k\overline{\eta_k(x)},\qquad
 \sum_{j,k}u_j u_k G_a(j,k)
 = n^{-3/2}\sum_{d\in G,\,x\in H} B_d(x)\,\overline{\widehat a(x)}W_d(x).             \tag{7}
\]
With block removal, replace \(\overline{\widehat a(x)}W_d(x)\) by the same \(k\)-sum with \(\overline{\widehat{m\mathbf1_{(S(k+d)\cup S(k))^c}}(x)}\) inside, using only nonzero column weights. The large \(\|u\|_1^2\) factor has disappeared from the identity. But \(\sum_{d,x}|W_d(x)|^2=n\) by orthogonality, while \(|B_d(x)|\ll\sqrt p\) away from the paid fibers. Direct Cauchy in (7) with a common \(a\) gives only \(O(\|a\|_2)\), or \(O(p^{1/12})\) for \(a=m\). Indeed the squared norm of \((B_d\widehat a)_{d,x}\) is \(O(np\|a\|_2^2)\). The general block formula has still less factorization. A useful exact deletion valid even there is any family of column pairs of total \(\sum |u_j u_k|=o(p^{1/6})\), costing \(o(p^{-1/3})\) by flatness. This covers \(o(p^{1/6})\) arbitrary differences, since each has absolute weight at most one.

**Literature comparison.** In the October 2026 version of Fouvry–Kowalski–Michel–Sawin, Theorem 1.3(2) allows an arbitrary \(M\)-element first set of field units. For fixed integer \(l\ge2\) the second index runs over the dyadic integer range \(y\sim N\) with \(10p^{3/(2l)}\le N\le p^{1/2+3/(4l)}\). For the product case the bound is
\[
 \ll p^\varepsilon\|\alpha\|_2\|\beta\|_2\sqrt{MN}
 \left[M^{-1}+\left(p^{3/4+7/(4l)}/(MN)\right)^{1/l}\right]^{1/2}.
\]
Its constants depend on the fixed parameters and sheaf complexity. Definition 1.2 requires geometric irreducibility, non-solvable geometric monodromy, generic weight zero and mixed weights at most zero. The normalized disjoint lifts meet this sheaf condition by the argument following (5); their sum need not be irreducible. Neither the admissible dyadic support for the second coefficient nor a low-cost decomposition into such pieces follows for (6). In particular substituting \(M=N=n\) violates the upper bound even for \(l=2\). A support decomposition used in this way would have to bound the **sum** of the displayed right sides multiplied by \(\sqrt p/(2n^2)\) and by \(|u_j u_k|\) over all pairs, lifts and pieces by \(o(p^{-1/3})\), including its remainder. Equivalently the aggregate of pre-prefactor bounds must be \(o(p^{7/6})\). Merely finding a structured subset with a Type II saving supplies no such estimate. [FKMS, Theorem 1.3(2), pp. 4–5](https://arxiv.org/pdf/2511.09459v4#page=4)

Xi's Theorem 1.1 does allow arbitrary field subsets. For integer \(r'\ge1\), second set of size \(N\), its bound is proportional to
\[
 \|\alpha\|_{2r'/(2r'-1)}
 [p^{1/(2r')}N^{1/2-1/(2r')}\|\beta\|_{2r'}+p^{1/(4r')}\|\beta\|_1].
\]
Its hypotheses specify a bountiful sheaf or the listed symmetric-power Kloosterman/elliptic families. There is a concrete obstruction to bountifulness here. Substituting \(v=z/x\) gives
\[
 T_\nu(1/x)=\nu(x)T_\nu(x)\qquad(x\ne0):
\]
the polynomial becomes \((x-z)(z-1)/x^2\). The identity holds over every extension with norm-lifted characters. By equality of traces on closed points and geometric irreducibility, inversion pulls the sheaf on the lisse open to its twist by the rank-one Kummer character \(\nu\). This is a nontrivial element of the projective automorphism group forbidden in Xi's Definition 2.3. This application of the definition is an inference from the substitution, independent of any classification. Xi's separate elliptic alternative requires a symmetric power of the Frobenius trace of the specified Weierstrass family with nonconstant \(j\)-invariant. No such identification uniformly in the moving lifts is available here. Indeed the displayed rank-two sheaf itself has determinant on inertia at zero given by the nontrivial product \(\bar\nu\chi\) (up to the inertia convention); an elliptic \(H^1\) has geometrically constant determinant. A separate rank-one twist could sometimes be absorbed in the coefficients and would require its own identification. At rank two a symmetric-power identification would require the first power. The Kloosterman family is wild at infinity and lisse at the nonzero point \(1\).

Xi's Theorem 1.2 specifies a dilated hyper-Kloosterman trace and \(|\mathcal N+\mathcal N|\le\lambda |\mathcal N|\) for the second **additive field** support. For bounded coefficients the stated power-saving range with fixed doubling includes \(M>p^\varepsilon,\ M^{4/3}N>p^{1+\varepsilon}\). A balanced tame \((2,2)\) sheaf with a genuine singularity at \(1\) is outside that theorem. Small additive doubling alone, especially for a dense set such as \(H\), does not give concentration of the transformed weights on short qualifying supports or cancellation between the different \(d\)'s. Neither theorem supplies (7) with its moving sheaf and marked column weights. [Xi, Theorems 1.1–1.2 and Definition 2.3](https://arxiv.org/html/2211.14702)

## Two ways to keep the column weights together

**A fourth moment for the actual exterior vector.** One can pay more pairs than the absolute-entry method by taking a fourth moment *after* forming \(V=Eu\). Put \(h_{ij}=\sqrt n E_{ij}\) and
\[
 m_E(j_1,j_2,j_3,j_4)=\frac1n\sum_{i\in G}\prod_{a=1}^4 h_{i j_a}.
\]
For four distinct columns, \(|m_E|\ll p^{-1/2}\) uniformly even for the actual, adaptively selected blocks. To see this first omit the masks. Each translated \(\sqrt n k(i-j)\), away from its root exception, is \(\sqrt{p/n}\) times the real part of a normalized Gauss quotient times a common sign. Four distinct centers give eight distinct full-group twists, paired by \(\chi\). Expanding the four real parts gives nonconstant torus monomials of bounded degree: every pair of twists appears with opposite nonzero exponents. Katz's Theorem 9.6 gives \(O(p^{-1/2})\) for each, uniformly in the centers. The at most eight exceptional full-group characters cost \(O(p^{-1})\) by flatness, and averaging the two lifts recovers the average over \(G\). Restoring the masks deletes at most \(4\lfloor n/(4\sqrt p)\rfloor\) output indices per quartet, each product \(O(1)\). This accounts for block deletion **before** the weighted sum. [Katz, Theorem 9.6, printed p. 161](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84) · [R199 two-lift conventions](native-claude-audit-199.md) · [Archived four-shift argument](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md)

All repeated centers together contribute \(O(1)\) to \(n\sum_i V_i^4\). In fact let \(p_s(i)=\sum_j(u_j h_{ij})^s\) and \(X=p_1=\sqrt n V\). The repeated part of \(X^4\) is \(6X^2p_2-3p_2^2-8Xp_3+6p_4\). The last three power sums \(p_2,p_3,p_4\) are bounded pointwise since \(\|u\|_2=1\) and \(h_{ij}=O(1)\). Moreover \(n^{-1}\sum X^2=\|V\|^2\le(5/4)^2\). Thus the mean absolute value of the repeated part is bounded. This proves, with no prime energy assumption,
\[
 n\sum_i V_i^4
 =O(1)+\sum_{j_1,j_2,j_3,j_4\ {\rm distinct}} u_{j_1}u_{j_2}u_{j_3}u_{j_4}m_E(j_1,j_2,j_3,j_4)
 \ \ll\ 1+p^{-1/2}\|u\|_1^4.                                       \tag{8}
\]
Hölder now gives
\[
 |\mathcal Q+P|
 \ll \|f\| n^{-1/4} L_m^{1/2}\|e\|_2^{1/2}
       (1+p^{-1/8}\|u\|_1).                                        \tag{9}
\]
In the critical regime the factor before the parentheses, divided by \(\|f\|\), is \(O(p^{1/24})\). Hence **effective support** \(\|Br\|_1^2/\|Br\|_2^2=o(p^{1/3})\) suffices for the exterior estimate there, with the original price still subtracted. The absolute pair argument only pays \(o(p^{1/6})\) effective support. This is a gain of \(p^{1/6}\) in the support threshold after *all* summations. At the permitted upper scale \(\|u\|_1^2=O(\sqrt p)\), (8) gives \(O(p^{1/2})\) against the required \(o(p^{1/6})\). An upper \(o(p^{1/6})\) on the actual signed distinct-quartet sum in (8) would suffice at critical energy. Its termwise estimate still loses \(p^{1/3}\). The block inverse has induced \(1\)-norm at most \(4/3\) by its Neumann series and \(\|Br\|_2\ge4\|r\|_2/5\), so a small effective support for \(r\) would transfer with absolute constants. The fixed-threshold support bound stops at \(O_\eta(\sqrt p)\). Neither temporal persistence nor the four-shift estimate forces the smaller scale.

**A signed incidence test at the marked alignment.** Here is a different sufficient input that uses both actual weights and can use the price. It localizes the obstruction in amplitude and sign and needs no assertion about a Fourier interval. Continue within the critical regime and set \(s_0=p^{1/12}\). Then
\[
 \|V\|_2\le5/4,\quad \|V\|_\infty\le (\sqrt p/n)\|u\|_1\ll_\eta p^{-1/4},
 \quad \|e\|_2\ll s_0,\quad L_m\ll\sqrt p .
\]
For a fixed \(0<\lambda<1\) keep only the sites
\[
 I_\lambda=\{i:e_iV_i<0,\ |V_i|\ge\lambda p^{-5/12},\quad
           \lambda s_0|V_i|\le |e_i|\le \lambda^{-1}s_0|V_i|\}.
\]
On the opposite-sign sites discarded by the first amplitude cutoff, the work per unit \(\|f\|\) is at most \(\lambda p^{-5/12}L_m=O(\lambda s_0)\). The lower ratio cutoff costs at most \(\lambda s_0\|V\|^2\), the upper one at most \(\lambda\|e\|^2/s_0\). Favorable signs can only reduce the requested upper bound. This proves
\[
 \mathcal Q\le \|f\|\sum_{i\in I_\lambda}|e_i V_i|-P
                   +O(\lambda s_0\|f\|).                            \tag{10}
\]
All constants are uniform in the prime at fixed critical energy and \(\eta\). In particular on \(I_\lambda\) the actual activation difference lies between \(\lambda^2 p^{-1/3}\) and \(O_\eta(\lambda^{-1}p^{-1/6})\). The soft root can also be discarded at cost \(O(\|f\|p^{-1/4})\) in this regime by its bound above. This is a bound on its signed contribution in (1).

One exact upgraded input is that for every fixed \(\lambda\), on critical sequences with \(\|r\|\gg s_0\),
\[
 \sum_{i\in I_\lambda} e_i^2
 \ \le\ \frac{\lambda s_0}{\|f\|}P+o_\lambda(s_0^2).              \tag{11}
\]
Indeed \(|V_i|\le |e_i|/(\lambda s_0)\) on this set. Insert (11) in (10), take the prime limit first and then \(\lambda\downarrow0\). Since \(\|f\|\asymp\|r\|=O(s_0)\), the resulting upper bound is subcritical. The auxiliary \(\lambda\) limit does not change the original fixed \(\eta\) or \(\gamma\). An unweighted alternative would be \(|I_\lambda|=o(\sqrt p)\) at each fixed \(\lambda\), since \(\sum_{I_\lambda}|e_iV_i|\le \|e\|_2\|V\|_\infty\sqrt{|I_\lambda|}\). Conversely any critical failure of (1) forces, for some sufficiently small fixed \(\lambda\), at least order \(\sqrt p\) such oppositely signed sites carrying order \(p^{1/6}\) squared activation difference: (1) forces excess work of order \(s_0\) per unit \(\|f\|\) after the price, and the preceding bounds apply. The count and the weighted bound are sufficient inputs only. This reduction retains the actual signed \(Br\) in \(V\), including every within-block deletion. In particular on persistent rows \(e_i\ge(1/2-\gamma)R_i>0\), so only \(V_i<0\) there can enter (11).

The common-translation obstruction is quantitative. Holding \(e\) fixed and translating the entire exterior vector (its columns and their blocks together), the mean in \(z\in G\) of \(\sum_i m_i|V_{i-z}|^2\) is exactly \(L_m\|V\|^2/n=O(p^{-1/2})\). At any fixed positive multiple of \(p^{-1/3}\) the exceptional fraction is \(O(p^{-1/6})\). The marked orbit chooses \(z=0\). None of its norm, speed, support or floor-product estimates bounds the weight of \(I_\lambda\) at this particular alignment. The nested-mask passage Gram has different sources and an analogous fixed-alignment gap. Its reflected diagonal and its averaged telescope cannot be substituted for (2) or (3). [Passage Gram, translation estimates](../coordination/roadmaps/delayed-window-passage-gram.md)

## Evidence and scope

All twelve supplied frozen files matched the stated SHA-256 digests. The named coordinator record at `coordination/round-308.json` is absent from this scratch export, so its digest could not be verified. The block equations and prime calculations above use the supplied mathematical inputs directly. The unchanged binary64 checker reproduced the four archived rows at \(p=13,29,101,173\); maximum Mellin and column errors were \(3.42\cdot10^{-14}\) and \(5.56\cdot10^{-17}\), respectively. It uses \(\ell=\lfloor\sqrt T\rfloor\) for its finite row weights. A separate in-memory secant check at \(\ell=1,\eta=1/200,\gamma=1/8\) tested both signs at nine primes through 10009 with coordinate errors below \(10^{-11}\). Its persistent masks were empty, so it gives no nonzero exterior pairing test. The analytic estimates do not use either replay. [Frozen diagnostic and checker](../coordination/drafts/round-309-jacobi-two-column-input/diagnostic.md) · [Frozen replay](../coordination/drafts/round-309-jacobi-two-column-input/replay.jsonl)

## Verdict

Reject per-pair Type II followed by absolute summation for this inference. The two exact lifts, Mellin exceptions, diagonal and singular fiber are accounted for. The signed exterior identity pays the time and floor replacements, the discarded weak mass and the last-strip credit with the original sign. In the critical energy regime, grouping pays the entire branch on sequences with normalized block-inverse effective support \(o(p^{1/3})\). The available upper bound is \(O_\eta(p^{1/2})\). For the surviving weights, (11) asks for a fixed-alignment estimate restricted to oppositely signed, comparable amplitudes, with the original price available once. Neither the archived control data nor the cited bilinear theorems establish it. Outside critical energy, (1)–(3) and (9) retain their data-dependent sizes; the simplified powers in (10)–(11) require the stated energy hypothesis.

The ordinary \(+K\) persistent weak branch therefore remains open on the full genuine-prime family. Kernel products have the same two orientation factors for the reverse dynamics, but its weights and price are different. There is no sign-specific prime asymptotic bound here. R308's accepted sufficient condition still requires the sum of the two actual off-root dual squared norms to be \(o(\sqrt T)\) at one allowed width per prime. Even a proof of (11) throughout its regime would leave the other receivers, any larger-energy regime and the full first credited tail to be treated. The prescribed-width wider prime gap, the later ordered Jacobi estimate and the ordinary prime theta limit retain their recorded open status. [R307 acceptance](round-307-acceptance.json) · [R308 acceptance](round-308-acceptance.json)
