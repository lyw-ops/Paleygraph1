## Independent outline before reading the candidates

I have read the assignment and its definitions only. My first test will be to extend a subgroup weight to the additive field, fix a Fourier convention, and compute the transforms of both the subgroup indicator and the centered weight. I will identify the additive zero frequency separately from the constant multiplicative character. To turn subgroup variance into an extension lower bound, I will need an inequality in the direction from variation of the actual weight to the claimed extension norm, including whatever constant is removed. A pointwise upper bound for the individual sums cannot give that direction.

For the genuine optimizer I will derive the off-root Euler inequality, including the nonnegativity multiplier, and write the resulting positive-part equation. I will compare the optimizer with the root column and check in which norm the error is small enough to preserve variation. A distribution result for that column will need the precise field parameter, lift multiplicity, exceptional parameters, and sign. I will track the density and size of separated values through the positive part.

For a repaired row I will first check nonnegativity, the root value, and the constraint that the translation is intended to enforce. I will expand the trial cost about the optimizer and test necessity as well as sufficiency, allowing for cancellation, tied ranks, and any adjustment at the root. I will keep a cost for the translation distinct from a cost for the positive part of the row. I will derive any reciprocal formulation directly from the off-root KKT equation.

For the square control I will normalize the subfield comb by its value at the identity and by its counting mass, and compute the signed action on it before pairing it with the optimizer. I will check whether the comb fits the off-root rank budget, and apply Hölder with the rank factor retained to locate the critical moment exponent.

My blind dependency judgment is that both trial tests share feasibility and the soft variational identity. A sharper translation may reuse a previously accepted comparison with the scalar gap, whose hypotheses and exact direction must be identified. The prime extension obstruction needs distributional information beyond those tests. The square test shares the translated budget and the soft normalization, but should require its own exact subfield identity. Finite interval rows can check normalization at individual inputs only.

## Scope and common identities

This audit uses the 5 December 2026 isolate. All eleven files in the frozen manifest match their supplied SHA-256 digests. The exported proposal also names the R305 acceptance and the R306 coordinator record. Their bytes are absent here. The R306 acceptance records the supplied predecessor digest, and the export supplies the coordinator digest. Neither missing file is needed as a mathematical premise. The existing scoped acceptance supplies two inputs below, the transfer from the scalar to the first credited tail and the genuine-square hard value and gap estimate. The two trial equivalences and the prime extension obstruction are checked directly. [R306 acceptance](round-306-acceptance.json) · [R306 transfer and square audit](gpt-review-wide-gap-transfer-square-306.md) · [R306 original study](gpt-prime-wide-negative-gap-306.md) · [Post-closeout checkpoint](../coordination/checkpoints/round-306.md)

Let \(H=(\mathbb F_q^\times)^2\), \(n=(q-1)/2\), with \(q\equiv1\bmod4\). Sites \(i\) are characters \(\psi_i\) of \(H\), with root \(0\) the trivial character. Write \(I_*=\widehat H\setminus\{0\}\) and use counting norm there and on the full site group. Throughout,
\[
 T=\lceil n^{1/3}\rceil,\quad h=\lceil2T^{9/10}\rceil,\quad
 t=(2h)^{-1},\quad s=h/T^{3/2},\quad L=s/t=2h^2/T^{3/2}.
\]
Thus \(h\asymp n^{3/10},\ s\asymp n^{-1/5},\ L\asymp n^{1/10}\) and \(t=o(s)\). Let \(j=\mathbf1/\sqrt n,\ J=jj^*,\ k=Ke_0\). For a site row \(v\) use the transform \(B_v(u)=\sum_i v_i\overline{\psi_i(u)}\), with inverse \(n^{-1}\sum_{u\in H}\psi_i(u)B_v(u)\). The symbol of \(K\) is \(\chi(1-u)\), where \(\chi\) is quadratic and \(\chi(0)=0\). It is real and inversion invariant on \(H\), vanishes at 1, and squares to one elsewhere. Consequently \(K\) is real symmetric, \(Kj=0,\ K^2=I-J\), and \(P_\pm=(I-J\pm K)/2\) are orthogonal projections. The hard negative problem requires \(y\ge0,\ y_0=1,\ P_+y=0\) and minimizes \(E(y)=\langle j,y\rangle^2+2t\|P_-y\|^2\). Its soft counterpart minimizes \(\langle x,Qx\rangle\) on the root-one nonnegative slice with \(Q=J+tP_-+t^{-1}P_+\). Write \(M=M_-(t)\), \(G=H_-(2t)-M\). [Frozen definitions](../coordination/drafts/round-305-post-dispatch-hard-soft-gap.md)

