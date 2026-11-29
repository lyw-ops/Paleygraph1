# R223 low-amplitude donors at actual earlier minimizing rows

The low-early-amplitude donor sum from R222 has a receiver-level restriction. On the stated masks, the signed opposite-ratio contribution of the actual positive bulk row tends to half of the later root at most receivers. Its same-ratio contribution tends to minus half. The estimates are uniform over earlier offsets and choices of the minimizing row. The masks also require a collapse of the earlier defect relative to its quadratic offset scale.

## Setting

Take primes \(p\equiv1\pmod4\), \(n=(p-1)/2\) and \(T=\lceil n^{1/3}\rceil\). Fix either sign \(\sigma\) and fixed \(0<d<D\), and use the actual uncapped endpoint \(r_\sigma\). Write the actual contacts and earlier minimizers as in R222,

\[
 a_t=r_\sigma-t/\sqrt T,\qquad u_t=x_t e_0+f_t,\qquad
 v_t=(1+\tau_t)e_0+q_t-m_tu_t,
 \qquad E_t=\|f_t\|_2^2,\quad M_t=\|u_t\|_2^2 .
\]

Here \(q_t\ge0\), \(b_t=m_tf_t\), \(\tau_t=m_tx_t\), and \(g_t=x_t-a_t=m_tE_t\le t/\sqrt T\). All norms count coordinates. At \(t=0\) use any exact opposite endpoint \(v_0=e_0+q_0\) and set \(m_0=\tau_0=0\). Put \(\Phi_t=\widehat u_t\) for the unitary transform from the row group to \(Q=\mathbb F_p^{\times 2}\). Throughout, use the signed ratios \(D_\pm=\{\xi\in Q:\chi(1-\xi)=\pm1\}\). The Gram convention below is the one checked in the independent mixed audit. [R222 mixed report](gpt-mixed-contact-222.md) · [Independent mixed audit](gpt-independent-mixed-audit-222.md) · [Independent rooted audit](gpt-independent-rooted-audit-222.md)

Follow a subsequence satisfying the R222 bound \(F(D)\le M\) and its mask hypotheses. Allow \(0<s\le d\), \(0<\beta\le1\) and \(\Lambda\ge1\) to depend on \(p\). Let

\[
 S=\{\xi\in D_\sigma:|\Phi_s(\xi)|\ge\beta\},\qquad L=D_\sigma\setminus S,
\]

and let \(B\subset S\) be inversion invariant with \(|\sqrt n m_d\Phi_d|>\Lambda\) on \(B\). Put \(E_B=\sum_B|\Phi_d|^2>0\), \(L_B^{(1)}=\sum_B|\Phi_d|\), \(S_B=\sum_B\Phi_d\) and \(\zeta=\max_B|\Phi_d|\). Use the R222 small parameter

\[
 \delta=\zeta\beta^{-2}\sqrt{M_d/E_B}=o(1).                \tag{1}
\]

The deductions below use the specific early cutoff \(L\) and the actual values \(\widehat q_t\). They hold whether the one-sign condition on \(\Phi_d|_B\) is imposed at the outset or only for the final signed interpretation.

## The two low-amplitude ratio sums

For \(\epsilon\in\{+1,-1\}\), define the actual bulk sum at a receiver by

\[
 H_t^\epsilon(\xi)=
  \sum_{\substack{\eta\in L\\ \xi/\eta\in D_{\epsilon\sigma}}}
        \Phi_d(\eta)\widehat q_t(\xi/\eta),\qquad \xi\in B .
\]

Uniformly for \(t\in[0,s]\) and every minimizing row, both in normalized counting root-mean-square on \(B\) and in root-mean-square for the probability weights \(|\Phi_d|/L_B^{(1)}\),

\[
 \left\|H_t^- -\frac{x_d}{2}\right\|_{\rm RMS}
 +\left\|H_t^+ +\frac{x_d}{2}\right\|_{\rm RMS}
 \ll_{D,M} \delta+T^{-1/2}.                                  \tag{2}
\]

