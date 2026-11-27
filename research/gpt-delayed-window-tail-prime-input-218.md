# Round 218 · The prime input for the delayed-window tail

Worker research draft for `cand:delayed-window-negative-tail`. The all-prime tail remains open. A failing prime sequence must have at least a \(1/2-o(1)\) fraction of the squared mass of its terminal Mellin magnitude in within-block variation, on the actual square positions of length-\(\asymp T\) additive blocks in a suitable affine ordering. Equations (G)–(I) prove this restriction. Equation (J) gives the remaining signed estimate with the full positive occupation.

## Original window and endpoint reduction (mathematical proof)

Let \(Q=(\mathbb F_p^\times)^2\), \(p\equiv1\bmod4\) prime, \(n=|Q|=(p-1)/2\). Use counting Euclidean norms on \(\widehat Q\), the unitary inverse multiplicative transform \(\mathcal U\) to \(Q\), and \(s(x)=\chi_p(1-x)\), with the quadratic character zero at zero. Thus \(\mathcal U e_0=\mathbf1/\sqrt n\), \(K=\mathcal U^*s\mathcal U\), \(J=\mathbf1\mathbf1^*/n\), \(K^2=I-J\). The even real kernel has entries bounded by \(\sqrt p/n\). Indeed a frequency character lifts to two multiplicative characters of the full group, and its kernel numerator is the half-sum of their Jacobi sums against \(\chi_p\). For the nonexceptional lifts each has modulus \(\sqrt p\) by the Gauss-sum quotient, and the trivial and quadratic exceptions have modulus one. All subsequent asymptotics refer to \(T=\lceil n^{1/3}\rceil,\ \tau=1/T,\ a=\lfloor\sqrt T\rfloor,\ b=4T,\ d=b-a\).

Use \(z_0^\rho=0,\ \phi_t^\rho(i)=\sqrt{(z_t^\rho(i))^2+4w_i^\rho},\ z_{t+1}^\rho=(z_t^\rho+K\phi_t^\rho)/2\), with \(w_0^\rho=1,\ w_{i\ne0}^\rho=\rho/n,\ \rho\in\{0,\tau\}\). Write \(y_t^\rho=\sqrt n z_t^\rho,\ \psi_t^\rho=\sqrt n\phi_t^\rho,\ A_{\pm,t}^{*,\rho}=(\psi_t^\rho\pm y_t^\rho)/2\). In \(U=d^{-1}\sum_{t=a+1}^b A_{+,t}^{*,\tau}\), \(E=(K(y_b^\tau-y_a^\tau)+\psi_b^\tau-\psi_a^\tau)/(2d)\), put \(F=E-U\). Define, off the mark,
\[
 C_i=|y_a^0(i)|+\sum_{a<t<b}A_{+,t}^{*,\tau}(i).
\]
Only the endpoint heights in the reduction are evaluated at zero floor.

The family of original tail claims, for every fixed \(\eta>0\), is equivalent to
\[
 \sup_{\substack{v\ge0,\ v_0=0\\\|v\|_2\le1}}
 \left\{-\frac{\langle y_b^0,v\rangle}{d}
       -\left\langle C/d+\eta\mathbf1,v\right\rangle\right\}
 =o(n^{1/4}).                                                     \tag{A}
\]
The zero test is admitted. This is the Euclidean norm of the positive part. Squaring accounts for the exponent in the mission.

Here are the error estimates underlying (A). For \(W=\sum_i w_i^\rho\) and \(g_t=\|\psi_t^\rho\|_1/(2n)\), the parallelogram law gives
\(\|z_{t+1}^\rho\|^2-\|z_t^\rho\|^2=2W-2g_t^2-\|z_{t+1}^\rho-z_t^\rho\|^2\).
In particular \(\sum_{t<N}g_t^2\le NW\). With \(P_\pm=(I-J\pm K)/2\), one has \(P_-(z_{t+1}-z_t)=-P_-A_{+,t}\) and \(P_+(z_{t+1}-z_t)=P_+A_{-,t}\) in unscaled units. Shifting the time endpoints gives \(-F=R_+=(J+P_+)\overline{A_{+}^{*,\tau}}\), with average over \(a\le t<b\). The complementary base row \(L_+\) has nonnegative spectrum, mean one, \(h=L_+(0)\sim\sqrt{n/2}\), and \(\|L_+\|_2=O(\sqrt n)\). Its physical row is one at 1 and \(2/(\sqrt p+1)\) at \(s=+1\), with nontrivial spectrum \(1+(\lambda_k-1)/(\sqrt p+1)\), \(\lambda_k=\sum_{x\in Q}s(x)k(x)\). Pairing it with \(R_-=(J+P_-)\overline{A_-^{*,\tau}}\) gives \(n\overline g\) by orthogonality. Returning \(R_-\) to its raw average costs \(O(\|\Delta z\|/d)=O(d^{-1/2})\) in that pairing after division by \(n\), since nonexpansiveness gives \(\|\Delta z\|\le\|z_d\|\le\sqrt{2Wd}\). Thus \((h/\sqrt n)\overline{A_-^\tau(0)}\le\overline g+O(d^{-1/2})\). Energy gives \(\overline g\le1+O(T^{-1/2})\), using \(\|z_a\|^2\le2Wa\). The unscaled mark product \(A_{-,t}^\tau(0)A_{+,t}^\tau(0)=1\), Cauchy–Schwarz in time, and the endpoint error at the mark give \(R_+(0)/\sqrt n\ge1/\sqrt2-O(T^{-1/2})\). The mark makes zero contribution eventually.

