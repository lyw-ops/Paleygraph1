# Low-height outputs for a thin credited receiver

In the critical energy regime, an early average controls the first norm of the persistent decline row. This gives a mean-credit cap at \(T^{-3/4}\) with a constant set by the desired pairing accuracy. A credited receiver of first norm \(\alpha T\) then needs signed transfer on sites whose negative activation stays below \(O(\alpha^2q)\) in both endpoint blocks. The deductions await independent review.

## Bounded mass and a credit cap at \(T^{-3/4}\)

Use the exact positive-floor orbit and the [persistent endpoint envelopes](delayed-window-persistent-endpoint-split.md). Put \(R=T^{1/4}\), assume \(\mathcal M=O(R^2)\), and use the two blocks of length \(\lfloor T^{7/16}\rfloor\) in that draft. Write \(G,D,L\) for their growth, decline and common lower envelopes and \(M_*=\max_{s\in I\cup H}V_s\) for their joint upper envelope. The dyadic and velocity estimates in (1) there give \(\|M_*\|=O(R)\). In particular \(G,D,L\le M_*\) and their norms are \(O(R)\).

For fixed \(0<\delta<1\), take the average \(A\) of \(V_s\) over \(I_\delta=[a,a+h_\delta)\), where \(h_\delta=\lfloor\delta\sqrt T\rfloor\). The single-time energy telescope and Jensen give

\[
 \frac{\|A\|_1^2}{n}
 \le W+\frac{\|z_a\|^2}{2h_\delta}=O_\delta(1).
\]

Also \(P_+A=P_+(z_{a+h_\delta}-z_a)/h_\delta\). The same-orbit lag contraction gives

\[
 \|A-V_a\|\ll\sqrt\delta R,\qquad \|P_+A\|=O_\delta(T^{-1/4}).
                                                               \tag{1}
\]

Consequently \(D_0=\min(D,A)\) has \(\|D_0\|_1=O_\delta(\sqrt n)\) and \(\|D-D_0\|\ll\sqrt\delta R\), since \(D\le V_a\). The late endpoint \(V_{b-1}\) already bounds \(G,L\) and has bounded normalized first norm and \(\|P_+V_{b-1}\|=O(T^{-1/4})\).

