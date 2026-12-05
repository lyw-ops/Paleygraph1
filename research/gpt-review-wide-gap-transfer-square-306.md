# Round 306 independent audit of the wide-gap transfer and square lower bound

## Independent outline before reading the candidate

The strict minimizer is an admissible soft competitor. Its leakage vanishes, so the change of the allowed weight from eta to t should leave both a comparison term and the squared soft distance to the strict competitor in the gap. I would first derive the soft optimality conditions on the nonnegative root-one slice, identify the root multiplier by pairing with the minimizer, and bound its value above and below by absolute constants. Only then can one transfer norm estimates to a normalized fixed point. The orbit sign must follow from the fixed-point equation. Starting the actual orbit at zero, nonexpansiveness should charge the mismatch of marks once per iterate, with the initial fixed-point displacement charged once. The inclusive prefix and the credited-tail reduction require a separate check of the indices and of the normalization of the squared norms.

For a square, the lower bound needs a feasible soft competitor strictly improving on the hard value. I would verify the hard row with the subfield geometry or sector projections, compute the untruncated off-root perturbation and its first-order gain, then bound the clipping error in the expensive sector, including interactions with the original row. The prescribed ceiling and the range of odd prime powers must both survive that balance.

Dependency judgement: the transfer is a conditional deterministic statement, independent of prime arithmetic. The square lower bound is a separate construction, independent of a prime upper bound and of the downstream tail estimate. The transfer alone can reach only the reviewed credited-tail interface once its scalar hypothesis is supplied. Neither a finite sample nor a failure to bound one trial competitor decides the asymptotic lower bound.

## Frozen inputs and conventions

The five named research files match their supplied SHA-256 digests. The [candidate](../coordination/drafts/round-305-post-dispatch-hard-soft-gap.md) and [reassessment](../coordination/checkpoints/round-305-wide-gap-reassessment.md) have SHA-256 digests `ac20ed22a9d0134017824094505c2c227ffc6cf42afacdd035d6670e0f066d46` and `2827621e5104e09fb9ba1b5a211fa584eb31dc7239f56b5de31dc63abf497b75`. The proof below uses the quantitative Katz estimate as transcribed in R199 and the reviewed D2 identity. R304's displacement replacement and R305's square prefix-product estimate are separate results. The archived finite intervals were not replayed and supply no step of either proof.

