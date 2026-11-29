# R262 · The terminal freeze and the outgoing velocity

Sole GPT investigator's research report on `cand:delayed-window-negative-tail`. All eight supplied SHA-256 values match. I use the frozen R261 acceptance for inherited bounds and keep the two original zero-start orbits. The primary discriminator is whether the homogeneous frozen propagation can replace the genuine outgoing velocity in its signed pairing with the hinge after all inhomogeneous terms are combined.

## The original signed test

Fix $\eta>0$ independently of the prime $p\equiv1\pmod4$. Put $n=(p-1)/2$, $T=\lceil n^{1/3}\rceil$, $a=\lfloor\sqrt T\rfloor$, $l=a+1$, $b=4T$, $d=b-a$, $I=\{l,\ldots,b-1\}$ and $m=d-1$. All norms and inner products count sites. With a primitive root $h$, $K$ is Fourier conjugate to the diagonal $\chi(1-h^{2j})$. At $j=0$ the symbol is zero, and elsewhere it is real and binary. Since $-1$ and $h^{2j}$ are squares, the symbol is even. Thus $K$ is real symmetric, $K^2=I-J$, $KJ=JK=0$, and $J=\mathbf1\mathbf1^*/n$.

Both states start at zero and update by $(y+K\phi(y))/2$, with $\phi_i(y)=\sqrt{y_i^2+4w_i}$. The root has $w_0=1$ in both orbits. The cold $x$ has bulk floor zero and the warm $z$ has bulk floor $1/(nT)$. Write $\phi_t=\phi^0(x_t)$, $A_t=(z_t+\phi^w(z_t))/2$ and $\theta=\eta d/\sqrt n$. The hinge has $g_0=0$ and $g_i=[-x_b(i)-|x_a(i)|-\sum_I A_t(i)-\theta]_+$ off root. Set $H=\|g\|$, $v=g/H$ for $H>0$ and $v=0$ otherwise. Write
$$
D=\theta\|v\|_1,\qquad C_v=\sum_I\langle A_t,v\rangle,\qquad
Z=D+C_v+\langle x_l+|x_a|,v\rangle.
$$
On the support, the positive part equals its argument. Pairing there and telescoping $x_b-x_l$ gives, for $\delta_t=x_{t+1}-x_t$,
$$
H=V-Z-E_v,\qquad V=-m\langle\delta_b,v\rangle,\qquad
E_v=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle. \tag{1}
$$
This also gives $0=0$ at $H=0$. A negative $E_v$ adds to the hinge. Thus $V\le Z+o(T^{1/4})$ suffices if $(E_v)_-=o(T^{1/4})$. A positive violation of this outgoing inequality alone forces a tail violation on a subsequence with $|E_v|=o(T^{1/4})$; a large *positive* $E_v$ can absorb it under the one-sided premise. $Z\ge-\|\delta_a\|$ follows by inserting $x_a+|x_a|\ge0$; $Z$ itself is used below. The threshold covers all $d$ units and the warm sum all $m$ activations.

Equation (1) holds on every visit history. Under R260/R261, the honest empty-visit case has zero affine defect and the static Abel costs are $O(1+\log^2(2+T))$. This gives the first-rectangle interpretation with the actual signed adjoint prefix. Other visit payments have their own hypotheses, retained columns/times, map and prefix. Applying (1) on a visiting prime does not pay those adjoint terms individually. The same-threshold R220 remaining test is $H=o(T^{1/4})$.

## Freezing the genuine cold increments

Use $M_b$ with slope $x_b(0)/\gamma_b$ at the root, $\gamma_t=\sqrt{x_t(0)^2+4}$, and the sign of $x_b(i)$ off root. Use minus at exact bulk zero, in even pairs. True visits then mean strictly positive heights. Either even tie is valid for the algebra. Choose $D_b=M_b$ off root and $D_b(0)=+1$ here (either binary root choice gives the identities). Put $k=Ke_0$, $Q=K+J$, $U=QD_b$, $B=(I+U)/2$. The involutions $Q,D_b$ are real symmetric orthogonal, so $U^*U=UU^*=I$ and $B$ is normal on the full space. Centered increments need not stay centered under $B$ alone.

