# R265 · One resolvent insertion can reverse the signed comparison

## Verdict

**Refuted for a specific weighted shortcut.** Keep the actual terminal signs, the smooth radius, both exterior vectors and the full perturbation $\Delta$. Replace just the Woodbury inverse $(B_\Delta^{-1}+X^\mathsf{T}R_0X)^{-1}$ by $B_\Delta$. This is the first resolvent insertion, equivalently the linearization of the filter along $\Lambda_0+t\Delta$ at $t=0$, evaluated at $t=1$. It can give the wrong sign against the full original debit on a genuine prime. At $p=181$ and $\eta=119/1000$, the actual excess is $0.0020063711$ and the substituted excess is $-0.51346399$. All other terms, including both exact cutoff remainders, are identical.

On the audited five-cell Walsh sequence, this shortcut misses $(c_\gamma+o(1))T^{1/4}$ on the *whole* sequence. Even with one insertion the normalized surrogate mean is $O(q^{-1/6}G^{-4})$. The reason is an exact zero of the divided difference between the two opposite small binary eigenvalues, together with a quadratic bound on the remaining diagonal matrix element. The true joint signed prime estimate at growing order and the ordinary theta limit remain open. This is a sole-investigator assessment for `cand:delayed-window-negative-tail`.

## The true endpoint and its charges

Fix $\eta>0$ along primes $p\equiv1\pmod4$. Use $n=(p-1)/2$, $T=\lceil n^{1/3}\rceil$, $a=\lfloor\sqrt T\rfloor$, $l=a+1$, $b=4T$, $d=b-a$, $m=d-1$, $I=\{l,\ldots,b-1\}$, $s=3T$, $L=T$. Inner products are counting inner products. For a primitive root $g_*$ the Fourier multiplier $\chi(1-g_*^{2j})$ is even, since inversion multiplies the character argument by a nonzero square. Its only zero is at frequency zero. Hence $K=K^\mathsf{T}$ and $K^2=P=I_n-J$ with $J=jj^\mathsf{T}$, $j=\mathbf1/\sqrt n$.

Both orbits start at zero, use $(y+K\phi(y))/2$, $\phi_i(y)=\sqrt{y_i^2+4w_i}$, and have unit root weight. Cold $x$ has zero bulk floor, warm $z$ has floor $1/(nT)$. Put $c_t=(z_t+\phi^w(z_t))/2$, $\theta=\eta d/\sqrt n$, and take the hinge $g_0=0$ and $g_i=[-x_b(i)-|x_a(i)|-\sum_{t\in I}c_t(i)-\theta]_+$ on the bulk. Write $H=\|g\|$, $v=g/H$ when $H>0$ and $v=0$ otherwise, $w=Pv$. Define $\delta_t=x_{t+1}-x_t$. Pairing on the active sites and summing $m$ true increments gives
$$
\begin{aligned}
 D&=\theta\|v\|_1,\qquad C_v=\sum_{t\in I}\langle c_t,v\rangle,\qquad
 Z=D+C_v+\langle x_l+|x_a|,v\rangle,\\
 E_v&=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle
     =\langle x_b-x_l-m\delta_b,v\rangle,\qquad
 H=-m\langle\delta_b,w\rangle-Z-E_v .
\end{aligned} \tag{1}
$$
The $d$ threshold units, all $m$ warm activations, signed prefix and outgoing $x_{b+1}-x_b$ occur here. At $H=0$ the paired expressions vanish. The first charged tail asks for $H=o(T^{1/4})$.

Take minus on terminal bulk ties on each inversion atom. The true $M=M_b$ has the terminal bulk signs and $M(0)=x_b(0)/\sqrt{4+x_b(0)^2}$. On the centered space write $S=PMP$, $C=KS$, $N=I-C$, $A=(I+C)/2$, $u=\delta_s$. These operators use the true mark. With $f=\phi^0(x_b)$, $h=PMj$, $\mu=\langle j,f\rangle/2$, $r_t=(\phi^0(x_t)-f-M(x_t-x_b))/2$ and $r_b=0$ one has
$$
 \delta_b=A^T u+Y=N^*Kf/2-\mu h,\qquad
 Y=\sum_{t=s}^{b-1} A^{b-1-t}K(r_{t+1}-r_t)=Y_0+Y_{\rm bulk}. \tag{2}