The terminal speed bound is unnecessary for (A). At the positive floor let \(r_t=Ky_t^\tau-(I-J)\psi_t^\tau=-2K(y_{t+1}^\tau-y_t^\tau)\). Nonexpansiveness bounds every unscaled increment by the initial norm, at most \(\sqrt W\). Thus \(\|r_b-r_a\|^2/d^2=O(n^{1/3})\). Direct substitution gives
\[
 F=\frac{A_{-,b}^{*,\tau}-\psi_a^\tau-\sum_{a<t<b} A_{+,t}^{*,\tau}}d
   -\frac{g_b-g_a}{d}\mathbf1+\frac{r_b-r_a}{2d}.
\]
The scalar error is \(O(T^{-1/2})\) by Cauchy–Schwarz and energy. The off-mark endpoint activation errors against \((-y_b^\tau)_+\) and \(|y_a^\tau|\) are at most \(\sqrt\tau,2\sqrt\tau\), respectively. For the endpoint change of floor put \(D=z_t^\tau-z_t^0,\ V=\phi_t^\tau-\phi_t^0\). Coordinatewise Cauchy–Schwarz on \((z,2\sqrt w)\) gives \(\|V\|^2\le\|D\|^2+4\tau(1-1/n)\). The parallelogram law for \((D+KV)/2\) gives \(\|z_t^\tau-z_t^0\|^2\le2t\tau(1-1/n)\). Both endpoint changes divided by \(d\) have combined squared cost \(O(n(a+b)\tau/d^2)=O(n^{1/3})\). Altogether \(F= ((-y_b^0)_+-C)/d+e+u\) off the mark, \(\|e\|=O(n^{1/6}),\ \|u\|_\infty=o(1)\). At positive threshold the hinge is unchanged when \((-y_b^0)_+\) inside this model is replaced by \(-y_b^0\), since \(C\ge0\). Absorb \(u\) using the opposite comparison at \(\eta/2\), and use the 1-Lipschitz positive part for \(e\), in both directions. This proves (A).

## A single Legendre sum for the marked input (mathematical proof)

The zero-floor map has only one inhomogeneous input. At \(0\le t<b\) put \(D_t(0)=0,\ D_t(i)=\operatorname{sgn} y_t^0(i)\) elsewhere, with \(\operatorname{sgn}0=0\), and let \(\gamma_t=\psi_t^0(0)\). Then
\[
 y_{t+1}^0=L_t y_t^0+\tfrac12\gamma_t K e_0,\qquad
 L_t=(I+KD_t)/2 .
\]
For any test in (A), form the backward vectors \(u_b=v,\ u_t=(I+D_tK)u_{t+1}/2\). They have norm at most one. Extend \(\mathcal U u_{t+1}\) by zero from \(Q\) to the **whole additive prime field**, and put
\[
 f_v(x)=\frac1d\sum_{t=0}^{b-1}\frac{\gamma_t}{2\sqrt n}\,
               \Re\big(\widetilde{\mathcal U u_{t+1}}(x)\big),
 \qquad c(x)=\chi_p(1-x).
\]
Testing each step and telescoping from zero gives the exact real identity
\[
 \langle y_b^0,v\rangle/d=\sum_{x\in\mathbb F_p}c(x) f_v(x).        \tag{B}
\]
There is no linearization error at a change of sign. The diagonal records the actual orbit before the update. In particular this is a statement about one fixed Jacobi column, tested against the accumulated adjoint response. Its Fourier representation as the restriction of the *affine Legendre symbol* to \(Q\) is the arithmetic feature absent from the Walsh construction.

