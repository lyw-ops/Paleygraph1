# A real spectral cut for the physical cold endpoint tests

Use the genuine R294 decision family, the same two zero-start orbits and both original lag windows. Let \(N=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\) and \(m=b-q\). Take qualifying primes first at each sufficiently large fixed \(M\). This calculation narrows the endpoint state tests and awaits independent review. [Audited joint comparison](../../research/gpt-independent-audit-294.md) · [Combined cold tests and projection](round-294-joint-positive-cold-support.md)

Use the same tests \(f_j\) through \(m\) and projector \(P\) perpendicular to \(\mathbf1,p_0=e_0-\mathbf1/n,q_0=Ke_0\). Write \(z_j=Px_j\), \(h_j=x_j-z_j=\gamma_jp_0+\xi_jq_0\), and \(\delta_j=x_{j+1}-x_j\). The space \(\mathcal H=\operatorname{ran}P\) is invariant under \(K\), and \(K\) is an orthogonal involution there. Keep the original joint representation
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-(\Theta+V)+\sum_j\langle Pf_j,z_j\rangle+O_M(1+N/G),\qquad \sum_j\|f_j\|=O_M(1).                                                       \tag{1}
\]
For sufficiently large \(T\), each nonzero test time is either in \([a_0-q,a_0]\) or is \(m\). Indeed the early bank window has width \(d\le q\) eventually, the original early complementary lags are at most \(q\), and the late tests have all gathered or pulled back to \(m\). [Actual test times](../../research/gpt-warm-class-signed-mixing-294.md)

## Small spectral intervals have weak marked coupling

For any diagonal contraction \(D\), let \(C=PDP|_{\mathcal H}\), \(H=K-C\) on \(\mathcal H\), and \(b_D=PDq_0\). The operator \(H\) is real self-adjoint. On the spectral subspace \(E_{[-u,u]}(H)\) with \(0<u\le1\), a vector \(v\) satisfies
\[
 \|P D v\|=\|K v-Hv\|\ge(1-u)\|v\|,
 \qquad \|(I-P)D v\|^2\le(2u-u^2)\|v\|^2.
\]
The second bound uses \(\|Dv\|\le\|v\|\). Since \(q_0\) lies in the orthogonal complement of \(\mathcal H\), duality gives
\[
 \|E_{[-u,u]}(H)b_D\|\le\sqrt{2u}\,\|q_0\|.                            \tag{2}
\]
In particular the marked coupling has zero component in the exact kernel. The same calculation without a cutoff gives the sign-compatibility bound \(\|Kv-Dv\|^2\le2\|v\|\|Hv\|\) on \(\mathcal H\), because
\(\|Kv-Dv\|^2=\|Hv\|^2+\|(I-P)Dv\|^2\le2\langle Kv,Hv\rangle\).

More generally, for a real bounded scalar multiplier \(F\), apply \(\|(I-P)D v\|^2\le2\|v\|\|Hv\|\) to \(v=F(H)u\) and take the supremum over unit \(u\). This gives
\(\|F(H)b_D\|^2\le2\|q_0\|^2\|F(H)\|\|H F(H)\|\).
For \(F(t)=\mathbf1_{|t|>\sigma}/t\), taken to be zero at zero, this yields
\[
 \|H^{-1}E_{|H|>\sigma}b_D\|\ll\sigma^{-1/2}.                          \tag{3}
\]
This inverse acts only on the stated spectral range. For the smooth low-pass operator \(J_\sigma=\sigma^2(H^2+\sigma^2I)^{-1}\), the high-pass identity is \((I-J_\sigma)=F_\sigma(H)H\) with \(F_\sigma(t)=t/(t^2+\sigma^2)\). Here \(\|F_\sigma(H)\|\le1/(2\sigma)\) and \(\|H F_\sigma(H)\|\le1\), so the same bound gives \(\|F_\sigma(H)b_D\|^2\le\|q_0\|^2/\sigma\).

## Keep only the narrow real spectral intervals at the injections

At an actual injection time \(j\), take \(D_j(i,i)=+1\) at positive cold bulk and \(-1\) at nonpositive cold bulk, with \(D_j(0,0)=0\). This is the exact bulk activation of the true cold step. The change at the mark is killed by \(PK e_0=0\). The projected physical one-step equation, multiplied by \(K\), gives the exact identity
\[
 H_j z_j=\xi_j b_{D_j}+\gamma_j PD_jp_0-2 K P\delta_j,
 \qquad H_j=K-PD_jP\big|_{\mathcal H}.                                  \tag{4}
\]
Because \(D_j(0,0)=0\), one has \(\|P D_jp_0\|\le n^{-1/2}\). Apply (3) to (4) and use the ordinary inverse bound for the other terms. For either the hard projector \(E_{[-\sigma,\sigma]}(H_j)\) or smooth operator \(J_\sigma(H_j)\), denoted \(J_{j,\sigma}\), this gives
\[
 \|(I-J_{j,\sigma})z_j\|\ll |\xi_j|\sigma^{-1/2}+\sigma^{-1}(\|\delta_j\|+|\gamma_j|/\sqrt n).                \tag{5}
\]

