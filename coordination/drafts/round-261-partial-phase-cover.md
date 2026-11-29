# A partial cold phase cover with weighted mismatch

Post-dispatch calculation pending independent review. Keep R260's exact cold and warm inputs, all original charges in the credited hinge \(g\), \(H=\|g\|\), and \(v=g/H\) when \(H>0\). Let \(V\subseteq S=\operatorname{supp}g\) be an even receiver, for example the retained terminal slice of the [lag calculation](round-261-lag-to-terminal-visits.md). Allow a subset \(E\subseteq I\) of time rows and an even \(W\subseteq V\) of retained columns. Use \(f=1_Wv\) without renormalizing. On \(I\setminus E\) assign minus on \(W\) and use honest cold slopes elsewhere. On \(E\) use honest slopes everywhere. All marked slopes stay the actual smooth ones. Form one fixed centered adjoint \(u_t(f)\), \(L_tf=K u_{t+1}(f)\) for this whole schedule. Set
\[
 e_t=\mathbf1_{t\notin E}1_W(x_t)_+,\quad
 \Lambda(f)=\sum_I\langle e_t,u_{t+1}(f)\rangle,\quad
 X_+(f)=2\sum_{t\notin E}q_{+,t}\langle1_{P_t}k,L_tf\rangle,
\]
where \(P_t\) is the assigned bulk positive set and \(q_{+,t}\) is the true marked coefficient. The primal is unchanged. Donor sites on removed columns remain in \(P_t\) whenever their honest slope is positive. Let
\[
 D_E=\sum_{t\in E}(1+q_{+,t}^2),\qquad D_{E,W}=\sum_I\|e_t\|^2 .
\]
The exact telescope implies
\[
 \left|H+B^c(f)+D(f)+C_f+X_+(f)-\Lambda(f)\right|
 \ll 1+G^2+\frac{\|1_{S\setminus W}g\|^2}{H}+\sqrt{D_E}+\sqrt{D_{E,W}} .
 \tag{1}
\]
When \(H=0\) take the zero terminal and the zero quotient.

Indeed the exact hinge pairing on \(f\) is \(H-\|1_{S\setminus W}g\|^2/H\). On \(E\) the fixed-terminal observation loss bounds the sum of the complete root observations by \(\sqrt{2|E|}\). On \(I\setminus E\) use the fixed plus identity on \(f\), whose bulk donors give \(X_+(f)\). The static Abel estimate over the full window costs \(O(G^2)\). Its removed raw increments cost \(O((\sum_E q_{+,t}^2)^{1/2})\) by the same fixed-terminal loss. The marked and centered mean corrections have their usual bounds. Finally \(e_t\) vanishes on \(E\) and at every site where the assigned sign is plus. The centered midpoint row gives, on its support,
\[
 (L_tf)(i)=-u_{t+1}(f)(i)+2\,\Delta u_t(f)(i)-\mu_t(f).
\]
Cauchy–Schwarz, the squared increment budget and \(n\sum_t\mu_t(f)^2\le2\) yield \(F(f)=-\Lambda(f)+O(\sqrt{D_{E,W}})\). The prefix, threshold, and whole original warm occupation in (1) all use \(f\). The full \(-\Lambda(f)\) remains in the signed comparison.

## Optimizing rows, columns and the weak mismatch

Use weights \(c_t=1+q_{+,t}^2\) for a time, \(h_A=H^{-1}\sum_{i\in A}g_i^2\) for an inversion atom \(A\subseteq V\), and \(d_{tA}=\sum_{i\in A}(x_t(i))_+^2\). Apart from the fixed price of \(S\setminus V\), the minimum of the three data-dependent prices in (1), with unit coefficients, is
\[
 \inf_{\lambda,\nu>0}\left[
   \frac{\lambda+\nu}{2}+
   \min_{E,W}\left(
      \sum_{t\in E}\frac{c_t}{2\lambda}
      +\sum_{A\not\subseteq W}h_A
      +\sum_{t\notin E,\,A\subseteq W}\frac{d_{tA}}{2\nu}
   \right)\right].
 \tag{2}
\]
This follows by the scalar identity \(\sqrt z=\inf_{u>0}(u/2+z/(2u))\) and minimization over the finite row and column choices. At fixed \(\lambda,\nu\), the inner minimum is a cut in the graph with capacities \(c_t/(2\lambda)\) from the source to times, \(h_A\) from atoms to the sink, and \(d_{tA}/(2\nu)\) from time \(t\) to atom \(A\). A removed time lies on the sink side, and a removed atom lies on the source side. A visit paid by neither endpoint contributes its finite edge capacity. This combines the count-based cover and the pure squared-defect estimate, retaining the actual marked time weights. A subcritical value of (2) suffices in (1) with the other proved payments.

One simpler sufficient condition follows from the lag calculation. Let
\[
 Q=\sum_{t\in I}\sum_{i\in V}(g_i+\theta)(x_t(i))_+,\qquad
 \theta=\eta d/\sqrt n.
\]
Set \(E=\varnothing\), and remove the columns with a positive height exceeding \(\rho(g_i+\theta)\) at some time. Their squared hinge mass is at most \(Q/\rho\), while the squared defect on the remaining columns is at most \(\rho Q\). With \(Q>0\), choosing \(\rho=(Q/H^2)^{1/3}\) gives a total price \(O(Q^{2/3}/H^{1/3})\). If \(Q=0\), there is no positive defect. On a violating sequence \(H\ge cT^{1/4}\), \(Q=o(\sqrt T)\) suffices for both prices. The estimate for \(Q\) and the joint signed first rectangle, propagated defect and complete debit remain open.
