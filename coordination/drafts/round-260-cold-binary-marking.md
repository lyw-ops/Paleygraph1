# Binary cold phases with the original warm occupation

Candidate after R259. Keep both original zero starts and both original floors. For each fixed \(\eta>0\) through the original primes, use \(n,T,a,b,d,I,K,P,k\) and the counting norms of R259. Write \(x_t=z_t^0\) for the actual cold state and \(z_t\) for the actual warm state. The terminal is exactly \(v=g/\|g\|\) from the original hinge
\[
 g_i=(-x_b(i)-|x_a(i)|-\textstyle\sum_{t\in I}A_{+,t}^{\rm warm}(i)-\eta d/\sqrt n)_+,\qquad g_0=0 .
\]
The threshold is charged across \(d\) and the occupation across the \(d-1\) actual warm times. Below the backward map is formed from the cold affine identity, while **every occupation term is still the original warm one**. This is a new representation of the same first tail, not a replacement of either prescribed trajectory. The zero-receiver convention is unchanged.

## Exact cold marking and two opposite rectangles

At the root use \(m_{t0}=x_t(0)/\varphi_t(0)\), \(\varphi_t(0)=\sqrt{x_t(0)^2+4}\) and \(\epsilon_{t0}=2/\varphi_t(0)\). Off the root choose an even binary diagonal \(m_{ti}\in\{-1,1\}\) equal to \(\operatorname{sgn}x_t(i)\) when \(x_t(i)\ne0\); either sign is permitted at an exact cold zero. Put \(M_t=\operatorname{diag}(m_t)\). Then the actual cold activation has the exact affine representation
\[
 \phi_t^0=M_t x_t+2\epsilon_{t0} e_0.
\]
The factor two follows from \(\varphi_t(0)-m_{t0}x_t(0)=4/\varphi_t(0)\). For \(u_b(f)=Pf\), let \(u_t(f)=(u_{t+1}(f)+PM_t K u_{t+1}(f))/2\) and \(L_tf=K u_{t+1}(f)\). This gives the exact cold comparison
\[
 H+B^c+D+C_v+\sum_{t\in I}\epsilon_{t0}\langle k,u_{t+1}(v)\rangle=0,\qquad
 B^c=\langle x_{a+1},u_{a+1}(v)\rangle+\langle |x_a|,v\rangle .
\]
Here \(C_v=\sum_{t\in I}\langle A_{+,t}^{\rm warm},v\rangle\) and \(D=\eta d\|v\|_1/\sqrt n\). The exact \(a+1\) adjoint prefix can be replaced by \(x_a\) in its first pairing at cost \(O(1)\), leaving \(|x_a|\) in the second. The midpoint loss is
\[
 \|u_{t+1}(f)\|^2-\|u_t(f)\|^2
 =\|\Delta u_t(f)\|^2+\tfrac12\epsilon_{t0}^2(L_tf)(0)^2+
   \tfrac12 n\mu_t(f)^2,\quad \mu_t(f)=n^{-1}\mathbf1^\mathsf T M_tL_tf .
\]
The bulk observation term vanishes because the bulk signs have exactly unit magnitude. The marked observation and increment budgets used in R259 survive.

For the two marked representations set \(q_{\sigma,t}=(\varphi_t(0)-\sigma x_t(0))/2\), \(R_{\sigma,t}(f)=\langle k,u_t(f)\rangle-\sigma u_t(f)(0)\). The two R259 identities follow from the same marked rows, with \(\Delta R\) at fixed terminal. The cold zero-start energy and same-floor lag bounds in the R259 audit apply with total floor mass one. Hence \(q_{\sigma,t}\ll G=\log(2+T)\), \(\sum_I q_{\sigma,t}^2=O(T)\), and \(\sum_{l<t\le h}|\Delta q_{\sigma,t-1}|^2/\epsilon_{t-1,0}^2=O(G^4)\), for \(l=a+1,h=b-1\).

Let \(P_t=\{i\ne0:m_{ti}=+1\}\), \(N_t=\{i\ne0:m_{ti}=-1\}\), and \(f_{+,t}=1_{N_t}v,\ f_{-,t}=1_{P_t}v\). Match the plus marked representation to \(f_+\) and the minus representation to \(f_-\). All bulk same-phase pairs are now identically zero, including every inversion atom, and the entire signed exterior is exactly
\[
 X_c=2\sum_{t\in I}
 \big[q_{+,t}\langle 1_{P_t} k,L_t(1_{N_t}v)\rangle
     -q_{-,t}\langle 1_{N_t} k,L_t(1_{P_t}v)\rangle\big].
\]
There is no height threshold, transition-band estimate, or restriction on the exact cold-zero population needed here. This expression only has the two opposite-phase rectangles of the chosen cold slopes. It uses a different genuine affine adjoint, so neither rectangle is asserted to approximate its warm R259 counterpart separately.