$$
Here $A^T$ is a power. Subtract the two consecutive orbit updates for the first equality, splitting the marked and bulk inputs before $K$. For the second use $Mf=x_b$ at every site and $N^*Kf=Kf-PMPf=2\delta_b+2\mu h$. Also $\|f\|^2=E_b+4$, $E_b=\|x_b\|^2$, and squaring $Kf=x_b+2\delta_b$ gives $\mu^2=1-\langle x_b,\delta_b\rangle-\|\delta_b\|^2$. The inherited late speed is $\|\delta_b\|\le\|u\|\ll T^{-1/4}$.

## The two spatial weights and the central times

On the centered space $\Lambda=(K-S)K(K-S)=K-2S+SKS=KN^2$ is real self-adjoint. Thus $N^2=K\Lambda$, $(N^*)^2=\Lambda K$. Use $L_t=k_t(\Lambda)$, $k_t(x)=t^2/(x^2+t^2)$, $\widehat L_t=K L_t K$. For $g_t(x)=x/(x^2+t^2)$, $\|g_t\|_\infty=1/(2t)$ and
$$
 I-\widehat L_t=N^2g_t(\Lambda)K,\qquad I-L_t=(N^*)^2 K g_t(\Lambda).
$$
Let $p_r(i)=2^{-r}\binom ri$ on its support and zero elsewhere. The coefficients of $NA^r$ are the first differences of $p_r$. Their absolute sum, including endpoints, is $2\max_i p_r(i)\ll(r+1)^{-1/2}$. Multiplying the two bounds with $r=\lfloor T/2\rfloor,\lceil T/2\rceil$ gives $\|A^T N^2\|=\|N^2 A^T\|\ll T^{-1}$. Discard first the input complement and then the output complement on the retained input. For any centered $w'$ the cost in the pairing is at most $\|N^2A^T\|\|u\|\|w'\|/t$. The second term uses $N^2 A^T\widehat L_t u$ paired with $K g_t(\Lambda)w'$. This leaves the actual $A^T$ between the weights.

Put $G=\log(2+T)$, $\tau=G/\sqrt T$, $w'=(I-L_\rho)w$. Define the signed smooth annular score and the activity on exactly this test by
$$
 \mathcal A=-m\langle A^T\widehat L_\tau u,L_\tau(I-L_\rho)w\rangle,\qquad
 \mathcal Y=-m\langle Y,(I-L_\rho)w\rangle. \tag{3}
$$
The outer error costs $O(T^{1/4}/G)$. In $\mathcal A$ we may replace the power by $\sum_{i\in J_T}p_T(i) C^i$ with $J_T=\{0\le i\le T:|i-T/2|\le\sqrt{T\log T}\}$. The binomial exponential moment $\cosh(t/2)^T\le e^{Tt^2/8}$ bounds the omitted probability by $2T^{-2}$. All exterior weights and $C$ contract, so the additional multiplied cost is $O(T^{-5/4})$. Denote this central sum score by $\mathcal A_c$.

For $z=L_\rho y$, $\|z\|\le\|y\|$ and $\|N^2z\|\le(\rho/2)\|y\|$. Telescoping $I-C^k$ twice gives $\|Nz\|\le 2\|z\|/k+(k-1)\|N^2z\|/2$. Take $k=\lceil\rho^{-1/2}\rceil$, $0<\rho\le1$. Then $\|NL_\rho\|\ll\sqrt\rho$. The exact forward defect on centered $z$ is
$$
 |\langle h,z\rangle|^2+(1-M(0)^2)|z(0)|^2
  =\|z\|^2-\|Cz\|^2=2\langle Nz,z\rangle-\|Nz\|^2 .
