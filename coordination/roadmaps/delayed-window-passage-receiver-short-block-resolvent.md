# A short-block exterior contrast with small positive occupation

The receiver-growth comparison admits a fixed spatial inverse and a synchronized pair of short time blocks. Averaging the switching budget over the two blocks lowers the positive-activation cutoff to \(O(\beta/T)\). A positive fraction of the aligned time pairs retain the full signed margin, with the same receiver and original comparison lag. These deductions await independent review.

## The fixed receiver and its synchronized comparisons

Use the [actual receiver-growth comparison](delayed-window-passage-receiver-growth.md#a-current-negative-probe-on-the-receiver) at critical energy on the original positive floor. Keep \(n=(p-1)/2\asymp T^3\), \(R=T^{1/4}\), and the actual pair \(u<v\) with \(H=v-u=o(T)\) and \(H\gg R^2\). The receiver is nonnegative and lies below the actual credited row \(B_\eta\). Refine its support into a bounded number of fixed sets of size at most \(c\sqrt n\) for sufficiently small fixed \(c>0\). Choose a piece with the same order of signed growth, and call its weight \(f\) and its support \(G\). Thus
\[
 \langle f,V_v-V_u\rangle\gg R^2,\qquad
 \|f\|\asymp R,\qquad \|f\|_1=\beta T,\qquad T^{-1/4}\ll\beta=O(1).
\]
Use the same fourth-moment receiver bound for the first-norm lower bound. Set \(L=\lfloor c_0R^2\rfloor\) with sufficiently small fixed \(c_0>0\). Choose an interval \(I\) of \(L\) starts in \([a,r-H]\), with \(u\) one of its endpoints. Such an interval exists since \(H=o(T)\). Write \(I_0=I\), \(I_1=I+H\) and \(Y_t=V_{t+H}-V_t\). The Lipschitz activation map and lag contraction give \(\|Y_t-Y_u\|\ll\sqrt L\) for every \(t\in I\). Therefore \(\langle f,Y_t\rangle\gg R^2\) on all of \(I\).

Use the [instantaneous spatial inverse](delayed-window-passage-receiver-negative-resolvent.md#an-instantaneous-spatial-inverse) on the fixed support, writing \(\widehat f=(I_G+K_{G,G})^{-1}f_G\). Then \(\|\widehat f\|\ll R\) and \(\|\widehat f\|_1\ll\beta T\). The exact sector identity \(KY_t=-Y_t+2P_+(v_{t+H}-v_t)+J_0Y_t\) gives
\[
 -\langle\widehat f,K_{G,G^c}(Y_t)_{G^c}\rangle\gg R^2
                     \qquad(t\in I).                       \tag{1}
\]
Indeed the positive-sector error costs \(O(R)\) by bounded speed, and the constant term costs \(O(\beta R/\sqrt T)\) using the first norm of \(\widehat f\). The root in the transported input has the latter bound as well. The local debit has been eliminated before any time or spatial cut.

## Averaging the switching charge

Write \(\bar U_i,\bar V_i\) for the two actual block means on \(I_i\), with \(i=0,1\) in the block subscript. Let \(A_L=\max_{0\le h\le L}\|z_h\|\), and let \(\mathcal D_H(I)\) be the squared lag-norm drop over the starts in \(I\), including the outgoing step of the last start. Set
\[
 \mathcal B=\mathcal D_H(I)+R A_L+A_L^2=O(R^2).
\]
The two-time loss gives the following estimate for every coordinate set \(S\) off the mark and both choices of each block index:
\[
 \langle \mathbf1_S\bar U_i,\bar V_k\rangle
 \ll \mathcal B/L+\tau |S|/n .                             \tag{2}
\]
For a fixed relative offset \(d\) between block indices, the corresponding times form two simultaneous intervals. For opposite blocks, the offset changes the lag from \(H\) by at most \(L-1\). Compare both boundary pair norms with the original lag at cost \(O(R A_L)\), and bound the resulting loss on the subinterval by \(\mathcal D_H(I)\). For a same-block comparison, the loss is bounded by \(A_L^2\). The losses are nonnegative, so one may restrict them to \(S\). There are \(O(L)\) offsets, and the mean product has normalization \(L^{-2}\). The bulk floor is charged only on \(S\), giving (2). For late comparisons the increment terms can use the sharper \(O(L+L^2/R^2)\) from the late speed.

Use one fixed bulk mask \(N\) requiring \(\bar U_0,\bar U_1\le\lambda\). For each tested mean, apply (2) on the set \(S\) where that mean exceeds \(\lambda\) to either negative block. Since \(|S|\ll R^2/\lambda^2\), the average over \(t\in I\) of the total first mass removed from the two actual negative rows is
\[
 O\!\left(\frac{\mathcal B}{L\lambda}
             +\frac{\tau R^2}{n\lambda^3}\right).           \tag{3}
\]
One can also intersect \(N\) at each \(t\) with the two instantaneous requirements \(U_t,U_{t+H}\le\lambda\), using the same resulting mask for both negative rows. For the across-endpoint deletions sum the loss at the exact lag \(H\) over \(I\), and for the same-time deletions use \(UV=\tau/n\). With the same size bound on the floor sets this adds at most another constant times (3).

Flatness and \(\|\widehat f\|_1\ll\beta T\) make the cost per unit of removed first mass at most \(O(\beta/\sqrt T)\). Take
\[
 \lambda=\max\left(T^{-4/3},\frac{C\beta\mathcal B}{T L}\right)
          =O(\beta/T)                                    \tag{4}
\]
with large fixed \(C\). The cost of (3) in the mean of the absolute score errors is an arbitrarily small fixed fraction of \(R^2\). Indeed the first term costs \(O(R^2/C)\), and the second costs \(O(\beta T^{-4}/\lambda^3)=O(1)\). The same estimate applies with the improved late increment term. When \(\mathcal B=o(L)\), (4) even allows \(\lambda=o(\beta/T)\). In particular this cut uses the block-averaged loss, with the factor \(L^{-1}\), at both the mean and the actual chosen time pair.

## Many actual pairs with a common input band

By (1) and the mean absolute error estimate, a positive fraction of the \(L\) starts have the full signed order \(R^2\) after all the positive-height cuts. We can require \(\|V_t\|_1+\|V_{t+H}\|_1=O(\sqrt n)\) at these starts. Indeed the local energy telescope gives \(\sum_{s\in I_i} g_s^2=O(L+R^2)=O(L)\), where \(g_s=\|V_s\|_1/\sqrt n\). The discarded fraction can be made small by increasing a fixed mass bound.

At these selected times the [four-shift receiver height bound](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites) applies to either \(V_s\), for \(s=t,t+H\). Its proof uses just \(\|V_s\|=O(R)\), the bounded normalized mass, and \(P_+V_s=P_+v_s\) of norm \(O(1)\). In detail, for \(0\le F\le V_s\), pair \(F\) with \(-KV_s+J_0 V_s+2P_+v_s\), use the four-shift bound on \(\|KF\|_4\) and \(\|V_s\|_{4/3}\ll n^{1/4}T^{1/8}\), and obtain \(\|F\|^2\ll T^{1/8}\|F\|+T^{-1/4}\|F\|_1\). On \(V_s>C'/R\) the last term is absorbed for large fixed \(C'\). Thus removing the sites where either negative row exceeds \(C'/R\) costs \(O(T^{1/8})\) in displacement norm, hence \(o(R^2)\) in the score. At the other end, removing sites where both negative values are below \(\delta/T\) costs \(O(\sqrt\delta R)\) in norm by the first-mass bound. Removing sites where \(|Y_t|<\delta\max(V_t,V_{t+H})\) costs \(O(\delta R)\). Take \(\delta>0\) sufficiently small and fixed.

Consequently at \(\gg\sqrt T\) actual starts there is a joint source mask \(N_t\), off the mark, with
\[
 -\langle\widehat f,K_{G,G^c}(\mathbf1_{N_t}(V_{t+H}-V_t))_{G^c}\rangle\gg R^2,    \tag{5}
\]
and on that mask
\[
 \bar U_0,\bar U_1,U_t,U_{t+H}\le O(\beta/T),\qquad
 \delta/T\le\max(V_t,V_{t+H})\le C'/R,\qquad
 |Y_t|\ge\delta\max(V_t,V_{t+H}).
\]
The probe and lag in (5) are fixed across these starts. The common mean cuts use the actual positive credit of the two short source blocks. The remaining prime-uniform estimate concerns this static signed exterior displacement across the actual aligned times. The growth alternative, the other compensation branches, and the first credited tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-short-block-resolvent-check.py) uses a receiver from the original positive-floor orbit, two synchronized blocks, and a fixed spatial inverse. It checks the boundary-norm budget for all four mean products, the instantaneous cut with its floor charge, and the signed score before and after applying the same cut to both rows. Two settings at \(p=997,12553,100049\) give a maximum inverse-identity residual below \(5.9\times10^{-18}\) and no positive excess in the computed mean-cut budget. In the default early comparison at \(p=100049\), the four aligned pairs had a mean exterior score about \(8.00\times10^{-4}\) before the cuts and \(7.75\times10^{-4}\) after them. These floating-point checks verify the identities and budget at the chosen finite cutoffs.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-short-block-resolvent-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-short-block-resolvent-check.py --primes 997 12553 100049 \
  --width-factor 1.3 --height-factor .2 --block 2 --credit-cap 1
~~~