Let \(q\equiv1\pmod4\) be an odd prime power, \(n=(q-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(b=4T\). Physical sites are characters of the nonzero-square subgroup. Site 0 is the trivial character. All norms below are real counting norms. Set \(j=\mathbf1/\sqrt n\), \(J=jj^*\). The ordinary symmetric Paley multiplier \(K\) has symbol \(\chi(1-u)\) on the subgroup, kills \(j\), and satisfies \(K^2=I-J\). Write \(P_\pm=(I-J\pm K)/2\). These and \(J\) are mutually orthogonal projections summing to the identity. Reversal preserves every constraint and quadratic here, so uniqueness makes the minimizers even. The zero-floor activation is \(\Phi(z)_0=\sqrt{4+z_0^2}\), \(\Phi(z)_i=|z_i|\) for \(i\ne0\). This is the unit soft mark. [R303 conventions](gpt-review-abel-sign-cone-303.md) · [R305 column and signs](gpt-review-square-prefix-energy-305.md)

## The soft optimum, its sign and the full prefix

Fix any integer \(2\le h\le b\). Write \(\eta=1/h\), \(t=1/(2h)\), \(Q=J+tP_-+t^{-1}P_+\), \(M=M_-(t)\), \(H=H_-(\eta)\), \(G=H-M\). The feasible rows are coordinatewise nonnegative with root one. The hard problem imposes \(P_+u=0\). Its quadratic is positive definite on that subspace, and \(Q\) is positive definite everywhere. The all-ones row is feasible for both. Coercivity and strict convexity give unique minimizers \(u,x\), respectively, and positive values.

Put \(d=Qx\). Off root the one-sided coordinate derivatives give \(d_i\ge0\) and \(x_i d_i=0\), allowing a double zero. Pairing with \(x\) gives **\(d_0=M>0\)** since \(x_0=1\). In particular \(d/M\) is nonnegative and root-one. It is the minimizer for \(Q^{-1}\) on the same feasible set: its gradient divided by two is \(x/M\), which has the required bulk complementarity, and its value is \(1/M\). The variational inequality at \(x\) gives
\[
 G=t\|P_-u\|^2+\|u-x\|_Q^2+2\langle d,u-x\rangle
 \ \ge\ t\|P_-u\|^2+\|u-x\|_Q^2 .
\]
In fact \(G>0\) for every field in this scope. Equality would force \(u=x\) and \(P_-u=P_+u=0\), hence \(u=x=\mathbf1\). Then \(d=\mathbf1\), contradicting bulk complementarity since \(n>1\). Using \(P_+u=0\), \(P_+d=t^{-1}P_+x\), and the squared triangle bound in the minus sector gives
\[
 t\big(\|P_-x\|^2+\|P_+d\|^2\big)
 \le 2t\|P_-u\|^2+2t\|P_-(x-u)\|^2+t^{-1}\|P_+x\|^2
 \le 2G.                                                     \tag{1}
\]

Define \(V=(x-d)/\sqrt M\). The product of \(x/\sqrt M\) and \(d/\sqrt M\) at the root is one, and their products vanish in the bulk. Thus \(\Phi(V)=(x+d)/\sqrt M\) exactly. The means of \(x,d\) agree. On the minus and plus sectors the multipliers of \(Q\) are \(t,t^{-1}\), respectively, so with \(\alpha=(1-t)/(1+t)\) one gets
\[
 V=-\alpha K\Phi(V),\qquad V_0=M^{-1/2}-M^{1/2}.
                                                               \tag{2}
\]
This determines the unique fixed point of the contraction \(-\alpha K\Phi\). In midpoint notation \(F_\pm(z)=(z\pm K\Phi(z))/2\), it is also the unique fixed point of \((1-t)F_-\). The ordinary \(+K\) damped point is \(-V\), since \(\Phi\) is even. The sign follows from the fixed negative sector of the *quadratic*.

There is a field- and width-independent lower bound on the denominator. Squaring (2) gives
\[
 \langle j,\Phi(V)\rangle^2=4-(\alpha^{-2}-1)\|V\|^2\le4 .
\]
Thus \(\|\Phi(V)\|_1\le2\sqrt n\). The Jacobi column bound \(\max_i|K_{0i}|\le\sqrt q/n\) follows from the two lifts of each nontrivial site and the root value \(-1/n\) (the same Gauss-product computation as below, with \(\sqrt q\) in place of \(r\)). Consequently \(|V_0|\le2\sqrt{q/n}\le4\). Solving (2) for \(\sqrt M>0\) gives
\[
 m_*=(\sqrt5-2)^2\le M\le(\sqrt5+2)^2.
\]
This also controls the normalized dual sector norm in (1). The orthogonal-sector identity and (1) now give
\[
 \|V\|^2=\frac{(1-t)^2}{M}\big(\|P_-x\|^2+\|P_+d\|^2\big)
 \le 4hG/m_* .                                                \tag{3}
\]

Let \(z_s^\pm=F_\pm^s(0)\) be the actual, undamped orbits and write \(z_s=z_s^+\). Reflection gives \(z_s^-=-z_s\) at **every** time. Both midpoint maps are nonexpansive in counting norm. Equation (2) gives \(F_-(V)=V/(1-t)\), so the residual per step is precisely \(\|V\|/(2h-1)\). From \(\|z_0^--V\|=\|V\|\), the triangle inequality and nonexpansiveness yield
\[
 \|z_s^--V\|\le(1+s/(2h-1))\|V\|,\qquad
 \|z_s\|\le(2+s/(2h-1))\|V\|\quad(0\le s\le b).
\]
The mark stays fixed throughout this comparison. Maximizing and squaring gives the claimed **inclusive** bound
\[
 M_b:=\max_{0\le s\le b}\|z_s\|^2
 \le (2+b/(2h-1))^2\,4hG/m_*\le (36/m_*)\, b^2G/h .
                                                               \tag{4}
\]
It includes a maximum attained at \(b\) and uses no monotonicity of the orbit energy.

## The R227/R220 first credited tail

For genuine primes \(p\equiv1\pmod4\), take the prescribed \(h=\lceil2T^{9/10}\rceil\), which lies in \([2,b]\). If \(G_-(h)=o(h/T^{3/2})\) along those primes, (4) gives \(M_b=o(\sqrt T)\) with \(b=4T\). In R227 this is the square of the prefix maximum in norm. The required endpoint on the ordinary side is \(z_b=z_b^+\).

For the D2 interface let \(a=\lfloor\sqrt T\rfloor\), \(D=b-a\). Use the original floor parameter \(\tau=1/T\) in the delayed orbit, with bulk weight \(\tau/n\), root weight one, and \(A_{+,s}^\tau=(\Phi_\tau(z_s^\tau)+z_s^\tau)/2\). The original window is \(a\le s<b\). In the units of R220 define
\[
 X_i=(-\sqrt n\, z_b(i))_+,\qquad
 C_i=|\sqrt n\,z_a(i)|+\sum_{a<s<b}\sqrt n\, A_{+,s}^\tau(i).
\]
Both endpoints use the ordinary **zero-floor** orbit. D2 gives \(E_i-U_i=(X_i-C_i)/D+e_i\) off root, with \(\|e\|=O(n^{1/6}\log(2+T))=o(n^{1/4})\) and an eventually harmless root. Here \(E-U=-R_+\) with \(R_+=\sqrt n(J+P_+)\overline{A_+^\tau}\) on this window. For **each fixed** hinge threshold \(\xi>0\), the credited bulk hinge divided by \(D\) has norm at most \(\sqrt{n M_b}/D=o(n^{1/4})\), since \(C_i\ge0\) and \(D^2\sqrt n\sim16n^{7/6}\). By the 1-Lipschitz hinge and the same D2 error, this gives precisely
\[
 \sum_i(E_i-U_i-\xi)_+^2=o(\sqrt n).
\]
Equivalently its bulk numerator is \(\sum_{i\ne0}(X_i-C_i-\xi D)_+^2=o(n^{7/6})\). The credit is retained in the target; discarding it only upper-bounds the hinge. The threshold is independent of the vanishing penalty \(\eta\). This implication is sufficient, with no converse asserted. [R227 transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail) · [R220 D2](gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

## The hard-negative minimizer on genuine squares

Let \(q=r^2\), with \(r\) any odd prime power. Put \(\beta=(r-1)/\sqrt n\) and let \(S\) be the annihilator of \(\mathbb F_r^\times\) in the physical character group. The subfield multiplicative group lies in the nonzero squares, and each of its nonidentity frequencies has ordinary symbol \(+1\) because \(1-u\in\mathbb F_r^\times\). Thus \(A=\beta\mathbf1_S\) has \(\langle j,A\rangle=1\), \(P_-A=0\), and \(A_0=\beta\). For any feasible hard-negative row \(v\), its mass \(m=\langle j,v\rangle=\langle A,v\rangle\ge\beta\). Let \(k=Ke_0\). Since \(k_0=-1/n\), \(\|P_-e_0\|^2=(P_-)_{00}=1/2\). Cauchy–Schwarz on the root of the centered row gives
\[
 \|P_-v\|^2\ge2(1-m/\sqrt n)^2.
\]
The resulting lower bound \(m^2+2\eta(1-m/\sqrt n)^2\) is strictly increasing for \(m\ge\beta\): half its derivative is \((1+2\eta/n)m-2\eta/\sqrt n>0\) since \(r\ge3\), \(\eta\le1/2\).

The row achieving both inequalities is
\[
 u=\beta j+\beta^2P_-e_0,\qquad
 u_0=\beta/\sqrt n+\beta^2/2=1,\qquad
 u_i=C_r(1-\lambda_i)/\sqrt n\ (i\ne0),\quad
 C_r=\frac{\beta r}{r+1},\quad \lambda_i=\frac{n k_i}{r}.
\]
Indeed the off-root formula follows from \(2P_-e_0=e_0-j/\sqrt n-k\). The two-lift formula below gives \(|\lambda_i|\le1\), so \(u\ge0\), allowing zero entries. Its mass is \(\beta\) and its centered part is proportional to \(P_-e_0\). This proves optimality for the stated hard quadratic and gives \(H=\beta^2+\eta\beta^4/2\). In R305 notation this root-one row is \(\beta B\). Uniformly \(1\le\beta<\sqrt2\), \(3/4\le C_r<\sqrt2\). [R305 square rows](gpt-review-square-prefix-energy-305.md#the-two-rows)

## Moving cap, root correction and net improvement

For \(i\ne0\), its lifts \(\nu,\nu\chi\) are nontrivial full multiplicative characters. In the Fourier column \(n k_i\) their two Jacobi sums against \(\chi\) occur with weights \(1/2\). With a common nontrivial additive character, write \(w=g(\nu)/g(\nu\chi)\), \(\gamma=g(\chi)/r=\pm1\). The Gauss product formula gives \(\lambda_i=\gamma\operatorname{Re}w\) and \(|w|=1\). At the root the two Jacobi sums are each \(-1\). The nonroot sites correspond exactly two-to-one from the \(q-3\) good lifts, with conjugate ratios in each pair. By Katz, Theorem 9.6, with twists \(1,\chi\), the average of \(w^m\) over those lifts has absolute value at most \(|m|/r+4/(q-1)\) for every integer \(m\ne0\). The field, characteristic and exponent are covered by this quantitative bound. [R199 transcription of Katz](native-claude-audit-199.md#katz-9496-at-the-primary-source) · [R305 two-lift calculation](gpt-review-square-prefix-energy-305.md#jacobi-column-and-the-moving-cap)

For \(0<\varepsilon\le1/4\) take \(l=\lceil1/\varepsilon\rceil\). The nonnegative test \(((1+\lambda)/2)^l\) is bounded below by an absolute constant on \(\lambda\ge1-\varepsilon\). Its Laurent coefficients in \(w\) are \(\gamma^m4^{-l}\binom{2l}{l+m}\), \(|m|\le l\), of total absolute sum one, with constant coefficient \(O(l^{-1/2})\). Applying the moment bound term by term and pairing the lifts therefore gives
\[
 \frac{\#\{i\ne0:\lambda_i\ge1-\varepsilon\}}n
 \ll \sqrt\varepsilon+(r\varepsilon)^{-1}+q^{-1}.               \tag{5}
\]
The polynomial average has denominator \(n-1\); passing to density over \(n\) only decreases it.

Choose a fixed positive \(c_0\le1\), to be made small below, and set \(\delta=c_0 h^{-2/3}\), \(\varepsilon=\delta/C_r\), at the **exact** \(h=\lceil2T^{9/10}\rceil\). Now \(r\asymp T^{3/2}\) and
\[
 r\varepsilon^{3/2}=c_0^{3/2}C_r^{-3/2}r/h\longrightarrow\infty .
\]
Also \(q^{-1}=o(\sqrt\varepsilon)\). Hence (5) gives cap density \(\le C\sqrt\delta\) with an absolute \(C\), for all sufficiently large fields after fixing \(c_0\). This checks the degree error at the new threshold directly. The earlier R305 choice of polynomial degree for its own window need not suffice here.

Fix the root and clip only in the bulk. The soft trial \(v_0=1\), \(v_i=(u_i-\delta/\sqrt n)_+\) can be written
\[
 v=u-\delta j+B,\qquad B=\delta e_0/\sqrt n+R,\qquad
 R_0=0,\quad R_i=(\delta/\sqrt n-u_i)_+\quad(i\ne0).
\]
The support of \(R\) lies in (5). Its entries are at most \(\delta/\sqrt n\), so \(\langle j,R\rangle\ll\delta^{3/2}\) and \(\|R\|^2\ll\delta^{5/2}\). The disjoint root term gives **\(\|B\|^2=\delta^2/n+\|R\|^2\)**. In particular the loss in mass is
\[
 \beta-\langle j,v\rangle
 =\delta(1-1/n)-\langle j,R\rangle\ge\delta/2
\]
eventually. The trial is nonnegative, so \(\beta^2-\langle j,v\rangle^2\ge\delta/2\).

The expensive projection is \(P_+v=P_+B\). The cheap one satisfies \(t\|P_-v\|^2\le 2t\|P_-u\|^2+2t\|P_-B\|^2\), where \(2t=\eta\) pays the entire first term from the hard objective. Thus
\[
 H-\langle v,Qv\rangle
 \ge\delta/2-(2t+t^{-1})\|B\|^2
 \ge\delta/2-C_1 h(\delta^2/n+\delta^{5/2})
\]
with absolute \(C_1\). Relative to \(\delta\), the root cost is \(O(h\delta/n)=o(1)\). The remaining cost is at most \(C_1 h\delta^{3/2}=C_1 c_0^{3/2}\). Choose \(C_1c_0^{3/2}\le1/8\), then take the absolute field cutoff large enough for the root cost to be at most \(1/8\) and the previous estimates to hold. As \(M\le\langle v,Qv\rangle\), this gives
\[
 G_-(h)\ge \tfrac14 c_0 h^{-2/3}.
\]
Every constant and the final cutoff are independent of the field and its characteristic or extension degree. If desired the same inequality with a smaller absolute constant holds for every odd prime power \(r\ge3\) at the prescribed width, by the strict positivity already proved and the finite number of smaller fields.

## Verdict

**Transfer supported, with the orbit sign explicit.** For every integer \(2\le h\le4T\), (4) bounds the actual inclusive squared prefix of the zero-start, zero-bulk-floor, unit-mark orbit with an absolute constant. For \(\sigma=-\), \(V\) is the damped point on the \(-K\) side and \(-V\) is the point on the ordinary \(+K\) side. At the prescribed width the uniform genuine-prime estimate \(G_-(h)=o(h/T^{3/2})\) would reach the original first credited tail for every fixed positive hinge threshold. That scalar prime estimate remains open.

**Square lower bound supported on the full family.** At the very same rounded width, \(G_-(h)\gg h^{-2/3}\) for \(q=r^2\) with any odd prime power \(r\). In fact \(h^{-2/3}/(h/T^{3/2})=T^{3/2}/h^{5/3}\to2^{-5/3}\), so the normalized gap has positive lower limit on squares. This is a one-sided bound at power \(T^{-3/5}\). Sharpness of the gap's order and the value of the credited tail on squares do not follow from it.
