# A uniform first-norm restriction using the full receiver price

Use the genuine R296 decision family and retain the original cold and warm zero starts, price rows, lag windows and receiver. Write \(N=T^{1/4}\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(U=A_b-A_{a_0}\), and \(H=\|g\|\ge\varepsilon N\), with \(v=g/H\). Use the corrected sender \(D=a_{\rm keep}U\) and \(Y=-KD\). The estimate below in fact applies to any real diagonal mask \(D=mU\) with \(|m_i|\le1\), using the same physical receiver and price. In particular the constants are uniform in the original selector parameter \(M\). This draft awaits independent review. [R296 receiver question](../missions/round-296/physical-sender-squared-receiver-mass.md) · [Corrected sender](round-295-sender-uniform-endpoint-occupation.md)

Fix \(0<\delta<1\) and put \(h_i=\pi_i+(1-\delta)Hv_i\), \(w_i=Hv_i^2/h_i\) on \(S=\operatorname{supp}v\), zero off \(S\). For any subset \(B\subseteq S\) put \(w_B=\mathbf1_Bw\), \(X_B=\|w_B\|\), and \(F_B=T^{-1/8}X_B+T^{-1/2}\|w_B\|_1\). Then the amount of squared receiver weight exceeding its original row threshold is bounded by
\[
 \boxed{\displaystyle
 \sum_{i\in B:Y_i>h_i}v_i^2\le C_\varepsilon X_B^{1/5}F_B^{4/5}.\ }          \tag{1}
\]
All constants may depend on the fixed energy comparability constants. The estimate holds at each sufficiently large genuine prime on the physical class, including those with a nonempty residual bank. The subset may be chosen from the actual orbit and sender. It only affects the tested sum. The fixed weight accounts for the full price through \(h_i\) on every tested row. [Weight for the original squared mass](round-296-sender-signed-energy-receiver-certificate.md)

## Replace the two state samples with one jointly selected physical lag

Let \(1\le L\le a_0/8\) be an integer, put \(\ell=b-a_0\), and write \(u_s=x_{s+\ell}-x_s\) for \(a_0-L\le s\le a_0\). On this range the early state is \(O(N)\) by zero-start growth. The late state is \(O(N)\) by the terminal norm and the actual late speed \(\|x_{t+1}-x_t\|\ll 1/N\) there. Write \(j_*=\mathbf1/\sqrt n\) and \(\mu_t=\langle j_*,\phi^0(x_t)\rangle/2\). The single-step energy identity gives \(\mu_t=O(1)\) throughout the late range.

The same-floor lag midpoint loss satisfies
\[
 2(\mu_{s+\ell}-\mu_s)^2\le\|u_s\|^2-\|u_{s+1}\|^2 .                    \tag{2}
\]
Indeed the activation is 1-Lipschitz and \(K\) annihilates the constant component of the activation difference. By the true same-floor lag drift, \(\|u_{a_0-L}-u_{a_0}\|=O(\sqrt L)\), so the total right side on \([a_0-L,a_0)\) is \(O(N\sqrt L)\). Thus some true start \(s_L\) in that interval has
\[
 \mu_{s_L+\ell}+\mu_{s_L}=O(1+N^{1/2}L^{-1/4})=O(N^{1/2}L^{-1/4}).
\]
This also bounds the first norm of the corresponding **negative-factor difference** \(U_L=A_{s_L+\ell}-A_{s_L}\): for each state \(\|A_t\|_1=\sqrt n\mu_t\). The activation factor is 1-Lipschitz, so the same lag drift gives
\[
 \|mU-mU_L\|\ll\sqrt L,\qquad \|mU_L\|\ll N,\qquad
 \|mU_L\|_1\ll \sqrt n\,N^{1/2}L^{-1/4}.                                \tag{3}
\]
The two endpoints in \(U_L\) have the same time shift. This is an auxiliary estimate of the chosen sender at the original endpoints. The comparison leaves in place both original lag windows, the mask and its price. [Actual lag-mean reference](round-295-joint-cold-receiver-lower-displacement-cut.md)

## Apply the complete Paley fourth moment to the price-weighted probe

For any \(f=w\mathbf1_{B'}\) with \(B'\subseteq B\), self-adjointness and contraction give \(|\langle f,K(mU-mU_L)\rangle|\ll\sqrt L X_B\). Interpolation in (3) gives \(\|mU_L\|_{4/3}\le\|mU_L\|_1^{1/2}\|mU_L\|^{1/2}\ll n^{1/4}N^{3/4}L^{-1/8}\). Use the genuine complete four-shift inequality
\[
 \|Kf\|_4\ll n^{-1/4}(\|f\|+p^{-1/8}\|f\|_1).
\]
The inequality holds for arbitrary counting-norm probes and therefore for every indicated adaptive subset. Hölder, \(p\asymp T^3\), and \(H\ge\varepsilon N\) now give
\[
 \frac{|\langle f,Y\rangle|}{H}\ll_\varepsilon
       \frac{\sqrt L}{N}X_B+\left(\frac{\sqrt L}{N}\right)^{-1/4}F_B.        \tag{4}
\]
This estimates the actual sender output without knowing its sign at any receiver. [Reviewed four-shift estimate](../../research/gpt-independent-audit-275.md)

Choose \(B'=\{i\in B:Y_i>h_i\}\) in (4). Its positive pairing is at least \(H\sum_{B'}v_i^2\), by the definition of \(w\). If \(X_B=0\) that sum is zero. Otherwise, when \(F_B/X_B\) is smaller than an absolute fixed constant, choose \(L\asymp N^2(F_B/X_B)^{8/5}\) with \(L\le a_0/8\). Rounding is harmless uniformly, since \(F_B/X_B\ge T^{-1/8}\) puts the selected length at least a constant times \(T^{3/10}\). The two terms in (4) are then of order \(X_B^{1/5}F_B^{4/5}\). When \(F_B/X_B\) is bounded below by that constant, direct contraction gives \(|\langle f,Y\rangle|/H\ll_\varepsilon X_B\ll X_B^{1/5}F_B^{4/5}\). This proves (1).

## An exclusion criterion for a price-weighted part of the receiver

Write \(\beta_B=\sum_{i\in B}v_i^2\). Since \(X_B\le\sqrt{\beta_B}/(1-\delta)\), (1) gives a lower bound for missed mass in \(B\) of
\[
 \beta_B-C_{\varepsilon,\delta}\beta_B^{1/10}
       \big(T^{-1/8}\sqrt{\beta_B}+T^{-1/2}\|w_B\|_1\big)^{4/5}.         \tag{5}
\]
In particular a class where \(\beta_B\) is bounded below and \(\|w_B\|_1=o(\sqrt T)\) cannot have a cofinal qualifying sequence at sufficiently large \(M\), by the accepted R295 upper bound for the entire missed mass. The same argument gives the quantitative necessary inequality
\[
 T^{-1/2}\|w_B\|_1+T^{-1/8}\sqrt{\beta_B}
        \ge c_{\varepsilon,\delta}\beta_B^{9/8}
\]
whenever the missed mass is at most \(\beta_B/2\). Here \(w_i=v_i/(1-\delta+\pi_i/g_i)\), so the restriction is on the first norm after weighting by the full price. It can be stricter on a tested subset than a bound using just \(\|v_B\|_1\).

For example, take the actual full-price superlevel set \(B=\{i\in S:h_i\ge\Lambda/N\}\) for fixed \(\Lambda\ge1\). Since \(H\ll N\), we have \(\|w_B\|_1/\sqrt T\ll\beta_B/\Lambda\). Combining (5) with the accepted R295 upper bound on the entire missed mass gives
\[
 \limsup_{p\ {\rm qualifying}}\sum_{i:h_i\ge\Lambda/N}v_i^2
 \ll_{\eta,\varepsilon,\delta}\Lambda^{-8}+M^{-1} .
\]
Indeed when the limsup of \(\beta_B\) exceeds twice the missed-mass upper bound, divide the limiting inequality by \(\beta_B^{9/10}\). This is a tail bound for the exact threshold including the warm, prefix and deep price terms. The tests apply at fixed \(\delta\) and \(M\) before taking the prime limit and then \(M\to\infty\). The signed comparison on the complementary class remains open. [R295 upper bound for the full missed mass](../../research/gpt-independent-audit-295.md)

## Finite replay

On the genuine \(p=97\) and \(p=181\) archived controls, the 1024-bit Arb replay uses the original masks and full prices and uses illustrative reference lengths one and two. It verifies the exact midpoint drop, the selected mean-gap bound, and the signed pairing decomposition and Hölder bound for every nonempty receiver subset at both lengths. The two receivers at \(p=97\) exceed the threshold at \(\delta=1/4\), with combined squared mass one to interval precision. At \(p=181\) the exceeding mass is zero. The normalized triangle and Hölder bounds for the full receiver are about \(7.25354\) and \(1.92752\), respectively, at each of these illustrative lengths. The finite replay checks the inequalities used in (4). The power rates and uniform constants in (1) use the analytic argument. [Replay script](round-296-price-weighted-receiver-first-norm-check.py)
