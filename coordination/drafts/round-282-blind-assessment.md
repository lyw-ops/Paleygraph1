**On the genuine critical class, R282 proves a stronger deletion estimate. The signed upper bound remains open.** Fix \(\eta,\varepsilon>0\) and \(0<c_*\le C_*\). Use the actual zero-start cold and warm trajectories at primes \(p\equiv1\bmod4\), with \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\). The decision family has \(H\ge\varepsilon T^{1/4}\). Every asymptotic comparison takes the qualifying-prime limsup at each sufficiently large **fixed** \(M\), followed by the outer limsup as \(M\to\infty\). On this ordering, R282 pays the absolute edge cost of any adaptive \(o(T)\) donor–receiver displacements on the actual lift. It also identifies a necessary signed excess among distinct donors sharing a receiver. Neither text establishes a family realizing that excess.

### The finite charge and the actual lift

The threshold \(\theta=\eta d_0/\sqrt n\) counts \(d_0=b-a_0\), while occupation on \(I=[a_0+1,b)\) counts \(d_0-1\). The exact charge is \(P_M^*=\sum_Sv_i\pi_i\), with \(\pi_i=b_i+\beta_i-d_i^*\ge\beta_i+\theta/4\). This keeps the timed warm payment \(\beta_i\) on its original tests, the deep receivers with their original weights, the signed field \(b_i\), and the signed rectangle \(d_i^*\) only on its actual rows \(r_i\le M\theta\).

Freeze \(t_i\) once on the full physical product-cut rows, before any spatial deletion. The original finite compensation is
\[
 (1-c_M)\mathcal J_M=\mathcal R_M+L_D+E_{\rm cut}
       +\sum_Sv_it_ie_i+c_M(H-\mathcal J_M).
\]
The last term has a plus sign and can take either value sign. Substituting \(t_i(A_i-N_i)+\rho_i=t_i g_i+t_i e_i+b_i+\beta_i\) cancels the signed row defects exactly and gives
\[
 H+P_M^*=\sum_Sv_iJ_i^0+\langle u_0,y\rangle
 +(H-\mathcal J_M)+L_D+E_{\rm cut}
 +\sum_Sv_i(J_i^2-J_i^0-d_i^*).
\]
This explains both the single middle mask \(a=\mathbf1_E m_0\) and the absence of a division by \(1-c_M\). The shallow return, lift error and signed cut error vanish in \(T^{1/4}\) units at fixed \(M\). The gate difference, \(H-\mathcal J_M\), and high and low height prices cost \(O_\eta(M^{-1})\) in prime limsup. Undoing the product cut costs \(O_\eta(1/\ell)\).

At \(\lambda=M^{-2}\log^2(2+M)\), take \(w=\mathbf1_{[0,\lambda]}(B_E)D_E\) on the **even** subspace. The lift uses \(u_E=(I_E-B_E)^{-1}w\) on that window, \(u_C=-A_{CC}^{-1}A_{CE}u_E\), and \(u_L=0\). Its block equations give \((Au)_C=0\) and \((Ku)_E=-w\) exactly. Zero modes and the upper endpoint are included. Empty \(C\) requires no correction, and empty \(E\) gives zero flux. Thus the negative projected overlap becomes the positive mixed pairing \(\langle u,K\operatorname{diag}(a)Kv\rangle\). Centering removes exactly \(\bar a\langle u,Pv\rangle\). With \(G^\circ=K\operatorname{diag}(a-\bar a)K\),
\[
 C_d=\sum_hu_hv_{h+d}G^\circ_{h,h+d},\qquad
 \limsup_p T^{-1/4}\left|H+P_M^*-\sum_d C_d\right|
 \ll_\eta M^{-1}+\frac1{\log(2+M)} .
\]

### What the new estimates prove

- **Fourier pairing.** For \(m=a-\bar a\) and \(b_d(h)=u_hv_{h+d}\), the phase in R282 is correct:
  \[
  C_d=\frac1n\sum_{t\ne0}\overline{\widehat b_d(t)}\,\widehat m(t)
       \left(\frac1n\sum_k s(k)s(k+t)e_n(-kd)\right).
  \]
  Expanding the two kernels forces their frequencies to sum to \(-t\). Evenness gives \(s(k+t)\), and translating the second kernel gives \(e_n(-kd)\). Centering removes \(t=0\). This is an exact joint-frequency representation of each *intact* displacement. It supplies no signed cancellation across the surviving frequencies or between two factors at a common receiver.

