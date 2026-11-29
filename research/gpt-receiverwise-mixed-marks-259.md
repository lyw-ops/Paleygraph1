# R259 · Receiverwise mixing on the charged prime window

Sole investigator's research report for `cand:delayed-window-negative-tail`. The eight mission inputs, R258 coordinator record and frozen R259 calculation matched the supplied SHA-256 digests. The mathematical baseline is the R220 same-threshold equivalence, the R255 pair of marked rows and the R257–258 charged comparison.

## Orbit and charge

Fix \(\eta>0\). Take primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\). Write \(l=a+1,h=b-1,I=[l,h]\cap\mathbb Z,G=\log(2+T)\). All vector norms use counting measure. The centered real symmetric prime operator is the cyclic Fourier conjugate of multiplication by the symbol \(\chi_p(1-x)\) on squares. Write \(P=I_n-\mathbf1\mathbf1^*/n,\ K^2=P,\ k=Ke_0\). The inherited flatness bound is \(\|k\|_\infty\le\sqrt p/n\), with \(k_0=-1/n\).

At either floor, \(z_0=0,\ z_{t+1}=(z_t+K\phi_t)/2,\ \phi_t=\sqrt{z_t^2+4w}\). Both marks have weight one. Warm bulk weights are \(1/(nT)\), cold bulk weights are zero. Unadorned symbols refer to warm data, superscript zero to cold. Set \(A_{\sigma,t}=(\phi_t+\sigma z_t)/2\), \(m_t=z_t/\phi_t\), \(M_t=\mathrm{diag}(m_t)\), \(\epsilon_t=2\sqrt w/\phi_t\). On the nonmarked sites take
\[
 g_i=(-z_b^0(i)-|z_a^0(i)|-\textstyle\sum_I A_{+,t}(i)-\eta d/\sqrt n)_+,\qquad g_0=0.
\]
Set \(H=\|g\|,\ v=g/H\) for positive \(H\), otherwise \(v=0\), and \(S=\mathrm{supp}(v)\). The mission numerator equals \(nH^2\); \(H=o(T^{1/4})\) is the exact decision scale. The R220 comparison to the original divided tail uses the same threshold and a bulk norm error \(o(n^{1/4})\), with the original mark eventually harmless. We use \(E_b=\|z_b^0\|^2\le 2b\). The support satisfies \(|S|(\eta d)^2/n\le E_b\). In particular \(|I|\|1_S k\|^2\ll_\eta E_b/T\).

For a fixed terminal vector \(f\) propagate \(u_b(f)=Pf\), \(h_t(f)=Ku_{t+1}(f)\), \(u_t(f)=(u_{t+1}(f)+PM_th_t(f))/2\). This same linear map is used at every terminal choice. Put \(B_0=\langle z_a^0,u_l(v)\rangle+\langle|z_a^0|,v\rangle\), \(D=\eta d\|v\|_1/\sqrt n\), \(C_v=\sum_I\langle A_{+,t},v\rangle\). The warm affine source is \(K(\sqrt w\,\epsilon_t)\). Telescoping gives the exact equality
\[
 H+B_0+D+C_v+\sum_I\epsilon_t(0)h_t(v)(0)=e,
\quad
 e=\langle z_b-z_b^0,v\rangle+\langle z_a^0-z_l,u_l(v)\rangle
 -\sum_I\langle1_{i\ne0}\sqrt w\,\epsilon_t,h_t(v)\rangle.
\]
The floor comparison \(\|z_t-z_t^0\|^2\le2t/T\), one warm step of bounded norm, and the adjoint loss below give \(|e|=O(1)\) throughout. This retains the signed prefix, all \(d\) threshold units and every warm positive activation in \(I\).

## Two marked identities and the matching block