$$
Consequently $\|L_\rho h\|\ll\rho^{1/4}$. Both bounds also apply to the sharp $E_\rho=\mathbf1_{[-\rho,\rho]}(\Lambda)$ by $\|\Lambda E_\rho\|\le\rho$. On the exact kernel, take $k\to\infty$ to get $Nz=0$ and then $\langle h,z\rangle=0$.

The exact remainders are $e_{\rm out}=-m\langle A^T u,(I-L_\rho)w\rangle-\mathcal A$ and $e_{\rm in}=-(m/2)\langle Kf,N L_\rho w\rangle$. Thus (1)–(3) give
$$
 H=\mathcal A + m\mu\langle h,L_\rho w\rangle
     +\mathcal Y-Z-E_v+e_{\rm out}+e_{\rm in},\qquad
 |e_{\rm in}|\ll m\sqrt{E_b+4}\sqrt\rho . \tag{4}
$$
The finite checks use this exact version. The following rates give $O(T^{1/4}/G)$ for each remainder and for the entire mean tested at $\rho_0$.

| Energy | $\mu$ bound | $\rho$ | $\rho_0$ |
| --- | --- | --- | --- |
| $E_b\asymp\sqrt T$ | $O(1)$ | $T^{-2}G^{-2}$ | $T^{-3}G^{-4}$ |
| $\sqrt T\ll E_b\le8T$ | $O(T^{1/8})$ | $T^{-5/2}G^{-2}$ | $T^{-7/2}G^{-4}$ |

Indeed the tiny mean costs $O(m\mu\rho_0^{1/4})$. The rest of the outgoing pairing there costs $O(m\sqrt{E_b+4}\sqrt{\rho_0})$. The support identity already gives $H\le\sqrt{E_b}$ at $E_b=o(\sqrt T)$. The smooth inner mean in (4) can therefore use $L_\rho-L_{\rho_0}$ at the indicated accuracy. The exact finite formula and the Woodbury calculation below use $L_\rho$ itself.

For comparison, with the two *sharp* weights $F_\tau=KE_\tau K$, $E_\tau$, the outer output on the sharp complement is exactly $(E_\tau-E_\rho)w$. The signed sharp mean can use $(E_\rho-E_{\rho_0})w$, and the activity is $-m\langle Y,(I-E_\rho)w\rangle$. These follow by the same factorization using the high reciprocal in place of $g_\tau$. The smooth annulus in (3) is the product $L_\tau(I-L_\rho)$, with tails on both sides of the sharp interval. Neither set of weights need commute with $A$.

A norm price $m\|Y\|=o(T^{1/4})$ pays both complementary tests. A subcritical absolute scalar price for just the indicated complement suffices for its own formula, including when inner activity is large. Without that price keep $\mathcal Y$, including any unpriced marked and bulk stream with its sign. Equation (4) uses the true inner outgoing step regardless. Homogeneous transfer on the inner test alone costs the actual inner activity there. A whole-test scalar price in (1) does not authorize either redistribution. In particular, the sharp complementary scalar premise in R264 alone leaves the smooth $\mathcal Y$ in (4).

The first subclass uses honest empty visits, namely no strictly positive cold height on the hinge support at times $I$, critical energy and the applicable activity payment. Other donors can still switch. Equations (1)–(4) hold on every visit history. On empty visits the inherited adjoint first rectangle keeps its actual signed prefix, vanishing honest affine defect and $O(1+G^2)$ static Abel cost. On visits its second rectangle, temporal costs, signed affine correction and actual prefix retain their original obligations. No visit or activity premise is deduced from the spatial cuts.

## Binary baseline and the exact signed inverse

