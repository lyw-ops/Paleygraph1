# Exterior donor bounds from the physical sender mask

The previous \(p=389\) replay cleared the full original price on all 18 receiver rows by deleting five exterior reflection pairs from the sender. The actual occupation, endpoint and clipping tests force four of those pairs to retain their full amplitude, even when their thresholds move by 25%. With those physical tests imposed and the receiver source frozen, the enlarged exterior box gives \(b_{1/32}>0.85\) on this finite fixture. The proof below is an unreviewed local draft. [Previous exterior thinning](round-296-frozen-receiver-exterior-shortage.md) · [Interval replay](round-296-exterior-donor-physical-envelope-check.py)

## From the physical tests to amplitude bounds

Use the original \(U=A_b-A_{a_0}\), receiver \(S=\operatorname{supp} g\), \(H=\|g\|\), \(v=g/H\), original price \(\pi\), and \(h_\delta=\pi+(1-\delta)g\) on \(S\). The source is \(\psi=a_{\rm keep}U\), with \(Y=-K\psi\). Write \(P_j\) for the maximum over the cold and warm positive factors at both endpoint lists from the R295 cut, and \(\kappa=T^{-3/40}\). Off \(S\) and the mark, the gates use \(|U_j|\), \(W_j\), \(P_j\), and the R283 water clip. [Original mask and price](../../research/gpt-independent-audit-283.md) · [Both physical endpoint lists](round-295-sender-uniform-endpoint-occupation.md)

Set \(D_j=u_1(j)-A_{a_0}(j)\), \(e_j=[-D_j]_+\), and \(B_j=[e_j-\lambda]_+\), where \(\lambda\) is the least nonnegative level with \(\sum_jB_j\le B_*\), \(B_*=\theta\sqrt n/(4L_K)\). For any nonempty set \(J\) of sites, the budget gives
\[
 \lambda_-(J)=\left[\frac{\sum_{j\in J}e_j-B_*}{|J|}\right]_+
    \ \le\ \lambda\ \le\ \lambda_+=\max_j e_j.
\]
Indeed \(\sum_{j\in J}(e_j-\lambda)\le\sum_jB_j\). The upper bound follows by testing the zero-excess level. Either bound can use an outward enclosure of the physical inputs. Define \(c_j(\lambda)=1\) when \(D_j>0\), zero when \(D_j=0\), and \(\min(1,\lambda/|D_j|)\) when \(D_j<0\). The clipped factor satisfies \(|F_j|=c_j(\lambda)|D_j|\) and the water multiplier is \(m_0(j)=c_j(\lambda)\mathbf1_{|F_j|>q_0}\).

For a tolerance \(0\le\rho<1\), put \(t=1-\rho\) and \(l=1+\rho\). Allow the lower cutoff \(q_0=M^{-3}/T\) to vary between \(tq_0\) and \(lq_0\), the upper cutoff \(q_1=M/(4\sqrt T)\) between \(tq_1\) and \(lq_1\), and the bounds \(M^3|U_j|\) and \(\kappa|U_j|\) by the same factors. Exterior gates can vary by reflection pair within those intervals. The original exterior mask is one member. Define its lower envelope \(\ell_j=c_j(\lambda_-)\) if all the following hold and zero otherwise:
\[
 |U_j|>lq_0,\quad |U_j|\le tq_1,\quad
 W_j\le tM^3|U_j|,\quad P_j\le t\kappa |U_j|,\quad
 |D_j|c_j(\lambda_-)>lq_0.
\]
The upper envelope \(u_j=c_j(\lambda_+)\) uses the same comparison with \(t,l\) exchanged, and is zero if even those tests fail. These statements use monotonicity of \(c_j\) and respect the closed and strict edges of the original gates. \(D_j>0\) or \(0<-D_j\le\lambda_-\) gives full retention at every site passing the tighter tests. The intervals permit a site with zero original source to enter when it passes the looser tests.

## Signed exterior contribution and receiver rows

