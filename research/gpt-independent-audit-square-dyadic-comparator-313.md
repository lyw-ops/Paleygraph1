# Independent audit of the square dyadic comparator (R313)

Author: Codex independent mathematical audit agent.

## Independent outline from the exported mission

Fix a dyadic scale (u) first, send (r) to infinity through odd prime powers with (uleq L), and only then let (u) grow. Any bound (C(u^{-delta}+u/r)) with absolute constants therefore forces the resulting fixed-scale gaps to tend to zero. To refute this sufficient input it would suffice to obtain a fixed positive lower bound along an unbounded dyadic subsequence of the resulting limits or lower limits. This would not refute the midpoint energy bound or determine the late dyadic sum without a converse to the transfer.

The quantity to follow is the strict-to-soft value gap under the same unit root and genuine ordinary square kernel. A hard value upper bound alone cannot establish that the gap is large. A lower bound on the hard value and a compatible upper bound on the actual soft optimum would suffice, with objective scalings checked against the original gap. For the upper direction the required inequalities reverse. Neither an unrelated feasible soft vector nor an alternative hard feasible set can be substituted without checking this direction and the normalization.

At a fixed scale both the soft optimizer and its objective should be compared to a finite-depth Picard iteration by working in the physical Hilbert norm. For a common contraction factor less than one at that scale, the distance after (j) iterates is at most a geometric multiple of the initial displacement. A bound on the initial residual independent of (r) suffices to interchange the field-size limit and the Picard depth at that scale. For instance, if (x_0=0), (|F(0)|le M), and (F) contracts by (ho<1), then (|x_*-F^j(0)|le Mho^j/(1-ho)). A norm-continuous objective must also have continuity constants independent of (r) on this bounded ball. The estimate may depend on (u) because (j) is taken to infinity at each fixed (u).

Any parity reduction for ordinary squares must be checked for the actual zero-floor Picard map, including the negative-eigenspace damping used by the optimizer. A route is to show that the leading square-field orbit is invariant under each linear projector in the update and under coordinatewise positive part at every fixed Picard depth. If the reduction is asymptotic, prove that the remainder tends to zero in the norm needed for the objective, and propagate it through positive part by its Lipschitz bound. With the reduction and contraction in hand, compute the limiting scalar or finite-dimensional equilibrium, evaluate the hard and soft values with their original weights, and take the dyadic limit as a separate last step. The ordinary-prime question requires a separate argument.

## Frozen source and verdict

The [candidate](gpt-square-dyadic-comparator-313.md) has SHA-256 **e497263fd1e21864f659efbe5bd3d0537037406f7812eb5eac1db7ca09d5e4db**. I wrote the preceding outline before opening it. This is an independent agent assessment. The exact fixed-width limit, the growing dyadic obstruction, and the divergence of the gap-based upper-bound expression are supported. The trace approximation uses the inherited R197 field and semisimplicity conditions. The real polynomial step can be made explicit as below.

## Hard minimum and normalization

**Supported.** Take any odd prime power \(r\), put \(q=r^2\) and \(n=(q-1)/2\), and use the genuine ordinary multiplier \(K\) on the character group of the nonzero square subgroup. The norm is the counting norm, \(j=\mathbf1/\sqrt n\), \(J=jj^*\), and \(P_\pm=(I-J\pm K)/2\). At the mark \(0\) the unit activation is \(\sqrt{4+y_0^2}\), while every bulk coordinate uses \(|y_i|\). At integer width \(h\ge2\) the hard weights are \(1,1/h\) in the mean and negative sectors and the positive sector is forbidden. The soft weights are \(1,t,t^{-1}\) in the mean, negative and positive sectors, with \(t=1/(2h)\). Both feasible rows have mark one and are nonnegative.

Let \(C\) be the annihilator of \(\mathbb F_r^\times\), whose group inside the square frequencies has size \(r-1\). Every nonidentity element of \(\mathbb F_r^\times\) has ordinary symbol \(+1\), as \(1-u\) is again nonzero in the subfield and hence a square in the full field. Therefore \(A=\beta\mathbf1_C\), for \(\beta=(r-1)/\sqrt n\), satisfies \(P_-A=0\), \(\langle A,j\rangle=1\), and \(A_0=\beta\). If \(v\) is hard feasible and \(a=\langle j,v\rangle\), then \(a=\langle A,v\rangle\ge\beta\). Cauchy--Schwarz applied to the marked component of \(P_-v\) gives \(\|P_-v\|^2\ge2(1-a/\sqrt n)^2\), using \(K_{00}=-1/n\) and \(\|P_-e_0\|^2=1/2\). For \(\eta=1/h\), the derivative of \(a^2+2\eta(1-a/\sqrt n)^2\), divided by two, is \((1+2\eta/n)a-2\eta/\sqrt n>0\) for \(a\ge\beta\), since \(r-1\ge2\) and \(2\eta\le1\).