Extend $\Lambda$ by zero on constants, and set $Q=K+J$, $D_b=M$ off root, $D_b(0)=1$, $\Lambda_0=Q-2D_b+D_bQD_b$. The mixed binary sign blocks vanish. With $P_\pm$ denoting coordinate sign projections in this paragraph, the blocks are $2(Q_{++}-I_{++})$ and $2(Q_{--}+I_{--})=4P_-(\Pi_++J)P_-$, where $\Pi_+=(P+K)/2$. The negative block contains $v$ and excludes the mark. Write $z=k_\rho(\Lambda_0)v$. It stays in this block. Since $j$ belongs to the range of the orthogonal projection $\Pi_++J$,
$$
 |\langle j,z\rangle|^2\le \|(\Pi_++J)z\|^2=\tfrac14\langle z,\Lambda_0z\rangle
 \le \tfrac14\sup_{x\ge0}x k_\rho(x)^2\,\|v\|^2\ll\rho .
$$
The sharp binary inner interval gives the same bound on $[0,\rho]$ in the negative block. On that block $h=-(1+\langle j,Mj\rangle)j$ coordinatewise. Thus the binary baseline $M_0=m\mu\langle h,k_\rho(\Lambda_0)v\rangle$ costs $O(m\mu\sqrt\rho)$, in particular $O(1/G)$ at critical energy and $O(T^{-1/8}/G)$ on the stated larger-energy branch. This uses the **uncentered** exterior $v$ on the binary side. The genuine full filter has $\langle h,k_\rho(\Lambda)v\rangle=\langle h,L_\rho Pv\rangle$ since $h\perp j$.

For $\Delta=\Lambda-\Lambda_0$, $S-D_b$ has rank at most three (two from centering and one from the root). Telescoping $SKS-D_bQD_b$ costs ranks $3+1+3$. Adding the linear terms costs $3+1$, giving $r=\operatorname{rank}\Delta\le11$. This gives half-line count differences at most eleven, or twenty-two on bounded intervals with the genuine full-space constant zero included. For $r>0$ choose real orthonormal $X$ spanning the range and set $B_\Delta=X^\mathsf{T}\Delta X$. It is invertible, and $\Delta=XB_\Delta X^\mathsf{T}$. With $R_0=(\Lambda_0-i\rho I)^{-1}$ set $W_\rho=B_\Delta^{-1}+X^\mathsf{T}R_0X$. The Hermitian imaginary part of $W_\rho$ is $\rho X^\mathsf{T}R_0^*R_0X>0$, so its inverse exists. Multiplying the resolvent equation, then using $k_\rho(t)=\rho\,\mathrm{Im}(t-i\rho)^{-1}$, gives
$$
 M_{\rm true}=m\mu\langle h,L_\rho w\rangle
   =M_0-m\mu\rho\,\mathrm{Im}\big[h^\mathsf{T}R_0X W_\rho^{-1} X^\mathsf{T}R_0v\big]. \tag{5}
$$
Both endpoint contractions use ordinary transpose. The adjoint occurs only in the positivity argument. For rank zero only $M_0$ remains. The tested shortcut gives
$$
 M_1=M_0-m\mu\rho\,\mathrm{Im}\big[h^\mathsf{T}R_0\Delta R_0v\big]. \tag{6}
$$
This is basis invariant and includes all inter-channel entries of a single genuine perturbation. Equations (5) and (6) differ solely in the small inverse.

## Why one insertion loses the decision-scale term on Walsh cells

Use the corrected R262–R264 model orbit with $q=2^k$, $n=2q^2$, $0<\eta<\gamma=\sqrt2-1$, and $c_y=4\,2^{-1/4}y$. The inherited trajectory estimates give the normalized $A'$ indicator as $v$ eventually, honest empty visits, $E_b\asymp\sqrt T$, $\|u\|=O(q^{-1/2})$, $m\|Y\|=o(T^{1/4})$, $E_v=o(T^{1/4})$, $Z/T^{1/4}\to c_\eta$ and $-m\langle\delta_b,w\rangle/T^{1/4}\to c_\gamma$. Both starts, floors and the original debit are the model versions above. The five orthonormal indicators of the cells $0,A',A_1,E_+,E_-$ span a reducing space containing the endpoints. Its sizes are $1,q-1,q,q^2-q,q^2-q$ respectively.

