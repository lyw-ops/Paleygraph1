# R222 rooted-prefix lane: audit and a contact-energy form of the criterion

**Lane.** `cand:static-signed-defect`, R222 rooted-prefix mission ([assignment](../coordination/missions/round-222/rooted-prefix.md), [brief](../coordination/missions/round-222/rooted-prefix.brief.md)). Author: Claude (Opus 5.5) native session in the shared checkout. This is an agent research report. It has not been independently reviewed, accepted by a person, or formally certified.

**Outcome: inconclusive. S⁻ is neither proved nor refuted.**

1. *Audit.* The rooted inverse, reciprocal-prefix and unmarked-constant reductions pass on actual minimizing contacts, both signs, across support switches and in the vanishing-defect branch. I give a separate proof of the regularity across switches (§1.2), because the drafts use an unreviewed transport identity there.
2. *New refinement (proved here, unreviewed).* For each offset, the actual contact is the unique maximizer of an explicit fractional theta program. Its bulk energy \(E_d\) is nonincreasing in \(d\), and \(F(d)\) lies between \(\sqrt n\,d^2/(TE_d)\) and \((1-\theta)^2\sqrt n\,d^2/(TE_{\theta d})\). So S⁻ is equivalent to a pointwise estimate \(E_{p,\sigma}(d_p)=o(n^{1/6})\) at some \(d_p\to0\), for both signs. This statement involves no supports, no integral and no rooted inverse.
3. *Scoped negative answer on the shortcut.* The rooted-prefix average \(A_p(d)\) lies between \(\sqrt T/E\) at the offsets \(\theta d\) and \(2d\), up to explicit constants. In particular \(\mathcal R\le L\) on a fraction \(\varphi\) of \((0,d)\) forces \(E_{2d}\le2r_\sigma^2L/\varphi\). Controlling the rooted inverse on a positive fraction of a prefix therefore already controls the full contact energy, homogeneous term included. The route avoids the separate homogeneous-mass estimate only in form. It does not reduce what has to be proved.

No new prime-uniform estimate at the scale \(n^{1/6}\) was obtained. The exact remaining estimate is stated in §3.

## 0. Inputs and conventions

I verified these SHA-256 digests before reading the files. They match the assignment and the brief.

| File | SHA-256 |
| --- | --- |
| research/round-220-acceptance.json | fe48291c…8de9a |
| research/round-221-acceptance.json | 42a0895d…46f74be |
| research/codex-static-signed-defect-221.md | 7ca8968d…a0779a31 |
| research/gpt-independent-audit-221.md | 27893119…6c81b95 |
| coordination/roadmaps/signed-defect-contact-switch-law.md | 8974704f…809dd6d |
| coordination/roadmaps/signed-defect-rooted-prefix-average.md | bcb34dcb…4496c055 |
| coordination/roadmaps/signed-defect-unmarked-constant-returns.md | aed92282…b5ceb27 |
| coordination/roadmaps/signed-defect-contact-support-exits.md | f89d2858…e35cc6f6 |

Notation follows [R221](codex-static-signed-defect-221.md). Here \(p\equiv1\pmod4\) is prime, \(n=(p-1)/2\) and \(T=\lceil n^{1/3}\rceil\). Spectral vectors are indexed by \(\mathbb Z/n\), with root coordinate \(0\) and counting norms, and \(j=\mathbf1/\sqrt n\). The space splits orthogonally as \(\mathbb R j\oplus V_+\oplus V_-\), where \(P_\sigma\) projects onto \(V_\sigma\) and \(U_\sigma=\mathbb Rj\oplus V_\sigma=\ker P_{-\sigma}\). Physically, \(U_\sigma\) is the spectrum of functions on \(Q\) supported on \(\{1\}\cup D_\sigma\), and \(P_\sigma\) is multiplication by \(\mathbf1_{D_\sigma}\). The cone is \(\mathcal C_\sigma=\{u\in U_\sigma:u\ge0,\langle u,j\rangle=1\}\), and \(r=r_\sigma=\max_{\mathcal C_\sigma}u_0\). Complementary pairing reads \(\langle u,v\rangle=\langle u,j\rangle\langle v,j\rangle\) for \(u\in U_\sigma\), \(v\in U_{-\sigma}\).

