# Independent review of the Abel sign-cone reduction

## Proof outline recorded before opening the candidate

Use the counting inner product on the zero-sum hyperplane. For each orientation of the terminal sign pattern, intersect the corresponding closed orthant with that hyperplane. An exterior normal at an iterate can pair positively with that iterate. To control its pairing with a fixed comparison point in the cone, shift the Abel sum of the normal work by one time step, keep the initial term, and estimate any projection error from the actual sign violations of the iterates. Cone membership of every iterate would be a stronger hypothesis than this argument should require. The sign and the time index of the remaining work term need to be checked against the actual update.

For a coercive quadratic response with a marked linear source, compare the value at the cone optimizer with a feasible trial point obtained from the Abel average. Optimize along rays to relate marked evaluation to energy. For an optimizer with nonzero support, the tangent space of its open face consists of vectors on that support whose sum is zero. Compress the quadratic form by projecting both into the support and onto this tangent space. On the support the residual gradient must take one common value. Off the support, its difference from that value must have the sign required for nonnegative work along each feasible inward direction. Keep the all-zero optimizer separate. Homogeneity should determine the scaling from a unit mark to the actual marked source.

To pass from a finite Abel energy to a maximum of prefix energies requires a comparison for the actual time weights, with a terminal or tail estimate in the reverse direction. Track constants and the denominator before taking limits. A check on one field can establish the advertised strict inequalities there. A family conclusion still requires uniform estimates in its specified window.

## Inputs and conventions

I compared the frozen section headed 凸锥限制的标记响应 with the derivation below. Its SHA-256 is `24dc52aa43532b4b0c12c99f671ea17075c7621095cd1bd8acb9b9623654e9df`. The R302 acceptance and independent audit match the requested digests `dce6ab36afa83579598621045e2e435f314e1e2f82aa2e0939586076e893a94c` and `7dcae0b3c0b60298a717db9b8fe5f098768d88da51e1c27b70cd1b0e36365af0`. The isolate lacks the R301 acceptance and the R302 coordinator record. The supplied R302 acceptance names the R301 digest and the mission names the coordinator digest. I could verify neither missing file's bytes. The argument below does not require either missing record. The frozen R298 audit supplies the Jacobi entry estimate. The slow-window argument below identifies the earlier fixed-step input separately.

Let \(q\equiv1\pmod4\) be an odd prime power, \(n=(q-1)/2\), \(j=\mathbf1/\sqrt n\), and \(P=I-jj^*\). Use the real counting inner product. The ordinary Paley multiplier, with either global sign, is symmetric, kills \(j\), and satisfies \(K^2=P\). Thus \(\|Kf\|^2=\|Pf\|^2\). The marked site is 0. Throughout,
\[
 \Phi(x)_0=\sqrt{4+x_0^2},\qquad
 \Phi(x)_i=|x_i|\ (i\ne0),\qquad
 x_{t=0}=\mathbf0,\qquad x_{t+1}=G(x_t)=(x_t+K\Phi(x_t))/2 .
\]
The mark has weight one and the bulk floor is zero. Every state is centered. The mark map and absolute value are 1-Lipschitz, so \(G\) is nonexpansive. In what follows subscripts on a single vector denote sites. A time subscript in \(x_t\) denotes the entire state.

### 1. Abel energy and the prefix maximum — proved for each integer \(h\ge2\)

Write \(\rho=1-1/h\), \(\delta=(1-\rho)/\rho\), \(\kappa=2/\rho-1=1+2\delta\). Use the infinite weights \((1-\rho)\rho^t\) starting at \(t=0\), with \(X=\operatorname{Av}x_t\), \(F=\operatorname{Av}\Phi(x_t)\), \(\bar E=\operatorname{Av}\|x_t\|^2\), and \(M_h=\max_{0\le t\le h}\|x_t\|^2\). The midpoint identity gives
\[
 E_{t+1}-E_t=2-2\mu_t^2-\|x_{t+1}-x_t\|^2,\qquad
 2\mu_t=\langle j,\Phi(x_t)\rangle.
\]
In particular \(E_t\le2t\), so all Abel shifts below converge. The zero start gives \(\operatorname{Av}x_{t+1}=X/\rho\) and \(\operatorname{Av}E_{t+1}=\bar E/\rho\).

