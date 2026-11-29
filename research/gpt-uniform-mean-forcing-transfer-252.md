# R252 · A fixed uniform bias detects the unbiased hard energy

For every fixed \(H>0\), uniformly over eligible primes and **all** \(0<|h|\le H\), the two actual marked endpoint values satisfy
\[
 \boxed{\quad 1-\frac{2\sinh(\xi_h-\xi_0)}{h}
       \ \asymp_H\ 1-g\ \asymp\ \frac E T,\qquad
 \xi_h=\operatorname{asinh}(W_h(0)/2),\quad
 g=\tfrac12\langle j,\Phi(W_0)\rangle .\quad}                         \tag{1}
\]
In particular one can take \(h=1\). The required prime estimate is
\(\xi_1-\xi_0=\operatorname{asinh}(1/2)+o(T^{-1/2})\).
The observable uses two scalar entries of stationary solutions at a specified separation. Its rate is equivalent to the R250 susceptibility bound. The argument gives the transfer, while the all-primes estimate of that scalar remains open.

## The stationary rows and their two crossed identities

Take \(p\equiv1\pmod4\) prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(r=(4T+1)^{-1}\), \(t_*=\log(4T+1)/2\), \(\delta=\tanh t_*=2T/(2T+1)\), \(\gamma=1-\delta\), and \(c=1-\delta^2\). All norms and products use counting measure. Write \(j=\mathbf1/\sqrt n\), \(P=I-jj^\top\). The actual real symmetric Paley operator has \(Kj=0\), \(K^2=P\), and \(|K_{ij}|\le\sqrt p/n\). Set \(f(x)=\sqrt{4+x^2}\). The activation \(\Phi\) is \(f\) at the mark and absolute value everywhere else. For every real \(h\) there is a unique solution
\[
 W_h=\delta K U_h+h j,\qquad U_h=\Phi(W_h),\qquad \mu_h=\langle j,U_h\rangle .
\]
This follows by contraction with constant \(\delta\). The factors \((U_h\pm W_h)/2\) have product one at the mark and zero in the bulk. In particular \(\langle j,W_h\rangle=h\), \(PW_h=\delta K U_h\). Use \(w=W_0,\ u=U_0,\ E=\|w\|^2,\ \mu_0=2g\). Subtracting \(\|w\|^2\) from \(\|u\|^2\) gives
\[
 4(1-g^2)=c\|Pu\|^2=(\delta^{-2}-1)E,\qquad
 \delta^{-2}-1=T^{-1}+(4T^2)^{-1}.                                 \tag{2}
\]
We use a uniform lower bound stronger than \(g>1/3\). At the mark \(Kw=\delta Pu\), so
\[
 \delta(2-2g/\sqrt n)\le (Kw)_0\le (\sqrt p/n)\|w\|_1
     \le 2g\sqrt{p/n}.
\]
Thus \(1\ge g\ge g_*=[(5/4)\sqrt{5/2}+1/\sqrt2]^{-1}>1/3\), using \(n\ge2,\ \delta\ge4/5\). Also \(|w(0)|\le 2\delta g\sqrt{p/n}\). These constants include \(p=5\). [Hard stationary identities, R248](gpt-hard-root-schur-reduction-248.md#hard-endpoint-identities)

For two actual biases \(h,k\), let \(B_{hk}\) be the sum of \(|W_h(i) W_k(i)|\) over bulk coordinates with \(W_h(i)>0>W_k(i)\). A zero at either endpoint contributes zero. Self-adjointness cancels the two \(K\) terms in \(\langle W_h,U_k\rangle-\langle U_h,W_k\rangle\). At the mark write \((W_h(0), U_h(0))=2(\sinh\xi_h,\cosh\xi_h)\). Evaluating at every coordinate gives
\[
 h\mu_k-k\mu_h=4\sinh(\xi_h-\xi_k)+2(B_{hk}-B_{kh}).                 \tag{3}
\]
The exact squared-difference identity is
\[
 (h-k)^2=(\mu_h-\mu_k)^2+\frac c{\delta^2}\|P(W_h-W_k)\|^2
     +16\sinh^2((\xi_h-\xi_k)/2)+4(B_{hk}+B_{kh}).                  \tag{4}
\]
Indeed the difference of the two squared norms, signed-row difference minus activation difference, is \(16\sinh^2((\xi_h-\xi_k)/2)\) at the mark and \(4|W_h(i)W_k(i)|\) at each strict switch. The centered activation difference has squared norm \(\delta^{-2}\|P(W_h-W_k)\|^2\). Formula (4) alone allows switch mass of order \(h^2\) when \(k=0\). At fixed \(h\) that error in (3) could swamp the deficit of order \(T^{-1/2}\).

## A weighted bound for the actual switches

Choose \(t=\operatorname{asinh}(h/(2g))\), \(S=\sinh t\), \(C=\cosh t\). Scale the two nonnegative unbiased factors by \(e^t,e^{-t}\), respectively. Their product stays fixed and the resulting signed and activation rows are
\[
 w^*=Cw+Su,\qquad u^*=Cu+Sw=\Phi(w^*),\qquad
 \langle j,w^*\rangle=h,\quad \langle j,u^*\rangle=C\mu_0 .
\]
On the bulk \(w_i^*=e^{t\,\mathrm{sgn}(w_i)}w_i\) for \(w_i\ne0\), and \(w_i^*=0\) at zeros. The marked log is \(\xi_0+t\). This trial has a known residual because \(Kw=\delta Pu\):
\[
 w^*-\delta K u^*-hj=cS Pu .
\]
Write \(d=W_h-w^*\), which is centered, and \(v=U_h-u^*\). Then \(d+cS Pu=\delta K v\) and \(\langle j,v\rangle=\mu_h-C\mu_0\). Completing the square gives
\[
 \|d\|^2-\|v\|^2=cS^2\|Pu\|^2
      -\frac c{\delta^2}\|d+S Pu\|^2-(\mu_h-C\mu_0)^2 .
\]
Evaluating the left side at the mark and the actual switched sites as in (4), with \(d+S Pu=PW_h-Cw\), proves
\[
\begin{aligned}
 \frac c{\delta^2}\|PW_h-Cw\|^2+(\mu_h-C\mu_0)^2
 &+16\sinh^2((\xi_h-\xi_0-t)/2)\\
 &+4(e^{-t}B_{h0}+e^t B_{0h})
 =4(1-g^2) S^2 .                                                     \tag{5}
\end{aligned}
\]
Thus the **actual** total switch mass is \(O_H(h^2(1-g^2))\), and the weight of each direction is explicit. In particular this absorbs switches even when a nonzero coordinate is arbitrarily close to zero. Another consequence is \(\|PW_h-Cw\|\le |S|\sqrt E\). Since \(C-1\le |S|\), we have \(\|P(W_h-w)\|/|h|\le \sqrt E/g\) for every nonzero real bias.

## A scalar measurement on a fixed interval

Put \(R_h=1-2\sinh(\xi_h-\xi_0)/h\). Equivalently one can evaluate it from the signed marked entries and their positive square roots:
\[
 R_h=1-\frac{W_h(0)u(0)-U_h(0)w(0)}{2h}
     =1-g+\frac{B_{h0}-B_{0h}}{h}.                                  \tag{6}
\]
The last equality is (3). For \(h>0\) the potentially subtractive term is \(B_{0h}/h\), whose weight in (5) is \(e^t\). For \(h<0\) it is \(B_{h0}/|h|\), whose weight is \(e^{-t}\). In both cases the weight is \(e^{|t|}\). Since \(|h|=2g|S|\), (5) proves the two explicit bounds
\[
 1-\frac{1+g}{4g}(1-e^{-2|t|})
 \ \le\ \frac{R_h}{1-g}\ \le\
 1+\frac{1+g}{4g}(e^{2|t|}-1).                                     \tag{7}
\]
Here \(g<1\) since \(Ke_0\ne0\) and \(w=0\) could not be stationary. The lower coefficient is at least \((3-1/g_*)/4>0\), even for unbounded bias. For \(|h|\le H\), \(|t|\le\operatorname{asinh}(H/(2g_*))\) gives a uniform finite upper coefficient. With (2) this proves (1). It also gives \(R_h=(1-g)(1+O(|h|))\) uniformly for small nonzero \(h\). A second useful error bound follows from the mean-value theorem for \(\sinh\). On \(0<|h|\le H\), (4) bounds \(|\xi_h-\xi_0|\) uniformly. Hence
\[
 |\xi_h-\xi_0-\operatorname{asinh}(h/2)|\ \asymp_H\ |h|E/T .
\]
These comparisons include a polynomially shrinking bias, a fixed interval away from zero, and a single prescribed nonzero bias. They use neither a lower bound on nonzero bulk amplitudes nor bounds on a frozen resolvent at a biased endpoint. Equation (3) alone with the switch imbalance retained would simply read back the old mean. Equation (5) is what allows the switch imbalance to be omitted from the measurement at fixed bias.

## The centered divided difference and the one-sided tangent

For \(h\ne0\) write \(Z_h=P(W_h-w)\). The actual secant \(D_h\) is diagonal with root entry \((W_h(0)+w(0))/(U_h(0)+u(0))\) and bulk entries given by the scalar divided difference of absolute value. At a repeated nonzero bulk value use its sign, and at a repeated zero either sign works. Since \(W_h-w=hj+Z_h\) and \(U_h-u=D_h(W_h-w)\), the centered equation is
\[
 (K-\delta P D_h P)Z_h=\delta h P D_h j.                             \tag{8}
\]
The gap is at least \(\gamma\) on \(\operatorname{ran}P\). A strict switch can give \(|D_h(i)|<1\) on the bulk, so the two-column defect formula for the unbiased pencil need not hold for (8).

For each fixed prime and each side \(s=\mathrm{sgn}(h)\) the divided difference \((W_h-w)/h\) has a unique limit \(L_s\). To see this, use the contraction
\(L_s=j+\delta K\Psi_s(L_s)\), where \(\Psi_s\) multiplies by \(w(0)/u(0)\) at the mark, multiplies by \(\mathrm{sgn}(w_i)\) at strictly nonzero bulk sites, and acts by \(z\mapsto s|z|\) at bulk zeros. At its solution the trial \(w+hL_s\) has residual \(o(|h|)\) as \(h\to0\) from this side, by coordinatewise expansion in fixed dimension. Contraction bounds the error by the residual divided by \(\gamma\). Choose \(D_i=\mathrm{sgn}(sL_s(i))\) at each zero with nonzero tangent and either unit sign when both vanish. Elsewhere use the unbiased multiplier just described. Thus, with \(A=K-\delta PDP\) on \(\operatorname{ran}P\), \(PL_s=\delta A^{-1}PDj\). The R250 estimate, valid for either unit choice at exact zeros, gives
\[
 \frac{g^2 E}{4}\le \|PL_s\|^2\le\frac E4 .                          \tag{9}
\]
Equations (1) and (9) transfer the **unsigned** tangent bound to the signed finite measurement in either direction, uniformly over eligible primes. They do not require the actual finite secant to approximate a particular tangent vector in counting norm. [R250 mean response](gpt-prime-mixed-boundary-saturation-250.md#the-mean-response-detects-the-endpoint-energy)

For comparison, a direct sufficient test using only the norm of \(Z_h/h\) and a switch error can be stated explicitly. Let \(F_h=\{i\ne0:w_iW_h(i)<0\}\). Take an unbiased R250 mask \(D\) with signs of \(W_h(i)\) at departed bulk zeros and either sign at common zeros. This choice need not be the limiting one-sided mask. With \(q=Pe_0\) the exact expansion is
\[
 Z_h/h=\delta A^{-1}PDj+\delta A^{-1}q\,e_h
        +\frac{2\delta}{h} A^{-1}P(\mathbf1_{F_h}|W_h|),\quad
 e_h=\frac{U_h(0)-u(0)-f'(w(0))(W_h(0)-w(0))}{h}.                  \tag{10}
\]
Indeed the bulk error after linearizing at the old sign is twice the new magnitude at each strict switch, and zero at every other site. From (4), \(|\xi_h-\xi_0|\le |h|/2\). The unbiased mark is bounded and \(f''\le1/2\), giving \(|e_h|\le C_H |h|\). By R248, \(\delta A^{-1}q=u(0)w/4\). By R250 the first term of (10) has norm at least \(g\sqrt E/2\) for this mask as well. Therefore, on some absolute interval \(0<|h|\le h_0\le1\) absorbing the marked error, we obtain
\[
 \frac{g_*}{4}\sqrt E
 \le \|Z_h/h\|+\frac{2\delta}{\gamma |h|}\|\mathbf1_{F_h}W_h\|.       \tag{11}
\]
For example, fixing \(M=2\sqrt{5/2}\), \(J=\operatorname{asinh}(M/2)+1/2\), one may take
\(h_0=\min(1,4g_*/(\sqrt{4+M^2}\cosh^2 J))\):
\(|W_h(0)-w(0)|\le |h|\cosh J\) and the marked error in (10) is at most \(\sqrt{4+M^2}\cosh^2 J\, |h|\sqrt E/16\).

The second term in (11) is negligible on the target scale if the counting norm of the switched new amplitudes is \(o(|h|\gamma T^{1/4})\). Without switches (11) applies directly, for instance when \(|h|<\sqrt c\min_{i\ne0,\,w_i\ne0}|w_i|\), since (4) gives \(\|W_h-w\|\le |h|/\sqrt c\). Take the empty minimum to be infinity. This sign-margin argument gives no prime-uniform polynomial lower bound for its radius. Equations (4) and (5) control switched *products*, whereas (10) uses new magnitudes squared. Already at one scalar site with old value \(a>0\) and new value \(-b<0\), the ratio of the squared linearization error to the switch product is \(4b/a\), unbounded as \(a/b\to0\). This obstructs that direct error estimate from switch products alone. It does not rule out stronger norm-only comparisons for the prime matrices. Formula (1) avoids the overshoot term entirely.

## Exact finite check and replay

At \(p=5\), \(K=-P\) and \(\delta=4/5\). At biases zero and \(h=-25/\sqrt{90}\) the signed rows, multiplied by \(\sqrt{45}\), are \((-4,4)\) and \((-41/2,-9/2)\). The marked activations in the same units are \(14,49/2\). The bulk switches from positive to negative, \(B_{0h}=2/5\), \(B_{h0}=0\), \(PW_h=2w\), and \(e^{\xi_h-\xi_0}=2/5\). In (5) take \(S=-25/18\). The left side minus the right side is
\[
 \tfrac25(2-C)^2+(29-18C)^2/90+
 8(29C/20+21S/20-1)+\tfrac85(C+S)-\tfrac25 S^2 .
\]
The linear terms in \(C\) cancel. Substitution of \(C^2=1+S^2\) leaves \((18/5)(S+25/18)^2=0\). This checks the direction and weight of a nonzero switch. The following Python 3 standard-library replay uses rational arithmetic for the fixed points, (3), and the two coefficients in (5). The argument above applies in all dimensions. The finite identities certify only these two exact rows of one prime. There are no floating-point diagnostics.

```python
from fractions import Fraction as Q

delta = Q(4, 5)
x, y, u = -4, 4, 14
X, Y, U = -Q(41, 2), -Q(9, 2), Q(49, 2)
for a, b, m in [(x, y, u), (X, Y, U)]:
    assert m > 0 and m*m - a*a == 4*45
    assert a-b == -delta*(m-abs(b))
assert x+y == 0 and X+Y == -25
mu = u+abs(y)                       # means in units of 1/sqrt(90)
B = -Q(y*Y, 45)
ratio = Q(U+X, u+x)
sh, ch = (ratio-1/ratio)/2, (ratio+1/ratio)/2
assert (X+Y)*mu/90 == 4*sh-2*B
S = Q(X+Y, mu)
a = Q(2, 5)                         # (c/delta^2)*E
M = U+abs(Y)
assert -4*a - 2*M*mu/90 + 8*ch + 4*B == 0
assert (a+Q(mu*mu, 90))*(1+S*S) + 4*a + M*M/90 - 8 - 8*sh*S + 4*B*S == a*S*S
print("p=5 exact crossed endpoint check passed")
```

From the repository root the exact replay command is

```sh
sed -n '/^```python$/,/^```$/{ /^```/d; p; }' research/gpt-uniform-mean-forcing-transfer-252.md | python3 -B -
```

## Remaining prime estimate and scope

Equations (1), (7) show that the two-sided derivative of the marked log at zero exists and equals \(g/2\), even if some bulk tangent depends on its side. At \(h=1\), for example, it suffices to prove the single signed estimate
\[
 1-\tfrac12\big(W_1(0)\sqrt{4+w(0)^2}
                     -w(0)\sqrt{4+W_1(0)^2}\big)=o(T^{-1/2}) .
\]
This scalar uses no projection, no spectral filter and no count of small bulk coordinates. It is simpler to measure than the R250 pairing. In logical strength over the primes the two estimates are equivalent. The required cancellation still involves the actual prime stationary solutions.

There is also an explicit precision target for measuring the scalar. At \(h=0,1\), \(\|W_h\|=O(\sqrt T)\) by (2) and (5). Picard iteration from zero for \(m=\lceil 2(2T+1)\log(2T+1)\rceil\) steps therefore has exact-arithmetic counting error \(O(T^{-3/2})\), using \(\delta^m\le e^{-m/(2T+1)}\). The marked log is globally \(1/2\)-Lipschitz, and (4) bounds its difference between the two endpoints. Thus the induced absolute error in \(R_1\) is \(O(T^{-3/2})\), smaller than the target scale. For rounded trial rows an outward bound on each stationary residual of size \(o(T^{-3/2})\) suffices by contraction, which amplifies residuals by at most \(2T+1\). These are measurement guarantees for a given prime. They do not supply the prime-uniform cancellation.

The inherited coherent Walsh reflection illustrates the size left open. At the same \(T,r,\delta\) its hard energy is \(E\asymp\sqrt T\), so (2) gives \(g\to1\). Equations (3)–(7) apply to this centered symmetric involution, with the lower coefficient in (7) eventually bounded away from zero. Hence \(R_1\asymp T^{-1/2}\) on that model. The identities and an entry bound of order \(n^{-1/2}\) can allow precisely the critical fixed-bias deficit. The model changes the kernel and gives no prime counterexample. [Walsh energy calculation, R246](gpt-two-width-scalar-prime-bound-246.md#exact-stationary-comparison-for-the-coherent-walsh-control) · [R251 audit](gpt-independent-audit-251.md#coherent-walsh-obstruction)

The unbiased candidate **cand:signed-mixed-boundary-saturation** remains the R250 condition
\[
 |\langle KDj,D\Pi(A^2+\gamma^2 I)^{-1}PDj\rangle|=o(r^{-1/2}),\qquad
 \Pi=\mathbf1_{\{\gamma+r^{3/2+\beta}<|A|\le r^{1/2-\theta}\}},
\]
with fixed \(0<\theta<1/2\), \(\beta>0\), and the actual unbiased mask and pencil. This condition and (1) at the indicated rate are each equivalent to \(E=o(\sqrt T)\). R227/R220 then imply the original credited squared negative tail \(o(n^{7/6})\) on \([\lfloor\sqrt T\rfloor,4T)\), with original floor \(1/T\) and every fixed positive threshold. Necessity of this energy condition for that tail remains open. The ordered nonzero-frequency Jacobi phase remains pending. [R250 acceptance](round-250-acceptance.json) · [R227 tail transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)

The current-record check passed and the exported assignment agreed byte for byte with the stored mission. The R251 coordinator digest and all eight supplied research-source digests matched the mission packet. These are provenance checks. This report is the research investigator's assessment. [Checked mission](../coordination/missions/round-252/uniform-mean-forcing-transfer.md) · [R251 acceptance](round-251-acceptance.json)

## Verdict

**Finite uniform-mean transfer proved. Prime saving open.** Every fixed \(0<|h|\le H\) gives a marked scalar deficit comparable to \(E/T\), uniformly also as \(h\) tends to zero. The weighted two-row identity controls actual sign changes throughout this interval. A bound \(R_1=o(T^{-1/2})\) would prove the unsigned susceptibility criterion and imply the first credited tail. No such prime bound is established here. The simpler observable supplies an equivalent finite-bias test for the existing candidate.