Put $r_t=(\phi_t-\phi_b-M_b(x_t-x_b))/2$. Then $r_b=0$, and off root $r_t$ equals the earlier absolute height on sign mismatch and zero otherwise. At the root $r_t(0)=(\gamma_t\gamma_b-x_t(0)x_b(0)-4)/(2\gamma_b)\ge0$. Subtract the true updates at $t+1,t$ and use $\phi_{t+1}-\phi_t=M_b\delta_t+2(r_{t+1}-r_t)$. The result is
$$
\delta_{t+1}=B\delta_t+f_t^r+f_t^j+K(r_{t+1}-r_t),\quad
f_t^r=\tfrac12(M_b(0)-D_b(0))\delta_t(0) k,\quad
f_t^j=-\tfrac12 JD_b\delta_t . \tag{2}
$$
For $s=b-L$, $1\le L\le b$, iteration followed by shifting the positive difference sum one index gives
$$
\delta_b=B^L\delta_s + \sum_{t=s}^{b-1} B^{b-1-t}(f_t^r+f_t^j)
-B^{L-1}Kr_s+(B-I)\sum_{t=s+1}^{b-1}B^{b-1-t}Kr_t . \tag{3}
$$
The missing right endpoint is $Kr_b=0$. At $L=1$ the initial defect is $-Kr_s$ and the interior sum is empty. A zero receiver defect leaves $Kr_t$ free to bring defects from the rest of the orbit. Write $F_L=\delta_b-B^L\delta_s$ for the **sum** of all four displayed inhomogeneous contributions.

On the spectral arc $|\alpha|\le\omega$ of $U$, write $P_\omega$ for the orthogonal projector. A mode of $B$ has multiplier $e^{i\alpha/2}\cos(\alpha/2)$, $-\pi<\alpha\le\pi$. Integration of $\tan u\ge u$ gives $\cos(\alpha/2)\le e^{-\alpha^2/8}$. For $s,L\asymp T$, the inherited late speed and $L\omega^2\ge8\log T$ therefore give $m\|B^L(I-P_\omega)\delta_s\|=O(T^{-1/4})$. One may take $\omega=\sqrt{8\log T/L}\le1$ eventually. For $h\ge0$, $\|(B-I)B^h\|\ll(h+1)^{-1/2}$ by maximizing $\sqrt{u}(1-u)^{h/2}$, $u=\sin^2(\alpha/2)$. This supplies no comparable exponential estimate at the last forced steps. The cut applies automatically only to the homogeneous high angles.

## What vanishes at the exact fixed space

There is an additional cancellation for the **true terminal velocity** that uses the support of the hinge. Write $\Pi_+$ for the $+1$ eigenspace projector of $K$, so $A=(I+K)/2=\Pi_++J/2$. The symmetric part $(U+U^*)/2$ commutes with $D_b$ because $D_b U D_b=U^*$. Hence every symmetric arc projector $P_\nu$ also commutes with $D_b$. The terminal hinge satisfies $D_bv=-v$ and the chosen root sign is plus. For $w=P_\nu v$, we therefore have $w_0=0$ and $\langle x_b+\phi_b,w\rangle=0$, including on any assigned negative zero sites. Directly from the outgoing update,
$$
\langle\delta_b,w\rangle=\langle\phi_b,Aw\rangle,\qquad
\|Aw\|\le\|(I+Q)w/2\|=\|(I-U)w/2\|\le\sin(\nu/2)\|w\|. \tag{4}
$$
The first inequality uses $A=(I+Q)/2-J/2$ with the constants in the $+1$ eigenspace of $Q$. In particular the actual pairing on the exact fixed space is zero, even if $P_0v$ is large. Any initial propagated contribution there is canceled by the full forcing. More generally its absolute outgoing contribution on this arc is at most $m\sqrt{E_b+4}\sin(\nu/2)\|P_\nu v\|$, $E_b=\|x_b\|^2$. This pays an inner arc $\nu=o(T^{-1})$ at critical energy, or $\nu=o(T^{-5/4})$ uniformly up to $8T$. The estimate concerns the combined terminal value. Applying it at the much wider propagation cut in (3) leaves a decision-scale gap.

