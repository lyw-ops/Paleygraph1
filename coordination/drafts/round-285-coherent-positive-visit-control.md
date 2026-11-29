# Persistent positive visits in the coherent reflection control

Post-dispatch calculation for **cand:delayed-window-negative-tail**, pending independent review. This applies the physical test of [R285 (10)](../../research/gpt-signed-cold-bulk-occupation-285.md) to the known flat centered coherent Walsh reflection of [R218](../roadmaps/delayed-window-signed-sector-obstruction.md#an-exact-coherent-reflection-obstruction-at-the-same-window). The test uses its actual cold and warm zero starts, physical time blocks, signed compensated adjoint and full receiver price. The narrow coefficient cutoff is calibrated to the flat entry bound for this model, as specified below. The model has a planted negative direction. Its scope is the physical cold-visit comparison for this reflection and does not include the prime Legendre phase or the inherited first-rectangle transfer.

## Actual orbits and the physical sender in this model

Let \(m=2^k\to\infty\), \(n=2m^2\), \(T=\lceil n^{1/3}\rceil\), and use the original \(a_0,b,d_0=b-a_0,G,q\). Put \(\gamma_*=\sqrt2-1\) and fix \(0<\eta<\gamma_*\). The model has five invariant physical cells: the mark \(0\), the nonroot planted axis \(A\setminus\{0\}\), the other axis \(A'\), and the two equal exterior sign cells \(E_+,E_-\). Here \(|A|=|A'|=m\) and \(|E_\pm|=m^2-m\). In normalized counting coordinates \(K\) kills \(j\), reflects the normalized centered axis \(V\) into \(-V\), swaps \(U_0,W_0\), and fixes the remaining orthogonal direction \(V_1\) in the centered five-cell space. Use the same \(V,U_0,W_0,V_1\) as [R254's forward calculation](../../research/gpt-positive-floor-adjoint-credit-254.md#an-exterior-obstruction-with-a-genuine-forward-and-backward-orbit-in-the-walsh-control).

The R254 forward asymptotics give the genuine receiver \(S=A\setminus\{0\}\), \(v=\mathbf1_S/\sqrt{m-1}\), with both orbits negative on \(S\) for \(t\ge1\). The terminal value on \(S\) is \(-r\), where \(r=(\gamma_*+o(1))d_0/\sqrt n\). The cold value at \(a_0\) there is \(O(a_0/m)\) in modulus. The warm positive factor is at most \(1/\sqrt{nT}\) there and the warm positive state vanishes, so \(\beta=0\). On the exterior the cold states are \(\pm 2(1-2^{-t})/\sqrt n+o(n^{-1/2})\) uniformly for \(t\le b\). The mark states are \(o(1)\), and on \(A'\) the cold state is at least \(-O(1/m)\). The exact \(A'\) row in R254 also gives a positive part growing by at most \(O(1/m)\) per step, since its mean correction is \(O(1/m)\) and its activation at one site differs from the absolute value by at most \(2/\sqrt{nT}\). Thus both terminal norms are \(O(T/\sqrt m)=O(N_T)\), and the planted axis alone gives a lower bound of that order.

On \(S\), \(W_i=O(1/m)\) from the warm floor bound and zero cold visits, while \(U_i=r+o(r)\). On \(A'\) and the exterior, all cold negative factors are \(O(1/m)\). At the mark the physical occupation statistic satisfies \(W(0)\gtrsim a_0\) and the factor change is bounded. Hence for every sufficiently large fixed \(M\), eventually the R283 physical set \(E\) equals \(S\), and its high complement \(C\) is empty. Indeed the two off-axis bulk types fall below \(M^{-3}/T\), the mark fails the \(W\)-gate, and \(S\) passes the gate and both height cuts. The shallow-to-deep threshold satisfies \(t_1>r\) eventually because \(2L_K(m-1)r/(\eta d_0)=(\sqrt2\gamma_*/\eta+o(1))L_K\) and the norm of any row of \(K\) gives \(L_K\ge1-o(1)\). The remaining \(u_2\) is the bounded marked height. On \(S\), \(u_1=r\), the water-level row \(B\) vanishes, and \(m_0=1\). Thus the actual donor mask \(a=\mathbf1_S\).

The mark fails both \(W\le M^3|U|\) and the original \(W\le G^3|F|\) gate eventually. Consequently \(d^*=0\), and the deep part of \(b_i\) is a marked column of size \(O(1/m)\) on \(S\). For the term \(KB\), the cap gives \(\|B\|_1=O(T)\) and \(B_0=O(1)\). The exact cell-invariant \(S\) row of \(K\) has coefficient \(O(1/m)\) at the mark and \(O(1/m^2)\) on the other cells outside \(S\), as follows from \(K=I-jj^*-2VV^*-(U_0-W_0)(U_0-W_0)^*\) on the five-cell space. Hence \((KB)_i=O(1/m+T/m^2)=o(r)\) there. The full physical price satisfies
\[
 \pi_i=(\eta+o(1))d_0/\sqrt n\quad(i\in S),\qquad
 P_M^*=(\eta+o(1))d_0/\sqrt{2m}.
 \tag{1}
\]

For the analog of the even narrow window, use the constant cell direction \(v\) in \(E=S\). The cell formula gives \(K_{SS}v= -\kappa v\) with \(\kappa=(1-1/m)(1-m/n)\), so \(v\) lies in the fixed closed window eventually. The physical input height on \(S\) is \(g_i+\theta+\beta_i=r+o(r)\). The Schur vector is supported on \(S\) and has constant value \((r+o(r))/\kappa\). Center \(K\operatorname{diag}(a)K\) exactly as in R283 and delete its diagonal. Since all entries are \(O(1/m)\) by flatness and \(|E|=m-1\), a cutoff of the form \(D/m\) with a sufficiently large fixed \(D\) keeps every off-diagonal entry in this control. It is the order of the R283 cutoff because \(\|a-\bar a\|/\sqrt n\asymp m^{-1/2}\) and \(n^{-1/4}\asymp m^{-1/2}\). Use the empty donor–receiver displacement deletion. On \(S\) the retained field is \(z_i=r+o(r)>0\), because the diagonal costs only \(O(r/m)\) and the mean projector correction costs \(O(r/m)\). Also \(g_i+\pi_i=r+o(r)\). The actual early mean \(f\) on \(S\) has value \(r+o(r)\), using the same \(q\) as R285. Therefore the actual analog of the frozen multiplier gives \(\nu Kf=-(1+o(1))v\), and
\[
 D_f=aK(\nu Kf)=(1+o(1))v.
 \tag{2}
\]

## The compensated adjoint on the persistent positive cell

The mark is the whole large-\(W\) set \(J\) for this control eventually. The mark belongs because its occupation is \(\gtrsim a_0\) and the R284 cutoff is \(O(1)\). Its bound follows from \(\|W\|=O(a_0N_T)\), obtained from the critical endpoint norms, the endpoint lag bound and the definition of \(\alpha\) in \(W\). By the cardinality estimate of R284 (5), no whole nonmark cell can belong, since each has size at least \(m-1\) and the cutoff allows at most \(1+\sqrt n/[8(1+L_K)]\) sites. The cell values are constant.

Put \(V_-=(U_0-W_0)/\sqrt2\) and \(\sigma=V(0)/V_-(0)\). On the five-cell space the negative sector is spanned by \(V,V_-\), so \(R_J\) there projects onto the direction \(V-\sigma V_-\). From (2),
\[
 w_J=(1+o(1))(V-\sigma V_-),\qquad
 \sigma/\sqrt2=\sqrt{1-m/n}/\sqrt{m-1}.
\]
In particular \(\|w_J\|_\infty=O(m^{-1/2})=O(T^{-3/4})\). Thus the additional R285 cut at \(G/\sqrt T\) is empty. On \(E_+\) the adjoint equals
\[
 w_J(i)=\left(1/\sqrt2-1/2+o(1)\right)m^{-3/2}>0 .
\]
The cold state is strictly positive there at every time in \(I\) for large \(m\). Thus \(A_t^I=0\) throughout this cell and \(L_t=0\) for every tested time. Every visit on \(E_+\) is retained by the relative depth cutoff of R285. The late taper has total weight \(d_0+O(q+1)\), and the cold positive factor on \(E_+\) is \((2+o(1))/\sqrt n\) uniformly on \(I\). Its contribution to the kept signed score is
\[
 \big(\gamma_*+o(1)\big)d_0/\sqrt{2m}.                                \tag{3}
\]

To check the other signed parts, the physical telescope in R284 gives \(\|Q_-O_h-U\|=o(N_T)\) here, by the actual speeds, endpoint energy and negative-factor identities. This step only uses the centered reflection and the real trajectory. Since \(U=r\sqrt{m-1}\,v+O(1)\) in counting norm, the whole signed score has the same leading term as (3). The mark has zero adjoint, \(S\) has no cold visits, and \(E_-\) has no positive cold visits. The contribution from \(A'\) is therefore \(o(N_T)\). A site-time restriction of \(A'\) also costs \(o(N_T)\) in absolute value, since the adjoint is constant on that cell and the occupations and taper are nonnegative. Hence
\[
 \frac{B_{\rm keep}-P_M^*}{N_T}
   \ \longrightarrow\ 4\,2^{-1/4}(\sqrt2-1-\eta)>0
\]
in this reflection model. The persistent positive visits alone give the decision-size contribution. This locates a specific insufficiency of the physical depth gate plus flat centered reflection bounds, with actual zero-start orbits on both floors. The corresponding comparison for the prime Paley operator needs an additional constraint on the genuine Legendre trajectory.

## Finite diagnostics

A double-precision in-memory calculation used the existing [five-cell constructor](../roadmaps/delayed-window-signed-sector-check.py), \(\eta=0.1\), \(M=8\), and the valid flatness upper constant \(L_K\le10\) in the thresholds. It rebuilt both zero starts, \(W,E,a\), the original price, the constant narrow Schur mode and its diagonal cut, the frozen receiver multiplier, the two actual lag blocks, the compensated adjoint and the R285 relative visit cutoff. In the listed inputs \(J=\{0\}\), the amplitude deletion is empty, and the entire positive exterior is kept. Scores are divided by \(N_T\).

| Model \(m\) | \(T\) | Full price | Kept signed score | Contribution from \(E_+\) |
|---:|---:|---:|---:|---:|
| 65,536 | 2,048 | 0.334508 | 1.380868 | 1.380868 |
| 262,144 | 5,161 | 0.335219 | 1.385621 | 1.385621 |
| 1,048,576 | 13,004 | 0.335621 | 1.388398 | 1.388398 |

At the smaller diagnostic \(m=16{,}384\), the physical sender still includes one nonplanted cell for this \(M\). That input does not use the \(E=S\) formula and is omitted from the table. The limiting expression above follows from the analytic five-cell calculation.