Put \(\overline U=C/m\) for the original mean credit. The [two-window overlap bound](delayed-window-persistent-affine-output.md#a-signed-overlap-bound-for-two-actual-time-windows) gives \(\langle\overline U,A\rangle_{i\ne0}=O_\delta(1)\). The [charged endpoint bound](delayed-window-schur-credit-tail.md#negative-projection-and-endpoint-errors) gives \(\langle\overline U,V_{b-1}\rangle_{i\ne0}=O(1)\). On the bulk set \(E_H=\{i\ne0:\overline U_i>H_0 T^{-3/4}\}\) the first norm of each of \(D_0,G,L\) is therefore \(O_\delta(T^{3/4}/H_0)\).

For \(0\le f\le S\), with \(S=A\) or \(S=V_{b-1}\), use
\(\|f\|^2\le\langle f,S\rangle=\langle f,JS+2P_+S\rangle-\langle Kf,S\rangle\).
The [prime fourth-moment bound](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) and \(\|S\|_{4/3}\le\sqrt{\|S\|_1\|S\|}\) give

\[
 \|f\|^2\ll_\delta T^{1/8}\|f\|+T^{-1/4}\|f\|_1.
\]

Thus deleting \(E_H\) from the three rows costs squared norm \(O_\delta(T^{1/4}+\sqrt T/H_0)\). Delete the mark too, at \(O(\log(2+T))\) norm cost. Values below \(r_0/T\) cost \(O_\delta(r_0 R^2)\) in squared norm by the first-norm bounds. This last cut makes the retained activation larger than \(\sqrt{\tau/n}\) throughout its corresponding block, so the state there is negative. Denote the cut rows by \(G_*,D_*,L_*\). Given any fixed \(\epsilon>0\), choose \(\delta\) small, \(H_0\) large and \(r_0>0\) small. For all sufficiently large primes, each cut row is within \(\epsilon R\) of its raw envelope, and each has first norm \(O_\epsilon(\sqrt n)\). This uses the same original charged window at all sites. On the receiver the full \(C_i=O(\log(2+T))\), whereas \(mH_0T^{-3/4}\asymp H_0T^{1/4}\), so the credit cap leaves every receiver site in place. The lower height cut also leaves it in place since \(G\ge\eta q\) on the robust receiver.

The proof also gives little-oh norm error with any cap \(H(T)T^{-3/4}\), \(H(T)\to\infty\). It suffices to use \(H_0=\min(H(T),T^{1/16})\) and \(\delta=H_0^{-1/2}\). The moment coefficient is \(O(\delta^{-1/4})\) since the normalized first norm of \(A\) is \(O(\delta^{-1/2})\). The overlap cost is \(O(\delta^{-1})\), so the deletion on the early row is \(O(T^{1/4}\delta^{-1/2}+\sqrt T\,\delta^{-5/4}/H_0)\) in squared norm. Estimate (1) still applies with \(\|A-V_a\|\ll\sqrt\delta R\). The fixed cap is used below to keep the normalized first-norm bounds uniform.

## The output band for the signed transfer

Suppose the original tail is critical at a fixed \(\eta>0\). Take \(F\) from the robust weighted receiver (4) of the [persistent split](delayed-window-persistent-endpoint-split.md#signed-transport-with-the-full-receiver-debit), with \(0\le F\le B_\eta\) and \(\|F\|\asymp R\). It may be restricted to any subset retaining that lower bound. Write \(\alpha=\|F\|_1/T\). The receiver support bound gives \(\alpha=O_\eta(1)\), and the same terminal fourth-moment argument, using \(F\le V_b\), gives \(\alpha\gg T^{-1/4}\). In particular, for \(Y=KF\), the prime fourth-moment bound reads

\[
 \|Y\|_4\ll T^{-3/4}\big(\|F\|+T^{-3/8}\|F\|_1\big)
       \ll \alpha T^{-1/8}.                                      \tag{2}
\]

Apply (5) of the persistent split to the raw envelopes and then replace them by \(G_*,D_*\). For \(\epsilon\) sufficiently small relative to the retained energy, the signed transfer

\[
 \langle Y,D_*-G_*\rangle
 \ge \|F\|^2+\langle F,C+(z_s)_++\eta q\rangle-O(\epsilon R^2)-o(R^2)
                                                               \tag{3}
\]

is critical for every \(s\in I\). The endpoint variation and the removed mark contribute to the little-oh term. Thus the local debit is still present at the same threshold and window.

We can restrict the source rows to small endpoint activation and bound the Jacobi output at the same coordinates. For \(B_0>0\), let \(\lambda=B_0\alpha^2q\). The set where \(M_*>\lambda\) has size \(O(R^2/\lambda^2)\). For either \(S=G_*,D_*\), its restriction to that set has first norm \(O(R^2/\lambda)\) by Cauchy–Schwarz and norm \(O(R)\). Its absolute pairing against \(Y\) is therefore at most

\[
 \|Y\|_4\, O\!\left((R^2/\lambda)^{1/2} R^{1/2}\right)
       \ll R^2/\sqrt{B_0}.                                       \tag{4}
\]

On \(\{|Y|>\lambda\}\), (2) gives \(\|Y\mathbf1_{|Y|>\lambda}\|\le\|Y\|_4^2/\lambda\ll R/B_0\), losing \(O(R^2/B_0)\) in the pairing. Finally the two source rows have first norm \(O_\epsilon(\sqrt n)\). Deleting \(|Y|<c_0/T\) costs \(O_\epsilon(c_0 R^2)\). These estimates use \(q\asymp T^{-1/2}\). With \(B_0\) sufficiently large and \(c_0>0\) sufficiently small, the remaining signed sum in (3) is critical on the fixed set

\[
 \boxed{\qquad M_*\le B_0\alpha^2q,\qquad
                  c_0/T\le |KF|\le B_0\alpha^2q.\qquad}            \tag{5}
\]

At least one of the positive decline contribution \(\langle Y_+,D_*\rangle\) and the negative growth contribution \(\langle(-Y)_+,G_*\rangle\) on (5) is then critical. Its source first norm there is \(\gg T/\alpha^2\). It uses \(\gg \sqrt n/\alpha^4\) coordinates, because both the source and \(|Y|\) are at most \(\lambda\) there. The bound on \(M_*\) holds at every time in both blocks. A full raw growth row with \(\|G\|_1=o(T/\alpha^2)\) cannot supply the growth contribution in (5). In particular when the raw endpoint gain \(\|(V_{b-1}-V_a)_+\|_1=o(T)\), the decline provides the transfer on (5), and the exact mass balance sharpens the early excess to \(g_a-g_{b-1}\gg T^{-1/2}/\alpha^2\). For this application \(\alpha=o(1)\) since \(F\le G\).

The terminal negative row also yields an overlap on (5) with the negative sign of \(Y\). Indeed (4) of the persistent split gives \(\langle F,V_t\rangle\ge\|F\|^2\) for \(t\in H\). Its constant and positive projections only cost \(O(R)\) in \(-\langle F,KV_t\rangle\), and \(l_H=\min_{t\in H}V_t\) differs from each \(V_t\) by \(o(R)\) in norm. Delete the mark from \(l_H\) and apply the same three cut estimates to it. This gives a critical pairing with \((-Y)_+\) on the band and retains \(\gg\sqrt n/\alpha^4\) sites. When the positive decline contribution is critical the two signs of \(Y\) must therefore occur on disjoint sets of this size with the same upper height bound on both blocks.

## Relative changes and the full positive occupation on the output

For either \(S=G_*,D_*\) or the late lower envelope after the same credit and height cuts, \(\langle C,S\rangle=O_\epsilon(T)\). This is the same charged overlap with \(A\) or \(V_{b-1}\) as above. On \(\{C>A_1\sqrt T M_*\}\), use \(S\le M_*\) to get

\[
 \|S\mathbf1_{\{C>A_1\sqrt T M_*\}}\|^2
 \le (A_1\sqrt T)^{-1}\langle C,S\rangle
 \ll_\epsilon R^2/A_1.
\]

Its absolute pairing against \(Y\) is \(O_\epsilon(R^2/\sqrt{A_1})\). Taking \(A_1\) sufficiently large retains the conclusions of (5) on a set with \(C_i\le A_1\sqrt T M_*(i)\). In particular \(C_i=O(\alpha^2)\) there. This bound concerns the full sum of the actual positive activations on the original window.

The source and Jacobi heights can also be made comparable to \(M_*\). On \(S<\gamma|Y|\) the absolute pairing costs at most \(\gamma\|Y\|^2\). On \(|Y|<\gamma M_*\) it costs at most \(\gamma\|M_*\|\|S\|\). Take a sufficiently small fixed \(\gamma>0\) to keep the signed conclusions after both cuts. Thus on the retained sites

\[
 \gamma |Y|\le S\le M_*\le\gamma^{-1}|Y|,
 \qquad C\le A_1\sqrt T M_* .                                  \tag{6}
\]

For the decline contribution this forces \(V_s-V_t\ge\gamma^2 M_*\) for **every** \(s\in I,t\in H\), and for the growth contribution it forces \(V_t-V_s\ge\gamma^2 M_*\). At each such site the number of charged times with \(z_j\ge\theta M_*\) is at most \(A_1\sqrt T/\theta\) for any \(\theta>0\), since \(U_j\ge(z_j)_+\).

As an application to the original tail, suppose \(B_\eta>\lambda_Tq\) carries critical squared norm for some \(\lambda_T\to\infty\). Restrict the robust receiver to those same sites. Then \(\alpha\ll 1/\lambda_T\), so a critical signed transport must reach \(\gg\lambda_T^4\sqrt n\) sites where the actual early and late negative activations are all \(O(q/\lambda_T^2)\) and the original full positive occupation is \(O(\lambda_T^{-2})\). A prime-uniform bound excluding this signed transfer and a bound for the remaining receiver heights are open. No estimate for the subsequent ordered Jacobi step is used.

## Finite replay

The [replay](../../research/paley-delayed-low-height-transfer-check.py) checks the early mean mass and projection, the decline removed by taking the minimum, and the output deletion inequalities. Six primes and both orientations of three square orders were used with growing blocks. The largest early mean projection residual was below \(9\times10^{-16}\). The default output band was empty at \(p=1000033\). At \(p=997\), the widest tested band with the full relative-credit and comparability cuts gives about \(0.008033\) signed transfer at receiver level zero. In the shorter-block run, at \(p=100049\) and band factor 64, the positive decline pairing was about \(0.004974\) on 4,262 sites and the negative terminal pairing about \(0.03374\) on 9,244 sites. These are finite floating-point diagnostics, including for the square controls.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-low-height-transfer-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-low-height-transfer-check.py --block 1 --credit-cap 0.35 \
  --levels 0 0.03 0.08 --band-factors 8 64 512 --primes 997 12553 100049 --square-roots 31 313
~~~