The bound \(\|f_v\|_{\ell^2(\mathbb F_p)}\ll1\) is uniform in \(p,v\). To check the time weight, write \(y_t^0=\sum_{j=1}^{t}2^{-j}K\psi_{t-j}^0\). The entry estimate gives \(\sum_{t<b}|y_t^0(0)|\le2\sqrt p\sum_{t<b}g_t\le 2b\sqrt p\), by the energy budget at floor zero. Since \(\gamma_t\le2\sqrt n+|y_t^0(0)|\) and \(b/d=O(1)\), the norm estimate follows by unitarity and the triangle inequality. Thus an absolute error \(o(p^{1/4})\) in the unnormalized character sum is affordable, uniformly in the nonnegative unit-ball receiver. An \(O(p^{1/4})\) error is at the decision scale.

For each fixed threshold one may restrict (A) and all the suprema below to tests supported in
\[
 I_\eta=\{i\ne0:-y_b^0(i)>C_i+\eta d\}.
\]
Indeed the maximizing vector in (A) has precisely that support when the hinge is nonzero. One may equally use the larger set with \(-y_b^0(i)>\eta d\), whose size is \(O_\eta(n/T)\) by energy. Replacing \(C\) by zero on that set would be a stronger requirement.

## What prime arithmetic removes (mathematical proof)

Use additive progressions in the position variable \(x\), after extending \(f_v\) by zero. The following estimates apply even when \(v\) and the choice of direction depend on the prime.

**Block means.** Order \(\mathbb F_p\) as \(\omega+jh\), \(0\le j<p,\ h\ne0\). Take \(m=\max(1,\lfloor\sqrt p/\log(2+p)\rfloor)\) consecutive blocks with endpoints \(\lfloor jp/m\rfloor\) in this ordering. Let \(P\) be orthogonal projection onto the block constants. Choose a cyclic offset \(\omega\) minimizing \(\|Pc\|^2\), breaking ties arbitrarily. Then
\[
 \|Pc\|^2\le m-1,\qquad |\langle c,Pf_v\rangle|\ll\sqrt m=o(n^{1/4}).
                                                                    \tag{C}
\]
Indeed for two distinct additive translates of \(c\) the complete inner product is \(-1\). This follows by the bijection \(x\mapsto(x-A)/(x-B)\) from \(x\ne B\) to all elements except 1, using \(\chi((x-B)^2)=1\) there. The self-inner product is \(p-1\). Thus the average over offsets of the squared sum on an interval of length \(l\), divided by \(l\), is \(1-l/p\). Summation over the blocks gives exactly \(m-1\). This uses the distinctness of \(jh\) for the whole progression. No choice of offset depends on the orbit.