Here is a direct prefix comparison with absolute constants. From \(\|G^s(x_t)-G^s(0)\|\le\|x_t\|\) we have \(\|x_s\|\le\|x_{t+s}\|+\|x_t\|\). In weighted time \(\ell^2\), \(\operatorname{Av} E_{t+s}\le\rho^{-s}\bar E\). Thus for \(s\le h\),
\[
 \|x_s\|\le(1+\rho^{-s/2})\sqrt{\bar E}\le3\sqrt{\bar E}
\]
since \((1-1/h)^h\ge1/4\). Conversely, splitting into blocks by nonexpansiveness gives \(\|x_t\|\le(1+t/h)\sqrt{M_h}\). The geometric first and second moments are \(h-1\) and \((h-1)(2h-1)\), so \(\bar E\le5M_h\). This proves comparability with the inclusive prefix even if its maximum occurs at the endpoint.

### 2. Projected fixed point and exterior normal — proved

Off the mark choose \(D_i\in\{\pm1\}\) with \(D_i X_i=|X_i|\). At the mark choose \(D_0=s\in\{\pm1\}\) freely. Let \(C=\{z\in j^\perp:D_i z_i\ge0,\ i\ne0\}\). The cone is closed and convex, and \(X\in C\) for every permitted assignment. The map \(\Pi_C K\Phi/\kappa\) is a contraction, so it has a unique fixed point \(V\). The projection inequality gives
\[
 r=(K\Phi(V)-\kappa V)/2\in N_C(V),\qquad
 G(V)=V/\rho+r,\qquad
 \langle r,z-V\rangle\le0\quad(z\in C).
\]
Expanding \(\operatorname{Av}\|x_{t+1}-G(V)\|^2\le\operatorname{Av}\|x_t-V\|^2\) and using both zero-start shifts gives the stronger inequality
\[
 (\rho^{-2}-1)(2\langle X,V\rangle-\|V\|^2)
 \ \ge\ \delta\bar E+2\langle V-X,r\rangle/\rho+\|r\|^2 .
\]
The normal pairs with the shifted **average**. Its cross term is nonnegative because \(X\in C\), including when individual states violate the chosen signs. This eliminates the possible projection-error estimate contemplated in the opening outline. In particular,
\[
 \|X\|^2-\|X-V\|^2\ge \frac{\rho}{1+\rho}\bar E,
 \qquad \|X-V\|\le \frac{\|X\|}{\sqrt{1+\rho}}.
\]
Together with Jensen, Section 1 and \(\rho\ge1/2\), this proves \(\|V\|^2\asymp\|X\|^2\asymp\bar E\asymp M_h\). For example, \(\|V\|\ge(1-\sqrt{2/3})\|X\|\). Only closed convexity and membership of \(X\) enter the distance comparison once the fixed point exists.

### 3. Mark normalization, centering and denominator — proved

On \(C\) the bulk activation is \(Dz\) off the mark. Define \(r_0^{\rm mark}=\sqrt{4+V_0^2}-sV_0>0\), denoted by \(a\) below to distinguish it from the normal's marked component. Then \(\Phi(V)=DV+a e_0\). Positive homogeneity of cone projection gives \(V=a v\), where the affine-source map \(v\mapsto\Pi_C[K(Dv+e_0)/\kappa]\) has Lipschitz constant at most \(1/\kappa\). Substitution gives
\[
 1+2s v_0=4/a^2>0,\qquad V=2v/\sqrt{1+2s v_0}.
\]
The affine variational inequality (VI) has residual \(g=(\kappa I-KD)v-k\), \(k=Ke_0\), and sign \(\langle g,z-v\rangle\ge0\). Its strong monotonicity constant is at least \(\kappa-1\) by Cauchy–Schwarz. The quadratic-optimizer route suggested before inspection would require symmetry. In this problem \(KD\) can be nonsymmetric. This proof uses a VI and contraction throughout.

For any input \(y\), write the projection as
\[
 z_0=y_0-\tau,\qquad z_i=D_i[D_i(y_i-\tau)]_+\quad(i\ne0).
\]
Indeed these minimize \(\|z-y\|^2/2+\tau\sum_i z_i\) under the one-site constraints. The sum is continuous strictly decreasing in \(\tau\), due to the free mark, and changes sign between \(\min_i y_i\) and \(\max_i y_i\), endpoints included. Its unique zero enforces the global mean exactly.