Fix \(\sigma\). Put \(a=a_d=r-d/\sqrt T\) and work in the range \(a_d>0\). The pinned problem is
\[
F(d)=\sqrt n\min\{\|(v_{\rm bulk})_-\|^2:\ v\in U_{-\sigma},\ v_0=1,\ \langle v,j\rangle=a_d\}.
\]
Let \(b_d=(v_{\rm bulk})_-\) be the unique minimal negative part. The contact is \(y_d=b_d+\tau_de_0\in U_\sigma\). Write \(m_d=\langle y_d,j\rangle\) for its mass, \(u_d=y_d/m_d\in\mathcal C_\sigma\) for the normalized contact, \(x_d=u_d(0)\) and \(E_d=\|u_{d,\rm bulk}\|^2\). Finally \(E_*\) is the least bulk energy on the optimal face \(\{u\in\mathcal C_\sigma:u_0=r\}\). The equivalence of S⁻ with "\(F_{p,\sigma}(d)\to\infty\) for every fixed \(d>0\) and both signs" is taken from the independently reviewed [R221 dual](gpt-independent-audit-221.md). I did not re-derive it.

## 1. Audit of the reductions

### 1.1 Contact and rooted decomposition — passes

KKT for the convex QP (linear constraints, so no constraint qualification is needed) gives \(b+\gamma e_0\in U_\sigma\) and \(\langle b,q\rangle=0\). Pairing with \(v\) gives \(\gamma(1-a/\sqrt n)=\|b\|^2+(a/\sqrt n)\|b\|_1>0\). Hence \(u_d\in\mathcal C_\sigma\) and \(x_d-a_d=m_dE_d\), matching R221.

Let \(S=\operatorname{supp}b_d\) and let \(W\) be the rows of \(U_\sigma\) supported on \(\{0\}\cup S\). Write \(W_S=\{w\in W:w_0=0\}\), \(z\) for the least-norm element of \(W\) with \(z_0=1\), \(\mathcal R=\|z\|^2-1\), \(B=\langle j,z\rangle\), \(h=\Pi_{W_S}j\) and \(\mathcal H=\|h\|^2\). For \(w\in W_S\), complementary pairing gives \(\langle y,w\rangle=\langle b,w\rangle=-\langle v,w\rangle=-a\langle j,w\rangle\), so \(\Pi_{W_S}y=-ah\). Since \(z\perp W_S\),
\[
y=\tau z-ah,\qquad m=\tau B-a\mathcal H,\qquad \|b\|^2=\tau^2\mathcal R+a^2\mathcal H .
\]
Pairing \(y\) with \(v\) gives \(\tau-\|b\|^2=am\), which simplifies to \(\tau\mathcal R+aB=1\) when \(\tau>0\). Then \(xB=1+a\mathcal H/m\) gives \(1/x\le B\le1/a\). Moreover \(E=x^2\mathcal R+(a/m)^2\mathcal H\ge x^2\mathcal R\), so
\[
\mathcal R\le E/x^2. \tag{1.1}
\]
The lower bound \(\mathcal R\ge (P_{-\sigma})_{00}/(1-(P_{-\sigma})_{00})\) follows from \(\langle z,P_{-\sigma}e_0\rangle=0\) and Cauchy–Schwarz. The drafts' weaker \(\mathcal R\ge(P_{-\sigma})_{00}\) is correct.

### 1.2 Regularity across support switches — passes, with an independent proof

The drafts obtain continuity of \(b_d\) from the unreviewed [two-offset slack identity](../coordination/roadmaps/signed-defect-contact-transport.md). The following self-contained argument suffices.

