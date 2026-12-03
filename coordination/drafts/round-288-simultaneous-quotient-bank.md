# One signed endpoint price for all R287 quotients

**Status:** coordinator calculation, pending independent review; not an acceptance. Candidate: `cand:delayed-window-negative-tail`. This applies the revised-adjoint idea of the [pending R287 spectral compensation note](round-287-signed-negative-mode-compensation.md); the algebra needed here is rederived. The new step is the simultaneous divisor bank and the localization of its price to within-class variation of the actual sender mask. This does not settle R287 (7).

## Scope and unchanged operands

Take the exact genuine prime decision class of [R287](../../research/gpt-signed-high-component-crossings-287.md): \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(G=\log(2+T)\), \(N_T=T^{1/4}\), fixed energy comparability constants, \(\eta,\varepsilon>0\), \(H\ge\varepsilon N_T\), counting norms. Work at each sufficiently large fixed \(M\) before taking the outer \(M\)-limit. Use the same cold and warm orbits, \(A_t,C_t,O_h,\theta,S,v,a=\mathbf1_E m_0,\nu,f,D_f=aK(\nu Kf)\), \(U=A_b-A_{a_0}\), \(J'\), \(R=R_{J'}\), and \(w'=RD_f\). In particular the spatial compensation is applied against the **whole** \(Q_-O_h\). Keep the complete \(P_M^*\) on all original receivers, including rows with \(z_i\le0\). No inferred contact, surrogate orbit or new receiver is used. The inherited norm or matched scalar activity and first-rectangle conditions are unchanged.

Let \(\mathscr D=\{d\mid n:2\le d\le\max(2,\lfloor\sqrt T\rfloor)\}\). Let \(\Lambda\) be the union of the negative frequencies whose cyclic order divides at least one \(d\in\mathscr D\); use \(P_\Lambda\) for the counting-orthogonal projection. Each such order is itself in \(\mathscr D\). Write \(P_d^{=}\) for its exact-order negative block and \(U_d=P_d^{=}U\). Thus \(P_\Lambda=\sum_{d\in\mathscr D}P_d^{=}\) with disjoint blocks, and \(m=|\Lambda|\le\sum_{d\in\mathscr D}d\le\sqrt T\,T^{o(1)}\) for large primes. All projections respect real vectors because the symbol is even.

## I. Exact compensation and change of gate

Write \(V\) for the orthonormal counting Fourier inclusion for \(\Lambda\), \(B=V^*RV\), \(h=RV B^{-1}V^*w'\), and \(w^\perp=w'-h\) (take \(h=0\) for an empty bank). The R285 spatial Gram inverse bound is \(\|(I_{J'}^*Q_-I_{J'})^{-1}\|\le4\) eventually and \(|J'|=O(\sqrt n)\). Since \(Q_-V=V\), the identity for \(R\) gives
\[
 \|I-B\|\le4\|I_{J'}^*V\|^2\le4|J'|m/n=o(1).
\]
Hence \(h\) is the orthogonal projection of \(w'\) onto the range of \(RV\): \(R\) is a projection, so \((RV)^*(RV)=B\). In particular \(w^\perp\) vanishes on \(J'\), lies in the negative sector, and is exactly perpendicular to the bank. Both its counting norm and \(\|h\|\) are \(O(1)\). Off \(J'\) the correction from the spatial Gram formula in a row of \(RV\) has norm
\(
 O(\sqrt{|J'|/n})\,4\sqrt{|J'|m/n}
\),
using flat **off-diagonal** entries of \(Q_-\). The direct row has norm \(\sqrt{m/n}\). Thus \(\|h\|_\infty\ll\sqrt{m/n}=T^{-5/4+o(1)}\) and \(\|w^\perp\|_\infty\ll G/\sqrt T\).

The exact signed scalar lost is
\[
 \langle h,O_h\rangle
   =\operatorname{Re}\langle V^*w',B^{-1}V^*R Q_-O_h\rangle
   =S_\Lambda+O_{\eta,\varepsilon}(N_T/\sqrt G+N_T m/\sqrt n),
 \quad S_\Lambda=\langle P_\Lambda w',P_\Lambda U\rangle .       \tag{1}
\]
Here the complex inner product conjugates its first argument. For the second equality use the original endpoint bound \(\|Q_-O_h-U\|\ll N_T/G+1+T^{1/16}\) and the R285 whole-occupation compensation \(\|\Pi_{J'}Q_-O_h\|\ll T^{5/28}+N_T/\sqrt G\). These imply \(\|RQ_-O_h-U\|\ll N_T/\sqrt G\) and \(\|U\|\ll N_T\); also \(B^{-1}=I+O(m/\sqrt n)\) and \(\|w'\|=O(1)\).

Define the auxiliary **uniform**-gate height, with exactly the original physical taper, depth, times, zero extension and spatial mask,
\[
 F^0_i=\mathbf1_{i\notin J'\cup S}\sum_{t\in I}\gamma_h(t) C_t(i)
                         \mathbf1_{L_t(i)\le\theta}.
\]
Do not substitute it into the original pair coupling. The full original score is \(\langle w',O_h\rangle\) up to the two gross discarded parts paid by R285 (9). For \(w^\perp\), the uniform gate has discarded gross cost
\(
 (\|w^\perp\|_\infty/\theta)\sum_{i\ne0,t\in I}C_t(i)L_t(i)
 \ll N_T/G
\)
by R285 (7). The spatial mask itself is free for both comparisons: \(w',w^\perp\) vanish on \(J'\) and actual \(C_t\) vanishes on \(S\). In particular **no bound** on the auxiliary adjoint over an atom discarded only by the original relative gate is needed.

For \(E_y^0=\{F_i^0>y\}\), write \(\sigma^\perp(y)=\langle w^\perp,\mathbf1_{E_y^0}\rangle\). Every tested class-average vector \(\mathcal A_d\mathbf1_{E_y^0}\) is exactly orthogonal to \(w^\perp\): its negative frequencies are in the bank, and \(w^\perp\) has no other sector. Apply the within-class tests of R287 (1)–(5), now to this auxiliary height and adjoint, and let \(B^\perp(y)\) be the minimum of the smaller-side bound and all their centered bounds. No class mean term is needed in those auxiliary bounds. The run argument and the simultaneous order argument apply as written, since they are about arbitrary fixed counting rows; the order set may still be the R286 positive-run units. Use the strict auxiliary residual
\[
 \mathcal R_\perp=\{0\le y<\max_i F_i^0:B^\perp(y)>N_T/[G^2(y+1/n)]\}.
\]
On its complement the integrated net costs \(O(N_T/G)\) by the same logarithmic integral. The pointwise bound \(F^0_i\ll T^{3/4}\) uses the same \(W\)-cap as the original: \(O_h(i)\le |I| W_i/(a_0\alpha)\) and \(W_i\le B_p\ll1\) off \(J'\). Consequently the original \(Z_{287}=U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}(y)\,dy\) satisfies
\[
 Z_{287}-P_M^*=
 \int_{\mathcal R_\perp}\sigma^\perp(y)\,dy+S_\Lambda-P_M^*
       +O_{\eta,\varepsilon}(N_T/\sqrt G+N_T m/\sqrt n).          \tag{2}
\]
In fact \(Z_{287}=\langle w',F\rangle-E_{\rm few}-E_{287}\), with original \(F,E_{\rm few},E_{287}\). Equation (2) compares **whole signed scores**, not the gross crossings individually and not the same height subsets after a different spatial adjoint or gate. The auxiliary integrand still counts both signs: it is \(\sum_{i\in E_y^0}[w_i^\perp]_+-\sum_{i\in E_y^0}[-w_i^\perp]_+\). There is no new short-bin pairing assertion. If transferred to the donor residual, all signed score differences enter with coefficient two. The original full price is subtracted once.

## II. Only within-class sender variation can produce a substantial endpoint price

Write \(e_M=M^{-1}+1/\log(2+M)\). The R284 bound after (9) is \(\limsup_{p\ {\rm qualifying}}\|\nu Kf+v\|\ll_{\eta,\varepsilon}\sqrt{e_M}+e_M\). Therefore replace \(D_f\) in \(S_\Lambda\) by \(-aKv\) at at most that prime-limsup cost in \(N_T\) units, since \(0\le a\le1\) and \(K\) is a contraction. Removing the correction from the \(Q_-I_{J'}\) columns in \(w'=RD_f\) costs \(O(N_T\sqrt{m|J'|/n})\): their coefficient vector has bounded norm by the spatial Gram inverse, and the bank restriction of the columns has squared Frobenius norm \(m|J'|/n\). Thus \(S_\Lambda\) equals \(-\sum_{d\in\mathscr D}\langle v,K(aU_d)\rangle\) up to these errors.

The phase in a given term belongs to the **exact-order block** \(U_d\), not the whole \(d\)-periodic projection of \(U\). In particular \(U_d\) is \(d\)-periodic. Put \(a_d=\mathcal A_d a\) where \(\mathcal A_d\) averages the translations by \(d\). Since \(K\) commutes with those translations, \(K(a_d U_d)\) is also \(d\)-periodic, and has sup norm at most \(\sqrt{d/n}\|U_d\|\) by contraction and \(0\le a_d\le1\). The genuine hinge contains only sites with \(-x_b(i)>\theta\) off mark, so \(\|v\|_1\le\sqrt{|S|}\le\|x_b\|/\theta\ll T^{3/4}\). The **whole class-mean piece** of the price is therefore at most
\[
 \|v\|_1\sum_{d\in\mathscr D}\sqrt{d/n}\|U_d\|
 \le \|v\|_1\sqrt{\frac{\sum_{d\in\mathscr D}d}{n}}\|U\|
 = O(T^{-1/4+o(1)}),                                               \tag{3}
\]
using the disjointness of the exact-order blocks. This argument does not presume the actual sender mask or height is nearly periodic.

There is a further localization. For a class \(c\bmod d\) let \(V_{d,c}\) be the within-class variance of \(a\), averaged over its \(n/d\) sites. Put \(\zeta=1/(\tau(n) G^2)\), with \(\tau(n)\) the number of divisors, and let \(B_d\) be the union of the classes with \(V_{d,c}>\zeta\). For each \(d\), because \(U_d\) is constant on a class,
\[
 \|(a-a_d)U_d\mathbf1_{B_d^c}\|^2\le\zeta\|U_d\|^2.
\]
After testing \(K\) against \(v\), the sum of these costs is at most \(\sqrt{\tau(n)\zeta}\|U\|=O(N_T/G)\). Moreover \(\sum_c V_{d,c}\le\sum_c \operatorname{mean}_c a^2\le d|E|/n\). By the unchanged lower donor height cut, \(|E|\ll_{\eta,M}T^{5/2}\): use \(\|U\|+\|x_b\|=O(N_T)\) and \(s'>M^{-3}/T\) on \(E\), with \(s'=|U|\) off \(S\) and \(s'=-x_b\) on \(S\). It follows that
\[
 \#\{c:V_{d,c}>\zeta\}
    \le \zeta^{-1}d|E|/n\ll_{\eta,M}\tau(n)G^2
 \qquad(d\in\mathscr D).
\]
Thus it suffices to retain the signed covariance
\[
 L_\Lambda=-\sum_{d\in\mathscr D}
              \langle v,K[\mathbf1_{B_d}(a-a_d)U_d]\rangle .        \tag{4}
\]
Even allowing all the tested divisors, the number of divisor/class pairs in (4) is \(T^{o(1)}\), for fixed \(M\); **this is not a bound on the number of physical sites** or on the size or sign of (4). Combining (1)–(4) gives
\[
 \limsup_{p\ {\rm qualifying}}
 \frac{\left|Z_{287}-\int_{\mathcal R_\perp}\sigma^\perp(y)\,dy
                    -L_\Lambda\right|}{N_T}
 \ll_{\eta,\varepsilon}\sqrt{e_M}+e_M .                          \tag{5}
\]
In particular the iterated positive-part assertion in R287 (7) is equivalent to the one with the new integral plus (4) minus the same \(P_M^*\), since positive part is 1-Lipschitz and \(e_M\to0\). The bank arithmetic, the uniform gate and the variance cutoff are simultaneous; no level-dependent spectral transfer is used.

The earlier uniform Fourier-coefficient bound on \(w'\) also follows directly from the support of \(D_f\): for a negative counting character \(\chi_\xi\), its coefficient is \(O_{\eta,\varepsilon,M}(\sqrt{|E|/n}+\sqrt{|J'|/n})=O_{\eta,\varepsilon,M}(T^{-1/4})\). For every fixed \(0<\kappa<1/2\), the union of exact-order blocks with \(d\le T^{1/2-\kappa}\) has at most \(T^{1/2-\kappa+o(1)}\) modes. Their signed piece of \(S_\Lambda\) is \(O_{\eta,\varepsilon,M}(N_T T^{-\kappa/2+o(1)})\) by Cauchy–Schwarz. One may restrict (4) to \(d>T^{1/2-\kappa}\) in (5): the replacement, compensation, class-average and variance arguments apply to that sub-bank, and the omitted price is already subscale. All such small orders remain removed from the auxiliary adjoint.

## What remains

Prove the upper payment for the two **joint** terms in (5) against the full \(P_M^*\). Neither the high-complexity auxiliary levels nor the covariance on the irregular classes is known to have the required sign. If there are no tested orders above \(T^{1/2-\kappa}\), the endpoint price is negligible, but the auxiliary integral still needs to be paid. No result here establishes the growing-energy estimate, ordered Jacobi pairing, or the ordinary theta limit.

## Finite checks and existing acceptance

The companion checker uses 1024-bit Arb on eight inherited physical allocations at \(p=53,97,181\), with both the prescribed divisor bank and a wider **finite-only** diagnostic bank (16 rows total). At the prescribed cutoff the only divisor is 2; the wider banks at 97 and 181 exercise six and nine negative modes, respectively. The checker verifies the compensating Gram solve against the entire tapered occupation, the exact signed transfer between the two different gates with a common full price, the zero class means and a logged layer cut (using just smaller-side and centered \(L^1\) tests there), and the disjoint-order endpoint, mean, and variance decomposition. Algebraic residuals are enclosed at tolerance \(10^{-50}\); unresolved interval ties at this tolerance are treated only as finite replay ties. The exact lost price is positive on the prescribed 53 main level case (about \(0.04715\)) and negative on the prescribed 181 main level case (about \(-0.00474\)). Its sign cannot be dropped by the compensation identity. These checks do not test asymptotic qualification, or the sign of the normalized residual.

From the root, replay and compare the archive:

~~~sh
set -o pipefail
.venv/bin/python -B coordination/drafts/round-288-simultaneous-quotient-bank-check.py \
  | cmp - coordination/drafts/round-288-simultaneous-quotient-bank-interval.jsonl
~~~

R287 remains the latest acceptance. Its original byte-for-byte interval replay and recorded file hashes were reverified; no acceptance, mission export, or provider dispatch is implied by this draft.