Here are checks of the two different small scales. In the centered cell space the true $M(0)=O(T/q)$ and the four bulk signs are $-,-,+,-$. In the limiting basis $e_0,v,e_{A_1},(e_{E_+}-e_{E_-})/\sqrt2$, $K$ exchanges the first and fourth vectors and acts by $-1,+1$ on the middle two. Thus $N$ tends to $\operatorname{diag}(1,0,2,1)$, and the true $KN^2$ has one isolated small eigenline converging to $v$. For $y=Pv/\|Pv\|$, the forms of $I+K$ and $I+S$ on $y$ are $O(q^{-1})$ since $y$ is within $O(q^{-1/2})$ of the true negative centered $A_0$ direction and of $v$ respectively, with $Mv=-v$. The operators applied to $y$ are $O(q^{-1/2})$ by positivity. Expanding $N=(I+K)+(I+S)-(I+K)(I+S)$ bounds its scalar entry on $y$ by $O(q^{-1})$ and both off-diagonal row and column by $O(q^{-1/2})$. The complementary block has bounded inverse by its limit. A scalar Schur complement now gives $|\det N|=O(q^{-1})$, hence $|\lambda_*|=O(q^{-2})$ since $|\det\Lambda|=|\det N|^2$ on the four centered cells.

As $q^{-2}\asymp T^{-3}\ll\rho$, the genuine smooth multiplier on that line tends to one. On the three other centered cells' eigenmodes the multiplier is $O(\rho^2)$. Hence $\|L_\rho w-w\|=o(1)$ on these cells. Since $(m/T^{1/4})\|\delta_b\|=O(1)$, (2) and the smooth inner remainder give $M_{\rm true}/T^{1/4}\to c_\gamma$. A subsequence $|\lambda_*|=o(T^{-3})$ would make the normalized outgoing pairing on that eigenline vanish by the sharp $O(m\sqrt{E_b+4}\sqrt{|\lambda_*|}+m\mu|\lambda_*|^{1/4})$ bound, contradicting the outgoing limit. Thus $|\lambda_*|\asymp T^{-3}$. The smooth annulus has $\mathcal A=o(T^{1/4})$ here since its output test has norm $o(1)$ and $(m/T^{1/4})\|u\|=O(1)$.

For the binary pencil, let $R$ be the two negative orthonormal columns of $Q=I-2RR^\mathsf{T}$ on the five cells. In the R262 model these are the centered $A_0=\{0\}\cup A'$ direction and $(U_0-(e_{E_+}-e_{E_-})/\sqrt2)/\sqrt2$, with $U_0=(e_0-\mathbf1_{A_0}/q)/\sqrt{1-1/q}$ in counting coordinates. On the two positive sign coordinates $0,E_+$, the two-row restriction of $R$ has largest singular value tending to $\sqrt3/2$ and determinant $-(1-1/\sqrt2)/(2\sqrt q)+O(q^{-3/2})$. Indeed its rows are $(q^{-1/2}(1+O(q^{-1})),\sqrt{1-1/q}/\sqrt2)$ and $(-(1+O(q^{-1}))/(2\sqrt q),-1/2)$. Its small singular value is $\sigma=(1-1/\sqrt2)/\sqrt{3q}+O(q^{-1})$. For either singular value $s_*$, the squared singular values of the two complementary row restrictions are $s_*^2$ and $1-s_*^2$ on the same right singular vector. The binary blocks $-4R_+R_+^\mathsf{T}$ and $4(I_--R_-R_-^\mathsf{T})$ therefore have opposite eigenvalues $\mp4s_*^2$. The additional negative-block eigenvalue is $4$. In particular there is a pair $-a_q,+a_q$, $a_q=4\sigma^2\asymp q^{-1}$, and the other three eigenvalues stay away from zero. This is an exact opposite pair at each $q$.

Write $P_\lambda$ for the binary spectral projections on the five cells. In $-\rho\,\mathrm{Im}(R_0\Delta R_0)$ the $(\lambda,\nu)$ block is $k_\rho[\lambda,\nu]P_\lambda\Delta P_\nu$. This follows by subtracting the two scalar resolvents. The coefficient is the divided difference, equal to $k_\rho'(\lambda)$ on the diagonal. The following bounds cover every weighted block.