## Certified reversals on actual primes

Take $L=2T$, $\omega=\sqrt{8\log T/L}$, $D_b(0)=+1$ and $\eta=1/200$. Write $V_{\rm hom}=-m\langle B^L\delta_s,v\rangle$, $V_{\rm slow}=-m\langle B^L\delta_s,P_\omega v\rangle$, and $V_F=-m\langle F_L,v\rangle$. The two primes were selected by a floating screen for a sign reversal; every quantity in the table was then enclosed independently of that screen. The cut is about $1.1774$ or $1.1347$ radians here. The cosine bound holds on the whole interval $[0,\pi]$. The data use the indicated cut without rounding it to one radian.

| $p$ | $T$ | hinge sites | positive site-times | $Z$ | $V_{\rm slow}$ | $V_{\rm hom}$ | $V_F$ | $V$ | $E_v$ | $H$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 97 | 4 | 2 | 0 | .190778 | .347015 | .344393 | −.300223 | .044170 | −.307432 | .160824 |
| 149 | 5 | 8 | 0 | .170939 | −.392379 | −.380050 | .605263 | .225213 | −.487741 | .542015 |

At $149$, $V_{\rm slow}-Z-E_v<-0.07557$ while $V-Z-E_v>0.54201$. Even restoring the exact signed drift leaves a false nonpositive verdict if one substitutes the homogeneous slow velocity. The entire homogeneous term makes the same sign error. At $97$, $V_{\rm slow}-Z>0.15623$ while $V-Z<-0.14660$. Thus the outgoing comparison reverses in **both** directions on genuine empty visits. The combined correction has either sign. At both primes discarding the negative drift would understate the hinge. These are finite sign and size obstructions; neither row establishes any asymptotic premise about $E_v$.

| $p$ | $D$ | $C_v$ | signed prefix | root forcing | mean forcing | initial activity | interior activity |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 97 | .014289 | .263476 | −.086986 | .014265 | .020391 | −.297097 | −.037782 |
| 149 | .022787 | .274204 | −.126052 | .017070 | .068451 | .447431 | .072311 |

The last four columns use $-m$ times their signed pairings in (3). The exact-input checker constructs the least generator and Legendre multiplier by integer arithmetic. It encloses both original trajectories using 768-bit Arb and the interval DFT, takes cold through $b+1$, separates every hinge-support and visit decision and checks (1), (2) and the assembled vector in (3). No assumed sign is used for an interval straddling zero.

For the sharp projector, let $S_U=(U+U^*)/2$, $c=\cos\omega$. The script uses binary64 Ritz vectors $u_j$ and values $\lambda_j$ only as explicit dyadic trial inputs. With $a_j=\langle v,u_j\rangle$, the candidate for $P_\omega v$ is $z=\sum_{\lambda_j>c}a_j u_j$. The spectral theorem gives
$$
\|P_\omega v-z\|\le\|v-\sum_j a_ju_j\|
+\sum_j |a_j|\,\|(S_U-\lambda_j)u_j\|/|\lambda_j-c|.
$$
Indeed, an inside trial's outside spectral component, or an outside trial's inside component, has at least the indicated separation. This proof requires neither exact trial orthogonality nor a guessed count of eigenvalues. Arb bounds the right side below $10^{-10}$ in both cases and inflates the signed pairing by $m\|B^L\delta_s\|$ times that bound. The saved JSONL gives outward intervals for each entry. [Prime code](paley-262-outgoing-velocity-freeze-prime.py) · [Prime enclosures](paley-262-outgoing-velocity-freeze-prime.jsonl)

