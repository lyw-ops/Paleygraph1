# R256. Positive activation on the actual delayed-window receiver

Sole-investigator research report for `cand:delayed-window-negative-tail`. Both proposed fully credited deletions hold. There is a family of genuine critical-energy reflection trajectories on which **both** forward sufficient estimates fail. Its receiver first has bounded positive activation for a positive fraction of the window, then accumulates enough negative terminal height to cover all the earlier credit. The reflection has a flat column at the prime scale and a different physical operator from the prime Legendre multiplier.

## Source and receiver

I checked the bytes of the R255 coordinator, the frozen R256 calculation, both R254/R255 acceptances, both R254/R255 independent audits, the R255 investigator report and the R220 isolated audit against all eight supplied digests. The R255 current-record check passes and its mission export equals the saved R256 mission. The endpoint equivalence used below is R220 §E in the normalization verified in the R254/R255 audits. This report is an investigator assessment.

Fix any \(\eta>0\). Throughout the prime argument take every \(p\equiv1\pmod4\) prime, \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ a=\lfloor\sqrt T\rfloor,\ b=4T,\ d=b-a,\ I=[a+1,b-1]\cap\mathbb Z\). All vector norms count frequencies. On the nonzero squares let \(c(x)=\chi_p(1-x)\), \(K=\mathcal U^*c\mathcal U\) for the unitary inverse Mellin transform, \(J=\mathbf1\mathbf1^*/n,\ P=1-J,\ k=Ke_0\). Inversion preserves the symbol; its sole zero gives \(K^2=P\). The two character lifts give \(\|k\|_\infty\le\sqrt p/n\), including the exceptional lifts. Use the recurrence
\[
 z_{t+1}=(z_t+K\phi_t)/2,\quad \phi_t=(z_t^2+4w)^{1/2},\quad A_{\pm,t}=(\phi_t\pm z_t)/2.
\]
Both starts vanish and both marks have weight one. Unadorned activations use warm bulk weight \(1/(nT)\); \(z^0\) uses bulk weight zero. Put
\[
 c_0=\eta d/\sqrt n,\quad Y_i=(-z_b^0(i))_+,\quad F_i=\sum_{t\in I}A_{+,t}(i),\quad s_{ti}=\sqrt n A_{+,t}(i).
\]
Take \(g_i=(Y_i-|z_a^0(i)|-F_i-c_0)_+\) off the mark, \(g_0=0,\ H=\|g\|,\ v=g/H\) if \(H>0\), otherwise \(v=0\). Let \(S=\operatorname{supp}v,\ F_o=S^c\setminus\{0\},\ F_S=\sum_S F_i,\ E_b=\|z_b^0\|^2\). With \(x_i=\sqrt n Y_i,\ C_i=\sqrt n(|z_a^0(i)|+F_i)\), the undivided D2 squared hinge is exactly \(nH^2=\sum_{i\ne0}(x_i-C_i-\eta d)_+^2\). The audited mark and bulk endpoint comparison (bulk divided error \(O(n^{1/6}\log(2+T))\)) give the same-threshold equivalence of \(H=o(T^{1/4})\), \(nH^2=o(n^{7/6})\), and the original divided spectral squared tail \(o(\sqrt n)\).

Use the actual warm backward rows \(u_b=Pv,\ h_t=Ku_{t+1},\ u_t=(u_{t+1}+P((z_t/\phi_t)h_t))/2\). Write \(q_t=A_{-,t}(0),\ \epsilon_t=2\sqrt w/\phi_t,\ G=\log(2+T)\). The sign convention is
\[
 Z_{ti}=2q_t k_i(A_{+,t}(i)/\phi_t(i))h_t(i),\quad X_M=\sum_{I\times M}Z_{ti}.
\]
The R254 marked telescope on the single interval reads
\[
 H=-B-D-C_v-X_{F_o}-X_S+O(G^2+1),\quad
 B=\langle z_a^0,u_{a+1}\rangle+\langle|z_a^0|,v\rangle,\quad
 D=c_0\|v\|_1,\quad C_v=\sum_i v_i F_i.                                      \tag{1}
\]
The signed prefix in \(B\) runs from the actual backward row. The mark term costs \(O(|k_0|\sqrt b)\). The occupation excludes both endpoints, while the threshold uses all \(d\) units. Only inside signed summands will be bounded. Equation (1) carries the full original debit regardless of their signs or which cells are cut.