With \(J_c,Q_c\) obtained from the R259 Abel formulas using these binary inputs and cold rows, their restored complete comparison is
\[
 |H+B^c+D+C_v+X_c+2J_c+2Q_c|\ll 1+G .
\]
The omitted quantities are the endpoint, centered mean and bulk-mark correction, bounded by \(O(G+T/\sqrt n+T/n)\). Their signs can be restored from the same R259 algebra. In particular \(Q_c\) uses the current input and \(J_c\) tests its old-minus-new jump against \(-x_{t-1}(0)r_t-\varphi_{t-1}(0)s_t\). An original warm mixed comparison after restoring its own terms and this cold comparison then recover the same \(H\) at decision scale.

## Controlled freedom to remove small-amplitude sign changes

More generally allow any even binary diagonal on the receiver, keeping the honest cold sign outside it and the genuine root slope. The unchanged primal cold affine identity has an additional source \(K e_t\) where
\[
 e_t(i)=|x_t(i)|\,1_{\{m_{ti}x_t(i)<0\}}\quad(i\ne0),\qquad e_t(0)=0.
\]
Precisely, \(H+B^c+D+C_v+X_c+2J_c+2Q_c+\sum_I\langle e_t,L_t v\rangle\) is bounded by the same endpoint, mark and mean errors. This term belongs with its sign. Its absolute bound is \(\sum_t\|P e_t\|\). In particular any changes confined to \(|x_t(i)|\le r_p\) on the receiver cost at most \(O(T r_p\sqrt{|S|})\), without comparing the two families of adjoints. If \(S\ne\varnothing\), one may take \(r_p=T^{1/4}/(G T\sqrt{|S|})\). The error is \(O(T^{1/4}/G)\). Relative to the original warm width \((nT)^{-1/2}\), this allows \(T^{1/4}/O_\eta(G)\) times that width at the maximal receiver scale, and \(T^{1/2}/O_\eta(G)\) times on the critical-energy branch. This follows from \(|S|\ll_\eta nE_b/T^2\).

A hard hysteresis schedule can keep its previous choice when \(|x_t(i)|\le r_p\), change when the phase leaves that interval on the opposite side, and choose freely on exact zeroes. Strong excursions still matter. With at most \(r\) switches per inversion atom on a common set of \(m\) allowed boundaries, the inherited R259 column-suffix and switch estimates give \(Q_c=O(G^2(1+rG))\) and \(J_c=O(G\sqrt{rm})\). For a fixed \(r\) and \(m\le\sqrt T/G^4\) these are subcritical. A sign schedule that is constant on each of such time blocks has an explicit sufficient forward-only defect bound: minimize the sum of squared mismatches in every atom and block, then \(\sum_t\|P e_t\|\) is at most
\[
 \left(|I|\sum_{J,i\in S}
 \min\!\left(\sum_{t\in J}(x_t(i))_+^2,\ \sum_{t\in J}(x_t(i))_-^2\right)\right)^{1/2}.
\]
This expression corresponds to unrestricted block-by-block minimization; to use the small-switch Abel bound, constrain the minimization or verify the resulting switch count. A fixed-per-atom choice has no \(J_c\). One can also retain the actual signed \(\langle e_t,L_t v\rangle\) even when this bound is too large. The full warm occupation is never spent a second time to pay these errors.

## A deterministic terminal slice and the remaining test

There is a longer paid cold slice when the terminal is allowed a proved subcritical restriction. On a terminal suffix of \(L=o(\sqrt T)\) steps, discard the hinge coordinates that are nonnegative cold at some time on the suffix. The discarded hinge norm is \(O(L T^{-1/4})=o(T^{1/4})\): on each such site \(g_i\le |x_t(i)-x_b(i)|\) at an offending time, and the old late-speed bound gives the maximum-over-times norm by summing the cold increments. The retained receiver keeps every one of its original debit terms, and its normalized input is entirely in the negative phase on the whole suffix. Its Abel correction there is static plus at polylogarithmic cost. On the original intact receiver, the pointwise-in-time bound \(\|1_{P_t}v\|\ll (b-t)T^{-1/4}/H\) on a violating subsequence gives cost \(O(GL^2T^{-1/4}/H+G^2)\) for that terminal slice by the raw half-increment, allowing \(L=\lfloor T^{3/8}/G\rfloor\) when \(H\gg T^{1/4}\).

The new unpaid estimate is the signed **binary** opposite-phase transport jointly with \(J_c,Q_c\), the full debit and prefix, and the extra affine defect if a modified binary schedule is used. The two-phase expression is compatible with the flat-reflection model obstruction, so a positive prime-uniform conclusion would require a prime-specific input beyond flatness and backward norm loss. The cold adjoint in R253 keeps a separate marked source and already uses cold bulk signs; R259 gives receptorwise cancellation for warm slopes and a transition band. Here the smooth cold root and the exact bulk affine decomposition yield the joint all-debit comparison with no transition category. The small-energy branch remains immediate; comparable and larger energies and the downstream Jacobi step remain open. An independent investigation should test whether the actual prime cold switching and the orthogonality of the complementary bulk sign projections give a quantitative signed improvement or a precisely scoped obstruction, and explicitly separate a controlled representation from a saving on the full scalar.