Eliminating \(q\) from \(\{(b,q)\ge0: e_0+q-b\in U_{-\sigma},\ \langle e_0+q-b,j\rangle=a\}\) by Fourier–Motzkin gives a polyhedron \(\{b: Mb\le g+a\,h\}\), with \(M,g,h\) independent of \(a\). The vector \(b(a)\) is the projection of \(0\) onto this polyhedron. For each active set \(I\), the projection onto \(\{M_Ib=g_I+ah_I\}\) is affine in \(a\). The parameters for which this point is the projection form an interval, since that set is a linear projection of a polyhedron in \((a,\lambda)\). There are finitely many \(I\), and the minimizer is unique. Hence \(b(a)\) is **continuous and piecewise affine** on every compact parameter range, including \(a\ge r\), where \(b=0\).

Consequences:

* Each coordinate of \(b\) is affine on each piece. After refining the pieces finitely often, \(S_d\) is constant on each open piece.
* \(\tau=-\langle P_{-\sigma}e_0,b\rangle/(P_{-\sigma})_{00}\) and \(m=(\tau+\|b\|_1)/\sqrt n\) are continuous and piecewise affine, with \(b_0=0\), \(\tau_0=0\) and \(m_0=0\).
* \(F=\sqrt n\|b\|^2\) is \(C^1\) with \(F'(d)=2\sqrt n\,m_d/\sqrt T\). On a piece, \(\tau=(1-aB)/\mathcal R\) gives \(dF/da=-2\sqrt n m\). Continuity of \(m\) removes any kinks at boundaries.

This covers arbitrary simultaneous entries and exits, coordinates of \(b\) that vanish inside an interval, and the endpoint \(d=0\).

### 1.3 Reciprocal-prefix identity and criterion — passes

On pieces, \(\tau'=B/(\sqrt T\mathcal R)\) and \(m=\tau/x\). Integrating with \(\tau_0=0\) and \(F(0)=0\), and exchanging the order of integration, gives
\[
F(d)=\frac{2\sqrt n}{T}\int_0^d\frac{B(s)}{\mathcal R(s)}\int_s^d\frac{dt}{x_t}\,ds .
\]
Since \(1/r^2\le B(s)/x_t\le1/a_d^2\), it follows that \(\frac{2\sqrt n}{Tr^2}I(d)\le F(d)\le\frac{2\sqrt n}{Ta_d^2}I(d)\) with \(I(d)=\int_0^d(d-s)\,ds/\mathcal R(s)\). This is the draft's (2), and it holds at every fixed \(p\), whether or not the defect tends to zero. Convexity of \(\sqrt F\), from interpolating pinned rows and the triangle inequality for negative parts, makes \(F(d)/d^2\) nondecreasing. The draft's (3), its boxed (4) and the equivalence "\(F(D)\to\infty\) for all fixed \(D\) iff \(A_p(d_p)\to\infty\) for some \(d_p\to0\), with a common sequence for both signs" all follow as written.

*First interval.* \(y_d\to0\) and \(a_d\to r>0\) force \(h=0\). Then \(u_d=z/B\) is constant with \(x=1/B\), and \(a_d\le x\le r\) for all small \(d\) gives \(x=r\). For any optimizer \(X\), weak duality gives \(F(d)\ge\sqrt n\,d^2/(TE_X)\). The first-interval formula \(F=\sqrt n\,d^2/(TE_{u})\) therefore forces \(E_u=E_*\), and strict convexity forces \(u=X_*\). This gives \(\mathcal R(0^+)=E_*/r^2\), as in the draft.

### 1.4 Switch-law items used — pass

At a boundary, continuity of \(y\) gives \(\tau\Delta z=a\Delta h\). Applying Pythagoras on both sides gives \(\tau^2\Delta\mathcal R+a^2\Delta\mathcal H=0\), and subtracting the root equations gives \(\Delta B=-\tau\Delta\mathcal R/a\). On pieces I re-derived
\[
E'=-\frac{2\mathcal H}{m^3\sqrt T\,\mathcal R},
\]
using \(m^2-\|b\|^2(B^2/\mathcal R+\mathcal H)=-(\mathcal H/\mathcal R)(\tau\mathcal R+aB)^2=-\mathcal H/\mathcal R\). I also re-derived \(F''=(2\sqrt n/T)(B^2/\mathcal R+\mathcal H)\) and \((\sqrt F)''=n\mathcal H/(T\mathcal RF^{3/2})\). In support-exits (1), the bound \(1-a_eB_0\ge(e-d)/(a_d\sqrt T)\) uses \(B_0\le1/a_d\) together with \(a_e>0\), and is correct. The nested-exit formulas (switch-law (7)) and the outward certificates were not re-audited.

### 1.5 Unmarked-constant reduction — passes for (1)–(5), (7) and (9)

* **Persistent common zeros.** On a stable piece, both supports give \(\tau=(1-aB)/\mathcal R=(1-aB^\sharp)/\mathcal R^\sharp\) as affine functions of \(a\) on an open interval. So \(\mathcal R^\sharp=\mathcal R\) and \(B^\sharp=B\), and then \(\mathcal H^\sharp=\mathcal H\). This is a shorter route to the draft's conclusion. Constancy of the maximal positive support on open pieces passes by the interpolation argument.
* **Formula (1).** \(\mathscr E_C^{-1}=\mathcal H+B^2/(1+\mathcal R)\) passes.
* **Formula (2).** \(a^2[B^2+(1+\mathcal R)\mathcal H]=1+mg-m\mathcal R(x+a+mx^2)\) was checked algebraically. With \(m\le g/E\), \(E\ge(\sqrt n-x)^2/(n-1)\) and (1.1), this gives (3): \(\mathscr E_C=a^2(1+\mathcal R)(1+O(d/\sqrt T))\).
* **Formulas (4), (5) and (9).** \(P_\sigma Q_t=c_t(u_t-j)-p_\sigma\) and \(c'_t=[B^2+(1+\mathcal R)\mathcal H]/(\sqrt T\mathcal R(1+\tau)^2)\) were checked, and so was \((c')^2+\|\Phi'\|^2=(c')^2\mathscr E_C\).
* **Formula (7).** Follows from \(A^*(AA^*+s)^{-1}A\preceq I\).
* **Not audited.** The two-copy return formula (8).