**Individual details, including the critical length.** Bisect each block into consecutive halves (floor and ceiling) until the leaves have length one. At an internal node with children \(I_1,I_2\) of lengths \(l_1,l_2\), let
\[
 H_\nu=\sqrt{\frac{l_2}{l_1+l_2}}\frac{\mathbf1_{I_1}}{\sqrt{l_1}}
     -\sqrt{\frac{l_1}{l_1+l_2}}\frac{\mathbf1_{I_2}}{\sqrt{l_2}} .
\]
These Haar vectors and the normalized block indicators form an orthonormal basis by disjointness or nesting and dimension count. Burgess's prime-modulus bound with \(r=2\) gives, for every \(\epsilon>0\),
\[
 \sup_{I}\frac{|\sum_{x\in I}\chi_p(1-x)|}{\sqrt{|I|}}
       \ll_\epsilon p^{3/16+\epsilon},\qquad
 \max_\nu |\langle c,H_\nu\rangle|\ll_\epsilon p^{3/16+\epsilon}.       \tag{D}
\]
Here \(I\) may be **any** progression \(x_0+jh,\ 0\le j<l\le p,\ h\ne0\): multiplying by \((-h)^{-1}\) leaves a translated consecutive character sum up to a constant sign. The usual all-length Burgess estimate has numerator \(O_\epsilon(l^{1/2}p^{3/16+\epsilon})\). Using its short-length version and Pólya–Vinogradov in the longer range gives the same statement. In particular the unit flat vector on a single length-\(\asymp\sqrt p\) progression costs \(o(p^{1/4})\), even with arbitrary location and direction. [Treviño, prime-modulus Burgess inequality](https://arxiv.org/abs/1412.3062)

Fix \(0<\delta<1/8\). Any \(M\le p^{1/8-\delta}\) details, selected after seeing the orbit and the receiver, contribute in **total absolute value**
\[
 \sum_{\nu\ {\rm selected}}|\langle c,H_\nu\rangle\langle f_v,H_\nu\rangle|
   \ll_\epsilon \sqrt M\,p^{3/16+\epsilon}\|f_v\|_2
   \ll_\epsilon p^{1/4-\delta/2+\epsilon}=o(n^{1/4})                \tag{E}
\]
upon taking \(0<\epsilon<\delta/2\). The same bound applies to the projection onto any such number of disjoint normalized progression indicators (also with different directions). This proves an exclusion for coherent contributions of that form. The result uses the Burgess cancellation for this prime symbol, beyond symmetry, reflection, and the Jacobi entry bound.

**Signed estimate after the marked-input reduction.** For a concrete version set \(h=1,\ M=\lfloor p^{1/10}\rfloor\), discarding at most all available details. In each test discard the \(M\) largest absolute products in (E), and denote the remaining detail indices by \(\mathcal D(v)\). For every fixed \(\eta>0\), the open estimate is
\[
 \sup_{\substack{v_0=0,\ v\ge0,\ \|v\|_2\le1\\
                  {\rm supp}\,v\subseteq I_\eta}}
 \left\{
  -\sum_{\nu\in\mathcal D(v)}\langle c,H_\nu\rangle\langle H_\nu,f_v\rangle
  -\sum_{i\ne0}(\eta+C_i/d)v_i
 \right\}=o(n^{1/4}).                                               \tag{F}
\]
The zero test makes this supremum nonnegative. By (B)–(E), its difference from the supremum in (A) is \(o(n^{1/4})\), uniformly in the tests; (F) is necessary and sufficient as a family in \(\eta\). It is enough, equivalently, to check the left objective only at the single explicit receiver obtained by normalizing \((-y_b^0/d-C/d-\eta)_+\) off the root, or taking zero if it vanishes. That test maximizes (A). In (F) the block means, and even the largest individual fine-scale products up to the stated count, have already been paid for. The unknown part is their **remaining signed sum after the actual occupation and fixed threshold are charged**. A power-law bound on all unsigned coefficients or a gap for every sparse compression would be stronger. Equations (C)–(E) give no bound at the required scale on a sum of many small terms aligned with the nonlinear history.

## Square orders and the Walsh comparison (mathematical proof)

For \(q=r^2\), \(r\) an odd prime, take \(c_q(x)=\chi_q(1-x)\). For the additive line \(\mathbb F_r\), all its elements except 1 have \(c_q(x)=1\), because all nonzero subfield elements are squares in the extension. The unit vector \(\mathbf1_{\mathbb F_r}/\sqrt r\) therefore has pairing \((r-1)/\sqrt r\sim q^{1/4}\). Even with support restricted to \(Q\), the unit vector on \(\mathbb F_r^\times\) has pairing \((r-2)/\sqrt{r-1}\). On reversing the multiplier sign this is a *negative* pairing of the decision size. In that field (D) fails already on one length-\(\sqrt q\) progression. Also no single nonzero step orders all \(q\) elements: it repeats after \(r\) steps. The complete mean of \(c_q\) on every other parallel subfield line is \(-1/r\), by the quadratic norm polynomial with two distinct conjugate roots, or by the elementary complete quadratic sum. Projection onto the \(r\) line constants has squared norm \(((r-1)^2+r-1)/r=r-1\). Thus the critical component survives in the corresponding subfield averaging operation.

The given square-order repair obstruction concerns the **pinned** opposite row. For \(\theta_-=(r+1)/2\), a repaired feasible row with mark at least \(\sqrt n\) and mean \(1+\Delta\) must satisfy \(\Delta\ge\sqrt n/\theta_- -1\to\sqrt2-1\). This need not imply failure of the unpinned tail by itself. The subfield pairing above identifies a precise step that cannot be used to transfer the prime argument, without asserting it is the actual square receiver.

For the Walsh construction the rank-one orbit expansion before (B) still holds with its own marked column. The representation of that column by \(x\mapsto\chi_p(1-x)\) in the cyclic Mellin basis, followed by the additive-prime-field estimates (C)–(E), is additional structure. On its invariant five cells the Walsh \(R_+\) has mean \(g\le1+o(1)\), mark \((1+o(1))\sqrt n\), and is orthogonal to the centered indicator of the distinguished block of size \(m_0=\sqrt{n/2}\). Hence its other \(m_0-1\) block entries are at most \(1-\sqrt2+o(1)\). This puts the Walsh failure on the named \(n^{1/4}\) **norm** scale. There is no corresponding multiplicative-prime-field assertion for this reflection.

## Terminal contrast at the original \(T\) (mathematical proof)

There is a further restriction at the *receiving* end. It applies to all blocks in a partition at once, with no restriction on their number. It can be composed with the preceding estimate on the marked input.

Partition the additive ordering \(\omega+jh\) into \(\lfloor p/T\rfloor\) balanced consecutive intervals \(B\), each of length \(\asymp T\). We need to sample *inside* \(Q\). There is an ordering, chosen from the field alone, for which simultaneously on **every** block
\[
 |B\cap Q|=(\tfrac12+o(1))|B|,\qquad
 |B\cap Q\cap\{c=+1\}|=(\tfrac14+o(1))|B|.                         \tag{G}
\]
In fact a proportion \(1-o(1)\) of the affine orderings works with an error tending to zero. Here \(T\) is also used as a position-block length; the time window stays as prescribed.

For the two single characters \(\chi(x)\), \(\chi(1-x)\), the \(r=6\) Burgess bound divided by block length is \(O_\epsilon(|B|^{-1/6}p^{7/144+\epsilon})=O_\epsilon(p^{-1/144+\epsilon})\), for every ordering. For the *product* we use a separate sixth moment, not Burgess for a quadratic polynomial on a short interval. Choose \(\omega\) uniformly and \(h\) uniformly nonzero, independently. Absorb the fixed starting index of one block into \(\omega\), and put \(A=\omega/h,\ D_0=(1-\omega)/h\). The pair \((A,D_0)\) is uniform on \(A+D_0\ne0\) by inversion of this change of variables. The product along the block is \(\chi(A+j)\chi(D_0-j)\). For \(l=|B|\),
\[
 \mathbb E_{\omega,h}\left|l^{-1}\sum_{j<l}
       \chi(A+j)\chi(D_0-j)\right|^6\ll l^{-3}+p^{-1}.
\]
Indeed removing the conditioning costs at most \(p/(p-1)\) because the sixth power is nonnegative. Expand under *independent* uniform \(A,D_0\). There are \(O(l^3)\) six-tuples with all multiplicities even, each contributing at most one. For any other tuple, each of the two independent complete averages is \(O(p^{-1/2})\) by the quadratic-character Weil bound for a nonsquare polynomial of degree at most six. Repeated roots can be removed in pairs with at most six exceptional inputs. The product of the averages is \(O(p^{-1})\). This gives the displayed moment. Markov and the union bound over \(O(p/T)\) blocks show the probability of even one product average exceeding \(p^{-1/100}\) in absolute value is \(O(p^{6/100}(p/T)(T^{-3}+p^{-1}))=o(1)\). Expanding the two membership indicators, with an error of at most two exceptional positions per block, proves (G). For a deterministic choice, minimize the maximum absolute product average over \((h,\omega)\) and break ties lexicographically. [Burgess inequality and the Weil estimate used in its moment method](https://arxiv.org/pdf/1412.3062)

In the rest of this section use \(B_Q=B\cap Q\) and \(B^+=B_Q\cap\{c=+1\}\) for such an ordering. Thus \(|B^+|/|B_Q|=1/2+o(1)\) uniformly. This is a relative density **among the actual Mellin positions**. Zeros artificially introduced outside \(Q\) cannot account for the variance conclusion below.

Let \(\mathcal T\) denote \(\mathcal U\) followed by zero extension to \(\mathbb F_p\). For its real-domain adjoint use the real part of the complex inner product. Put \(X=A_{-,b}^{*,0}\) **including its mark**, \(u=\mathcal T X\), and \(\Delta_b=y_{b+1}^0-y_b^0\). The exact projection identity already proved gives \(P_+ X=P_+\Delta_b\). In positions,
\[
 \|\mathbf1_{\{c=+1\}}u\|_2\le\|\Delta_b\|_2\le\sqrt n.              \tag{H}
\]
The last inequality uses only nonexpansiveness and the first increment at floor zero. The stronger draft speed bound would improve it. Positions outside \(Q\) are already zero in \(u\).

At a failure sequence for (A) one has \(\|u\|=\|X\|\gg d n^{1/4}\), since on its bulk negative sites \(X=-y_b^0\), and both credits in (A) are nonnegative. Hence the part in (H) is \(o(\|u\|)\). If \(P_{\rm blk}\) takes means on the sets \(B_Q\), acting on \(Q\), Cauchy–Schwarz on the complement of \(B^+\) in every \(B_Q\) gives
\[
 \|P_{\rm blk}|u|\|\le
   \sqrt{\max_B(1-|B^+|/|B_Q|)}\,\|u\|+\|\mathbf1_{\{c=+1\}}u\|.
\]
By orthogonality, the following holds along the failure sequence for every partition satisfying (G), uniformly for a common discrepancy tending to zero.
\[
 \sum_B\sum_{x\in B_Q}\big(|u(x)|-\operatorname{mean}_{B_Q}|u|\big)^2
      \ \ge\ (\tfrac12-o(1))\,\|u\|_2^2 .                             \tag{I}
\]
This excludes terminal modes of approximately block-constant magnitude, even allowing arbitrary phases and arbitrarily many blocks. It places a necessary shape restriction on a failing prime sequence; an oscillatory magnitude can still satisfy it.

Here is the least estimate after using **both** ends. Once (G) makes every \(B^+\) nonempty, define the linear map
\[
 (Dz)(x)=z(x)-|B^+|^{-1}\sum_{x'\in B^+}z(x'),\qquad x\in B_Q .
\]
Set \(D=0\) outside \(Q\). For all large primes \(\|D\|\le1+\sqrt3\). It annihilates every block-constant function. Moreover \(\|(I-D)u\|\le\sqrt3\|\mathbf1_{\{c=+1\}}u\|\le\sqrt{3n}\), by Cauchy–Schwarz on each \(B^+\). Thus the whole terminal pairing in (A) can be read from the differences of \(u\) **within those blocks** with \(O(\sqrt n/d)=o(n^{1/4})\) error for a unit test.

In detail, set \(N_b=\{i\ne0:y_b^0(i)<0\}\) and
\[
 w(v)=\mathbf1_{N_b}\mathcal T^*D^*\mathcal T v .
\]
Here the starred transform takes the real adjoint as specified above. For \(v\) supported on \(I_\eta\), \(-\langle y_b^0,v\rangle=\langle X,v\rangle\). On replacing \(u\) by \(Du\) this is \(\langle X,\mathcal T^*D^*\mathcal T v\rangle+O(\sqrt n)\). Since \(X=-\mathbf1_{N_b}y_b^0+X_0e_0\), the latter pairing differs from \(-\langle y_b^0,w(v)\rangle\) by \(O(X_0)\). The mark satisfies \(X_0=O(\sqrt n\log(2+T))\). To check the instantaneous bound used here, compare two times \(k,k+j\) by the parallelogram identity. At equal floors \(\|z-z'\|^2-\|\phi-\phi'\|^2\ge0\) coordinatewise, and the missing constant projection contributes \(2(g_{k+j}-g_k)^2\) to the loss. Summing gives \(\sum_{k<N}(g_{k+j}-g_k)^2\le\|z_j\|^2/2\le j\) at floor zero. Adjacent blocks of length \(j\) therefore have mean difference at most one, and doubling changes a block mean by at most \(1/2\). Doubling the block starting at \(t\) from length one to \(2^{\lceil\log_2 t\rceil}\) and applying the initial energy budget bounds \(g_t\le\sqrt2+\lceil\log_2t\rceil/2\) for \(t\ge1\). Inserting this bound in the geometric convolution for \(y_b^0(0)\) proves the mark claim. Both errors divided by \(d\) are \(o(n^{1/4})\). [Instantaneous mass proof](astra-iterate-8.md)

Consequently the sharper form of (F) is the following single signed test. Use the receiver \(v_\eta\) specified immediately after (F). Use the deterministic affine ordering in (G) for the terminal blocks; the input blocks in (C) still use \(h=1\). Compute \(f_{w(v_\eta)}\) by the backward recursion in (B) from \(w(v_\eta)\). Its counting norm is \(O(1)\), since \(\|w(v_\eta)\|\le1+\sqrt3\); the backward test can have either sign. Define \(\mathcal D(w)\) by the same deletion rule as (F), now using \(f_w\). Then the least remaining estimate in this report is
\[
 \boxed{\displaystyle
 \left[-\sum_{\nu\in\mathcal D(w(v_\eta))}
       \langle c,H_\nu\rangle\langle H_\nu,f_{w(v_\eta)}\rangle
       -\sum_{i\ne0}(\eta+C_i/d)(v_\eta)_i\right]_+
       =o(n^{1/4})\qquad(\text{every fixed }\eta>0).}                 \tag{J}
\]
The **credit is against the original nonnegative \(v_\eta\)**. None is taken against the signed terminal contrast test. The left side differs from the model hinge norm in (A) by \(o(n^{1/4})\), because (B) is linear in its terminal test and (C)–(E) are uniform on bounded balls. Thus (J) is equivalent to the requested family at its exact scale. The within-square sampling theorem (G) removes every terminal block constant, independent of the size or sign of those constants. At square order the cyclic additive ordering behind (G) does not exist. On a subfield progression of length \(T<r\) avoiding 0 and 1 the favorable set for the reversed multiplier is empty, so the contrast cannot be formed there. At length \(r\), (D) fails by the explicit line sum above. The Walsh reflection has no identified affine Legendre symbol or arithmetic sampling sets \(B^+\). This argument supplies neither a prime bound for the dense signed residual in (J) nor an actual prime counterexample.

## Checks of the coordinator drafts

**Mathematical proof and source audit.** The endpoint, mark, and temporal mass steps used above were derived explicitly. The following checks locate the dependencies and one finite exception.

- **Negative spectrum.** \(R_+=U-E\) follows by projecting the increment and shifting the summation once. In the padding formula \(B=\mathbf1-\ell/\ell_0\), however, \(\ell_0=\#\{x\in Q:s(x)=+1\}/n=(n-2)/(2n)\). At the eligible prime \(p=5\) it vanishes, so \(B\) and the ensuing formula for the pinned \(Y\) are undefined there. Pinning by that formula requires \(p>5\); \(E,U\) themselves remain defined at 5. This does not affect an asymptotic statement. There is also a replay limitation: the linked pinned checker constructs the projected row and repairs it, but does not form \(U,E\) separately or print the cited pointwise \(R_+=U-E\) residual and both pre-pin diagnostics. I did not use that numerical table. [Negative-spectrum draft](../coordination/roadmaps/delayed-window-negative-spectrum.md) · [Pinned checker](../coordination/roadmaps/delayed-pinned-fourier-check.py)
- **Terminal occupation.** For the averaged nonexpansive update, the firm inequality summed along lag \(j\) gives \(\sum_{k<N}\|\delta_{k+j}-\delta_k\|^2\le2Wj\) in unscaled units. Jensen on the mean of \(h\) increments and the average of their differences gives \(4W/h+2W(h-1)/N\), as in the draft. At \(h=\lfloor\sqrt t\rfloor\) this gives \(O(t^{-1/2})\) for the squared speed. The endpoint signs and the \(a+1,\ldots,b-1\) occupation agree with (A). The simpler \(r_t=-2K(y_{t+1}-y_t)\) also recovers its terminal remainder scale directly. [Terminal-occupation draft](../coordination/roadmaps/delayed-window-terminal-occupation.md)
- **Zero-floor transport.** In its (1) the half-sum of the squared difference and activation difference gains \(2\tau(1-1/n)\) and loses \(Q_{t,\ell}+\|JV_{t,\ell}\|^2/2\). The initial lagged cost is at most \(2\ell\). On a negative cold coordinate the local loss is \(2(-y^0)_+ A_+^{*,\tau}/n\), giving the bound in (3) by averaging over the lags. The squared-hinge increase in (4) is bounded by \(2\sum_i x_iG_i/d^2\). At the cutoff \(B=\sqrt T/\log^2(2+T)\), the truncated bulk squared cost before division by \(d^2\) is \(O(nB\log(2+T))\). These estimates justify the stated deletion and perturbation directions. The present reduction takes \(C\) in full. [Zero-floor transport](../coordination/roadmaps/delayed-window-zero-floor-transport.md) · [Transport checker](../coordination/roadmaps/delayed-window-zero-floor-transport-check.py)
- **Signed sector.** Substitution of \(K\psi=y+2\delta,\ Ky=(I-J)\psi-2K\delta\) gives its (1), including the sign of \(J\psi/2\). Removing the capped part and the mark costs \(O(nB\log(2+T)+n\log^2(2+T))\) in squared norm. On failure (4) forces \(\|W_-\|^2\gg d^2\sqrt n\), and \(0\le I+K\le(I+K)^2\) as quadratic forms gives (5) from (2). Its logarithmic compression criterion is sufficient. The five-cell Walsh proof uses \(\|z_t\|=O(\sqrt T)\), so the exterior offset is \(O(\sqrt{Tm}/n)\). The opposite equal-size exterior cells bound \(|\langle W_0,\phi_t\rangle|\) by that offset times \(\sqrt{|E|}\). The swap recurrence and the root value of the block mode then bound the unscaled mark by \(O(\sqrt{T/m})\). Averaging and projecting give the row calculation above. The Walsh construction in the draft proves an unspecified uniform \(C/\sqrt n\) entry bound. [Signed-sector draft](../coordination/roadmaps/delayed-window-signed-sector-obstruction.md) · [Signed-sector checker](../coordination/roadmaps/delayed-window-signed-sector-check.py)

One can also check the distinction between the unspecified constant and the numerical Paley cap in the last item. In the Walsh notation, after subtracting the two \(U_jU_j^*\) from \(P_D\) one gets the projection \(P_{\rm coarse}\) onto the partition with the full axes \(A_j\) merged within each sheet. Thus the operator inside \(D\) is \(P_{\rm coarse}-j_*j_*^*-2VV^*-\sum_j W_jW_j^*+\sum_j(U_jW_j^*+W_jU_j^*)\). On axis–axis entries the complementary \(H-P_DHP_D\) vanishes and the remaining entries have modulus at most \(1/m\): on the first axis they are \(-1/m+1/n\), between axes \(1/n\), and on the second \(1/m-1/n-2\alpha^2/[m(1-\alpha)]\). For exterior–exterior entries the subtracted cell average of \(H\) and the entire \(D\) contribution are \(O(1/n)\), by the normalized cell sizes and the operator norm. For root–exterior entries the complementary term vanishes; the swap has modulus \(1/\sqrt n\) and other terms are \(O(1/n)\). For nonroot axis–exterior entries the subtracted Walsh cell average is \(O(1/(m\sqrt n))\), since averaging a nontrivial linear character over all nonzero axis arguments gives \(-1/(m-1)\). The swap there is \(O(1/(m\sqrt n))\), and the other \(D\) terms are \(O(1/n)\). Hence off the axis–axis blocks the bound is \((1+O(1/m))/\sqrt n\), whereas \(1/m=\sqrt{2/n}\). For sufficiently large \(m\) this even gives \(|K_{ij}|\le\sqrt{2n+1}/n\). Changing only that numerical constant cannot repair the argument.

## Reproducible checks

The mission hashes of the R216 and R217 acceptances and the square-order source matched the checkout. The coordinator reports are research context. This worker report has no acceptance or certification status.

**Exact integer and rational computations.** For \(p=5,13,101,401,1009,9413\) the program enumerates all cyclic offsets for (C) in directions 1 and 3 and checks that the mean squared projection is exactly \(m-1\). For \(p=9413,h=1\) the minimum is \(459826/147737\) with ten blocks. Direct enumeration at \(p=5,13,101\) checks the independent-endpoint expansion of the unnormalized affine sixth-moment sum, removing the excluded diagonal \(A+D_0=0\); the sums are \(140,3244,5003784\), respectively, at lengths \(2,2,4\). The quadratic norm calculation over \(r=5,13,47,97\) gives the exact individual line sums \(r-1,-1,\ldots,-1\) and squared block-projection norm \(r-1\).

**Floating-point diagnostics.** At those six primes, the largest absolute residual in the two original endpoint identities was \(3.55\cdot10^{-15}\). The marked-input adjoint identity (B) had maximum residual \(3.33\cdot10^{-16}\); the orthonormal coarse/detail reconstruction had maximum \(1.67\cdot10^{-15}\). The tests include a non-even receiver. For the additional terminal-adjoint check, a bounded finite search tried \(1\le h\le\min(p-1,128)\), offsets 0 and 1, requiring a positive comparison point *in \(Q\)* in each block. It found one at \(p=9413,(h,\omega)=(10,0)\); the normalized terminal contrast residual there was \(1.11\cdot10^{-15}\). It found none for the five smaller samples and skipped that particular identity there. The finite check only requires nonempty comparison sets; (G) is an asymptotic proof. These runs use FFTs for \(K\), one process, and no LP. They check identities, not scaling exponents.

Run from the repository root:

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-218-tail-prime-adjoint.py
```

| Program or directly imported repository module | Source SHA-256 |
|---|---|
| `research/paley-218-tail-prime-adjoint.py` | `096e7a85acb684893ac170d575f98d65f603761e62ff6a3136929943f80d18e7` |
| `smoothing.py` | `39c7a64f2473e3c25d6b06f1e14bb154da4913b451fd9413d64137a26e7e12bb` |
| `theta.py` | `95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2` |

## Verdict

**Inconclusive for the all-prime fixed-threshold tail at the original window.** No cofinal prime obstruction was proved. The prime-field result is (G)–(I): in a proportion \(1-o(1)\) of affine orderings, all length-\(\asymp T\) partition blocks have asymptotically half positive-sector positions among their squares. On any failing sequence, at least \((1/2-o(1))\|A_{-,b}^{*,0}\|_2^2\) of the squared variation of its inverse Mellin magnitude must occur within these square-position blocks, as in (I). Burgess cancellation also removes the selected coherent contributions to the root forcing in (C)–(E). The Walsh reflection lacks the affine prime Legendre symbol, and on the opposite square side a subfield line has one sign and contributes at the \(q^{1/4}\) norm scale.

**Deciding test.** Prove (J) for the specified receiver for every fixed \(\eta>0\), or exhibit eligible primes tending to infinity and one fixed \(\eta>0\) on which its left side divided by \(n^{1/4}\) has positive limsup. The first result would establish the original tail. The second would refute the family of tail claims, allowing a smaller fixed threshold in the endpoint transfer. This residual retains the actual positive-floor occupation. No conclusion on the separate Jacobi pairing follows.

**Draft correction.** The padding \(\mathbf1-\ell/\ell_0\) in the negative-spectrum draft is undefined at \(p=5\). Its linked pinned checker also omits the stated separate endpoint residual from its output. The asymptotic endpoint reduction used here survives both points. No asymptotic sign or scale error was found in the draft identities used above.