- The blocks between $-a_q$ and $a_q$ vanish **exactly**, since $k_\rho$ is even. The $(-a_q,-a_q)$ block has zero input because $D_b v=-v$ and that line is on the positive sign block.
- For a unit eigenvector $t$ on the $a_q$ line, $\|(Q+I)t\|^2=2\langle t,(Q+I)t\rangle=a_q$. Since $Qj=j$, $|j^\mathsf{T}t|\le\sqrt{a_q}/2$. Also $Mt=-t$ and $St=-Pt-(j^\mathsf{T}t)PMj$. These identities yield $\|(K-S)t\|=O(\sqrt{a_q})$. From $\Lambda=(K-S)K(K-S)$ on the full space, $|t^\mathsf{T}\Delta t|\le\|(K-S)t\|^2+a_q=O(a_q)$. Thus the weighted same-line derivative is $O((\rho/a_q)^2)$, since $|k_\rho'(a_q)|\le2\rho^2/a_q^3$.
- A small/large divided difference is $O((\rho/a_q)^2)$ by the spectral gap and the two filter values. For two large eigenvalues it is $O(\rho^2)$, including opposite signs. For example the exact divided difference is $-\rho^2(\lambda+\nu)/((\lambda^2+\rho^2)(\nu^2+\rho^2))$, including the diagonal. The remaining perturbation blocks have bounded norm. There are only five cell directions.

The binary baseline on these cells itself has operator norm $O((\rho/a_q)^2)$ as a filter. Combining the three bounds and $\|v\|,\|h\|\le1$, $\mu=O(1)$, $m/T^{1/4}\asymp\sqrt q$, gives
$$
 |M_1|/T^{1/4}\ll \sqrt q(\rho q)^2\ll q^{-1/6}G^{-4},\qquad
 (M_{\rm true}-M_1)/T^{1/4}\longrightarrow c_\gamma . \tag{7}
$$
With the actual $\mathcal A,\mathcal Y,Z,E_v$ and either retained or subcritical remainders, the normalized excess changes from $c_\gamma-c_\eta>0$ to $-c_\eta<0$. This excludes reflection-uniform one-insertion control even after paying activity in norm. The Walsh family provides a comparison-model sequence only. The proof tests the first insertion specifically and does not assert failure for all finite-order approximations on primes.

## Exact-input genuine-prime checks

The following are unnormalized scores, including $m$. Both rows use the same fixed $\eta=119/1000$ and have strictly negative cold heights on the hinge support at every time in $I$. The last column changes only (5) to (6) in (4). The JSONL supplies separate outward intervals for $D,C_v$, the signed prefix, $Z,E_v$, both cutoff remainders, $\mathcal A$ and $\mathcal Y$.

| $p$ | $T$ | $H$ | $M_{\rm true}$ | $M_0$ | $M_1$ | Substituted excess |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 53 | 3 | 0.28643571 | −0.01404804 | −0.00289903 | +0.31339367 | +0.61387742 |
| 181 | 5 | 0.00200637 | −0.00627793 | −0.00115279 | −0.52174829 | −0.51346399 |

At $181$ the true annular score is $+0.05308630$, the complementary activity is $+0.01789325$, the outer and inner remainders are $-0.04652286$ and $+0.00280337$, and $Z+E_v=0.01897576$ to the displayed precision. Thus the reversal survives restoring all finite errors. At $53$ the same prescription overstates the true mean and reverses its sign. The approximation error takes both signs even with empty visits and a common threshold. These two finite primes give neither an eventual rate nor an asymptotic activity payment. I selected the threshold and examples after floating exploration.

