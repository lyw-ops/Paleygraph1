# A terminal plus-compression comparison on the actual hinge

Post-dispatch calculation pending review. This is an alternative scalar representation of the first-tail comparison at the original debit. It uses the terminal plus compression from the [R269 velocity draft](round-269-two-velocity-spectral-tests.md) and keeps the genuine hinge of [R268](../checkpoints/round-268.md).

Put \(Q_c=(P+K)/2\), \(C_c=P_NQ_cP_N\), \(f_b=\phi^0(x_b)\), and \(\mu_b=\langle j,f_b\rangle/2\). Here \(N\) is the binary negative terminal bulk, with the marked site in the positive block. Set \(B=I-P_N\), \(f_N=P_N f_b\), \(f_B=Bf_b\), \(v=g/H\) for \(H>0\), and \(\alpha=\langle j,v\rangle\). The actual support is contained in \(N\). The true outgoing update gives \(Q_c f_b=(f_b+x_b)/2+\delta_b-\mu_bj\). Thus its full signed score satisfies
\[
 H+m\mu_b\alpha+Z+E_v
 =-m\langle f_b,Q_c v\rangle
 =-m\{\langle f_N,C_c v\rangle+\langle f_B,BQ_c v\rangle\}.
 \tag{1}
\]
The identity follows from \((f_b+x_b)/2=0\) on \(N\). It keeps \(Z,E_v\) as in R268. This uses the actual terminal step and holds on all visit histories.

Let \(D_\sigma=\mathbf1_{[0,\sigma]}(C_c)\). Then \(\|Q_cD_\sigma v\|^2=\langle D_\sigma v,C_cD_\sigma v\rangle\le\sigma\|v\|^2\). With \(\sigma=T^{-2}G^{-2}\) and \(E_b=O(\sqrt T)\), replacing \(v\) by \((I_N-D_\sigma)v\) inside the \(Q_c\)-pairing in (1) costs \(O(T^{1/4}/G)\). The explicit nonnegative debit \(m\mu_b\alpha\), all of \(Z,E_v\), and the genuine hinge are tested as before. This is an endpoint identity for the combined score. It does not assert a cutoff for the individual Schur or annular terms.

There is also a separate necessary condition on the near-one side of \(C_c\). The hinge definition gives
\[
 H+B_{\rm rec}=\langle f_N,v\rangle,\qquad
 B_{\rm rec}=\theta\|v\|_1+C_v+\langle |x_a|,v\rangle\ge0.
\]
Set \(\lambda_v=\langle v,C_cv\rangle=\|Q_cv\|^2\). Using the terminal outgoing relation once without the factor \(m\),
\[
 H+B_{\rm rec}+\mu_b\alpha
 =\langle \delta_b,v\rangle+\langle f_b,(I-Q_c)v\rangle
 \le \|\delta_b\|+\sqrt{E_b+4}\sqrt{1-\lambda_v}.
 \tag{2}
\]
Thus if \(\lambda_v\to1\) at critical energy the genuine first tail follows directly from \(\|\delta_b\|=O(T^{-1/4})\), with no restriction on past visits. A decision-scale failing subsequence must keep \(\lambda_v\) bounded away from one. Since \(\alpha=O_\eta(T^{-3/4})\) by the original hinge support bound, such a subsequence also carries a positive amount of the centered negative Fourier projection.

On honest empty visits, (1) has an exact averaged counterpart. Write \(f_t=\phi^0(x_t)\), \(\mu_t=\langle j,f_t\rangle/2\). Since the cold positive activation vanishes on the actual support,
\[
 H+Z+\alpha\sum_{t\in I}\mu_t
       =-\Big\langle\sum_{t\in I}f_t,Q_c v\Big\rangle.
 \tag{3}
\]
This includes the signed velocity replacement through the exact sum. The inherited bound \(E_t\le2t\) for \(t\le4T\) gives \(\|\sum_I f_t\|=O(T^{3/2})\), so the part with \(D_\sigma v\) now costs \(O(T^{1/4}/G)\) at \(\sigma=T^{-5/2}G^{-2}\). If \(v\) lies entirely in this low band, \(Z\ge-\|\delta_a\|\) and the nonnegative mean sum pay the first tail on that restricted history. The actual receiver above the cited cut, and the full R268 signed Schur and annular comparison, still need bounds.

A local 1024-bit Arb/Acb check used the [R268 replay](../../research/paley-268-schur-positive-marked-band-check.py) and its genuine \(p=53,181\), \(\eta=119/1000\) trajectories. It verified all three displayed identities and the inequality in (2).

| \(p\) | \(\lambda_v\) | \(B_{\rm rec}\) | \(H+m\mu_b\alpha+Z+E_v\) |
|---:|---:|---:|---:|
| 53 | 0.339117038640 | 1.065074717712 | 2.610523605302 |
| 181 | 0.409750072430 | 0.803198525481 | 2.547244861099 |