Set \(r_t(f)=\langle k,u_t(f)\rangle,\ s_t(f)=u_t(f)(0),\ R_{\sigma,t}=r_t-\sigma s_t,\ \mu_t(f)=n^{-1}\sum_i m_t(i)h_t(f)(i)\). A time difference \(\Delta\) in these rows always holds the terminal input fixed. Since \(h_t(0)=r_{t+1}\) and \(\langle k,h_t\rangle=s_{t+1}\), the two mark equations are
\[
 2r_t=r_{t+1}+\langle k,M_th_t\rangle,\qquad
 2s_t=s_{t+1}+m_t(0)r_{t+1}-\mu_t.
\]
Write \(\gamma_{ti}=\operatorname{arsinh}(z_t(i)/(2\sqrt{w_i}))\). Then \(m=\tanh\gamma,\ \epsilon=\operatorname{sech}\gamma,\ A_\sigma=\sqrt w\,e^{\sigma\gamma}\). In particular \(q_{\sigma,t}=A_{-\sigma,t}(0)=e^{-\sigma\gamma_{t0}}>0\) and \(q_+q_-=1\). Substitute the two row equations and \(q_\sigma(1+\sigma m_0)=\epsilon_0\) to get, for **each** sign and any real \(f\),
\[
 \epsilon_t(0)r_{t+1}(f)=
 \sigma q_{\sigma,t}\langle(1+\sigma m_t)k,h_t(f)\rangle
 +2q_{\sigma,t}\Delta R_{\sigma,t}(f)+\sigma q_{\sigma,t}\mu_t(f). \tag{1}
\]
All multipliers are at forward time \(t\). The adjoint in the donor pairing is at \(t+1\). The factor at the removed mark is \(\sigma k_0\epsilon_t(0)h_t(f)(0)\).

The symbol is inversion invariant on squares, since \(\chi_p(-1)=1\); thus the real frequency reversal commutes with \(K,P,M_t\). Both zero starts, their activations and \(v\) are even. Partition \(S\) into distinct inversion orbits \(B\), write \(v^B=1_Bv\), and \(F_B=\{i\ne0\}\setminus B\). At the nonzero fixed point \(n/2\), a singleton occurs exactly when it lies in \(S\). The root is never a terminal atom. Set \(\delta_{tj}=\gamma_{tj}-\gamma_{t0}\),
\[
 \lambda_{tj}=(1+e^{2\delta_{tj}})^{-1},\qquad
 \lambda_{+,tj}=\lambda_{tj},\quad\lambda_{-,tj}=1-\lambda_{tj}.
\]
These are constant on \(B\). For stable floating-point evaluation use expit of both opposite arguments, asinh/hypot for the phases, and \(\epsilon e^{\pm\gamma}\) for \(1\pm m\); the small side can also be evaluated with \(e^{-2|\delta|}/(1+e^{-2|\delta|})\). Never recover a tiny activation by subtracting two nearly equal heights. On each matching \(i\in B\), the coefficient after extracting \(k_i\epsilon_t(i)\) is
\(\lambda_{tB}e^{\delta_{ti}}-(1-\lambda_{tB})e^{-\delta_{ti}}=0\).
This acts on the entire \(h_t(v^B)(i)=\sum_{j\in B}(K u_{t+1})_{ij}v_j\), where the matrix denotes the linear terminal map. It cancels both diagonal entries and both oriented cross entries of a two-site block, even when the transferred row is far from its matched columns. It works at a singleton, and an empty receiver gives identically zero throughout.

Let \(X_{\rm mix}\) be the sum over \(t,B,\sigma\) of
\(\lambda_{\sigma,tB}\sigma q_{\sigma,t}\langle1_{F_B}(1+\sigma m_t)k,h_t(v^B)\rangle\).
Only the matching block and the mark are excluded. Rows, including the rows tested on \(F_B\), stay even. Linearity permits first aggregating \(f_{\sigma,t}=\lambda_{\sigma,t}v\), since the matching contributions cancel in the two-sign sum. The common left side uses \(f_{+,t}+f_{-,t}=v\).

There is also a useful full-space expression. Write \(L_t f=h_t(f)\), \(c_{tj}=1/(\cosh\gamma_{t0}-m_{tj}\sinh\gamma_{t0})=2/(\phi_t(0)-z_t(0)m_{tj})\). The denominator is strictly positive and \(c_{tj}\le e^{|\gamma_{t0}|}\). Direct subtraction of the two coefficients gives precisely \(c_{tj}(m_{ti}-m_{tj})\) before multiplication by \(k_i\). Consequently the bulk mixed exterior is
\[
 X_{\rm mix}=\sum_{t\in I}\langle1_{i\ne0}k,(M_tL_t-L_tM_t)(c_t v)\rangle . \tag{2}
\]
This formula also cancels all other donor/terminal pairs of identical slope. In particular the exterior need not have a sign just because the matching block is zero.

## Abel sum, exact signs and bounded observations