The row \(v=\beta j+\beta^2P_-e_0\) has mark \(\beta/\sqrt n+\beta^2/2=1\), zero positive sector, and equality in both lower bounds. At every \(i\ne0\) its entry is \(\beta/\sqrt n-\tfrac12\beta^2(1/n+K_{i0})\). The two-lift Jacobi formula gives \(K_{i0}\le r/n\), and substituting \(r/n\) in this expression gives zero because \(2\sqrt n=\beta(r+1)\). The two lifts of the trivial frequency give Jacobi sums \(-1,-1\), hence \(K_{00}=-1/n\). Thus the hard value is exactly \(\beta^2+\beta^4/(2h)\), with limit \(2+2/h\) at fixed \(h\). This is the hard minimum already proved in [R306](gpt-review-wide-gap-transfer-square-306.md#the-hard-negative-minimizer-on-genuine-squares).

## Soft optimizer, sign, and fixed-width comparison

**Supported.** The positive definite quadratic \(Q=J+tP_-+t^{-1}P_+\) has a unique minimizer \(v\) on the closed nonnegative root-one slice. If \(d=Qv\) and \(M=\langle v,Qv\rangle\), the coordinate optimality conditions give \(d_i\ge0\) and \(v_id_i=0\) for \(i\ne0\). Pairing proves \(d_0=M>0\). Set \(V=(v-d)/\sqrt M\). The bulk complementarity and root product \(v_0d_0=M\) give \(\Phi(V)=(v+d)/\sqrt M\) exactly. Taking the ratio of difference to sum on the two sectors gives \(+\alpha\) on \(P_-\) and \(-\alpha\) on \(P_+\), with \(\alpha=(1-t)/(1+t)\), and the mean difference vanishes. Hence \(V=-\alpha K\Phi(V)\), with mark \(V_0=M^{-1/2}-M^{1/2}\). Its negative is the fixed point of \(\alpha K\Phi\) and of \((1-t)(I+K\Phi)/2\), where \(I\) denotes the identity map. This fixes the sign relative to the undamped ordinary midpoint map. [R306 optimizer identity](gpt-review-wide-gap-transfer-square-306.md#the-soft-optimum-its-sign-and-the-full-prefix)

For any fixed \(0<\alpha<1\) let \(y_{s+1}=-\alpha K\Phi(y_s)\), \(y_0=0\). Each activation is 1-Lipschitz, and \(\|K\|\le1\), so there is a unique fixed point and its distance from \(y_s\) is at most
\[
 \sum_{k=s}^{\infty}\|y_{k+1}-y_k\|
 \le \frac{2\alpha^{s+1}}{1-\alpha}
\]
in counting norm, since \(y_1=-2\alpha Ke_0\). The constant is independent of \(r\) at fixed \(\alpha\). It bounds the absolute error in the marked coordinate directly. For the optimizer the prescribed \(\alpha=(2h-1)/(2h+1)\) is fixed when \(h\) is fixed.

## R197 parity at zero floor

**Supported with the real approximation made explicit.** Put \(X=\sqrt nKe_0\), \(Y_s=\sqrt n y_s\), and \(c_s=\sqrt{4+y_s(0)^2}-|y_s(0)|\). The exact recursion is \(Y_{s+1}=-\alpha(K|Y_s|+c_sX)\). Compare it to \(W_{s+1}=-\alpha(K|W_s|+2X)\), \(W_0=0\), in \(\|\cdot\|_{2,n}=\|\cdot\|/\sqrt n\). The R197 inputs are the bounded negative trace representation of \(X\), the even-product rule after applying \(K\), and the vanishing normalized mean of a fixed odd product of negative trace fields. These inputs hold for every odd prime power \(q\equiv1\pmod4\), with bounded fixed-expression constants over characteristics. The rank-one generator is arithmetically semisimple, and the Kummer twists, middle convolutions, and twist of the nonpunctual part used to return to negative type preserve that hypothesis. The extra hypothesis in the R197 review is therefore inherited and satisfied. [R197 steps 14–25 and Repairs 1–3](native-claude-review-iteration-parity-197.md#32-uniform-fixed-expression-trace-estimates)

If a bounded negative trace combination \(B\) is complex valued, use the real approximant \(\operatorname{Re}B\). On the good characters the conjugate of each Mellin trace is the trace of its convolution dual, since the pure weight-zero fiber has unit-modulus Frobenius eigenvalues and the dual action inverts them. The convolution dual preserves negative type. The same identity for the two-lift averages holds outside a bounded set of exceptional sites. Thus \(\operatorname{Re}B\) agrees with a bounded negative trace combination outside that set and differs from it by \(o(1)\) in normalized norm. A fixed polynomial of either bounded combination has the same property. This supplies the real approximants used by the Lipschitz and even-polynomial steps. The iteration argument only takes odd polynomial means of the trace approximants. [R197 dual and fiber rules](native-claude-review-iteration-parity-197.md#31-types-of-local-inertia) · [Mellin conjugation and exceptional characters](uniform-fixed-depth.md)

At each fixed depth and desired approximation tolerance, approximate \(|\cdot|\) uniformly by an even polynomial on the bounded range of the real approximant to \(W_s\). Such an approximation exists despite the corner at zero. Propagate the previous approximation error using the 1-Lipschitz property and \(\|K\|\le1\), then use the even-product rule to obtain a negative trace approximant one step later. The coefficient \(-\alpha\) multiplies a linear combination of the resulting fields and the source \(2X\), so its fixed negative value preserves the types. Multiplying the even polynomial by \(X\) leaves only odd products. Using \(\|X\|_{2,n}\le1\) to control the approximation error, and sending the tolerance to zero after the field limit, gives \(n^{-1}\sum_i X_i|W_s(i)|\to0\) at fixed \(s\).

If \(y_s(0)\to0\) and \(\|Y_s-W_s\|_{2,n}\to0\), then \(c_s\to2\) and \(\|Y_{s+1}-W_{s+1}\|_{2,n}\le\alpha(\|Y_s-W_s\|_{2,n}+|c_s-2|)\to0\). The marked update is
\[
 y_{s+1}(0)=-\alpha\left(n^{-1}\sum_i X_i|Y_s(i)|+c_sK_{00}\right).
\]
Symmetry of \(K\) gives the factor \(1/n\). Replacing \(Y_s\) by \(W_s\) incurs \(o(1)\) by Cauchy--Schwarz, and \(c_sK_{00}\) tends to zero since \(0<c_s\le2\). The induction starts at zero and proves marked cancellation at every fixed depth on the full genuine-square family. The uniform counting-norm tail then gives \(V_0\to0\) at fixed \(h\) by taking \(r\to\infty\) first and \(s\to\infty\) second. The equation for the mark gives
\[
 \sqrt M=\frac{\sqrt{V_0^2+4}-V_0}{2}\longrightarrow1 .
\]
The depth and damping parameter stay fixed in the field-limit step. The fixed-damping limit mechanism is already in [the positive-floor sparse damping note](sparse-damping.md#taking-the-fixed-damping-limit). Its application here retains the exact zero-floor root-one R306 problem.

## Quantifiers, dyadic sum, and remaining obligation

**Supported.** Combining the exact hard value with the soft limit gives
\[
 \lim_{\substack{r\to\infty\\r\ \mathrm{odd\ prime\ power}}}
 G_-(h)=1+2/h
 \qquad\text{for each fixed integer }h\ge2 .
\]
In particular the limit holds along \(r=3^m\). For \(h_k=2^k\), choose \(m_k\) strictly increasing with \(r_k=3^{m_k}\ge h_k^3\) and fixed-\(h_k\) limit error at most \(1/k\). Since \(T=\lceil n^{1/3}\rceil\) and \(L\) is the largest power of two at most \(4T\), \(L\asymp r^{2/3}\) and \(h_k\le L(r_k)\) eventually. Thus the gap tends to one on a valid growing dyadic diagonal while \(h_k^{-\delta}+h_k/r_k\to0\) for every fixed \(\delta>0\). This single diagonal refutes every choice of absolute \(C,\delta>0\) in the proposed uniform gap upper bound. The diagonal uses no rate for arbitrary growing pairs \((h,r)\).

For any fixed multiplier \(C_0>0\), substituting the available upper bound \(C_0uG_-(u)\) for \(E_u\) in R312 gives summands \(\sqrt{C_0G_-(u)}\). Fix any dyadic \(d\ge2\) and any finite \(N\). The widths \(d,2d,\ldots,2^{N-1}d\) all lie below \(L\) for sufficiently large \(r\). Their sum has limit at least \(N\sqrt{C_0}\). The remaining terms are nonnegative, since the hard optimizer is a soft competitor with smaller negative weight. The inner field limit of the substituted sum is therefore \(+\infty\) for each fixed \(d\). This is the ordered R312 limit for the substituted upper expression. The inequality \(\|V\|^2\le C_0hG_-(h)\) gives only upper control on \(\|V\|^2\). The actual damped norm and normalized dual upper bounds at the needed scales, the genuine undamped dyadic upper budget, and the separate ordinary-square negative-energy upper estimate remain open. The genuine-prime criterion, first credited tail, and ordinary theta limit remain open. [R306 energy transfer](gpt-review-wide-gap-transfer-square-306.md#the-soft-optimum-its-sign-and-the-full-prefix) · [R308 direct norm comparison](gpt-review-direct-optimizer-energy-308.md) · [R312 actual dyadic budget](gpt-genuine-square-critical-comb-margin-312.md#fixed-depth-input-consequences-and-the-missing-estimate)

The candidate contains no computation to replay. The decisive arithmetic is the reviewed R197 fixed-expression estimate. The R306 hard formula and KKT identities and the earlier fixed-damping mechanism are dependencies. The exact gap limit and its dyadic refutation are the new combination.
