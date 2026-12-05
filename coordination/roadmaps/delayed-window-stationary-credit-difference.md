# The credited tail after subtracting stationary activation

The exact projection of the original positive credit separates a stationary negative contribution from the response to a signed change in positive activation. In the critical energy regime, the constant part of that change is small compared with every fixed tail threshold. This gives a directional stationary test and a separate transport test with the full credit present. The deductions await independent review.

## The exact score

Use the floors, window, positive-floor orbit \(z_t\), damped zero-floor reference \(w\), and counting units from the [mixed-floor comparison](delayed-window-stationary-phase-credit.md). Thus \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), \(c=1/b\), and \(M=1+\|w\|^2\). Write \(j=\mathbf1/\sqrt n\), \(J=jj^{\mathsf T}\), \(P_\pm=(I-J\pm K)/2\), and \(q=d/\sqrt n\). Set
\[
 U=\tfrac12(\Phi^0(w)+w),\quad N=\tfrac12(\Phi^0(w)-w),\quad
 D=d-1,\quad C=\sum_{a<t<b}A_{+,t},\quad R=C-DU,\quad \beta=\frac{D}{b+1}.
\]
The stationary equation gives \(P_-U=-cP_-w\), \(P_-N=-(1+c)P_-w\), and \(P_+N=cP_+w\). With \(Y=A_{-,b-1}-A_{-,a}\) and \(Y_0=Y-\beta N\), the actual orbit satisfies
\[
 P_-C=P_-Y,\qquad P_-R=P_-Y_0 .                                    \tag{1}
\]
For the first identity, \(P_-v_t=-P_-A_{+,t}\) and \(A_{-,t}=A_{+,t}-z_t\) give \(P_-(A_{-,t}-A_{-,t-1})=P_-A_{+,t}\). Sum this over the charged times. The second identity follows from \(DP_-U=\beta P_-N\).

Off the mark define the original score \(Z=(-z_b)_+-|z_a|-C\) and the stationary correction
\[
 V=-\tfrac12 K(C-DU)-\tfrac12(C+DU)-(z_a)_+ .                         \tag{2}
\]
Then the exact identity is
\[
 Z=\beta w_-^{\rm bulk}+V+\mu j+e,\qquad
 \mu=\langle j,Y_0\rangle-\tfrac12\langle j,R\rangle,
 \quad e=P_+Y_0+(-z_b)_+-A_{-,b-1}+A_{-,a}-(-z_a)_+.                 \tag{3}
\]
All restrictions in (2) and (3) are on the output. In particular the marked entry is included in \(C-DU\) before applying \(K\). To obtain (3), expand \(Y_0=P_-R+P_+Y_0+JY_0\) using (1). Subtract \(C\) to get \(R/2-C=-(C+DU)/2\) and subtract the positive part of the starting state to recover \(-|z_a|\).

