# Remove the physical velocity directions from the endpoint correction

Work on the genuine R294 decision family and the original two zero starts, lag windows, receiver, spatial Gram and complete warm price. Write \(N=T^{1/4}\) and \(G=\log(2+T)\). Take the qualifying-prime limsup at fixed sufficiently large \(M\) before the outer limit. This calculation removes explicit physical row-space components and a second Gram tail from the rank-two part of the first gate. It awaits independent review. [Original comparison](../../research/gpt-independent-audit-294.md) · [Physical pivot bound](round-295-joint-cold-sign-gram-correction-cut.md)

At a genuine injection, retain the cold state \(x=x_j\), its projected state \(z=Px\), and the original test \(w=Pf_j\). As before \(P\) projects perpendicular to \(\mathbf1,p_0,q_0\), \(D\) is the actual bulk sign with minus at ties and at the mark, \(B=(K-D)|_{\operatorname{ran}P}\), and \(B^*B=4\mathcal G\) is the sum of the two sign Gram operators multiplied by four. Write \(\sigma=T^{-3/8}G^2\) early and \(\sigma=T^{-1/2}G^2\) late. Put
\[
 W=(B^*B+\sigma^2 I)^{-1},\qquad \mathscr R=(BB^*+\sigma^2 I)^{-1},\qquad E=(j_0,\widehat q),\quad U=-B^*E,\quad S=\sigma^2 E^*\mathscr R E .
\]
The constant and normalized mark column in \(E\) are the same as in the preceding note. Define \(F=\mathscr R^{1/2}B\), \(V_\sigma=\sigma\mathscr R^{1/2} E S^{-1/2}\). Then \(\|F\|\le1\), \(V_\sigma^*V_\sigma=I_2\), and \(F^*V_\sigma=-\sigma WU S^{-1/2}\). The signed endpoint contribution of the correction operator is
\[
 \langle w,\mathcal C z\rangle,
 \qquad \mathcal C=\sigma^2 W U S^{-1}U^* W=F^*V_\sigma V_\sigma^*F.      \tag{1}
\]

## Remove a physical row subspace by the actual cold speed

Let \(A=(\phi^0(x)-x)/2\), \(C=(\phi^0(x)+x)/2\) and \(Y=(A,C)\), with the genuine marked weight. As proved in the pivot calculation, \(B^*A=2Q_+\delta\), \(B^*C=2Q_-\delta\), where \(\delta=x_{j+1}-x_j\) and \(Q_\pm\) are the two sectors on \(\operatorname{ran}P\). In particular \(B^*x=-2KP\delta\). The identities use the exact cold step and the two expressions for its positive and negative activation.

At a nonzero endpoint choose physical columns \(Y_*\) by the following rule. If the least singular value of \(Y\) is at least \(\|x\|/G\), take \(Y_*=Y\). Otherwise take the single column \(Y_*=x\). Both choices retain the actual direction \(x\) and give full column rank. Let \(\Pi\) be the orthogonal projection onto \(\operatorname{ran}(\mathscr R^{-1/2}Y_*)\) in row space. For any \(y\) in the span of \(Y_*\),
\[
 \|B^*y\|\le\frac{2G\|\delta\|}{\|x\|}\|y\|.
\]
For two columns this uses orthogonality of \(B^*A\) and \(B^*C\) and the singular value test. For the single column one can omit \(G\). Since \(\|\mathscr R^{-1/2}y\|^2=\|B^*y\|^2+\sigma^2\|y\|^2\), it follows that
\[
 \|\Pi F\|=\|F^*\Pi\|\le\frac{2G\|\delta\|}{\sigma\|x\|}.             \tag{2}
\]
If \(x=0\), the endpoint work is identically zero and can simply be omitted.

Define the remaining positive semidefinite correction \(\mathcal C_*=F^*(I-\Pi)V_\sigma V_\sigma^*(I-\Pi)F\). Expanding the difference with (1) and using \(\|F\|,\|V_\sigma\|,\|I-\Pi\|\le1\) gives \(\|\mathcal C-\mathcal C_*\|\le2\|\Pi F\|\). Pairing with \(w,z\) and using \(\|z\|\le\|x\|\) gives
\[
 |\langle w,(\mathcal C-\mathcal C_*)z\rangle|\le\frac{4G\|\delta\|}{\sigma}\|w\|.             \tag{3}
\]
The genuine endpoint speeds give \(\|\delta\|/\sigma=O(N/G^2)\) at both kinds of injection. Thus the physical row subtraction costs \(O_M(N/G)\) for the actual signed sum, including both sides of the correction. This bound also holds when the test and state in (3) have first been contracted separately by any linear operators of norm at most one. [Endpoint scales](round-295-joint-cold-endpoint-spectral-cut.md)