## Derivation with absolute costs

The forward midpoint identity gives \(E_b\le2b\) at zero floor. More explicitly, for either floor and \(g_t^{\rm mean}=\sum_i\phi_t(i)/(2\sqrt n)\), the energy increment equals \(2\sum_i w_i-2(g_t^{\rm mean})^2-\|z_{t+1}-z_t\|^2\). On the warm mark the recursion is a geometric average of \(\langle k,\phi_t\rangle\), bounded in modulus by \(2\sqrt n\|k\|_\infty g_t^{\rm mean}\). Jensen and the energy sum give \(L_q^2:=\sum_I q_t^2=O(T)\) since \(A_+^2(0)+A_-^2(0)=z_t(0)^2+2\). The R254 forward lag estimate gives \(\max_I q_t=O(G)\). The backward midpoint identity gives \(\sup\|h_t\|\le1\) and \(\sum_{t,i}(\epsilon_t(i)h_t(i))^2\le2\): the decrement from \(\|u_{t+1}\|^2\) to \(\|u_t\|^2\) includes half this observation, the squared increment and half the squared norm lost to centering.

On \(S\) we have the strict inequality \(Y_i>|z_a^0(i)|+F_i+c_0\). From \(4c_0(y-c_0)\le y^2\) for \(y\ge c_0\),
\[
 |S|\le E_b/c_0^2,\qquad F_S\le E_b/(4c_0).                         \tag{2}
\]
For any subset \(M\subset I\times S\) with \(s_{ti}>U>0\), we have \(|M|\le\sqrt n F_S/U\). Since \(A_+/\phi\le1\), Cauchy–Schwarz first against \(|h_t|\) per time and then against \(q_t\) gives
\[
 \sum_M |Z_{ti}|\le 2L_q\big(\sum_M k_i^2\big)^{1/2}
 \le 2L_q\frac{\sqrt p}{n}\big(\sqrt n F_S/U\big)^{1/2}
 \le L_q\sqrt{pE_b/(n\eta d U)}
 \ll_\eta \sqrt{E_b/U}.                                               \tag{3}
\]
Thus \(U=(1+E_b)G^2/\sqrt T\) costs \(O_\eta(T^{1/4}/G)\) at **every** energy. The bulk factorization
\[
 Z_{ti}=(k_i q_t A_{+,t}(i)/\sqrt{w_i})(\epsilon_t(i)h_t(i))
\]
pays \(\sum|Z|\le\sqrt2\lambda L_q\|k_S\|\) wherever \(A_+\le\lambda\sqrt w\). Equations (2) and \(E_b\le2b\) give \(\|k_S\|=O_\eta(T^{-1/2})\). With \(\lambda=T^{1/4}/G\) this pays the same cost for \(s_{ti}\le T^{-1/4}/G\). If the cuts overlap take the weak cut first and (3) on the rest. The count in (3) used warm **plus** occupation; it yields no analogous high-minus deletion.

Now restrict to any sequence with \(E_b\le C_0\sqrt T\), fixed \(C_0\). Then \(|S|=O_{\eta,C_0}(T^{3/2}), F_S=O_{\eta,C_0}(T), \|k_S\|=O_{\eta,C_0}(T^{-3/4})\). For fixed \(Q\ge1,0<u<U\) the following are bounds on sums of individual absolute values.