In particular, at every earlier offset the exception to either half-value by any fixed \(\kappa>0\) has counting proportion and \(|\Phi_d|\)-weight proportion at most \(O_{D,M}(\kappa^{-2}(\delta+T^{-1/2})^2)\). The bound is uniform in the row and offset. The exceptional set for the opposite-ratio sum may depend on the row and offset.

### The donor mark and the pinned contribution

The uniform endpoint coordinate cap gives \(\|u_s\|_\infty\le r_\sigma=O(1)\) and hence \(M_s=O(\sqrt n)\). To obtain the cap, average the two opposite translations of the even feasible row to keep it even and move the desired coordinate to the mark. This preserves feasibility and mass. Parseval gives \(|S|\le M_s/\beta^2\). Since \(E_B\le \zeta^2|S|\), we have the quantitative necessary conditions

\[
 M_d\le \delta^2\beta^2 M_s,
 \qquad \beta^{-2}\sqrt{M_d/|B|}\le \delta.                \tag{3}
\]

Writing \(h=P_Lu_d\) for the row whose Fourier transform is \({\bf1}_L\Phi_d\), the omitted constant mode is \(1/\sqrt n\) at the mark, and the remaining omitted part is bounded by Cauchy–Schwarz. Thus

\[
 |h(0)-x_d|\le n^{-1/2}+\sqrt{|S|M_d/n}
             \le n^{-1/2}+\delta M_s/\sqrt n
             =O(n^{-1/2}+\delta).                           \tag{4}
\]

Define the contribution of the unit pinned coordinate by

\[
 A^\epsilon(\xi)=\frac1{\sqrt n}
   \sum_{\substack{\eta\in L\\ \xi/\eta\in D_{\epsilon\sigma}}}\Phi_d(\eta).
\]

For distinct \(\xi,\eta\in Q\), \(\chi(1-\xi/\eta)=\chi(\eta-\xi)\) because \(\eta\) is a square. The two sets \(B,L\) are disjoint. Expanding the sign indicator therefore gives

\[
 A^\epsilon(\xi)=\frac{h(0)}2+\frac{\epsilon\sigma}{2\sqrt n}
               \sum_{\eta\in L}\chi(\eta-\xi)\Phi_d(\eta).
\]

On the entire additive field the matrix with entries \(\chi(y-x)\) has squared operator norm \(p\). Its column inner products equal \(p-1\) on the diagonal and \(-1\) elsewhere, the latter by the bijection \(z\mapsto (z-x)/(z-y)\) off \(y\) for distinct \(x,y\). Compression to \(B\times L\) therefore proves

\[
 \|A^\epsilon-h(0)/2\|_{\ell^2(B)}\le C\sqrt{M_d}.          \tag{5}
\]

### The actual minimizing contributions

For each \(\xi\in D_\sigma\), the full opposite-ratio sum with \(\widehat v_t\) is

\[
 (1+\tau_t)x_d-a_t\Phi_d(\xi)
       +\sqrt n\,\widehat{q_tu_d-m_tu_tu_d}(\xi).           \tag{6}
\]

This follows by transforming the product \(v_t u_d\) and separating the diagonal multiplier \(a_t\). The constant mode of \(u_d\) makes no contribution on \(D_\sigma\) because of the opposite sector. The last term is uniformly \(O_D(T^{-1/2})\) pointwise, including at zero. Indeed the mass and cap give \(E_t\gg1\) and \(M_t\ll E_t\) uniformly for positive offsets. Since \(F(t)=\sqrt n m_t^2 E_t\) is nondecreasing for \(0<t\le d\), we have \(m_t\|u_t\|\|u_d\|\ll m_dE_d\le d/\sqrt T\). Also \(\langle q_t,u_d\rangle=a_t-x_d+\langle b_t,u_d\rangle=O_D(T^{-1/2})\) by complementary pairing, nonnegativity, and the same norm bound. At the endpoint the defect term is zero and the positive sample is \(r_\sigma-x_d\). The root correction \(\tau_t\) is also \(O_D(T^{-1/2})\).

