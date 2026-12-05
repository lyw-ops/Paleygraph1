# Prime-wide ordinary negative gap at the prescribed width

Let \(p\equiv1\pmod4\) be prime, \(H=(\mathbb F_p^\times)^2\), \(n=|H|=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(b=4T\), \(h=\lceil2T^{9/10}\rceil\), \(\eta=1/h\), and \(t=\eta/2\). Write \(s=h/T^{3/2}\asymp T^{-3/5}\) for the price to be paid and \(L=s/t=2h^2/T^{3/2}\asymp T^{3/10}\asymp n^{1/10}\). All norms on the character sites of \(H\) use real counting measure. Limits below run through **all** such primes. In particular, \(t=o(s)\).

## A strict trial obtained from the soft optimum

Put \(j=\mathbf1/\sqrt n\), \(J=jj^*\), \(P_\pm=(I-J\pm K)/2\), with ordinary symbol \(\chi(1-u)\) on \(u\in H\), where \(\chi\) is the quadratic character modulo \(p\) and \(\chi(0)=0\). Put \(Q=J+tP_-+t^{-1}P_+\). Let \(x\) attain \(M=M_-(t)\), and write \(d=Qx\). Strict convexity gives uniqueness. First-order optimality at fixed root gives \(x_0=1, d_0=M, x,d\ge0, x_i d_i=0\) for \(i\ne0\). Indeed the derivative vanishes at positive bulk sites and is nonnegative at zero sites, so \(\langle x,d\rangle=d_0\). Both rows are even by reflection and uniqueness. Their means agree. With \(a=\langle j,x\rangle\), \(U=P_-x\), \(V=P_+d\), we have
\[
 x=aj+U+tV,\qquad d=aj+tU+V,\qquad M=a^2+t(\|U\|^2+\|V\|^2).
\]
For uniform bounds, set \(w=x+d\), \(\kappa=(1-t)/(1+t)\). Then \(x-d=-\kappa Kw\). The prime Jacobi entry bound \(|K_{ij}|\le\sqrt p/n\) gives \(|1-M|\le2\sqrt{p/n}\,a\le2\sqrt{p/n}\sqrt M\). Thus \(M\asymp1\) and \(a=O(1)\). Also \(x_i\le1\) by translating its maximum to the root and rescaling if that maximum exceeds one. The same argument gives \(d_i\le M\), since \(d/M\) satisfies the root-one KKT equations for \(Q^{-1}\).

Let \(m=\max_{i\ne0} d_i\), \(D=1-tM+tm\). For all sufficiently large primes \(D=1+O(t)>0\). Use the single hard trial
\[
 y=(x-td+tm\mathbf1)/D.
\]
Its root is one. Its bulk is nonnegative by the definition of \(m\), and \(P_+y=0\) exactly. In fact \(tm\) is the least nonnegative constant that works in the numerator, by bulk complementarity. Write \(E(y)=\langle y,(J+2tP_-)y\rangle\). Then \(0\le G_-(h)\le E(y)-M\). The lower inequality follows by testing the soft minimum on any strict row.

## Exact cost criterion for this trial

Define \(C_i=(Kw)_i\), \(z_+=\max(z,0)\), \(z_-=\max(-z,0)\). Off the root, complementarity and the sign of \(x-d\) give \(d_i=\kappa(C_i)_+\) and \(x_i=\kappa(C_i)_-\). In particular \(w_i=\kappa|C_i|\) there. The exact scale criterion for the constant correction is
\[
 E(y)-M=o(s)
 \quad\Longleftrightarrow\quad
 \mathcal B_p:=\sqrt n\max_{i\ne0}(C_i)_+
                  +\sum_{i\ne0}(C_i)_-^2=o(L).                 \tag{1}
\]
The sign is important. Only a positive correlation can set the size of the correction.

For sufficiency, (1)'s right side gives \(tm\sqrt n=o(s)\) and \(\|U\|^2\le\|x\|^2=1+o(L)=o(L)\). The mean coefficient of \(y\) is \(((1-t)a+tm\sqrt n)/D=a+o(s)\), and \(P_-y=(1-t^2)U/D\). Thus \(E(y)\le a^2+o(s)\le M+o(s)\).

For necessity, expand the soft quadratic at \(x\), keeping the work at its zero sites. With \(\|z\|_Q^2=\langle z,Qz\rangle\), this gives
\[
 E(y)-M=t\|P_-y\|^2+\|y-x\|_Q^2+2\sum_{i\ne0}d_i y_i .
\]
All terms are nonnegative. Since \(P_+(y-x)=-tV\), the first two dominate \(c_1t\|U\|^2+t\|V\|^2\) for an absolute \(c_1>0\) and all sufficiently large \(p\). If the left side is \(o(s)\), both squared norms are \(o(L)\), \(a^2=M-o(s)\) is bounded below, and \(\|d\|^2=a^2+t^2\|U\|^2+\|V\|^2=o(L)\). Also \(\sum_{i\ne0}x_i^2=o(L)\). At the sites with \(d_i>0\), we have \(y_i=t(m-d_i)/D\). Hence
\[
 m(a\sqrt n-M)=\sum_{i\ne0}d_i^2+
                   (D/t)\sum_{i\ne0}d_i y_i=o(L).
\]
This proves the required estimate for \(m\) and gives the other direction of (1). Necessity here concerns the displayed trial. The hard minimum can use a different strict row.

## Testing cancellation by additive Fourier expansion modulo the prime

The proposed arithmetic input below concerns an extension on the **additive group of residues modulo \(p\)**. Its purpose is to use the complete prime Gauss sum for each additive character, while leaving the choice of extension free at every point invisible to the objective.

Index the characters \(\psi_i\) of \(H\) additively, with \(\psi_0=1\), and set \(B(u)=\sum_k w_k\overline{\psi_k(u)}\), without a normalizing factor. Then
\[
 C_i=\frac1n\sum_{u\in H}\psi_i(u)\chi(1-u) B(u).
\]
Separate the marked mass \(c=w_0=1+M\). Define
\[
 A_p(w)=\inf_F\ \sum_{\ell\bmod p}|\widehat F(\ell)|,\qquad
 \widehat F(\ell)=p^{-1}\sum_{v\bmod p} F(v)e^{-2\pi i\ell v/p},
\]
where the complex extension \(F\) is prescribed only by
\[
 F(u)=\chi(1-u)(B(u)-c),\qquad u\in H\setminus\{1\}.
\]
In particular \(B(1)=2a\sqrt n\) incurs no interpolation cost. A Fourier norm sublevel is compact, so the infimum on this nonempty closed affine space is attained.

The candidate arithmetic input is **\(A_p(x+Qx)\le\epsilon L\) for every \(\epsilon>0\) and all sufficiently large primes \(p\equiv1\pmod4\)**, with \(x\) the optimizer at the prescribed \(t\). Its payment can be checked without any independence assumption. For \(i\ne0\), both Dirichlet character lifts \(\alpha,\alpha\chi\) of \(\psi_i\) are nontrivial. Extend them by zero at zero. The complete sum of \(\psi_i(u)e^{2\pi i\ell u/p}\) on \(H\) is the half-sum of their two Gauss sums. At \(\ell=0\) it vanishes. At \(\ell\ne0\) each Gauss sum has absolute value \(\sqrt p\). To see this, put \(u=zv\) in its squared modulus. Then the sum over \(v\ne0\) is \(p-1\) at \(z=1\) and \(-1\) otherwise. Removing \(u=1\) costs at most one. Expanding \(F\) in additive characters therefore gives
\[
 |C_i|\le |c|\,\frac{\sqrt p}{n}
       +\frac{\sqrt p+1}{n} A_p(w),\qquad i\ne0.                \tag{2}
\]
The marked term uses the ordinary two-lift Jacobi bound for \(K_{i0}\). In that calculation the two complete sums are \(J(\alpha,\chi)\) and \(J(\alpha\chi,\chi)\), each of magnitude \(\sqrt p\) when \(i\ne0\). At the root \(K_{00}=-1/n\) by the two exceptional sums. These formulas also justify the entry bound used above.

If the candidate input holds, (2) gives \(\max_{i\ne0}|C_i|=o(L/\sqrt n)\). Summing the negative part costs only one factor of this maximum since \(\kappa\sum_{i\ne0}(C_i)_-=\sum_{i\ne0}x_i\le a\sqrt n\). Thus (1) holds, and this single arithmetic input would pay the scalar gap. The \(\ell^1\) Fourier norm is a sufficient price for termwise Gauss cancellation. The one-sided condition (1) retains cancellations lost in that price.

## Exact obstruction to an optimizer-independent extension estimate

A possible way to establish the input would be an inequality for every nonnegative even weight with a bounded mark, counting mass \(O(\sqrt n)\), and bounded counting second moment. It fails even with \(O(n^{-1/2})\) entries throughout the bulk. Here is one formula for every eligible prime. Let \(r=n/2\) be the nontrivial self-inverse site, \(e_r\) its coordinate vector, and take \(0<\beta\le1/4\). Set
\[
 v=\gamma e_0+j+\beta K e_r,\qquad
 \gamma=2-n^{-1/2}-\beta K_{0r}.
\]
This is an even weight on the genuine prime character sites with \(v_0=2\). Off the root,
\[
 \left|\sqrt n\,v_i-1\right|\le\beta\sqrt{p/n}<1 .
\]
Its mass is \(\sqrt n+\gamma\) and \(\|v\|=O(1)\), uniformly in \(\beta\). Since \(Kj=0\) and \(K^2=I-J\), the signed correlation at the order-two site is exactly
\[
 (Kv)_r=\gamma K_{r0}+\beta(1-1/n).                            \tag{3}
\]

At the prescribed width take \(\beta=L/\sqrt n\), which eventually lies below \(1/4\). Then the bulk is within \(O(L/\sqrt n)=o(1)\) of uniform in **relative** sup norm, yet
\[
 \sqrt n\,(Kv)_r=L(1-1/n)+O(1)=(1+o(1))L .
\]
This exhausts the entire little-\(o\) budget at a single site with the costly positive sign. The negative squared mass is \(O(1)\) since \(\|Kv\|\le\|v\|\). With fixed \(\beta=1/4\), the same identity gives \((Kv)_r=1/4+O(n^{-1/2})\), and (2) applied with \(w=v,\ c=v_0\) forces \(A_p(v)\gg\sqrt p\) even after optimizing the extension. Thus general weights fail the signed test before any loss from termwise absolute values. At both choices of \(\beta\), \(v_r=O(n^{-1/2})\) whereas \(\sqrt n\,\kappa|(Kv)_r|\to\infty\). This violates the optimizer's bulk equation for all sufficiently large primes. The example refutes the proposed optimizer-independent inequality only.

## Source and verification scope

The six named research sources in the proposal match their supplied SHA-256 digests. The R303 review fixes the counting convention, and the R199 audit gives the two-lift Jacobi calculation. The R304 and R305 acceptance records and the two R305 audits concern different estimates. The frozen post-dispatch note supplies the definitions of the two values and the width under study. The exported mission gives the digest of the coordinator record, whose bytes are absent from this isolate. This argument uses no numerical comparison or transfer claim.

## Verdict

**The uniform prime scalar gap remains open.** For the constant correction of the actual soft optimum, (1) is the smallest unpaid estimate in the sense of necessity and sufficiency for this trial. It requires the positive bulk Jacobi peak to be \(o(L/\sqrt n)\) and the negative bulk squared mass to be \(o(L)\), jointly, on all qualifying primes. Prime Gauss cancellation proves (2). The first unproved arithmetic step is an \(o(L)\) additive Fourier extension bound for the optimizer weight, or directly the weaker signed bound (1). The explicit order-two example refutes the extension from general positive even weights, including uniformly small bulk weights. It gives no cofinal obstruction to \(G_-(h)\), and no prime gap estimate is ready for independent acceptance review.
