# R291 · Paying the threshold with the combined common-mark response

Independent investigator report for the exported call `signed-mark-prefix-threshold`, shared obligation `cand:delayed-window-negative-tail`.

**Result.** A single bounded terminal test on the original receivers can carry the threshold and the entire original warm price together, up to a nonnegative shortage \(O_{\varepsilon}(N_T/G)\). This uses the signed, zero-start common-mark response over the prefix and long interior. The hinge margin gives a *quadratic* shortage estimate. It is still necessary to compare the work of the actual probes with this payment. On the archived \(p=181\) illustrative timing the pooled comparison passes strictly while every row-capped comparator leaves positive prefix work. An outward interval calculation locates the failure at the prefix alone.

## Analytic hypotheses and operands

Use the class of the [R290 independent audit](gpt-independent-audit-290.md). Fix \(\eta,\varepsilon>0\), \(0<c_*\le C_*<\infty\), genuine primes \(p\equiv1\bmod4\), \(n=(p-1)/2,\ T=\lceil n^{1/3}\rceil,\ N=N_T=T^{1/4},\ G=\log(2+T)\). Put \(a_0=\lfloor\sqrt T\rfloor,\ b=4T,\ q=\lfloor a_0/G\rfloor,\ m=b-q,\ I=[a_0+1,b)\cap\mathbb Z\). Use the genuine symmetric Paley \(K\) in counting norm. Cold \(x\) and warm \(y\) start at zero and iterate \((x+K\phi(x))/2\) with \(\phi_i(x)=\sqrt{x_i^2+4w_i}\), common unit mark, respective bulk weights \(0,1/(nT)\). Write \(A_s,C_s=(\phi^0(x_s)\mp x_s)/2,\ c_s=(\phi^w(y_s)+y_s)/2,\ U=A_b-A_{a_0}\). Require \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\) and \(H=\|g\|\ge\varepsilon N\), where
\[
 g=[-x_b-|x_{a_0}|-\textstyle\sum_I c_s-\theta]_+,\qquad
 g(0)=0,\qquad \theta=\eta(b-a_0)/\sqrt n .
\]
Use \(v=g/H,\ S=\mathrm{supp}\,v,\ r_i=-x_b(i)\) on \(S\). All limits are first over qualifying primes at each sufficiently large fixed \(M\), then \(M\to\infty\).

Keep the R283 sender mask \(a\), both Schur cuts and original selector \(\nu_i=v_i/\max(g_i+\pi_i,z_i)\) on \(S\cap\{z_i>0\}\), zero elsewhere. Use \(l_k=a_0-k,\ e_k=b-k\), the inclusive original early and late blocks \(B_f=[1,\lfloor q/4\rfloor]\) and \(B_h=[\lceil3q/4\rceil,q]\) of integer lags, and
\[
 f=\mathbb E_{B_f}a(x_{l_k}-x_{e_k}),\quad t=\nu Kf,\quad
 \xi_c=(Q_--P_\Lambda)aKt .
\]
Every occurrence of \(\xi_c\) uses the full bank and the untruncated actual \(t\). Let \(\beta_i\) sum \([y_s(i)]_+\) on the original gate with \(s\in I,\ s<b-\lfloor\sqrt T/G\rfloor,\ |x_s(i)|<G^2r_i/\sqrt T\), and forward \(J\)-mean of \(|x_{s+j}(i)|<r_i/G\), \(J=\max(1,\lfloor\sqrt T/G^3\rfloor)\). Write \(V=\sum_Sv_i\beta_i,\ \Theta=\theta\|v\|_1\).

