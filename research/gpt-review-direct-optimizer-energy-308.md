## Independent outline before reading the candidate

I would compare both trajectories to the same damped fixed point in the real counting norm. Orthogonality and nonexpansiveness of projection onto the coordinate floor should let one telescope a one-step residual from time zero. Damping contributes its coefficient times the size of the fixed point, and the root mark has to be priced separately from the bulk. The initial displacement is paid once. I would take the maximum through time (b) itself before squaring the estimate, and check the direction of the ordinary operator against the two complementary KKT equations. This suggests (bt=O(1)) as a sufficient restriction on the transfer, without an upper bound of order (T^2).

On squares I would pair the contact equations with the special square vector and its transform. The root entries must be normalized separately before using the sign of an off-root pairing. A near equality against a bounded oscillatory row can force positive weight close to its extreme value only after one knows the total available mass. I would derive that mass from the constant mode and keep the centered component of the contact error in the same normalization. If a cap contains a definite amount of mass, counting Cauchy–Schwarz turns its cardinality into a lower bound on the squared norm.

For a cap shrinking with (h), I would majorize its indicator by a normalized nonnegative Fejér kernel of degree comparable to the reciprocal angular width. One needs a bound with explicit degree dependence for every nontrivial mode through that degree. I would count the lifts and remove exceptional characters explicitly, then choose a degree balancing the main cap count and the accumulated error. My blind judgment is that neither the old hard-gap computation nor a lower bound for a square dynamical orbit is logically necessary. The first claim compares trajectories directly, and the second is a static claim about the optimizer. Whether the proposed powers follow depends on the quantitative contact and cap estimates.

## Inputs and normalization

I checked all nine files in the frozen manifest against their supplied SHA-256 values, including the [incoming candidate](../coordination/checkpoints/round-307-direct-optimizer-energy-reassessment.md). The export also identifies a coordinator record at `coordination/round-307.json`. Its bytes are absent from this isolate. The checkpoint contains the mathematical candidate in full. Its two reported binary64 pairings are unreviewed observations. No finite replay enters this review.

Let \(H=(\mathbb F_q^\times)^2\), for an odd prime power \(q\equiv1\bmod4\). Work on \(\widehat H\) in the real counting inner product, with root \(0\) the trivial character and \(I_*=\widehat H\setminus\{0\}\). Put \(n=(q-1)/2,\ T=\lceil n^{1/3}\rceil,\ b=4T,\ j=\mathbf1/\sqrt n,\ J=jj^*\). The ordinary multiplier \(K\) has symbol \(\chi(1-u)\) on \(H\), with the quadratic character extended by zero. The symbol is real, invariant under inversion, zero at \(1\), and otherwise takes values \(\pm1\). Thus \(K\) is real symmetric, \(Kj=0,\ K^2=I-J\), and \(P_\pm=(I-J\pm K)/2\) are its signed sector projections. The actual zero-floor activation is \(\Phi(z)_0=\sqrt{4+z_0^2},\ \Phi(z)_i=|z_i|\) for \(i\in I_*\). The nonexpansiveness needed below follows coordinatewise from the reverse triangle inequality for the norm of \((z_i,2\mathbf1_{i=0})\).

## Both soft optimizers and the inclusive prefix

At the same \(t=1/(2h)\) use
\[
 Q_-=J+tP_-+t^{-1}P_+,\qquad Q_+=J+t^{-1}P_-+tP_+=Q_-^{-1}.
\]
In both cases minimize \(\langle x,Q_\pm x\rangle\) on \(x\ge0,\ x_0=1\). Positive definiteness gives coercivity and strict convexity, hence unique minimizers \(x_\pm\) (even by inversion symmetry). Write \(x=x_-,\ d=d_-=Q_-x,\ M=\langle x,d\rangle\). On \(I_*\), one-sided coordinate variations give \(d_i\ge0\) at a zero and \(d_i=0\) at a positive \(x_i\). Thus \(d_0=M>0\). The row \(d/M\) is feasible for the other sign, its half-gradient is \(x/M\), and the same complementary inequalities suffice by convexity. In particular
\[
 x_+=d/M,\qquad d_+=Q_+x_+=x/M,\qquad M_+(t)=1/M .
\]
The cheaper sector of the ordinary quadratic is the negative sector throughout.

