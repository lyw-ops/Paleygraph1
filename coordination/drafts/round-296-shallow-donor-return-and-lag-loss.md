# Separate direct receiver return from exterior donor work

Use the genuine R295–R296 cold and warm zero starts, \(N=T^{1/4}\), \(G=\log(2+T)\), \(a=a_0\), \(b=4T\), and the dense shallow block \(D\) selected from the original full prices and depths. Thus \(g_i\ge c\theta\) on \(D\), \(|D|\asymp\sqrt n\), and \(L_K|D|/\sqrt n\le1/4\). Keep the original two lag windows and the prime limsup at fixed sufficiently large \(M\) before \(M\to\infty\). This draft separates the energy of the repeated response from \(D\) from the signed donor input that is still required. It awaits independent review. [Original diffuse receiver block](round-296-diffuse-priced-receiver-negative-strip.md) · [Unmasked exterior donor band](round-296-diffuse-shallow-exterior-signed-donors.md)

## Test the actual shallow increment

Write \(U=A_b^x-A_a^x\), \(r=U|_D\), and \(E=D^c\). Here \(r\) is the endpoint increment, with \(r_i=g_i+\theta+\Omega_i+(x_a(i))_+\) on \(D\), so \(\|r\|_2\asymp N\). Use \(h=K_{E,D}r\). The actual cold phase gives
\[
 -\langle h,U|_E\rangle
   =\langle r,(I+K_{DD})r\rangle-\langle r,((I+K)U)|_D\rangle
   \gg N^2 .
                                                                    \tag{1}
\]
Indeed \(I+K_{DD}\succeq 3I/4\), and \((I+K)U=J_0 U+2Q_+^0(\delta_b^x-\delta_a^x)\) has norm \(O(N^{1/4}+1)=o(N)\), including its constant term.