Testing the exterior normal against 0 and \(2V\) gives \(\langle r,V\rangle=0\). The retained squared normal term in Section 2 is at most \((\rho^{-2}-1)\|X\|^2\). With \(2\mu_V=\langle j,\Phi(V)\rangle\), squaring \(K\Phi(V)=\kappa V+2r\) now gives
\[
 1-\mu_V^2=(\kappa^2-1)\|V\|^2/4+\|r\|^2\asymp M_h/h.
\]
Both \(\rho^{-2}-1\) and \(\kappa^2-1\) are comparable to \(1/h\) uniformly. Positivity of \(\Phi(V)\) gives \(\|\Phi(V)\|_1=2\sqrt n\mu_V\le2\sqrt n\). The ordinary cyclic Jacobi kernel bound \(\max_{ij}|K_{ij}|\le\sqrt q/n\) on either side (two-lift estimate in the frozen R298 audit) gives \(\|y\|_\infty\le2\sqrt{q/n}/\kappa\) for \(y=K\Phi(V)/\kappa\). Since \(V=\Pi_C y\), the threshold bound gives \(|V_0|\le2\|y\|_\infty\), uniformly in \(q,h,D,s\). For \(|V_0|\le B\), the mark scale lies between \(4/(\sqrt{4+B^2}+B)\) and \(\sqrt{4+B^2}+B\). Hence \(a\asymp1\), \(1+2s v_0\asymp1\), and \(\|v\|^2\asymp M_h\). Mere positivity of the denominator would justify only the quotient criterion.

Changing \(s\) preserves \(C,V\) exactly and rescales \(v\) by a positive scalar. Changing the side negates \(x_t,X\) and preserves all activations and energies. With opposite tie choices the cones reflect, and \(V\) reflects by uniqueness. Arbitrary choices at ties on either side still give all the uniform comparisons separately. Different tie assignments need not produce the same cone.

### 4. Support-selected inverse and complementarity — proved

Set \(I=\{0\}\cup\{i:v_i\ne0\}\) and \(H_I=\{u:u_{I^c}=0,\ \sum_{i\in I}u_i=0\}\). The mark remains in \(I\) even if its value is zero. The orthogonal projection is
\[
 (Q_I u)_i=\mathbf1_I(i)\left(u_i-|I|^{-1}\sum_{j\in I}u_j\right).
\]
The subtraction is the **mean within the restricted sites**. Small perturbations of \(v\) along either direction of \(H_I\) remain feasible. Testing both gives \(Q_Ig=0\). Thus in \(H_I\)
\[
 v=(\kappa I_{H_I}-Q_I KD|_{H_I})^{-1}Q_I k .
\]
The compressed operator preceding the shift has norm at most one, so the resolvent exists with norm at most \((\kappa-1)^{-1}\). This includes the zero-dimensional case \(I=\{0\}\).

For an explicit support test, set \(c=g_0\). The two-sided directions \(e_i-e_0\) give \(g_i=c\) on \(I\). For each zero bulk coordinate \(i\notin I\), test the inward direction \(D_i(e_i-e_0)\). The necessary and sufficient conditions, in addition to centering, are
\[
 D_i v_i>0\quad(i\in I\setminus\{0\}),\qquad
 v_i=0,\quad D_i(g_i-c)\ge0\quad(i\notin I).
\]
Indeed \(\langle g,z-v\rangle=\sum_{i\notin I}(g_i-c)z_i\ge0\) for every feasible \(z\). A zero coordinate may attain equality. Equivalently, for \(y=K(Dv+e_0)/\kappa\), one has \(c=-\kappa\tau\), \(\tau=|I|^{-1}\sum_{i\in I}y_i=y_0-v_0\), and \(D_i(y_i-\tau)\le0\) off \(I\). Thus the common threshold and all the zero sites participate in selecting the inverse. Restricting the principal matrix and solving with no equality multiplier can change the result. The sign of \(X_i\) specifies a feasible direction at a site. It does not determine whether that site is in the support of \(v\).

### 5. Original prime criterion — equivalence proved, estimate open