Normalize \(X=x/\sqrt M,\ D=d/\sqrt M,\ V=X-D\). Then \(D=Q_-X,\ X_0=M^{-1/2},\ D_0=M^{1/2}\), so \(X_0D_0=1\). In the bulk \(X_iD_i=0\). Let \(g=\langle j,X\rangle=\langle j,D\rangle\). The exact energy
\[
 1=\langle X,D\rangle=g^2+t\|P_-X\|^2+t\|P_+D\|^2
\]
gives \(0<g\le1\). The root product and the bulk products imply \(\Phi(V)=X+D\). On the two centered sectors, \(P_-D=tP_-X,\ P_+X=tP_+D\). Subtracting gives \(V=-\alpha K\Phi(V)\), where \(\alpha=(1-t)/(1+t)\). The common mean cancels. Evenness of the activation gives \(w=-V=\alpha K\Phi(w)\) on the ordinary \(+K\) orbit. Both damped fixed points are unique for \(0<t<1\).

To price the mark, the Jacobi column computation below gives \(\max_i |K_{0i}|\le\sqrt q/n\) on every eligible field. Therefore
\[
 |V_0|\le (\sqrt q/n)\|X+D\|_1=2g\sqrt{q/n}\le4,
 \qquad m_*=(\sqrt5-2)^2\le M\le(\sqrt5+2)^2=1/m_* .
\]
Here \(V_0=1/\sqrt M-\sqrt M\). Complementarity and reciprocity now give the exact accounting
\[
 \|V\|^2=\frac{(1-M)^2}{M}
       +\frac{\|(d_-)_{I_*}\|^2}{M}+M\|(d_+)_{I_*}\|^2 . \tag{1}
\]
The first term is at most 16. A simultaneous zero of a bulk coordinate and its dual contributes zero to both sums.