Let \(G_t\) on \(S\) have entries \(\widehat v_t(\xi/\eta)\). The audited R222 (3), conjugated by \(\operatorname{diag}(\Phi_s)^{-1}\) on \(S\), gives \(\|G_t\|_{\rm op}\ll_D\beta^{-2}\). The diagonal is \(a_t\), and the nonzero off-diagonal entries lie on the opposite ratios. The high-early donor contribution to (6) thus has \(\ell^2(B)\) norm at most \(C_D\beta^{-2}\sqrt{M_d}\), using the full higher-amplitude block including the receivers. After discarding it, the remaining opposite-ratio sum with \(\widehat v_t\) equals \((1+\tau_t)A^-+H_t^-\), since \(\widehat u_t\) vanishes on the opposite ratios. Subtract (5) and use (4) in (6). This writes \(H_t^--x_d/2\) as a pointwise \(O_D(\delta+T^{-1/2})\) part and a part of \(\ell^2(B)\) norm at most \(C_D\beta^{-2}\sqrt{M_d}\), absorbing \(a_t\Phi_d|_B\) in the latter part.

On same-sign ratios, \(\widehat v_t\) vanishes, so \(\widehat q_t=-(1+\tau_t)/\sqrt n+m_t\Phi_t\) there. The sum of the last term against the low donors at a single receiver is bounded by \(m_t\sqrt{M_t M_d}=O_D(T^{-1/2})\). Applying (4)–(5) to \(-(1+\tau_t)A^+\) gives the same two error bounds for \(H_t^++x_d/2\).

Finally \(1/\sqrt{|B|}\le\zeta/\sqrt{E_B}\) and \(\sqrt{\zeta/L_B^{(1)}}\le\zeta/\sqrt{E_B}\). Either RMS therefore takes an \(\ell^2(B)\) error of order \(\beta^{-2}\sqrt{M_d}\) to \(O(\delta)\). This proves (2). Summing the pinned and actual bulk terms separately, each contributes \((x_d/2)S_B+O_{D,M}((\delta+T^{-1/2})L_B^{(1)})\) to the uncentered opposite-ratio sum (6) of the R222 report.

## Restriction on the earlier offset

The corrected R222 energy comparison bounds \(F(s)\le \sqrt n s^2/(TE_s)\) and \(F(D)\ge \sqrt n (D-d)^2/(TE_d)\). Combining them with (3) gives

\[
 \frac{F(s)}{s^2\beta^2 F(D)}\ll_{D,d}\delta^2.              \tag{7}
\]

This applies to prime-dependent \(s\) and \(\beta\). In particular the mask hypotheses fail at any sequence of earlier offsets where \(F(s)\gtrsim s^2 F(D)\). The early normalized defect has to become small even if the later defect is nonvanishing. If one receiver additionally satisfies a fixed early multiplier cutoff \(\sqrt n m_s|\Phi_s|\ge c_0>0\), then \(|\Phi_s|\le1\) and \(g_s\le s/\sqrt T\) imply \(s\ge c_0 E_s\sqrt{T/n}\). Equations (3) and the lower comparison for \(F(D)\) consequently give \(s\beta^2\delta^2 F(D)\sqrt T\gg_{D,d,c_0}1\) for all sufficiently large eligible primes on the subsequence.

## Remaining estimate

Under the R222 mask assumptions, changing the earlier minimizing face or offset preserves the forced leading half-value of the positive bulk sum in (2). A way to exclude the regime is to prove at one genuine earlier row that \(H_t^-\) falls below \(x_d/2-\kappa\) on a set of receivers of positive counting proportion or positive \(|\Phi_d|\)-weight proportion, for a fixed \(\kappa>0\). This would suffice even if the sum at the other receivers were larger. The estimate concerns the actual Paley opposite ratios and their actual bulk coefficients. Whether such an estimate holds remains open. The deductions here are mathematical and use no new numerical evidence. They retain the specified high-mask hypotheses. The general static estimate and the first credited tail remain open.