- **Coefficient and displacement deletion.** Using the stated complete four-column moment, let \(\delta=\|m\|_{L^2(\mathbb E)}\le\sqrt\kappa\) and \(q=D_0\delta p^{-1/4}\). Testing (3) with the signed excess above \(q\) gives \(\|(|G^\circ_{hi}|-q)_+\|_{F,h\ne i}\le D_0\delta\). Hence the off-diagonal entries above \(2q\) have Frobenius norm at most \(2D_0\delta=o(1)\) at fixed \(M\). The diagonal costs \(O(\kappa)\|u\|\|v\|\). On the remaining entries a graph of donor and receiver degrees \(r,s\) costs at most \(2q\sqrt{rs}\|u\|\|v\|\) in **absolute edges**. Since \(q=O_{\eta,M}(T^{-1})\), this pays the coefficient cut and any adaptive \(o(T)\) whole displacements together, including the requested largest \(\lfloor T^{3/4}/G\rfloor\). It uses the original \(u,v\) without division by \(H\). The optional substitution of \(U^{\rm loc}\) costs \(O_\eta(M^{-1}+1/\log(2+M))\) in normalized prime limsup by testing the intact contraction first and pricing the deletions separately on both inputs.

- **Scope of the obstruction.** A decision-size mixed excess cannot be carried by the discarded edges alone. The small-entry matrix can still have substantial operator norm. R281’s order-one bottom-space self-test uses two copies of a lift, conditional on a nonzero bottom space. Its Hilbert–Schmidt obstruction concerns full displacement-diagonal norms for a nonconstant mask. Neither supplies a sign for the mixed physical pairing or proves persistence along genuine primes.

### The signed estimate that remains

With \(L_{hi}\) the retained entries, \(z_i=\sum_hu_hL_{hi}\), and \(F_{\rm ret}=\sum_Sv_i z_i\), the direct target is
\[
 \limsup_{M\to\infty}\limsup_p
 T^{-1/4}[F_{\rm ret}-P_M^*]_+=0 .
\]
R282 gives a second test with an exact accounting of its slack. Weight positive receiver rows by \(\omega_i=v_i\mathbf1_{z_i>0}/\pi_i\). For each donor separation \(e\), the discarded absolute second-moment contribution is at most \((2q)^2\|u\|^2(4/\theta)\|v\|_1=O_{\eta,M}(T^{-1/4})\). Thus any symmetric \(\Xi\ni0\) of size \(o(\sqrt T)\) costs \(o_{\eta,M}(T^{1/4})\), including all same-donor squares. For the remaining **ordered, signed** cross products this yields
\[
 X_\Xi-P_M^*-\mathcal V
 =2(F_{\rm ret}-P_M^*)+o_{\eta,M}(T^{1/4}),\qquad
 \mathcal V=\sum_Sv_i\left(\frac{([z_i]_+-\pi_i)^2}{\pi_i}
                         +2[-z_i]_+\right)\ge0 .
\]
Consequently a decision-size family must eventually satisfy \(X_\Xi\ge P_M^*+\mathcal V+(\varepsilon/2)T^{1/4}\) at each sufficiently large fixed \(M\). The stronger upper estimate \(T^{-1/4}[X_\Xi-P_M^*]_+\to0\) in the iterated limsup would suffice. Positive excess over \(P_M^*\) alone can be absorbed by \(\mathcal V\). The complete column average gives no independence for the selected receiver weights and the two retained coefficients.

### Transfer and finite evidence

The transfer remains conditional on the original hinge. R273 keeps the negative bulk with ties and without the mark, the same real \(\xi=G^2/T\) on both resolvent legs, the full receiver charge \(D_v\), and the \(O(T^{1/4}/G)\) speed price. The ordinary window \([0,G^3/T)\) retains zero. The marked leg keeps coefficient \(-A_b(0)\), has no marked zero atom, and uses \((G/T,G^2/\sqrt T)\).

R272 keeps its whole signed bracket, both smoothed donors, the original radii and central binomial polynomial, and the \(D_2^*D_2\) output projection. It requires \(m_I\|Y\|=o(T^{1/4})\) for the stated **time power**, or the matching signed smooth activity on \(w'-t_r\). Drift tests \(w-t_r\). The signed prefix returns with plus sign, unpaid increments include exponent zero, and the first rectangle requires its actual signed adjoint prefix and corresponding payments. Under these premises the honest affine defect vanishes and static Abel costs \(O(1+G^2)\). Both exterior Schur legs retain the left Gram cut before coupling, original right cut, both linear marked terms and the marked quadratic, real weight with unit atom, signed phase, diagonal, recentering and signed baseline. The threshold and prefix are paid once through \(H\). The growing-energy branch and ordinary prime theta limit remain open.

The reported finite examples rule out an error-free upper bound on **every finite physical input after the stated whole-displacement deletion**. At \(p=97,\eta=1/200\), deleting \(d=16\) gives excess \(-0.01218865\) at \(M=2\) and \(+0.01565600\) at \(M=4\), with the same orbit, receiver and price. These values precede the illustrative entry cut. The separate diagnostic shows both signs for distinct-donor contributions under its own cutoff. All ten reported rectangle corrections vanish, so the nonempty-rectangle payment rests on the inherited analytic argument. These examples give neither an asymptotic counterexample nor an error estimate for the prime-limsup comparison. This assessment compares only the supplied texts. No checker was rerun, and the texts establish no actual dispatch timing.