The last column is strictly positive, so the terminal \(Q_c\)-pairing itself is negative at both inputs. Both receiver endpoints are separated in these finite checks. A uniform signed bound still requires control of the retained pairing.

## Local diagnostics for the two velocity inputs

A binary64 check of the [two-velocity proposal](round-269-two-velocity-spectral-tests.md) uses the centered plus projection \(Q_c\), \(C_c=P_NQ_cP_N|_N\), \(t=(4T^2G^2)^{-1}\), and the actual positive terminal bulk \(B^\circ\) with the mark excluded. Put \(\xi=Q_cP_{B^\circ}\delta_b/c_-\). Compute \(D_N=\delta_N^{\mathsf T}(C_c+tI)^{-1}\delta_N\) and the simpler full-shift upper diagnostic \(D_B=\xi^{\mathsf T}(F_c+tI)^{-1}\xi\), \(F_c=Q_cP_NQ_c\). The unweighted positive moment of \(\xi\) on any band is at most \(2D_B\) because \(\lambda/(\lambda^2+t^2)\le 2/(\lambda+t)\). The second diagnostic includes any zero atom.

The actual cold trajectories were calculated by the [R260 genuine-prime orbit](../../research/paley-260-cold-binary-marking-replay.py), and \(Q_c u\) by \((u+Ku-\operatorname{mean}(u))/2\). For each input use two real conjugate-gradient solves on \(C_c+tI\), with right sides \(\delta_N\) and \(P_N\xi\), relative tolerance \(2\cdot10^{-12}\). The latter gives
\[
 D_B=t^{-1}\big(\|\xi\|^2-(P_N\xi)^{\mathsf T}(C_c+tI)^{-1}P_N\xi\big).
\]
The estimated absolute solve effects using the computed residual norms and eigenvalue lower bound \(t\) stayed below \(3\cdot10^{-11}\) for \(D_N\) and \(4\cdot10^{-9}\) for \(D_B\) after rounding. The diagnostics are floating-point, and these residual estimates do not enclose the floating evaluations themselves.

| \(p\) | \(T\) | \(D_N/(\sqrt T G^2)\) | \(D_B/(\sqrt T G^2)\) |
|---:|---:|---:|---:|
| 53 | 3 | 0.00204397 | 0.00129540 |
| 181 | 5 | 0.00175669 | 0.02998320 |
| 997 | 8 | 0.01855410 | 0.00129073 |
| 5077 | 14 | 0.00326455 | 0.00165121 |
| 10009 | 18 | 0.00161249 | 0.00058631 |
| 40009 | 28 | 0.00031714 | 0.00074069 |
| 100049 | 37 | 0.00036681 | 0.00019661 |

The values test the stated finite negative and positive inputs. They leave both uniform velocity estimates open.

## The positive bulk velocity in the tested marked row

In the notation of the concurrent [R269 study](../../research/gpt-schur-two-velocity-tests-269.md), let \(R_n=(C_c-itI)^{-1}\), \(u_e=P_NQ_ce\), and \(\xi_B=P_NQ_cP_{B^\circ}\delta_b\), with \(B^\circ\) the strict positive terminal bulk. Write \(c_-=(f_b(0)-x_b(0))/2\) and \(\delta_0=\delta_b(0)\). The terminal identity \(Q_c e=(Q_c\delta_b-Q_c P_NA_-)/c_-\), \(A_-=(f_b-x_b)/2\), gives the exact tested law
\[
 (c_--\delta_0)u_e^{\mathsf T}R_n v
   =\xi_B^{\mathsf T}R_n v+(\delta_N-f_N)^{\mathsf T}C_cR_n v .
 \tag{4}
\]
Here \(P_NA_-=f_N\), and the root component of \(P_NQ_c\delta_b\) is \(\delta_0u_e\). This moves the marked velocity into a real coefficient. Since \(c_-\asymp1\) and \(\delta_0=O(T^{-1/4})\) at critical energy, \(c_--\delta_0\) is bounded below. The second term in (4) is \(O(T^{1/4})\), using the contraction \(C_cR_n\) and \(E_b=O(\sqrt T)\). It splits further as
\[
 \langle\delta_N,v\rangle-(H+B_{\rm rec})
     +it\,(\delta_N-f_N)^{\mathsf T}R_n v .
\]
This identity alone gives no sign after applying the true complex pivot. The complete second term can instead be bounded in magnitude at its stated rate.