The endpoint replacements in \(e\) cost at most \(\|v_{b-1}\|+2\sqrt\tau\) off the mark. Also \(P_+Y_0=P_+(v_{b-1}-v_a)-\beta cP_+ w\). The [original speed estimate](delayed-window-terminal-occupation.md#%E6%9C%AB%E7%AB%AF%E9%80%9F%E5%BA%A6) bounds \(\|v_a\|=O(T^{-1/8})\), and \(\|v_{b-1}\|\le\|v_a\|\). Thus \(\|e\|_{\rm bulk}=O(T^{-1/8}+c\sqrt M)\).

The constant term admits a signed bound. Let \(\tau_*=(1-1/n)\tau\). Summation of the ordinary energy identity \(\|z_{t+1}\|^2+\|v_t\|^2=\|z_t\|^2+2(1+\tau_*-g_t^2)\) over charged times gives
\[
 \sum_{a<t<b}(g_t^2-g_w^2)
 =D(1+\tau_*-g_w^2)+\tfrac12\big(\|z_{a+1}\|^2-\|z_b\|^2-\sum_{a<t<b}\|v_t\|^2\big)=O(M).
\]
Here \(1-g_w^2=(c+c^2)\|w\|^2\). Subtract the \(O(M)\) sum of \((g_t-g_w)^2\) from the [mixed-floor squared loss](delayed-window-stationary-phase-credit.md#exact-loss-and-terminal-speeds). For \(M=O(\sqrt T)\) we have \(g_w=1+O(T^{-1/2})\), and therefore
\[
 \langle j,R\rangle=\sum_{a<t<b}(g_t-g_w)=O(M),\qquad |\mu|=O(M).    \tag{4}
\]
The constant term is \(O(T^{-1/2}q)\) pointwise at critical energy.

## Removing the marked transport input

The marked part of the same mixed-floor loss controls the **difference** of the marked positive activations. Write \(A_{+,t}(0)=e^{\gamma_t}\), \(U(0)=e^{\gamma_w}\), with \(\gamma_t=\operatorname{arsinh}(z_t(0)/2)\) and \(\gamma_w=\operatorname{arsinh}(w(0)/2)\). The marked summand is \(L_{t,0}=4(\cosh(\gamma_t-\gamma_w)-1)\). Hence
\[
 |A_{+,t}(0)-U(0)|^2=\tfrac12 A_{+,t}(0)U(0)L_{t,0} .                \tag{4a}
\]
We have \(U(0)=O(1)\) from the entry bound and \(g_w\le1\). Also \(\sum_{t<b} A_{+,t}(0)=O(T)\). Indeed \(|K\Phi^\tau(z_t)(0)|\ll g_t\) and the marked scalar recursion then give \(\sum_{t<b}|z_t(0)|\ll\sum_{t<b}g_t\ll T\). Cauchy–Schwarz in (4a), with \(\sum_{t<b}L_{t,0}=O(M)\), gives \(|R(0)|=O(\sqrt{TM})\). Thus in (2), using \(K\mathbf1_{i\ne0}R\) in place of \(KR\) changes the score by at most \(O(\sqrt{M/T}\,q)\) pointwise. At critical energy it can be absorbed by an arbitrarily small fixed threshold shift, just like (4). All local credits in (2) are still retained.

The actual tail receiver also permits a deletion at the other end of the stationary amplitudes. If \(H_L=\{i\ne0:w_-^{\rm bulk}(i)>Lq\}\), then \(U=0\) and \(R=C\) on \(H_L\). The mixed-floor bound \(\langle w_-^{\rm bulk},C\rangle=O(M)\) implies \(\|\mathbf1_{H_L}R\|_1=O(M/(Lq))\). On \(S_\eta\), where \(|S_\eta|=O_\eta(\sqrt n)\) at critical energy, the transported error has norm
\[
 \|\mathbf1_{S_\eta}K\mathbf1_{H_L}R\|
 \le \frac{\sqrt p}{n}\sqrt{|S_\eta|}\|\mathbf1_{H_L}R\|_1
 = O_\eta(T^{1/4}/L).                                               \tag{4b}
\]
This deletion is available for upper bounds on the actual receiver, for fixed sufficiently large \(L\). The high stationary amplitudes still enter \(\beta w_-^{\rm bulk}\) and the actual credit still enters the pointwise subtraction.

## Fixed-threshold consequences

Assume \(M=O(\sqrt T)\) and set \(Q=\beta w_-^{\rm bulk}\). For any fixed \(\eta>0\), (3) gives a comparison at that same threshold
\[
 \|B_\eta-[Q+V-\eta q]_+\|_{\rm bulk}=O_\eta(T^{-1/8}).              \tag{5}
\]
To see this, first compare \([Z-\eta q]_+\) and \([Z-\mu j-\eta q]_+\). Their difference is supported on \(S_{\eta/2}\) for large \(T\), since \(|\mu|/\sqrt n\le\eta q/2\). Its norm is at most \(|\mu|\sqrt{|S_{\eta/2}|/n}=O_\eta(T^{-1/4})\) by (4) and the receiver size bound. Next use the 1-Lipschitz hinge on \(e\). If one instead removes the marked input from \(V\), the additional pointwise shift from (4a) is still \(o(q)\), and its norm on \(S_{\eta/2}\) is \(O_\eta(1)\). Thus (5) holds for the unmarked version of \(V\) with error \(O_\eta(1)\), still at the same fixed threshold.

In particular, if \(\|[w_-^{\rm bulk}-\delta q]_+\|^2=o(\sqrt T)\) for all fixed \(\delta>0\), the original credited tail is equivalent to \(\|[V-\delta q]_+\|_{\rm bulk}^2=o(\sqrt T)\) for all fixed \(\delta>0\). The upper implication uses subadditivity of the positive part. The lower one uses \(Q\ge0\). This condition on the stationary state permits energy on the negative side at amplitudes below the tail threshold. It already holds under the previous positive-dominant bound \(\|w_-^{\rm bulk}\|^2=O(T^{1/4})\).

The portion of the tail above the stationary amplitude only tests \(V\) on the actual receiver. On \(S_\eta\), \(B_\eta-Q=V-\eta q+\mu j+e\). Off \(S_\eta\), the positive part of \(B_\eta-Q\) vanishes. Consequently
\[
 \big\|B_\eta-\min(B_\eta,Q)-\mathbf1_{S_\eta}[V-\eta q]_+\big\|
 =O_\eta(T^{-1/8}).                                                  \tag{6}
\]
In (6), removing the marked input and the input on \(H_L\) gives a norm error \(O_\eta(1+T^{1/4}/L)\) by (4a)–(4b). After division by \(T^{1/4}\), the error in this version can be made arbitrarily small by taking \(L\to\infty\) after the prime limit. The local subtraction still uses \(C\) from the full window.

On a subsequence with \(\|B_\eta\|^2\ge k\sqrt T\) for a fixed \(k>0\), if the response hinge on \(S_\eta\) is \(o(T^{1/4})\) in norm, the large tail has a stationary overlap \(F=\min(B_\eta,Q)\) with \(\|F\|^2\gg\sqrt T\). Its support is in the actual receiver \(S_\eta\), with \(|S_\eta|=O_\eta(\sqrt n)\). Taking a fixed \(\delta>0\) sufficiently small, the part of \(F\) on \(w_-^{\rm bulk}\le2\delta q\) has squared norm \(O_\eta(\delta^2\sqrt T)\). On the remaining coordinates \([w_-^{\rm bulk}-\delta q]_+\ge F/2\). Thus this case forces a static negative hinge of order at least \(\sqrt T\) at a fixed positive height in the original units.

## A capped source for the stationary overlap

For that same \(F\), \(P_+N=cP_+w\) and \(\langle j,N\rangle=g_w\le1\) give
\[
 -\langle F,KN\rangle=\langle F,N\rangle+O_\eta(T^{-1/2})\gg\sqrt T. \tag{7}
\]
Indeed \(F\le\beta N\) and \(\|F\|^2\gg\sqrt T\), while \(\langle j,F\rangle\le\|F\|\sqrt{|S_\eta|/n}=O_\eta(T^{-1/2})\) and \(c\|F\|\|w\|=O(T^{-1/2})\). For a fixed \(L>0\), put \(N^{(L)}=N\mathbf1_{\{i\ne0,\,N_i\le L q\}}\). The coefficient bound \(|K_{ij}|\le\sqrt p/n\) gives
\[
 \big|\langle F,K(N-N^{(L)})\rangle\big|
 \le \tfrac{\sqrt p}{n}\|F\|_1
        \Big(N(0)+\frac{\|w_-^{\rm bulk}\|^2}{Lq}\Big)
 =O_\eta(T^{-1/2}+\sqrt T/L).                                        \tag{8}
\]
Here \(\|F\|_1=O_\eta(T)\). The norm identity \(g_w^2=1-(c+c^2)\|w\|^2\) and the entry bound on \(w=(1+2c)^{-1}K\Phi^0(w)\) ensure \(w_0=O(1)\) and \(N(0)=O(1)\). Taking \(L\) a sufficiently large fixed constant preserves the lower bound in (7). Thus a stationary-overlap obstruction requires signed transport from a capped **unmarked** stationary negative source into the actual credited receiver. This does not estimate that transport at prime orders, where the prime-uniform bounds for (2) and (7) remain open. The conditional energy bound and the second ordered Jacobi estimate also remain open.

## Finite replay

The [checker](../../research/paley-delayed-stationary-credit-difference-check.py) checks (3), (4a), the finite version of (6) with its exact constant, and the stationary and capped-source identities. On all 609 target primes up to \(10{,}000\), the measured tail above \(Q\) vanishes even at threshold zero. Among these primes 604 have a nonempty actual receiver at \(\eta=0.005\). The four separately selected primes through \(1000033\) also have no measured excess at zero threshold. In the reverse square at \(997^2\), the largest pointwise excess at zero threshold is about \(0.00400 q\). At \(\eta=0.005\) the tail is again at or below \(Q\), with squared norm about \(15.28\). The capped stationary pairing at \(L=1\) is about \(15.96\) there, compared to \(16.14\) before the cap. At \(313^2\) in the reverse sign a cap at \(L=0.4\) and \(\eta=0.1\) produces a negative pairing, illustrating the need to allow sufficiently large \(L\) in (8).

The maximum counting-norm score identity residual in these runs was below \(1.2\cdot10^{-9}\). These are floating-point diagnostics at the original floor.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-stationary-credit-difference-check.py \
  --through 10000 --eta 0.005
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-stationary-credit-difference-check.py \
  --primes 997 12553 100049 1000033 --square-roots 31 127 313 997 --eta 0.005
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-stationary-credit-difference-check.py \
  --square-roots 31 313 --eta 0.1 --source-height 0.4
```
