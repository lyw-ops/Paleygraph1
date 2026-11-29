# R227 independent audit of the damped activation trial

The comparison with the damped zero-floor fixed point, the positive activation trial and its exact mass-one dual pass. The trial criterion implies the original first credited tail via R220 D2. Failure of the trial criterion would obstruct this sufficient route. The converse from the credited tail remains open.

The nine hashes in the [exported mission](../coordination/missions/round-227/damped-trial-audit.md) and its [brief](../coordination/missions/round-227/damped-trial-audit.brief.md) match the frozen sources, and the parent R226 coordinator hash also matches. R226's sparse obstruction and dense representation concern the actual fixed-offset opposite row. The trial below uses neither that row nor an uncapped endpoint value. This is a scoped mathematical agent review. The finite outward bounds and floating-point checks reported in the source drafts were not replayed.

## Prescribed width and energy comparison

Use primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and counting norms. Put \(j=\mathbf1/\sqrt n\), \(J=jj^{\mathsf T}\), \(H=I-J\), and \(P_\pm=(H\pm K)/2\), with \(K=K^{\mathsf T}\), \(K^2=H\). Here \(Kj=0\) and \(K\) preserves real even rows. Write \(\Phi_\tau(z)_i=\sqrt{z_i^2+4\omega_i^\tau}\) with \(\omega_0^\tau=1\), \(\omega_i^\tau=\tau/n\) off the root. The prescribed positive floor has \(\tau=1/T\). Denote its orbit by \(z_t^\tau\) and write \(z_t=z_t^0\), \(\Phi=\Phi_0\); both start at zero and use \(G_\tau(z)=(z+K\Phi_\tau(z))/2\).

At \(r=1/(b+1)\), set
\[
\delta=\frac{1-r}{1+r}=\frac b{b+2},\qquad c=\frac{r}{1-r}=\frac1b .
\]
The map \(\delta K\Phi\) is a contraction and its unique fixed point \(w\) is centered and even. The map \(G_0\) is nonexpansive and \(G_0(w)=(1+c)w\). Induction gives \(\|z_t-w\|\le(1+tc)\|w\|\). In particular \(M=\max_{0\le t\le b}\|z_t\|\le3\|w\|\).

For the reverse direction, expand \(\|z_{t+1}-(1+c)w\|^2\le\|z_t-w\|^2\) before summing on \([a,b)\). With \(\bar z^+=d^{-1}\sum_{t=a}^{b-1}z_{t+1}\),
\[
2dc\langle w,\bar z^+\rangle
\ \ge\ \left[d(2c+c^2)-(1+ac)^2\right]\|w\|^2+\|z_b-w\|^2 .
\]
The bracket is \(1-4a/b+(b-a-a^2)/b^2\). Since \(T\ge2\), \(a/T\le1/2\) and \(b-a-a^2>0\), so it is at least \(1/2\). It tends to one and \(dc\to1\). Thus \(\|\bar z^+\|\ge(1/2-o(1))\|w\|\), with a lower bound of \(\|w\|/4\) for the full range. This gives a reverse comparison for the delayed mean and for \(M\).