Combining (4) with the R269 candidate identity for \(a_m^{\mathsf T}R_cw\) and the proof of equation (9) in the [R268 determinant draft](round-268-centered-plus-marked-band.md) gives another sufficient receiver-specific estimate. Assume the negative velocity condition (2) in the [two-velocity draft](round-269-two-velocity-spectral-tests.md). Retain \(W=|\omega|/s\), \(X=\sqrt\rho|r|\), \(L_*=1+W^2\), \(\chi(X)=WX/(L_*^2+X^2)\). As in that draft, split off small \(\mu\) by the direct true defect estimate; on the other primes \(\sqrt\rho/s=o(1)\). In the leading \(u_m\) term of the pivot proof, its second right-hand entry can use the actual \(\gamma=a_m^{\mathsf T}R_cw\), rather than \(\|R_ca_m\|\). The \(z_m\) term keeps the operator bound from that proof, whose error remains paid at the required scale. This yields
\[
 |\mathcal M|
 \ll \frac{\mu}{G}\left(s^{-1/2}
       +\chi(X)|\gamma|+\frac{\rho^{1/4}}s\right)
       +O(m\mu/\sqrt n).
\]
The exact R269 candidate correction between \(\gamma\) and \(u_e^{\mathsf T}R_n v/2\) has size at most \(O(W\sqrt\rho\,s^{-3/2})\), since \(|\beta|\ll\sqrt{s/\rho}\) and \(|D_*|\ge s^2/\rho\). After weighting by \(\chi(X)\le W/(2L_*)\) it is smaller than the paid \(s^{-1/2}\) term by \(\sqrt\rho/s=o(1)\). In (4) the weighted second term costs \(O(T^{1/4}/G)\) in the mean. Thus a sufficient replacement for the positive velocity norm condition is
\[
 \frac{\mu}{G}\chi(X)\left|\xi_B^{\mathsf T}R_nv\right|
     =o(T^{1/4}).
 \tag{5}
\]
The state, receiver, full \(r\) and actual signs stay in this test. The low and high spectral price in the two-velocity draft transfers to (5) by Cauchy–Schwarz on \(v\) and the same positive bulk restriction. Thus one can impose (5) only on the middle band \(T^{-5/2}G^{-2}<\lambda<T^{-1}/G\) of \(C_c\). The relative phases of different eigenvalues still add inside the absolute value. This conditional criterion leaves both the uniform estimates and the genuine annulus comparison open.

## An additional Gram cutoff for the real left source

This concerns the left-source replacement in the concurrent R269 study, conditional on that replacement passing review. Retain the full binary negative block \(C_N=P_NQ_+P_N\), which differs from the centered \(C_c\) used above. Let \(S=\{i\in N:-x_b(i)\ge G\theta\}\), \(j_S=P_Sj\), \(E_>=\mathbf1_{(\varepsilon,1]}(C_N)\), \(\varepsilon=T^{-3/2}G^{-2}\), and \(D_\varepsilon=C_N^{-1}E_>\), with zero extension. In the real source write \(z=-2E_>(j_N-j_S)\), \(k=(4C_N)^{-1}E_>z\), so \(k=-D_\varepsilon(j_N-j_S)/2\). The vector \(u_e=P_NQ_ce\) and the constant \(j_N\) both factor through \(A=P_N|_{\operatorname{ran}Q_+}\), since \(j_N=Aj\), \(u_e=AQ_ce\) and \(C_N=AA^{\mathsf T}\). Therefore
\[
 \|D_\varepsilon^{1/2}j_N\|\le1,\qquad
 \|D_\varepsilon^{1/2}u_e\|\le1,\qquad
 \|D_\varepsilon^{1/2}j_S\|
      \le \varepsilon^{-1/2}\|j_S\|=O_\eta(1).
\]
The last bound is the accepted deep terminal energy count. The three real scalars \(j_N^{\mathsf T}k,u_e^{\mathsf T}k,j_N^{\mathsf T}z\) are consequently \(O_\eta(1)\) by Cauchy–Schwarz. The R269 column identity then gives \(\|V^{\mathsf T}k\|=O_\eta(1)\).

In the retained real Schur numerator the proposed real physical weight is \(x_0=\sqrt\rho\,\mathscr H^{-1/2}V^{\mathsf T}k\) on the Gram support. For \(\gamma_0=T^{-1/2}\), it follows that
\[
 \|\mathbf1_{[\gamma_0,\infty)}(\mathscr H)x_0\|
 \le \sqrt{\rho/\gamma_0}\,\|V^{\mathsf T}k\|
     =O_\eta(T^{-3/4}/G).
\]
Keeping the full normalized inverse and the original right weight, their contractions therefore pay this additional deletion at \(O_\eta(T^{1/4}/G)\). The new projector acts on the real left vector before the original Gram and active projectors. Keep the original phase and compressed diagonal. The surviving left vector is in the smaller spectral range \(0<\mathscr H<T^{-1/2}\) before applying the original exterior maps. This uses no lower bound on the Gram matrix, and the small Gram directions still need their signed joint estimate.

A local 1024-bit Arb/Acb check using the [R269 replay](../../research/paley-269-schur-two-velocity-tests-check.py) verified (4), the norm inequality at \(\gamma_0=T^{-1/2}\), and that the additional projector preserves the finite real Schur score at \(p=53,181\). The computed \(\|V^{\mathsf T}k\|\) values were \(0.380142561087\) and \(0.483178363438\). At both inputs the only eigenvalue above \(\gamma_0\) was already outside the inherited Gram range. This finite check therefore exercises the identity and the ordering of the projectors. The uniform cutoff price is the argument above.