**Column normalization.** For any nonroot \(i\), the two lifts of \(\psi_i\) to the full multiplicative group are \(\alpha,\alpha\chi\), both nontrivial. Extending characters by zero at zero, the square indicator on units gives
\[
 nk_i=\tfrac12\{J(\alpha,\chi)+J(\alpha\chi,\chi)\}.
\]
Here \(J(\cdot,\cdot)\) denotes a Jacobi sum. For a common nontrivial additive character let \(g\) be its Gauss sum and \(\gamma=g(\chi)/\sqrt q=\pm1\) since \(\chi(-1)=1\). The two products of the Jacobi arguments are nontrivial, so the Gauss product formula gives
\[
 \lambda_i=nk_i/\sqrt q=\gamma\,\mathrm{Re}\big(g(\alpha)/g(\alpha\chi)\big).
\]
Both Gauss sums in the ratio have modulus \(\sqrt q\). At the root the two lifts are \(1,\chi\), and \(J(1,\chi)=-1,\ J(\chi,\chi)=-\chi(-1)=-1\). Hence \(k_0=-1/n\) and every entry of the circulant \(K\) is bounded in modulus by \(\sqrt q/n\).

**Optimizer identities.** Strict convexity and coercivity give the unique \(x\). Reflection preserves the objective and feasible set, so \(x,d=Qx\) are even. One-sided bulk derivatives and pairing with \(x\) give \(d\ge0,\ x_i d_i=0\) on \(I_*\), \(x_0=1,\ d_0=M>0\). Put \(a=\langle j,x\rangle=\langle j,d\rangle,\ U=P_-x,\ V=P_+d,\ w=x+d,\ C=Kw,\ \kappa=(1-t)/(1+t)\). Orthogonal decomposition gives
\[
 x=aj+U+tV,\qquad d=aj+tU+V,\qquad M=a^2+t(\|U\|^2+\|V\|^2),\qquad x-d=-\kappa C.
\]
With \(v^+=\max(v,0),\ v^-=\max(-v,0)\), in the bulk \(d_i=\kappa C_i^+,\ x_i=\kappa C_i^-,\ w_i=\kappa|C_i|\). The root instead gives \(C_0=(M-1)/\kappa\). The entry bound and \(\|w\|_1=2a\sqrt n\) imply \(|M-1|\le2\sqrt{q/n}\sqrt M\). Thus \(M\asymp1,\ a=O(1)\) uniformly. Translation to a maximum and division by it would lower the objective if \(\max x>1\). The row \(d/M\) satisfies the root-one KKT conditions for \(Q^{-1}\), with gradient divided by two equal to \(x/M\). The same translation argument yields \(\max d\le M\).

For every feasible hard row \(y\), quadratic expansion gives the exact identity
\[
 E(y)-M=t\|P_-y\|^2+\|y-x\|_Q^2+2\sum_{i\in I_*}d_i y_i. \tag{1}
\]
All three terms are nonnegative. In particular \(0\le G\le E(y)-M\). If \(E(y)-M=o(s)\), then \(t\|P_-y\|^2=o(s)\) and \(t\|P_-(y-x)\|^2=o(s)\), hence \(t\|U\|^2=o(s)\). Strictness gives \(t^{-1}\|P_+(y-x)\|^2=t\|V\|^2=o(s)\). Consequently \(M=a^2+o(s)\) and \(a\gg1\) under this hypothesis. Unconditionally one has
\[
 \|x_{I_*}\|^2=\|U\|^2+a^2+t^2\|V\|^2-1=\|U\|^2+O(1),\qquad t^2\|V\|^2\le tM. \tag{2}
\]