The replay starts with integer residue tests and a real inverse DFT of the even symbol using 384-bit Arb cosines. It encloses both zero-start states through the outgoing cold update, the full signed ledger and $Y$ by its actual recurrence. Nonreal linear solves evaluate smooth filters without a spectral-boundary decision. To check the small inverse independently of the direct true solve, pivoted floating QR proposes five columns of $\Delta$ in each example. For the outward column matrix $X_c$ and corresponding principal minor $W_c$, the replay forms $\widetilde\Delta=X_c W_c^{-1}X_c^\mathsf{T}$. The resolvent identity bounds the tested mean error from this reconstruction by
$$
 m\mu\|h\|\|v\|\,\|\Delta-\widetilde\Delta\|_{\rm F}/\rho .
$$
Both resolvents are those of real symmetric matrices at $i\rho$. The code verifies this price is below $10^{-45}$ and encloses the corrected small-inverse answer using $W_c+X_c^\mathsf{T}R_0X_c$. It overlaps the independent full solve. The eigenvalue count or floating column selection supplies none of these error bounds. Internal score radii are below $10^{-45}$ before outward decimal formatting.

## Ranked next test

On the critical, honest-empty-visit prime subclass, compare the actual central annulus with the **signed contribution of the resonant directions of the exact small inverse**, at the original debit. The following normalization gives a precise cutoff at which this one test is sufficient. For $r>0$ set
$$
 V=\mathrm{Im}(X^\mathsf{T}R_0X),\quad
 U=\sqrt\rho\,R_0X V^{-1/2},\quad
 B=V^{-1/2}\big(B_\Delta^{-1}+\mathrm{Re}(X^\mathsf{T}R_0X)\big)V^{-1/2}.
$$
Here $V>0$ is real, $U^*U=I_r$, and $B$ is real symmetric. Equation (5) becomes $M_0-m\mu\,\mathrm{Im}[h^\mathsf{T}U(B+iI_r)^{-1}U^\mathsf{T}v]$. For $b_*=T^{3/4}G$ let $P_*=\mathbf1_{[-b_*,b_*]}(B)$. Outside this interval the cost after multiplication is bounded by $m\mu\|h\|\|v\|/b_*=O(T^{1/4}/G)$ at critical energy. This follows from the isometry, including $\|U^\mathsf{T}\|=1$, and the scalar inverse on each omitted direction. The cutoff may retain every direction. It is a general estimate and gives no control of their prime weights.

With a norm price or a price on the **smooth** complementary scalar, the single remaining test is
$$
 \mathcal A_c
 -m\mu\,\mathrm{Im}\big[h^\mathsf{T}U (B+iI_r)^{-1}P_*U^\mathsf{T}v\big]
 \ \le\ Z+E_v+o(T^{1/4}). \tag{8}
$$
At rank zero the matrix term is zero. A uniform upper estimate settles the first charged tail on this subclass. A positive normalized limsup of the excess at a fixed $\eta$ violates it there. For unpaid activity include $\mathcal Y$ on the left of (8). For the original R264 **sharp-only** payment, the paid test still uses the central binomial average with $F_\tau$ and $E_\tau-E_\rho$ and the signed $m\mu\langle h,(E_\rho-E_{\rho_0})w\rangle$ on the left. Its equivalence to the restored smooth formula follows from (1) and their respective subcritical errors. This is not permission to drop the smooth activity. The larger-energy branch retains its own radii and mean bound in (4). No estimate here establishes the signed domination in (8) or extends it to all genuine primes. The ranked test is recorded without dispatch.

## Replay and SHA-256

Run from the repository root with the repository environment (NumPy 2.3.5, SciPy 1.16.3 and python-flint 0.9.0). The current index and coordinator identify R264 as the latest acceptance. The assigned input bytes can be checked with the first block.