Let \(q=p\equiv1\pmod4\) range through genuine primes, \(T=\lceil n^{1/3}\rceil\), \(L=\tfrac12\log(2+T)\), and \(h=\lceil T^{3/4}L\rceil\). Sections 1–4 applied at this exact \(h\) give
\[
 M_h=o(L^2)
 \quad\Longleftrightarrow\quad
 \frac{\|v\|^2}{1+2s v_0}=o(L^2)
 \quad\Longleftrightarrow\quad
 \big\|(\kappa I_{H_I}-Q_IKD|_{H_I})^{-1}Q_I k\big\|^2=o(L^2).
\]
Here \(D\) comes from the infinite Abel average of the genuine orbit at this \(h\), and \(I\) satisfies the strict-support and complementary inequalities above. The constants are uniform even if tie assignments or \(s\) vary with \(p\). The contraction resolvent bound alone grows with \(h\). A genuinely arithmetic bound for this selected response on these primes remains missing.

### 6. Square controls — slow-window transfer proved with its inherited input

Write \(q=u^2\) with \(u\) an odd prime power. The preceding square argument uses the fixed-positive-bulk-floor, fixed-time limit of the marked coordinate attributed to R197. The cited R197 proof is absent from the isolate. Given that input, the passage to the actual zero floor follows by keeping the same soft mark. The two step maps at a common input differ by at most \(\sqrt{\tau}\) in counting norm when the comparison bulk floor is \(\tau/n\). Telescoping nonexpansively costs at most \(t\sqrt\tau\). Taking the field limit at fixed \(t\), then \(\tau\downarrow0\), permits a diagonal integer \(d(q)\to\infty\), \(d\le T^{1/4}\), with \(\max_{t<d}|x_t(0)|=o(1)\).

Here is a direct check of the needed lower bound. Use the **rectangular** prefix means \(F_h,X_h\) over \(0\le t<h\) just in this paragraph. If \(M_h=O(L^2)\), the midpoint identity gives a prefix mean of \(\mu_t\) at most one. Combine \(KF_h=X_h+2x_h/h\), the constant-mode loss and \(F_h(i)\ge|X_h(i)|\) off mark. This gives \(\Delta=(F_h(0)^2-X_h(0)^2)/4-1\le M_h/h+M_h/h^2\). For \(a_t=\operatorname{arsinh}(x_t(0)/2)\), the mark formula gives \(\Delta=\operatorname{Av}_{t,l}(\cosh(a_t-a_l)-1)\). Thus \(\operatorname{Var}a\le\Delta\), and \(|\bar a|\le\max_{t<d}|a_t|+\sqrt{h\Delta/d}=o(1)\) for fixed \(L\ge1\) or \(L\to\infty\) with \(L=o(\sqrt d)\). Here \(h=\lceil T^{3/4}L\rceil\) and \(\Delta=o(1)\). Jensen gives \(\operatorname{Av}(\cosh(a_t-\bar a)-1)\le\Delta\). Cauchy–Schwarz then bounds \(\operatorname{Av}|\sinh(a_t-\bar a)|\le\sqrt{\Delta(2+\Delta)}\). Hence \(\operatorname{Av}_{t<h}|x_t(0)|=o(1)\).

On the ordinary side the physical annihilator \(J\) of the subfield multiplicative group has size \((u+1)/2\), and \(K\mathbf1_J=P\mathbf1_J\). Indeed the nonconstant Fourier characters of the comb are subfield frequencies, where the symbol is \(+1\). Summing the update on \(J\) and using \(\Phi_i-x_i\ge0\) off mark gives
\[
 \sum_{i\in J}x_h(i)
 \ge h(1-|J|/\sqrt n)-\tfrac12\sum_{t<h}x_t(0).
\]
Here the centering cost used the prefix mean bound on \(\mu_t\). Since \(|J|/\sqrt n\to1/\sqrt2\), the small-mark conclusion gives a comb sum \(\gg h\). Cauchy–Schwarz gives \(M_h\ge E_h\gg h^2/|J|\asymp L^2\), ruling out any subsequence with \(M_h/L^2\to0\). Reflection covers the other side. This verifies the slow-window deduction from the stated fixed-time input. The transfer of its positive liminf to both \(\|V\|^2/L^2\) and \(\|v\|^2/L^2\) follows unconditionally from the structural comparabilities **whenever the prefix lower bound holds**. No rate for \(d(q)\) in the frozen inputs places the original logarithmic \(L\) in this range. For that window the reviewed square data give finite controls only.