## The constant trial and the termwise Gauss estimate

For \(m=\max_{I_*} d_i\), let \(D_m=1-tM+tm=1+O(t)\), \(y_m=(x-td+tm\mathbf1)/D_m\). The root is one, the bulk is nonnegative, and \(P_+(x-td)=0\). At a positive maximum of \(d_i\), complementarity forces \(x_i=0\), so \(tm\) is the least admissible nonnegative constant shift, including the case \(m=0\). The mean and cheap projection are
\[
 a_m=((1-t)a+tm\sqrt n)/D_m,\qquad P_-y_m=(1-t^2)U/D_m .
\]
If \(\sqrt n\,m+\|U\|^2=o(L)\), then \(a_m=a+o(s)\), \(2t\|P_-y_m\|^2=o(s)\), and (1) sandwiches \(E(y_m)-M\) between zero and \(o(s)\). Conversely, if the trial costs \(M+o(s)\), (1) gives \(a\gg1,\ a^2=M-o(s),\ \|U\|^2=o(L)\). Since \(0\le a_m\le\sqrt{E(y_m)}\), one gets \(a_m\le a+o(s)\). Multiplying by \(D_m\) and using \(t=o(s)\) gives \(tm\sqrt n=o(s)\). By (2) and the bulk sign identities this proves the original signed criterion on the genuine primes:
\[
 E(y_m)-M=o(s)\ \Longleftrightarrow\
 \sqrt n\max_{I_*} C_i^+ + \sum_{i\in I_*}(C_i^-)^2=o(L). \tag{3}
\]
Its necessity applies to the cost of \(y_m\). Minimization over the entire hard feasible set gives only the sufficient direction for \(G=o(s)\).

Now take \(q=p\) prime. Write \(c=w_0=1+M,\ z=w-ce_0,\ S=H\setminus\{1\}\) and \(f(u)=\chi(1-u)B_z(u)\) on \(S\). In the additive extension norm \(A_p(w)\), \(F\) is free at \(1\) and outside \(H\), and equals \(f\) on \(S\). Its coefficients \(b_\ell=p^{-1}\sum_vF(v)e_p(-\ell v)\) satisfy \(F(v)=\sum_\ell b_\ell e_p(\ell v)\), with \(e_p(v)=\exp(2\pi i v/p)\). The norm is the infimum of \(\sum_\ell|b_\ell|\) over these extensions. The removed site mark contributes \(ck_i\) to \(C_i\). At subgroup identity the symbol is zero irrespective of \(B_w(1)=2a\sqrt n\).

For \(i\ne0\), the sum of \(\psi_i(u)e_p(\ell u)\) over \(H\) is the half-sum of the two lifted Gauss sums. For \(\ell=0\) both sums vanish. For \(\ell\ne0\) both have modulus \(\sqrt p\), by character orthogonality after putting \(u=zv\) in the squared modulus. Deleting \(u=1\) subtracts \(e_p(\ell)\), including at \(\ell=0\). Expanding the extension in \(C_i-ck_i\) therefore gives
\[
 |C_i|\le |c|\sqrt p/n+(\sqrt p+1)A_p(w)/n,\quad i\in I_*. \tag{4}
\]
Under \(A_p(w)=o(L)\), this gives \(\|C_{I_*}\|_\infty=o(L/\sqrt n)\). Also \(\kappa\sum_{I_*}C_i^-\le a\sqrt n\). Multiplying the two bounds pays the squared negative term in (3). The termwise implication holds.