For either floor the exact energy identity is
\[
\|z_{t+1}^\tau\|^2-\|z_t^\tau\|^2+
\|z_{t+1}^\tau-z_t^\tau\|^2
=2(1+(1-1/n)\tau-g_t^2),\qquad
g_t=\langle j,\Phi_\tau(z_t^\tau)\rangle/2 .
\]
It follows from \(2z_{t+1}^\tau-z_t^\tau=K\Phi_\tau(z_t^\tau)\) by squaring and using \(\|Kf\|^2=\|Hf\|^2\). At zero floor it gives \(\|z_t\|^2\le2t\). The exact averaged recursion yields \(K\overline{\Phi(z_t)}=\bar z^++(z_b-z_a)/d\), where bars use \(a\le t<b\). The last term has norm \(O(T^{-1/2})\). The R220 cross-floor estimate \(\|z_t^\tau-z_t\|^2\le2t\tau(1-1/n)\), followed by the reverse triangle inequality for the two-dimensional norms \(\sqrt{z_i^2+4\omega_i}\), gives
\[
\|\Phi_\tau(z_t^\tau)-\Phi(z_t)\|^2\le2(t+2)\tau(1-1/n).
\]
Thus the positive-floor centered mean differs from the zero-floor one by \(O(1)\) in norm. The following are equivalent as \(p\to\infty\) through eligible primes:
\[
\|w\|^2=o(\sqrt T),\qquad M^2=o(\sqrt T),\qquad
\left\|H\,\overline{\Phi_\tau(z_t^\tau)}\right\|^2=o(\sqrt T).
\]
Omitting the root from the last statistic also preserves this equivalence. The energy identity gives \(\sum_{t<b}g_t^2\le (1+(1-1/n)\tau)b\), and the Paley entry bound gives \(\left|(K\Phi_\tau(z_t^\tau))_0\right|\le2\sqrt{p/n}\,g_t\). The root recursion is a convolution with nonnegative weights of first norm at most one. It follows that \(\sum_{t<b}|z_t^\tau(0)|^2=O(b)\) and the delayed mean root activation is \(O(1)\). Replacing the root entry of the mean by zero before applying \(H\) then costs \(O(1)\) in norm. [Damped comparison](../coordination/roadmaps/delayed-window-damped-energy.md) · [R220 cross-floor audit](gpt-isolated-audit-220.md#a-the-r219-audits-section-e)

## Positive activation trial and mass-one dual

Set \(\alpha=(1-\delta^2)/4=r/(1+r)^2\). Put \(u_*=\Phi(w)\), \(g_*=\langle j,u_*\rangle/2\), and \(X_*=(u_*+w)/2,\ Y_*=(u_*-w)/2\). Then \(X_*,Y_*\ge0\), their root product is one, and
\[
1-g_*^2=\alpha\|Hu_*\|^2=\frac{r}{(1-r)^2}\|w\|^2 .
\]
This follows by subtracting \(4g_*^2=\|Ju_*\|^2\) from \(\|u_*\|^2=\|w\|^2+4\) and using \(\|w\|^2=\delta^2\|Hu_*\|^2\). Also \(w\ne0\) since \(\Phi(0)=2e_0\) and \(\|Ke_0\|^2=1-1/n>0\). Hence \(0<g_*<1\).

For a real even trial \(u\) write \(X=(u+\delta Ku)/2,\ Y=(u-\delta Ku)/2,\ g=\langle j,u\rangle/2\). Their means agree and \(Y=(J+rP_++r^{-1}P_-)X\). The conditions \(X,Y\ge0,\ X_0Y_0\ge1,\ g\le1\) are convex, equivalently \(u\ge\Phi(\delta Ku)\) and \(g\le1\). Adding \(2(1-g)j\) to \(u\) makes \(g=1\), increases \(X,Y\) and preserves \(Hu\). At mass one the feasible set is closed and bounded because \(u=X+Y\ge0\) and \(\langle j,u\rangle=2\). It contains \(u_*+2(1-g_*)j\).

The crossed pairing is exactly
\[
\frac{\langle X,Y_*\rangle+\langle Y,X_*\rangle}{2}
=gg_*+\alpha\langle Hu,Hu_*\rangle .
\]
The bulk terms are nonnegative and the root terms give a lower bound of \(\sqrt{X_0Y_0}\ge1\). Thus \(1-g_*\le\alpha\|Hu\|\|Hu_*\|\). With the scalar identity this yields \(\|Hu_*\|\le(1+g_*)\|Hu\|\). If \(C\) is the mass-one minimum of \(\|Hu\|\), then
\[
\frac{\|w\|}{\delta(1+g_*)}\ \le\ C\ \le\ \frac{\|w\|}{\delta}.
\]
In particular \(C^2=o(\sqrt T)\) is equivalent to the damped energy criterion, and \(1-g_*^2=o(T^{-1/2})\) is another exact formulation at this width.

For nonnegative even rows \(f_\pm\) with \(f_{+,0}f_{-,0}=1\), put \(\mu_\pm=\langle j,f_\pm\rangle\), \(g_f=(\mu_++\mu_-)/2\) and \(W=(H+\delta K)f_++(H-\delta K)f_-\). The exact formula is
\[
C=\max_{f_\pm}\frac{4(1-g_f)_+}{\|W\|}.
\]
A zero denominator contributes zero. In fact for a feasible mass-one \(u=2j+h\), the root arithmetic–geometric mean gives \(2\le\langle X,f_+\rangle+\langle Y,f_-\rangle=2g_f+\langle h,W\rangle/2\). This also proves \(g_f\ge1\) for \(W=0\).

To check equality, minimize \(\|h\|^2/2\) in the even centered space. The minimizer has \(h\ne0\) since \(2j\) gives root product \(1/n\). Strict feasibility follows from \(u_*/g_*\), whose root product exceeds one, by mixing in a sufficiently small positive fraction of \(2j\). Every feasible point has both root entries positive. The constraint \(1-\sqrt{X_0Y_0}\le0\) is convex and differentiable on that open root domain. It is active at the minimizer, since with slack the segment toward \(h=0\) improves the objective. Its multiplier \(\lambda\) is positive, since stationarity with only bulk multipliers would make this point optimal for the bulk-only constraints, where \(h=0\) is feasible.

In the stationary equation, scale the bulk multipliers by \(2/\lambda\) and take \(f_{+,0}=1/X_0,\ f_{-,0}=1/Y_0\). The factors in the root derivative are \(1/(2X_0),1/(2Y_0)\), and the maps \(h\mapsto X,Y\) each supply another \(1/2\). This gives exactly \(h=\lambda W/4\). The bulk multiplier rows can be averaged under reversal, which preserves this equation. Complementarity gives \(\langle X,f_+\rangle+\langle Y,f_-\rangle=2\), with each root term one. This realizes the stated maximum. As a separate sign and scale check, \(f_+=Y_*,\ f_-=X_*\) gives \(W=(1-\delta^2)Hu_*\), \(g_f=g_*\), and the ratio \(\|Hu_*\|/(1+g_*)\).

The draft's bulk-violation bound also follows from the same crossed pairing. If \(m_i\ge\max(-X_i,-Y_i,0)\) off root and \(m_0\ge0\), with \(X_0,Y_0\ge0\), normalize \(u,m\) together to \(g+\langle j,m\rangle=1\) when the original sum is positive. With \(S=\|Hu_*\|\), \(L=\|Hu+Hm/(2\alpha)\|\), \(d_0=(1-\sqrt{X_0Y_0})_+\), the crossed pairing gives \(S^2/2\le LS+d_0/\alpha\). This yields the displayed outward bracket \(\|w\|^2\le\delta^2(L+\sqrt{L^2+2d_0/\alpha})^2\) in the source. The factor \(1/(2\alpha)\) is required. The exact Abel construction uses \(\lambda_t=r(1-r)^t\). The identities \(2\delta\lambda_{t-1}-\delta\lambda_t=\lambda_t\) for \(t\ge1\) and \(z_0=0\) give \(\delta K\sum_t\lambda_t\Phi(z_t)=\sum_t\lambda_t z_t\); Jensen gives positivity and the energy identity summed against decreasing \(\lambda_t\) gives \(g\le1\). This produces a feasible trial whose centered norm is at most \(2M/\delta\), since nonexpansiveness yields \(\|z_t\|\le(1+t/b)M\) and \(\sum_t t\lambda_t=b\). It supplies no uniform improvement on the energy criterion. [Activation trial and finite checks](../coordination/roadmaps/delayed-window-activation-majorant.md)

## Paired obstructions and one arithmetic test

For a dual pair with \(g_f<1\) write \(\Delta=1-g_f\) and use the direct sum of the plus and minus sectors:
\[
A=(P_+f_-,P_-f_+),\quad B=(P_+f_+,P_-f_-),\quad
V=\|A\|,\quad F=\|B\| .
\]
The vector \(W/(1+\delta)\) is \(B+rA\) in this direct sum. The cross term has a fixed sign and an exact expression:
\[
\mathcal L=\langle A,B\rangle
=1-g_f^2+\tfrac14(\mu_+-\mu_-)^2+\sum_{i\ne0}f_{+,i}f_{-,i}>0 .
\]
The equality uses the reciprocal roots and subtracts the constant-sector pairing \(\mu_+\mu_-\). Consequently
\[
\frac{\|W\|^2}{(1+\delta)^2}=F^2+r^2V^2+2r\mathcal L,\qquad
\mathcal L+rV^2\le\frac{\|W\|V}{1+\delta}.
\]
The second inequality contains (4b) of the trial draft. The exact square shows that the two sector terms cannot produce net cancellation. It strengthens the factor-two estimate for the individual forbidden components in the coset draft to \(F\le\|W\|/(1+\delta)\). The triangle inequality gives the complementary bound \(\|W\|\le(1+\delta)(F+rV)\).

Failure of \(C=o(T^{1/4})\) occurs exactly when some cofinal prime subsequence has admissible pairs with \(\Delta>0\), \(F=O(\Delta T^{-1/4})\) and \(rV=O(\Delta T^{-1/4})\). The norm identity proves both directions, and the maximum is attained. In such a family,
\[
T^{1/4}\ll V\ll \Delta T^{3/4},\qquad
\Delta\gg T^{-1/2},\qquad
T^{-3/4}\ll F\ll\Delta T^{-1/4}.
\]
Indeed \(FV\ge\mathcal L\ge\Delta\), and the damping bounds \(V\) from above. In the critical deficit branch \(\Delta=O(T^{-1/2})\), the displayed upper and lower bounds match. Moreover \((\mu_+-\mu_-)^2/4+\sum_{i\ne0}f_{+,i}f_{-,i}\le FV=O(\Delta)\) in that branch. For larger deficits the estimate reads \(O(\Delta^2\sqrt T)\). The Paley entry bound applied to \(f=Jf+\sigma Kf+2P_{-\sigma}f\) for each nominal sign gives \(\|f\|_\infty\le(1+\sqrt p)\mu_f/\sqrt n+2F\). Thus both rows have bounded entries and their masses \(\mu_\pm\) are bounded below on a failing sequence, by \(F=o(1)\) and the reciprocal roots. These restrictions hold even for pairs with dispersed mass. [Archived coset and translated-overlap bounds](../coordination/roadmaps/delayed-window-dual-cosets.md)

One prospective arithmetic test uses the joint overlap over all translations in \(G=\widehat Q\), where \(Q\) is the group of nonzero squares. For \(s\in G\) let \(R(s)=\sum_i f_{+,i}f_{-,i+s}\), and use the unitary Fourier transform on \(G\). The mean is \(\mu_+\mu_-\), and
\[
\begin{aligned}
R(0)-\mu_+\mu_-&=\mathcal L,\\
\left(\frac1n\sum_s|R(s)-\mu_+\mu_-|^2\right)^{1/2}
&=\left(\sum_{a\ne1}|\widehat f_+(a)\widehat f_-(a)|^2\right)^{1/2}
\le\max(\mu_+,\mu_-)\,F .
\end{aligned}
\]
The last inequality uses one forbidden factor at every nonidentity position and positivity for the other factor's amplitude. In particular, the root overlap in a failing family would exceed its centered shift RMS by a factor \(\gg T^{1/4}\). Test whether that ratio is \(o(T^{1/4})\) uniformly for admissible pairs in the following range, for each fixed \(0<\epsilon<1\):
\[
\mu_\pm\ge\epsilon,\qquad \Delta\ge\epsilon T^{-1/2},\qquad
\epsilon T^{1/4}\le V\le \epsilon^{-1}\Delta T^{3/4},\qquad F\le\epsilon^{-1}T^{-1/4}.
\]
Every failing family eventually lies in this range for some fixed \(\epsilon\). A uniform bound would give the positive trial criterion. A cofinal family with a large ratio would defeat this particular bound and would obstruct the trial only if it also meets the paired residual bounds above. This statistic uses the Fourier products and the overlap of the two rows across shifts, which a near-optimal endpoint value alone does not control. The uniform arithmetic bound remains a proposal.

## Transfer to the original first credited tail

Use D2 in the scope of R220 Section E, with the same \(a,b,d,\tau\) and units \(y=\sqrt n\,z\). In the bulk it gives
\[
E_i-U_i=\frac{x_i-C_i}{d}+e_i,\quad
x_i=(-\sqrt n\, z_b(i))_+,\quad
C_i=|\sqrt n\,z_a(i)|+\sum_{a<t<b}\sqrt n\,A_{+,t}^\tau(i)\ge0,\quad
\|e\|=O(n^{1/6}\log(2+T))=o(n^{1/4}),
\]
where \(A_{+,t}^\tau=(\Phi_\tau(z_t^\tau)+z_t^\tau)/2\) and the root is eventually harmless. Here \(E-U=-R_+\) in R220 notation. For each fixed \(\eta>0\), the 1-Lipschitz hinge gives
\[
\| (E-U-\eta)_+\|
\le \frac{\|(x-\eta d)_+\|_{\rm bulk}}{d}+\|e\|
\le \frac{\sqrt n\,\|z_b\|}{d}+o(n^{1/4}).
\]
The trial bound gives \(n\|z_b\|^2=o(n\sqrt T)=o(n^{7/6})\), while \(d^2\sqrt n\sim16n^{7/6}\). Squaring the bound proves the first credited sum \(o(\sqrt n)\) with the same fixed \(\eta\).

Keeping \(C_i\) instead of dropping it shows, by the same norm error, the equivalence of the credited tail with the bulk bound \(\sum_{i\ne0}(x_i-C_i-\eta d)_+^2=o(n^{7/6})\) for every fixed \(\eta>0\). This is the exact D2 reduction for the credited estimate. The uncredited hinge and the energy and trial criteria are sufficient; their necessity is unresolved. The uniform trial and credited estimates, the separate R226 static construction, and the theta target remain open. The ordered Jacobi estimate was outside the audit. [R220 D2 scope and credited estimate](gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate) · [R226 scope](round-226-acceptance.json)
