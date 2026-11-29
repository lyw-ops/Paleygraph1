# R261 · Can cold lag dissipation pay terminal visits and the first rectangle?

**The lag law pays a weighted visit budget. A separate signed estimate is needed even when that budget is zero.** On the prime map, a cumulative budget \(W_L=o(T^{1/4})\) suffices to pay the omitted columns and the **entire** visit-induced affine defect on the retained columns in a specified one-rectangle comparison. The condition is open. A centered flat Walsh reflection identifies the missing inference at the critical energy scale. On its genuine orbit all bulk sign losses in the delayed window vanish, the sum of the complete selected lag drops tends to \(0.31399735\ldots\), and the first rectangle still exceeds its debit in magnitude by order \(T^{1/4}\).

This is the sole investigator's assessment of `cand:delayed-window-negative-tail`. All eleven frozen references matched their assigned SHA-256 values. I used the primary R261 draft, checked its constants below, and used the audited R260 cold marked and affine identities. Neither optional R260 draft on higher moments or vertex covers enters the estimates. The model calculation uses the earlier five-cell construction and its audited forward orbit. [R261 draft](../coordination/drafts/round-261-lag-to-terminal-visits.md) · [R260 acceptance](round-260-acceptance.json) · [R260 audit](gpt-independent-audit-260.md) · [R259 acceptance](round-259-acceptance.json) · [R259 audit](gpt-independent-audit-259.md)

## 1. The actual test and its linear restrictions

Fix \(\eta>0\) independently of \(p\equiv1\bmod4\) prime. Write \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ a=\lfloor\sqrt T\rfloor,\ b=4T,\ d=b-a,\ l=a+1,\ I=[l,b-1]\cap\mathbb Z,\ G=\log(2+T)\). The operator \(K\) is the Fourier conjugate of the multiplier \(\chi(1-h^{2j})\) for a primitive root \(h\); \(K=K^*,\ K^2=P=1-J\), where \(J\) projects onto constants. Put \(k=K\mathbf e_0\). Use counting norms and the original zero starts \(x_0=z_0=0\). Each update is \((x+K\phi(x))/2\), with coordinate activation \(\sqrt{x_i^2+4w_i}\). The cold \(x\) has weights \((1,0,\ldots,0)\); the warm \(z\) has root weight 1 and every bulk weight \(1/(nT)\). Below \(\phi_t=\phi^0(x_t)\) and \(A_t=(z_t+\phi^w(z_t))/2\).

