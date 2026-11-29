# Endpoint-relative adjoint compression and the signed cost of sparse columns

Post-dispatch calculation for **cand:delayed-window-negative-tail**, pending independent review. Keep the genuine critical decision family, both actual separated blocks and the complete original \(P_M^*\) of [R284 (10)](../../research/gpt-signed-lag-two-shift-284.md). All norms count sites. Write \(d=Q_-O_h\), \(D_f=aK(\nu Kf)\), \(w_J=R_JD_f\), \(U=A_b-A_{a_0}\), and \(N_T=T^{1/4}\). The mark/high-\(W\) set \(J\) and its compression are exactly those of R284 (5), (7). The actual \(\nu\), \(a\), \(O_h\) and both signs of the forcing remain in the comparison. Take the qualifying-prime limsup first at each sufficiently large fixed \(M\).

## A signed coordinate price for sparse compensated deletions

The endpoint estimates of R284 give
\[
 \|R_Jd-U\|\ll_{\eta,\varepsilon} N_T/G .
 \tag{1}
\]
Indeed \(d-(\mathbb E_h A_{b-k}-A_{a_0})\) costs \(O(1+T^{1/16})\). The speed at the late endpoint and the factor Lipschitz bound give \(\|\mathbb E_h A_{b-k}-A_b\|\ll q/N_T\ll N_T/G\). The entire projected correction \(\|\Pi_Jd\|\ll T^{5/28}\) has the same upper price eventually. In particular (1) uses signed \(U\), with no absolute values on the endpoint difference before it is paired.

For any \(B\subset J^c\) with \(|B|=o(\sqrt n)\), put \(R_{J\cup B}\) as in R284 (7). Denote its Schur matrix by \(C_B=I_B^*R_J I_B\). Flatness and \(|J|=O(\sqrt n)\) give
\[
 \left\|C_B-\tfrac12 I_B\right\|
 \le \tfrac12 |B|(L_K/\sqrt n+1/n)
      +\|G_J^{-1}\||B||J|(L_K/\sqrt n+1/n)^2/4
 \ll |B|/\sqrt n .
\]
In fact \(I_B^*Q_-I_B=I_B/2-I_B^*(K+jj^*)I_B/2\), and the second term bounds the rank correction by the squared Frobenius norm of \(I_B^*Q_-I_J\). Thus \(C_B^{-1}=2I_B+O(|B|/\sqrt n)\) in operator norm. For \(w_{J\cup B}=R_{J\cup B}D_f\) the exact difference is
\[
 \langle w_J,O_h\rangle-\langle w_{J\cup B},O_h\rangle
   =\langle I_B^*w_J,C_B^{-1}I_B^*R_Jd\rangle
   =2\sum_{i\in B}w_J(i)U_i
       +O_{\eta,\varepsilon}\left(N_T/G+N_T|B|/\sqrt n\right).
 \tag{2}
\]
The nested projection identity proves the first equality and (1), \(\|w_J\|=O(1)\), \(\|R_Jd\|=O(N_T)\) give the second. The estimate is uniform in adaptive \(B\). Consequently a sparse set on which \(w_J(i)U_i\le0\) can be eliminated for a **sufficient upper test** by increasing the signed score up to subcritical error. For a general sparse set, (2) retains the possibly decision-scale signed product. Neither calculation pays the raw occupation on that set by itself.

## A smaller cutoff at small actual endpoint changes

Let \(L=\sqrt G\) and \(b_*=C_*'n^{-1/4}\) with a sufficiently large fixed constant \(C_*'\). Define
\[
 B=\{i\notin J: |w_J(i)|> b_*+(L/N_T)|U_i|\},\qquad J'=J\cup B.
\]
The counting norm of \(w_J\) gives \(|B|\le (C_*')^{-2}\|w_J\|^2\sqrt n\). Choose \(C_*'\) using the uniform bound on \(\|D_f\|\), so \(|B|\le\sqrt n/[8(1+L_K)]\). Then the compression for \(J'\) has a uniformly bounded inverse by the same flatness estimate as R284 (7). On \(B\),
\[
 \|\mathbf1_B U\|\le (N_T/L)\|\mathbf1_Bw_J\| .
\]
Together with (1), this pays \(\|I_B^*R_Jd\|\ll N_T/\sqrt G\). Here \(|B|\) may have order \(\sqrt n\). Use the **exact** inverse expression in (2), which still applies since \(G_{J'}\) has a uniform spectral lower bound, and the resulting Schur matrix \(C_B\) does too. The signed score changes by \(O_{\eta,\varepsilon}(N_T/\sqrt G)\), irrespective of its sign. In particular the positive-part comparison after the same complete \(P_M^*\) has the same normalized iterated limit.

The new adjoint obeys
\[
 |w_{J'}(i)|\ll_{\eta,\varepsilon} n^{-1/4}+(\sqrt G/N_T)|U_i|
 \quad\text{on every site.}                                           \tag{3}
\]
Indeed \(w_J-w_{J'}=R_J I_B C_B^{-1}I_B^*w_J\). For \(i\notin J'\), the kernel bound \(\sup_{b\in B}|(R_J)_{ib}|\ll n^{-1/2}\) follows from the direct off-diagonal \(Q_-\) entry and the \(O(|J|/n)\) correction through \(G_J^{-1}\). Thus the pointwise correction is \(O_{\eta,\varepsilon}(\sqrt{|B|/n})=O_{\eta,\varepsilon}(n^{-1/4})\). The old adjoint already obeys the threshold at such \(i\), and the new one is zero on \(J'\). This uses the full compensated projection in (3).

All retained sites remain outside the original high-\(W\) set, and \(O_h=0\) on \(S\). On sites with \(|U_i|\le T^{-1/2}/\sqrt G\) the new adjoint is \(O_{\eta,\varepsilon}(T^{-3/4})\). A part of the actual tapered occupation on these sites of total mass \(o(T)\) costs \(o(N_T)\) even in absolute signed value. The comparison on the remaining tapered cold occupation against \(P_M^*\) stays open.

## Finite checks

An in-memory 1024-bit replay used the frozen R283 receiver and price and the R284 actual time blocks on five archived allocations at \(p=53,97,181\). With an illustrative relative parameter \(0.08\), the control chose a threshold between the two largest distinct positive levels of \(|w_J|-0.08|U|/N_T\). Four allocations produced nonempty reflected pairs and one gave an empty cut. The control verified the nested projection, its off-set absolute bound, the restricted endpoint norm bound and both parts of the estimate in (2) with measured Schur and endpoint errors. At \(p=97,M=2\), for \(B=\{16,32\}\), the exact score difference was about \(0.1352783\), and \(2\sum_B w_J U\) was about \(0.2042183\). Their difference exercises the need to retain both error terms on finite inputs. The limits and rates in (1)–(3) are analytic.
