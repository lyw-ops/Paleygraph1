# R228 translation tests on the attained damped dual

On the actual R227 maximizer, the two mass deficits are separately positive, and the translated root tests remain valid for rows that are not even. In the critical failing branch, a near-root peak cannot substantially move its damped sector row unless the overlap **outside** the translated marked term increases by order of the deficit. This excludes a specified class of translated peaks, not the critical branch itself.

The [mission](../coordination/missions/round-228/actual-dual-translation.md), its [brief](../coordination/missions/round-228/actual-dual-translation.brief.md), and the three hash-bound inputs were read in the Paley checkout. The R226 and R227 acceptance hashes, the R227 audit hash and the R227 coordinator record hash match the mission. This is an algebraic check and deduction, not a finite solver run or an independent certification of a new round.

## 1. The individually paid deficits

Use eligible primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(r=1/(4T+1)\), and \(\delta=(1-r)/(1+r)\). All norms and inner products are counting. In [R227 notation](gpt-damped-trial-audit-227.md#positive-activation-trial-and-mass-one-dual), put
\[
j=\mathbf1/\sqrt n,\quad H=I-jj^{\mathsf T},\quad
L_\pm=H\pm\delta K,\quad \kappa=1-\delta^2=\frac{4r}{(1+r)^2}.
\]
Take the primal minimizer and its paired KKT maximizer:
\[
X=j+L_+h/2,\quad Y=j+L_-h/2,\quad C=\|h\|,\qquad
U_\pm=L_\pm f_\pm,\quad W=U_++U_-,\quad h=tW,\quad t>0.
\]
Here \(X,Y,f_\pm\ge0\), \(X_0Y_0=1\), \(f_{+,0}=1/X_0\), \(f_{-,0}=1/Y_0\). Complementary slackness is pointwise off the root, so \(\langle X,f_+\rangle=\langle Y,f_-\rangle=1\) separately. Set
\[
\mu_\pm=\langle j,f_\pm\rangle,\quad d_\pm=1-\mu_\pm,\quad
\Delta=\tfrac12(d_++d_-),\quad S=\|W\|^2,\quad A_\pm=\|U_\pm\|^2 .
\]
Use \(G=\widehat Q\) with additive notation, \((\tau_s f)(i)=f(i-s)\), and
\[
R(d)=\sum_i f_+(i)f_-(i+d),\qquad
\ell(d)=R(d)-\mu_+\mu_-,\qquad D(d)=\kappa\ell(d).
\]
The operators \(K,H,L_\pm\) commute with all translations (they are diagonal after the Fourier transform on \(G\)). They are self-adjoint and \(L_+L_-=\kappa H\), hence \(\langle\tau_{-s}U_+,\tau_{-v}U_-\rangle=D(v-s)\). Also \(\ell\) is even because the two underlying maximizer rows are even. We use the signs \(v-s\) and \(-s\) explicitly below so that the root calculation does not rely on evenness of the translated rows.

The active-root KKT relation gives
\[
d_\pm=\frac t2(A_\pm+D(0)),\qquad tS=4\Delta,\qquad C=\frac{4\Delta}{\sqrt S}.
\tag{1}
\]
In particular \(\Delta>0\) since \(t,S>0\). Because \(R(0)\ge f_{+,0}f_{-,0}=1\) and \(\mu_+\mu_-\le(1-\Delta)^2\),
\[
\ell(0)\ge 2\Delta-\Delta^2>0 .
\]
Thus \(d_\pm>0\) separately, \(\mu_\pm<1\), and \(|\mu_+-\mu_-|<2\Delta\). In particular, in the critical branch this improves the former \(O(\sqrt\Delta)\) imbalance bound for arbitrary pairs. If \(\rho=D(0)/S\), then \(0<\rho\le1/4\), since \(S=\|U_+-U_-\|^2+4D(0)\). The identities in (1) use \(t/2\), not \(t\): each primal row contains just half the corresponding linear map of \(h\).

## 2. Arbitrary independent shifts and root scales

Fix \(s,v\in G\), let \(a_s=f_+(s)\), \(b_v=f_-(v)\), and suppose \(m=a_sb_v>0\). For every \(\alpha,\beta>0\) with \(\alpha\beta=1/m\), take \(F_+=\alpha\tau_{-s}f_+\), \(F_-=\beta\tau_{-v}f_-\). These rows are nonnegative and have reciprocal root product. They need not be even. Against the actual nonnegative primal rows, root arithmetic–geometric mean and then Cauchy–Schwarz give
\[
\begin{aligned}
2&\le\langle X,F_+\rangle+\langle Y,F_-\rangle\\
 &=\alpha\mu_++\beta\mu_-+\tfrac12\langle h,\alpha\tau_{-s}U_++\beta\tau_{-v}U_-\rangle\\
 &\le\alpha\mu_++\beta\mu_-+
 \frac C2\sqrt{\alpha^2 A_++\beta^2 A_-+2\alpha\beta D(v-s)} .
\end{aligned}
\tag{2}
\]
Thus the norm test does not assume a nonsymmetric optimizer or enlarge the primal optimization. The cross term may be negative at a translated pair; the square root is the norm of the displayed vector. An equivalent family of explicit lower bounds, putting \(\alpha=\xi/\sqrt m\), \(\beta=1/(\xi\sqrt m)\), is
\[
 2D(v-s)\ \ge\ \frac4{C^2}\big(2\sqrt m-\xi\mu_+-\xi^{-1}\mu_-\big)_+^2
 -\xi^2 A_+-\xi^{-2}A_-,\qquad \xi>0.
\tag{3}
\]
In particular, \(\xi=1\) gives
\[
 \ell(v-s)\ge\ell(0)+\frac{S}{2\kappa}
 \left[\left(\frac{(\sqrt m-1+\Delta)_+}{\Delta}\right)^2-1\right].
\tag{4}
\]
At \(m=1\), this requires \(R(v-s)\ge R(0)\), not just the positivity bound \(R(v-s)\ge1\) obtained from the marked product. As a common-shift check, \(s=v\) in (2) with both scales equal yields \(f_+(s)f_-(s)\le1\).

One can optionally keep the even projection \(E\), since \(h=Eh\). In (2) the squared norm can then be replaced by
\[
\alpha^2\left(A_+-\tfrac14\|\tau_{2s}U_+-U_+\|^2\right)
+\beta^2\left(A_--\tfrac14\|\tau_{2v}U_--U_-\|^2\right)
+\alpha\beta\big(D(v-s)+D(v+s)\big).
\]
Indeed, the even projection of \(\tau_{-s}U_+\) is \((\tau_{-s}U_++\tau_s U_+)/2\), and analogously for the minus row; alternatively one can symmetrize each competitor independently while keeping its root. The unprojected version (2) already holds with no symmetry condition on a shift.

## 3. Unilateral displacement and a critical-branch exclusion

Write \(q_\pm(s)=f_\pm(s)/f_{\pm,0}\), and abbreviate
\[
d_+^{\rm ov}(s)=-s,\qquad d_-^{\rm ov}(s)=s,\qquad
M_\pm(s)=\|\tau_{-s}U_\pm-U_\pm\|^2.
\]
The indicated overlap translations are found by shifting just the named row. In particular, the plus-root bound is \(q_+(s)\le\langle X,\tau_{-s}f_+\rangle\) by keeping only the root term. The minus-root bound uses \(Y\). Subtracting the separate unshifted equality and using the real self-correlation identity gives, for every \(s\),
\[
q_\pm(s)\le1+\frac t2\left[D(d_\pm^{\rm ov}(s))-D(0)-\frac{M_\pm(s)}2\right].
\tag{5}
\]
There is also a uniform cap. Put \(\theta_\pm=d_\pm/(2\Delta)\). By Cauchy–Schwarz against \(W\) and (1),
\[
q_\pm(s)\le \mu_\pm+\tfrac t2\sqrt{S A_\pm}
=1+2\Delta(\sqrt{\theta_\pm-\rho}-\theta_\pm)
\le1+\Delta/2-2\Delta\rho.
\tag{6}
\]
The last step is \(\sqrt x-x\le1/4\) for \(x\ge0\). This makes the roots near-maximal in height, but does not imply any other coordinate is a near-root peak.

To separate the automatic overlap supplied by the new marked term from the extra paid overlap, let
\[
B_0=R(0)-1,\qquad B_{\pm,s}=R(d_\pm^{\rm ov}(s))-q_\pm(s)\ge0 .
\]
For the plus shift the subtracted term is \(f_+(s)f_-(0)=q_+(s)\); for the minus shift it is \(f_+(0)f_-(s)=q_-(s)\). These are exactly the new marked terms. Rearranging (5), without taking a square root or dropping terms, gives the paid bulk-overlap inequality
\[
\boxed{\quad B_{\pm,s}-B_0\ge
 \frac{M_\pm(s)}{2\kappa}
 +\left(\frac S{2\kappa\Delta}-1\right)(q_\pm(s)-1).\quad}
\tag{7}
\]
The multiplier of \(q_\pm(s)-1\) is positive: \(S\ge4D(0)\) and \(\ell(0)\ge 2\Delta-\Delta^2\) give the lower bound \(3-2\Delta\). Thus at a shift of at least the original root height there is an exact nonnegative gain requirement in addition to the trivial new marked product.

Suppose now that along eligible primes the **attained** \(C\gg T^{1/4}\), and consider only its critical branch \(\Delta=O(T^{-1/2})\). The lower bound \(S\ge4\kappa\ell(0)\gg\kappa\Delta\) and (1) imply \(C^2\ll T\Delta\); hence in this branch
\[
\Delta\asymp T^{-1/2},\qquad C\asymp T^{1/4},\qquad
S\asymp\kappa\Delta,\qquad \rho\gg1 .
\]
Here \(\rho\gg1\) means bounded away from zero (and still \(\rho\le1/4\)). In particular both \(d_\pm\asymp\Delta\), and the coefficient of \(q_\pm(s)-1\) in (7) is bounded. If a sequence of shifts has \(q_\pm(s)\ge1-o(\Delta)\) and \(M_\pm(s)\ge\gamma S\) for a fixed \(\gamma>0\), then (7) requires \(B_{\pm,s}-B_0\gg\Delta\). Equivalently, near-root shifts with \(B_{\pm,s}\le B_0+o(\Delta)\) must satisfy \(M_\pm(s)=o(S)\). This also rules out such a near-root, nontrivially moving shift when its entire overlap outside the marked term is \(o(\Delta)\), because \(B_0\ge0\).

The excluded class is specified by the magnitude of the shifted row and its background overlap, not just by a high ratio of centered overlap to shift RMS. The movement condition can be checked in positional Fourier variables: for the unitary transform, \(M_\pm(s)=\sum_{a\ne1}|1-s(a)|^2|\widehat U_\pm(a)|^2\). For example, a fixed positive fraction of \(S\) in positions where \(|1-s(a)|\) stays bounded below implies the movement condition. Neither the existence of a nonroot near-root shift nor the requisite small shifted background is established on critical failing prime maximizers. The conditions allow an isolated root, shifts that nearly preserve the relevant damped sector row, and shifted peaks with enough extra background. No such surviving class is asserted to occur for actual prime maximizers.

## First-tail status

No all-prime estimate \(C=o(T^{1/4})\) follows here. If that estimate were shown, the [R227 damped comparison and D2 transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail) would give the original credited squared bound \(o(n^{7/6})\) before division by the squared window length, for every fixed \(\eta>0\) with \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and the positive floor \(1/T\). That implication is sufficient, not necessary for the credited tail. The credit, the first-estimate ordering, and the open status of the ordinary theta target are unchanged; no nonzero-frequency Jacobi estimate is used.