* All times \(q_t>Q\) cost at most \(2\|k_S\|L_q^2/Q=O_{\eta,C_0}(T^{1/4}/Q)\).
* For \(q_t\le Q,s_{ti}<u\), the squared first factor sums to at most \((p/n)TQ^2(u/\sqrt n)F_S\). Hence the cost is at most \(Q\sqrt{2(p/n)Tu F_S/\sqrt n}=O_{\eta,C_0}(Q\sqrt u\,T^{1/4})\).
* The high cells cost \(O_{\eta,C_0}(U^{-1/2}T^{1/4})\) by (3).
* On the closed band \(M=\{(t,i)\in I\times S:q_t\le Q,\ u\le s_{ti}\le U\}\), put \(\mathcal K=\sum_M k_i^2\). The first factor squared sums to at most \(Q^2 U^2 T\mathcal K\), giving \(\sqrt2 QU\sqrt{T\mathcal K}\).

Consequently \(\mathcal K=o(T^{-1/2})\) for every fixed band and cutoff suffices. The stronger \(|M|=o(n/\sqrt T)\) suffices by the column bound. For each error tolerance first fix \(Q\) large, then \(U\) large, then \(u>0\) small. Take the prime limsup with these fixed, then send the tolerance to zero. Under that hypothesis the inside becomes \(o(T^{1/4})\) on this branch. Equation (1) then leaves exactly the same-threshold signed requirement \([-B-D-C_v-X_{F_o}]_+=o(T^{1/4})\) there. On unrestricted energy the corresponding expression still includes the negative of the surviving intermediate inside sum. All terms are on the original receiver, with no discarded-charge condition.

Alternatively, at \(q_t\le Q\) split at \(s_{ti}=1/Q\). The two costs before substitution of (2) are each \(O(\sqrt{QTF_S/\sqrt n})\), assigning equality to either bound. On this branch the absolute inside divided by \(T^{1/4}\) is \(O_{\eta,C_0}(Q^{-1}+\sqrt{QF_S/T})\). For \(0<F_S/T\le1\) choose \(Q=(T/F_S)^{1/3}\); for \(F_S/T>1\) use \(Q=1\) and (2) to obtain the same \(O_{\eta,C_0}((F_S/T)^{1/3})\) bound. Zero occupation costs zero. At unrestricted energy take \(Q\asymp G\) larger than every marked weight; the high-root term disappears and the inside costs \(O(T^{-1/4}\sqrt{G F_S})\). Thus \(F_S=o(T)\) on the critical range, or \(F_S=o(T/G)\) without an energy restriction, would suffice.

## An actual prime forward constraint

The late transition from a positive band to a negative receiver has a concrete prime-sector test. Set \(P_+=(P+K)/2\) and for \(t\in I\) put \(f_t=\sum_{j=t}^{b-1}\phi_j\). Exact forward summation gives
\[
 ((J/2+P_+)f_t)_i=z_b(i)-z_t(i)+\sum_{j=t}^{b-1}A_{+,j}(i).
\]
Indeed the one-step row is \((1+K)\phi_j/2=z_{j+1}-z_j+A_{+,j}\). The warm/cold comparison \(\|z_b-z_b^0\|^2\le2b(1-1/n)/T\) costs at most \(O_\eta(n/T^2)\) sites with endpoint discrepancy above \(c_0/2\). Their contribution to any time-band weight is \(O_\eta(1/T)\). On every remaining receiver band cell, \(z_t(i)=(s_{ti}-1/(Ts_{ti}))/\sqrt n>0\) eventually. The defining strict hinge implies
\[
 (P_+ f_t)_i<-\frac{c_0}{2}-\frac{\overline f_t}{2}
              -z_t(i)-|z_a^0(i)|-\sum_{a<j<t}A_{+,j}(i),              \tag{4}
\]
where \(\overline f_t\) is the frequency-coordinate mean. On primes the left side is the actual inverse transform of the restriction of \(\mathcal U f_t\) to square positions with \(\chi_p(1-x)=+1\). This sign and the suffix \([t,b)\) follow from the recurrence. No independently chosen row or test appears.

