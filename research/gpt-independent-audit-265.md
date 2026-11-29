# R265 independent mathematical audit

## Verdict

**Verified within the stated scope.** The study’s primary discriminator is the substitution \(W_\rho^{-1}\mapsto B_\Delta\) in the weighted inner mean. It fails at the full original debit on the genuine prime \(181\) and loses \((c_\gamma+o(1))T^{1/4}\) along the entire corrected five-cell Walsh family. The signed smooth joint comparison is an exact reduction with explicit errors. The reports give no growing genuine-prime bound for it, no growing genuine-prime obstruction, and no conclusion about the ordinary theta limit. This is an independent agent assessment of the frozen study.

## Bound dependencies and recorded timing

The mathematical baseline is the [R264 audit](gpt-independent-audit-264.md) and its [accepted scope](round-264-acceptance.json). R262/R263 supply the signed outgoing ledger, genuine centered tangent, activity and late speed, and corrected model trajectory. R264 supplies the real pencil, sharp weighted cut, terminal mean estimate, count bound and true Walsh eigenline. The hash-bound R265 supplemental calculation already contains the smooth split, the binary baseline estimate, the exact Woodbury identity and the need to test the weighted correction with the annulus. Its status at dispatch was unreviewed. The [frozen R265 study](gpt-smooth-mean-rank-correction-265.md) verifies and extends that calculation, identifies the specific one-insertion failure, proves the whole-sequence model estimate, certifies the finite prime reversal and gives the normalized small-inverse cutoff. Dropping the binary output projector in R264 and linearizing the smooth mean in R265 are distinct substitutions.

The [before snapshot](../coordination/shared-obligations/round-265-before.json) and the bound dependency assessment explicitly record that known inheritance for the sole planned study, `smooth-mean-rank-correction`, on `cand:delayed-window-negative-tail`. The snapshot’s per-call shared-ID list and `known_shared` are empty. They record no second call to compare in this batch. The preserved hold records an earlier proposal state. The [continuation record](../coordination/round-264.json) and exported mission record a subsequent decision and assignment. Unbound terminal-activation, compression and positive-resolvent alternatives are outside this audit. Their overlap and timing remain unknown from this package.

The [inflight manifest](../coordination/round-265-inflight.json), hash-bound CLI logs and matching rollout turn events give the following UTC receipts for 2026-11-29. The request and CLI observation are manifest timestamps. The task start and completion are rollout events.

| Event | UTC |
|---|---:|
| Bound before snapshot captured | 11:45:59.212002 |
| Study request | 11:46:33.490840 |
| Study CLI thread start observed | 11:46:33.812160 |
| Study task started | 11:46:35.432 |
| Study task completed | 11:54:16.340 |
| Blind assessment request | 11:54:25.269290 |
| Blind task started | 11:54:26.881 |
| Blind task completed | 11:55:28.997 |

The study thread is `01a22720-d849-7663-9c35-d9a73f94d229`. The blind thread is `01a22728-0ab1-71e0-aaac-15bee3f3dc65`. Its first task has zero tool calls in the frozen CLI and rollout records, and its CLI answer matches `blind-assessment.md` up to surrounding whitespace. The later detailed-audit turn is separate from that frozen first task. These records order this batch. The two mathematical reports alone cannot establish actual launch timing, and none of these records settles precedence beyond the bound inputs. No further call was dispatched for this audit.

## Original prime ledger and actual operators

Fix \(\eta>0\) and \(p\equiv1\pmod4\) prime. Use \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(l=a+1\), \(b=4T\), \(s=3T\), \(L=T\), \(d=b-a\), \(m=d-1\), and \(I=\{l,\ldots,b-1\}\). A primitive root \(g_*\) gives the symbol \(\chi(1-g_*^{2j})\), which vanishes exactly at zero. The two inverted arguments differ by the square \(-g_*^{-2j}\). The even real symbol gives \(K=K^\mathsf{T}\), \(K^2=P=I-J\), \(J=jj^\mathsf{T}\), \(j=\mathbf1/\sqrt n\). Both real orbits are centered and inversion-even. They start at zero and use \(y_{t+1}=(y_t+K\phi(y_t))/2\), with \(\phi_i(y)=\sqrt{y_i^2+4w_i}\). Both marked weights are one. The cold bulk weights are zero and the warm bulk weights are \(1/(nT)\).

Set \(c_t=(z_t+\phi^w(z_t))/2\), \(\theta=\eta d/\sqrt n\), and on the bulk set \(g_i=[-x_b(i)-|x_a(i)|-\sum_{t\in I}c_t(i)-\theta]_+\), with \(g_0=0\). Use \(H=\|g\|\) and \(v=g/H\) at positive \(H\), else \(v=0\). Let \(w=Pv\) and \(\delta_t=x_{t+1}-x_t\). Direct pairing and telescoping give
$$
\begin{aligned}
D&=\theta\|v\|_1,\qquad C_v=\sum_{t\in I}\langle c_t,v\rangle,\qquad
Z=D+C_v+\langle x_l+|x_a|,v\rangle,\\
E_v&=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle
    =\langle x_b-x_l-m\delta_b,v\rangle,\\
H&=-m\langle\delta_b,w\rangle-Z-E_v .
\end{aligned}
$$
The threshold has \(d\) units and the warm sum has \(m\) terms. The prefix uses \(x_l=x_a+\delta_a\), so \(Z\ge-\|\delta_a\|\), and \(E_v<0\) adds to the excess. The outgoing step is \(x_{b+1}-x_b\). All paired quantities vanish at \(H=0\). The inherited same-threshold first charged tail is \(H=o(T^{1/4})\).