Write \(\theta=\eta d/\sqrt n\), \(g_0=0\), \(g_i=[-x_b(i)-|x_a(i)|-\sum_{I} A_t(i)-\theta]_+\) off root, \(H=\|g\|,\ S=\operatorname{supp}g,\ v=g/H\) if \(H>0\), and \(v=0\) otherwise. For \(w=1_Rv,\ R\subseteq S\), put \(H_w=\langle g,w\rangle,\ D(w)=\theta\|w\|_1,\ C_w=\sum_I\langle A_t,w\rangle\). Thus
\[
 H_w=-\langle x_b,w\rangle-\langle |x_a|,w\rangle-D(w)-C_w .
\]
There are \(d\) threshold units and \(d-1\) warm occupations on every retained site. The R220 same-threshold equivalence is \(nH^2=o(n^{7/6})\), or \(H=o(T^{1/4})\). We have \(H^2\le E_b=\|x_b\|^2\le2b\). [R220 audit, §E](gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

Use genuine cold signs on the bulk, with minus at every exact zero, and \(m_{t0}=x_t(0)/\gamma_t,\ \gamma_t=\sqrt{x_t(0)^2+4}\) at the root. A deformation below changes assigned slopes on stated receiver sites only. For a fixed schedule \(M_t=\operatorname{diag}m_t\), write
\[
 u_b(w)=Pw,\quad L_tw=Ku_{t+1}(w),\quad
 u_t(w)=(u_{t+1}(w)+PM_tL_tw)/2,\quad
 B^c(w)=\langle x_l,u_l(w)\rangle+\langle |x_a|,w\rangle .
\]
With \(e_t(i)=|x_t(i)|1_{m_{ti}x_t(i)<0}\) on the bulk and zero at the root, the affine term is \(F(w)=\sum_I\langle e_t,L_tw\rangle\). Writing \(P_t,N_t\) for the assigned positive and negative **bulk** sets and \(q_{\pm,t}=(\gamma_t\mp x_t(0))/2\), the rectangles are
\[
 X_+(w)=2\sum_I q_{+,t}\langle1_{P_t}k,L_t(1_{N_t}w)\rangle,\qquad
 X_-(w)=-2\sum_I q_{-,t}\langle1_{N_t}k,L_t(1_{P_t}w)\rangle .
\]
The principal general test keeps
\[
 [-B^c(v)-D(v)-C_v-X_+(v)-X_-(v)-2J_c-2Q_c-F(v)]_+
       =o(T^{1/4}).                                                   \tag{1}
\]
Here \(J_c,Q_c\) are the signed R260 input-jump and coefficient-difference terms with, respectively, old coefficient/current row and current input. Its exact restored equality has the endpoint, centered mean and root on the right as in R260 (5). Those cost \(O(G+T/\sqrt n+T/n)\) on the prime map. Under a fixed negative assignment on the tested support, \(J_c=X_-=0\); the static Abel correction including endpoints costs \(O(G^2)\). In that case
\[
 |H_w+B^c(w)+D(w)+C_w+X_+(w)+F(w)|\ll 1+G^2 .                      \tag{2}
\]
In particular the first pairing in \(B^c\) still uses \(x_l\) and the adjoint of that schedule. All donors allowed by its positive mask enter \(X_+\), also donors outside the retained columns. [R260 cold identities (1)–(5)](gpt-cold-binary-marking-260.md)

## 2. Complete loss and the price of choosing a lag

For \(s=t+j,\ j\ge1\), put \(D_{t,s}=x_s-x_t,\ V_{t,s}=\phi_s-\phi_t,\ \delta_t=x_{t+1}-x_t,\ E_j(t)=\|D_{t,s}\|^2\). Use the squared midpoint identity on \(D_{t,s},KV_{t,s}\) and \(\|KV\|^2=\|V\|^2-\|JV\|^2\). The exact one-step drop is
\[
\begin{aligned}
 {\cal D}_{t,s}:=E_j(t)-E_j(t+1)
 &=\|\delta_s-\delta_t\|^2+\tfrac12\|JV_{t,s}\|^2
   +\gamma_t\gamma_s-x_t(0)x_s(0)-4\\
 &\quad+2\sum_{i\ne0}\big[(x_t(i))_+(x_s(i))_-+(x_t(i))_-(x_s(i))_+\big].
\end{aligned}                                                        \tag{3}
\]
Here \(y_-=\max(-y,0)\). The root term is half the difference of the squared height and activation differences, nonnegative by Cauchy on \((x_t(0),2),(x_s(0),2)\). The mean term equals \((\sum_i V_{t,s}(i))^2/(2n)\). All terms use the actual orbit. At \(s=b\), \(E_j(t+1)\) uses \(x_{b+1}\). Constant \(j\) is required for a telescope.

Choose \(1\le L=o(\sqrt T)\), \(J_L=[b-L,b]\cap\mathbb Z\), \(h_i=g_i+\theta\) on \(S\), and
\[
 S_L=\{i\in S:(x_s(i))_-\ge h_i/2\ \text{for all }s\in J_L\}.
\]
On \(S\), \(-x_b(i)=h_i+|x_a(i)|+\sum_I A_t(i)\). An omitted column undergoes a displacement of at least \(h_i/2\). Taking the coordinatewise maximum and applying Minkowski gives
\[
 \|1_{S\setminus S_L}g\|\le 2\sum_{s=b-L}^{b-1}\|\delta_s\|
          \ll LT^{-1/4}.
\]
The cold late-speed bound applies since \(b-L\asymp T\). For any one fixed adjoint the **whole** omitted charge is exactly \(\|1_{S\setminus S_L}g\|^2/H\le\|1_{S\setminus S_L}g\|\), interpreted as zero at \(H=0\). This follows by splitting every term in the restored telescope linearly in its terminal, including the prefix. There is no donor deletion in this identity. [Terminal speed proof](../coordination/roadmaps/delayed-window-terminal-occupation.md)

On \(S_L\) every \(s\in J_L\) is strictly negative. Set \(e_{ti}^+=(x_t(i))_+\) there, and
\[
 W_L=\sum_{t\in I,i\in S_L}h_i e_{ti}^+ .
\]
There are no visits on the terminal slice. For a consecutive earlier block \(B=[m,M]\), the admissible integer lags are exactly
\[
 \max(1,b-L-m)\le j\le b-M .
\]
For each such lag,
\[
 \sum_{t\in B,i\in S_L}h_i e_{ti}^+
 \le 2\sum_{t\in B,i\in S_L}e_{ti}^+(-x_{t+j}(i))
 \le \sum_{t\in B}{\cal D}_{t,t+j}=E_j(m)-E_j(M+1).                 \tag{4}
\]
Use the minimum over admissible lags for each block, then **sum** the block prices. With unrestricted singleton blocks the optimal complete-loss price for all earlier rows is exactly \(\sum_{t=l}^{b-L-1}\min_{s\in J_L}{\cal D}_{t,s}\); every block assignment induces one such choice per row. One may instead omit known zero-incidence rows and price just the others. Different lags or columns do not share a telescoped endpoint for free. In particular budgeting only \(E_j(m)\le2j\) per block gives even the optimal covering envelope of order \(T^2/(L+1)\) for the entire earlier interval. A positive fraction of \(T\) early rows need \(j\gg T\) in blocks of at most \(L+1\) rows, and a tiling of that width gives the matching upper order. This is a cost of that coarse bound.

For any \(\rho>0\), incidences \(0<e_{ti}^+\le\rho h_i\) have total squared height at most \(\rho W_L\). Those with \(e_{ti}^+>\rho h_i\) have total \(h_i^2\) at most \(W_L/\rho\), counting every time and both members of every mirror pair. Either bound can use any certified upper estimate from (4). It does not give a small time count by itself, and many small positive heights can give the same honest positive mask as large heights. Minus at zero ensures an edge in this mask always has strictly positive height. Opposite zero-tie choices still satisfy (3) but can create unpriced marked visits.

## 3. A cumulative column estimate pays the propagated defect

This refinement uses the actual column sums \(V_i=\sum_I e_{ti}^+\). For \(r>0\), omit \(U=\{i\in S_L:V_i>r h_i\}\), retain \(R=S_L\setminus U\), and take \(w=1_Rv\). Then
\[
 \|1_Ug\|^2\le W_L/r,\qquad \sum_{i\in R} V_i^2\le rW_L .
\]
Force the negative bulk slope on \(R\) throughout \(I\), keeping the honest slopes everywhere else. Build this map once and, in this same map, split \(v\) into the two omissions and \(w\). Its total omitted hinge charge is exactly the sum of the two omitted squared hinge norms divided by \(H\). This construction is even and does not alter either forward state. The affine defect on \(R\) uses exactly \(e_{ti}^+\).

For \(\|w\|\le1\) the fixed-input midpoint loss gives \(\sum_I\|u_{t+1}-u_t\|^2\le1,\ \sup\|u_t\|\le1\). This also bounds the squared increments and norms of the consecutive row vectors \(L_tw=Ku_{t+1}\). For either sequence \(y_t\), choose a starting row and use \(|a^2-b^2|=|a-b||a+b|\) along the sequence. Summing coordinates and applying Cauchy in time yields
\[
 \sum_i\max_t|y_t(i)|^2
 \le 1+\Big(\sum_t\|y_{t+1}-y_t\|^2\Big)^{1/2}
         \Big(\sum_t\|y_{t+1}+y_t\|^2\Big)^{1/2}
 \le 1+2\sqrt d .
\]
Consequently \(|F(w)|\le\sqrt{1+2\sqrt d}\sqrt{rW_L}\). In R260's alternative notation \(F=-\Lambda+\mathrm{error}\), where \(\Lambda=\sum_I\langle e_t,u_{t+1}(w)\rangle\). The same argument bounds \(|\Lambda|\), and the previously audited square-root error costs at most \((2+\sqrt2)\sqrt{rW_L}\). This explains why cumulative column control can pay the term left signed by the incidence square estimate alone.

From (2), for this map and **all** its charged times,
\[
 |H+B^c(w)+D(w)+C_w+X_+(w)|
 \ll 1+G^2+LT^{-1/4}+\sqrt{W_L/r}+T^{1/4}\sqrt{rW_L}.              \tag{5}
\]
The exact \(U\)-charge, when preferable, is at most \(W_L/(rH)\). Take \(r=T^{-1/4}\). A sufficient prime rate for the error in (5) to be \(o(T^{1/4})\) is **\(W_L=o(T^{1/4})\)**, or the same rate for the selected price in (4). Then the original hinge test is equivalent to \([-B^c(w)-D(w)-C_w-X_+(w)]_+=o(T^{1/4})\) with the indicated deformed map. This rate works on both unresolved energy branches if proved. No transfer of the individual rectangle to the undeformed map is asserted. On an honest empty-visit terminal the same static formula already applies with \(F=0,\ w=v\). For honest nonempty visits R260's separate time, column or trace hypotheses still carry their own prices. Equation (1) remains available without any of these assumptions.

## 4. What the actual adjoint measures in a forward lag

There is an exact signed comparison, with a different integrand from (3). In the honest map put
\[
 c_{t,s}=(\phi_s-\phi_t-M_tD_{t,s})/2 .
\]
This vector is nonnegative by convexity. Off root its entry is \(|x_s(i)|\) when the assigned sign at \(t\) disagrees with nonzero \(x_s(i)\), and zero otherwise. At the root its entry is \((\gamma_t\gamma_s-x_t(0)x_s(0)-4)/(2\gamma_t)\). With \(\beta_{ti}=|x_t(i)|\) off root and \(\beta_{t0}=\gamma_t\), the full scalar secant loss in (3) is \(2\sum_i\beta_{ti} c_{t,s}(i)\). Direct subtraction of the two forward updates and adjunction on centered states gives
\[
 \langle x_{s+1}-x_{t+1},u_{t+1}(w)\rangle
 -\langle x_s-x_t,u_t(w)\rangle=\langle c_{t,s},L_tw\rangle .        \tag{6}
\]
Thus fixed-lag block sums give signed endpoint fluxes. With the allowed changing lag \(s=b\) at every time, the exact sum is
\[
 \sum_I\langle c_{t,b},L_tw\rangle
 =-\langle x_b-x_l,u_l(w)\rangle+\sum_I\langle\delta_b,u_{t+1}(w)\rangle . \tag{7}
\]
Omitting the second term would lose a coherent terminal velocity. For a general reset from \(s_t\) to \(s_{t+1}\) the internal flux includes \(\langle x_{s_t+1}-x_{s_{t+1}},u_{t+1}(w)\rangle\).

For any choices \(s=s_t\), the absolute signed-defect sum on \(\beta>0\) is bounded by the square root of the selected total drop times
\[
 \left(\sum_{t,i:\beta_{ti}>0}
       \frac{c_{t,s_t}(i)|(L_tw)_i|^2}{2\beta_{ti}}\right)^{1/2}.
\]
This is weighted Cauchy; an exact-zero bulk site with nonzero \(c_{t,s}\) still contributes separately to (6). Even for nonzero slopes the inverse height is a price. On the first rectangle the tested donor is \(2q_{+,t}1_{P_t}k\) and the input is \(1_{N_t}w\), whereas (6) pairs the tangent error with the row on \(w\). Sites can contribute to the former while having the same sign at both times and hence zero bulk tangent error. A bound for (6) alone has neither this donor nor the signed reset and prefix payment required by (1) or (5).

## 5. A critical-energy obstruction with every complete lag accounted for

Here alone change the operator to the R218 coherent Walsh reflection, \(n=2m^2,\ m=2^k\to\infty\). Keep both weight rules, both zero starts, the exact \(T,a,b,d\), the actual terminal and backward schedule for this operator. Fix \(0<\eta<\gamma=\sqrt2-1\). This is a real symmetric centered reflection with \(\max |K_{ij}|=O(n^{-1/2})\) and a planted negative eigenvector. It lacks the prime cyclic Legendre multiplier. It tests an inference from lag dissipation, flatness and the true trajectory in this class. [Full model definition](../coordination/roadmaps/delayed-window-signed-sector-obstruction.md#an-exact-coherent-reflection-obstruction-at-the-same-window) · [Forward calculation](gpt-positive-floor-adjoint-credit-254.md#an-exterior-obstruction-with-a-genuine-forward-and-backward-orbit-in-the-walsh-control) · [Independent five-cell audit](gpt-independent-audit-255.md#coherent-walsh-control)

On the invariant cells \(0,A'=A_0\setminus\{0\},A_1,E_+,E_-\), the sizes are \(1,m-1,m,N/2,N/2\), where \(N=n-2m\). Set \(j_*=n^{-1/2}\mathbf1,\ \alpha=m/n,\ V=(1_{A_0}-\alpha\mathbf1)/\sqrt{m(1-\alpha)}\), \(U=(\mathbf e_0-1_{A_0}/m)/\sqrt{1-1/m}\), and \(W=(1_{E_+}-1_{E_-})/\sqrt N\). The restriction is
\[
 K=1-j_*j_*^*-2VV^*-(U-W)(U-W)^*.
\]
It sends \(V\) to \(-V\) and swaps \(U,W\). Write \(y_t=x_t(A')\). The audited forward row gives, uniformly through \(b\) (also for one extra step),
\[
 \delta_t(A')=-\gamma/\sqrt n-2^{-t}/\sqrt n+o(1/m),\qquad
 x_t(A')<0\quad(t\ge1).
\]
These facts hold on the cold orbit; the warm row has the corresponding negative height and \(A_t(A')\le1/\sqrt{nT}\). They follow by substituting the root activation \(2+o(1)\) and mean \((2(1-2^{-t})+o(1))/\sqrt n\) in the \(A'\) row. The actual hinge is eventually exactly supported on \(A'\). Hence \(v=1_{A'}/\sqrt{m-1}\), \(H=(\gamma-\eta+o(1))d/\sqrt{2m}\), \(D=(\eta+o(1))d/\sqrt{2m}\), and \(C_v=o(T^{1/4})\). For any allowed \(L\), \(-y_s=(\gamma+o(1))d/\sqrt n\) throughout \(J_L\), while \(g_i+\theta=(\gamma+o(1))d/\sqrt n\). Thus \(S_L=S=A'\), with \(m-1\asymp T^{3/2}\) sites, over \(d-1\asymp T\) charged times. The actual receiver has \(W_L=0\) and no ties. The model prefix is \(O(1)\) by the reference trajectory estimate below at \(l\); it is included in every signed comparison.

**Size of the full lag drop.** Set \(c_0=1-1/\sqrt2\). The following uniform expansion concerns the **whole** orbit, even on sites outside the receiver:
\[
 {\cal D}_{t,s}
   = c_0^2\gamma^2\,\frac{(s-t)^2}{n}+o(1/T)
       \qquad (l\le t<s\le b).                                      \tag{8}
\]
In particular, for *any* choice of one \(s_t\in J_L,\ s_t>t\) per earlier row \(l\le t<b-L\),
\[
 \sum_{t=l}^{b-L-1}{\cal D}_{t,s_t}
     \longrightarrow \frac{64}{3}c_0^2\gamma^2=0.31399735\ldots .     \tag{9}
\]
The same limit holds when the last \(L\) charged rows are included with eligible endpoints. Indeed \(s_t=b+O(L)\), and \(\sum_{t=l}^{b-1}(b-t)^2/n\to64/3\). So (9) applies to optimized blocks, singleton minima and preselected endpoint \(b\); charging only actual visiting rows gives zero.

Here are the details of (8).

1. Put \(F_0(x)=(x+K\phi(x))/2\) and \(Y_t=2(1-2^{-t})W\). Since \(K\mathbf e_0=\sqrt{1-1/m}W-V(0)V\) and \(1_E/\sqrt N\) is within \(O(m^{-1/2})\) of \(j_*\), \(\|F_0(Y_t)-Y_{t+1}\|=O(m^{-1/2})\). This uses the exact activation \(2\mathbf e_0+2(1-2^{-t})1_E/\sqrt N\). Nonexpansiveness gives \(\|x_t\|\le2+O(t/\sqrt m)\). At \(t_0=\lceil2\log_2 m\rceil\), \(\|x_{t_0}-2W\|=O((\log m)/\sqrt m)\) and \(\|F_0(2W)-2W\|=O(m^{-1/2})\). The step norm is nonincreasing, so \(\|\delta_t\|^2=O(\log^2 m/m)=o(1/T)\) uniformly for \(t\ge a\). This proves that the increment term in (3) is \(o(1/T)\) per row. It also bounds \(\|x_l\|,\|x_a\|=O(1)\), since \(a=O(m^{1/3})\).

2. The exterior heights have the form \(\ell_t\pm C_t/\sqrt N\), \(C_t=\langle W,x_t\rangle\). The constant-on-cells basis or centering gives \(\sqrt N|\ell_t|=O(T/m)\): the axis sum is bounded by \(\sqrt{2m}\|x_t\|\). The \(U\) update contracts by \(1/2\) with input \(\langle W,\phi_t\rangle=O(\sqrt N|\ell_t|)\), by equal exterior sizes and Lipschitz continuity. Since \(\langle U,x_t\rangle=\sqrt{1-1/m}(x_t(0)-y_t)\) and \(y_t=O(T/m)\), also \(x_t(0)=O(T/m)\). The \(W\) update takes input \(\langle U,\phi_t\rangle=\sqrt{1-1/m}(\gamma_t-|y_t|)=2+O(T/m)\); thus \(C_t=2(1-2^{-t})+O(T/m)\). The two exterior signs are fixed and opposite from \(t=1\) on for large \(m\).

3. Write \(z'_t=x_t(A_1)\) in this paragraph only. Its exact cold update is
\[
 z'_{t+1}=(z'_t)_+-\overline\phi_t/2+
       \frac{\alpha}{1-\alpha}\big(\operatorname{mean}_{A_0}\phi_t-\overline\phi_t\big).
\]
Here the last term is \(O((T/m+1/m)/m)=o(1/m)\), and the exterior gives \(\overline\phi_t\gg1/m\) for \(t\ge1\). Its upper bound \(O(1/m)\) follows from the exterior formula and \(|z'_t|\le\|x_t\|/\sqrt m=O(T/m)\). Initially \(z'_1=O(1/n)\) by this same row at zero. Consequently \(z'_t<0\) and \(|z'_t|=O(1/m)\) for \(t\ge2\). All four bulk cells now have fixed signs on the delayed window. The entire bulk sign term of (3) is identically zero, including outside \(A'\).

4. To resolve the two remaining terms at scale \(1/T\), use centering once more. For \(t\ge2\),
\[
 \sqrt N\,\ell_t=-\frac{x_t(0)+(m-1)y_t+m z'_t}{\sqrt N}
             =-y_t/\sqrt2+O(1/m).
\]
The fixed exterior signs make \(\langle W,\phi_t\rangle=\sqrt N\ell_t\) exactly. Also \(|y_{t+1}-y_t|=O(1/m)\). In a damped update \(u_{t+1}=(u_t+f_t)/2\), replacing the geometric average of such a slowly varying \(y\) by \(y_t\) costs \(O(1/m)\), since \(\sum_{k\ge1}k2^{-k}<\infty\). Initial contributions decay geometrically. In the \(U\) update this gives, uniformly for \(a\le t\le b\),
\[
 x_t(0)=c_0y_t+o(T/m).
\]
In the \(W\) update the input is \(2+y_t+O((T/m)^2+1/m)\), giving \(C_t=2+y_t+o(T/m)\) there. The exterior activation sums to \(\sqrt N C_t\); the \(A'\) activation sums to \(-(m-1)y_t\). The root and \(A_1\) contribute \(O(1)\) before division by \(\sqrt n\). Therefore
\[
 \sqrt n\,\overline\phi_t=2+c_0y_t+o(T/m).
\]
The mean term of (3) is \(\tfrac12 c_0^2(y_s-y_t)^2+o(1/T)\). The root term is also \(\tfrac12 c_0^2(y_s-y_t)^2+o(1/T)\), since \(\gamma_s-\gamma_t=O((T/m)^2)\). Finally \(y_s-y_t=-\gamma(s-t)/\sqrt n+o(T/m)\) uniformly on the window by the increment formula, and \((T/m)^2\asymp1/T\). This proves (8), with both contributions and their factors of \(1/2\).

**The charged signed rectangle.** Apart from \(A'\), the terminal energy is \(O(1)\) by the exterior, root and \(A_1\) estimates. Thus \(E_b/\sqrt T\to8\sqrt2\,\gamma^2\). On the honest empty-visit receiver, \(F=J_c=X_-=0\). The static Abel cost here is \(O(1)\). Indeed \(q_{+,t}=O(1)\), \(2/\gamma_t\) is bounded below, and \(\sum_I|q_{+,t+1}-q_{+,t}|^2=O(T\log^2m/m)=o(1)\) by step 1 and the Lipschitz root coefficient. The fixed-terminal observation bound of R260 gives a bounded squared sum of the interior scalar rows \(\langle k,u_t\rangle-u_t(0)\), using the root, increment and mean losses in this same map. Cauchy pays the coefficient differences; the two endpoints are bounded by contraction. The separate root correction is \(O(T|k_0|)=O(T/m)\) with the model's actual \(k_0\), and its mean costs \(O(T/\sqrt n)\). In particular (2) with the actual cold model adjoint gives
\[
 \frac{X_+}{T^{1/4}}\longrightarrow-4\,2^{-1/4}\gamma,\qquad
 \frac{[-B^c-D-C_v-X_+]_+}{T^{1/4}}
       \longrightarrow 4\,2^{-1/4}(\gamma-\eta)>0 .                  \tag{10}
\]
Equations (8)–(10) locate the failure: complete forward dissipation of order one, zero bulk sign dissipation, and a negative first transport of order \(T^{1/4}\) after a perfect visit payment. The receiver accumulates a negative height of order \(T/\sqrt n\) per site through nearly constant increments. The finite-rank invariant cells and the planted axis are features of this reflection. Equation (10) refutes a reflection-uniform lag-to-joint implication; it supplies no prime or square-Paley counterexample and no growing-energy prime conclusion.

## 6. Exact prime checks and the separate model replay

The fresh Arb replay builds the least generator and Euler symbol from integers, takes the ball DFT and inverse DFT, and advances the original warm and cold inputs, cold through \(b+1\). After computing an update at point midpoints it adds the Euclidean norm of the output radii to the inherited Euclidean error, using nonexpansiveness. Each warm occupation adds its current state error coordinatewise by the 1-Lipschitz property of \(A_t\). The support, terminal cut and all visit decisions used in the program have strict interval margins. For each earlier row it verifies all four pieces of (3) for every \(s=b-2,b-1,b\) and certifies the minimizing complete drop by strict interval comparison. Different objectives may select different lags. All three use \(\eta=1/200,\ L=2\). Values below are rounded from the saved outward enclosures. [Prime checker](paley-261-lag-to-terminal-visits-check.py) · [Exact-input enclosures](paley-261-lag-to-terminal-visits-balls.jsonl)

| \(p\) | \(T;\ [l,b]\) | \(E_b\) | \(\lvert S_L\rvert=\lvert S\rvert\) | Visiting rows (site incidences) | \(W_L\) | Best complete drops, all earlier rows | Best complete drops, visiting rows | Best receiver sign losses, visiting rows |
|---:|:---|---:|---:|:---|---:|---:|---:|---:|
| 137 | 5; [3,20] | 5.5530 | 10 | none (0) | 0 | 1.1611101 | 0 | 0 |
| 5077 | 14; [4,56] | 5.6252 | 176 | 4 (2) | 0.00000874413 | 1.0287264 | 0.14434349 | 0.0001848964 |
| 8669 | 17; [5,68] | 5.6107 | 206 | 5,6,7 (6) | 0.000136117 | 0.9044702 | 0.28023246 | 0.0019325574 |

At \(5077\) the optimal complete price restricted to the one visiting time is over \(780\) times the optimal restricted sign loss and over \(16{,}500\) times the weighted visits. At \(8669\) the same two mirror sites are positive on three rows. With incidence cutoff \(\rho=1/10\) its weak squared height is \(3.43964\cdot10^{-7}\), and its strong incidence weight is \(1.91410\cdot10^{-4}\); the latter counts repeated sites. These are finite examples of where a whole-orbit lag price spends its budget.

At \(137\), (7) on the true terminal encloses the signed tangent-error sum near \(-0.04932701\), the terminal-velocity sum near \(+0.08574156\), and the left endpoint pairing near \(+0.13506857\). Their signed difference agrees; the actual first rectangle is near \(-1.17177379\). The previously audited interval is \(0.2397<-B^c-D-C_v-X_+-2Q_c<0.2399\) with \(0.75822<H<0.75824\) once the finite corrections are restored. This prime excludes exact nonpositive domination on the empty receiver-visit history. It leaves the prime asymptotic rate open. [R260 independent enclosure](gpt-independent-audit-260.md#numerical-and-model-scope)

A separate binary64 five-cell replay uses \(\eta=0.1\) and \(s_t=b\) throughout, including \(x_{b+1}\). For \(m=2^{10},2^{14},2^{18},2^{20}\) the full-drop sums are \(0.282006,0.301263,0.308849,0.310687\), respectively. At the last size the root and mean parts are \(0.155550\) and \(0.155137\); \(X_+/T^{1/4}=-1.388689\) and the charged residual divided by \(T^{1/4}\) is \(1.052959\). The corresponding analytic limits are \(-1.393243\) and \(1.056884\). This checks the signs and normalizations in a model with its own forward and backward orbits. The limit proof is (8)–(10). [Model checker](paley-261-lag-to-terminal-visits-walsh.py) · [Binary64 output](paley-261-lag-to-terminal-visits-walsh.jsonl)

## Verdict

**Hold the prime joint estimate.** Equation (4) verifies the proposed terminal-weighted lag inequality. Equation (5) gives a sufficient rate to pay positive visits and their propagated affine cost. The comparison family shows that even the best possible visit payment and a bounded sum of complete lag drops can coexist with a positive decision-scale charged residual. The honest empty-visit prime \(137\) already rules out exact domination. A uniform prime payment and the signed first-rectangle saving with its full debit remain open for \(E_b\asymp\sqrt T\) and \(E_b/\sqrt T\to\infty,\ E_b\le8T\). The branch \(E_b=o(\sqrt T)\) follows directly from \(H\le\sqrt{E_b}\). The ordinary prime theta limit remains open.

**One next discriminator.** Test the signed projection of the *outgoing prime velocity* on a persistently negative receiver. Start with honest empty visits and the original \(v\), on subsequences for which \(\left|\sum_I\langle\delta_t-\delta_b,v\rangle\right|=o(T^{1/4})\). In this specific regime (2) and the forward telescope give
\[
 B^c+X_+
 =\langle x_l+|x_a|,v\rangle+(d-1)\langle\delta_b,v\rangle
     +\sum_I\langle\delta_t-\delta_b,v\rangle+O(1+G^2).
\]
Thus the arithmetic question is whether
\[
 -(d-1)\langle\delta_b,v\rangle
 \le D+C_v+\langle x_l+|x_a|,v\rangle+o(T^{1/4})
\]
in that regime. It tests a projected speed to precision \(o(T^{-3/4})\), retaining the signed prefix via the displayed comparison and every original debit. A prime proof would exclude the coherent-drift mechanism in this subcase. A positive decision-scale violation under the same hypotheses along infinitely many primes would violate the original charged first tail there. If projected increments vary at decision scale the velocity substitution costs that variation and the signed transport test (1) remains. No investigation of this next prime estimate was launched.

### Replay commands and artifact digests

| Owned artifact | SHA-256 |
|---|---|
| `paley-261-lag-to-terminal-visits-check.py` | `2b75bf119e035ba3d0328400b39a254c1d0a5ade7353616966aad402f8dc053e` |
| `paley-261-lag-to-terminal-visits-balls.jsonl` | `416a39a42deafdaa2d279c38d331608afe0efb952fbeda72fbbb23e1ad0ead8b` |
| `paley-261-lag-to-terminal-visits-walsh.py` | `11fd7fee68fa5ad39ee029fd1d9a686667096aaf0d69019db94ee76ccdc2e82e` |
| `paley-261-lag-to-terminal-visits-walsh.jsonl` | `e2ae99b890940e333268194a491391edad5a876e6b520a473d868e0cc53a6040` |

The last command prints the final report digest, which is supplied with the handback.

Run from the repository root. The prime replay uses Python-FLINT 0.9.0; the model replay uses NumPy. The comparisons use temporary files and preserve the archived outputs.

```sh
python3 scripts/research_index.py
python3 scripts/round_review.py check --current
(
  set -eu
  tmpdir261=$(mktemp -d)
  trap 'rm -rf "$tmpdir261"' EXIT
  .venv/bin/python -B research/paley-261-lag-to-terminal-visits-check.py > "$tmpdir261/prime.jsonl"
  cmp "$tmpdir261/prime.jsonl" research/paley-261-lag-to-terminal-visits-balls.jsonl
  OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-261-lag-to-terminal-visits-walsh.py > "$tmpdir261/model.jsonl"
  cmp "$tmpdir261/model.jsonl" research/paley-261-lag-to-terminal-visits-walsh.jsonl
  pandoc -f markdown+tex_math_single_backslash -t json research/gpt-lag-to-terminal-visits-261.md > "$tmpdir261/report.json"
)
shasum -a 256 research/gpt-lag-to-terminal-visits-261.md research/paley-261-lag-to-terminal-visits-*
```