For example, on the critical branch \(|\sqrt n k_i|\le\beta\) contributes \(O_{\eta,C_0}(\beta^2/\sqrt T)\) even if active at every time. Hence an \(o(n/\sqrt T)\) count of warm band cells with \(|\sqrt n k_i|>\beta\) exhibiting (4) would suffice for each fixed \(\beta>0\), followed by \(\beta\downarrow0\). This count can even discard the receiver restriction on the tested events. Flatness and Parseval alone give no such signed suffix estimate. The example below realizes the transition on sites whose root-column entries have nonzero normalized size.

## A critical-energy obstruction on a genuine trajectory

Here only let \(m=2^j\to\infty,\ n=2m^2\). Use precisely the same \(T,a,b,d,I\), starts, floors, marked weight, warm credits, cold endpoints and receiver definition. We change the reflection in the [R218 Walsh construction](../coordination/roadmaps/delayed-window-signed-sector-obstruction.md) on its invariant five-cell space. This change makes a positive band occur **before** a macroscopic negative excursion. The original R218 control has negligible plus inside and does not supply this obstruction.

**Operator.** Use five cells with sizes \(1,m-1,m,(n-2m)/2,(n-2m)/2\), denoted by \(0,A',B_1,E_+,E_-\). Write \(A=\{0\}\cup A'\), \(E=E_+\cup E_-\), \(j_*=\mathbf1/\sqrt n\). Use the following orthonormal centered cell-constant vectors:
\[
 V=\frac{1_A-(m/n)\mathbf1}{\sqrt{m(1-m/n)}},\quad
 U_0=\frac{e_0-1_A/m}{\sqrt{1-1/m}},\quad
 N=\frac{1_{B_1}-(m/(n-m))1_{A^c}}{\|1_{B_1}-(m/(n-m))1_{A^c}\|},
 \quad W=\frac{1_{E_+}-1_{E_-}}{\sqrt{n-2m}}.
\]
Fix \(\kappa=-3/5,\ \delta=\kappa/\sqrt m,\ \theta=1/T\). Set \(L=\cos\delta\,N-\sin\delta\, U_0,\ R=\cos\delta\,U_0+\sin\delta\,N\). On the five-cell space use
\[
 K=\cos\theta(VV^*-LL^*)-\sin\theta(VL^*+LV^*)+RW^*+WR^*.          \tag{5}
\]
It kills \(j_*\), swaps \(R,W\), and is a symmetric involution on \(V,L\). On the orthogonal complement keep the R218 full Walsh-based operator. Its invariant five-cell restriction was \(-VV^*+NN^*+U_0W^*+WU_0^*\); thus the extension is real symmetric, centered and squares to \(1-J\). All full entries remain \(O(1/m)=O(n^{-1/2})\). Indeed products of two \(V,N\) entries are \(O(1/m)\), the new \(U_0U_0^*\) coefficient is \(O(\delta^2)\), and mixed \(U_0,V\) or \(U_0,N\) coefficients are \(O(|\delta|)\). Terms involving \(W\) already have entries \(O(1/m)\). The inherited complement has the R218 entry bound. On \(i\in B_1\), \(m k_i\to\kappa\): here \(L(i)\sim1/\sqrt m,\ L(0)=-\sin\delta\,U_0(0)\), \(V(i)=O(m^{-3/2})\), and the off-diagonal rotation contributes \(O(\theta/m)\) to \(k_i\). In particular the affected cells have nonvanishing scaled column weight.