The centered midpoint equality is
\[
 \|u_{t+1}\|^2-\|u_t\|^2
 =\|\Delta u_t\|^2+\tfrac12\|\epsilon_t h_t\|^2+\tfrac n2\mu_t^2.
\]
It follows by expanding the midpoint of \(u_{t+1}\) and \(PM_th_t\), using orthogonality to constants and the isometry of \(K\) there. Its sum is at most \(\|f\|^2\). This pays the bulk affine term in \(e\) by \((2|I|/T)^{1/2}\). The fixed-terminal operator with time rows \(\epsilon_{t-1}(0)R_{\sigma,t}\) has norm \(O(1)\) for \(l<t\le b\). Indeed loss controls the \(r_t=h_{t-1}(0)\) observation, and \(s_t=m_{t-1}(0)r_t-\mu_{t-1}+2\Delta s_{t-1}\) gives the \(s_t\) estimate. The operators with rows \(\Delta r_t,\Delta s_t\) also have norm at most one, directly from the increment loss.

We use the R255 forward estimates \(\max(q_{\sigma,t},\epsilon_t(0)^{-1})\ll G,\ \sum_{I}q_{\sigma,t}^2\ll T\) and
\(\sum_{l<t\le h}|q_{\sigma,t}-q_{\sigma,t-1}|^2/\epsilon_{t-1}(0)^2\ll G^4\).
They use the original floors, prime mark flatness, time-lag midpoint loss from zero and the mark secant estimate, independently of the terminal input. These are the forward estimates in the frozen R255 audit, “Marked rows and observation-selected cuts.”

Abel summation of the increment in (1) yields **half** its contribution as \(A_\partial+Q+J\), where
\[
\begin{aligned}
 A_\partial&=\sum_\sigma [q_{\sigma,h}R_{\sigma,b}(f_{\sigma,h})
                 -q_{\sigma,l}R_{\sigma,l}(f_{\sigma,l})],\\
 Q&=\sum_{\sigma,l<t\le h}(q_{\sigma,t-1}-q_{\sigma,t})R_{\sigma,t}(f_{\sigma,t}),\\
 J&=\sum_{l<t\le h}
  (q_{+,t-1}R_{+,t}-q_{-,t-1}R_{-,t})(v(\lambda_{t-1}-\lambda_t)).
\end{aligned}
\]
Indeed at an internal time expand old coefficient times old terminal minus new coefficient times new terminal using the new terminal for \(Q\). The row acting on the signed input in \(J\) is exactly \(-z_{t-1}(0)r_t-\phi_{t-1}(0)s_t\). Both signs of the old coefficient and the ordered input difference matter. Write \(N=\sum_{\sigma,t}\sigma q_{\sigma,t}\mu_t(f_{\sigma,t})\), \(K_0=\sum_t k_0\epsilon_t(0)h_t(f_{+,t}-f_{-,t})(0)\). Then
\[
 H+B_0+D+C_v+X_{\rm mix}+2J+2Q=e-2A_\partial-N-K_0. \tag{3}
\]
The endpoint is \(O(G)\) by contraction. Each aggregated terminal has norm at most one, as does their difference. The mean costs \(O(T/\sqrt n)\) by the pointwise mean bound and the forward squared \(q\) bound. The mark costs \(O(T/n)\). None counts atoms or sign choices.

Let \(V=\sum_{l<t\le h}\|v(\lambda_t-\lambda_{t-1})\|\), \(W=\|v\sum_{l<t\le h}|\lambda_t-\lambda_{t-1}|\|\). Then \(|J|\ll GV\). For the observation in \(Q\), decompose a moving terminal into its initial input and increments, each followed by restriction of output times to a common suffix. Its observed time norm is \(O(1+V)\).

For the columnwise refinement, pad the time axis on the right with zero rows to a power of two and extend suffixes to that endpoint. Any suffix is a disjoint sum of canonical dyadic intervals with at most one per level (including the root interval). At one level group the columns by their chosen interval. The operator on that level is a sum of submatrices with disjoint row sets and disjoint column sets, so Pythagoras bounds its norm by the original operator norm. Summation costs \(O(\log(2+|I|))\). For positive jumps let \(p_j\) be their total in column \(j\); when \(p_j>0\) randomly choose one jump time with mass proportional to its size and apply that column's suffix to input \(p_j v_j\). Zero columns may choose the empty suffix. The expectation is the positive cumulative input at every row. Repeat for the negative jumps and add the one fixed initial terminal. This proves the \(O(1+GW)\) bound for each sign, including arbitrary ties and empty intervals. Applying weighted Cauchy–Schwarz to \(Q\) proves
\[
 |H+B_0+D+C_v+X_{\rm mix}+2J|\ll_\eta 1+G^2\min(1+V,1+GW). \tag{4}
\]
For a subcritical right side the remaining signed positive part includes \(2J\). Under \(G^2(1+V)=o(T^{1/4})\), \(J\) can also be removed. In general (3) retains \(2Q\) as well.

