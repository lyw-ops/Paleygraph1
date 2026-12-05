# Signed donors for the exterior readout of a shallow receiver block

Keep the original cold and warm zero starts, \(N=T^{1/4}\), \(G=\log(2+T)\), \(a=a_0\), \(b=4T\), and the large-first-norm shallow receiver subset \(D\) obtained from the original depths and full prices. Thus \(|D|\asymp\sqrt n\), \(g_i\ge c\theta\) there, and \(L_K|D|/\sqrt n\le1/4\) with \(L_K=\sqrt n\max|K_{ij}|\). Let \(E=D^c\). This \(E\) is relative to the selected block \(D\). No claim about the location of the donors relative to \(S^c\) is needed. The qualifying-prime limsup is at sufficiently large fixed \(M\) before \(M\to\infty\). The derivation awaits independent review. [Shallow block and original warm payments](round-296-diffuse-priced-receiver-negative-strip.md)

## Subtract the same exterior readout at the two original endpoints

Use \(w=\mathbf1_D/\sqrt{|D|}\), \(p=(I+K_{DD})^{-1}w\) on \(D\), and use zero extensions in expressions with the full \(K\). Put \(R=-Kp\) and \(U=A_b-A_a\), where \(A_t\) is the cold negative factor. By the maximum row sum bound, \(2w_i/3\le p_i\le4w_i/3\) on \(D\). In particular \(\|R\|_2=O(1)\) and \(\|R\|_\infty\ll \sqrt{|D|}/\sqrt n\).

Write \(J_0\) for the constant projector and \(Q_+^0=(I-J_0+K)/2\). The actual cold step gives
\[
 (I+K_{DD})A_t|_D=-K_{D,E}A_t|_E+
                   (J_0 A_t+2Q_+^0\delta_t)|_D
 \qquad (t=a,b),
\]
where \(\delta_t=x_{t+1}-x_t\). This follows from \(K A_t=-A_t+J_0 A_t+2Q_+^0\delta_t\), without imposing the terminal sign at \(a\). On \(D\), \(A_b=r=-x_b\), and \(C_a=[x_a]_+\) costs at most \(\|\delta_a\|_2\) since the first actual cold visit at \(a+1\) is nonpositive. Subtracting gives the exact original hinge identity
\[
 \boxed{\quad
 \sum_{i\in E}R_iU_i
 =\langle w,g\rangle+\theta\sqrt{|D|}+\langle w,\Omega\rangle
      +\langle w,C_a\rangle-\langle p,J_0U+2Q_+^0(\delta_b-\delta_a)\rangle .
 \quad}                                                              \tag{1}
\]
The last two terms are \(O(N^{-1/2})\). The velocity norms are \(O(N^{-1/2})\) and \(O(N^{-1})\) at \(a,b\), respectively. For the constant term use \(\|U\|_2=O(N)\) and \(|\langle p,\mathbf1/\sqrt n\rangle|\ll N^{-3}\). The warm occupation \(\Omega=\sum_{a<s<b}C_s^y\) appears once. If the localized gated debit is used, its original counting error is \(O(1+N/G+N/\sqrt L)\), as in the shallow block estimate. In particular (1) forces signed exterior work \(\gg N\) independently of calibration of \(Y\).

## Put the work on one sign and on an actual depth band

In (1), keep favorable terms \(R_iU_i>0\). The mark costs \(O(N^{-2})\) by flatness and \(\|U\|=O(N)\). Donors with \(|U_i|\le\kappa_0/T\) have counting norm \(O(\kappa_0^{2/5}N)\). This is the light-depth bound for the original endpoint difference, obtained by comparing to a jointly shifted cold pair with bounded first norm and using the Lipschitz map \(u\mapsto\min(|u|,\kappa_0/T)\). Donors with \(\max(A_a,A_b)>B_0/\sqrt T\) cost \(O(N/B_0)\) in work: their number is \(O(\sqrt n/B_0^2)\), and flatness and Cauchy–Schwarz apply to the actual restriction of \(U\).

