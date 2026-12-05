# The signed warm bank on sparse negative quotient endpoints

Use the genuine qualifying family, original two end windows and full price of R294–R295, with \(N=T^{1/4}\), \(G=\log(2+T)\), \(a=a_0\), \(m=b-q\), and actual retained order count \(k\). The original signed bank after the R295 payments is denoted by \(W^*\). The bank is zero when \(k=0\). The prime limit is taken at sufficiently large fixed \(M\) before the outer limit. This draft awaits independent review. [Original bank and pooled price](../../research/gpt-independent-audit-295.md#return-to-r287-7) · [Audited endpoint and common horizon](../../research/gpt-independent-audit-294.md)

## Relate the persistent representation to two actual endpoint clocks

The earlier constant-offset draft transfers the whole recent decrement into the affine residual of one repropagated warm quotient. Its physical input cost is at most \(O_M(h^2 D_*^{-1/4}(\sum_e e)^{1/2})=O_M(kh^4G)\), using the R295 squared-height bound, and the transfer keeps the same gathered endpoint readout. The finite replay of that draft reconstructs the actual readout on both sides. The current calculation uses the exact readout again, so it applies to the earlier persistent representation and to the small-order recent reduction. [Constant-offset transfer with replay](round-295-warm-quotient-offset-removes-recent-work.md) · [Small-order recent reduction](round-296-warm-bank-small-order-recent-payment.md)

Put \(d_{\rm win}=\lceil\sqrt T/G^2\rceil\) and write \(A_s=(\phi^w(y_s)-y_s)/2,\ C_s=(\phi^w(y_s)+y_s)/2,\ \mu_s=j_*^* A_s\). Use a common true early clock \(s_a\in[a-d_{\rm win},a)\) with \(\mu_{s_a}=O(\sqrt G)\), and the true late clock \(s_m=m-1\), where \(\mu_{s_m}=O(1)\). For the early choice, apply the same-floor squared-mean lag loss to \(y_{s+b-a}-y_s\) on the early window. The state norms on both corresponding strips are \(O(N)\), and the change of the lag vector across the early window is \(O(\sqrt{d_{\rm win}})\). The sum of squared mean gaps is therefore \(O(N\sqrt{d_{\rm win}})\). The late means are bounded by the terminal norm, true speed and energy identity. This proves the claimed early reference bound. The true state and activation changes over the early window are \(O(\sqrt{d_{\rm win}})=O(N/G)\).

Let \(g_e=P_e^-h_e\) be the original negative exact-order probe from the gathered window, with \(\sum_e\|g_e\|^2=O_M(1)\). The warm endpoint identity is
\[
 W^*=\sum_e\langle g_e,A_{s_m}-A_{s_a}\rangle+O_M(N/G).               \tag{1}
\]
Indeed the negative-sector successor observations use \(Q_-^0 A_s=-Q_-^0 y_{s+1}\). At the late gathered clock \(m\), the negative observation is \(-\sum_e g_e\) and the two positive boundary tests cancel since \(d_{\rm win}<b-m\). At the early end the positive boundary difference costs \(O_M(d_{\rm win}^{-1/2})\) by the true lag growth. Move every early negative observation to the common reference **after** summing its exact-order tests. The combined probe has bounded norm by exact-order orthogonality, so the clock change costs \(O_M(N/G)\) with no additional factor of \(\sqrt k\). The raw quotient readout and the accepted \(W^*\) differ by the original subcritical residuals and signed payments. [Endpoint sign and indexing](round-296-warm-bank-endpoint-soft-gram.md#two-common-subwindows-for-every-order)

## Replace endpoint activations by the negative part of the class state

On each period-\(e\) grid keep the whole set of divisor modes. Denote \(a_e=\mathcal A_e A_s,\ c_e=\mathcal A_e C_s,\ z_e=\mathcal A_e y_s=c_e-a_e\) at either reference clock. The physical sector telescopes give
\[
 P_+ a_e=P_+\mathcal A_e(y_{s+1}-y_s),\qquad
 P_- c_e=-P_-\mathcal A_e(y_{s+1}-y_s).
\]
Here \(P_\pm\) are the nonconstant sector projectors on the whole grid. With \(\Delta z_e=\mathcal A_e(y_{s+1}-y_s)\), expansion by those sectors also gives the exact formula \(\langle a_e,c_e\rangle=\mu_s^2+\langle z_e,\Delta z_e\rangle+\|\Delta z_e\|^2\). In particular orthogonality and nonnegative activations imply
\[
 \begin{aligned}
 \|\min(a_e,c_e)\|^2
 &\le\langle a_e,c_e\rangle\\
 &\le \mu_s^2+\|y_{s+1}-y_s\|
                        \big(\|A_s\|+\|C_s\|\big).
 \end{aligned}                                                       \tag{2}
\]
The bounds at the early reference are \(O(G+N^{1/2})\) in (2), and those at the late reference are \(O(1)\). The identity \(a_e-[-z_e]_+=\min(a_e,c_e)\) thus replaces \(a_e\) in (1) by the genuine negative depth of the warm quotient, at total cost \(O_M(\sqrt{k}(G+N^{1/2})^{1/2})=o_M(N/G)\). This replacement uses both physical activations on the **same** clock and class. It also bounds the distance of the class negative depths from the whole negative sector.

Write a lifted class vector in orthonormal class coordinates, so its value at \(C\) is \(\sqrt{n/e}\) times its physical value there, and write \(v_{e,r}\) for \([-z_e]_+\) in these coordinates at \(s_r\), \(r=a,m\). Its first norm is bounded by \(\sqrt e\,\mu_{s_r}\), since \([-z_e]_+\le a_e\). Set
\[
 \tau=\frac{N}{kG^{5/2}},\qquad
 J_{e,r}=\{C:v_{e,r}(C)>\tau\},\qquad
 u_{e,r}=\mathbf1_{J_{e,r}}v_{e,r}.
\]
As \(e\le\sqrt T\), \(|J_{e,r}|=O(kG^3)\) and \(\|v_{e,r}-u_{e,r}\|^2\le \tau\|v_{e,r}\|_1=O(N^2/(kG^2))\). With \(P_-^{\rm grid}\) now in orthonormal class coordinates, (2), the positive-sector velocity bound, and the constant component of \(a_e\) give
\[
 \boxed{\quad
 W^*=\sum_e(\langle g_e,u_{e,m}\rangle-\langle g_e,u_{e,a}\rangle)
          +O_M(N/G),\qquad
 \sum_{e,r}\|(I-P_-^{\rm grid})u_{e,r}\|^2\ll N^2/G^2 .
 \quad}                                                             \tag{3}
\]
The probe is expressed in the same class basis. Both true time signs are present in (3). Each retained class is a genuinely negative and large-mean endpoint class; the cutoff acts on the quotient state and keeps the original physical receiver and price elsewhere. [Earlier heavy classes selected by physical activation mass](round-295-warm-bank-heavy-source-classes.md)

## A finite sparse Fourier certificate for the remaining signed bank

Let \(I_J\) include the coordinate space of \(J_{e,r}\) into its whole grid and form
\[
 \mathcal G_{e,r}=I_J^*(I-P_-^{\rm grid})I_J,\qquad
 \mathcal L_{e,r}=\mathbf1_{[0,G^{-1}]}(\mathcal G_{e,r}).
\]
An empty support contributes zero. The spectrum lies in \([0,1]\). In (3) replace \(u_{e,r}\) by \(I_J\mathcal L_{e,r}I_J^*u_{e,r}\) at cost \(O_M(N/\sqrt G)\), since the squared discarded norm is at most \(G\) times the corresponding squared sector defect. This is a signed certificate on matrices of size \(O(kG^3)\). The exact-order probe can use these vectors directly, even though the matrices contain the whole-grid negative projector.

For example if every nonempty \(\mathcal G_{e,r}\) has lower bound strictly above \(G^{-1}\), the entire bank is \(O_M(N/\sqrt G)\). There is also a simpler sufficient test that uses nonnegativity of \(u_{e,r}\) instead of its full spectral decomposition. If \(\kappa_e\) is the genuine quotient kernel, the matrix has diagonal \((1+\kappa_e(0)+1/e)/2\) and off-diagonal entries \((\kappa_e(c-d)+1/e)/2\). On nonnegative vectors a valid lower bound for its quadratic form divided by the squared norm is
\[
 \gamma^+_{e,r}
 =\tfrac12\left(1+\kappa_e(0)+1/e
      -\max_{c\in J_{e,r}}\sum_{\substack{d\in J_{e,r}\\d\ne c}}
                        [-\kappa_e(c-d)-1/e]_+\right).
\]
This follows by applying \(2u_cu_d\le u_c^2+u_d^2\) to the negative entries only. Every endpoint with \(\gamma^+_{e,r}\ge G^{-1}\) has subcritical combined work by (3). Thus a decision-size bank forces energy in sparse **actual negative mean** classes with small positive-sector defect and large original probe coupling. There is no uniform arithmetic gap established here. Even on a subclass passing this certificate, the unchanged \(e_J[\tau]+\sum_{s<b}w_s-L\) is still part of the signed first-gate comparison. [Genuine quotient kernel](../../research/gpt-independent-audit-288.md#5-the-quotient-certificate-window-exponent-and-good-sub-bank-are-valid) · [Full price comparison](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Intersections across different orders determine a joint first-norm bound

For each endpoint write \(F=A_{s_r}\ge0\) and \(\mathcal C_r\) for the list of actual retained physical classes \(J_{e,r}\), labelled by order. Define the pairwise overlap mass in units of \(\sqrt n\) by
\[
 \mathcal R_r=\frac1{\sqrt n}\sum_{\{C,C'\}\subset\mathcal C_r}
                          \sum_{i\in C\cap C'} F(i).
\]
Different classes of one order are disjoint. If \(m_i\) of the listed classes contain \(i\), then \(m_i\le 1+\binom{m_i}{2}\), so in orthonormal class coordinates
\[
 \sum_e\|u_{e,r}\|_1
 \le \sqrt{\frac{e_{\max}}n}
                  \sum_{C\in\mathcal C_r}\sum_{i\in C}F(i)
 \le \sqrt{e_{\max}}\,(\mu_{s_r}+\mathcal R_r).
                                                                    \tag{4}
\]
Here the negative class depth was bounded by the class average of \(F\). Compatible classes of orders \(e,e'\) intersect in precisely \(n/\operatorname{lcm}(e,e')\) sites, and incompatible classes have empty intersection. Therefore each nonempty intersection contributes at most \(O(N/\sqrt{\operatorname{lcm}(e,e')})\) to \(\mathcal R_r\) by the physical endpoint norm. The whole overlap is \(o(1)\) if every intersecting pair on the actual lists has \(\operatorname{lcm}(e,e')\ge T^{1/2+\nu}\) for any fixed \(\nu>0\), since the lists have \(T^{o(1)}\) entries. Condition (4) also applies directly when the overlap is bounded using its actual mass.

For a fixed normalized target \(\delta>0\) one can choose the early reference within \([a-\lfloor c a\rfloor,a)\), \(0<c<1/8\) fixed, with \(\mu_{s_a}=O(c^{-1/4})\) by the same paired-lag argument. This changes (1) and (3) by \(O_M(N\sqrt c)\), which can be made smaller than \(\delta N/4\) by fixing \(c\). The estimates for the sector defect in (3) still hold with constants depending on \(c\). If \(\mathcal R_a+\mathcal R_m=O(1)\), (4) gives a joint first norm \(O_c(N)\) for both lists. At any fixed \(\alpha>0\), keep from them only entries \(>\alpha N\). There are \(O_c(\alpha^{-1})\) such entries across **all** orders and both endpoints. Their discarded squared norm is \(O_c(\alpha N^2)\), hence the signed work changes by at most \(O_{M,c}(\sqrt\alpha N)\). The remaining squared sector defect is \(O_c((\alpha+G^{-2})N^2)\). In particular a bank of magnitude at least \(\delta N\), along a sequence with bounded overlap, forces a nonnegative vector on some such finite class list with sector-defect ratio \(O_{M,c,\delta}(\alpha+G^{-2})\) for each sufficiently small fixed \(\alpha\). This follows by summing the defects and comparing to the lower bound on the total retained norm squared from the signed probe pairing. This is an arithmetic alternative involving the actual class intersections and compressions, with the original signed comparator still in place.

At least half the retained energy has the indicated defect ratio after increasing its constant. Since there are \(O_c(\alpha^{-1})\) nonempty order-endpoint lists, one of these low-defect lists has energy \(\gg_{M,c,\delta}\alpha N^2\).

## Replay

The existing R295 offset and guarded-block replays recover the same genuine \(p=181\) enlarged-bank readout, about \(0.00135200848128930\), under each source description. The new 1024-bit Arb replay uses clocks \(1,17\) and the actual period-two and period-nine kernels at this prime. With illustrative cutoff \(1/256\), it verifies (2), the kept negative depths, the exact compressed complement energy, the nonnegative-vector gap and the intersection bound in (4). The period-two sparse gap is \(1/2\) at both clocks. The period-nine nonnegative lower bounds are about \(0.4444444\) and \(0.3262025\), and the measured normalized cross-order intersection masses are about \(0.1757096\) and \(0.4034862\). Only the enlarged parity bank injects in this fixture; the order-nine calculation checks the geometry on the actual warm states. These finite tests verify the identities and certificate calculations. The prime-uniform hypotheses in the certificate remain open. [Replay script](round-296-warm-bank-sparse-negative-endpoints-check.py)