The earlier depth and persistence selection applies here with \(R=-h/N\). This has counting norm \(O(1)\) and sup norm \(O(n^{-1/4})\). Its positive work before selection is \(\gg N\) by (1). Thus one obtains a single sign of \(U\) on \(F\subset E\) with
\[
 W=-\langle h_F,U_F\rangle\gg N^2,\qquad
 h_iU_i<0,\quad |h_i|\gg N^2/\sqrt n,\quad
                   c_0/T\le |U_i|\le C_0/\sqrt T\quad(i\in F).
\]
One can keep the same selected-site persistence conditions on the two actual floors and subintervals. All components of \(U\), including those off \(D\cup F\), remain the true physical difference. No row comparison of \(Y\) is used. [Selection and count of favorable donors](round-296-diffuse-shallow-exterior-signed-donors.md#put-the-work-on-one-sign-and-on-an-actual-depth-band)

## Separate direct return from the other inputs

Fix \(0<\gamma<1/8\). Partition \(F\) into blocks of cardinality at most \(\gamma\sqrt n/L_K\), each inside one dyadic band of \(|h|\). Let \(K_{\mathcal P}\) be the block diagonal part of \(K_{FF}\) for these blocks, \(K_{\rm off}=K_{FF}-K_{\mathcal P}\), \(M_F=I+K_{\mathcal P}\), and \(P_F=M_F^{-1}\). Put \(H_F=D^c\setminus F\), \(p_F=P_Fh_F\), and
\[
                      B_D(F)=\langle h_F,P_F h_F\rangle .
\]
The return \(B_D(F)\) depends only on the shallow increment on \(D\) and the compression on \(F\). It is nonnegative and obeys
\[
 \frac{\|h_F\|^2}{1+\gamma}\le B_D(F)\le \frac{\|h_F\|^2}{1-\gamma}.
                                                                    \tag{2}
\]
Neumann's estimate in the sup norm on each block gives \(|(p_F)_i-h_i|\le2\gamma |h_i|/(1-\gamma)\), since the absolute values of \(h\) vary by at most a factor of two there. In particular \(p_F\) and \(h_F\) have the same sign. These bounds do not depend on the number of blocks.

For either true floor \(r'\) and each original lag \(k\), put \(V=A_{b-k}^{r'}-A_{a-k}^{r'}\). The physical lag and same-start estimates give \(\|V-U\|=O(N/\sqrt G+1)\), and the exact phase gives \(\|(I+K)V\|=O(N^{1/4}+1)\). In the latter estimate the early energy and speed bound the mean and the late mean is bounded. Define the input not from \(D\) by
\[
                         b_F=K_{F,H_F}V_{H_F}+K_{\rm off}V_F.
\]
On \(F\), the phase equation is
\[
 M_F V_F=-h_F-b_F+e_F,\qquad
 e_F=((I+K)V)|_F-K_{F,D}(V_D-r),\qquad \|e_F\|=O(N/\sqrt G+N^{1/4}).
\]
For \(W_k=-\langle h_F,V_F\rangle\), this yields
\[
 \boxed{\quad W_k=B_D(F)+\langle p_F,b_F\rangle
                                    +O(N^2/\sqrt G+N^{5/4}).\quad}     \tag{3}
\]
In particular the discrepancy from the direct return is the signed contribution from outside \(D\) and between distinct donor blocks. The error uses the full norm of the block-diagonal inverse. Neither per-block error accumulation nor any approximation of the lag labels is needed.

There is also an exact square identity with the same input:
\[
 \begin{split}
 \langle V_F,M_F V_F\rangle-2W_k+B_D(F)
 &=\|M_F^{1/2}(V_F+P_Fh_F)\|^2\\
 &=\|P_F^{1/2}(b_F-e_F)\|^2
 \ \ge\ \frac{(W_k-B_D(F))^2}{B_D(F)} .
 \end{split}                                                        \tag{4}
\]
The fraction follows from Cauchy–Schwarz and \(B_D(F)>0\). In particular a decision-size discrepancy in (3) forces an order-\(N^2\) squared input in (4). The direct return in (2) has already been charged in this square identity.

## Compare the exact input with the original lag loss

For a fixed \(0<\varepsilon_0<1/2\) and \(\gamma\) sufficiently small in terms of \(\varepsilon_0\), split the favorable sites by \(|U_i|/|h_i|\). One of the ranges above \(1+\varepsilon_0\), below \(1-\varepsilon_0\), or in between carries a fixed fraction of \(W\). Repeat (2)–(4) on that range. The two outer ranges give \(W-B_D(F)\) of the corresponding sign and of magnitude \(\gg_{\varepsilon_0}N^2\), because \(W\gg N^2\) and \(\|U_F\|=O(N)\) imply \(\|h_F\|\gg N\). On the middle range \(|W-B_D(F)|\ll(\varepsilon_0+\gamma)\|h_F\|^2\). Thus the remaining possibilities have either quantitatively matched amplitudes or a specified sign of net input outside the direct return.

For comparison, the nonnegative total same-floor midpoint loss of the long displacement \(d_s=x_{s+b-a}^{r'}-x_s^{r'}\) over either actual lag window is \(O(N^2/\sqrt G)\). It telescopes the squared lag norm, and the endpoint variation of \(d_s\) is \(O(\sqrt q+q/N)\) with \(\|d_s\|=O(N)\). The loss pays the squared lag velocity and the scalar activation defect at each clock. In an outer range above, (4) instead requires order \(N^2\) input after the direct return, even at a single actual lag. So the genuine total lag loss alone is too small to upper-bound that required squared input. This leaves two separate tasks: control the matched return on true donors, and control the signed sum of the two terms of \(b_F\) in the outer ranges. The large-first-norm obstruction and the full original R287 (7) remain open. [The actual midpoint lag loss](round-296-deep-price-common-exterior-time-gate.md#a-dyadic-lag-budget-for-all-four-physical-pairings) · [Original signed score](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## A receiver-compression test for net work between exterior blocks

Let \(B\) be the dense even set of shallow rows after the late strip restriction and before the small receiver block is chosen, and put \(u=U|_B\). Thus \(u_i\asymp\theta\) on \(B\). Suppose the compression of \(K_{BB}\) to even rows has norm at least a fixed \(c_*>0\). Then for every sufficiently small fixed \(d>0\) one can choose an even \(D\subseteq B\) with \(|D|\le d\sqrt n\) and
\[
   |q_D|:=|\langle U_D,K_{DD}U_D\rangle|\gg_{c_*} d^2 N^2 .
                                                                    \tag{5}
\]
To prove this, a unit even eigenvector \(z\) of \(K_{BB}\) with \(|\lambda|\ge c_*\) has \(\|z\|_\infty\ll_{c_*} n^{-1/4}\) by entrywise flatness and \(|B|=O(\sqrt n)\). Thus \(\|z/u\|_\infty\ll_{c_*} N^{-1}\). Integrating the signed level sets of \(z/u\) shows that some even subset \(A\subset B\) has \(|\langle U_A,K_{AA}U_A\rangle|\gg_{c_*}N^2\): a Paley pairing between two subsets is bounded by a fixed multiple of the largest such quadratic form, by splitting off their intersection and using the quadratic forms of unions of disjoint pieces. Now partition \(A\) into \(O(d^{-1})\) even pieces of size at most \(d\sqrt n/2\). A large term in the expansion on these pieces gives (5) on one piece or a union of two. The lower bound and entrywise flatness imply \(|D|\gg_{c_*}d\sqrt n\).

Use this \(D\) in (1)–(4) with \(F=E\), partitioning all exterior rows, including the mark. For zero values of \(h\) the blocks can be chosen separately. Then \(H_F=\varnothing\), and exact Paley orthogonality gives
\[
 \|h\|^2=\|r\|^2-\|K_{DD}r\|^2-\langle r,(J_0)_{DD}r\rangle .
\]
Subtract this from (1). The resulting difference is \(q_D+\|K_{DD}r\|^2+\langle r,(J_0)_{DD}r\rangle+o(N^2)\). The last constant-projector term is \(o(N^2)\), and \(\|K_{DD}r\|^2=O(d^3N^2)\). Fix \(d\) small in terms of (5), then choose the exterior block cap \(\gamma\) sufficiently small that \(O(\gamma\|h\|^2)=O(\gamma dN^2)\) also lies below the margin in (5). By (2)–(3), on every original lag and both floors,
\[
 \operatorname{sgn}(q_D)\,\langle p_F,K_{\rm off}V_F\rangle
                                 \gg_{c_*,d} N^2 .                    \tag{6}
\]
This branch forces a definite signed contribution between distinct exterior blocks without an amplitude-ratio hypothesis. If instead the even compression on the dense \(B\) has norm \(o(1)\), the same computation with \(D=B\) gives \(W-B_D(E)=O(\gamma N^2)+o(N^2)\), since the receiver quadratic and squared return on \(B\) both vanish at scale \(N^2\). Thus the even compression decides which test is needed. In the small-compression branch the large exterior work can be accounted for by the direct return at this scale. The bound excluding that case and the bound on (6) for the actual donor trace remain open.

## Finite replay

The checker uses the original shallow receiver pairs and the actual cold and warm paths at \(p=389,2069\), with two illustrative lags in the original clock convention. It certifies the return, its two exterior inputs, the completed square and the actual same-floor loss with 1024-bit Arb intervals. With singleton blocks covering the whole exterior, the receiver quadratic, phase term and work minus direct return are approximately \((-0.00104446,0.00808979,-0.00894837)\) at \(p=389\) and \((0.00035966,0.00485409,-0.00446884)\) at \(p=2069\). The phase term still affects the sign at these sizes. The sign inference in (6) uses the growing-prime error and the fixed margin in (5). [Replay](round-296-shallow-donor-return-and-lag-loss-check.py)