One may also remove any adaptively chosen \(Z\) of at most \(c_1\sqrt n\) sites at cost \(O(\sqrt{c_1}N)\). Finally, \(|R_i|<c_2N/\sqrt n\) can be deleted at a small fixed fraction of \(N\). For this use the joint reference \(U_*\) with \(\|U-U_*\|=O(\sqrt\omega N)\) and \(\|U_*\|_1=O_\omega(\sqrt n)\) at a sufficiently small fixed \(\omega\). On the indicated set the work with \(U_*\) costs \(O_\omega(c_2 N)\), and the replacement costs \(O(\sqrt\omega N)\). These references bound costs and the work itself still uses \(U\). Choosing the small and large constants in the stated order preserves a fixed positive margin. [True joint reference and clipping](round-296-original-masked-sender-middle-band.md#pay-the-small-depths-of-the-actual-endpoint-difference)

## The same donors work throughout chosen subintervals of both windows

Set \(\epsilon_G=G^{-1/8}\) and \(\ell=\lfloor N^{3/2}/\sqrt G\rfloor\). Prescribe an arbitrary subinterval of length \(\ell\) in each of the two original lag windows, before selecting donors. Both fit for large \(T\). On each early subinterval the coordinatewise maximum, over either floor, of the distance from the cold value \(x_a\) has counting norm \(O(N/\sqrt G)\). At its anchor use the same-map displacement \(O(\sqrt q)\) and the true same-start floor gap \(O(1)\). Along the subinterval sum the early speed \(O(N^{-1/2})\) over its \(\ell\) clocks. The analogous maximum of the distance from \(x_b\) over the whole late lag range on both floors is \(O(1+N/G)\) using the late speed. Therefore sites on which any of these deviations exceeds \(\epsilon_G|U_i|\) cost \(O(NG^{-3/8})\) in work by Cauchy–Schwarz. [Genuine lag and speed estimates](../../research/gpt-independent-audit-276.md)

At the two cold endpoints the exact mixed contact identity gives
\[
\begin{split}
0\le \langle A_b,C_a\rangle+\langle C_b,A_a\rangle
 &=\langle\delta_b,x_a\rangle+\langle x_b,\delta_a\rangle
       +2\langle\delta_b,\delta_a\rangle+2\mu_b\mu_a
   =O(N^{1/2}).
\end{split}
\]
Here \(\mu_t=\langle\mathbf1/\sqrt n,A_t\rangle\) is \(O(1)\) at \(b\) and \(O(N^{1/4})\) at \(a\) by the instantaneous energy identity. On unmarked sites with \(U>0\), \(C_b=0\) and \(A_b\ge |U|\). For \(U<0\) the roles reverse. Thus sites with \(C_a+C_b>\epsilon_G|U|\) cost \(O(N^{1/4}G^{1/16})=o(N)\) in work. This is the endpoint contact at the two actual clocks, with its mark and constant mode retained before making the restriction. [Exact mixed contact](round-296-persistent-donor-endpoint-contact.md#exact-contact-at-the-actual-paired-clocks)

Split the surviving favorable sites by sign of \(U\). One sign \(\sigma\) has a set \(F_\sigma\subset E\) with
\[
 \sum_{i\in F_\sigma}R_i U_i\gg N,\qquad
 |F_\sigma|\gg\sqrt n,\qquad
 \kappa_0/T\le |U_i|\le B_0/\sqrt T,\quad
 \max(A_a(i),A_b(i))\le B_0/\sqrt T,\quad \sigma R_i\ge c_2 N/\sqrt n .
\]
The count follows from the upper work per site. On every one of the prescribed lags on either floor \(r\), the genuine activation difference \(A^r_{b-k}-A^r_{a-k}\) equals \(U+O(\epsilon_G|U|)\) there. The signed real difference \(x^r_{a-k}-x^r_{b-k}\) has the same approximation. Use \(x_a-x_b=U+C_a-C_b\), the real path envelopes, and the pointwise discrepancy \(O((nT)^{-1/2})=o(\epsilon_G|U|)\) between cold and warm factor maps off the mark. Both tested real states are at most \(O(\epsilon_G|U|)\), and the active endpoint is at most \(-(1-O(\epsilon_G))|U|\). Their genuine same-floor secant therefore belongs to \([-1,-1+O(\epsilon_G)]\). In particular the signed contribution with \(R\) stays \(\gg N\) for the readout of the activation difference at each of these lags separately, or for any probability average over them.

The optional removal of an inversion-invariant packet of at most \(c_3\sqrt T\) Fourier frequencies from any of the tested activation differences changes each coordinate by at most \(O(\sqrt{c_3}/T)\). Indeed its full counting norm is \(O(N)\), and each unitary Fourier column has entries of magnitude \(n^{-1/2}\). For \(c_3\) sufficiently small relative to \(\kappa_0\), the same donor band still gives work \(\gg N\) for the projected differences. This packet statement concerns the exterior test attached to \(D\).

This reduces the large-first-norm obstruction to a signed work test on one true exterior depth band with simultaneous persistence throughout the two selected subintervals. A uniform upper bound on this work below the margin would exclude this branch without the masked sender calibration. Such a bound has not been established. The other first-norm ranges and the original full R287 (7), including its two full windows and exceptional terms, remain open. [Original first gate](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Finite replay

The 1024-bit Arb checker uses the genuine \(p=389\) and \(p=2069\) shallow-block fixtures. It checks (1) with the actual prefix and warm occupation, the endpoint contact, and the favorable work and scalar secants through two illustrative physical lags on both floors. With illustrative depth and secant cuts, there are 34 and 148 positive-increment donors respectively. Their unshifted favorable work is about \(0.17016\) and \(0.14664\), and the least corresponding work across the four floor-lag tests is about \(0.18662\) and \(0.13805\). These finite data exercise the readout and sign identities. [Replay](round-296-diffuse-shallow-exterior-signed-donors-check.py)