### 7. Adjacent unrestricted comparison — conditional implication proved

In this paragraph all means are Abel means again. The unrestricted frozen-bulk map retains the soft mark and uses \(D_i z_i\) in the bulk. Its damped fixed point \(W\) exists uniquely by contraction. Put \(e_i=F_i-|X_i|\) in the bulk and \(e_0=0\) in this vector. The squared-distance difference at a bulk coordinate is exactly \(-2D_i W_i(|x_i|-D_ix_i)\). At the mark the corresponding difference is nonpositive by Lipschitz continuity. Apply the midpoint bound and \(\|K\|\le1\) to the two map outputs, then shift the Abel weights as in Section 2. This gives
\[
 (\rho^{-2}-1)(2\langle X,W\rangle-\|W\|^2)
 \ge\delta\bar E+\langle DW,e\rangle\ge\delta\bar E-P_{\rm sw},
 \qquad P_{\rm sw}=\langle(DW)_-,e\rangle .
\]
To check the budget, let \(\mu=\operatorname{Av}\mu_t\), \(B=\sum_{i\ne0}(F_i^2-X_i^2)\). Jensen gives \(F_0^2-X_0^2\ge4\). Squaring \(KF=\kappa X\) gives \(B\le(\kappa^2-1)\|X\|^2-4(1-\mu^2)\). The Abel midpoint identity yields \(2(1-\mu^2)\ge\delta\bar E\), hence \(0\le B\le(2\delta+4\delta^2)\bar E\). If eventually \(P_{\rm sw}\le\eta B\) for fixed \(0\le\eta<1/2\) on the specified growing window, the lower bound is at least \([1-(2+4\delta)\eta]\delta\bar E\). Its coefficient is bounded away from zero eventually since \(\delta\to0\). Comparison with \(2(\rho^{-2}-1)\sqrt{\bar E}\|W\|\) and Section 1 give \(M_h\ll_\eta\|W\|^2\). The sign-switch hypothesis is open on the prime sequence. This argument needs the eventual smallness of \(\delta\) for that range of \(\eta\). The cone equivalence holds already for every \(h\ge2\).

## Independent finite evidence

