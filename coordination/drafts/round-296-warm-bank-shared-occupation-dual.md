# One signed dual for the warm endpoints and shared cold occupation

Use the original R294–R295 retained exact orders, the actual two endpoint probes, and the complete first-gate price. Take qualifying primes first at fixed \(M\). This draft gives a common occupation constraint for all bank orders and its exact dual. It also identifies the optimal positive convolution bound when the only data retained are a class mass and an opposite-sector defect. It awaits independent review. [Original signed comparison](../../research/gpt-independent-audit-295.md#return-to-r287-7) · [Actual warm endpoint reduction](round-296-warm-bank-sparse-negative-endpoints.md)

## The receiver contribution to the bank's occupation is subcritical

Write \(s_a\) for the existing common early reference in the preceding short window, and \(s_m=m-1\) for the true late reference. The already reduced bank is
\[
 W^*=\sum_e\langle g_e,a_{e,m}-a_{e,a}\rangle+O_M(N/G),
 \qquad a_{e,j}=\mathcal A_e A^w_{s_j}.
\]
Here the class averages are in orthonormal coordinates, and \(g_e\) is the original negative exact-order probe. Let \(P_e^-\) be its exact-order projector and \(P=\sum_eP_e^-\) in physical coordinates. The projectors are mutually orthogonal. The true midpoint gives \(P_e^-(A_{s+1}-A_s)=P_e^-C_{s+1}\) on either floor. Thus the warm occupation representation on common clocks uses the same signed probe on every site, with no new price.

In particular its receiver part during \(a_0<s<b\) is bounded in norm before pairing. The original hinge gives \(\sum_{a_0<s<b}C_s^w(i)\le r_i\) for \(i\in S\), and \(\sum_S r_i\le\sqrt{|S|}\,\|x_b\|=O_\eta(T)\). Each physical column \(P e_i\) has norm \(\sqrt{|\Lambda_\sharp|/n}=T^{-5/4+o(1)}\), with the actual retained frequency set. Consequently the projected warm occupation on the receiver costs \(T^{-1/4+o(1)}\) in norm. The receiver's warm debit remains in the original price.

Now use the following single physical vector:
\[
 H(i)=\mathbf1_{i\notin S\cup\{0\}}\sum_{a_0<s\le s_m}[x_s(i)]_+ .       \tag{1}
\]
Simultaneously over all retained orders,
\[
 \boxed{\quad
 \left(\sum_e\big\|P_e^-(a_{e,m}-a_{e,a}-\mathcal A_eH)\big\|^2\right)^{1/2}
       \le E,\qquad E=O_M(1+N/G).\quad}                                 \tag{2}
\]
First move both warm activations to cold at the same clocks, at \(O(1)\) in the full norm by the same-start estimate and the activation Lipschitz bound. Telescope the cold positive occupation on the original interval. Removing the early clocks \(s_a<s\le a_0\) costs \(O(N/G)\) through the same telescope and actual short-lag growth. Cold positive occupation on the original \(S\) is zero at the remaining clocks. The mark costs \(O(T)\|Pe_0\|=T^{-1/4+o(1)}\); its \(O(T)\) first mass follows from the stable marked-height recurrence and the \(O(T)\) sum of physical means. Orthogonality gives (2) in the joint norm. In particular these reductions apply together even when the residual bank has a growing number of orders. [Audited lag and marked response estimates](../../research/gpt-independent-audit-289.md) · [Warm endpoint common clocks](round-296-warm-bank-sparse-negative-endpoints.md#relate-the-persistent-representation-to-two-actual-endpoint-clocks)

## Optimal endpoint majorants with an observed spectral defect

On any genuine order-\(q\) grid let
\[
 \mathcal C_q(m,D)=\{a\ge0:\ \mathbf1^*a=m,\ \|P_+^{\rm grid}a\|\le D\},
 \qquad \Psi_q(h;m,D)=\max_{a\in\mathcal C_q(m,D)}\langle h,a\rangle .
\]
Then
\[
 \boxed{\quad
 \Psi_q(h;m,D)=\inf_{c\mathbf1+z\ge h,\ z\in\operatorname{ran}P_+^{\rm grid}}
                 \big(mc+D\|z\|\big).\quad}                              \tag{3}
\]
This holds also at \(D=0\). For a direct proof let \(a\) run through the mass simplex and \(t\) through the radius-\(D\) ball in the positive sector. In the compact convex image \((P_+a-t,\langle h,a\rangle)\), adjoin the downward vertical ray. Strictly separate any point \((0,u)\) above the constrained supremum from this closed convex set. The vertical coefficient of the separator is positive, since the set contains at least one point with horizontal component zero and is downward closed. Normalizing it to one gives the claimed dual, using \(\sup_t\langle z,t\rangle=D\|z\|\) and the mass simplex maximum. The same proof applies to product spaces and to a common physical occupation variable.

Let \(p_+(q),p_-(q)\) be the maxima of \(f(0)\) over probability rows \(f\ge0\) supported spectrally on the constant and the indicated sign. Then \(p_+p_-=1/q\). Orthogonality bounds the product above by \(1/q\), since opposite rows have inner product \(1/q\) and are nonnegative. For the reverse bound apply (3) to the negative probability row, \(h=e_0,D=0\). A dual majorant \(k=c\mathbf1+z\ge e_0\) has sum \(qc\) and yields a positive probability row with marked entry at least \(1/(qc)\). Take \(c\downarrow p_-\). For \(m>0\) the optimal approximate negative marked fraction is
\[
 \frac1m\Psi_q(e_0;m,D)=
 \inf_{\kappa\ge0,\ \mathbf1^*\kappa=1,\ P_-^{\rm grid}\kappa=0,\ \kappa(0)>0}
   \frac{1/q+(D/m)\|P_+^{\rm grid}\kappa\|}{\kappa(0)},                  \tag{4}
\]
Every \(a\in\mathcal C_q(m,D)\) obeys the same marked bound at every class by translation, and \(\|a\|^2\le m\|a\|_\infty\). In (4), a majorant of \(e_0\) in (3) is a nonnegative positive-sector row which can be scaled to take value one at the origin. Thus (4) optimizes the positive convolution bound over all admissible kernels. When \(m\asymp\sqrt q\) and \(D=O(1/\sqrt q)\), the worst-case squared norm divided by \(q\) tends to zero if and only if \(p_-(q)\to0\). The upper bound follows from (4) with a maximizing positive kernel and \(\|P_+\kappa\|\le1\); the lower bound comes from the exact negative optimizer, whose squared norm is at least its squared marked mass. This characterizes what the static late mass and defect data can give at \(q\asymp\sqrt T\). On the genuine zero-band symbols admitting a fixed-width negative Fejér profile, \(p_-(q)\) stays bounded below. Even the optimal static endpoint test then permits decision-scale depth. [Genuine zero-band examples](round-296-warm-bank-central-positive-frequencies.md)

For a coarse divisor \(q\mid e\) set \(\chi_q=q p_+(q)\). With \(m=\mu\sqrt q\), the squared fine endpoint norm is at most
\[
 \frac{e}{\chi_q}\big(\mu^2 +D\mu\sqrt q\big).
\]
Here the factor \(e/q\) is the nonnegative aggregation cost. Apply this to the original early and late averaged activations, with their respective \(O(\sqrt G),O(G/N)\) and \(O(1),O(1/N)\) bounds for \(\mu,D\). Thus the combined signed bank from an order collection \(\mathcal D\) is subcritical if
\[
 G^{3/2}\sum_{e\in\mathcal D}\frac{e}{\max_{q\mid e}\chi_q}=o(N^2).
\]
A positive-frequency difference set gives a simple lower certificate for \(\chi_q\): if a set of frequencies \(B\) has every nonzero difference in the positive sector, the nonnegative probability with weights \(|\sum_{u\in B}e^{2\pi iuc/q}|^2/(q|B|)\) has marked weight \(|B|/q\). The optimization in (4) and the coarser test do not require any chosen frequency interval. [Original window mean and fine-to-coarse estimates](round-295-warm-bank-coarser-divisor-payment.md#pay-sets-of-orders-using-a-coarser-divisor-at-each-order)

## Charge one shared occupation vector in the signed comparison

Let \(\mathcal U\) be any compact convex set of physical occupation vectors containing the actual \(H\) of (1). Its support is \(h_{\mathcal U}\). Put the actual class masses and defect bounds \(m_{e,j},D_{e,j}\) in (3) at the two observed endpoints. Let \(I_e\) lift the orthonormal class coordinates back to physical space. The sharp upper bound from these endpoint constraints and (2) is
\[
 \boxed{\begin{aligned}
 \mathcal J(E)=\inf_{\xi_e\in\operatorname{ran}P_e^-}\Big[&
 h_{\mathcal U}\!\left(\sum_e I_e\xi_e\right)+E\Big(\sum_e\|\xi_e\|^2\Big)^{1/2}\\
 &+\sum_e\big(\Psi_e(g_e-\xi_e;m_{e,m},D_{e,m})
         +\Psi_e(-g_e+\xi_e;m_{e,a},D_{e,a})\big)\Big].
 \end{aligned}}                                                        \tag{5}
\]
For the upper bound separate \(g_e-\xi_e\) at each endpoint, and apply (2) to the remaining \(\xi_e\)-work. For sharpness maximize the signed endpoint expression over the product of the two endpoint sets per order, one common \(H\in\mathcal U\), and a joint error ball of radius \(E\). Impose \(P_e^-(a_{e,m}-a_{e,a}-\mathcal A_eH)\) equal to its error coordinate. Apply the compact convex separation argument from (3) in the product of exact-order spaces. All signs in (5) follow from the late-minus-early orientation. The shared support allows cancellation across the different lifted probes at the physical sites.

As a concrete occupation set, use certified site intervals \(L_i\le H_i\le U_i\) and their common actual first mass \(M_H\). The support of a physical test \(w\) on this set is
\[
 \inf_{t\in\mathbb R}\Big[M_Ht+\sum_i L_i(w_i-t)+\sum_i(U_i-L_i)[w_i-t]_+\Big].   \tag{6}
\]
It follows by filling the surplus mass above the lower bounds at largest test heights. For example the intervals may be obtained by summing the minima and maxima of literal cold positive heights on actual consecutive blocks, with zero bounds on the original receiver and mark. More information about the actual occupation can be included in the same \(\mathcal U\).

The resulting first-gate upper certificate is
\[
 \mathcal J(E)+e_J[\tau]+\sum_{s<b}w_s-L+O_M(N/G),
\]
with \(L\) here the original shortage from R287, distinct from the common occupation first mass in (6). Choosing \(\xi=0\) recovers independent signed endpoint majorants. Choosing \(\xi_e=g_e\) uses only the shared cold occupation. Neither choice deletes or reallocates any original price. A uniform upper bound for the resulting combined score on all qualifying primes remains open. [Complete signed first-gate expression](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Finite replay

The 1024-bit Arb replay uses the original enlarged parity probe at \(p=181\) and an auxiliary order-nine exact-order probe on the same actual trajectories. It checks the cold occupation telescope, the shared warm-to-cold and mark mismatch in the product norm, and the original receiver zeroes. With actual two-step block bounds on the exterior occupation and its common first mass, evaluating (6) for the sum of both probes gives about \(-0.105303\). The two separate supports sum to about \(-0.098926\). Adding the measured joint endpoint mismatch gives the signed-bank upper certificate \(0.0079993\). The signed bank value on this enlarged two-probe control is about \(-0.0011844\). This illustrates the shared constraint before subtracting the original price.

On genuine \(p=181\) orders 9 and 18 and on the \(p=641\) order-16 zero-band symbol, the replay repairs the numerical probability optimizers to feasible positive and negative rows and brackets the reciprocal peaks using their exact overlap. On the zero-band example the negative peak is about \(0.426777\), so the static endpoint data permit a substantial class peak there. [Replay script](round-296-warm-bank-shared-occupation-dual-check.py)