In the early window \([a_0-q,a_0]\), the true cold speed and the local mark recursions give \(\|\delta_j\|=O(T^{-1/8})\) and \(|\gamma_j|+|\xi_j|=O(T^{1/16})\). The latter uses \(\mu_j^2\le1+\|x_j\|\|\delta_j\|\), the zero-start bound \(\|x_j\|^2\le2j\), and geometric convolution with rate \(1/2\). At \(m\), the actual terminal energy and late speed give \(\|\delta_m\|=O(T^{-1/4})\) and \(|\gamma_m|+|\xi_m|=O(1)\), as in the late-strip bound. Set
\[
 \sigma_j=T^{-3/8}G^2\text{ for }a_0-q\le j\le a_0,
 \qquad \sigma_m=T^{-1/2}G^2.
\]
The first term of (5) is \(O(N/G)\) in both windows. The second is \(O(N/G^2)\), with the flat mean term smaller. Therefore (1) implies the two-sided representation
\[
 \boxed{\displaystyle
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-(\Theta+V)
         +\sum_{j\in\operatorname{supp} f}\langle J_{j,\sigma_j} Pf_j,z_j\rangle+O_M(1+N/G).}                \tag{6}
\]
Both spectral signs and the original zero atom are included in (6). The hard retained vectors satisfy \(\|Kv-D_jv\|\le\sqrt{2\sigma_j}\|v\|\), so their positive Fourier sector is largely supported on the positive cold bulk and their negative Fourier sector on the nonpositive cold bulk. More precisely the sum of squared norm mismatches is one quarter of \(\|Kv-D_jv\|^2\), since \(v(0)=(Kv)(0)=0\). The actual filters may differ at each injection. The full budget and spatial term in (6) are the original objects. [Physical speed](../../research/gpt-independent-audit-276.md) · [Late mark bound](round-295-joint-cold-persistent-source.md)

For an equivalent hard-cut expression, write \(v_j=E_{[-\sigma_j,\sigma_j]}(H_j)z_j\), \(Q_\pm=(I\pm K)/2\) on \(\mathcal H\), and \(R_j^\pm\) for the cold positive and nonpositive bulk masks. In the \(j\)-th term of (6) one may keep only \(\sum_{\pm}\langle R_j^\pm Q_\pm Pf_j,R_j^\pm Q_\pm v_j\rangle\). The norm mismatch bound just proved and \(\|x_j\|=O(N)\) at every injection give a total error at most \(O_M(N\sqrt{\max_j\sigma_j})=O_M(T^{1/16}G)\). This deletion pairs each retained Fourier sector with its compatible physical sign at the actual time of its test.

## Exact zero modes of a frozen block

The same real operator with the fixed diagonal \(D_B\) describes a block in the frozen-time representation. If \(v\in\ker H_B\), then \(D_B v=Kv\) and \(D_B^2 v=v\). In particular it vanishes where \(|D_B|<1\), and \(Kv\) also lies in \(\ker H_B\). Both \(A_B\) and \(A_B^*\) fix \(v\). For the actual stable source \(a_B=PKR_B^+q_0\),
\(\langle a_B,v\rangle=\langle R_B^+q_0,Kv\rangle=0\), since \(R_B^+=(I+D_B)/2\) on the support of \(Kv\), and both \(v\) and \(Kv\) are perpendicular to \(q_0\). Thus the geometric block source \(\sum_{r=0}^{|B|-1}A_B^r a_B\) has exactly zero projection onto that block's kernel. This is a statement about the source within a block. Passing through blocks with different kernels can transport incoming state into a later zero subspace, and (6) still includes its endpoint work. The open gate is the signed upper bound against the original price on the retained endpoint tests. [Frozen block operator and source](round-295-joint-cold-frozen-time-blocks.md)

## Finite replay

On the existing enlarged \(p=181\), \(m=18\) fixture, the nonzero injection times are \(0,1,2,18\) under its illustrative timing. Using smooth radii \(1/8\) and \(1/16\) at early and late injections, respectively, gives a low-pass signed pairing \(+0.00040626425169\) and a removed pairing \(+0.03876334522566\). The latter splits into the marked coupling \(+0.01525298392250\), the flat mean \(+0.00001472260950\) and the velocity term \(+0.02349563869366\). The 1024-bit Arb replay checks the exact projected one-step identity, the high-pass reconstruction, the smooth marked coupling inequality and the recovered original pairing \(+0.03916960947735\). Equality residuals enclose zero with absolute bounds below \(10^{-50}\). The radii in this replay exercise the finite formulas. [Replay script](round-295-joint-cold-endpoint-spectral-cut-check.py)