Write \(\zeta=\mathbf1_S\psi\). Off \(S\) and the mark let \(A\) range over reflection orbits, with \(j\mapsto-j\). The physical data come from the even zero-start trajectories since the kernel and the forcing are invariant under reflection. Require a common exterior coefficient \(z_A\) on each orbit. Put \(\ell_A=\max_{j\in A}\ell_j\), \(u_A=\min_{j\in A}u_j\), and define \(L_A(f)=\sum_{j\in A}U_j(Kf)_j\) for a probe \(0\le f\le v\) supported on \(S\). Over the box \(\ell_A\le z_A\le u_A\) the exact minimum of \(\langle f,h_\delta+K\psi'\rangle\) is
\[
 \mathcal G_\delta(f)=
 \langle f,h_\delta+K\zeta\rangle+
 \sum_A \min\{\ell_A L_A(f),u_A L_A(f)\},
 \qquad
 \psi'=\zeta+\sum_A z_A\mathbf1_A U.
\]
The identity uses self-adjointness of \(K\), and each scalar minimum is independent in the box. In particular, \(\mathcal G_\delta(v_i\mathbf1_{\{i\}})>0\) certifies that receiver \(i\) misses even the lowered threshold for every box member. The corresponding \(v_i^2\) can be credited once per certified row. For a general probe, \(\mathcal G_\delta(f)\le\sum_Sv_i[h_\delta(i)-Y_i]_+\) for the original source. The weighted R295 estimate bounds the prime limsup of \(\mathcal G_\delta(f)/N\) by \(O_\eta(M^{-1})\). Thus a fixed positive lower bound on \(\mathcal G_\delta(f)/N\) would rule out cofinal qualification on the subclass where that bound holds for sufficiently large fixed \(M\). [Accepted weighted estimate](../../research/gpt-independent-audit-295.md)

## Size of the occupation and depth relaxations

At sufficiently large fixed \(M\), vary the exterior \(W\) and \(P\) thresholds and the lower and upper **depth** thresholds by at most \(0<\rho\le1/2\), retaining the original water multiplier \(m_0\) with its original \(|F|\) cutoff. For any perturbation of this form, let \(\Delta\) be the change in exterior sender. Then
\[
 \limsup_{p\ {\rm qual}}\frac{\|\mathbf1_S K\Delta\|}{N}
   \ll_\eta M^{-1}.
\]

Here is the split proving the bound. Outside \(E(M/2)\), split the changes into the R280 low set \(L(M/2)\) and the high part \(q_1(M/2)<|U_j|\). The low part costs at most \(\|\mathbf1_{L(M/2)}U\|\) by contraction. The high part has \(\ell^1\) norm at most \(\|U\|^2/q_1(M/2)\), so its image on \(S\) has norm at most \(L_K\sqrt{|S|}\|U\|^2/(\sqrt n\,q_1(M/2))=O_\eta(N/M)\). This uses \(\theta\sqrt{|S|}\le\|x_b\|\) and \(\theta=\eta(b-a_0)/\sqrt n\). Inside \(E(M/2)\) all the depth and \(W\) tests pass even at their tighter limits. The source can change there only where \(P_j>\kappa|U_j|/2\). The R295 interpolation and curvature estimate gives \(\|\mathbf1_{E(M/2)}P\|=O_M(T^{1/10})\). This costs at most \(2\kappa^{-1}\|\mathbf1_{E(M/2)}P\|=O_M(T^{7/40})=o_M(N)\). The three estimates hold uniformly over exterior choices, including a separate choice at each site. A varying \(|F|\) cutoff or clipping level needs its own estimate. [R280 low-set estimate](../../research/gpt-independent-audit-280.md) · [R295 endpoint interpolation](round-295-sender-uniform-endpoint-occupation.md)

## Finite certificate

The genuine \(p=389\) zero-start trajectories have \(T=6,\eta=1/200,M=4\). The replay uses the earlier fixture's finite lag choices \(q=2\), \(k=2\) in the endpoint maximum. The 18 original receivers and their prices use the exact orbit. Here \(u_2=0\), so the price is \(\theta+\beta-KB\). The lower water bound uses \(J=\{11\}\) and gives approximately \(0.1104851238381\). The upper bound is approximately \(0.1299055514210\). The box uses \(\rho=1/4\), the actual source on \(S\), and both envelope bounds on the exterior. Thirty-eight exterior sites have a positive lower bound and 62 have a positive upper bound. Three reflection pairs absent in the actual mask can enter. The previous deletion pairs represented by \(25,31,56,87\) are pinned at their actual full amplitudes. Pair \(36\) can vary.

The 1024-bit Arb replay certifies \(\mathcal G_0(v_i\mathbf1_{\{i\}})>0.0110\) and \(\mathcal G_{1/32}(v_i\mathbf1_{\{i\}})>0.00715\) for \(i=48,146\), with a common amplitude for each exterior reflection pair. Their combined squared receiver weight is \(0.8509543540859\) to the displayed precision. A prime-uniform positive lower bound for the genuine endpoint lists would advance the first gate. Any direct signed comparison also has to include the original complete price and the R287 corrections on exceptional primes.

Replay from the checkout with `python -B coordination/drafts/round-296-exterior-donor-physical-envelope-check.py` using Python with `python-flint`.