Let \(F(z)=(z+K\Phi(z))/2,\ z_s=F^s(0)\). This is the ordinary zero-start orbit with the unit soft mark and zero bulk floor. The nonexpansive map \(F\) satisfies \(F(w)=w/(1-t)\). From time zero, induction gives
\[
 \|z_s-w\|\le \|w\|+s\|F(w)-w\|
            =(1+s/(2h-1))\|w\|.
\]
For \(M_b=\max_{0\le s\le b}\|z_s\|^2\), it yields
\[
 M_b\le(2+b/(2h-1))^2\|V\|^2
 \le 9\big[16+m_*^{-1}(\|(d_-)_{I_*}\|^2+\|(d_+)_{I_*}\|^2)\big]
 \quad(h\ge b).                                                   \tag{2}
\]
The residual formula needs only \(0<t<1\). The first inequality holds even if \(h<b\). The uniformly bounded prefactor needs \(b/(2h-1)=O(1)\), which holds throughout the assigned range with no use of its upper endpoint. In particular (2) includes an energy maximum attained at \(s=b\). R306 compressed its comparison through a strict-to-soft gap for \(2\le h\le b\). Here (1) applies directly to the fixed point before that compression. [R306 fixed point](gpt-review-wide-gap-transfer-square-306.md#the-soft-optimum-its-sign-and-the-full-prefix) · [R307 optimizer identities](gpt-review-wide-gap-optimizer-repairs-307.md#scope-and-common-identities)

## Transfer to the original first credited tail

On the genuine primes, assume there is a choice \(b\le h=h(p)\le4T^2\) with the sum in (2) equal to \(o(\sqrt T)\) as \(p\to\infty,\ p\equiv1\bmod4\). This gives \(M_b=o(\sqrt T)\) at the original \(b\). In D2 set \(a=\lfloor\sqrt T\rfloor,\ \ell=b-a,\ \tau=1/T\). The delayed window \(a\le s<b\) uses the zero-start orbit \(z_s^\tau\) with \(\Phi_\tau(z)_i=\sqrt{z_i^2+4\omega_i}\), \(\omega_0=1,\ \omega_i=\tau/n\) in the bulk, and \(A_{+,s}^\tau=(\Phi_\tau(z_s^\tau)+z_s^\tau)/2\). In the \(\sqrt n\)-scaled units let
\[
 L_i=(-\sqrt n\,z_b(i))_+,\qquad
 C_i=|\sqrt n\,z_a(i)|+\sum_{a<s<b}\sqrt n\,A_{+,s}^\tau(i)\ge0 .
\]
Both \(z_a,z_b\) are genuine ordinary zero-floor endpoints. R220 Section E and the R227 transfer give \(E-U=-\sqrt n(J+P_+)\overline{A_+^\tau}\), the bar being the original window mean. Off root \(E_i-U_i=(L_i-C_i)/\ell+e_i\) with \(\|e\|=O(n^{1/6}\log(2+T))=o(n^{1/4})\). The marked component is eventually harmless at each fixed positive threshold. For every fixed \(\xi>0\),
\[
 \|(L-C-\xi\ell)_+\|_{\rm bulk}^2\le n\|z_b\|^2
 \le n M_b=o(n^{7/6}).
\]
Since \(\ell^2\sqrt n\sim16 n^{7/6}\), division by \(\ell\) and the 1-Lipschitz hinge give \(\sum_i(E_i-U_i-\xi)_+^2=o(\sqrt n)\). At the same \(\xi\), D2 makes the latter estimate equivalent to the credited bulk numerator being \(o(n^{7/6})\). Keeping the credit in the target is essential to this equivalence. The optimizer bound only suffices. [R227 transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail) · [R220 D2](gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

## The square witnesses and their two contacts

Now let \(q=r^2\), with \(r\) any odd prime power. Write \(k=Ke_0\). To verify the column normalization, lift a site \(i\) on \(H\) to the two full multiplicative characters \(\nu,\nu\chi\). With zero extension at zero, the indicator of the squares on the units gives
\[
 nk_i=\tfrac12\{\mathcal J(\nu,\chi)+\mathcal J(\nu\chi,\chi)\},
\]
where \(\mathcal J\) denotes the Jacobi sum. At \(i=0\) the two terms are \(-1,-\chi(-1)=-1\). Otherwise \(\nu,\nu\chi\) are nontrivial, as are the products needed in the Gauss product formula. For a common nontrivial additive character, put \(w_\nu=G(\nu)/G(\nu\chi)\) and \(\gamma=G(\chi)/\sqrt q=\pm1\). The good Gauss sums have modulus \(\sqrt q\). The two terms divided by \(\sqrt q\) are \(\gamma w_\nu,\gamma w_\nu^{-1}\), giving
\[
 \lambda_i=nk_i/r=\operatorname{Re}(\gamma w_\nu),\qquad i\ne0 .
\]
The calculation up to the substitution \(\sqrt q=r\) applies on every eligible field. Translation invariance gives the row bound used in (1).

Put \(\beta=(r-1)/\sqrt n\in[1,\sqrt2)\). The subgroup \(\mathbb F_r^\times\subset H\) has positive symbol at every nonidentity element since \(1-u\in\mathbb F_r^\times\) there. Its annihilator \(C\) has size \(n/(r-1)=(r+1)/2\). The comb \(A=\beta\mathbf1_C\) has Fourier support on the subfield subgroup, so \(A=j+P_+A\), with \(\langle j,A\rangle=1,\ A_0=\beta,\ \|P_+A\|^2=r-2\). Put \(B=j+\beta P_-e_0\). Since \(k_0=-1/n\), \((P_-)_{00}=1/2\). Consequently
\[
 \langle j,B\rangle=1,\quad B_0=\frac1{\sqrt n}+\frac\beta2
     =\frac1\beta,\qquad
 B_i=\frac1{\sqrt n}-\frac\beta2(1/n+k_i)
     =\frac r{r+1}\frac{1-\lambda_i}{\sqrt n}\quad(i\in I_*).
\]
In particular both witnesses are nonnegative, even at a site with \(\lambda_i=1\). Their constant coefficients equal one and their centered components are orthogonal. These are the static witnesses of [R305](gpt-review-square-prefix-energy-305.md#the-two-rows).

Define \(u=\beta X_0,\ v=D_0/\beta\). Both are bounded above and below independently of \(r,h\) and \(uv=1\) exactly. The first contact is
\[
 u\le\langle A,X\rangle=g+t\langle P_+A,D\rangle .
\]
For \(Y=1+\|D_{I_*}\|^2\), Cauchy gives the candidate's error \(O(t\sqrt{rY})\). In fact the same upper bound holds with
\[
 Z=1+\|D_{C\setminus\{0\}}\|^2\le Y
\]
in place of \(Y\). Indeed \(\langle P_+A,D\rangle=\beta D_0+\beta\sum_{i\in C\setminus\{0\}}D_i-g\), and Cauchy on these \((r-1)/2\) sites suffices. This keeps the contribution of the comb visible in the final bound.

For the second contact define \(W=\sum_{i\in I_*}B_iD_i\ge0\). Keeping the constant and the centered terms gives the exact equations
\[
 v+W=\langle B,D\rangle=(1-t)g+t\langle B,X\rangle
      =g+\beta t(P_-X)_0,\qquad
 (1-t^2)(P_-X)_0=X_0-tD_0-(1-t)g/\sqrt n .                \tag{3}
\]
The last identity follows by canceling \(P_+\) in \(X-tD\). It bounds the centered contribution by an absolute constant times \(t\) since \(t\le1/2\). Equivalently, in the middle expression \(\langle B,X\rangle\le X_0/\beta+2\sum_{I_*}X_i/\sqrt n\le X_0/\beta+2g\). This explains why a large counting norm of \(X\) cannot spoil the second contact.

Choose an absolute \(K_0\ge1\) large enough that \(s=K_0t\sqrt{rZ}\) dominates both upper errors. Then \(u\le g+s,\ v+W\le g+s\). In particular \(1=uv\le(g+s)^2\), so \(g\ge1-s\). Also \(v\ge1/(1+s)\), since \(g\le1\). It follows that \(W\le1+s-1/(1+s)\le2s\). These deductions use both normalized roots, including the root of \(B\) in the subtraction defining \(W\).

## The moving cap and the quantitative degree estimate

Fix \(\varepsilon=32s\). If \(\varepsilon>1/4\), then \(Z\gg h^2/r\), enough by \(Y\ge1\) for \(Y^4Z\gg h^2/r\). Otherwise \(g\ge1-s\), and bulk mass is exactly \(g\sqrt n-D_0\) by positivity. Set \(\mathcal D=\{i\in I_*:\lambda_i\ge1-\varepsilon\}\). On its bulk complement \(B_i\ge(3/4)\varepsilon/\sqrt n\). Hence
\[
 \frac1{\sqrt n}\sum_{i\in I_*\setminus\mathcal D}D_i
 \le\frac{4 W}{3\varepsilon}\le\frac1{12}.
\]
Since \(D_0=O(1)\), for all sufficiently large \(r\) this leaves \(\sum_{\mathcal D}D_i\ge\sqrt n/2\). Every term used to infer concentration is nonnegative. In particular the cap must contain a site in this branch.

For the cap count I use the frozen [R199 transcription of Katz §9.4 and Theorem 9.6](native-claude-audit-199.md#katz-9496-at-the-primary-source). R199 records a reading of the author's scan, printed pp. 159–161 for these statements. My source here is that transcription. The distinct twists are \(1,\chi\). The trivial twist is allowed. Their inverses \(1,\chi\) are the two excluded variable characters and both lie above the root. For \(m>0\) the torus monomial for \(w_\nu^m\) has positive and negative total degrees each \(m\). Negative degrees follow by conjugation. With two twists, the transcribed theorem gives
\[
 \left|\frac1{q-3}\sum_{\nu\ne1,\chi} w_\nu^m\right|
 \le |m|/r+4/(q-1)\qquad(0\ne m\in\mathbb Z).                \tag{4}
\]
Each bulk site has exactly two good lifts, with inverse phases and equal real parts. Thus \(q-3=2(n-1)\). The estimate is for every integer degree on each field. This quantifier and the factor \(|m|\) are needed when \(h,\varepsilon\) and the test degree vary with \(r\). Qualitative convergence against each fixed polynomial alone would leave this step open.

For \(0<\varepsilon\le1/4\) use \(N=\lfloor\varepsilon^{-1/2}\rfloor\ge2\) and the Fejér polynomial
\[
 f_N(z)=N^{-2}\left|\sum_{j'=0}^{N-1}z^{j'}\right|^2
   =\sum_{|m|<N}\frac{N-|m|}{N^2}z^m,\qquad |z|=1 .
\]
Its constant coefficient is \(1/N\), and all coefficients sum to one. On the cap put \(z=\gamma w_\nu=e^{i\theta}\), \(|\theta|\le\pi\). From \(1-\cos\theta\ge2\theta^2/\pi^2\) one gets \(N|\theta|/2\le\pi/(2\sqrt2)\). Consequently \(|\sin(N\theta/2)/(N\sin(\theta/2))|\ge2/\pi\), with the value one at zero. The two lifts give the same test value. Average over the \(q-3\) lifts, apply (4) termwise (multiplication by \(\gamma^m\) preserves absolute values), and use nonnegativity everywhere. This proves
\[
 |\mathcal D|/n\le|\mathcal D|/(n-1)
 \ll 1/N+N/r+4/(q-1).
\]
In this branch \(\varepsilon\ge 16K_0\sqrt r/h\), so uniformly for \(h\le4T^2\) one has \(r\varepsilon\gg r^{3/2}/h\gg r^{1/6}\). Here \(T\asymp r^{2/3}\), including the ceiling. Thus \(N/r\ll\sqrt\varepsilon\) and \(q^{-1}\ll\sqrt\varepsilon\), while \(1/N\le2\sqrt\varepsilon\). This absorption is where the proposed upper width is used. The error in (4) also covers fixed characteristic and growing extension degree.

Cauchy on the forced mass gives \(n/4\le|\mathcal D|\|D_{I_*}\|^2\). Hence \(Y\gg\varepsilon^{-1/2}\), so \(Y^4Z\gg h^2/r\). This agrees with the large-\(\varepsilon\) branch. The absolute root and witness bounds fix \(K_0\), then the multiplier 32 fixes the mass loss. The Fejér lower bound and Katz constants are numerical, and one absolute cutoff on \(r\) suffices for all the widths. There is no dependence on the characteristic or on a fitted cap fraction.

**Refinement inside the assigned square family.** Since \(d_-=\sqrt M D\) and \(M\asymp1\), the localized contact proves
\[
 (1+\|(d_-)_{I_*}\|^2)^4
 (1+\|(d_-)_{C\setminus\{0\}}\|^2)\ \ge\ c\,h^2/r .
                                                               \tag{5}
\]
The fifth factor sees only the nonroot subfield comb. Enlarging it to the entire bulk gives the candidate's single-side estimate
\[
 1+\|(d_-)_{I_*}\|^2\ \ge\ c'\,(h^2/r)^{1/5}.
\]
Both are bounds on the actual damped negative dual at width \(h\). In particular at \(h=b=4T\) the right-hand power is comparable to \(T^{1/10}\asymp n^{1/30}\), since \(r\asymp T^{3/2}\). At \(h=4T^2\) it is comparable to \(T^{1/2}\asymp n^{1/6}\). The additive one can be absorbed at either endpoint for all sufficiently large \(r\). These are lower exponents for the **squared** bulk norm. Matching upper exponents remain open here.

## Verdict

**Both proposed components are supported.** Equation (2) is a direct uniform sufficient comparison for the original inclusive \(b=4T\) prefix. Equation (5) strengthens the static square obstruction by localizing one factor to the comb, for every sufficiently large odd prime power \(r\) and every integer \(4T\le h\le4T^2\). The proof uses the R306 fixed-point algebra, the same-\(t\) reciprocal KKT equations, the R305 witnesses and the R199 quantitative transcription. It requires neither a hard-trial gap estimate nor a square orbit lower bound.

For `cand:delayed-window-negative-tail`, the first unpaid input on this route is a choice of one allowed width per prime for which \(\|(d_-)_{I_*}\|^2+\|(d_+)_{I_*}\|^2=o(\sqrt T)\) along **all** genuine \(p\equiv1\bmod4\). At \(h=b\), a prime bound \(O(n^\delta)\) with fixed \(\delta<1/30\), or \(o(n^{1/30})\), on the negative side would distinguish the squares. The positive side still needs its \(o(\sqrt T)\) estimate. At \(h=4T^2\) the negative square load alone obstructs that full little-oh budget. The comparison supplies no critical lower bound for the square cold orbit and no necessity for the credited tail. The original R306 gap result at its prescribed width and R307's two budgets for its translated trial retain their accepted scopes. The post-dispatch cross-set formulation and the reported finite pairings supply no all-prime norm estimate. [R306 acceptance](round-306-acceptance.json) · [R307 acceptance](round-307-acceptance.json)
