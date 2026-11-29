# R229 canonical damped factors and their light translate differences

At its own mass budget \(g_*\), the genuine damped activation uniquely minimizes the centered norm, and its swapped factors attain the weak-dual bound. For every nonzero shift, the exact factors have a translate difference of order \(\sqrt n\) in counting \(\ell^1\), even after clipping both at height \(O((1+\|Hu_*\|^2)/\sqrt n)\). A shift that nearly preserves the centered energy must therefore distribute this difference over more than order \(n/(1+\|Hu_*\|^2)\) coordinates. The statement applies when both roots are isolated.

## Canonical mass budget

Use the [R229 brief](../coordination/missions/round-229/canonical-factor-autocorrelation.brief.md) and the [R227 normalization](gpt-damped-trial-audit-227.md#positive-activation-trial-and-mass-one-dual). Let \(p\equiv1\pmod4\) be an eligible prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(r=1/(4T+1)\), \(\delta=(1-r)/(1+r)\), and \(\alpha=(1-\delta^2)/4\). The row group is \(G=\widehat Q\), written additively with root \(0\), and \(\tau_s f(i)=f(i-s)\). Write \(j=\mathbf1/\sqrt n\), \(J=jj^{\mathsf T}\), \(H=I-J\), and \(L_\pm=H\pm\delta K\). The Paley operator \(K\) is real self-adjoint, commutes with all translations, and satisfies \(K^2=H\) and \(Kj=0\). Norms are counting norms.

Let \(w=\delta Ku_*\), \(u_*=\Phi(w)\), \(g_*=\langle j,u_*\rangle/2\), \(h_*=Hu_*\), and \(E=\|h_*\|^2\). Put \(X_*=(u_*+w)/2\), \(Y_*=(u_*-w)/2\). The two factors are even and nonnegative with equal mass \(g_*\) in the \(j\)-normalization, and \(X_*Y_*=e_0\) pointwise. The fixed point gives \(\|u_*\|^2=\|w\|^2+4=\delta^2 E+4\), hence
\[
1-g_*^2=\alpha E,\qquad 0<g_*<1 .                                      \tag{1}
\]
Here \(w\ne0\) because \(\Phi(0)=2e_0\) and \(\|Ke_0\|^2=1-1/n\). In particular \(E>0\) and \(E\le 1/\alpha=O(T)\).

For a feasible trial \(u=2gj+h\) with \(h\perp j\), \(g\le g_*\), take \(X=gj+L_+h/2\), \(Y=gj+L_-h/2\), requiring \(X,Y\ge0\) and \(X(0)Y(0)\ge1\). Since \(L_+L_-=4\alpha H\),
\[
1\le \frac{\langle X,Y_*\rangle+\langle Y,X_*\rangle}{2}
   =gg_*+\alpha\langle h,h_*\rangle .                                  \tag{2}
\]
The lower bound uses the two root terms and their arithmetic–geometric mean. Equations (1)–(2) imply \(\langle h,h_*\rangle\ge E+g_*(g_*-g)/\alpha\), and therefore
\[
\|h\|^2\ge E+\|h-h_*\|^2+\frac{2g_*}{\alpha}(g_*-g).
\]
The feasible \(u_*\) attains \(\sqrt E\) as the centered norm, and equality forces \(h=h_*\) and \(g=g_*\). The argument holds on the full real space, hence on the even subspace as well.

For nonnegative \(f_\pm\) with \(f_+(0)f_-(0)=1\), set \(g_f=\langle j,f_++f_-\rangle/2\) and \(W=L_+f_++L_-f_-\). Root arithmetic–geometric mean gives \(2\le2g_*g_f+\langle h,W\rangle/2\) for all feasible trials. The weak-dual lower bound at this budget is consequently \(4(1-g_*g_f)_+/\|W\|\). For \(W=0\), feasibility implies \(g_*g_f\ge1\) and the bound is zero. Taking \(f_+=Y_*\), \(f_-=X_*\) gives \(g_f=g_*\), \(W=4\alpha h_*\), and exactly \(\sqrt E\). This proves attainment at the canonical mass without an assumption on deficits of the [R228 mass-one optimizers](gpt-actual-dual-translation-228.md).

## Translated cross overlap and root heights

For every \(s\in G\), put \(R(s)=\langle Y_*,\tau_sX_*\rangle\), \(D_s=\|u_*-\tau_su_*\|^2\). Self-adjointness and commutation with \(\tau_s\) cancel \(\langle u_*,\tau_sKu_*\rangle-\langle Ku_*,\tau_su_*\rangle\). Also \(\langle Ku_*,\tau_sKu_*\rangle=\langle h_*,\tau_sh_*\rangle\). Consequently
\[
R(s)=g_*^2+\alpha\langle h_*,\tau_sh_*\rangle
    =\delta^2g_*^2+\alpha\langle u_*,\tau_su_*\rangle
    =1-\frac{\alpha}{2}D_s.                                           \tag{3}
\]
In particular \(\delta^2g_*^2\le R(s)\le1\), with \(R(0)=1\) entirely from the root. A uniform positive lower bound for \(g_*\) follows from the Paley entry bound \(\max_{ij}|K_{ij}|\le\sqrt p/n\). Indeed \(Kw=\delta h_*\) and \(\|w\|_1\le\|u_*\|_1=2g_*\sqrt n\), so at the root
\[
2\delta(1-g_*/\sqrt n)\le (Kw)(0)\le 2\sqrt{p/n}\,g_* .
\]
Thus \(g_*\ge\delta/(\sqrt{p/n}+\delta/\sqrt n)\), and the floor in (3) is bounded below independently of the prime.

Write \(q_X(s)=X_*(s)/X_*(0)\), \(q_Y(s)=Y_*(s)/Y_*(0)\). When \(s\ne0\), the two marked terms in \(R(s)\), at indices \(0\) and \(s\), total \(q_X(s)+q_Y(s)\) by evenness and the reciprocal roots. Their product is zero. At \(s=0\) the one marked term is \(1\). For either factor \(F\in\{X_*,Y_*\}\), this yields
\[
q_F(s)\le R(s)=1-\alpha D_s/2 .                                       \tag{4}
\]
Thus height at least \(1-\epsilon\) relative to the root implies \(D_s\le2\epsilon/\alpha\). At height exactly one the shift preserves \(u_*\). In fact a nonzero shift cannot preserve \(u_*\), since translation commutes with \(K\) and would then preserve both factors, contradicting their disjointness at its translated root.

## Occupancy of the clipped translate difference

The same entry bound gives \(\|w\|_\infty\le2\delta\sqrt{p/n}\,g_*=O(1)\), so \(\|X_*\|_\infty+\|Y_*\|_\infty=O(1)\) and both roots are bounded below by an absolute constant. Write \(d_X=X_*-\tau_sX_*\), \(d_Y=Y_*-\tau_sY_*\) and define
\[
a_\delta=\frac{1+\delta^2}{2\delta},\qquad b_\delta=\frac{1-\delta^2}{2\delta}=O(T^{-1}).
\]
The differences are centered. Applying \(K\) to \(2d_X=(I+\delta K)(u_*-\tau_su_*)\) and its minus counterpart gives the exact equations
\[
Kd_X=a_\delta d_X-b_\delta d_Y,\qquad
-Kd_Y=a_\delta d_Y-b_\delta d_X.                                      \tag{5}
\]
For either factor \(F\) its centered difference has root value \(F(0)(1-q_F(s))\). Evaluating (5) at the root and using the entry bound therefore gives
\[
\frac{\|F-\tau_sF\|_1}{\sqrt n}
\ge\ c\bigl(1-q_F(s)\bigr)-O(T^{-1})                                 \tag{6}
\]
with absolute constants. In particular for **every** \(s\ne0\) there is a factor \(F\) with \(q_F(s)=0\) and \(\|F-\tau_sF\|_1\ge c_0\sqrt n\) for all sufficiently large eligible primes. This conclusion needs no secondary peak.

Choose an absolute constant \(A\) sufficiently large and put \(\lambda=A(E+1)/\sqrt n\). Clip each genuine factor by \(F^\lambda(i)=\min(F(i),\lambda)\), so
\[
\|F-F^\lambda\|_1\le\frac{\|F\|^2}{\lambda}
\le\frac{E+4}{\lambda}\le\frac{4\sqrt n}{A} .                         \tag{7}
\]
Since translation preserves \(\ell^1\), (6)–(7) retain \(\|F^\lambda-\tau_sF^\lambda\|_1\ge c_1\sqrt n\) for the selected factor and every \(s\ne0\). Each coordinate of the difference has magnitude at most \(\lambda\). Hence it moves on at least \(c_1 n/[A(E+1)]\) coordinates, and still has at least \(c_1\sqrt n/2\) of its first norm outside any set of at most \(c_1 n/[2A(E+1)]\) coordinates. Both factors satisfy the same conclusion for all but \(O(E+1)\) shifts. Indeed the proof applies to each factor when \(q_F(s)\le1/2\), and \(q_F(s)>1/2\) can occur at only \(O(\|F\|^2)=O(E+1)\) indices by the root lower bound.

To test the energy scale, for a set of coordinates \(B\) define
\[
M_s(B)=\sum_{F\in\{X_*,Y_*\}}\|\mathbf1_B(F^\lambda-\tau_sF^\lambda)\|_1 .
\]
Clipping is 1-Lipschitz in each coordinate. Since \(K\) is an isometry on the centered space,
\[
\|d_X\|^2+\|d_Y\|^2=\tfrac12(1+\delta^2)D_s,\qquad
M_s(B)^2\le(1+\delta^2)|B|D_s.                                       \tag{8}
\]
Suppose a set \(|B|\le L n/(E+1)\) carries \(M_s(B)\ge \beta\sqrt n\), with \(L,\beta>0\) fixed. Equations (3) and (8) give
\[
1-R(s)\ge\frac{\alpha\beta^2(E+1)}{2(1+\delta^2)L}.                    \tag{9}
\]
Conversely for any nonzero shifts with \(1-R(s)=o(\alpha E)\), every set of at most \(L n/(E+1)\) coordinates captures \(o(\sqrt n)\) of the clipped difference in either factor, uniformly for each fixed \(L\). By (6)–(7), at least one factor still has order \(\sqrt n\) first norm outside every such set. Thus a shift with relative height \(1-o(\alpha E)\) can occur only with this diffuse translate difference. The conditional energy gap (9) and the occupancy statement also apply if both roots are isolated, since their proofs use (5) and exact disjointness.

At \(E\asymp\sqrt T\) the clipping height is of order \(T^{-1}\) and the occupancy scale is \(T^{5/2}\). The unconditional first norm separation gives \(D_s\gtrsim1\) by (8) with \(B=G\), hence \(1-R(s)\gtrsim\alpha\). The additional input for an energy-scale overlap gap would be a prime-uniform bound forcing a positive fraction of a relevant shift difference onto \(O(n/(E+1))\) coordinates. Even such a gap would control the corresponding shift, so a route to the energy bound would still need a reason that a failing family supplies a shift of near-maximal translated overlap. The deductions leave open a failing family with diffuse difference, as well as one whose nonzero shifts all have substantial energy displacement.

## First credited tail

The exact identity (1) retains the target \(E=o(\sqrt T)\), equivalently \(1-g_*^2=o(T^{-1/2})\), through eligible primes. The R227 comparison and R220 D2 transfer then give the original unscaled credited squared bound \(o(n^{7/6})\) at every fixed \(\eta>0\), with \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and positive floor \(1/T\). This is sufficient for the credited tail. The uniform energy estimate and the ordinary theta target remain open. [R227 D2 transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)