Use the original clipped-prefix and deep probes \(u_a=-N_{a_0}l_B,\ u_b=N_b l_D\), where \(N_s=\operatorname{diag}\mathbf1_{x_s<0}\). In particular \(l_B=(B/A_{a_0})Kv\) with zero quotient at zero, and \(l_D\) includes all \((1-\Gamma_R)Kv_R\) and the subtraction \( -m_0\mathbf1_X K(v\mathbf1_{r\le M\theta})\), under the deep cutoff. The complete price is \(P_M^*=\Theta+V-\langle A_{a_0},l_B\rangle+\langle A_b,l_D\rangle\), including every \(z_i\le0\) row. These last two linear terms have already entered the signed work through the probes and their audited endpoint corrections. [R283 definitions](gpt-signed-priced-donor-pairs-283.md) · [R289 work and price (5)–(7)](gpt-signed-receiver-defect-289.md)

## Analytic identity at the shared boundary

Let \(d_s=(x_s+y_s)/(\phi^0(x_s)+\phi^w(y_s))\) coordinatewise, \(L_s=(I+K\operatorname{diag}d_s)/2,\ P_{e,l}=L_{e-1}\cdots L_l\), and \(r_s^{\rm aff}=\phi^0(x_s)-d_s x_s\) coordinatewise. Thus \(x_{s+1}=L_s x_s+Kr_s^{\rm aff}/2\). Define
\[
 F_0=0,\qquad F_{s+1}=L_sF_s+
    \mathbf1_{s<m}\tfrac12 r_s^{\rm aff}(0)K e_0,\qquad 0\le s<b .
 \tag{1}
\]
This takes the actual positive intercept at each time, with the sign of its propagated kernel column. There is zero floor-change source at the common mark. Define the two terminal vectors
\[
 P=P_{b,a_0}F_{a_0},\qquad Z=Z_b=P_{b,m}Z_m,\qquad F_b=P+Z ,
 \tag{2}
\]
where \(Z_m\) is exactly the R290 interior response starting at zero at \(a_0\). Distinguish \(P\) from the transported **actual state** \(P_{b,a_0}x_{a_0}\). Their difference is the propagated bulk intercept accumulated before \(a_0\), with sign given by (1).

For the R290 matched field use
\[
 u=P_{b,m}^*u_b-\mathbb E_{B_h}P_{e_k,m}^*\xi_c,\qquad
 w=u+P_{b,m}^*h .
\]
With \(D_i^{\rm int}=[-Z_i]_+\), \(h_i=v_i\min(1,\beta_i/D_i^{\rm int})\) when \(D_i^{\rm int}>0\) on \(S\), zero otherwise. Thus \(-\langle Z,h\rangle=P_{\rm match}\) and \(V_{\rm rem}=\sum_S v_i[\beta_i-D_i^{\rm int}]_+=V-P_{\rm match}\). Set
\[
 A=W_{\rm pre},\qquad B_*=\langle Z_m,u\rangle
                =\langle Z_m,w\rangle-\langle Z,h\rangle .
\]
Here \(B_*\) denotes the signed interior work before allocating the warm price. The prefix is the original R289 work on \([0,a_0)\), including all active late probes there. Splitting the marked impulse exactly at \(a_0\) gives
\[
 \begin{aligned}
 A&=A_{\rm left}+\langle F_{a_0},P_{m,a_0}^*u\rangle,\\
 A_{\rm left}&=\langle F_{a_0},u_a\rangle+
          \mathbb E_{B_h}\langle F_{l_k},\xi_c\rangle,\\
 \langle Z_m,w\rangle
 &=\langle x_m,w\rangle-\langle x_{a_0},P_{m,a_0}^*w\rangle
     -D_{\rm bulk}^{[a_0,m)}(w).
 \end{aligned}                                                     \tag{3}
\]
Indeed each source before \(a_0\) reaches the later probes through the same \(P_{m,a_0}\); the left lag injection stops at \(l_k\). The last formula iterates the true cold recurrence on \([a_0,m)\), with \(D_{\rm bulk}\) the signed propagated off-mark intercept paired with \(w\). The boundary in (3) is exactly
\(-\langle x_{a_0},P_{m,a_0}^*u\rangle-\langle P_{b,a_0}x_{a_0},h\rangle\).
Adding the first and last lines cancels the common \(u\)-boundary up to the signed error \(\langle F_{a_0}-x_{a_0},P_{m,a_0}^*u\rangle\); the \(h\)-boundary remains. In particular the sign of \(A-\Theta\) has not been assumed.