A dual form of (1) that may help later work: \(\mathscr E_C=1+\Lambda_Z\), where
\[
\Lambda_Z=\sup\Bigl\{\,t(1)^2\Big/\textstyle\sum_{x\in D_\sigma}t(x)^2\Bigr\}
\]
over real even functions \(t\) on \(Q\) whose spectrum lies in the actual maximal positive support \(Z\) of the opposite row. This follows from \(W^\perp=V_{-\sigma}+\mathbb R^Z\) and Parseval.

## 2. New refinement: the contact-energy form

**Proposition.** Fix \(p,\sigma\) and \(d>0\) with \(a_d>0\).

* **(a) Fractional primal.** \(F(d)=\sqrt n\max_{u\in\mathcal C_\sigma}(u_0-a_d)_+^2/E_u\), and the contact \(u_d\) is the unique maximizer. Equivalently, \(u_d\) is the unique maximizer of \(u_0-\tfrac{m_d}2E_u\) on \(\mathcal C_\sigma\). The contact path is thus the regularization path of \(u_0-E_u/t\) at \(t=2/m_d\). R221's \(R_\sigma(T)\) is the point \(m=2/T\).
* **(b) Monotonicity.** \(d\mapsto E_d\) and \(d\mapsto x_d\) are nonincreasing. Moreover \(E_{0^+}=E_*\).
* **(c) Sandwich.** For every \(0<\theta<1\),
\[
(1-\theta)^2\frac{\sqrt n\,d^2}{T\,E_{\theta d}}\ \le\ F(d)\ \le\ \frac{\sqrt n\,d^2}{T\,E_d}.
\]
* **(d) Prefix comparison.** For \(0<\theta<1\), with \(a_{2d}>0\) for the upper bound,
\[
(1-\theta)\,a_d^2\,\frac{\sqrt T}{E_{\theta d}}\ \le\ A_p(d)=\frac{\sqrt T}{d}\int_0^d\frac{ds}{\mathcal R(s)}\ \le\ 2r^2\frac{\sqrt T}{E_{2d}} .
\]