## A fixed-window obstruction at growing depth in the Walsh comparison

The obstruction persists for $L=T$ at critical energy in the centered flat reflection family of the R261 audit. Here $q=2^k$, $n=2q^2$ and $0<\eta<\gamma=\sqrt2-1$ is fixed. This $q$ is the axis size, distinct from the $m=d-1$ charged rows. Use the actual five-cell restriction in the orthonormal counting basis of the cells $0,A',A_1,E_+,E_-$, with sizes $1,q-1,q,N/2,N/2$, $N=n-2q$. Let $A_0=\{0\}\cup A'$, $\rho=q/n$, and define
$$
V_0=\frac{1_{A_0}-\rho\mathbf1}{\sqrt{q(1-\rho)}},\quad
U_0=\frac{e_0-1_{A_0}/q}{\sqrt{1-1/q}},\quad
W=\frac{1_{E_+}-1_{E_-}}{\sqrt N},\quad
R=[\,V_0,\,(U_0-W)/\sqrt2\,].
$$
In this subspace $Q=I-2RR^*$, $K=Q-J$. The columns of $R$ are orthonormal. R261 supplies its ambient flat realization, the identical floors and timing, and the following forward estimates. Eventually the true hinge is $v=1_{A'}/\sqrt{q-1}$, all four bulk signs are constant on $I$ in the order $-,-,+,-$, and for the per-site height $y_t=x_t(A')$,
$$
\Delta y_t=-(\gamma+o(1))/\sqrt n\quad(a\le t\le b),\qquad
E_b/\sqrt T\longrightarrow8\sqrt2\,\gamma^2 .
$$
Here and below $\Delta$ is the forward difference, with errors uniform on the indicated rows. The audited $A'$ warm occupations, absolute cold prefix and early norms imply $Z/T^{1/4}\to c_\eta$, where $c_u=4\,2^{-1/4}u$. For example $C_v\le m\sqrt{q-1}/\sqrt{nT}$ and the signed prefix is $O(1)$. Consequently $V/T^{1/4}\to c_\gamma$, $E_v=o(T^{1/4})$ by the uniform row formula, and $H/T^{1/4}\to c_\gamma-c_\eta>0$. This comparison satisfies even the two-sided drift premise. [R261 audit, model and forward estimates](gpt-independent-audit-261.md#model-obstruction-and-its-exact-scale)

**The actual slow plane.** Choose the binary root sign plus. The two positive coordinates of $D_b$ in the cell basis are $0,E_+$. Let $C$ be those two rows of $R$, so with $c_0=1-1/\sqrt2$,
$$
 C=\begin{pmatrix}
 q^{-1/2}(1+O(q^{-1})) & \sqrt{1-1/q}/\sqrt2\\
 -(2\sqrt q)^{-1}(1+O(q^{-1})) & -1/2
 \end{pmatrix}.
$$
The large singular value tends to $\sqrt3/2$ with error $O(q^{-1/2})$. The determinant is $-c_0/(2\sqrt q)+O(q^{-3/2})$. Thus the small singular value is $c_0/\sqrt{3q}+O(q^{-1})$. Write it as $\sin\beta$.