R289's adjoint loss bounds the absolute propagated bulk work by \(O(1)\) against any unit test at any terminal time. Its marked-work square sum for a single unit test is \(O(1)\), so the last \(q\) marked samples cost \(O(\sqrt q)\) by Cauchy–Schwarz. Duality therefore gives, in counting norm,
\[
 \|x_{a_0}-F_{a_0}\|\ll1,\quad
 \|P_{b,a_0}x_{a_0}-P\|\ll1,\quad
 E:=F_b-x_b,\quad \|E\|\ll1+\sqrt q .
 \tag{4}
\]
The second bound uses contractivity. In the third, \(x_b=P_{b,a_0}x_{a_0}+Z+E_b^{290}\), with \(E_b^{290}\) the actual interior/suffix bulk and suffix mark from R290 (4). The exact signed error is \(E=P_{b,a_0}(F_{a_0}-x_{a_0})-E_b^{290}\). Thus (4) keeps the actual transported prefix even if its norm is of order \(N\). [R289 adjoint audit](gpt-independent-audit-289.md) · [R290 interior response](gpt-signed-mark-interior-payment-290.md)

## Analytic payment of the threshold and warm rows

Let \(c_i=\theta+\beta_i\) on \(S\), \(C=\sum_Sv_i c_i=\Theta+V\), and \(D_i=[-F_b(i)]_+\). A terminal test \(-j\) pays the signed amount \(-F_b(i)j_i\) on row \(i\). Require \(0\le j_i\le v_i\) and \(0\le-F_b(i)j_i\le v_i c_i\); set \(j_i=0\) off \(S\). The feasible interval is \(0\le j_i\le J_i^*\), with
\[
 J_i^*=\begin{cases}
 v_i\min(1,c_i/D_i),&F_b(i)<0,\\
 v_i,&F_b(i)=0,\\
 0,&F_b(i)>0 .
 \end{cases}
\]
The zero-response tie allows signed exchanges between the two time intervals at zero total work. The largest total payment is \(C-L\), attained by \(j=J^*\), where
\[
 L=\sum_S v_i[c_i-D_i]_+
 \ \le\ \sum_S v_i[E_i-Hv_i]_+
 \ \le\ \frac{\sum_{i\in S}[E_i]_+^2}{4H}
 \ \ll_{\varepsilon}\ \frac{1+q}{N}=O_\varepsilon(N/G).
 \tag{5}
\]
For the first inequality, the receiver hinge and the original gate give
\[
 r_i=g_i+|x_{a_0}(i)|+\textstyle\sum_I c_s(i)+\theta
      \ge Hv_i+c_i,\qquad D_i=[r_i-E_i]_+\ge r_i-E_i.
\]
For the second use \(y[e-y]_+\le[e]_+^2/4\) with \(y=Hv_i\). The sign is important: only an error that makes the combined terminal response *less negative* can cause a shortage. At positive-weight rows with \(D_i<c_i\) one also has \(E_i>Hv_i\), so their total squared receiver weight is \(O_\varepsilon((1+q)/N^2)=O_\varepsilon(1/G)\). The factor \(1/4\) is sharp for the scalar margin information alone, e.g. \(v_i=H=1,c_i=2,r_i=3,E_i=2\). This last substitution makes no claim about realization on a prime. Taking a Lipschitz estimate before using \(g_i=Hv_i\) would give only \(O(1+\sqrt q)\). The hinge margin is available for the combined response because its negative receiver height approximates \(r_i\); using \(Z\) alone would lose the transported prefix in precisely this step.

