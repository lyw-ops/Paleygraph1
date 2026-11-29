# Opposite root-column signs obstruct completion on a true trajectory

Coordinator calculation for R257, awaiting independent review. Keep the time window, cold and warm floors, zero starts, exact same-threshold receiver, and actual warm adjoint of R256. This is an abstract centered reflection at \(n=2m^2\), \(m\) a power of two. It gives an obstruction to deriving the completed-mask saving from the common reflection hypotheses. The corresponding full signed inside still has a saving.

## Reflection, entry bound, and genuine forward rows

Use the tilted R256 reflection and its invariant five-cell space with \(V,L,R,W\), \(A'=A\setminus\{0\}\), and \(B_1\) as in the investigator's report. In particular \(\kappa=-3/5\) and \(\theta=1/T\). Split \(B_1\) evenly into \(B_+,B_-\). Let \(D=(1_{B_+}-1_{B_-})/\sqrt m\). Choose a balanced split with \(\|(I-K)D/2\|\gg1\) and change the eigenvalue of its unit negative component from minus to plus. Such a split exists by averaging: \(\mathbf E\langle D,KD\rangle= m^{-1}\sum_{i\in B_1}K_{ii}-[m(m-1)]^{-1}\sum_{i\ne j\in B_1}K_{ij}=O(m^{-1})\). The changed vector is centered and off the old cell space. Both \(D\) and \(KD\) have entries \(O(m^{-1/2})\), by \(\|D\|_1=\sqrt m\) and flatness, so the rank-one change has entries \(O(m^{-1})\). It fixes the old operator on its cell space and gives \(KD=D\) on the enlarged space.

Use \(\gamma=4/5\), \(\xi=-\gamma/\sqrt m\), \(R'=\cos\xi R+\sin\xi D\), \(D'=\cos\xi D-\sin\xi R\). Swap \(R',W\) and take \(D'\) in the positive sector, leaving the \(V,L\) block intact. In the orthonormal cell variables the new operator is
\[
 K'=\cos\theta(VV^*-LL^*)-\sin\theta(VL^*+LV^*)
      +R'W^*+WR'^*+D'D'^* .
\]
This formula specifies the six-cell restriction; use the post-rank-change restriction on its orthogonal complement. The new reflection has \(K'^2=P\), \(K'\mathbf1=0\), and entries \(O(m^{-1})\). The new \(D R^*\) or \(R D^*\) coefficients are \(O(|\xi|)\), and \(RR^*\) costs \(O(\xi^2)\). All other products satisfy the old bound since \(D=O(m^{-1/2})\) and \(W=O(m^{-1})\) pointwise. Its root column has the two limits
\[
 m k_{B_+}\longrightarrow\kappa+\gamma=.2,\qquad
 m k_{B_-}\longrightarrow\kappa-\gamma=-1.4 .
\]
Indeed \(D(0)=W(0)=0\), \(R(0)\to1\), and the perturbation on either half at its root-column entry is \(-\sin\xi\cos\xi D(i)R(0)+o(m^{-1})\). This time its size is \(1/m\), at the same scale as the old root column.

All actual iterates are constant on the six cells. For either floor let \(X_t=mz_t(A')\), \(Y_{\pm,t}=mz_t(B_\pm)\), \(Y_t=(Y_{+,t}+Y_{-,t})/2\), and \(e_t=(Y_{+,t}-Y_{-,t})/2\). Set \(A_*=(2-\sqrt2)/2\) and \(B_*=(\sqrt2+2\kappa)/2\). Uniformly after the initial \(O(\log(2+T))\) times, the forward equations are
\[
 X_{t+1}=X_t^++A_*-\frac{|Y_{+,t}|+|Y_{-,t}|}{4T}+o(1),
\qquad
 Y_{\pm,t+1}=\frac{Y_{\pm,t}-|Y_{\mp,t}|}{2}
    +B_*-\frac{|X_t|}{2T}\pm\gamma+o(1).                 \tag{1}
\]
Here are the estimates giving (1). The midpoint bound \(\|z_t\|+\|\phi_t\|=O(\sqrt T)\) makes pointwise values on the small bulk cells \(O(\sqrt{T/m})\). Centering gives a common exterior midpoint \(\ell_t\) with \(m|\ell_t|=O(\sqrt{T/m})\), and evenness and Lipschitz continuity of the activation yield \(\langle W,\phi_t\rangle=o(1)\). At the root, \(V(0),L(0),D'(0)=O(m^{-1/2})\) and \(W(0)=0\), so \(z_t(0)=o(1)\). Thus \(\langle R,\phi_t\rangle=2+o(1)\) and \(\langle R',\phi_t\rangle=2+o(1)\), the latter by \(|\xi|\|\phi_t\|=o(1)\). The exact exterior coefficient recurrence in \(W\) gives \(m\phi_t(E_\pm)=\sqrt2+o(1)\) after the initial logarithmic times, and bounded values throughout.

Direct cell sums then give the R256 \(V,L\) equations with \(m\phi_t(B_1)\) replaced by the mean of the two new activation values. The extra difference coefficient is determined by
\[
 \langle D,K'\phi_t\rangle
 =\cos^2\xi\,\langle D,\phi_t\rangle+
 \sin\xi\bigl(\langle W,\phi_t\rangle-\cos\xi\langle R,\phi_t\rangle\bigr).
\]
Multiplying the forcing by \(\sqrt m/2\) in the \(e_{t+1}\) update gives \(\gamma+o(1)\). The \(O(\xi^2)\) change on the \(D\) component costs \(O(\sqrt{T/m})\) on the \(Y\) scale. The remaining rotation error on \(A'\) and the mean of \(B_1\) is \(o(1)\), from \(R(A'),R(B_1)=O(m^{-1})\) and \(|\xi|\|\phi_t\|=o(1)\). The warm width on these coordinates times \(m\) is \(\sqrt{2/T}\); replacing the smoothed values by absolute values costs \(O(T^{-1/2})\). These estimates yield (1). Before the logarithmic start the same rows have bounded forcing in place of \(A_*,B_*\).

The unforced first map in (1) is \(X\mapsto X_+\), and on the half pair the unforced map is \((u,v)\mapsto ((u-|v|)/2,(v-|u|)/2)\). Both maps are nonexpansive, and the coupling in (1) is bounded by \(O((|X|+|u|+|v|)/T)\). Thus discrete Gronwall gives \(|X_t|+|Y_{+,t}|+|Y_{-,t}|=O(T)\), with \(O(\log T)\) over the initial logarithmic interval. The two-component unforced map contracts distance to the nonpositive diagonal by at least the factor \(1/\sqrt2\). In coordinates \(Y=(u+v)/2,\ e=(u-v)/2\), this distance is proportional to \((Y_+^2+e^2)^{1/2}\). For \(Y\le-|e|\) the distance becomes zero, for \(Y\ge|e|\) the new distance is \(|e|\), and for \(|Y|<|e|\) it is \((|e|+Y)/2\). All three satisfy the claimed contraction. Bounded forcing thus gives \(|e_t|+Y_t^+=O(1)\) throughout. The forward bound and bounded exterior coefficient give cold energy \(E_b=O(1+T^2/m)=O(\sqrt T)\).

## Limiting receiver and mixed-sign plateau

In the scaled variables \(x=X/T\), \(y=Y/T\), (1) converges to the R256 reflected differential equation on \(x\ge0,y\le0\) with field \((A_*-|y|/2,B_*-|x|/2)\). For an explicit justification, on the \(Y\) row the nonnegative correction being subtracted is \((Y_+^++Y_-^+)/2=O(1)\), supported on \(Y\ge-C\). On the \(X\) row the added correction \((-X)^+\) is bounded by (1) and is supported where \(X\le0\), with \(|X|\) then bounded. The piecewise linear scaled states and the cumulative corrections are uniformly Lipschitz on the macroscopic time scale. Every subsequential limit solves the stated reflected equation, with each correction supported on its boundary. Normal reflection gives nonpositive contributions to the differential inequality for the squared distance between two solutions, so Lipschitz continuity of the field and Gronwall give uniqueness. The explicit solution is R256 equation (7), with \(s_0=2B_*/A_*\), \(y(4)=-.62296955\ldots\). The log-size initial interval vanishes in this argument.

On any fixed compact subinterval of \(0<s<s_0\), write \(c(s)=B_*-A_*s/2>0\). Then the true microscopic warm pair converges uniformly there to
\[
 (Y_{+,t},Y_{-,t})=(2c(t/T),-2\gamma)+o(1).              \tag{2}
\]
The cold pair obeys the same limit. To justify tracking, work on a slightly larger compact subinterval on which \(c\) is bounded away from zero. If \(Y\) is below a negative fixed threshold the pair is negative by the \(O(1)\) difference bound, and \(Y\) advances by at least a fixed amount per step. Since \(Y/T=o(1)\), it enters a bounded region after \(o(T)\) steps and stays bounded there by (1). The frozen map \(G_c(u,v)=((u-|v|)/2+c+\gamma,(v-|u|)/2+c-\gamma)\) is a midpoint of identity and a nonexpansive map. It has unique fixed point \((2c,-2\gamma)\) for \(c,\gamma>0\), by checking the two mixed signs and the two equal-sign cases. The midpoint identity gives \(\|G_c x-x_c\|^2+\|G_c x-x\|^2\le\|x-x_c\|^2\). On bounded sets and for \(c\) in a compact positive interval, the residual \(\|G_c x-x\|\) is uniformly positive away from any fixed neighborhood of its unique fixed point. Thus a bounded number of steps, uniformly in the parameters, suffices to reach any fixed accuracy. On such windows the true forcing differs from its frozen value by \(o(1)\), using the macroscopic convergence and the continuity of \(c\). This proves (2) on the smaller compact interval.

Both bulk positive parts are uniformly \(O(1)\) in the \(Y\) scale. On compact subintervals after \(s_0\), both cold and warm states are strictly negative in the macroscopic scale. Therefore the two warm positive occupations satisfy \(mF(B_+)/T\to2L_F=.07833476\ldots\) and \(mF(B_-)/T\to0\), by Riemann summation and removal of arbitrarily short time intervals at the endpoints. The two cold endpoints satisfy \(m z_b^0(B_\pm)/T\to y(4)\), and \(m|z_a^0(B_\pm)|/T\to0\). The original threshold at \(\eta=.005\) is strictly smaller than the remaining gap on both halves, while the cold \(A'\) endpoint is positive and the exterior is \(O(m^{-1})\). Hence the exact receiver is \(S=B_+\cup B_-\) for all sufficiently large \(m\), with \(H\asymp T^{1/4}\).

## Any completion retains critical energy, while the real adjoint pays the inside

On a fixed nonempty interior interval in \(s\in(0,s_0)\), \(\sqrt n A_+(B_+)\to2\sqrt2 c(s)>0\) and \(\sqrt n A_+(B_-)\to0\) by (2). Also the marked weight tends uniformly to one. Choose a fixed band containing the first level on that interval and bounded away from zero. Its forced mask is exactly \(B_+\) at those times. The same is true eventually with the moving R256 upper and lower cutoffs on this model. For **any** completed \(f_t\), \(f_t=k>0\) on \(B_+\), \(f_t\in[k,0]\) on \(B_-\), and \(f_t=0\) off the actual receiver. Pair with \(D'\), a unit positive eigenvector:
\[
 \|P_+f_t\|\ge \langle D',f_t\rangle
 \ge\frac{\kappa+\gamma+o(1)}{2\sqrt m}-O(m^{-1}) .
\]
The first lower bound uses the favorable sign on the free half; the error follows from \(\|D'-D\|=O(m^{-1/2})\) and \(\|f_t\|=O(m^{-1/2})\). Thus \(\sum_t\|P_+ f_t\|^2\gtrsim T/m\asymp T^{-1/2}\) for all completions. The same argument holds on block averages for any partition with maximum size \(o(T)\), by retaining blocks wholly inside the interval and noting that every time in those blocks has duty one on \(B_+\) and \(q_t=1+o(1)\).

By contrast, on compact subintervals before \(s_0\) the true warm slopes on the two halves tend to \(+1,-1\). In orthonormal cell coordinates the \(B_\pm\) compression of \(K'\) tends to \(\begin{pmatrix}0&-1\\-1&0\end{pmatrix}\); coupling to the other four cells and centering corrections tend to zero. The backward \(B\)-block therefore has norm at most \(1/\sqrt2+o(1)<1\). The actual adjoint norm is at most one. Propagating from the end of a slightly larger compact subinterval gives \(\|1_B u_{t+1}\|+\|1_B K'u_{t+1}\|=o(1)\) uniformly on the smaller subinterval. The raw inside there is \(o(T/\sqrt m)=o(T^{1/4})\) even in individual absolute values, since \(\|1_B k\|=O(m^{-1/2})\) and the marked weight is bounded. On compact subintervals after \(s_0\) both warm values are negative and the weak-activation estimate applies. Time intervals of total length \(O(\epsilon T)\) near \(0,s_0,4\) cost \(O(\epsilon T/\sqrt m)=O(\epsilon T^{1/4})\) on the genuine inside, using the same column norm and uniform bound on the marked weight. Let \(\epsilon\downarrow0\). Thus the full inside has a true subcritical absolute bound although every completed projected energy is critical on a genuine band. The obstruction is to this sufficient surrogate under the abstract flat-reflection hypotheses. It leaves the prime signed inside, exterior, and first tail open.

In a six-state floating-point diagnostic with band \([.07,.28]\), \(Q=2\), and \(\eta=.005\), the actual receiver was the full split cell at \(m=1024,16384,262144,1048576\). The counts of times with only \(B_+\) forced divided by \(T\) were \(.46093750,.50430504,.50552219,.50599815\). The minimum of the squared projected norm on those times, summed and multiplied by \(\sqrt T\), was \(.00594580,.00704244,.00713574,.00715032\). The scalar minimum in this six-state diagnostic suffices for an arbitrary completion: cell averaging preserves feasibility and orthogonally projects away a nonnegative component of its energy. The full inside individual absolute sum divided by \(T^{1/4}\) was \(.00155645,.00024866,.00003936,.00001563\). These numbers exercise the exact doubled floors and receiver.