*Proof.*

(a) For \(u\in\mathcal C_\sigma\) and the minimizing \(v\), complementary pairing gives
\[
u_0-a=-\langle u_{\rm bulk},v_{\rm bulk}\rangle\le\langle u_{\rm bulk},b\rangle\le\sqrt{E_u}\,\|b\|,
\]
with \(E_u\ge(\sqrt n-u_0)^2/(n-1)>0\). At \(u_d\) both inequalities are equalities, because \(u_{d,\rm bulk}=b/m\), \(q\perp b\) and \(x-a=mE\). A maximizer \(u\) with positive value must satisfy equality in Cauchy–Schwarz and \(\langle u_{\rm bulk},q\rangle=0\), so \(u_{\rm bulk}=\lambda b\). The sector condition \(P_{-\sigma}(u_0e_0+\lambda b)=0\), compared with \(P_{-\sigma}(\tau e_0+b)=0\) and \(P_{-\sigma}e_0\ne0\), gives \(u_0=\lambda\tau\). The mass condition then gives \(u=u_d\). For the second form, use \(\langle u_{\rm bulk},b\rangle\le\tfrac m2E_u+\|b\|^2/(2m)\). This is an equality exactly at \(u_{\rm bulk}=b/m\), and the objective is strictly concave on \(\mathcal C_\sigma\) because \(u_0=\sqrt n-\sum u_{\rm bulk}\) there.