For any feasible \(j\), set \(p(j)=-\langle P+Z,j\rangle\). The score in the question, *without the bank*, has the finite identity
\[
 \begin{aligned}
 D_{\rm sep}
 &= A+\langle Z_m,w\rangle-V_{\rm rem}-\Theta\\
 &=\underbrace{A+\langle P,j\rangle}_{\text{prefix}}
   +\underbrace{\langle Z_m,w\rangle+\langle Z,j-h\rangle}_{\text{long interior}}
   -(C-p(j)).
 \end{aligned}                                                       \tag{6}
\]
The two costs of changing the R290 comparator are different: add \(j\) on the prefix and \(j-h\) on the interior. Using \(j\) on both in the second line while retaining \(w\) would spend \(P_{\rm match}\) twice. In (3), after this change the late test for each interval is \(u+P_{b,m}^*j\); its prefix boundary cancels up to the same bounded prefix bulk error. \(A_{\rm left}\) remains. Formula (6) uses (3) with its signed \(h\)-boundary and keeps \(W_{\rm pre}\) as a separate operand. In particular a small \(L\) at \(j=J^*\) proves availability of the price. It leaves the sum of the two adjusted works to be bounded.

## One ranked actual-orbit estimate

Test whether **one row-capped comparator covers both signed block works**, to common additive error \(o(N)\) in the specified iterated sense. There is an explicit finite statistic for this test:
\[
 \begin{aligned}
 \Delta&=\min_{0\le j\le J^*}
   \max\{0,\ A+\langle P,j\rangle,\ B_*+\langle Z,j\rangle\}\\
 &=\left[\max_{0\le s\le1}
  \left\{sA+(1-s)B_*-
   \sum_{i\in S}J_i^*[-sP_i-(1-s)Z_i]_+\right\}\right]_+ .          \tag{7}
 \end{aligned}
\]
The ranked estimate is \(\limsup_{M\to\infty}\limsup_{p\ {\rm qualifying}}\Delta/N=0\). In (7) every time *inside* each interval carries its actual marked intercept, on the full contrast; \(s\) separates two account totals. No time impulse can be excited independently. The row capacity uses their **signed sum** \(P_i+Z_i\), even when the two block credits have opposite signs.

For a derivation, the possible vectors of remaining work \((A+P\cdot j,B_*+Z\cdot j)\) form the affine image of the box \([0,J^*]\). They meet \((-\infty,d]^2\) exactly when this image plus the positive quadrant contains \((d,d)\). The sum is closed since the box image is compact. A separating functional for this upper set has nonnegative coefficients and can be normalized to \((s,1-s)\). Minimizing its linear work over the box chooses \(J_i^*\) on strictly negative coefficients and zero on positive ones. This yields (7), including \(d\ge0\). To evaluate it check 0, 1 and the interior breakpoints \(s=-Z_i/(P_i-Z_i)\) for \(P_i\ne Z_i\); the expression is piecewise affine. A primal feasible \(j\) gives an upper certificate and one value of \(s\) gives a lower witness, without cone fitting.

At \(s=1/2\), twice the expression in braces is exactly \(D_{\rm sep}+L\). This gives \([D_{\rm sep}]_+\le2\Delta\), and also pinpoints why taking *only* the midpoint returns the scalar target up to (5). We stop that midpoint argument there. Other cuts in (7) specify which block cannot be paid by the same bounded terminal test. Their failure can coexist with substantial negative *pooled* work. Thus (7) supplies a separately testable sufficient condition, with a different failure certificate from the R290 interior cone.

## Finite interval evidence

At 1024-bit Arb precision the inherited \(p=181,\ n=90,\ T=5,\ M=2,\ \eta=119/1000\) control uses the illustrative blocks \(\{1\},\{2\}\), \(a_0=2,m=18,b=20\). There are two receiver rows, both with zero warm charge. Direct interval propagation of the two signed histories and evaluation of the actual early, late and clipped-prefix probes give
\[
 L=0,\qquad -0.271580<D_{\rm sep}<-0.271577,\qquad
 0.024156<\Delta<0.024159 .
\]
On both rows \(D_i>c_i\) and \(P_i<0\). Thus \(j=J^*\) attains the *smallest possible* prefix residual \(A+\langle P,J^*\rangle\). The same choice makes the interior residual smaller than this value. This proves the stated \(\Delta\) enclosure from a matching primal test and the \(s=1\) witness. The precise failed implication on this physical timing is that complete price matching and a negative pooled score force simultaneous blockwise payment. Even the best prefix payment in this class falls short. The genuine asymptotic lag prescription has empty early block at this size. The control establishes neither failure nor success of (7) on a qualifying cofinal family. The full signed rectangle is covered analytically; this fixture has \(u_2=0\).

