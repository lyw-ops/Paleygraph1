# Use the cold phase identities to remove fixed sites from the signed warm readout

Use the genuine cold and warm zero starts, the original R295 retained physical probe \(g\), and the complete original price. The qualifying-prime limit is at sufficiently large fixed \(M\). With \(Q=Q_-^0\), the probe satisfies \(Qg=g\). The existing signed occupation reduction writes the bank work as \(\sum_{a_0<s<m}\langle g,C_s^x\rangle+O_M(1+N/G)\), using the actual cold positive factors on the original clocks. The positive cold factor vanishes on the receiver, and including the original mark costs \(O(T)|g(0)|=o_M(N)\) by its true recurrence and the Fourier flatness of the original probe. This note changes that one pairing by a subcritical error and keeps the inherited Gram term, pooled marked credit and all original prices in the comparison. [Cold occupation and signed bank](round-296-warm-bank-shared-occupation-dual.md#the-receiver-contribution-to-the-banks-occupation-is-subcritical) · [Full first-gate score](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Interpolate the actual probe with its marked value fixed at zero

Write \(j=\mathbf1/\sqrt n\), \(P=Q_+^0\), and
\[
 Q_* = Q-\frac{(Qe_0)(Qe_0)^*}{Q_{00}},\qquad g_* = Q_*g .
\]
The genuine flatness bound gives \(Q_{00}=(1-1/n-K_{00})/2\ge c>0\) at large primes. Thus \(Q_*\) is the orthogonal projector onto the negative sector with zero marked coordinate. The original Fourier flatness gives \(|g(0)|=O_M(T^{-5/4+o(1)})\). The exact negative-sector occupation telescope and the true endpoints of counting norm \(O(N)\) therefore give
\[
 \left|\sum_{a_0<s<m}\langle g-g_*,C_s^x\rangle\right|
     \ \ll_M N|g(0)|=o_M(N).                                        \tag{1}
\]
Here the full difference is in the negative sector.

For any fixed off-mark set \(F\), let \(I_F\) extend by zero and \(G_F=I_F^*Q_*I_F\). If \(G_F\) is singular, \(I_F^*g_*\) is still in its range, since \(g_*\in\operatorname{ran}Q_*\) and \(\operatorname{ran}(I_F^*Q_*I_F)=\operatorname{ran}(I_F^*Q_*)\). Define the minimum-norm solution and the corresponding change of probe by
\[
 \eta_F=G_F^\dagger I_F^*g_*,\qquad p_F=Q_* I_F\eta_F,\qquad
 g_F^{\,\rm ext}=g_*-p_F .                                          \tag{2}
\]
The remaining probe lies in the original negative sector and vanishes on \(F\) and at the mark. It is the orthogonal projection of \(g_*\) onto the vectors satisfying those restrictions, because \(p_F\) lies in the span of the columns \(Q_*I_F\). In particular \(\|g_F^{\,\rm ext}\|\le\|g_*\|\). The estimate below concerns \(\eta_F\), the column coefficients, since its sign need not agree with that of the original probe.

One sufficient bound for these coefficients comes from the genuine coset packet estimate. Suppose \(F\) lies in a fixed number of physical classes of order \(q\asymp\sqrt T\) and that its relative density and maximum nonzero difference multiplicity satisfy \(\rho_F=o(1)\) and \(R_F=o(\sqrt p)\), uniformly on the sets used. Then every supported vector has vanishing relative exceptional energy, by the difference-count bound. The ordinary packet gap gives \(I_F^*Q I_F\succeq c_1 I\) for fixed \(c_1>0\): use \(2Q=I-J-K\), the ordinary \(K\)-norm bound with fixed cutoff \(\epsilon<1\), and \(\|I_F^* J I_F\|=|F|/n\). The norm loss from anchoring is at most \(C |F|/n=O(q^{-1})\) since \(F\) excludes zero and \(Qe_0\) has entries \(O(n^{-1/2})\) there. Consequently \(\|\eta_F\|\ll\|I_F^*g_*\|\). An observed bound on the actual solution in (2) also suffices, without a full gap. [Difference-count estimate](round-296-warm-bank-weighted-packet-autocorrelation.md#estimate-the-exceptional-projection-by-centered-spatial-correlations) · [Packet gap and exceptional space](round-296-warm-bank-twisted-coset-packet-bound.md#only-a-small-fraction-of-packets-can-contribute-a-large-compression)

## The exact phase correction replaces first velocities by their differences

Write \(\delta_s=x_{s+1}-x_s\) and let \(\mu_s=j^*A_s^x=j^*C_s^x\). For each fixed \(F\) put \(e_F=I_F\eta_F\) and \(\gamma_F=\langle Qe_0,e_F\rangle/Q_{00}\), so \(p_F=Q(e_F-\gamma_F e_0)\). The true negative and positive phase identities are
\[
 Qx_{s+1}=-Q A_s^x,\qquad P A_s^x=P\delta_s,\qquad J A_s^x=\mu_s j.
\]
Subtract two consecutive clocks to obtain
\[
 \begin{aligned}
 \langle p_F,C_s^x\rangle
 &= -\langle p_F,\delta_s\rangle\\
 &= \langle e_F,A_s^x-A_{s-1}^x\rangle
      -\gamma_F(A_s^x(0)-A_{s-1}^x(0))\\
 &\hspace{8mm}
      -\langle P(e_F-\gamma_F e_0),\delta_s-\delta_{s-1}\rangle
      -(\mu_s-\mu_{s-1})\langle j,e_F-\gamma_F e_0\rangle .            \tag{3}
 \end{aligned}
\]
This identity gives a sign-preserving correction for the exact probe \(g_*\). In particular the subtraction \(g_*-p_F\) is not applied to any original source, row price or marked correction.

## Control the correction on overlapping short blocks

Take actual blocks \(B_\nu\) of lengths comparable to \(\ell\asymp N\) in a late interval starting at \(l\ge c_0T\). Their overlap is bounded. Let \(0\le\vartheta_{\nu,s}\le1\) be supported in \(B_\nu\), zero at its endpoint clocks, with \(\sum_\nu\vartheta_{\nu,s}\le1\) and forward differences bounded by \(C/\ell\), including at the boundary. Consecutive triangular weights of spacing \(\ell\) can cover the interior with sum one. At times not fully covered the remaining weight on \(g_*\) is retained. For each \(\nu\), take a fixed set \(F_\nu\subset V\setminus(S\cup\{0\})\) over the block, where \(V\) consists of a fixed number of residues modulo \(q\asymp N^2\). Assume the small cold negative means and the coefficient controls
\[
 \sup_{i\in F_\nu}\frac1{|B_\nu|}\sum_{s\in B_\nu} A_s^x(i)
     \le \frac{C}{N\sqrt n}, \qquad
 \sup_\nu\|\eta_{F_\nu}\|=O_M(1),\qquad
 T^{-1}\sum_\nu |B_\nu|\,\|\eta_{F_\nu}\|^2=o_M(1).                   \tag{4}
\]
The second condition in (4) can be weakened to \(\sup_\nu\|\eta_{F_\nu}\|=o_M(N)\), since it controls only the marked variation. Under the sufficient Gram bound after (2), the last two conditions follow, for example, from bounded \(\|g\|\), \(|g_i|\le C/\sqrt{n/q}\) on the chosen sites, and
\[
 \frac{1}{T(n/q)}\sum_\nu |B_\nu|\,|F_\nu|=o(1).
\]
The negligible marked correction to \(g\) is bounded globally by (1). The small-debit fixed-site calculation gives the small cold negative mean and averaged small site measure on its selected region. The contact sums used for that calculation change only by the bounded overlap factor when two grids of overlapping short blocks are used. A Gram or actual coefficient bound is still needed. [Fixed-site small-debit alternative](round-296-warm-bank-averaged-reciprocal-debit.md#the-small-debit-alternative-uses-spatially-fixed-sites-inside-each-block)

Sum (3) with the weights \(\vartheta_{\nu,s}\). For the first term sum by parts on each block. Because the weight vanishes at the endpoints, all remaining \(A_s^x\) are inside \(B_\nu\). By (4) its absolute cost is at most
\[
 \frac{C}{N\sqrt n}\sum_\nu \sqrt{|F_\nu|}\,\|\eta_{F_\nu}\|
       \ \ll\ \frac{1}{N\sqrt q}\sum_\nu\|\eta_{F_\nu}\|=o_M(N).
\]
The last step uses \(O(T/N)\) blocks and the squared-average bound in (4).

The same-floor lag-one loss starting at \(l-1\) gives, on the late interval,
\[
 \sum_s\big(\|\delta_s-\delta_{s-1}\|^2
                      +2|\mu_s-\mu_{s-1}|^2\big)=O(N^{-2}).
\]
The two terms in the last line of (3) are then \(o_M(N)\) by bounded overlap and the same squared-average coefficient bound. This step uses changes of the actual velocities, whose square sum is smaller than that of the velocities themselves.

For the marked term, flatness gives
\[
|\gamma_{F_\nu}|\ll \sqrt{|F_\nu|/n}\,\|\eta_{F_\nu}\|
                 \ll N^{-1}\|\eta_{F_\nu}\|.
\]
Write \(x_s(0)=2\sinh a_s\), so \(A_s^x(0)=e^{-a_s}\). The scalar marked part of the lag-one deficit bounds \(\sum_s|a_s-a_{s-1}|^2=O(N^{-2})\) on the same late interval, since the scalar deficit is \(16\sinh^2((a_s-a_{s-1})/2)\). Also \(|A_s^x(0)-A_{s-1}^x(0)|\le(A_s^x(0)+A_{s-1}^x(0))|a_s-a_{s-1}|\). The genuine row bound at the mark and \(\sum_s\mu_s^2=O(T)\) give \(\sum_s|x_s(0)|^2=O(T)\), by \(|x_{s+1}(0)|\le |x_s(0)|/2+C\mu_s\) and the zero start. Since \(A_s^x(0)\le1+|x_s(0)|\), the total marked variation in these blocks is \(O(N)\). Its weighted cost in (3) is \(O_M(1)\) using \(\sup|\gamma_{F_\nu}|\) and \(\sum_\nu\vartheta_{\nu,s}\le1\). [Physical lag-one loss and unit-mark formula](round-296-full-marked-velocity-cross-sector.md)

In particular, define the time-dependent negative-sector probe
\[
 \widehat g_s=\left(1-\sum_\nu\vartheta_{\nu,s}\right)g_*
                       +\sum_\nu\vartheta_{\nu,s}\,g_{F_\nu}^{\,\rm ext}.
\]
Equations (1)–(4) prove
\[
 \boxed{\quad W^*=\sum_{a_0<s<m}\langle\widehat g_s,C_s^x\rangle
                                      +o_M(N).\quad}                  \tag{5}
\]
Every block component of this new readout acts on the literal exterior of its own selected set. The residual still enters the original signed comparison with the same marked and warm prices. The result pays the correction for changing site sets on the \(N\)-clock scale. An upper sign for the remaining exterior readout jointly with the original prices is still required.

## Retain only the small Gram eigenvalues on the selected sites

Suppose the small cold negative mean in (4) holds and
\[
 \sigma_T^2 = T^{-1}\sum_\nu |B_\nu|\|I_{F_\nu}^*g_*\|^2=o_M(1).
\]
This follows from the same averaged small site measure and height band for \(|g_i|\) as above, with no Gram gap hypothesis. Take \(\lambda_T=\max(N^{-1/2},(\sigma_T^2)^{1/4})\), and in (2) use
\[
 \eta_F=G_F^\dagger\mathbf1_{[\lambda_T,1]}(G_F)I_F^*g_* .
\]
The new correction is an orthogonal projection onto the span of \(Q_*I_F\) on that spectral range. Then \(\sup\|\eta_F\|\ll_M \lambda_T^{-1}=o_M(N)\) and \(T^{-1}\sum_\nu |B_\nu|\|\eta_F\|^2\le \sigma_T^2/\lambda_T^2=o_M(1)\). The same proof of (5) applies. In the proof of the marked estimate, its cost is now \(O_M(\lambda_T^{-1})=o_M(N)\) instead of \(O_M(1)\).

On each \(F\) the exact signed residual is
\[
 I_F^*g_F^{\,\rm ext}=\mathbf1_{[0,\lambda_T)}(G_F)I_F^*g_* .        \tag{6}
\]
Thus (5) is an exterior readout plus just a signed low-Gram form on each selected set. This reduction does not require a uniformly conditioned Gram matrix.

At a fixed packet cutoff \(\epsilon<1\), a unit vector \(z\) in the low-Gram space of \(G_F\) satisfies \(\|\mathbf1_{E^c}I_F z\|\ll_\epsilon(\lambda_T+|F|/n)^{1/2}\). Indeed its \(Q_*\) energy is at most \(\lambda_T\), the anchor and constant corrections each cost \(O(|F|/n)\), and the ordinary packet comparison lower bounds the full unanchored phase energy there. Hence for any \(w\) on \(F\),
\[
 \|\mathbf1_{[0,\lambda_T)}(G_F)w\|
 \le \|(I_Fw)_E\|+O_\epsilon\big((\lambda_T+|F|/n)^{1/2}\|w\|\big).
\]
This follows by duality against low-Gram unit vectors. In (6) the two physical profiles are \(I_F^*g_*\) and the weighted block occupation on \(F\). This gives an explicit way to combine the prior weighted packet bounds with the original signed price. A subcritical upper bound on the signed sum in (6), and control of the remaining exterior comparison, are still needed. [Weighted packet control](round-296-warm-bank-weighted-packet-autocorrelation.md)

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=97\) cold orbit with an auxiliary true negative Fourier probe. It solves the anchored Gram system for sites \(\{13,35\}\) on \([3,10)\) and \(\{7,35\}\) on \([6,13)\), with overlapping triangular weights. It verifies zero at the mark and both selected sites, each of the four terms in (3), the block summation by parts and the full signed identity. A cutoff between the two Gram eigenvalues on each set verifies that the site residual in (6) is exactly the lower eigenspace component. The signed corrections from the two moving sets are approximately \(-0.00341177902\) and \(-0.000301537993\). The finite adjusted occupation is about \(-0.129809198\) before adding these corrections and the separately verified anchoring correction \(0.0170174393\). [Replay script](round-296-warm-bank-anchored-block-gram-removal-check.py)