No physical row-space inverse square root is needed for the signed evaluation. Set \(M_*=Y_*^*\mathscr R^{-1}Y_*\) and
\[
 \widetilde U=WU+B^*Y_*M_*^{-1}Y_*^*E.
\]
The matrix \(M_*\) is positive definite by the column choice. Because \(F^*\Pi V_\sigma=\sigma B^*Y_* M_*^{-1}Y_*^*E S^{-1/2}\), the remaining correction is exactly
\[
 \mathcal C_*=\sigma^2\widetilde U S^{-1}\widetilde U^*.                \tag{4}
\]
Its norm is at most \(\|S^{-1/2}\Delta S^{-1/2}\|\), where
\[\Delta=S-\sigma^2 E^*Y_*M_*^{-1}Y_*^*E\succeq0.\]
Indeed \(V_\sigma^*(I-\Pi)V_\sigma=S^{-1/2}\Delta S^{-1/2}\). This measures the part of the pivot outside the actual cold row directions. A sufficient further estimate is \(\sum_j\|w_j\|\|z_j\|\|S_j^{-1/2}\Delta_j S_j^{-1/2}\|=o_M(N)\). The calculation does not assume or establish this estimate.

## Keep only an annulus on the original correction legs

In the spectrum of \(4\mathcal G\), set
\[
 \ell=\frac{\sigma^2}{N^2G^2},\qquad \kappa=\sigma^2N^2G^2,
 \qquad J=\mathbf1_{[\ell,\kappa]}(4\mathcal G).
\]
The lower endpoint is \(T^{-5/4}G^2\) early and \(T^{-3/2}G^2\) late. The upper endpoint is the earlier cutoff \(T^{-1/4}G^6\) or \(T^{-1/2}G^6\), respectively. The high-tail bound uses \(UU^*\preceq4\mathcal G\) and the physical pivot bound \(\|S^{-1/2}\|\ll N/|\xi_j|\). The same estimates give the new low-tail bound
\[
 \|\mathbf1_{[0,\ell)}(4\mathcal G)WU\|\le\frac{\sqrt\ell}{\sigma^2},
 \qquad
 \|\mathbf1_{[0,\ell)}(4\mathcal G)F^*V_\sigma\|\ll\frac{N\sqrt\ell}{\sigma |\xi_j|}=O(1/G).
\]
Together the two tails cost \(\|\mathcal C-J\mathcal C J\|=O(G^{-1})\). The same bounds hold for the smooth annular filter \(J=(4\mathcal G)(4\mathcal G+\ell I)^{-1}\kappa(4\mathcal G+\kappa I)^{-1}\). On the low side its multiplier error gives the factor \(\ell\sqrt\lambda/((\lambda+\ell)(\lambda+\sigma^2))\le\sqrt\ell/(2\sigma^2)\), and the high side uses \(\sqrt\lambda/(\lambda+\kappa)\le1/(2\sqrt\kappa)\).

First apply this annular approximation to the original correction on both legs. Then apply (3) with \(Jw,Jz\). This changes the original correction, at two-sided cost \(O_M(N/G)\) for the signed sum of the injections, to
\[
 \boxed{\displaystyle\sum_j \sigma_j^2(\widetilde U_j^*J_j w_j)^* S_j^{-1}(\widetilde U_j^*J_j z_j).}           \tag{5}
\]
In (5), \(J_j\) is the annular Gram filter just defined. The smaller cutoffs for the base Gram terms, both pivot entries, and the original net budget \(\Theta+V-e_J[\tau]\) are used as before. The remaining first-gate requirement is the signed upper bound for this residual correction together with the base terms against that budget. [Base Gram terms and budget](round-295-joint-cold-sign-grams.md)

## Finite replay

On the enlarged \(p=181\), \(m=18\) physical fixture with its earlier illustrative endpoint shifts, use smooth annular cuts \(\ell=1/1024\) and \(\kappa=1/4\). The three nonzero cold states satisfy the two-column criterion. The script also checks the single-column formula at the late injection. The original rank-two work is \(-0.00022708167189\). The annular row-subtracted work is \(+0.00117679338432\), with signed Gram tail \(-0.00005336206402\) and signed physical tail \(-0.00135051299219\). At 1024-bit Arb precision the checker verifies the row-space and velocity identities, both positive pivot deficits and the reconstructed signed total with residuals below \(10^{-50}\). The finite removed terms retain their signs. The asymptotic bounds use the physical endpoint speed and scales stated above. [Replay script](round-295-joint-cold-gram-correction-row-subtraction-check.py)