A second 1024-bit Arb receiver check uses \(p=2069,T=11,\eta=1/200,q=1\). Here two gated receivers have strictly positive warm charge, \(0.000043795<V<0.000043797\), and \(0.03490628<\Theta+V<0.03490629\). Propagating (1) on the original zero starts gives \(L=0\) on the entire receiver. The prescribed early lag block is empty here, so this control tests the combined threshold/warm allocation only.

**Floating point.** A separate float64 backward-work check and a two-constraint linear program on the same inputs gave \(W_{\rm pre}=0.03249470791,\ B_*=0.01523686984,\ C=0.3193105072\), and \(\Delta=0.02415730639\). The maximum reported consistency residual was \(5.55\times10^{-17}\). The interval result above uses the fixture's Arb arrays and an independent forward computation with the genuine symbol; the floating LP supplies no interval bound.

**Exact substitutions and models.** The replay checks (5) on 144 rational row substitutions and the nonzero equality example. These test scalar algebra only. No asymptotic model or counterexample is used.

## Return to the original score and replay

For the bank, and only there, use the R290 shallow \(\tau=t\mathbf1_{\theta<r\le G\sqrt{k_\sharp}\theta}\) with \(a,U,J'\) frozen. The exact unused signed credit for its comparison is
\[
 -D_{\rm sep}=V_{\rm rem}+\Theta-W_{\rm pre}-\langle Z_m,w\rangle .
\]
It need not equal the row shortage \(L\). The joint comparison remains \([S_\sharp[\tau]+D_{\rm sep}]_+/N\); neither term has been assigned a sign. The substitutions in (6) add zero error. The bank truncation costs \(O_M(N/G)\); the audited endpoint/lag transfers cost \(O(1+N/\sqrt G)+O_M(N/G)\). These vanish after normalization in the inner limit. The original R287 score is \(Z_{287}=+U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}(y)\,dy\), with \(P_M^*\) charged once. The original donor residual is \(X_\Xi-P_M^*-\mathcal V-2(B'-P_M^*)\), with \(\mathcal V=\sum_S v_i\{([z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+\}\). Both signed errors enter as \(+2E_{\rm few}+2E_{287}\) in the transfer to \(Z_{287}\). All discarded receivers keep their original slack and price. The inherited activity or matched signed activity, pre-\(3T\) drift, first rectangle and Schur premises for downstream conclusions still apply. [R287 crossing (7)](gpt-signed-high-component-crossings-287.md) · [R290 assessment](round-290-acceptance.json)

Run in the repository root:

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-291-signed-mark-prefix-threshold-check.py
pandoc -f markdown+tex_math_single_backslash -t json research/gpt-signed-mark-prefix-threshold-291.md > /dev/null
shasum -a 256 research/gpt-signed-mark-prefix-threshold-291.md research/paley-291-signed-mark-prefix-threshold-check.py
~~~

The checker verifies the six export source hashes, the R290 record and checkpoint hashes, and the R289 fixture-helper hash before replay. It uses the archived masks, full complementary projection and actual marked intercept. No other R291 investigation enters the argument.

## Verdict

The terminal receiver can realize \(\Theta+V\) within \(O_\varepsilon(N_T/G)\) on the specified genuine class. The signed boundary calculation explains why the prefix must be included to obtain this bound. The remaining obstacle for this comparator is the signed work in (6). On one finite illustrative prime timing the optimal simultaneous payment fails at the prefix although the pooled score is negative. No cofinal estimate for (7) or for the separate positive-part limsup is proved. R287 (7), qualifying-family existence, the growing-energy branch and the ordinary prime theta limit remain open.