## Hard schedules, switching and the square price

Let a binary \(\lambda_{tB}\) choose one whole marked identity for atom \(B\) at time \(t\). Use (3) with its actual exterior and add its genuine matching inside to the left. For fixed \(B\), summing the backward loss gives \(\sum_I\|\epsilon_t h_t(v^B)\|^2\le2\|v^B\|^2\); summing in \(B\) costs at most two. On the matching sites the other factor is \(\sigma k_i e^{\sigma\delta_{ti}}\). Instantaneous minimization takes plus at \(\delta\le0\), minus otherwise. Thus its matching absolute cost is at most \(\sqrt{2|I|}\|1_S k\|\ll_\eta\sqrt{E_b/T}\), even summing absolute site contributions. For any schedule \(s\) an explicit mismatch price is
\[
 M(s)=\sum_{t,B}\sum_{i\in B}k_i^2\,1_{\text{wrong sign}}\big(e^{2|\delta_{ti}|}-e^{-2|\delta_{ti}|}\big).
\]
The squared coefficient sum is exactly \(P_{\min}+M(s)\), where \(P_{\min}=\sum_{t,i\in S}k_i^2 e^{-2|\delta_{ti}|}\). A tie has zero price. Cauchy–Schwarz gives total absolute matching cost at most \(\sqrt{2(P_{\min}+M(s))}\). Thus \(M(s)=o(\sqrt T)\) pays mismatch at decision scale. This bound does not use occupation as a second source of funds.

Put \(m\) allowed internal boundaries strictly after \(l\) and at most \(h\); cut before those times. Suppose each atom makes at most \(r\) sign switches. Then \(W\le r\) and \(\sum_t\|v(\lambda_{t-1}-\lambda_t)\|^2\le r\). Cauchy–Schwarz over the actual boundaries gives \(|J|\ll G\sqrt{rm}\), while \(|Q|\ll G^2(1+rG)\). For fixed \(r\), \(m=\lfloor\sqrt T/G^4\rfloor\) permits a subcritical input cost \(O_r(T^{1/4}/G)\). Any such grid works, including the no-boundary case. For instance choose boundaries \(l+\lfloor j|I|/(m+1)\rfloor,\ 1\le j\le m\), capping \(m\) at \(|I|-1\). At \(r=0\) each atom independently chooses its own constant sign with \(J=0\) and \(Q=O(G^2)\). Time-independent convex choices work too, by linearity and the same fixed-terminal bounds.

R255 uses **one** sign for the full receiver on each common block. Its observation-selected cuts control the jumps of the particular unsplit row with \(O(G^2(1+\sqrt T/L))\) error at spacing \(L\); its covered-cell method allocates part of the original debit. Here a column/atom can switch differently on the common grid, the tested rows change with the terminals, and the matching price and the original debit remain separate. The R255 block bound does not transfer to unrestricted independent atom switches. Neither optimizing this square price nor the existence of additional schedules improves the fully restored signed identity by itself.

## Paying temporal dependence together, and localizing the even exterior

Two further estimates use the actual prime quantities and hold on the entire energy range. First, compare the **signed** mixed Abel increment to any static profile \(0\le\beta_i\le1\) constant on atoms. Write \(\mathcal M_\beta\) for the matrix with time rows \((v_i(\lambda_{ti}-\beta_i))_i\), and \(\|\cdot\|_*\) for the sum of singular values. Before summation by parts the exact difference of half-increments is the trace pairing of this matrix with the time-row operator
\[
 q_{+,t}\Delta R_{+,t}-q_{-,t}\Delta R_{-,t}
      =-z_t(0)\Delta r_t-\phi_t(0)\Delta s_t .
\]
Its operator norm is \(O(G)\) by midpoint loss for the two fixed-terminal increment operators. Trace duality bounds the difference by \(O(G\|\mathcal M_\beta\|_*)\). For static \(\beta\), the original half-increment is \(O(G^2)\) by ordinary Abel. This gives the variation-free sufficient comparison
\[
 |H+B_0+D+C_v+X_{\rm mix}|
 \ll_\eta 1+G^2+G\inf_\beta\|\mathcal M_\beta\|_* . \tag{5}
\]
In particular this pays \(J,Q\) and the endpoints **together** when the last term is subcritical. It need not pay the two variations separately. Separately one can test \(J\) against the jump matrix with rows \(v_i(\lambda_{t-1,i}-\lambda_{ti})\). Its trace norm times \(O(G^2)\) bounds \(|J|\), by factoring \(\epsilon_{t-1}(0)\) into the bounded fixed-terminal observation and using the mark bounds in the remaining row multiplier. Low rank and small square amplitude can be relevant even when a profile oscillates. Neither numerical smallness of these matrices nor low rank on a sequence of primes is assumed.