The receiver is terminal-negative on its support. Use the actual terminal bulk signs, minus on ties by inversion atom, and the actual marked slope \(M(0)=x_b(0)/\sqrt{4+x_b(0)^2}\). In the binary comparison \(D_b\) uses those bulk signs and \(D_b(0)=+1\). In counting inner products put \(S=PMP\), \(C=KS\), \(N=I-C\), \(A=(I+C)/2\) on \(j^\perp\), and \(u=\delta_s\). The centered operators \(C,A\) contract. For \(f=\phi^0(x_b)\) define \(r_t=(\phi^0(x_t)-f-M(x_t-x_b))/2\), so \(r_b=0\). Subtracting consecutive steps gives
$$
\delta_b=A^T u+Y,\qquad
Y=\sum_{t=s}^{b-1}A^{b-1-t}K(r_{t+1}-r_t)=Y_0+Y_{\rm bulk}.
$$
The exponent is a power. The split is on the input to \(K\). The last term is \(K(r_b-r_{b-1})\) with exponent zero. Testing the drift still requires the early block \(x_s-x_l-(m-T)\delta_b\) in addition to the late block. With \(h=PMj\) and \(\mu=\langle j,f\rangle/2\ge0\), the identities \(Mf=x_b\) and \(Kf=x_b+2\delta_b\) give
$$
\delta_b=N^*Kf/2-\mu h,\qquad
\mu^2=1-\langle x_b,\delta_b\rangle-\|\delta_b\|^2.
$$
These hold at bulk ties and at the true smooth mark. In full-space matrix computations the zero extensions are \(N=P-C\) and \(A=(P+C)/2\). They act as the stated centered operators.

## Actual smooth cut and activity

On \(j^\perp\), \(\Lambda=(K-S)K(K-S)=KN^2=\Lambda^\mathsf T\), \(N^2=K\Lambda\), and \((N^*)^2=\Lambda K\). Write \(L_t=k_t(\Lambda)\), \(k_t(x)=t^2/(x^2+t^2)\), \(\widehat L_t=KL_tK\), \(g_t(x)=x/(x^2+t^2)\). The two complement factorizations are \(I-\widehat L_t=N^2g_t(\Lambda)K\) and \(I-L_t=(N^*)^2Kg_t(\Lambda)\). Split the input complement first. The remaining output error pairs \(N^2A^T\widehat L_tu\) against \(Kg_t(\Lambda)w'\). Only \(N^2\) commutes through the power. The sum of the absolute first differences of the zero-extended binomial coefficients \(p_r(i)=2^{-r}\binom ri\) is \(2\max p_r\), including both endpoints. With \(r=\lfloor T/2\rfloor\) and \(T-r\) this bounds \(\|N^2 A^T\|\) by \(4\max p_r\max p_{T-r}=O(T^{-1})\). Since \(\|g_t\|=1/(2t)\), the two errors cost at most \(\|N^2A^T\|\|u\|\|w'\|/t\) before multiplication by \(m\).

