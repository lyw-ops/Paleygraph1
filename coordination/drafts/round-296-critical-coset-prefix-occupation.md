# Early cancellation on a critical coset requires pre-prefix contact and nonperiodic work

Use the original qualifying prime class, true cold and warm zero starts, original receiver \(S\), and full receiver price. Set \(a=a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(N=T^{1/4}\), \(G=\log(2+T)\), and \(q=\lfloor a/G\rfloor\). For a physical subgroup \(L\) with order \(m\asymp n/\sqrt p\), let \(P\) be the orthogonal projection that averages on each \(L\)-coset, and let \(C\) be a coset with \(|S\cap C|\ge\tau m\) for fixed \(\tau>0\). Put \(e_C=\mathbf1_C/\sqrt m\) and \(U=A_b^0-A_a^0\). The prefix cancellation branch from the previous draft is
\[
                 \sum_{i\in C}[-U_i]_+\ge \tfrac12\tau m\theta,
                 \qquad \theta=\eta(b-a)/\sqrt n .                    \tag{1}
\]
All estimates below use actual clocks. The original priced transfer is in the prime limsup at fixed large \(M\) followed by \(M\to\infty\). This draft awaits independent review. [Prefix branch and exterior work](round-296-coset-aligned-exterior-return.md#the-original-endpoints-force-one-of-two-geometric-conditions)

## Read the prefix branch before the original lag windows

For either floor \(r\), write \(z_t=Px_t^r\), \(a_t=PA_t^r\), \(c_t=PC_t^r\), \(d_t=z_{t+1}-z_t\), and \(\mu_t=\langle \mathbf1/\sqrt n,A_t^r\rangle\). The projection commutes with \(K\), averages nonnegative activations, and fixes constants. The projected update gives \(K(a_t+c_t)=z_t+2d_t\), so
\[
 \langle a_t,c_t\rangle-\mu_t^2
 =\langle z_t,d_t\rangle+\|d_t\|^2
 =\tfrac12(\|z_{t+1}\|^2-\|z_t\|^2+\|d_t\|^2).                      \tag{2}
\]
Indeed \(4\langle a_t,c_t\rangle=\|a_t+c_t\|^2-\|z_t\|^2\) and \(K^2=I-J\), with \(J\) the constant projection. The soft marked factors are included. At clocks \(t\asymp a\) within a fixed fraction of \(a\), \(\|x_t^r\|=O(N)\), \(\|\delta_t^r\|=O(N^{-1/2})\), and \(\mu_t^2=O(N^{1/2})\) by the true energy identity. Thus (2) gives \(\langle a_t,c_t\rangle=O(N^{1/2})\). In particular
\[
    \|a_t-[-z_t]_+\|_2^2 = \|\min(a_t,c_t)\|_2^2\le \langle a_t,c_t\rangle
       =O(N^{1/2}).                                                    \tag{3}
\]
[Whole-grid contact formula](round-296-warm-bank-sparse-negative-endpoints.md#replace-endpoint-activations-by-the-negative-part-of-the-class-state) · [Audited speeds and energy](../../research/gpt-independent-audit-276.md)

Under (1), \(\langle e_C,A_a^0\rangle\ge\frac12\tau\theta\sqrt m\gg N\), since \(A_a^0\ge[-U]_+\). By genuine same-floor lag growth, \(\|A_t^0-A_a^0\|_2\ll\sqrt{a-t}\), so there exists a fixed small \(c>0\) such that throughout \([a-\lfloor ca\rfloor,a]\) this coset mean remains \(\gg N\) in orthonormal coset coordinates. The same-start bound extends it to the warm floor at cost \(O(1)\). Formula (3) now gives \(\langle e_C,x_t^r\rangle\le-c' N\) for some fixed \(c'>0\) throughout these strips on both floors.

For a true cold prefix from zero of any such length \(u\), sum (2). Since \(P=|L|^{-1}\sum_{d\in L}\tau_d\), where \(\tau_d\) is physical translation, this yields
\[
 \begin{split}
 B_L(u)&=\sum_{t<u}\left(\frac1{|L|}\sum_{d\in L}\langle A_t^0,\tau_d C_t^0\rangle
             -\frac1n\sum_{d\in\mathbb Z/n\mathbb Z}\langle A_t^0,\tau_d C_t^0\rangle\right)\\
       &=\tfrac12\|Px_u^0\|_2^2+\tfrac12\sum_{t<u}\|P\delta_t^0\|_2^2
         \ \,\gg a .                                                \tag{4}
 \end{split}
\]
The all-shift average is exactly \(\mu_t^2\). The sum of squared velocities in (4) is \(O(\sqrt a)\), by summing the true \(O((t+1)^{-1/4})\) speed bound. The constraint is on the whole earlier genuine prefix with the **same** subgroup throughout. In particular it holds already at \(u=a-\lfloor ca\rfloor\), strictly before the original early lag windows for large primes. A uniform upper bound \(B_L(a)=o(a)\) would remove (1) on these critical subgroups. [Earlier translated contact on the original late interval](round-286-spatially-translated-occupation-balance.md)

This prefix must also supply signed minority-class work. On the cold quotient freeze the actual sign \(D_t=\operatorname{diag}(\operatorname{sgn}z_t)\), take \(L_t=(I+KD_t)/2\), and let \(J_t=P|x_t^0|-|z_t|\). Starting at \(\lambda_u=e_C\), define \(\lambda_t=L_t^{\mathsf T}\lambda_{t+1}\) backwards on the periodic space. The genuine quotient update gives exactly
\[
 \langle e_C,x_u^0\rangle
   =\tfrac12\sum_{t<u}\langle K\lambda_{t+1},J_t\rangle
     +\tfrac12\sum_{t<u}\kappa_t(K\lambda_{t+1})(0),                  \tag{5}
\]
where \(\kappa_t=\sqrt{x_t^0(0)^2+4}-|x_t^0(0)|\in[0,2]\). This is the quotient recurrence of R292 applied at the critical period \(n/m\) and early horizon \(u\). Every \(K\lambda_{t+1}\) is (L)-periodic and has norm at most one. The entire direct marked term in (5) is therefore \(O(a/\sqrt m)=O(T^{-1/4})\). In branch (1), the first sum in (5), with its factor one half, is \(\le-c''N\) by the negative coarse state. This gives a second test on the genuine pre-prefix clocks, now on the signed minority work itself. [Quotient cancellation and signed adjoint](round-292-quotient-sign-cancellation.md#the-actual-orbit-projected-onto-a-complete-residue-grid)

## The whole coset has subscale positive first mass in both endpoint windows

At the late endpoint, the density of the actual receiver gives \(\langle e_C,A_b^0\rangle\ge\tau\theta\sqrt m\gg N\). The genuine late speed and same-start comparison carry this lower bound over the last \(q+1\) steps and to the warm floor. The early lower bound above covers the last \(q+1\) steps at \(a\). Thus on either endpoint window and either floor,
\[
  \langle e_C,A_t^r\rangle\gg N, \qquad
  \langle a_t,c_t\rangle\ge \frac{\langle e_C,A_t^r\rangle}{\sqrt m}
                                      \sum_{i\in C}C_t^r(i).
\]
The factor on the right is \(\gg T^{-1/2}\). For an interval \([l,v)\) on either window the exact sum (2) gives
\[
    2\sum_{t=l}^{v-1}\langle a_t,c_t\rangle
    =2\sum_{t=l}^{v-1}\mu_t^2+\|z_v\|^2-\|z_l\|^2+\sum_{t=l}^{v-1}\|d_t\|^2 .
\]
By the global one-step energy identity, the right side also equals
\[
    2(v-l)\sum_i w_i^r-ig(\|(I-P)x_v^r\|^2-\|(I-P)x_l^r\|^2\big)
                         -\sum_{t=l}^{v-1}\|(I-P)\delta_t^r\|^2 ,       \tag{6}
\]
with \(w^0_0=w^1_0=1\) and the original bulk weights. On the early window the right side is at most \(O(q+N\sqrt q)\), by the true state norm and same-map lag drift. On the late window it is \(O(q+1)\), by the true late speed. Consequently the actual **unweighted** positive first masses on the entire coset obey
\[
  \sum_{a-q\le t<a}\sum_{i\in C} C_t^r(i)=O(T/\sqrt G),\qquad
  \sum_{b-q\le t<b}\sum_{i\in C} C_t^r(i)=O(T/G) .                     \tag{7}
\]
The two original blocks are included in these intervals. Both floor activations and the soft marked coordinate participate. In particular, the part of the direct quotient minority work in (5) on \(C\) itself during the last \(q\) early steps costs \(O(N/\sqrt G)\) in absolute value when the readout is at \(u=a\). Off the mark \(J_t\le 2c_t\) holds as a class-average inequality, and in fact it holds on the marked class too since \(J_t+\kappa_t P e_0 = 2\min(a_t,c_t)\). Use \(\|K\lambda_{t+1}\|_\infty\le1/\sqrt m\) in (7). The original warm price retains its original clocks and sums.

## Prefix cancellation also requires a transverse endpoint component

On \(C\) the positive first mass of \(U\) is at least \(\tau m\theta\) by the original receiver identity. Write \(M_\pm=\sum_{i\in C}[\pm U_i]_+\). Cauchy–Schwarz on \(|U|\) gives the exact lower bound
\[
 \big\|\mathbf1_C(I-P)U\big\|_2^2
 =\|\mathbf1_C U\|_2^2-\frac{(M_+-M_-)^2}{m}
 \ge\frac{4M_+M_-}{m}\gg N^2                                            \tag{8}
\]
under (1). Hence the original displacement must have decision-size energy outside the subgroup's Fourier annihilator. The same localized estimate in norm transfers to the actual lagged differences on both floors at error \(O(\sqrt q+q/N+1)=o(N)\), and to the compensated common sender \(\widetilde\psi\) at error \(O_\eta(N/M)+o_M(N)\). In the latter transfer the price occurring with \(-K\widetilde\psi\) is exactly \(\pi+KC_\pi-Ku_H\) on \(S\). Since \(P\) commutes with \(K\), the transverse component of \(U\) is itself within \(o(N)\) of the negative sector. Thus cancellation on a dense critical receiving coset is incompatible with joint concentration of the common sender on just the Fourier annihilator of that coset. [Original price transfer](round-296-common-sender-price-contrast.md#the-source-left-after-subtracting-the-common-correction)

There is also a version in physical shifts. The moderately deep prefix donors in (1) include a set \(F\subset C\setminus S\) of size \(\gg m\) with \(U_i\le-c_1/\sqrt T\). This is the fixed amplitude cut from the previous draft. The average over \(d\in L\) of \(|(S\cap C)\cap(F-d)|\) is \(|S\cap C||F|/m\gg m\). Since each count is at most \(m\), a fixed proportion of these shifts pair \(\gg m\) genuine receivers with prefix-dominated donors. On each such pair \(U_i-U_{i+d}\ge\theta+c_1/\sqrt T\). For every actual lag and floor the same count lower bound holds up to removal of \(o(m)\) pairs for each shift, by the counting norm approximation and the squared threshold bound. These are receiver-to-donor shifts. They impose no contrast lower bound on pairs with both endpoints in the original receiver. [Prefix amplitude cut](round-296-coset-aligned-exterior-return.md#the-original-endpoints-force-one-of-two-geometric-conditions)

Each of the bounds \(B_L(a)=o(a)\), \(-\sum_{t<a}\langle K\lambda_{t+1},J_t\rangle\le o(N)\) for the actual readout at \(u=a\), and \(\|\mathbf1_C(I-P)U\|=o(N)\) would independently remove the prefix-cancellation branch. The required upper bound on aligned exterior work, the structural premise of a dense receiving coset, the unrestricted original priced comparison, and the growing-energy case remain open.

## Finite replay

The 1024-bit Arb replay uses genuine \(p=181\) cold and warm trajectories. It verifies 120 projected contact and energy identities, 1,080 shifted contacts, and 29 signed zero-start quotient readouts with their physical variance and shift counts. These use illustrative finite cosets and windows. [Replay script](round-296-critical-coset-prefix-occupation-check.py)

With `--binary64-comparison` the same script evaluates (4) through the original early clock on the reverse cold side, using the field symbols of Fable's square-order controls. It takes the maximum over subgroup orders in \([m_{\rm cr}/2,2m_{\rm cr}]\) and also reports the specific subfield comb on squares. This broad finite comparison band is independent of the smaller size window in the prime gap.

| Prime | Maximum \(B_L(a)/a\) | Square order | Maximum \(B_L(a)/a\) | Subfield comb \(B_L(a)/a\) |
| --- | ---: | --- | ---: | ---: |
| \(10{,}009\) | 0.018229 | \(103^2\) | 0.034741 | 0.022463 |
| \(100{,}049\) | 0.004939 | \(317^2\) | 0.007866 | 0.007866 |
| \(1{,}032{,}193\) | 0.001486 | \(1009^2\) | 0.002571 | 0.002571 |
| \(10{,}000{,}121\) | no eligible divisor | \(3167^2\) | 0.001081 | 0.000903 |

The figures decrease for both sampled families. In particular this finite comparison shows no positive early-prefix plateau even on the subfield comb, which produced the square-order obstruction at the late clock. The runs verify the contact sum against the projected endpoint and velocity norms and provide finite diagnostics for the proposed early-prefix test. [Late square-order comparison](round-296-square-order-control.md#%E7%BB%93%E6%9E%9C)