Here is a deterministic localization of (5) using the actual warm phases. Put \(y_{ti}=\sqrt n\,z_t(i)\) on the bulk, \(u_T=G^2T^{-1/8}\). If \(|y_{ti}|\ge u_T\), then
\[
 1-|m_{ti}|\le {2\over T y_{ti}^2}\ll G^{-4}T^{-3/4},
 \qquad |\lambda_{ti}-1_{y_{ti}<0}|\ll G^{-2}T^{-3/4}.
\]
The second inequality follows from the logistic formula, \(e^{2|\gamma_{t0}|}\ll G^2\), and \(e^{-2|\gamma_{ti}|}\le 1/(T y_{ti}^2)\). Retain the exact soft input on \(|y|<u_T\), and snap it to the indicated binary value elsewhere to form \(\widetilde\lambda\). Replacing \(\lambda\) by this snapped profile **only in the half-increment estimate** costs \(O(GT\cdot G^{-2}T^{-3/4})=O(T^{1/4}/G)\). This uses the sum of the individual row norm bounds, so even arbitrarily many snapped sites or switches introduce no extra factor. The exterior in (5) still uses the true soft weights. Relative to static plus, only positive saturated times and the narrow transition band have nonzero rows or entries in \(\widetilde\lambda-1\). Their signed contribution or trace-norm price is unknown. The original occupation bounds \(\sum_{t,i}v_i A_{+,t}(i)\); by itself it gives no count of visits near zero where \(A_+\) can be of order \(1/\sqrt{nT}\).