For clarity, if $u$ is the unit principal vector in $\operatorname{ran}R$ for singular value $\sigma$, then $u=\sqrt{1-\sigma^2}\,e_-+\sigma e_+$ with unit vectors from the negative and positive coordinates of $D_b$. These pairs of components are orthogonal for the two principal vectors, by diagonalizing $C^*C$. In the corresponding plane $Q$ reflects across $u^\perp$ and $D_b$ across $e_+$. Their product has angles $\pm2\arcsin\sigma$ (multiply the two $2$-by-$2$ matrices). The fifth direction lies in the negative coordinates of $D_b$ and outside $\operatorname{ran}R$, so has eigenvalue $-1$ for $U$. Only the plane with angle $2\beta$ enters $P_\omega$ for large $q$, since $\omega=\sqrt{8\log T/T}$, $2\beta\asymp q^{-1/2}$ and the other angles stay bounded away from zero. This statement concerns the invariant cells seen by the orbit; the ambient complement reduces the frozen operators and contributes zero to the pairing. Since $V_0=v+O(q^{-1/2})$ in norm, $D_bv=-v$, and $QV_0=-V_0$, we have $\|(I-U)v\|=O(q^{-1/2})$. Separation from $+1$ on the other cell modes gives $\|(I-P_\omega)v\|=O(q^{-1/2})$.

**Direction of the incoming velocity.** At $s=b-T=3T$ the full cell vector satisfies
$$
\delta_s=-\frac{\gamma}{\sqrt{2q}}v+o(q^{-1/2}) . \tag{5}
$$
Here are the estimates for the other four coordinates. Write the exterior heights as $\ell_t\pm \langle W,x_t\rangle/\sqrt N$, $R_t=x_t(0)$, and $y'_t=x_t(A_1)$. R261 gives $|R_t|+|y_t|=O(T/q)$, $y'_t<0$ and $\|\delta_t\|=O(\log q/\sqrt q)$ on the delayed window. The audited $A_1$ row at these negative heights reads
$$
 y'_{t+1}=-\overline{\phi_t}/2+\frac{\rho}{1-\rho}
             (\operatorname{mean}_{A_0}\phi_t-\overline{\phi_t}).
$$
Subtract consecutive rows. The whole-space mean changes by at most $\|\delta_{t-1}\|/\sqrt n$ and the $A_0$ mean by at most $\|\delta_{t-1}\|/\sqrt q$ by Lipschitz continuity. Thus $\sqrt q\,|\Delta y'_t|=O(\log q/q)$ from $a+1$ on. Centering gives $\sqrt N\ell_t=-(R_t+(q-1)y_t+qy'_t)/\sqrt N$, whose increments are $O(1/q)$ there.

The $U_0$ scalar update is the midpoint with input $\langle W,\phi_t\rangle=\sqrt N\ell_t$, by the fixed exterior signs and $KU_0=W$. Its increment is a geometric average of input increments, hence $O(1/q)$ from $2a$ on (the initial term decays as $2^{-a+O(1)}$). Since $\langle U_0,x_t\rangle=\sqrt{1-1/q}(R_t-y_t)$, also $\Delta R_t=O(1/q)$. Similarly the $W$ scalar has input $\sqrt{1-1/q}(\gamma_t-|y_t|)$ with increments $O(1/q)$, so its increments are $O(1/q)$ from $3a$ on. Both normalized exterior coordinates now have increments $O(1/q)$. The $A'$ coordinate is $\sqrt{q-1}\,\Delta y_s$, which proves (5).

**Rotation and the debit.** On that slow plane $B^T$ rotates by $T\beta$ and multiplies lengths by $(\cos\beta)^T=1+o(1)$ because $T\beta^2=O(q^{-1/3})$. Taking a real self-pairing kills the sine component. Contraction, (5) and $\|P_\omega v\|\to1$ give
$$
 \frac{V_{\rm slow}}{T^{1/4}}=c_\gamma\cos(T\beta)+o(1),
 \qquad \frac{V_{\rm hom}-V_{\rm slow}}{T^{1/4}}=o(1). \tag{6}
