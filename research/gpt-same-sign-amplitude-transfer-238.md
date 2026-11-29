# R238 same-sign transfer in the genuine middle band

At each actual positive-floor width, the lowest retained amplitudes of sign \(s\) reproduce the upper amplitudes of sign \(s\) after applying \(sK\) and restricting to the upper band. The transfer holds in counting \(\ell^2\) and gives negligible opposite-sign mixing on that band. The lower donor energy is at least the upper energy up to the cutoff error. The opposite-sign pairing of the complete middle band also admits a linear cutoff error. These conclusions constrain the surviving signed quantity without giving its prime-uniform smallness. [R238 mission](../coordination/missions/round-238/same-sign-amplitude-transfer.md)

## Actual factors and cuts

Use the genuine R237 family through eligible primes on \(I=[t_*-1/8,t_*]\), where \(t_*=(\log(4T+1))/2\), \(T=\lceil n^{1/3}\rceil\), \(n=(p-1)/2\), and \(0<\tau=o(T^{-1/2})\) is fixed across each field's interval. Put \(\delta=\tanh t\), \(r=e^{-2t}=(1-\delta)/(1+\delta)\), \(w=\delta Ku\), and \(u=\Phi_\tau(w)\). All norms are counting norms. The endpoint energy is \(E_*=\|w(t_*,0)\|_2^2\). On a critical-or-larger sequence \(E_*\gtrsim\sqrt T\), the actual energy \(E=\|w(t,\tau)\|_2^2\) satisfies \(E\asymp E_*\) uniformly on \(I\) and \(E=O(T)\). Retain the R237 middle band \(M_\epsilon(t)\), with \(|w|\) between \(\epsilon E/\sqrt n\) and \(\eta=C_1((1+E)/\sqrt p)^{1/4}\). Use its three pieces \(\mathcal H,\mathcal C,\mathcal D\), whose two interior cutoffs are
\[
 A_H=\sqrt{1+E}\,p^{-1/4+\theta},\qquad
 A_C=\sqrt{1+E}\,p^{-1/4-2\theta+\nu},\qquad
 0<\nu<\theta<1/24.
\]
The small constant \(\epsilon\) is fixed before the prime limit and may then decrease to zero. Let \(Q_B\) project onto a coordinate set \(B\). For \(s\in\{+1,-1\}\), set
\[
 z^s=u\mathbf1_{M_\epsilon\cap\{sw>0\}},\quad
 f_s=Q_{\mathcal H}z^s,\quad c_s=Q_{\mathcal C}z^s,\quad
 d_s=Q_{\mathcal D}z^s,\quad z_L^s=c_s+d_s .
\]
In particular these pieces are weighted by the actual positive activations. Zero bulk entries lie outside \(M_\epsilon\). [R237 cuts](gpt-middle-band-bilinear-237.md#genuine-amplitude-cuts-and-their-mixed-pairing)

Write \(j=\mathbf1/\sqrt n\), \(H=I-jj^{\mathsf T}=K^2\), \(P_s=(H+sK)/2\), \(g=\langle j,u\rangle/2\), and \(A_s=(u+sw)/2\). The root is indexed by \(0\). The centered equation gives \(\langle j,A_s\rangle=g\) and
\[
 P_{-s}A_s=rP_{-s}A_{-s},\qquad
 sKA_s=A_s-gj-2P_{-s}A_s.                                      \tag{1}
\]
Indeed \(P_{-s}w=-s\delta P_{-s}u\). The factors are positive and \(A_+A_-=\omega\) coordinatewise, with \(\omega_0=1\) and \(\omega_i=\tau/n\) otherwise. The smaller factor off root is at most \(\sqrt{\tau/n}\). In particular \(\|Q_{\mathcal H}A_s-f_s\|_2\le\sqrt\tau\), with this estimate holding on all of \(\mathcal H\). The R236 bounds give \(g,u_0=O(1)\), \(\|u\|_1=2g\sqrt n\), and \(\|u\|_2^2=E+O(1)\). For \(b_s=A_s-z^s\), the retained coordinates cost at most \(\tau\) in squared norm. The omitted low bulk, upper bulk, and root cost \(O(\epsilon E+\tau)\), \(O(\sqrt{1+E})\), and \(O(1)\), respectively, by the R236 trim. Consequently
\[
 \|b_s\|_1=O(\sqrt n),\qquad
 \|b_s\|_2^2\lesssim\epsilon E+\sqrt{1+E}+1 .                     \tag{2}
\]
Also \(z^s\le2A_s\) coordinatewise and \(z^s_0=0\). [R236 energy and trim](gpt-smoothed-high-sign-drift-236.md#the-remaining-middle-band-jacobi-quadratic)

In particular, pairing (1) with \(f_s\) gives
\[
 s\langle f_s,KA_s\rangle=\|f_s\|_2^2+O(1+\sqrt{\tau E}+rE),
 \qquad \langle f_s,KA_{-s}\rangle=O(1+\sqrt{\tau E}+rE).
\]
The means are bounded by the one-norm of \(u\) divided by \(\sqrt n\), and the smaller bulk factor contributes at most \(\sqrt\tau\|f_s\|_2\).

## Restricted transfer and donor energy

The cardinalities obey the same bounds as the effective supports in R237. Since the cuts use \(|w|\),
\[
 |\mathcal H|\le E/A_H^2\lesssim p^{1/2-2\theta},\qquad
 |\mathcal C|\le E/A_C^2\lesssim p^{1/2+4\theta-2\nu}.
\]
For any supported row its effective support is at most the size of its support. The entry bound and the R237 two-sided fourth-moment bound therefore give counting operator norms
\[
 \|Q_{\mathcal H}KQ_{\mathcal H}\|_{2\to2}\lesssim p^{-2\theta},\qquad
 \|Q_{\mathcal H}KQ_{\mathcal C}\|_{2\to2}\lesssim p^{-\nu/2}.    \tag{3}
\]
For the second estimate, orient the moment bound so it squares the smaller upper support. The two relative factors are bounded by \(O(p^{-1/8+\theta-\nu/2})\) and \(O(p^{-\nu/2})\). These bounds apply to arbitrary real test rows on the given masks, including either sign restriction. [R237 weighted estimate](gpt-middle-band-bilinear-237.md#two-sided-bound-in-counting-norms)

Restrict (1) to \(\mathcal H\). Its right side differs from \(f_s\) by at most \(O(\sqrt\tau+1+r\sqrt E)\) in counting norm. On the left use \(A_s=f_s+c_s+d_s+b_s\), (2), (3), and \(\|K\|_{2\to2}\le1\). Uniformly over the original width interval this gives
\[
 \boxed{\quad \|Q_{\mathcal H}K d_s-sf_s\|_2\lesssim a\sqrt E,
 \qquad a=\sqrt\epsilon+(1+E)^{-1/4}+p^{-\nu/2}.\quad}           \tag{4}
\]
In this estimate \(r\asymp T^{-1}\) and \(\tau\le1\) are absorbed in the displayed error. In particular
\[
 s\langle f_s,Kd_s\rangle=\|f_s\|_2^2+O(aE),\qquad
 \langle f_s,Kd_{-s}\rangle=O(aE).                               \tag{5}
\]
The opposite-sign bound in (5) also holds as a norm bound on that part of the upper output, by restricting (4) to its coordinates. The errors are \(o(E)\) for pairings and \(o(\sqrt E)\) for (4) in the stated ordered limit. At fixed \(\epsilon\), the displayed \(\sqrt\epsilon\) tolerance is retained.

The same estimate gives the donor inequality and quantifies energy outside the upper output:
\[
 \|d_s\|_2^2\ge \|f_s\|_2^2-O(aE),\qquad
 \|(I-Q_{\mathcal H})K d_s\|_2^2
       \le \|d_s\|_2^2-\|f_s\|_2^2+O(aE).                       \tag{6}
\]
Indeed the squared norm of the upper output is \(\|f_s\|_2^2+O(aE)\). For near equality there is a two-way statement. Symmetry, (5), and \(\|Kv\|_2^2=\|v\|_2^2-|\langle j,v\rangle|^2\) give
\[
 \|K d_s-sf_s\|_2^2=\|d_s\|_2^2-\|f_s\|_2^2+O(aE),\qquad
 \|K f_s-sd_s\|_2^2=\|d_s\|_2^2-\|f_s\|_2^2+O(aE).             \tag{7}
\]
The means of both rows are bounded by \(\|u\|_1/\sqrt n=O(1)\). Thus when the donor excess is \(o(E)\) and the cutoff tolerance tends to zero in the stated order, these are mutual approximations to accuracy \(o(\sqrt E)\). In particular the transfer is nontrivial when \(\|f_s\|_2^2\gtrsim E\). In that near-equality case \(f_s+d_s\) and \(f_s-d_s\) are approximate eigenrows with eigenvalues \(s\) and \(-s\), respectively, at the same counting-norm accuracy.

The R237 mixed obstruction can now be placed on one physical sign at any width with \(\|f_s\|_2^2\gtrsim E\). For a sufficiently small fixed \(\epsilon\) relative to that lower fraction, (5) forces a mixed pairing of size \(\gtrsim E\) with \(d_s\). Write \(R(v)=\|v\|_1^2/\|v\|_2^2\) for nonzero rows. Since \(R(d_s)\lesssim n/(\epsilon E)\), the first relative factor in R237 (1) is \(o(1)\). Hence
\[
 R(f_s)^2R(d_s)\gtrsim p^{3/2},\qquad R(d_s)\gtrsim p^{1/2+4\theta}.
\]
The fourth-moment test of R237 (7) then gives the signed distinct-center lower bound \(\gtrsim n/R(d_s)\) for the normalized upper row \(f_s/\|f_s\|_2\). The repeated-center and short-relation deletion arguments there apply with the same bounds on the effective supports. Thus this lower bound also survives deleting relations with coefficient cutoff \(D_0=o(p^{1/24+\theta/2})\). The pointwise upper energy lower bound suffices for this conclusion. [R237 distinct-center test](gpt-middle-band-bilinear-237.md#what-a-nonvanishing-signed-integral-requires)

## Lower self-pairing and the signed drift

For the entire sign-restricted middle row the exact projection identity gives
\[
 s\langle z^s,Kz^s\rangle
 =\|z^s\|_2^2-|\langle j,z^s\rangle|^2-2\|P_{-s}z^s\|_2^2
 =\|z^s\|_2^2+O(\epsilon E+\sqrt{1+E}+1+r^2E).                \tag{8}
\]
Here \(P_{-s}z^s=P_{-s}A_s-P_{-s}b_s\), so (1) and (2) control the squared error. The opposite-sign pairing of the whole middle row admits the same linear cutoff dependence. In fact \(\langle A_+,K A_-\rangle=r(\|P_+A_+\|_2^2-\|P_-A_-\|_2^2)=O(rE)\). Also \(|\langle b_s,A_{-s}\rangle|\le 1+3\tau\) since \(A_+A_-=\omega\) and \(0\le z^s\le 2A_s\) on its bulk support. Equation (1) gives \(\langle b_s,K A_{-s}\rangle=O(1+rE)\), using the mean bound in (2). Expanding both \(z^s=A_s-b_s\) now gives
\[
 \langle z^+,Kz^-\rangle=O(\epsilon E+\sqrt{1+E}+1+rE),           \tag{9}
\]
because the last error \(|\langle b_+,Kb_-\rangle|\) is bounded by the product of their counting norms. The cutoff error in (9) is linear in \(\epsilon\).

Subtract the upper terms from (8) and (9). By (3) and (5), the only leading removed term in the same-sign pairing is \(2s\|f_s\|_2^2\), and all removed terms in the opposite-sign pairing are small. The resulting identities for the lower row are
\[
 s\langle z_L^s,K z_L^s\rangle=B_s+O(aE),\qquad
 \langle z_L^+,K z_L^-\rangle=O(aE),
 \qquad B_s=\|z_L^s\|_2^2-\|f_s\|_2^2 .                         \tag{10}
\]
Each \(B_s\ge-O(aE)\) by (6). More precisely, the row \(v_s=z_L^s-sKf_s=z^s-(I+sK)f_s\) has squared norm \(B_s+O(aE)\), by the argument for (7) with \(z_L^s\) in place of \(d_s\). Its forbidden projection is exactly \(P_{-s}z^s\), so \(\|Kv_s-sv_s\|_2\lesssim\sqrt{\epsilon E}+E^{1/4}+1+r\sqrt E\) by (8) and its bounded mean. This realizes the donor excess as an energy in the corresponding approximate sector.

Finally use \(\Gamma(t)=\operatorname{sech}^2(t)/4\) and the exact R236 drift derivative. The R236 trimming error and (8)–(9) give the signed identity
\[
 \Delta_{1/8}\Psi_\tau(t_*)
  =\int_I\Gamma(t)\big[B_+(t)-B_-(t)
            +2(\|f_+(t)\|_2^2-\|f_-(t)\|_2^2)\big]\,dt
       + O\!\left((\epsilon+E_*^{-1/2})\,\frac{E_*}{T}\right).     \tag{11}
\]
Using the exact identity of the bracket with \(\|z^+\|_2^2-\|z^-\|_2^2\) and applying (8)–(9) directly preserves the linear error. R233 transfers cancellation at this scale to the ordinary root drift with an \(o(E_*/T)\) error. The remaining signed estimate is smallness of the weighted difference in (11), or an equivalent quadratic bound respecting the actual lower weights. The individual donor excesses and their balance remain open. The averaged damping test, the separate R236 full paired ridge residual, and the original first credited tail also stay open. All displayed estimates are analytic. [R236 drift scale](gpt-smoothed-high-sign-drift-236.md#the-remaining-middle-band-jacobi-quadratic) · [R233 floor transfer](gpt-positive-floor-root-drift-233.md#absolute-and-relative-transport-near-the-prescribed-width) · [R236 ridge residual](gpt-paired-ridge-signed-term-236.md#integrated-boundary-and-ridge-comparison)