**General-weight obstruction.** Let \(b=n/2\) be the order-two site, \(0<\rho\le1/4\), and take \(v=\gamma_0 e_0+j+\rho Ke_b\), \(\gamma_0=2-n^{-1/2}-\rho K_{0b}\). This even nonnegative row has mark 2, mass \(\sqrt n+\gamma_0\) and bounded counting norm. Its bulk differs from \(1/\sqrt n\) by at most \(\rho\sqrt p/n\). Direct application of \(K^2=I-J\) gives \((Kv)_b=\gamma_0 k_b+\rho(1-1/n)\). For \(\rho=L/\sqrt n\) the relative bulk deviation tends to zero, yet \(\sqrt n(Kv)_b=(1+o(1))L\) with positive sign, while the negative squared sum is bounded by \(\|v\|^2\). With \(\rho=1/4\), (4) for \(v\) forces \(A_p(v)\gg\sqrt p\). In each case \(v_b=O(n^{-1/2})\) violates \(v_b=\kappa|(Kv)_b|\) eventually. The construction establishes the general-weight obstruction. The actual optimizer requires a separate argument.

## The additive extension of the actual prime optimizer

**Removing the unrestricted constant.** Evenness of \(w\) gives \(B_z(u^{-1})=B_z(u)\). On \(H\), \(\chi(1-u^{-1})=\chi(-1)\chi(u)^{-1}\chi(1-u)=\chi(1-u)\). Hence \(f(u^{-1})=f(u)\) on the inversion-stable set \(S\). For an arbitrary complex extension \(F\), subtract its additive zero coefficient \(b_0\) at both arguments before expanding:
\[
\begin{aligned}
 \frac1n\sum_{u\in S}|f(u)-b_0|^2
 &=\frac1n\sum_{u\in S}(F(u)-b_0)\overline{(F(u^{-1})-b_0)}\\
 &=\frac1n\sum_{\ell,m\ne0} b_\ell\overline{b_m}
                 \sum_{u\in S}e_p(\ell u-mu^{-1}).
\end{aligned} \tag{5}
\]
The last inner sum equals half the sum of the principal and quadratic twisted Kloosterman sums over the units, minus \(e_p(\ell-m)\). Knightly–Li, Proposition 9.4, bounds either complete sum by \(2\sqrt p\,\gcd(\ell,-m,p)^{1/2}\). Both parameters are units modulo the odd prime \(p\), even when \(\ell=m\). The principal and quadratic characters are both allowed. Thus the inner sum has absolute value at most \(2\sqrt p+1\). Without subtraction the \((0,0)\) sum would be \(n-1\). This is a separate subtraction from removing \(ce_0\) in the site row. The calculation applies to every extension, without imposing evenness away from \(S\). [Knightly–Li, Proposition 9.4, p. 121](https://arxiv.org/pdf/1202.0189#page=121)

Let \(\Delta^2=\min_{\mu\in\mathbb C} n^{-1}\sum_{u\in S}|f(u)-\mu|^2\). The use of \(n\) here is deliberate. The minimizing constant is the ordinary average over the \(n-1\) points. In particular (5) implies
\[
 \Delta^2\le \frac{2\sqrt p+1}{n}\Big(\sum_{\ell\ne0}|b_\ell|\Big)^2. \tag{6}
\]
Positive mean square of the uncentered \(f\) would be insufficient. We next bound the centered quantity for the actual row, independently of \(F\).

**What small variance would force.** Extend \(f\) by zero at \(u=1\) for multiplicative Parseval only. Its inverse transform is \(Kz\), and that of \(\mathbf1_S\) is \(e'=e_0-\mathbf1/n=(I-J)e_0\). Thus
\[
 \Delta=\min_\mu\|Kz-\mu e'\|,\qquad
 \mu_*=\frac{(Kz)_0}{1-1/n}
       =\frac{(M-1)/\kappa-c k_0}{1-1/n}=O(1). \tag{7}
\]
Here \(Kz\) has zero site mean, \(\|e'\|^2=1-1/n\), and \(\mu_*\) is real. Set \(R=Kz-\mu_* e'\), so \(\|R\|=\Delta\). Applying \(K\) gives \(z=Jz+\mu_* k+KR\). With \(\mathcal P=\mathrm{span}\{\mathbf1_{I_*},k_{I_*}\}\) in bulk counting norm, \(z_{I_*}=w_{I_*}\) implies
\[
 \mathrm{dist}(w_{I_*},\mathcal P)\le\Delta.
\]
On the other hand \(Kw=ck+\mu_*e'+R\). Since \(e'_i=-1/n\) in the bulk and \(c>0\), the actual KKT equation gives
\[
 \|w_{I_*}-\kappa c\,|k|_{I_*}\|
 \le\kappa(\Delta+|\mu_*|\sqrt{n-1}/n).
\]
This step uses both the uniform root bound in (7) and bulk complementarity. The unsuppressed term \(Jz\) is absorbed by the constant in \(\mathcal P\). The two estimates imply
\[
 \kappa c\,\mathrm{dist}(|k|_{I_*},\mathcal P)
 \le (1+\kappa)\Delta+O(n^{-1/2}). \tag{8}
\]

**Column law and distance.** We use Katz §9.4 and Theorems 9.5–9.6 through the frozen R199 primary-source transcription. For distinct fixed twists \(1,\chi\), a nontrivial additive character, and variable multiplicative character \(\alpha\) outside \(1,\chi\), the two normalized Gauss sums have limiting Haar law on the two-torus. The quotient map sends this to circle Haar. The quantitative transcription also gives a rate. Each nonzero fixed quotient moment of order \(m\) has absolute average at most \(|m|/\sqrt p+4/(p-1)\). The two exceptional characters are exactly the lifts of the root. The \(p-3\) remaining characters map two-to-one onto the \(n-1\) bulk sites. The involution \(\alpha\mapsto\alpha\chi\) conjugates the quotient and leaves its real part unchanged, including at the order-two site. The factor \(\gamma=\pm1\) in the column formula preserves the limit law even if it varies with the field. Thus the empirical law of \(\lambda_i=nk_i/\sqrt p\) on the bulk tends to that of \(Z=\cos\theta\) for uniform circle angle. This establishes the exact column input at all sufficiently large eligible primes in the sense of convergence along the full family. [R199 transcription and two-lift calculation](native-claude-audit-199.md#katz-9496-at-the-primary-source) · [R305 column normalization](gpt-review-square-prefix-energy-305.md#jacobi-column-and-the-moving-cap)

Let \(\mathbb E_*\) denote the average over the \(n-1\) sites. Rescaling the two regression coefficients gives
\[
 \mathrm{dist}(|k|_{I_*},\mathcal P)^2
 =\frac{p(n-1)}{n^2}\inf_{b,d'}\mathbb E_*(|\lambda|-b-d'\lambda)^2
 \ \longrightarrow\ 2(1/2-4/\pi^2)>0.
\]
Indeed \(\mathbb EZ=0,\ \mathbb EZ^2=1/2,\ \mathbb E|Z|=2/\pi,\ \mathbb E[Z|Z|]=0\). All necessary moments converge by bounded continuity. The limiting Gram matrix of \(1,Z\) is \(\operatorname{diag}(1,1/2)\), so taking the least-squares residual commutes with this limit. The prefactor tends to 2. Since \(c=1+M\ge1\) and \(\kappa\to1\), (8) gives \(\Delta\gg1\). Combining with (6) and infimizing gives the actual obstruction
\[
                        A_p(x+Qx)\gg p^{1/4}. \tag{9}
\]
It holds on every sufficiently large genuine prime \(p\equiv1\bmod4\) at the prescribed width. As \(L\asymp p^{1/10}\), the extension budget fails even for the optimizer. Inequality (4) is one-sided, so (9) supplies no lower bound for the signed budget (3) or for \(G\).

## The translated trial and its two budgets

Use \(k_n=\lceil\sqrt n\rceil\) for the rank, reserving \(k\) for the Jacobi column. We take \(n\) large enough that \(k_n\le n-1\). Let \(S_{k_n}(d)\) be the sum of the \(k_n\) largest entries of \(d\) on \(I_*\). Let \(\tau\) be the \(k_n\)-th largest such entry, \(r_0=0\), and \(r_i=(d_i-\tau)_+\) on \(I_*\). If \(j_0\) entries exceed \(\tau\), the other \(k_n-j_0\) selected entries equal \(\tau\). Thus, even with ties or \(\tau=0\),
\[
 S_{k_n}=k_n\tau+\|r\|_1,\qquad 0\le S_{k_n}\le a\sqrt n-M .
\]
This definition preserves reflection symmetry regardless of how a tie is ordered.

Take the root-one witness
\[
 \omega=(1+\sqrt q)/(2n),\qquad
 \psi=\frac{\omega\mathbf1+P_-e_0}{\omega+1/2}.
\]
Indeed \((P_-)_{00}=1/2\) and \((P_-e_0)_i=(-1/n-k_i)/2\) for \(i\ne0\). Hence \(\psi\ge0,\ \psi_0=1,\ \max_{I_*}\psi_i=O(n^{-1/2})\). Its mean coordinate \(a_\psi=\sqrt n\,\omega/(\omega+1/2)\asymp1\) and \(\|\psi\|=O(1)\). It belongs to \(\operatorname{ran}(J+P_-)\), as do all its site translates, since the projections are circulant. [R17 translated witnesses](iterate-majorants.md#repair-with-translated-witnesses)

Use the unnormalized convolution \((r*\psi)_i=\sum_v r_v\psi_{i-v}\). Define
\[
 u=x-td+t(\tau\mathbf1+r*\psi),\quad
 D=u_0=1-tM+t\tau+t(r*\psi)_0,\quad y=u/D .
\]
The root spike of each translated \(\psi\) gives \((r*\psi)_i\ge r_i\). Thus \(u_i\ge x_i\ge0\) in the bulk, including sites with \(d_i=\tau\). Moreover \(P_+u=0\). At the root, \(r_0=0\) ensures that only bulk entries of \(\psi\) contribute to \((r*\psi)_0\), which is \(O(n^{-1/2}\|r\|_1)=O(1)\). Since \(\tau\le M\), \(D=1+O(t)>0\) eventually without any small-budget hypothesis. Dividing by this actual \(D\) enforces \(y_0=1\).

Write \(B=\sqrt n\,\tau+a_\psi\|r\|_1\). Positivity and \(k_n/\sqrt n\to1\) give \(B\asymp S_{k_n}\). The mean of the convolution in \(j\) units is exactly \(a_\psi\|r\|_1\). Therefore
\[
 \langle j,y\rangle=\frac{(1-t)a+tB}{D},\qquad
 P_-y=\frac{(1-t^2)U+tP_-(r*\psi)}{D},\qquad
 \|P_-(r*\psi)\|\le\|r\|_1\|\psi\|\ll S_{k_n}.
\]
The last inequality is the triangle inequality for the sum of translates. If \(S_{k_n}+\|U\|^2=o(L)\), then \(tB=o(s)\), so the trial mean is \(a+o(s)\). Also \(\|P_-y\|\ll\|U\|+tS_{k_n}=o(\sqrt L)\) since \(L\to\infty\) and \(tS_{k_n}=o(s)\). Thus \(E(y)\le a^2+o(s)\le M+o(s)\).

Conversely \(E(y)-M=o(s)\) implies by (1) that \(\|U\|^2=o(L)\), \(a^2=M-o(s)\), and \(a\gg1\). Positivity of the mean and \(E(y)\ge\langle j,y\rangle^2\) give \(\langle j,y\rangle\le a+o(s)\), by difference of squares. Hence \(0\le tB\le D(a+o(s))-(1-t)a=o(s)\). This uses \(D=1+O(t)\), \(a=O(1)\), and \(t=o(s)\). It proves necessity without presupposing small repair mass or estimating a possible cancellation in \(P_-y\). We obtain exactly
\[
 E(y)-M=o(s)\quad\Longleftrightarrow\quad
 S_{k_n}(d_-)=o(L)\ \ \text{and}\ \ \|P_-x_-\|^2=o(L). \tag{10}
\]
Here subscripts on \(x_\pm,d_\pm\) denote the sign of the **optimization problem**. Since \(S_{k_n}\le k_n\max_{I_*}d_i\), (10) weakens the peak requirement of (3). The necessity in (10) concerns this threshold, witness, and normalized competitor.

**Reciprocal KKT form.** At the same \(t\), \(Q_+=Q_-^{-1}\), so the uniqueness argument above identifies \(x_+=d_-/M_-\), \(M_+=1/M_-\), and \(d_+=x_-/M_-\). In particular \((d_+)_0=1/M_-\). Applying (2) gives
\[
 M_-^2\|(d_+)_{I_*}\|^2
 =\|P_-x_-\|^2+a^2+t^2\|P_+d_-\|^2-1. \tag{11}
\]
Because \(M_-\asymp1\) and \(L\to\infty\), the second budget in (10) is equivalent to \(\|(d_+)_{I_*}\|^2=o(L)\). Equation (11) retains the bounded mean, the removed root square, and the expensive projection of the original dual with its factor \(t^2\). The top sum uses \(d_-\), whereas this squared bulk norm uses \(d_+\). They are two arithmetic inputs to the same translated trial for \(G_-\).

## The genuine-square comb and the critical sixth moment

Let \(q=r^2\) for any odd prime power \(r\). In this section \(r\) denotes the subfield order. The cyclic group \(\mathbb F_r^\times\) lies in \(H\), since \(r+1\) is even. Let \(C_{\rm sub}\) be its annihilator in \(\widehat H\), of size \(m_c=n/(r-1)=(r+1)/2\), and \(\beta=\sqrt n/m_c=(r-1)/\sqrt n\). The indicator takes value one at the root and has mean coordinate \(1/\beta\). Its transform is \(m_c\mathbf1_{\mathbb F_r^\times}\). At \(u=1\) the symbol is zero. At each other subfield unit \(1-u\) is also a subfield unit and has quadratic character \(+1\) in \(\mathbb F_q\). Consequently
\[
 K\mathbf1_{C_{\rm sub}}=(I-J)\mathbf1_{C_{\rm sub}}.
\]
For \(X_C=\sum_{C_{\rm sub}\setminus\{0\}}x_i\), \(D_C=\sum_{C_{\rm sub}\setminus\{0\}}d_i\), put \(A=1+X_C\), \(B_c=M+D_C\). Pairing \(x-d=-\kappa K(x+d)\) with the comb yields
\[
 A-B_c=-\kappa(A+B_c-2a/\beta).
\]
The subtracted mean uses both rows and the comb mean \(1/\beta\). Since \((1-\kappa)/(1+\kappa)=t\), this says \(A-tB_c=(1-t)a/\beta\), or precisely
\[
             tD_C-X_C=1-tM-(1-t)a/\beta. \tag{12}
\]
The positive symbol of the comb and the negative sign of the optimizer equation both matter here.

Use the accepted square result at this same rounded \(h\): \(H_-(2t)=\beta^2+t\beta^4\) and \(G_-(h)\ge c_0 h^{-2/3}\) for all sufficiently large \(r\) with absolute \(c_0>0\). As \(1\le\beta<\sqrt2\) and \(t=o(h^{-2/3})\), we have \(a\le\sqrt M\le\beta-c_1h^{-2/3}\) for an absolute \(c_1>0\). The right side of (12) is \(1-a/\beta+t(a/\beta-M)\ge c_2h^{-2/3}\) eventually. Since \(X_C\ge0\), \(D_C\gg h^{1/3}\). The comb has \(m_c-1=(r-1)/2<\sqrt n\) bulk sites, so they all fit in a set of size \(k_n\). Nonnegativity gives
\[
 S_{k_n}(d_-)\ge D_C\gg h^{1/3}\asymp L .
\]
Indeed \(h^{1/3}/L=T^{3/2}/(2h^{5/3})\to2^{-8/3}\). This rules out the top-sum little-\(o\) budget alone, uniformly on the square family. The proof imports the accepted same-width gap to obtain a deficit in \(a\). It uses no estimate on the reciprocal budget. [R306 hard minimizer and square gap](gpt-review-wide-gap-transfer-square-306.md#the-hard-negative-minimizer-on-genuine-squares)

Hölder on the \(m_c-1\) bulk comb entries gives, on squares,
\[
 n^2\sum_{i\in I_*}d_{-,i}^6
 \ \ge\ n^2D_C^6/(m_c-1)^5
 \ \gg\ n^2 h^2/n^{5/2}\ \asymp\ n^{1/10}. \tag{13}
\]
For the proposed prime input, Hölder on the selected \(k_n\) bulk entries gives
\[
 n^2\sum_{I_*} d_{-,i}^6=O(n^\delta)
 \quad\Longrightarrow\quad S_{k_n}(d_-)
 \le k_n^{5/6}\Big(\sum_{I_*}d_{-,i}^6\Big)^{1/6}
 =O(n^{1/12+\delta/6}).
\]
The critical exponent is \(\delta=1/10\), where this upper bound is \(O(L)\). Any fixed \(\delta<1/10\), or the endpoint hypothesis \(n^2\sum_{I_*}d_{-,i}^6=o(n^{1/10})\), pays the top sum. Equation (13) excludes both improvements on squares. An \(O(n^{1/10})\) hypothesis at equality is compatible with (13). The mark \(d_{-,0}=M_-\asymp1\) must be excluded from this moment. This sufficient moment condition pays just the first budget of (10).

## Evidence scope

The frozen replay records eight outward enclosures for \(S_{k_n}(d_\sigma)/L\) across two widths, both signs at two prime/square pairs. At \(h=13\) its \(31^2\) negative lower endpoint exceeds \(0.58858\), while the other three upper endpoints are below \(0.25560\). At \(h=27\) its \(103^2\) negative lower endpoint exceeds \(0.94614\), while the other three upper endpoints are below \(0.26764\). These comparisons use the archived endpoints. The replay receipt records a byte-for-byte match in R306. The third-width readings, sixth moments, and trial cost diagnostics in the checkpoint carry only the stated floating-point evidence. This audit ran neither original call nor a numerical replay. The proofs above use none of these observations. [Outward intervals](../coordination/drafts/round-306-top-mass-replay/interval.jsonl) · [Replay receipt](../coordination/drafts/round-306-top-mass-replay/replay.json) · [R306 dispatch and evidence scope](../coordination/round-306-inflight.json)

## Verdict

| Component | Scoped finding |
|---|---|
| Original constant competitor | Supported. Equation (3) is necessary and sufficient for its own cost to equal \(M+o(s)\). It gives a sufficient prime scalar criterion. |
| Termwise Gauss estimate and general weights | Supported. Equation (4) would pay (3) given \(A_p=o(L)\). The order-two example defeats a uniform bound for general nonnegative even weights and violates the bulk optimizer equation. |
| Actual prime extension | The proposed \(o(L)\) input is refuted. Subtracting the additive zero mode in (5), bounding the centered distance in (8), and using the two-lift column law give (9) on all sufficiently large eligible primes. Retire this sufficient input. |
| Translated competitor | Supported. Its exact small-cost test is the pair in (10), with the top sum restricted to nonroot sites, ties counted by rank, and the actual root restored by division by \(D\). |
| Reciprocal-sector budget | Supported. Equation (11) replaces \(\|P_-x_-\|^2=o(L)\) by the off-root squared norm of \(d_+\) at the same \(t\). This is the second condition of (10). |
| Square comb and sixth moment | Supported with the accepted square hard value and gap as premises. Equation (12) forces \(S_{k_n}(d_-)\gg L\) by itself and (13) gives an \(\Omega(n^{1/10})\) normalized off-root sixth moment for every sufficiently large square of an odd prime power. On primes the proposed sixth-moment hypothesis pays only the top sum. |

**Remaining prime obligation.** For every \(\varepsilon>0\), the scalar target requires \(G_-(h)\le\varepsilon h/T^{3/2}\) for every sufficiently large genuine prime \(p\equiv1\bmod4\), at \(h=\lceil2T^{9/10}\rceil\). Via the translated competitor, the two unpaid estimates are \(S_{\lceil\sqrt n\rceil}(d_-)=o(L)\) and \(\|(d_+)_{I_*}\|^2=o(L)\) along this full family. The extension obstruction settles the fate of a stronger input. The accepted R306 transfer would carry a proof of the scalar to the inclusive prefix \(M_{4T}=o(\sqrt T)\) and then to the original first credited tail for each fixed positive threshold. Both the prime scalar and that tail remain open.