$$
There are infinitely many dyadic $q$ for which $\cos(T\beta)\le o(1)$. Indeed $T\beta=A_*q^{1/6}+o(1)$ with $A_*=2^{1/3}c_0/\sqrt3$. At least one of $A_*/(2\pi)$ and $2^{1/6}A_*/(2\pi)$ is irrational since their ratio is irrational. Use the corresponding $r\in\{0,1\}$ and $q=2^{6j+r}$. The fractional binary digits of the irrational change value infinitely often. At every shift that starts with 01 or 10, its fractional part lies in $[1/4,3/4]$. Thus along these $j$ the cosine of the leading phase is nonpositive. No window length was selected from the computed angles.

Along this subsequence the slow homogeneous comparison has normalized excess $(V_{\rm slow}-Z-E_v)/T^{1/4}\le -c_\eta+o(1)$, while the true excess tends to $c_\gamma-c_\eta>0$. In particular $V_F/T^{1/4}\ge c_\gamma-o(1)$. The **sum of just the two rank-one streams** already has this lower bound up to $o(1)$ after the same normalization. To see this, every bulk defect vanishes throughout $[s,b]$. The root derivative of $\sqrt{u^2+4}$ is Lipschitz, $|R_t-R_b|=O(T/q)$ and $|\Delta R_t|=O(1/q)$. By the mean value theorem $|\Delta r_t(0)|=O(T/q^2)$ there. Contraction in the unshifted difference sum bounds the *combined* activity vector by $O(T^2/q^2)=o(q^{-1/2})$. Multiplication by $m/T^{1/4}=O(\sqrt q)$ pays it. Together (3) and (6) now prove the lower bound on root plus mean with their actual signs. This rules out discarding the joint correction at the original debit even with fixed bulk signs, coherent drift and essentially full receiver weight in the genuine model slow space.

For a numerical cross-check, the model code advances both orbits on the orthonormal cells and accumulates the four signed terms using $B^*$. At $q=2^{18}$, $\eta=.1$, quantities divided by $T^{1/4}$ are $V_{\rm slow}=-.185563$, $Z=.335152$, $E_v=-.002326$, $V=1.383780$ and $H=1.050955$. The root and mean contributions are $.787429$ and $.782331$. This is binary64; the infinite-family result follows from (5)–(6) and the orbit estimates. The planted cells and their angle expansion are specific to this comparison; they supply no prime or square-Paley subsequence. [Model code](paley-262-outgoing-velocity-freeze-walsh.py) · [Model replay](paley-262-outgoing-velocity-freeze-walsh.jsonl)

## Verdict

**Hold the prime joint estimate.** Substitution of the homogeneous slow contribution fails as an exact signed test on the genuine prime map, in both directions. In the centered Walsh class it fails at decision scale even for the fixed window $L=T$, $|E_v|=o(T^{1/4})$, honest empty visits and negligible total late activity correction. The surviving root-plus-mean contribution can change which side of the full debit the comparison lands on. The true fixed-space cancellation (4) removes an inner angular region under its explicit rate. The wider prime slow response and forcing remain jointly unpriced.

For the full prime route the remaining estimate is
$$
 [\,V_{\rm slow}+V_F-Z-E_v\,]_+=o(T^{1/4}) \tag{7}
$$
at the propagation cut above, since the homogeneous high-angle error is subcritical on every visit history. With $(E_v)_-=o(T^{1/4})$ the stronger bound $V_{\rm slow}+V_F\le Z+o(T^{1/4})$ suffices. With $|E_v|=o(T^{1/4})$ it is equivalent. The small-energy case follows from $H\le\sqrt{E_b}$. Both $E_b\asymp\sqrt T$ and $E_b/\sqrt T\to\infty$ through $E_b\le2b=8T$ remain unresolved on primes. No change to the ordinary prime theta conclusion follows.