Set \(G=\log(2+T)\), \(\tau=G/\sqrt T\), \(w'=(I-L_\rho)w\), and
$$
\begin{aligned}
\mathcal A&=-m\langle A^T\widehat L_\tau u,L_\tau w'\rangle,\\
\mathcal Y&=-m\langle Y,w'\rangle,\qquad M_{\rm true}=m\mu\langle h,L_\rho w\rangle,\\
e_{\rm out}&=-m\langle A^T u,w'\rangle-\mathcal A,\qquad
e_{\rm in}=-\tfrac m2\langle Kf,NL_\rho w\rangle .
\end{aligned}
$$
The exact smooth response is
$$
H=\mathcal A+M_{\rm true}+\mathcal Y-Z-E_v+e_{\rm out}+e_{\rm in}.
$$
The output weight is \(L_\tau(I-L_\rho)\), with smooth tails. The sharp analogue uses \(E_\tau-E_\rho\) and \(F_\tau=KE_\tau K\). The actual power stays in both formulas. The late speed \(\|\delta_b\|\le\|u\|\ll T^{-1/4}\) yields \(|e_{\rm out}|\ll T^{1/4}/G\). With \(J_T=\{i:0\le i\le T,\ |i-T/2|\le\sqrt{T\log T}\}\), the central sum replaces \(A^T\) by \(\sum_{i\in J_T}p_T(i)C^i\) between the same endpoints. The centered binomial moment \(\cosh(t/2)^T\le e^{Tt^2/8}\) gives excluded probability at most \(2T^{-2}\) and multiplied cost \(O(T^{-5/4})\). Call the resulting score \(\mathcal A_c\).

For \(z=L_\rho y\), \(\|z\|\le\|y\|\), \(\|N^2z\|\le(\rho/2)\|y\|\). The telescoping identities for \(I-C^k\) give \(\|Nz\|\le 2\|z\|/k+(k-1)\|N^2z\|/2\). At \(k=\lceil\rho^{-1/2}\rceil\), \(0<\rho\le1\), the bound is \(O(\sqrt\rho)\|y\|\). The genuine loss
$$
\|z\|^2-\|Cz\|^2=2\langle Nz,z\rangle-\|Nz\|^2
=|\langle h,z\rangle|^2+(1-M(0)^2)|z(0)|^2
$$
gives \(\|L_\rho h\|\ll\rho^{1/4}\). The same proof works for \(E_\rho\) with \(\|N^2E_\rho\|\le\rho\). On the exact nullspace take \(k\to\infty\), giving both \(Nz=0\) and zero mean pairing, hence zero actual outgoing pairing.

| Energy \(E_b=\|x_b\|^2\) | \(\mu\) | \(\rho\) | \(\rho_0\) |
|---|---:|---:|---:|
| \(E_b\asymp\sqrt T\) | \(O(1)\) | \(T^{-2}G^{-2}\) | \(T^{-3}G^{-4}\) |
| \(\sqrt T\ll E_b\le8T\) | \(O(T^{1/8})\) | \(T^{-5/2}G^{-2}\) | \(T^{-7/2}G^{-4}\) |

At radius \(r\), the remainder is \(O(m\sqrt{E_b+4}\sqrt r)\) and the mean is \(O(m\mu r^{1/4})\). Thus \(\rho\) pays the inner remainder and \(\rho_0\) pays the complete tiny outgoing term at \(O(T^{1/4}/G)\). At critical energy any \(r=o(T^{-3})\) also pays the tiny term at \(o(T^{1/4})\). At \(E_b=o(\sqrt T)\), \(H\le\sqrt{E_b}\) suffices.

These are all-visit identities. The first subclass has honest empty visits, critical energy and the applicable activity payment. Honest empty visits mean no strictly positive cold height on the hinge support at times \(I\). They give the inherited first rectangle with actual signed prefix, zero honest affine defect and \(O(1+G^2)\) static Abel costs. Other donors may switch. Visiting histories retain the second rectangle, temporal costs, signed affine correction and actual prefix under their inherited obligations. A norm price \(m\|Y\|=o(T^{1/4})\), for example via total residual variation \(o(T^{-3/4})\), pays either complement. A scalar price on the smooth complementary receiver suffices for this formula. A whole-receiver price can permit cancellation between inner and outer activity. A sharp-only complementary price pays the sharp ledger. Keep each unpaid stream signed. In particular the inherited \(O_\eta(T^{-1/2}\sqrt{E_b})\) direct marked-column estimate is for the original unsmoothed receiver and needs separate justification on the complement. Transfer of the true inner test to a homogeneous power costs the tested inner activity. Neither empty visits nor the cut supplies the needed payment uniformly on primes.

## Binary baseline and finite-rank correction

On the full space let \(Q=K+J\), \(\Lambda_0=Q-2D_b+D_bQD_b\) and let \(\Lambda\) be the zero extension. The binary mixed blocks vanish. The positive block is \(2(Q_{++}-I_{++})\preceq0\). The negative block is \(4P_-(\Pi_++J)P_-\succeq0\), where \(\Pi_+=(P+K)/2\). It contains the uncentered \(v\) and excludes the mark. For \(z=k_\rho(\Lambda_0)v\), the projection \(\Pi_++J\) contains \(j\) in its range, so
$$
|\langle j,z\rangle|^2\le \tfrac14\langle z,\Lambda_0 z\rangle
\le\tfrac14\sup_{x\ge0}x\,k_\rho(x)^2\,\|v\|^2
=\tfrac{9\rho}{64\sqrt3}\|v\|^2 .
$$
On this block \(h=-(1+\langle j,Mj\rangle)j\) coordinatewise. Thus \(|M_0|=|m\mu\langle h,k_\rho(\Lambda_0)v\rangle|\ll m\mu\sqrt\rho\), giving \(O(G^{-1})\) and \(O(T^{-1/8}G^{-1})\) on the two branches. The sharp binary interval uses the same argument with \(x\le\rho\). For the genuine filter the \(j\) component of \(v\) pairs to zero with \(h\).

The inherited rank bound \(r=\operatorname{rank}\Delta\le11\), \(\Delta=\Lambda-\Lambda_0\), follows by telescoping the product at costs \(3+1+3\) and the linear terms at \(3+1\). This gives half-line count discrepancy at most 11 and bounded-interval discrepancy at most 22 in full space. For a separate check of the inverse, the following direct range inclusion also follows from the same formulas. Put \(E=S-D_b\), and \(\mathcal D=\operatorname{span}(j,e_0,Mj)\). Then \(\operatorname{ran}E\subseteq\mathcal D\), \(D_b j\in\mathcal D\), and
$$
\Delta=-J-2E+EKD_b+D_bKE+EKE-D_bJD_b .
$$
Thus \(\operatorname{ran}\Delta\subseteq\mathcal D+D_bK\mathcal D\), of dimension at most five because \(Kj=0\). The independent finite calculation below uses this spanning set. A rank or count estimate alone gives no signed endpoint weights.

Choose real orthonormal \(X\) spanning \(\operatorname{ran}\Delta\) for \(r>0\). Let \(B_\Delta=X^\mathsf T\Delta X\), \(R_0=(\Lambda_0-i\rho I)^{-1}\), \(W_\rho=B_\Delta^{-1}+X^\mathsf TR_0X\). The imaginary part \(\operatorname{Im}W_\rho=\rho X^\mathsf TR_0^*R_0X>0\) proves invertibility. The exact correction and the tested substitute are
$$
\begin{aligned}
M_{\rm true}&=M_0-m\mu\rho\,\operatorname{Im}
 [h^\mathsf TR_0XW_\rho^{-1}X^\mathsf TR_0v],\\
M_1&=M_0-m\mu\rho\,\operatorname{Im}
 [h^\mathsf TR_0\Delta R_0v].
\end{aligned}
$$
The minus comes from the resolvent identity, and the factor \(\rho\) from \(k_\rho(x)=\rho\,\operatorname{Im}(x-i\rho)^{-1}\). Both exterior contractions use ordinary transpose. The adjoint belongs in the positivity argument. At rank zero the correction is zero. Differentiating the filter along \(\Lambda_0+t\Delta\) at zero gives the second expression as its linear Taylor value at one. This keeps the full perturbation and all its cross-entries. In the finite comparison all other signed scores, including both exact remainders, stay in place.

## Independent discriminator checks

**Finite primes.** Both exact-input replays match their frozen data. The new independent check uses modular square membership and a complex inverse DFT for the real kernel, then real filter solves and the derivative of a real matrix inverse. It checks the marked and bulk activity separately and the column-space Woodbury correction against the direct solve. The two rows at \(\eta=119/1000\) are honest empty visits with strictly negative cold heights on the support throughout \(I\). Scores below are unnormalized.

| \(p\) | \(T\) | \(H\) | \(M_{\rm true}\) | \(M_0\) | \(M_1\) | \(H+M_1-M_{\rm true}\) |
|---:|---:|---:|---:|---:|---:|---:|
| 53 | 3 | 0.28643571 | −0.01404804 | −0.00289903 | +0.31339367 | +0.61387742 |
| 181 | 5 | 0.00200637 | −0.00627793 | −0.00115279 | −0.52174829 | −0.51346399 |

At \(181\), \(\mathcal A=+0.05308630\), \(\mathcal Y=+0.01789325\), \(e_{\rm out}=-0.04652286\), \(e_{\rm in}=+0.00280337\), \(Z+E_v=0.01897576\). The prefix and \(E_v\) there are each negative. The second row reverses the full decision. The first row reverses the mean alone, so the approximation error takes both signs. The study’s floating QR only proposes columns. The outward residual and the price \(m\mu\|h\|\|v\|\,\|\Delta-\widetilde\Delta\|_{\rm F}/\rho<10^{-45}\) certify that reconstruction, via the two resolvent norm bounds \(1/\rho\) and the prefactor \(\rho\). Inherited R264 outward rows at \(97,389\), at \(\eta=1/200\), instead establish opposite signs of the **sharp true** mean. The R265 threshold and primes were selected after floating exploration. These are finite counterexamples to the specified finite claims.

**Whole Walsh sequence.** Use the inherited corrected zero-start five-cell orbit with \(q=2^k\), \(n=2q^2\), \(0<\eta<\gamma=\sqrt2-1\), and \(c_y=4\,2^{-1/4}y\). The counting-coordinate sizes are \(1,q-1,q,q^2-q,q^2-q\). The inherited estimates give critical energy, the eventual \(A'\) receiver, empty visits, \(\|u\|=O(q^{-1/2})\), \(m\|Y\|=o(T^{1/4})\), \(E_v=o(T^{1/4})\), \(Z/T^{1/4}\to c_\eta\) and \(-m\langle\delta_b,w\rangle/T^{1/4}\to c_\gamma\). The centered pencil’s limiting \(N\) in the basis from the report is \(\operatorname{diag}(1,0,2,1)\). The true low line tends to the receiver. The forms of \(I+K\) and \(I+S\) on normalized \(Pv\) are \(O(q^{-1})\), their applied norms are \(O(q^{-1/2})\), and the complementary \(N\)-block stays invertible. The scalar Schur complement gives \(|\det N|=O(q^{-1})\), hence \(|\lambda_*|=O(q^{-2})\) by the squared determinant identity. The tiny-line outgoing bound would force zero normalized outgoing score on any subsequence \(|\lambda_*|=o(T^{-3})\). Hence \(|\lambda_*|\asymp T^{-3}\). The smooth multiplier on this line tends to one at the critical \(\rho\) and is \(O(\rho^2)\) on the other centered lines. This gives \(M_{\rm true}/T^{1/4}\to c_\gamma\) and \(\mathcal A=o(T^{1/4})\).

For the binary calculation write \(Q=I-2RR^\mathsf T\) on the five cells using the two negative columns from the inherited construction. On \((0,E_+)\) the first-column entries are \(q^{-1/2}(1+O(q^{-1}))\) and \(-(1+O(q^{-1}))/(2\sqrt q)\). The second-column entries are \(\sqrt{1-1/q}/\sqrt2\) and \(-1/2\). The determinant is \(-(1-1/\sqrt2)/(2\sqrt q)+O(q^{-3/2})\) and the larger singular value tends to \(\sqrt3/2\). The complementary Gram matrices sum to identity. Thus the two sign blocks have paired eigenvalues \(\mp4s^2\) for each singular value \(s\) of the positive-coordinate restriction, and the negative block has one extra eigenvalue \(4\). In particular the two small eigenvalues are exactly \(-a_q,+a_q\) with \(a_q\asymp q^{-1}\).

The first insertion acts on a binary spectral block \((\lambda,\nu)\) with multiplier
$$
k_\rho[\lambda,\nu]
=-\frac{\rho^2(\lambda+\nu)}
 {(\lambda^2+\rho^2)(\nu^2+\rho^2)} ,
$$
including the diagonal derivative. It vanishes exactly between opposite small lines. The diagonal at \(-a_q\) has zero input because \(v\) is in the negative coordinate block. For a unit \(t\) at \(+a_q\), \(\|(Q+I)t\|^2=a_q\), \(|j^\mathsf Tt|\le\sqrt{a_q}/2\), and \(St=-Pt-(j^\mathsf Tt)PMj\). Thus \(\|(K-S)t\|=O(\sqrt{a_q})\) and \(|t^\mathsf T\Delta t|=O(a_q)\) by the genuine pencil factorization. This diagonal contribution is \(O((\rho/a_q)^2)\). Small-to-large blocks have the same bound by the spectral gap, and large-to-large blocks are \(O(\rho^2)\). Together with the binary filter norm \(O((\rho/a_q)^2)\) on these cells and \(m/T^{1/4}\asymp\sqrt q\), this yields
$$
|M_1|/T^{1/4}\ll\sqrt q(\rho q)^2\ll q^{-1/6}G^{-4},
\qquad (M_{\rm true}-M_1)/T^{1/4}\longrightarrow c_\gamma .
$$
The true normalized excess tends to \(c_\gamma-c_\eta>0\) and the substituted one to \(-c_\eta<0\) with the same original ledger. This is an analytic whole-sequence proof conditional on the inherited model trajectory results. The independent finite Walsh computations check the transported floors, scores and spectral mechanism at three inputs. All scores here are divided by \(T^{1/4}\).

| \(q\) | True mean | One-insertion mean | Actual excess | Substituted excess |
|---:|---:|---:|---:|---:|
| 256 | 1.25223592 | 0.00315141 | 0.99671911 | −0.25236540 |
| 4096 | 1.33855246 | 0.00011779 | 1.03455945 | −0.30387521 |
| 65536 | 1.37065234 | 0.00000627 | 1.04734785 | −0.32329822 |

This family supplies a reflection-model obstruction. It gives no prime or square-Paley sequence, larger-energy obstruction, statement about every finite resolvent order, or test at the coarser outer radius.

## Ranked next test

On honest empty visits, critical energy, fixed \(\eta\), and a norm or smooth-complement scalar payment, use the same actual annulus and compare it jointly with the signed exact correction. Define \(V=\operatorname{Im}(X^\mathsf TR_0X)\), \(U=\sqrt\rho\,R_0XV^{-1/2}\), and \(B=V^{-1/2}\operatorname{Re}(W_\rho)V^{-1/2}\). Then \(U^*U=I\) and \(W_\rho=V^{1/2}(B+iI)V^{1/2}\). With \(b_*=T^{3/4}G\) and \(P_*=\mathbf1_{[-b_*,b_*]}(B)\), the discarded term has absolute value at most \(m\mu\|h\|\|v\|/b_*=O(T^{1/4}/G)\). Both factors \(U\) account for the prefactor \(\rho\) and \(\|U^\mathsf T\|=1\). Rank zero means zero correction. The test is
$$
\mathcal A_c-m\mu\,\operatorname{Im}
 \big[h^\mathsf TU(B+iI)^{-1}P_*U^\mathsf Tv\big]
 \le Z+E_v+o(T^{1/4}) .
$$
A uniform upper bound for fixed \(\eta\) settles the first charged tail on the qualifying subclass. A positive normalized limsup of this excess violates it there. The cutoff alone may keep every direction and gives no bound on their joint prime weights. Without payment, add the entire signed \(\mathcal Y\) on the left. Under only the original sharp-complement premise, use the central sum with \(F_\tau,E_\tau-E_\rho\) and the signed \(m\mu\langle h,(E_\rho-E_{\rho_0})w\rangle\). Both ledgers recover the same \(H\) within their respective errors with the relevant activity restored. For the growing-energy branch use its separate radii and keep the exact mean, or raise the normalized cutoff to \(T^{7/8}G\) for the same discarded-term bound from \(\mu=O(T^{1/8})\). There is no growing-energy domination result. This test is ranked without dispatch.

## Replay

Run from the isolate root. The following commands use Python 3.12.11 with NumPy 2.3.5, SciPy 1.16.3 and python-flint 0.9.0. All commands run without writing replay files.

~~~sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 audit-265.md
/Users/lyuyuwei/Paley/.venv/bin/python -B - <<'PY'
from pathlib import Path
import re

audit = Path("audit-265.md")
blocks = re.findall(r"^~~~python\n(.*?)^~~~$", audit.read_text(encoding="utf-8"),
                    flags=re.MULTILINE | re.DOTALL)
assert len(blocks) == 3
for number, block in enumerate(blocks, 1):
    exec(compile(block, f"{audit}:block-{number}", "exec"), {"__name__": "__main__"})
PY
~~~


### Frozen sources, launch receipts and numerical commands

The numerical replays compare stdout byte for byte. The R265 and inherited R264 Arb runs are exact-input finite enclosures. The inherited R264 binary64 rows are diagnostics.

~~~python
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import flint
import numpy
import scipy

PYTHON = "/Users/lyuyuwei/Paley/.venv/bin/python"
assert sys.executable == PYTHON
assert (numpy.__version__, scipy.__version__, flint.__version__) == ("2.3.5","1.16.3","0.9.0")

def bind(ref):
    path = Path(ref["path"])
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == ref["sha256"], path
    return raw

def refs(obj):
    if isinstance(obj, dict):
        if {"path", "sha256"} <= obj.keys():
            yield obj
        else:
            for child in obj.values():
                yield from refs(child)
    elif isinstance(obj, list):
        for child in obj:
            yield from refs(child)

manifest = json.loads(Path("coordination/round-265-inflight.json").read_bytes())
for ref in refs(manifest):
    bind(ref)
study = manifest["lanes"][0]
review = manifest["independent_review"]
blind = review["blind_stage"]
mission = bind(study["mission"]).decode("utf-8")
for path, digest in re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission, re.M):
    bind({"path": path, "sha256": digest})
accepted = json.loads(bind(manifest["accepted_checkpoint"]))
bind({"path": accepted["previous"], "sha256": accepted["previous_sha256"]})
for path, digest in accepted["proof_and_code_sha256"].items():
    if Path(path).is_file():
        bind({"path": path, "sha256": digest})

before = json.loads(bind(manifest["shared_obligations_before"]))
dep = json.loads(bind(manifest["pre_dispatch_dependency_assessment"]))
assert json.loads(bind(manifest["preserved_hold"]))["decision"] == "hold"
assert json.loads(bind(manifest["coordinator"]))["decision"] == "continue"
assert before["coordinator_sha256"] == manifest["coordinator"]["sha256"]
assert before["call_ids"] == [study["call_id"]] and before["comparison"] == dep["comparison"]
assert before["known_shared"] == [] and before["candidate_ids_by_call"][study["call_id"]] == []

def moment(stamp):
    return datetime.fromisoformat(stamp)

def epoch(stage, key):
    return datetime.fromtimestamp(stage[key], timezone.utc)

def first_turn(stage, thread, event_ref):
    assert stage["events_local"] == event_ref["path"]
    cli = [json.loads(line) for line in bind(event_ref).splitlines()]
    assert [e["thread_id"] for e in cli if e["type"] == "thread.started"] == [thread]
    answers = [e["item"]["text"] for e in cli if e["type"] == "item.completed"
               and e["item"]["type"] == "agent_message"]
    turn = []
    session = None
    with Path(stage["rollout_local"]).open(encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            kind, payload = row["type"], row.get("payload",{})
            action = payload.get("type")
            if kind == "session_meta":
                session = payload["id"]
            if (kind, action) == ("event_msg","task_started"):
                assert not turn
                start, turn_id = row["timestamp"], payload["turn_id"]
                turn.append((kind, action))
            elif turn:
                turn.append((kind, action))
                if (kind, action) == ("event_msg","task_complete"):
                    assert payload["turn_id"] == turn_id and session == thread
                    return start, row["timestamp"], turn, cli, answers
    raise AssertionError("First task completion event missing")

start, done, _, _, delivery = first_turn(study, study["execution"], study["final_events"])
start_blind, done_blind, turn, cli, answer = first_turn(
    blind, review["codex_thread_id"], blind["events"])
assert (start, done) == (study["actual_started_utc"], study["actual_completed_utc"])
assert (start_blind, done_blind) == (blind["started_utc"], blind["completed_utc"])
assert moment(before["captured_at_utc"]) < epoch(study, "requested_utc_epoch")
assert epoch(study, "requested_utc_epoch") < epoch(study, "thread_started_observed_utc_epoch")
assert epoch(study, "thread_started_observed_utc_epoch") < moment(start) < moment(done)
assert (moment(done) < epoch(blind,"requested_utc_epoch")
        < epoch(blind,"thread_started_observed_utc_epoch")
        < moment(start_blind) < moment(done_blind))
assert all(ref["sha256"] in delivery[-1] for ref in [study["report"], *study["output_artifacts"]])
assert all(not (kind == "response_item" and "call" in (action or "")) for kind, action in turn)
assert all(e.get("item",{}).get("type") in (None,"reasoning","agent_message","error")
           for e in cli)
assert answer[-1].strip() == bind(blind["frozen_prefix"]).decode("utf-8").strip()

env = dict(os.environ, OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
pairs = (
    ("paley-265-smooth-mean-rank-correction-check.py",
     "paley-265-smooth-mean-rank-correction-prime.jsonl"),
    ("paley-264-real-pencil-binomial-cut-check.py",
     "paley-264-real-pencil-binomial-cut-check.jsonl"),
    ("paley-264-real-pencil-binomial-cut-prime.py",
     "paley-264-real-pencil-binomial-cut-prime.jsonl"),
)
for script, data in pairs:
    got = subprocess.check_output([PYTHON, "-B", f"research/{script}"], env=env)
    assert got == Path("research", data).read_bytes(), data
print("Bound digests, recorded first turns and three byte-for-byte numerical replays verified.")
~~~

### Independent finite-prime enclosures and Walsh diagnostics

The prime check uses 512-bit Arb. Each asserted algebraic residual contains zero with absolute upper bound \(10^{-40}\). Each independent score radius is below \(10^{-40}\) and its interval must overlap its frozen decimal enclosure. The Walsh computations are binary64 diagnostics at three inputs, with \(3\times10^{-9}\) absolute tolerance on the score identities, zero relative tolerance, and the explicit spectral bands below.

~~~python
import json
from math import comb, isqrt, log, sqrt
from pathlib import Path

from flint import acb, acb_mat, arb, arb_mat, ctx
import numpy as np

ctx.prec = 512
tol = arb("1e-40")

def ceil_cube(n):
    return next(t for t in range(1,n+1) if t**3 >= n)

def column(values):
    return arb_mat([[x] for x in values])

def diag(values):
    return arb_mat([[x if i==k else 0 for k in range(len(values))]
                    for i,x in enumerate(values)])

def dot(x,y):
    return (x.transpose()*y)[0,0]

def zero_check(x):
    values = x.entries() if isinstance(x,arb_mat) else [x]
    assert all(v.contains(0) and abs(v)<tol for v in values)

def sign(x):
    if x>0:
        return 1
    assert x<0 or x.is_zero(), x
    return -1

def prime_check(row):
    p = row["p"]
    assert p%4==1 and all(p%k for k in range(2,isqrt(p)+1))
    n = (p-1)//2
    T = ceil_cube(n)
    a,s,b = isqrt(T),3*T,4*T
    l,d,m = a+1,b-a,b-a-1
    gen = next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)})==p-1)
    squares = {k*k%p for k in range(1,p)}
    symbol = [0]+[1 if (1-pow(gen,2*k,p))%p in squares else -1 for k in range(1,n)]
    assert symbol[1:]==symbol[:0:-1]
    coeff = acb.dft([acb(t) for t in symbol],inverse=True)
    assert all(c.imag.contains(0) and abs(c.imag)<tol for c in coeff)
    K = arb_mat([[coeff[(i-k)%n].real for k in range(n)] for i in range(n)])
    eye = diag([1]*n)
    e = column([1]+[0]*(n-1))
    j = column([1/arb(n).sqrt()]*n)
    J = j*j.transpose()
    P = eye-J
    zero_check(K-K.transpose())
    zero_check(K*K-P)
    zero_check(K*j)

    zero = column([0]*n)
    x,z,phi,occ = [zero],[zero],[],zero
    for t in range(b+1):
        state = x[t].entries()
        phi.append(column([(state[0]**2+4).sqrt(),*map(abs,state[1:])]))
        x.append((x[t]+K*phi[t])/2)
        if t<b:
            warm = column((height**2+width).sqrt() for height,width in
                          zip(z[t].entries(),[4]+[arb(4)/(n*T)]*(n-1),strict=True))
            if t>=l:
                occ += (z[t]+warm)/2
            z.append((z[t]+K*warm)/2)
    for state in x+z:
        zero_check(dot(j,state))
        zero_check(state-column([state[(-k)%n,0] for k in range(n)]))

    theta = arb(119)*d/(1000*arb(n).sqrt())
    raw = [-x[b][i,0]-abs(x[a][i,0])-occ[i,0]-theta for i in range(1,n)]
    hinge = column([0]+[r if sign(r)>0 else 0 for r in raw])
    H = dot(hinge,hinge).sqrt()
    v = hinge/H
    support = [i for i in range(1,n) if hinge[i,0]>0]
    assert (gen,T,support)==(row["generator"],row["T"],row["support"])
    assert all(x[t][i,0]<0 for t in range(l,b+1) for i in support)
    f = phi[b]
    signs = [sign(y) for y in x[b].entries()[1:]]
    assert signs==signs[::-1]
    slope = x[b][0,0]/f[0,0]
    assert abs(slope)<1
    M,Db = diag([slope]+signs),diag([1]+signs)
    zero_check(M*f-x[b])
    w = P*v
    h,mu = P*M*j,dot(j,f)/2
    S,Q = P*M*P,K+J
    C = K*S
    A,N = (P+C)/2,P-C
    power = A**T
    true = (K-S)*K*(K-S)
    binary = Q-2*Db+Db*Q*Db
    delta = true-binary
    zero_check(true-K*N*N)
    Pe = P*e
    zero_check(P-C.transpose()*C-h*h.transpose()-(1-slope**2)*Pe*Pe.transpose())
    vel = [q-r for r,q in zip(x[:-1],x[1:],strict=True)]
    u,outgoing = vel[s],vel[b]
    zero_check(outgoing-N.transpose()*K*f/2+mu*h)
    zero_check(mu**2-1+dot(x[b],outgoing)+dot(outgoing,outgoing))
    D = theta*sum(v.entries())
    Cv = dot(occ,v)
    prefix = dot(x[l]+column(map(abs,x[a].entries())),v)
    Z = D+Cv+prefix
    drift = dot(x[b]-x[l]-m*outgoing,v)
    zero_check(drift-sum(dot(vel[t]-outgoing,v) for t in range(l,b)))
    zero_check(H+m*dot(outgoing,w)+Z+drift)
    residual = [(phi[t]-f-M*(x[t]-x[b]))/2 for t in range(s,b+1)]
    marked,bulk = zero,zero
    for t in range(T):
        difference = residual[t+1]-residual[t]
        root = difference[0,0]*e
        weight = A**(T-1-t)
        marked += weight*K*root
        bulk += weight*K*(difference-root)
    zero_check(outgoing-power*u-marked-bulk)

    def smooth(matrix,radius,rhs):
        return (matrix*matrix+radius**2*eye).solve(radius**2*rhs)

    G = arb(T+2).log()
    rho,tau = (T*G)**(-2),G/arb(T).sqrt()
    low = smooth(true,rho,w)
    complement = w-low
    left,right = K*smooth(true,tau,K*u),smooth(true,tau,complement)
    ann = -m*dot(power*left,right)
    activity = -m*(dot(marked,complement)+dot(bulk,complement))
    eo = -m*dot(power*u,complement)-ann
    ei = -m*dot(K*f,N*low)/2
    exact = m*mu*dot(h,low)
    zero_check(-m*dot(outgoing,low)-exact-ei)
    zero_check(ann+activity+exact+eo+ei-Z-drift-H)

    half = T//2
    bound = arb(4*comb(half,half//2)*comb(T-half,(T-half)//2))/2**T
    norm_product = (dot(u,u)*dot(complement,complement)).sqrt()
    assert abs(eo)<m*bound*norm_product/tau+tol
    uncut,central,step,omitted = zero,zero,left,arb(0)
    cutoff = (T*arb(T).log()).sqrt()
    for i in range(T+1):
        weight = arb(comb(T,i))/2**T
        uncut += weight*step
        distance = abs(arb(i)-arb(T)/2)
        if distance<cutoff:
            central += weight*step
        else:
            assert distance>cutoff
            omitted += weight
        step = C*step
    zero_check(uncut-power*left)
    assert omitted<=arb(2)/T**2 and abs(ann+m*dot(central,right))<2*m*norm_product/T**2+tol

    den = binary*binary+rho**2*eye
    base = m*mu*rho**2*dot(h,den.solve(v))
    derivative = -rho**2*den.solve((binary*delta+delta*binary)*den.solve(v))
    insertion = m*mu*dot(h,derivative)
    first = base+insertion
    columns = [j,e,M*j,Db*K*e,Db*K*M*j]
    X = arb_mat([[y[i,0] for y in columns] for i in range(n)])
    xt = X.transpose()
    gi = (xt*X).inv()
    coefficient = gi*xt*delta*X*gi
    zero_check(delta-X*coefficient*xt)
    assert not coefficient.det().contains(0)
    shift = acb_mat(binary)-acb(0,rho)*acb_mat(eye)
    cxt,cc = acb_mat(xt),acb_mat(coefficient)
    rx,rv = shift.solve(acb_mat(X)),shift.solve(acb_mat(v))
    local = acb_mat(diag([1]*5))+cc*cxt*rx
    update = rx*local.solve(cc*cxt*rv)
    woodbury = base-m*mu*rho*dot(acb_mat(h),update).imag
    zero_check(woodbury-exact)
    sub = ann+activity+first+eo+ei-Z-drift
    zero_check(sub-H-first+exact)
    scores = dict(H=H,D=D,C_v=Cv,prefix=prefix,Z=Z,E_v=drift,energy=dot(x[b],x[b]),
                  smooth_annulus=ann,smooth_complementary_activity=activity,
                  outer_error=eo,inner_error=ei,exact_mean=exact,baseline=base,
                  insertion=insertion,first_order_mean=first,woodbury_mean=woodbury,
                  substituted_excess=sub)
    for name,value in scores.items():
        assert value.rad()<tol and value.overlaps(arb(row["intervals"][name])),(name,value)
    assert exact<0
    if p==53:
        assert H>0 and first>0 and sub>0
    else:
        assert p==181 and H>arb(".002") and sub<arb("-.51")
    print("Independent Arb prime",p,H.str(9),sub.str(9))

path = Path("research/paley-265-smooth-mean-rank-correction-prime.jsonl")
for line in path.read_text(encoding="utf-8").splitlines():
    prime_check(json.loads(line))


def model(q):
    n = 2*q*q
    T = ceil_cube(n)
    a,s,b = isqrt(T),3*T,4*T
    l,d,m = a+1,b-a,b-a-1
    eye = np.eye(5)
    sizes = np.sqrt([1,q-1,q,q*q-q,q*q-q])
    j = sizes/sqrt(n)
    J = np.outer(j,j)
    P = eye-J
    e = eye[0]
    raw = sizes*np.array([1.,1.,0.,0.,0.])
    c = P@raw
    c /= np.linalg.norm(c)
    root = e-raw/q
    root /= np.linalg.norm(root)
    contrast = (eye[3]-eye[4])/sqrt(2)
    R = np.column_stack((c,(root-contrast)/sqrt(2)))
    K = P-2*R@R.T
    np.testing.assert_allclose(K@K,P,atol=2e-14,rtol=0)
    x,phi,warm,occ = [np.zeros(5)],[],np.zeros(5),np.zeros(5)
    widths = 2*sizes/sqrt(n*T)
    widths[0] = 2.
    for at in range(b+1):
        phi.append(np.hypot(x[-1],2*e))
        x.append((x[-1]+K@phi[-1])/2)
        if at<b:
            f_warm = np.hypot(warm,widths)
            if at>=l:
                occ += np.where(warm<0,widths**2/(2*(f_warm-warm)),(warm+f_warm)/2)
            warm = (warm+K@f_warm)/2
    theta = .1*d/sqrt(n)
    hinge = np.maximum(-x[b]-np.abs(x[a])-occ-theta*sizes,0.)
    hinge[0] = 0.
    assert np.array_equal(hinge>0,[False,True,False,False,False])
    assert all(value[1]<0 for value in x[l:b])
    H = np.linalg.norm(hinge)
    v = hinge/H
    w = P@v
    vel = np.diff(np.asarray(x),axis=0)
    u,outgoing = vel[s],vel[b]
    Z = theta*(sizes@v)+(occ+x[l]+np.abs(x[a]))@v
    drift = (x[b]-x[l]-m*outgoing)@v
    signs = np.r_[1.,np.where(x[b][1:]>0,1.,-1.)]
    assert np.array_equal(signs,[1.,-1.,-1.,1.,-1.])
    slope = signs.copy()
    slope[0] = x[b][0]/phi[b][0]
    S = P@np.diag(slope)@P
    C = K@S
    A,N = (P+C)/2,P-C
    power = np.linalg.matrix_power(A,T)
    residual = (np.asarray(phi[s:b+1])-phi[b]-(np.asarray(x[s:b+1])-x[b])*slope)/2
    Y = np.zeros(5)
    for difference in np.diff(residual,axis=0):
        Y = A@Y+K@difference
    true = (K-S)@K@(K-S)
    binary = K+J-2*np.diag(signs)+signs[:,None]*(K+J)*signs
    delta = true-binary
    h,mu = P@(slope*j),j@phi[b]/2
    val,evec = np.linalg.eigh(true)
    bval,bevec = np.linalg.eigh(binary)
    pair = np.argsort(np.abs(bval))[:2]
    minus,plus = sorted(pair,key=lambda i:bval[i])
    aq = bval[plus]
    assert aq>0>bval[minus] and abs(aq+bval[minus])<2e-12
    assert abs(q*aq-4*(1-1/sqrt(2))**2/3)<.02
    t = bevec[:,plus]
    assert abs(t@delta@t)<20*aq
    assert .01<sorted(abs(val))[1]*T**3<.02
    G = log(T+2)
    rho,tau = (T*G)**(-2),G/sqrt(T)

    def smooth(radius,y):
        return evec@(radius**2/(val**2+radius**2)*(evec.T@y))

    low = smooth(rho,w)
    comp = w-low
    ann = -m*(power@(K@smooth(tau,K@u)))@smooth(tau,comp)
    activity = -m*Y@comp
    eo = -m*(power@u)@comp-ann
    ei = -m/2*(K@phi[b])@(N@low)
    exact = m*mu*(h@low)
    den = bval**2+rho**2
    divided_difference = -rho**2*(bval[:,None]+bval[None,:])/np.outer(den,den)
    spectral_delta = bevec.T@delta@bevec
    base = m*mu*(h@bevec)@(rho**2/den*(bevec.T@v))
    first = base+m*mu*(h@bevec)@(divided_difference*spectral_delta)@(bevec.T@v)
    modified = ann+activity+eo+ei+first-Z-drift
    np.testing.assert_allclose(outgoing,power@u+Y,atol=3e-9,rtol=0)
    np.testing.assert_allclose(H,ann+activity+eo+ei+exact-Z-drift,atol=3e-9,rtol=0)
    np.testing.assert_allclose(modified,H+first-exact,atol=3e-9,rtol=0)
    scale = T**.25
    assert exact/scale>1.2 and abs(first)/scale<.02
    assert H/scale>.9 and modified/scale<-.2
    print("Walsh diagnostic",q,*(f"{value/scale:.9g}" for value in (exact,first,H,modified)))

for q in (256,4096,65536):
    model(q)
~~~

### UTF-8 and math delimiters

This block parses the frozen study and this audit with Pandoc, compares parsed math spans to the delimiter pairs outside code fences, and checks brace and environment balance in each span.

~~~python
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

for name in ("research/gpt-smooth-mean-rank-correction-265.md","audit-265.md"):
    path = Path(name)
    raw = path.read_bytes()
    doc = raw.decode("utf-8","strict")
    assert doc.endswith("\n") and "\ufffd" not in doc
    assert all(ord(char)>=32 or char=="\n" for char in doc)
    assert re.search(r"^## Verdict\s*$",doc,re.M)
    parts = re.split(r"^~~~[^\n]*\n",doc,flags=re.M)
    assert len(parts)%2==1
    prose = "\n".join(parts[::2])
    ends = {"$$":"$$","$":"$",r"\(":r"\)",r"\[":r"\]"}
    kinds = {"$$":"DisplayMath","$":"InlineMath",r"\(":"InlineMath",r"\[":"DisplayMath"}
    tokens = re.findall(r"(?<!\\)\$\$|(?<!\\)\$|(?<!\\)\\(?:\(|\)|\[|\])",prose)
    expected = Counter()
    assert len(tokens)%2==0
    for left,right in zip(tokens[::2],tokens[1::2],strict=True):
        assert ends[left]==right,(name,left,right)
        expected[kinds[left]] += 1
    tree = json.loads(subprocess.check_output(
        ["pandoc","--from=markdown+tex_math_dollars+tex_math_single_backslash",
         "--to=json",str(path)]))

    def nodes(value):
        if isinstance(value,dict):
            yield value
            for child in value.values():
                yield from nodes(child)
        elif isinstance(value,list):
            for child in value:
                yield from nodes(child)

    seen = Counter()
    for node in nodes(tree["blocks"]):
        if node.get("t")!="Math":
            continue
        tag,tex = node["c"]
        seen[tag["t"]] += 1
        depth = 0
        for brace in re.findall(r"(?<!\\)[{}]",tex):
            depth += 1 if brace=="{" else -1
            assert depth>=0,tex
        assert depth==0,tex
        stack = []
        for action,environment in re.findall(r"\\(begin|end)\{([^{}]+)\}",tex):
            if action=="begin":
                stack.append(environment)
            else:
                assert stack.pop()==environment,tex
        assert not stack,tex
    assert expected==seen and seen["DisplayMath"]>0,(name,expected,seen)
    print("UTF-8 and math delimiters verified",name,dict(seen),sha256(raw).hexdigest())
~~~

