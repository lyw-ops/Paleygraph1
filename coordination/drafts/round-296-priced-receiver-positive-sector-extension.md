# The original priced receiver is a restriction of the warm positive occupation

Use the genuine cold and warm zero starts, the same \(S\), \(v=g/\|g\|\), the original hinge, and the full R287–R295 price. Put \(l=a_0+1\), \(N=T^{1/4}\), and keep \(B=(I-K_{SS})/2\), \(C=I-B\), \(A=K_{S,S^c}/2\) on the original persistent receiver. This draft strengthens the warm occupation reduction and gives a vector test of the priced deficit across all original rows. The prime limit is at sufficiently large fixed \(M\). It awaits independent review. [Previous joint reduction](round-296-slow-receiver-occupation-collapse.md) · [Original first gate](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## An exact sector formula for the exterior probe

Write \(I_S\) and \(I_E\) for extension by zero from \(S\) and \(E=S^c\), and keep the genuine projections \(Q_+^0,Q_-^0,J_0\). For every receiver test \(f\),
\[
 I_E A^*f=\frac12\big(KI_S f-I_S K_{SS} f\big).
\]
Since \(K_{SS}=2C-I\), its two nonconstant sectors are exactly
\[
 \boxed{\quad
 Q_+^0 I_E A^*f=Q_+^0 I_S B f,\qquad
 Q_-^0 I_E A^*f=-Q_-^0 I_S C f .\quad}                                 \tag{1}
\]
Let \(P_L=\mathbf1_{[0,\lambda)}(C)\), \(v_L=P_Lv\), \(v_H=v-v_L\). For \(f=v_L\) the norm of the second sector is at most \(\lambda\|v_L\|\), whereas the whole exterior probe only has the bound \(\sqrt\lambda\,\|v_L\|\). This improves the cost of projecting the warm accumulated field by a square root of the cutoff.

Specifically put \(H^y=\sum_{l\le s<b}C_s^y\), \(\Omega=H^y|_S\), \(\bar c=n^{-1}\sum_i H_i^y\), and \(z=Q_+^0 H^y\). The warm endpoint telescope gives \(\|Q_-^0 H^y\|\ll N\). Hence the omitted contraction in the passage from (5) to (6) of the preceding reduction obeys
\[
 \left|\big\langle A^*v_L,(Q_-^0 H^y)|_E\big\rangle\right|
 =\left|\big\langle Q_-^0 I_S C v_L,Q_-^0 H^y\big\rangle\right|
 \ll \lambda N .
\]
The associated warm row term and mean correction also cost \(O_\eta(\lambda N)\). Retain the high stationary comparison
\(\mathcal S_H=-\langle A^*C^{-1}v_H,\phi^0(x_b)|_E\rangle-\langle v_H,-x_l|_S\rangle\).
With \(\lambda=N^{-1}\) this proves the same warm reduction with bounded total error:
\[
 \boxed{\displaystyle
 H=\mathcal S_H-\theta\|v\|_1-\langle v_H,\Omega\rangle
        -\bar c\sum v_L-\langle A^*v_L,z|_E\rangle+O_\eta(1).}             \tag{2}
\]
Here \(C^{-1}v_H\) uses only eigenvalues at least \(\lambda\). The \(O_\eta(1)\) term includes the original same-start gap and terminal speed error \(O(1/(\lambda N))\). The hinge uses its exact warm sum \(\Omega\). Its transfer to the full signed score retains the gated charge and its original restorations.

## All receiver rows give one priced vector, before testing against \(v\)

Let \(d=g+(\theta+\bar c)\mathbf1_S\). The physical restriction satisfies
\[
 \boxed{\qquad z|_S=-d+e,\qquad \|e\|=O_\eta(1).\qquad}                  \tag{3}
\]
Indeed on \(S\) the hinge gives \(g+\theta+\Omega=-x_b-|x_a|\), while
\(Q_-^0 H^y=-Q_-^0(y_b-y_l)\) and \(z=H^y-\bar c\mathbf1-Q_-^0H^y\). The exact error is
\[
 e=(-x_l|_S-|x_a||_S) -(Q_+^0(x_b-x_l))|_S
                       +(Q_-^0[(y_b-y_l)-(x_b-x_l)])|_S .
\]
The prefix costs at most the early cold speed, the second term is \(O(N^{-1/2})\) by the persistent receiver's sector phase, and the last is bounded by the same-start cross-floor gap. This vector bound includes every original row and holds before any spectral cut.

The positive eigenvalue equation for \(z\) gives \(A z|_E=B z|_S\). Consequently any receiver direction \(f\) satisfies
\[
 -\langle A^*f,z|_E\rangle=\langle B f,d\rangle-\langle B f,e\rangle .       \tag{4}
\]
In particular at \(\lambda=N^{-1}\) the adverse covariance on the slow branch is
\[
 -\langle A^*v_L,z|_E\rangle
     =H\|v_L\|^2+(\theta+\bar c)\sum v_L+O_\eta(1).
\]
This quantifies the slow covariance required by the full price even if the high receiver component is also large. The equality uses \(\|d\|=O_\eta(N)\). The constant term and the signed projection of \(v\) both matter. To bound the first gate one still needs an independent upper bound on the exterior covariance or its joint contribution with the stationary term.

## A dual exterior energy obstruction for the actual priced vector

Put \(G_E=AA^*=C B-\mathbf1_S\mathbf1_S^*/(4n)\), retaining the constant-mode subtraction. If \(\|e\|\le\epsilon\) is a certified bound in (3), any exterior field \(w\) satisfying \(Aw=-B(d-e)\) must obey, for every real receiver test \(f\),
\[
 \boxed{\quad
 \|w\|\sqrt{\langle f,G_E f\rangle}
     \ \ge\ \langle f,Bd\rangle-\epsilon\|B f\| .\quad}                  \tag{5}
\]
The true \(w=z|_E\) is feasible. In fact the infimum of \(\|w\|\) under these affine constraints and \(\|e\|\le\epsilon\) is exactly
\[
 \sup_{\langle f,G_E f\rangle\le1}
         \big(\langle f,Bd\rangle-\epsilon\|B f\|\big).                  \tag{6}
\]
For proof, at any trial radius \(R\), \(Bd\in A\mathbb B_R+B\mathbb B_\epsilon\) is the feasibility condition, where the first ball is on \(E\) and the second on \(S\). These are compact convex sets, and testing all real \(f\) yields exactly (5) with \(\|w\|\) replaced by \(R\). This also treats directions with zero observation norm. Their constraints must hold for feasibility. If \(\epsilon=0\) and \(Bd\) lies in the range of \(G_E\), (6) reduces to \(\langle Bd,G_E^\dagger Bd\rangle^{1/2}\). This sharpness is for the stated exterior norm relaxation. The real occupation also has a fixed warm trajectory, spatial sign constraints before projecting, and the true terminal field.

For example a direct subspace consequence is
\[
 \|P_L Bd\|\le\sqrt{\lambda}\,\|z|_E\|+\epsilon .
\]
One may use the full operator \(P_L G_E P_L\) to evaluate the cost of all slow directions together, with the same error vector. A lower bound from (5) or (6) can exclude a subclass if it exceeds an independent bound on the true exterior field there. Neither the necessary energy nor the sign of the price-adjusted stationary term has a uniform estimate on the full qualifying class.

## A static sufficient exclusion from a nonnegative receiver test

For \(f\ge0\) on the original \(S\), combine the term \(\bar c\sum f\) in (3) with the positive sector before estimating the exterior. This gives the exact signed identity
\[
 \langle f,g\rangle+\theta\|f\|_1
   =-\big\langle (I-Q_-^0)I_S f,H^y\big\rangle+\langle f,e\rangle.         \tag{7}
\]
The actual \(H^y\) is nonnegative. If \(\nu(f)=\|[-(I-Q_-^0)I_S f]_+\|_\infty\), then the right side is at most \(n\bar c\,\nu(f)+\epsilon\|f\|\). The warm energy identity also gives \(\bar c\le(1+o(1))(b-l)/\sqrt n\): the squared means over the full zero-start horizon sum to at most \(b(1+(n-1)/(nT))\), and Cauchy–Schwarz bounds the sum of means on \([l,b)\). Hence for every \(f\ge0\) satisfying the purely spatial test
\[
 \nu(f)\le \frac{\eta}{2n}\|f\|_1
\]
one necessarily has \(\langle f,g\rangle+(\theta/3)\|f\|_1\le O_\eta(\|f\|)\) at sufficiently large primes. The admissible tests with \(\|f\|\le1\) form a convex set specified using \(S\) and \(K\). For example the displayed spatial bound for \(f=v\) would exclude cofinal qualification at once. Taking \(f\) uniform on \(S\) would exclude a subclass with \(|S|/T\to\infty\), since \(\theta\sqrt{|S|}\to\infty\) there. In the uniform case the spatial test reduces to \(1_S+K1_S+(1+\eta)|S|\mathbf1/n\ge0\) entrywise, using \(I-Q_-^0=(I+K+J_0)/2\). There is no proof that either spatial test holds along all qualifying primes.

## Finite replay

The 1024-bit Arb replay verifies the sector identities, the priced vector and the corresponding exterior constraint on the genuine \(p=181\) and \(p=389\) trajectories. For \(p=389\), the minimum exterior norm for the exact measured vector on \(S\) was about \(12.5639\), and the actual exterior norm was about \(28.6719\). The replay certifies the minimum with the trial \(w=-A^*G_E^{-1}B(d-e)\) on this fixture. The normalized negative leakage \(n\nu(f)/\|f\|_1\) at \(p=389\) was about \(8.7074\) for the original probe and \(7.8982\) for the uniform test. Both exceed the displayed sufficient threshold, as do both tests at \(p=181\). These finite replays verify the identities and give no cofinal exclusion. [Replay script](round-296-priced-receiver-positive-sector-extension-check.py)