**A uniform two-coordinate reduction.** For either floor write \(X_t=m z_t(A'),\ Y_t=m z_t(B_1)\) in this section only; the \(Y_t\) here is signed. Write \(A_*=(2-\sqrt2)/2\), \(B_*=(\sqrt2+2\kappa)/2>0\). Uniformly for \(\lceil\log(2+T)\rceil\le t<b\),
\[
 \begin{split}
 X_{t+1}&=\max(X_t,0)+A_*-\frac{|Y_t|}{2T}+o(1),\\
 Y_{t+1}&=\min(Y_t,0)+B_*-\frac{|X_t|}{2T}+o(1).
 \end{split}                                                        \tag{6}
\]
The following estimates control the error before any asymptotic trajectory is assumed.

1. Both orbits stay cell-constant and centered. Midpoint energy gives \(\|z_t\|+\|\phi_t\|=O(\sqrt T)\). The two small-cell coordinates have \(|z_t(A')|+|z_t(B_1)|=O(\sqrt{T/m})=o(1)\). For the common exterior midpoint value \(\ell_t=(z_t(E_+)+z_t(E_-))/2\), centering gives \(m|\ell_t|=O(\sqrt{T/m})\). By evenness and Lipschitz continuity of the activation, \(|\langle W,\phi_t\rangle|\le\sqrt{|E|}\,|\ell_t|=o(1)\). At the mark \(V(0),L(0)=O(m^{-1/2})\), \(W(0)=0\), so (5) gives \((K\phi_t)(0)=o(1)\). Thus \(z_t(0)=o(1)\), \(\phi_t(0)=2+o(1)\), and both root weights are \(1+o(1)\) uniformly.
2. Since \(\langle U_0,\phi_t\rangle=2+o(1)\) by the mark and \(A'\) bounds, and \(\sin\delta\,\|\phi_t\|=o(1)\), one has \(\langle R,\phi_t\rangle=2+o(1)\). The exact \(W\) recurrence yields \(\langle W,z_t\rangle=2(1-2^{-t})+o(1)\). Therefore \(m\phi_t(E_\pm)=\sqrt2+o(1)\) after the logarithmic initial interval and is uniformly bounded throughout. Here \(m/\sqrt{n-2m}\to1/\sqrt2\) and the scaled warm smoothing width is \(O(T^{-1/2})\).
3. Direct summation over the five cells gives
\[
 \sqrt m\langle V,\phi_t\rangle=m\phi_t(A')+2-\sqrt2+o(1),\qquad
 \sqrt m\langle N,\phi_t\rangle=m\phi_t(B_1)-\sqrt2+o(1).
\]
For the first formula the mark contributes \(2+o(1)\), and subtracting the global mean times \(m\) contributes \(-\sqrt2+o(1)\). For the second one subtracts the mean on \(A^c\) times \(m\). The factors \(1+O(1/m)\) from normalization make errors \(O(\sqrt{T/m})\). Consequently \(\sqrt m\langle L,\phi_t\rangle=m\phi_t(B_1)-\sqrt2-2\kappa+o(1)\). At \(A'\) the leading output entry of (5) is the \(V\) row, at \(B_1\) it is the \(L\) row. More precisely \(\sqrt m V(A'),\sqrt m L(B_1)=1+O(1/m)\), \(V(B_1),L(A')=O(m^{-3/2})\), and \(R=O(1/m)\) on both cells. Thus the output errors from the other rows multiplied by \(m\) are \(o(1)\). Replacing \(m\phi_t\) on the two cells by the corresponding absolute scaled state costs \(O(T^{-1/2})\). Replacing \(\cos\theta\) by 1 and \(\sin\theta\) by \(1/T\) costs \(O(T^{-2}\sqrt{mT})=o(1)\). These substitutions in the midpoint update give (6). During the initial interval the same calculation gives bounded forcing in place of the two constants, since the exterior is bounded there. Hence \(|X_t|+|Y_t|=O(\log(2+T))\) on that interval by iteration. On the whole window (6) gives \(O(T)\) by discrete Gronwall. In particular \(E_b=O(1+T^2/m)=O(\sqrt T)\), using the bounded exterior \(W\) component and its midpoint estimate.

**Limiting excursion.** In time \(s=t/T\) the scaled coordinates \((X_t/T,Y_t/T)\) converge uniformly on \([0,4]\) to \((x(s),y(s))\). With \(s_0=2B_*/A_*\), the explicit functions are
\[
 (x,y)=
 \begin{cases}
 (A_*s,0),&0\le s\le s_0,\\
 (2B_*+2A_*\sin((s-s_0)/2),\ 2A_*(\cos((s-s_0)/2)-1)),&s_0\le s\le4 .
 \end{cases}                                                       \tag{7}
\]
To see convergence, project onto the quadrant \(x\ge0,y\le0\) by \(\Pi(x,y)=(x_+,\,\min(y,0))\). After scaling, (6) advances the projected state by one projected Euler step with field \(f=(A_*-|y|/2,B_*-|x|/2)\) and uniform error \(o(1/T)\). Indeed the unclipped and projected scaled states differ by \(O(1/T)\) after the initial interval by (6) and the \(O(T)\) bound. At the first step after that interval the initial discrepancy \(O(\log T/T)\) also vanishes. On the first piece the second component of the field is nonnegative and the projection holds \(y=0\); on the second, \(x>0,y<0\) and (7) solves the unprojected equations. The pieces meet with the same derivative. Inserting (7) into one projected step makes error \(O(1/T^2)\), including the step crossing \(s_0\) where the normal velocity vanishes. Projection is nonexpansive and \(f\) is Lipschitz, so summation with factor \(1+O(1/T)\) proves the asserted convergence.

To recover **unscaled** normalized activations before the transition, take any compact interval in \(0<s<s_0\). On a slightly larger such interval, \(B_*-|X_t|/(2T)\) is bounded below by a positive constant, and \(Y_t/T=o(1)\). In (6) every negative \(Y_t\) therefore increases by at least a fixed positive amount until it becomes nonnegative, in \(o(T)\) steps. It then stays nonnegative there and \(Y_t=B_*-A_*s/2+o(1)\) on the original compact interval. On compact intervals in \(s_0<s\le4\), \(Y_t/T\) is strictly negative away from zero, so \(mA_{+,t}(B_1)=o(1)\). Uniformly \(mA_{+,t}(B_1)=O(1)\), since the second recurrence bounds \(Y_t^+\) by a constant, also during the initial bounded forcing. Riemann summation after removing arbitrarily short boundary intervals now gives for the warm occupation and cold endpoints
\[
 \frac{mF_i}{T}\to L_F=B_*s_0/2=0.03916738\ldots,\quad
 \frac{m z_b^0(i)}T\to y(4)=-0.62296955\ldots,\quad
 \frac{m|z_a^0(i)|}T\to0 \qquad(i\in B_1).                         \tag{8}
\]
The cold energy has the more precise limit \(E_b/\sqrt T\to\sqrt2(x(4)^2+y(4)^2)=1.4512693\ldots\), from the \(m-1,m\) entries of the two small bulk cells; the mark and combined exterior have bounded norm. In particular the example qualifies with the fixed constant \(C_0=2\) eventually. These limits come from the two actual recurrences. They do not assume a shared warm/cold mask.

For **every fixed** \(0<\eta<(-y(4)-L_F)/(2\sqrt2)\), \(mc_0/T\to 2\sqrt2\,\eta\) and (8) puts every \(B_1\) site strictly inside its genuine hinge. The cold \(A'\) endpoint is positive by (7), the exterior is \(O(1/m)\), and the mark is excluded. Hence \(S=B_1\) eventually. In particular the control's full \(F_S/T\to L_F>0\). At \(\eta=.005\), take the single fixed band \([.05,.16]\) and \(Q=2\). On \(s\in[.1,.3]\),
\[
 s_{ti}\longrightarrow \sqrt2(B_*-A_*s/2)\in(.05,.16)
 \qquad(i\in B_1)
\]
uniformly, and \(q_t=1+o(1)\). For strict margins, \(1.4142<\sqrt2<1.4143\) gives \(.73<s_0<.74\), \(L_F<.041\), \(y(4)<-2A_*<-.58\) since the cosine argument lies in \((\pi/2,\pi)\), and the limiting activations on this interval are between .088 and .132. Thus at least \((.2-o(1))mT\) genuine cells survive, and
\[
 \liminf\sqrt T\,\mathcal K_{.05,.16,2}\ \ge\ .2\sqrt2\,\kappa^2>0 .
\]
Here \(T^{3/2}/m\to\sqrt2\). The exact hinge also satisfies \(H/T^{1/4}\to2^{1/4}(-y(4)-L_F-2\sqrt2\,\eta)>0\) in the displayed threshold range. These strict limits obstruct the unweighted count, the weighted count and the small-occupation sufficient claim in the common reflection class on its critical-energy branch. They make no assertion about a lower bound for the absolute or signed inside \(X_S\) itself. The common assumptions are genuine zero-start dynamics, both floors, centering, symmetric reflection, uniform entry flatness up to an absolute constant, the observation and energy inequalities, and the original charged receiver. The model has a planted rotation of size \(1/T\); it supplies neither the prime cyclic Legendre multiplier nor a prime subsequence, nor the exact Jacobi entry constant. Formula (4) retains the actual prime sector where the comparison cannot supply an arithmetic estimate.

## Split rows and finite evidence

For \(r\) contiguous blocks the two disjoint terminal restrictions on each block satisfy \(\sum_\sigma\|v_{\sigma J}\|^2=\|v\|^2\le1\). Each starts at **time \(b\)** from \(Pv_{\sigma J}\) and traverses the actual warm suffix to its block. Linearity makes their marked source sum equal to the unsplit source on that block. Apply the single-interval Abel bound to each restriction, using \(\sum_\sigma\|v_{\sigma J}\|\le\sqrt2\). The scalar-row, mean and omitted-mark errors cost \(O(rG^2+1)\) in aggregate including the unsplit endpoint error. The prefix, threshold and occupation are the original ones in (1). The split observation costs at most \(2r\). On any weak masks \(W_{\sigma J}\subset S\) with \(A_{\sigma,t}(i)\le\lambda\sqrt{w_i}\) throughout the block, the first-factor square sum over both signs and all blocks is at most \(\lambda^2\|k_S\|^2\sum_{t\in I}(A_{-,t}(0)^2+A_{+,t}(0)^2)=O_\eta(\lambda^2)\). The signed minus factor has a leading minus and root weight \(A_{+,t}(0)\). Cauchy pays \(O_\eta(\lambda\sqrt r)\) even with individual absolute values. For \(r=\lceil G\rceil,\lambda=T^{1/8}\) both errors are subcritical. An eligible coordinate for just one sign still receives the row propagated from the other terminal piece; at doubly ineligible coordinates both rows remain.

The replay uses double precision, even frequency coordinates with their counting multiplicities, and an unnormalized DCT-I twice with the symbol between transforms. This computes the genuine real even convolution. The root participates in both forward runs and is removed only when forming the receiver. At \(\eta=.005\) all nine forward rows reproduce the coordinator's rounded energy, occupation and cell counts. The three counts include **all times** irrespective of \(q_t\); the last column separately enforces \(Q=2\).

| \(p\) | \(E_b/\sqrt T\) | \(F_S/T\) | counts at \(u=.05,.1,.2,\ U=10\) | \(\sqrt T\,\mathcal K_{.05,10,2}\) |
|---:|---:|---:|---:|---:|
| 53 | 2.444056 | .3350201 | 40, 32, 2 | 4.190904 |
| 373 | 1.867165 | .2006551 | 98, 0, 0 | 1.986945 |
| 997 | 1.872570 | .2369931 | 70, 2, 0 | .4270276 |
| 3253 | 1.644320 | .2095725 | 26, 0, 0 | .04656336 |
| 5077 | 1.503386 | .2645732 | 44, 8, 4 | .01233790 |
| 9413 | 1.348492 | .1810382 | 44, 6, 0 | .005574352 |
| 65537 | .993324 | .09932001 | 10, 0, 0 | .0002270558 |
| 100049 | .928831 | .07263752 | 2, 0, 0 | .0000002757642 |
| 1000033 | .631085 | .003850263 | 0, 0, 0 | 0 |

**Scan correction.** All \(p\equiv1\bmod4\) primes through \(20000\) number **1125**. Trial division in the replay and a separate Eratosthenes sieve give the same denominator. Taking nearly equal contiguous blocks with earlier blocks longer in a tie reproduces **28** plus-ineligible block-coordinate pairs, all 28 also minus-ineligible. For the six named primes \(53,373,997,9413,65537,100049\), every receiver site is plus-eligible on every block. Under minimum-maximum sign assignment the replay has zero mixed-terminal blocks at these primes, so these samples exercise the unsplit case of the linearity check. Over the six, the maximum absolute marked-row discrepancy is below \(2\times10^{-16}\), the finite telescope discrepancy below \(3\times10^{-16}\). The replay also checks the full finite hinge pairing, the weak debit bound, observation budget and signed suffix inequality (4). The sample \(p=5077\) records two doubly ineligible pairs. The \(p=5\) and higher-threshold examples exercise the empty receiver.

As a separate numerical check of (5)–(8), the following columns use only the five-cell evolution. The weight and time fraction count the indicated fixed band **on \(B_1\)**. The occupation uses the full computed receiver.

| \(m\) | \(E_b/\sqrt T\) | \(F_S/T\) | band times on \(B_1\) divided by \(T\) | \(\sqrt T\,\mathcal K\) from \(B_1\) | \(m z_b^0(B_1)/T\) |
|---:|---:|---:|---:|---:|---:|
| 1024 | 1.718798 | .029464 | .359375 | .187687 | −.640643 |
| 16384 | 1.566406 | .035257 | .447725 | .228981 | −.627327 |
| 262144 | 1.498163 | .037543 | .473939 | .241472 | −.624209 |
| 1048576 | 1.480919 | .038133 | .479852 | .244364 | −.623672 |

The proof of obstruction uses uniform estimates and the explicit excursion (7). The prime and comparison runs are finite diagnostics.

## Replay

Run in the assigned checkout. The source hashes are in the original mission and dispatch brief. The first commands check the R255 record and its matching export while it is current. The hash command also remains usable after a newer round is accepted.

~~~sh
cd /Users/lyuyuwei/Paley
python3 -B scripts/round_review.py check --current
python3 -B scripts/round_review.py mission --call receiver-activation-band | cmp - coordination/missions/round-256/receiver-activation-band.md
shasum -a 256 coordination/round-255.json coordination/drafts/round-256-receiver-activation-band.md research/round-254-acceptance.json research/round-255-acceptance.json research/gpt-independent-audit-254.md research/gpt-blockwise-credit-absorption-255.md research/gpt-independent-audit-255.md research/gpt-isolated-audit-220.md
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
replay=research/paley-256-receiver-activation-band-replay.py
.venv/bin/python -B "$replay" --primes 53 373 997 3253 5077 9413 65537 100049 1000033
.venv/bin/python -B "$replay" --scan 20000
.venv/bin/python -B "$replay" --primes 5 53 373 997 5077 9413 65537 100049 --split
.venv/bin/python -B "$replay" --primes 5 9413 --split --eta .1
.venv/bin/python -B "$replay" --controls 64 1024 16384 262144 1048576
shasum -a 256 research/gpt-receiver-activation-band-256.md "$replay"
~~~

## Verdict

The fully credited unrestricted high-plus deletion and the critical-energy fixed-band cuts hold at each original fixed threshold. The tilted reflection gives a strict dynamical obstruction to deducing either forward sufficient estimate from the shared reflection, flat-entry, energy and trajectory properties. On actual primes (4) forces a signed positive-sector deficit on surviving cells, but I obtain no little-oh bound for its weighted prevalence. When \(E_b=o(\sqrt T)\), \(H\le\sqrt{E_b}\) already suffices. The prime inside estimate for energy comparable to \(\sqrt T\), the intermediate inside when \(E_b/\sqrt T\) grows, and the original joint signed lower bound with \(X_{F_o},B,D,C_v\) all remain open. The R250 actual two-sided stationary window, equivalently its R252 fixed-bias measurement, remains a sufficient backup. Neither prime D2 nor the ordinary Lovász theta limit is settled.