I ran the following from the isolate root on arm64 macOS 27.2.1 with Python 3.12.11, python-flint 0.9.0 at **160 bits**, and NumPy 2.3.5. The checker terminated successfully. The manuscript describes a separate local 192-bit run. Its original trial vectors, script and logs are absent, so the residuals below apply to my own trials.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  /Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-303-abel-sign-cone-check.py
```

I enumerated a primitive cycle in each field and tested membership of \(1-g^{2j}\) in its square subgroup. For the extension I used a quadratic nonresidue and field multiplication directly. This is independent of the norm-based character evaluation in the frozen square implementation. Both cases have \(T=18\), \(h=14\), and \(N=40h=560\). I ran the ordinary side from the zero vector, using Acb forward and inverse DFTs on the full grid. Exact side reflection supplies the second trajectory. Both mark choices were separately solved on the computed side.

At each step I replaced the interval image of the point center by its midpoint. If the current counting-norm radius is \(R\), the next radius is at most \(R+\sqrt n\max_i\operatorname{rad}(G(\text{center})_i)\) by nonexpansiveness. The partial mean carries its weighted sum of state errors and the Arb summation radii. The unnormalized infinite tail is at most \(\rho^N\sqrt{2(N+h-1)}<3.21\times10^{-17}\), by \(E_t\le2t\) and Jensen. The final state radii were below \(4.22\times10^{-41}\) and \(5.06\times10^{-41}\) respectively. The weighted state-error contributions were below \(8.08\times10^{-43}\) and \(5.66\times10^{-43}\). The margins in the table include the tail, so they certify the masks of the infinite means.

Binary64 projected iteration proposed an active set and a trial. I repaired the trial mark in integer arithmetic at denominator \(2^{96}\), refined the row with interval projection and repeated that dyadic repair. At each verified projection the mean of the proposed free coordinates gives \(\tau\), and interval signs verify that exact choice. For a residual upper bound \(\varepsilon=\|v_{\rm trial}-\Pi_C[K(Dv_{\rm trial}+e_0)/\kappa]\|\), the affine fixed point lies within \(d=\varepsilon/(1-1/\kappa)\). The input \(y\) then moves by at most \(d/\kappa\) in sup norm. The threshold moves by at most the same amount. Moving all input coordinates by at most \(b\) places the new zero of the monotone centering function between \(\tau-b\) and \(\tau+b\). The signed free/inactive gaps at the trial projection all exceeded \(2d/\kappa\). This certifies the bulk zero counts of the exact fixed points. I propagated \(d\) through the scalar denominator, the counting norm and the comparison with \(X\).

| Field | Minimum bulk \(\lvert X_i\rvert\) exceeds | Affine residual below, \(s=+1,-1\) respectively | Outward interval for \(\lVert V\rVert^2/\sqrt T\), both marks | \(\lVert X-V\rVert/\lVert X\rVert\), certified rounding | Exact inactive bulk sites |
|---|---:|---|---|---:|---:|
| \(10193\), \(n=5096\) | \(5.69610\times10^{-5}\) | \(1.97\times10^{-16},\ 1.88\times10^{-16}\) | \((0.8743335975498,\ 0.8743335975500)\) | 0.083315 | 68 |
| \(103^2\), \(n=5304\) | \(9.70599\times10^{-6}\) | \(2.62\times10^{-16},\ 1.27\times10^{-16}\) | \((0.90854329086595,\ 0.90854329086599)\) | 0.078144 | 84 |

In particular, the two outward conclusions \(<0.87434\) and \(>0.90854\) both hold. Reflection gives the same energies, relative distances and zero counts on the opposite side. I did not rerun a second DFT trajectory for that reflection. The other four field rows and the numerical \(P_{\rm sw}/B_{\rm off}\) ratios remain manuscript binary64 diagnostics. They are outside my interval certification.

**Independent dense KKT control.** Over \(\mathbb F_9\) the exact ordinary symbol is \((0,-1,1,-1)\) and the cyclic column is \((-1,-1,3,-1)/4\). At \(h=2\), I enumerated all eight subsets of the three bulk sites for each of the two sides, two marked signs and eight bulk masks. Exact rational bordered solves and the signed complement tests selected exactly one strict support in each of the 32 cases. I separately checked that the selected solution solves the compressed equations in the difference basis \(e_i-e_0\) and the dense projection equation. Twenty-eight cases had a strictly inactive coordinate. Four cases use the genuine tiny Abel masks (both sides and marks), identified by a separate interval trajectory. The other masks stress-test the VI.

For example, on the ordinary side with every \(D_i=+1\), the dense solution is \(v=(-1/8,0,1/8,0)\) and \(g=(-1/4,1/4,-1/4,1/4)\). Here \(I=\{0,2\}\) and \(c=-1/4\). Both inactive sites have signed gap \(1/2\). The uncentered restricted residual is nonzero at each retained site, while its mean-removed restriction vanishes exactly.

## Verdict

| Assertion | Independent verdict |
|---|---|
| Projected fixed point, normal after Abel shift, transfer to the inclusive prefix | **Proved** for integer \(h\ge2\), both sides, and every admissible tie assignment. |
| Mark normalization, common centering threshold, uniform denominator and energy loss | **Proved** for either marked sign with the ordinary Jacobi entry bound, unit soft mark and zero bulk floor. |
| Support-selected compressed inverse | **Proved** with the within-support mean removed, the mark retained and the signed zero-site inequalities against \(g_0\). These conditions are sufficient as well as necessary. |
| Genuine-prime logarithmic window | **Equivalence proved. Arithmetic estimate open.** The exact VI-selected response must still satisfy \(\lVert v\rVert^2=o(L^2)\) on that prime sequence. |
| Square slow-window lower bounds | **Transfer proved.** The underlying slow-window prefix argument uses the stated R197 fixed-time input. Its source proof was unavailable here. The original logarithmic square window has only finite evidence in this review. |
| Unrestricted \(W\) | **Conditional implication proved** along the stated growing window with an eventual fixed \(\eta<1/2\). The switching premise remains open. |
| Outward rows and dense control | **Verified in finite instances** by the independent interval and rational checks above. |

The cone reduction is supported in the stated scope. No independent cancellation estimate for the genuine-prime selected inverse follows from it. The R302 prime obligations and the first gate remain open.