~~~sh
set -eu
shasum -a 256 -c <<'SHA'
97e4afe66100829be9243697342d50074817c205357e3c3ff590c47372cc4a25  coordination/round-264.json
85f2ae9f23ea9ff849fc376bc4ed1d36d5501e97c4dc3afc41b467efe3a2da83  research/round-263-acceptance.json
7abce0448d464d596934f859917d6d43c0c44234ad863adaf66dadc759b8466f  research/round-264-acceptance.json
4741a00c83cc34d50b00929fac5d67c75ffb1cd77db258f1a69bb8c8967e3616  research/gpt-real-pencil-binomial-cut-264.md
f5f3c0b00464dd9958aa9a0af98631d4332edbdb34bfdc26b529a6f575c6a76c  research/gpt-independent-audit-264.md
a1ab7e84cff11a0a7ae61894f739082404dc56347c5fb9983eb16bea1682097f  research/gpt-centered-root-mean-response-263.md
37e9dc04979e06f4bcd3b92853f4aa5180acc35b353d4922ef1b06532eec19eb  research/gpt-independent-audit-263.md
d02b657af079927cfc37e793164a81310113233c177233fa40885df0b8bbaf9c  research/gpt-independent-audit-262.md
205941b5db843c8a8f2cb1f7cb6930b1ccda534dcd94d2d7d1eaf54876584a3a  coordination/drafts/round-265-smooth-mean-rank-correction.md
SHA
~~~

The second block regenerates the new finite enclosures, replays the inherited finite prime/Walsh diagnostic, parses the report, and prints the complete owned-file digests. The new model conclusion (7) follows from the divided-difference proof. The inherited numerical output checks its input setup.

~~~sh
set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
dir=$(mktemp -d)
trap 'rm -r "$dir"' EXIT
stem=research/paley-265-smooth-mean-rank-correction
report=research/gpt-smooth-mean-rank-correction-265.md
.venv/bin/python -B "$stem-check.py" > "$dir/current.jsonl"
cmp "$dir/current.jsonl" "$stem-prime.jsonl"
.venv/bin/python -B research/paley-264-real-pencil-binomial-cut-check.py > "$dir/inherited.jsonl"
cmp "$dir/inherited.jsonl" research/paley-264-real-pencil-binomial-cut-check.jsonl
pandoc --from=markdown+tex_math_dollars --to=json "$report" > "$dir/report.json"
python3 -B - "$report" "$dir/report.json" <<'PY'
from collections import Counter
from pathlib import Path
import json, re, sys

raw = Path(sys.argv[1]).read_bytes()
body = raw.decode("utf-8", "strict")
assert body.endswith("\n") and all(ord(c) >= 32 or c == "\n" for c in body)
assert "\ufffd" not in body and "## Verdict\n" in body
parts = re.split(r"(?m)^~~~[^\n]*\n", body)
assert len(parts) % 2 == 1
tokens = re.findall(r"\$\$|\$", "".join(parts[::2]))
assert len(tokens) % 2 == 0 and tokens[::2] == tokens[1::2]
expected = Counter("DisplayMath" if t == "$$" else "InlineMath" for t in tokens[::2])
def walk(x):
    if isinstance(x, dict):
        yield x
        for v in x.values():
            yield from walk(v)
    if isinstance(x, list):
        for v in x:
            yield from walk(v)
seen = Counter()
for node in walk(json.loads(Path(sys.argv[2]).read_text())["blocks"]):
    if node.get("t") != "Math":
        continue
    tag, tex = node["c"]
    seen[tag["t"]] += 1
    depth = 0
    for sym in re.findall(r"(?<!\\)[{}]", tex):
        depth += 1 if sym == "{" else -1
        assert depth >= 0, tex
    assert depth == 0, tex
    envs = []
    for action, name in re.findall(r"\\(begin|end)\{([^}]+)\}", tex):
        if action == "begin":
            envs.append(name)
        else:
            assert envs and envs.pop() == name, tex
    assert not envs, tex
assert seen == expected and seen["DisplayMath"] > 0
print(dict(seen))
PY
shasum -a 256 "$report" "$stem-check.py" "$stem-prime.jsonl"
~~~

The final report digest is returned in the delivery receipt. The other owned digests are

~~~text
99d5de78680fe09ff55b355283424272df7f403dc41a7e1740b57900111bec4e  research/paley-265-smooth-mean-rank-correction-check.py
6a615143daee6d4460ddc8f4f651d0da83a9880ad202bf1747cbb246fbed0746  research/paley-265-smooth-mean-rank-correction-prime.jsonl
~~~