(b) Let \(d<d'\) and write \(a>a'\), \((x,E)\), \((x',E')\) for the two contacts. Maximality in square-root form gives \((x-a)/\sqrt E\ge(x'-a)/\sqrt{E'}\) and \((x'-a')/\sqrt{E'}\ge(x-a')/\sqrt E\). This is valid even if \(x'<a\), since the left sides are nonnegative. Adding the two inequalities gives \((a'-a)(E^{-1/2}-E'^{-1/2})\ge0\), hence \(E\ge E'\). If \(x'\ge a\), the first inequality then gives \(x\ge x'\). Otherwise \(x\ge a>x'\). The limit \(E_{0^+}=E_*\) is §1.3. This is an elementary proof of the switch-law monotonicity, and it does not use supports.

(c) For the upper bound, \(F=\sqrt n\,m^2E=\sqrt n(x_d-a_d)^2/E_d\) with \(x_d\le r\). For the lower bound, apply (a) to the feasible row \(u_{\theta d}\), whose root is \(x_{\theta d}\ge a_{\theta d}=a_d+(1-\theta)d/\sqrt T\), so \(x_{\theta d}-a_d\ge(1-\theta)d/\sqrt T\).

(d) For the lower bound, (1.1), \(x_s\ge a_s\ge a_d\) and \(E_s\le E_{\theta d}\) hold on \([\theta d,d]\). For the upper bound, \(I(2d)\ge d\int_0^d ds/\mathcal R\). So \(F(2d)\ge2\sqrt n\,d^2A_p(d)/(T^{3/2}r^2)\). Combine this with the upper bound in (c) at offset \(2d\), namely \(F(2d)\le4\sqrt n\,d^2/(TE_{2d})\). \(\square\)

**Corollary 1 (equivalent pointwise criterion).** S⁻ holds if and only if, for both signs, \(E_{p,\sigma}(d)=o(n^{1/6})\) for every fixed \(d>0\). Equivalently, for both signs there is some \(d_p\to0\) with \(E_{p,\sigma}(d_p)=o(n^{1/6})\).

*Proof.* Note \(\sqrt n/T\sim\sqrt T\sim n^{1/6}\). If \(F(d)\to\infty\), the upper bound in (c) gives \(E_d=o(\sqrt T)\). Conversely, given \(d_p\to0\) with \(E_{d_p}=o(\sqrt T)\), monotonicity gives \(E_{D/2}\le E_{d_p}\) once \(d_p\le D/2\). The lower bound with \(\theta=\tfrac12\) then gives \(F(D)\to\infty\). The two forms are equivalent by monotonicity and a diagonal choice of \(d_p\), and both signs can share one sequence. \(\square\)

**Corollary 2 (branches and switches).** The statements involve no supports, so support switches are irrelevant to them.

* *Vanishing branch.* \(E_D\gg\sqrt T\) implies \(F(D)\to0\), and \(F(D)\to0\) implies \(E_{\theta D}\gg\sqrt T\) for every \(\theta<1\).
* *Bounded nonvanishing branch.* \(F(D)\asymp1\) gives \(E_D\ll\sqrt T\) and \(E_{\theta D}\gg\sqrt T\) for every \(\theta<1\).
* *Relation to \(E_*\).* Since \(E_d\le E_*\), the [first-interval sufficient condition](../coordination/roadmaps/signed-defect-rooted-prefix-average.md#the-first-support-interval-and-its-rooted-energy) \(E_*=o(n^{1/6})\) is the \(d\to0^+\) end of Corollary 1. S⁻ can hold with \(E_*\gg n^{1/6}\) only if the contact energy falls from \(E_*\) to \(o(n^{1/6})\) on a shrinking prefix. By \(E'=-2\mathcal H/(m^3\sqrt T\mathcal R)\), that fall happens only where \(\mathcal H>0\), so only after the first support change. The first change is always an entry, because \(b=\tau z_{\rm bulk}\) with \(z_{\rm bulk}>0\) on the first piece.

**Corollary 3 (scoped answer to the mission question).** Suppose that for some \(L\) and \(\varphi\in(0,1]\), \(\mathcal R\le L\) holds on a subset of \((0,d)\) of measure at least \(\varphi d\). Then \(A_p(d)\ge\varphi\sqrt T/L\), and (d) gives
\[
E_{2d}\le 2r_\sigma^2L/\varphi .
\]
Any prime-uniform control of the actual rooted inverse on a sufficient fraction of a common shrinking prefix, uniformly across switches, therefore controls the whole contact energy \(E=x^2\mathcal R+(a/m)^2\mathcal H\) at the doubled offset, and conversely by (1.1). In mean over prefixes, the homogeneous term cannot carry more than a bounded factor of the energy. **The proposed shortcut is quantitatively equivalent to the pointwise contact-energy estimate. It is not refuted. It is not a weakening.** Finite data at \(p=997\) show \(\mathcal R\) below \(E/x^2\) pointwise by at most about 8%, consistent with this.

## 3. What remains: the exact missing estimate

For each \(\sigma\in\{+,-\}\), prove as \(p\to\infty\) through primes \(p\equiv1\pmod4\) that
\[
E_{p,\sigma}(d_p)=\|u_{p,\sigma}(d_p)_{\rm bulk}\|^2=o(n^{1/6})
\]
for some \(d_p\to0\), or equivalently for every fixed \(d>0\). Here \(u_{p,\sigma}(d)\) is the unique maximizer over \(\mathcal C_\sigma\) of \((u_0-r_\sigma+d/\sqrt T)_+^2/\|u_{\rm bulk}\|^2\), and \(r_\sigma\) is the actual uncapped endpoint.

*Physical form.* Write the contact as a unit-diagonal PSD theta matrix \(M_d=[\Phi_d(b/a)]\) with \(\Phi_d(1)=1\) and \(\operatorname{supp}\Phi_d\subseteq\{1\}\cup D_\sigma\). Its objective \(\sum_x\Phi_d(x)=\sqrt n\,x_d\) is within \(d\,n^{1/3}(1+o(1))\) of \(\vartheta_\sigma\). The requirement is
\[
\sum_{x\in D_\sigma}\Phi_d(x)^2=o(n^{1/6}).
\]
Equivalently, the nonzero eigenvalues of \(M_d\) have mean square \(o(n^{1/6})\). Cauchy–Schwarz gives the lower bound \(\approx2x_d^2\), and the trivial upper bound is \(O(\sqrt p)\). The needed saving over the trivial bound is therefore a factor \(n^{1/3}\) times a little-oh. This must hold on **both** signs. Finite or frozen-support evidence does not supply it.

*What would decide the next step.* A proof of this estimate gives S⁻ directly through Corollary 1 and the reviewed R221 equivalence. Retiring S⁻ requires an eligible prime subsequence on which \(E_{p,\sigma}(d)\gg n^{1/6}\) at one fixed \(d\) for one sign. By the upper bound in (c), that makes \(F(d)\) bounded, in fact \(o(1)\). No such subsequence is known. Finite evidence points the other way: the [R220 census](gpt-optimal-pair-spread-census-220.md) minimum pair distance equals \(E_*(+)+E_*(-)+r_+^2+r_-^2-2\), which forces \(E_d\le E_*\lesssim6.03\) through \(p\le25{,}000\). That is floating-point evidence on a finite range only.

*Approaches not achieved here.* Approaches that smooth the optimal row in frequency or average its translates lose root mass at the wrong order, unless the row's physical mass already sits where the smoothing kernel is near \(1\). The R221 near-tie inequality shows translates with near-maximal height lie close to \(u\), so averaging them gains no energy.

## 4. Finite checks (floating point, not asymptotic evidence)

[`paley-222-rooted-prefix-check.py`](paley-222-rooted-prefix-check.py) is independent of the existing signed-defect solvers. For each prime and sign it does the following:

* solves the theta LP for \(r_\sigma\) with HiGHS;
* solves the pinned problem by L-BFGS on the smooth objective, followed by an active-set least-squares polish;
* forms the contact and checks (a), (c), (1.1), the sector, positivity and the monotonicity in (b);
* uses offsets \(d\in\{1/4,1/2,1\}\) and \(\theta\in\{1/4,1/2\}\).

Results, saved in [`paley-222-rooted-prefix-check.jsonl`](paley-222-rooted-prefix-check.jsonl), for \(p=101,197,401,997\) and both signs:

* the largest relative difference between \(F\) and \(\sqrt n(x-a)^2/E\) is \(2.6\cdot10^{-12}\);
* the sector residual is at most \(9.2\cdot10^{-13}\);
* every sandwich inequality and every monotonicity test holds, and \(\mathcal R\le E/x^2\) in every row;
* at \(p=997\), \(r_+r_-=1\) to seven digits.

The rooted inverse rises from \(d=1/8\) to \(d=1/4\) on the plus sign at \(p=997\), where an exit occurs. This agrees with the draft's certified increase. These checks test exact identities with approximate contacts. They give no outward enclosure and no asymptotic information.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-222-rooted-prefix-check.py --primes 101 197 401 997 \
  > research/paley-222-rooted-prefix-check.jsonl
~~~

SHA-256: script `7b453f6aaf6af43fb5fdf7edf82464d20c11f6b26ffcb7e4b2f0af91ab66ef6b`, output `a3328d4e6d4ebc88162c24f9fb6e6eacc1e96ab9bb7ecf845bb7318440fd34f3`.

## 5. Classification

| Status | Items |
| --- | --- |
| Audited here (agent check, not independent review) | §1.1–1.5: contact/rooted decomposition; prefix identity (1)–(4) and its equivalence; first interval; switch-law (1)–(6) used items; exits (1)–(3), (8)–(9); unmarked (1)–(5), (7), (9) and persistent zeros |
| Proved here (new, awaiting independent review) | Piecewise-affine regularity across switches (§1.2); the Proposition (a)–(d); Corollaries 1–3; the dual form \(\mathscr E_C=1+\Lambda_Z\) |
| Not audited | Unmarked (8); switch-law (7); all outward certificates in the four drafts |
| Finite evidence | §4 floating-point checks; the census bound \(E_*\lesssim6.03\) for \(p\le25{,}000\) |
| Open | \(E_{p,\sigma}(d_p)=o(n^{1/6})\) on both signs (equivalently S⁻); the first credited tail; both theta upper halves. Nonzero-frequency Jacobi pairing was not touched. |

No existing file was modified. The only files written are this report and the two `research/paley-222-rooted-prefix-check.*` files.