The true terminal and original threshold give a growing **paid terminal subwindow**, including on a putative bad prime sequence. For \(H>0\), let \(c=\eta d/\sqrt n\). On \(S\cap\{z_t\ge-c\}\) the hinge definition gives \(Hv_i\le -z_b^0(i)-c\le z_t(i)-z_b^0(i)\). On \(S\cap\{z_t<-c\}\) the logistic estimate gives \(1-\lambda_{ti}\ll_\eta G^2/T^3\). Equal-floor nonexpansiveness from the zero start yields \(\|z_b-z_t\|\le\|z_{b-t}\|\ll\sqrt{b-t}\), and warm-to-cold endpoint cost is \(O(1)\). Therefore
\[
 \|v(1-\lambda_t)\|\ll_\eta \frac{1+\sqrt{b-t}}{H}+\frac{G^2}{T^3}.
\]
On the last \(L\) times of \(I\), their sum is \(O_\eta(L^{3/2}/H+LG^2/T^3)\). Twice this pays the actual \(V\) internal to that slice, and also its \(W\le V\). The change from static plus in the signed half-increment on that slice costs at most \(O_\eta(GL^{3/2}/H+LG^3/T^3)\) by the raw increment rows. The same bound pays its internal \(J\); a boundary costs \(O(G)\). If the original hinge fails, pass to a subsequence with \(H\ge c' T^{1/4}\). Taking \(L=\lfloor T^{1/3}/G\rfloor\) makes both signed costs \(o(T^{1/4})\). The static plus half-increment on any interval is \(O(G^2)\). Thus the actual soft Abel increment on that growing terminal slice is paid, at both critical and higher energies on a violating subsequence. The estimate loses strength toward the beginning of the window, where its norm bound can exceed one. The estimate pays this part of the real orbit.

There is a separate unconditional saving **within the actual signed exterior**. Remove the two same-sign rectangles from (2) at each time, using the sets \(P_t=\{i\ne0:y_{ti}\ge u_T\}\) and \(N_t=\{i\ne0:y_{ti}\le-u_T\}\) for both donor and terminal indices. On one rectangle \(A\times A\) of sign \(\sigma\), replace the factor \(m_{ti}-m_{tj}\) by \((m_{ti}-\sigma)- (m_{tj}-\sigma)\). Each term is a single pairing with \(L_t\), a contraction, and \(c_{tj}\ll G\). Its absolute value is at most \(O(G^{-3}T^{-3/4})\|1_A k\|\|1_Av\|\). Cauchy–Schwarz over the two disjoint rectangles and summing in time give \(O(T^{1/4}/G^3)\). Exact matching entries already vanish. Thus the mixed exterior in (3)–(5) can be restricted to opposite saturated phases or interactions with a member in the transition band, at subcritical cost, unconditionally. The sets and rows preserve inversion. This deletes coherent same-phase terms; it gives no sign to the surviving exterior. It also leaves every term in the original debit intact.

For any static convex choice \(\beta\), denote its exterior and matching signed inside by \(X_\beta,I_\beta\). Subtract its charged version of (3) from (3). Uniformly over \(\beta\),
\[
 X_{\rm mix}+2J+2Q=X_\beta+I_\beta+O(1+G^2).
\]
This is a constraint on any proposed gain from the switch of representation. A smaller uncharged exterior on one side must be checked against its signed corrections. For fixed \(\beta\) the attainable signed matching interval on an atom has endpoints \(I_{+,B},I_{-,B}\), the time-integrated genuine matching contributions of (1). Its minimum absolute distance from zero is attained by clipping zero to the interval and interpolating. Atoms are independent in this static calculation. The attainable aggregate interval is the sum of these intervals, and per-atom cancellation is stronger than aggregate cancellation. The next finite obstruction tests even the weaker aggregate claim.

## Two obstructions and their precise scope

At \(\eta=1/200\), the exact \(p=37\) receiver consists of the **single mirror atom** \(\{8,10\}\) in the least-generator indexing. Outward interval computation gives \(I_{+,B}\in(-.001617,-.001615)\) and \(I_{-,B}\in(-.008367,-.008365)\). Every time-independent convex weight leaves a strictly negative matching term on this actual prime. Thus a static convex weight cannot in general deliver exact integrated matching cancellation. The obstruction is finite, and both fixed values are small in absolute units. At the same threshold, \(J\in(.00166,.00168)\) at \(p=13\), with the singleton receiver \(\{3\}\), and \(J\in(-.000085,-.000084)\) at \(p=53\). A universal one-sided sign for this signed input cost fails already on actual prime orbits. No eventual or asymptotic sign assertion is contradicted by that pair.

These statements use a separate 256-bit Arb replay on exact prime inputs. It constructs the integer Legendre symbol, encloses the real circulant by rational-angle cosines, iterates the two zero starts with interval square roots, decides every bulk hinge sign strictly, and propagates each centered weighted atom. It encloses the two integrated matching entries and the old-weight/current-row Abel input. The rational threshold is supplied before all operations. This provides finite exact-input enclosures, distinct from the FFT screens below.

There is also an asymptotic obstruction to a reflection-uniform inference from small variation to a favorable signed exterior. In the R255 **five-cell Walsh control**, \(n=2m^2,\ m=2^k,\ 0<\eta<\gamma_*=\sqrt2-1\). The audited forward row on the nonmarked part of its distinguished cell has increments \(-(\gamma_*+2^{-t}+o(1))/\sqrt n\) uniformly, and the mark is \(o(1)\). The actual receiver is exactly that cell minus the mark, with constant terminal value. In particular the warm receiver satisfies \(z_t(i)\le-c t/\sqrt n\) on the delayed window for fixed \(c>0\) and large \(m\). Hence \(1-\lambda_{ti}\ll1/(Tt^2)\) there; the triangle inequality on consecutive defects gives \(W=V\ll1/(Ta)\), without needing monotonicity. The backward and marked comparison applies to this centered flat reflection. Here the removed mark is bounded by \(O(T|k_0|)=O(T/\sqrt n)\) using model flatness; the prime value \(k_0=-1/n\) is unnecessary. Natural group inversion fixes the sites. More generally the cancellation only needs the phases constant on the chosen atoms. By the audited asymptotics \(B_0=O(1),\ C_v=o(T^{1/4}),\ D=(\eta+o(1))d/\sqrt{2m}\) and \(H=(\gamma_*-\eta+o(1))d/\sqrt{2m}\). Consequently
\[
 X_{\rm mix}=-(\gamma_*+o(1))\,d/\sqrt{2m},\qquad
 [-B_0-D-C_v-X_{\rm mix}-2J]_+=(\gamma_*-\eta+o(1))\,d/\sqrt{2m}.
\]
Here \(d/\sqrt{2m}\asymp T^{1/4}\). Even vanishing actual variation and exact matching cancellation leave a decision-scale negative exterior after the full debit. This conclusion uses an actual orbit of the audited model. Its operator is a Walsh reflection, so it gives no prime counterexample. The prime sign enclosures above use different, actual Legendre operators.

## Prime screens and signed replay

The FFT replay uses the integer prime symbol from the repository, counting norms, warm and cold forward trajectories, and \(\eta=.005\) unless specified. Each row of the backward calculation starts from the centered full weighted atom; the two moving tests are imposed only at evaluation time. The independent ball replay uses a dense cosine circulant and no FFT. All values below are unscaled. For the seven requested forward screens:

| \(p\) | \(T\) | Sites | \(E_b\) | \(H\) | \(V\) | \(W\) | Minimum \(\lambda\) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 53 | 3 | 4 | 4.23323 | .640586 | .047555 | .047522 | .885963 |
| 97 | 4 | 2 | 4.30181 | .160824 | .038188 | .038188 | .932473 |
| 373 | 6 | 16 | 4.57360 | .276879 | .020041 | .019001 | .957744 |
| 997 | 8 | 40 | 5.29643 | .394354 | .023740 | .022858 | .921864 |
| 12553 | 19 | 194 | 5.41474 | .111595 | .037286 | .035365 | .705151 |
| 100049 | 37 | 654 | 5.64986 | .064055 | .008900 | .008042 | .906955 |
| 1000033 | 80 | 266 | 5.64460 | .007764 | .006407 | .005832 | .967667 |

Each of these seven has plus as the instantaneous minimum at every atom and time. The fixed-per-atom, shared-quarter-block and best at-most-one-switch per atom on the quarter grid all attain exactly the fixed-plus square proxy on these runs. At the additional \(p=2069\), one atom \(\{166,-166\}\) switches to plus before time 5. Its instantaneous schedule yields total square price .0267520622 against .0268069458 for fixed plus. The allowed quarter boundaries are 14, 24 and 34, and the best short square schedule again takes fixed plus. Thus instantaneous selection can realize a finite square saving and a prescribed grid can miss it. At \(\eta=.1\) the support sizes at \(53,97,373,997\) are \(2,0,0,2\); \(p=5\) is empty at \(\eta=.005\). The run at \(p=317\) has a singleton and seven two-site atoms in one receiver.

For a fixed sign write \(Y_\sigma=X_\sigma+I_\sigma\), the bulk signed source including its matching inside. The two signs have different Abel corrections. The column \(L=-B_0-D-C_v-X_{\rm mix}-2J\) retains the actual debit, before adding the remaining terms in (3) or taking a positive part.

| \(p\) | \(Y_+\) | \(Y_-\) | \(X_{\rm mix}\) | \(J\) | \(Q\) | \(L\) |
|---:|---:|---:|---:|---:|---:|---:|
| 53 | −.861717 | −.483693 | −.850890 | −.000084702 | .00477535 | .069451 |
| 97 | −.408771 | −.239164 | −.403653 | −.000051364 | −.00029156 | −.164561 |
| 373 | −.473326 | −.412406 | −.472617 | −.000004687 | −.00058589 | −.206882 |
| 997 | −.641028 | −.553971 | −.640417 | −.000004813 | −.00009170 | −.045081 |
| 12553 | −.364035 | −.351061 | −.363995 | .000000021 | −.00000176 | −.140542 |

For example at 53, \(B_0=.404480,\ D=.017246,\ C_v=.359883,\ e=-.056664,\ A_\partial=-.354376\) for soft mixing. Omitting the endpoint at these finite sizes would badly misestimate \(H\). The output gives mark, mean, endpoints, \(Q,J\) and full restored source for every signed plan. Largest discrepancies across the recorded runs were \(1.7\cdot10^{-16}\) for (1) on an individual row and \(6.7\cdot10^{-16}\) for a restored full source. Maximum absolute soft matching block was below \(3.5\cdot10^{-18}\). The terminal trace estimate (5) with \(\beta=1\) has matrix norms .127337, .143021, .070764, .070391 and .082073 on the five displayed signed runs. The two largest primes have forward screens only.

A separate objective minimizes the **sum of absolute time-integrated signed matching terms per atom**. The replay enumerates both constant signs and both orientations of one switch on each of three quarter boundaries, independently on each atom. At \(p=373\) this price decreases from .00332822 for the best per-atom constant signs to .00282683: atoms represented by 64 and 81 switch to plus before time 8. At \(12553\) it decreases from .000078764 to .000076153 with five switches. The signed-short exterior, signed matching total and \(J\) there are respectively −.3640340, −.00000562 and +.000000251. In contrast its original scalar source after restoring every correction is the same −.6397741 as for soft and fixed plus. At \(p=97\) the two signed hard minima coincide. The static **convex** interpolation brackets zero separately on every atom at \(53,97,373,997\), but leaves total nearest absolute matching cost \(6.43\cdot10^{-8}\) on three nonbracketing atoms at \(12553\). A favorable choice for a signed inside objective does not establish a gain on the exterior with the full debit. The small-threshold diagnostics do not bound \(V,W\), the trace price, or \(L\) uniformly in \(p\) or at higher energy.

## Replay commands

Run from the specified checkout. The mission comparison uses the R258 coordinator while it is current. The numerical commands are independent of that status. The JSONL contains both invocations in this order; the byte comparison uses the local NumPy 2.3.5 / SciPy 1.16.3 environment. The ball proof uses python-flint 0.9.0.

~~~sh
cd /Users/lyuyuwei/Paley
python3 -B scripts/round_review.py check --current
python3 -B scripts/round_review.py mission --call receiverwise-mixed-marks | cmp - coordination/missions/round-259/receiverwise-mixed-marks.md
shasum -a 256 coordination/round-258.json coordination/drafts/round-259-receiverwise-mixed-marks.md research/round-{257,258}-acceptance.json research/gpt-independent-audit-{255,257,258}.md research/gpt-random-piece-column-return-258.md research/paley-258-random-piece-column-return-replay.py research/gpt-isolated-audit-220.md
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
study=research/paley-259-receiverwise-mixed-marks-check.py
(
  .venv/bin/python -B "$study" --full 5 13 37 53 97 317 373 997 2069 12553 --screen 100049 1000033 &&
  .venv/bin/python -B "$study" --eta .1 --full 53 97 373 997
) | cmp - research/paley-259-receiverwise-mixed-marks-results.jsonl
.venv/bin/python -B research/paley-259-receiverwise-mixed-marks-balls.py
shasum -a 256 research/gpt-receiverwise-mixed-marks-259.md research/paley-259-receiverwise-mixed-marks-{balls,check}.py research/paley-259-receiverwise-mixed-marks-results.jsonl
~~~

The floating-point checker SHA-256 is `37774b915db31954d7b86b1e37b4b18e738e521d7f47febb1d2e9942466b168d`, the Arb checker SHA-256 is `ee20eb95d4626a665e42ef10541d9cddc8c0294e3f5b66af60ad3b76c7ea78ce`, and the result JSONL SHA-256 is `9f36b44463c3458fa45f07f123126ab7f4cd1dad464a3b211f08962584557d48`. The report's own final digest is supplied in the handoff.

## Verdict

**Partial prime result.** Exact convex cancellation removes every matching inversion block. Equation (3) preserves the original signed prefix, full threshold and all occupation. Same-sign saturated rectangles of the true even exterior cost \(o(T^{1/4})\) throughout the allowed energy range. On any violating prime subsequence the actual hinge also pays the moving Abel increment over the last \(\lfloor T^{1/3}/G\rfloor\) times. The trace estimate (5) gives a second sufficient route to pay the full temporal contribution without summing absolute jumps. Its all-window prime price remains open.

**Obstructions.** On the actual prime \(37\), no static convex mixture cancels even the aggregate integrated matching inside. The input term takes both signs on exact prime inputs. In the five-cell reflection it is negligible while the fully charged mixed exterior is still critical. These facts constrain the proposed shortcuts at their stated scopes.

**Remaining estimate.** Write \(X_{\rm rem}\) for the true mixed exterior after the proved rectangle deletion. With no further temporal assumption the original prime obligation is exactly equivalent at decision scale to
\[
 [-B_0-D-C_v-X_{\rm rem}-2J-2Q]_+=o(T^{1/4}).
\]
This corrected mixed expression and R258’s original charged \([-B_0-D-C_v-Z]_+\) differ by \(o(T^{1/4})\), since both approximate \(H\) at that precision. R258 retains its propagated matching return; (2) removes it at the cost of the temporal terms in (3). Equation (4) removes \(2Q\) under its stated subcritical price; (5) can remove both temporal corrections under its trace price. The mixed exterior still contains the opposite saturated signs and the thin forward phase band with its true adjoints. The branch \(E_b=o(\sqrt T)\) follows directly from \(H\le\sqrt{E_b}\). Both \(E_b\asymp\sqrt T\) and growing \(E_b/\sqrt T\) up to \(E_b\le8T\) remain open. This is the sole investigator's assessment for R259.