**One ranked next discriminator.** On actual primes take $L=T$, positive binary root, honest empty visits and $\sum_{t=s}^{b-1}\|r_{t+1}-r_t\|=o(T^{-3/4})$. This concrete sufficient phase condition pays the complete difference stream at $o(T^{1/4})$ after multiplication by $m$. It holds on the obstructing model. Test whether the two signed, scalar-driven prime responses fit the *remaining* debit together. With $w_h=(B^*)^h v$, $h=b-1-t$ and $M_b(0)=x_b(0)/\gamma_b$, the exact proposed test on this class is
$$
 \frac m2\sum_{t=s}^{b-1}\left[
 (1-M_b(0))\delta_t(0)\langle k,w_h\rangle+
 \overline{D_b\delta_t}\langle\mathbf1,w_h\rangle\right]
 \le Z+E_v-V_{\rm slow}+o(T^{1/4}).
$$
The two driving scalars and their impulse responses are taken from the same prime orbit and freeze. A bound would settle that phase-controlled subcase with the actual signed drift. On the further one-sided coherent subcase one may aim for $Z-V_{\rm slow}$ on the right, with the same error. An infinite decision-scale violation of the displayed, drift-restored inequality under its hypotheses would violate the first tail. For a phase variation above this price, (7) still retains its signed activity terms. This discriminator is recorded only.

## Replay and provenance

From the repository root, the following commands recompute both owned outputs and compare the saved bytes. The prime intervals use python-flint 0.9.0 and NumPy 2.3.5 in the repository environment. The model output uses eight decimals for decision-normalized values.

~~~sh
set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
stem=research/paley-262-outgoing-velocity-freeze
outdir=$(mktemp -d)
for family in prime walsh
do
    .venv/bin/python -B "$stem-$family.py" > "$outdir/$family.jsonl"
    cmp "$stem-$family.jsonl" "$outdir/$family.jsonl"
done
report=research/gpt-outgoing-velocity-freeze-262.md
pandoc --from=markdown+tex_math_dollars --to=json "$report" > "$outdir/report.json"
shasum -a 256 "$report" "$stem"-*
~~~

SHA-256 values of the additional owned files follow. The hash of the complete UTF-8 report is returned in the delivery receipt and reproduced by the last command.

~~~text
826fc64f3953537b06e64f6d3a1146d2e1d1c65521625b53bfb4cb2aacadc940  paley-262-outgoing-velocity-freeze-prime.py
219785d79796ffc27859acd42b12f56e5667e469132740f6f8a197bb9843b8d1  paley-262-outgoing-velocity-freeze-prime.jsonl
3ed44e72d6f6ee0fbe7f9ed6adb41320c91b1f368bd5afb5ce01e994d021d94a  paley-262-outgoing-velocity-freeze-walsh.py
c69fc9321a558c61b60b092b42d164ecc0df83228d819af840c1769d69459528  paley-262-outgoing-velocity-freeze-walsh.jsonl
~~~

Frozen input hashes verified before calculation, relative to the repository root:

~~~text
e44ebf7d0a6eca1827a8870406b4ad0c96d253568f6db2d848233beb45cb3a43  coordination/round-261.json
861de7a128cba8ef05da2659522c6e46937e9d02a74fc447f0ec3b425e6f47c1  research/round-260-acceptance.json
9d69b73c9265df5928a5beef0ce882eb2a4ce40af89c71f200606d147732aff5  research/round-261-acceptance.json
56aab51a918faa3aadaf30d902528ba1c4724352eaf2dc2611251a0d9fd475da  research/gpt-lag-to-terminal-visits-261.md
0843d79da693726e22dd38c3ec3926db239d2709eabb00033a74d0c6b5b47950  research/gpt-independent-audit-261.md
fc56d9831e4001b1056a26b2065a80348f6299b24af7c780b4b8b87144dbd47b  research/gpt-independent-audit-260.md
467288ad2864cb4c2e1dfe5763890b53417d63aea6e79da0d6a4875d697b9e58  research/gpt-isolated-audit-220.md
02908aac27b96c906c7d5b0541392778f4ca44a4d3946f1f57f68c9e2075d772  coordination/drafts/round-262-outgoing-velocity-freeze.md
~~~
