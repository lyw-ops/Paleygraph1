# A finite Jacobi path expansion of the capped first tail

The Schur transport in the same-threshold first tail can be replaced by a finite sum of Jacobi products. The mark enters through one rank-one term. The other terms use at most four distinct nonmarked eliminated coordinates. A moderately raised cap makes the path error smaller than the original tail scale throughout the full orbit energy range. The deductions await independent review.

## The exact transport before truncation

Keep the [same-threshold capped tail](delayed-window-schur-credit-tail.md#the-same-threshold-capped-tail), including the original charged row \(C\), local debit, and initial positive height. Write
\[
 B=K+J,\quad \mathcal M=1+\max_{0\le t\le b}\|z_t\|^2,\quad
 m=b-a-1,\quad
 E=\{0\}\cup\{i:(C/m)_i>A\sqrt{\mathcal M}\,T^{-3/4}\},\quad
 \Omega=E^c .
\]
Use \(C^\circ=\mathbf1_\Omega C\), and set \(H=B_{EE}\), \(G=B_{\Omega E}\). The exact operator \(L_E+J_\Omega\) on \(\Omega\) is
\[
 S_E=B_{\Omega\Omega}+G(I-H)^{-1}G^\mathsf T.                       \tag{1}
\]
This follows from \(P=(I-B)/2\) and the Schur projection \(Q_E=P-P_{\cdot E}P_{EE}^{-1}P_{E\cdot}\). In particular \(S_E=I_\Omega-2Q_E\) on \(\Omega\).

The bounds used for the same-threshold equivalence are uniform for \(A\ge A_0\) once \(A_0\) is large enough. Indeed \(|E|\ll1+T^{3/2}/A^2\), the inverse bound \(\|P_{EE}^{-1}\|_{\infty\leftarrow\infty}\le4\) is uniform, and increasing \(A\) only decreases the upper bound for \((\sqrt{\mathcal M}\,v+\mathcal M/T+\tau)/\lambda\) in its endpoint estimate, with \(\lambda=A\sqrt{\mathcal M}T^{-3/4}\). Thus one may take \(A=T^{3/16}\) for large \(T\). This gives a coordinate cap \(O(\sqrt{\mathcal M}\,T^{7/16})\) on \(C^\circ\), at most \(O(T^{15/16})\) in the full range \(\mathcal M=O(T)\) and \(O(T^{11/16})\) at critical energy. The actual receiver is still outside \(E\).

## The mark and the paths through the bulk

Use \(E'=E\setminus\{0\}\) and \(\mu=(\sqrt p+1)/n=O(n^{-1/2})\), which bounds all the entries of \(B\). Put \(\rho=\mu|E|\), so \(\rho=O(T^{-3/8})\) for this cap. For \(i,j\in\Omega\) define
\[
 (S_{\rm fin})_{ij}
 = B_{ij}+B_{i0}B_{0j}
    + \sum_{r=1}^{4}
      \ \sum_{\substack{e_1,\ldots,e_r\in E'\\
                         e_1,\ldots,e_r\ {\rm distinct}}}
        B_{i e_1}B_{e_1 e_2}\cdots B_{e_{r-1}e_r}B_{e_r j}.       \tag{2}
\]
For \(r=1\) there are just the two endpoint factors. The Neumann expansion in (1) gives this same path sum over \(E\), over all lengths, and allowing repeats. The paths with at least five internal coordinates have absolute entry sum bounded by \(\mu\rho^5/(1-\rho)\). For \(2\le r\le4\), at most \(r|E|^{r-1}\) paths visit the mark and at most \(\binom{r}{2}|E|^{r-1}\) paths repeat a coordinate. Taking absolute values of their products gives total entry error \(O(\mu^2\rho)\). Therefore
\[
 \boxed{\quad
   \|S_E-S_{\rm fin}\|_{\max}
     \ll n^{-1/2}\rho^5+n^{-1}\rho = O(T^{-27/8}).
 \quad}                                                          \tag{3}
\]
The retained terms in (2) are signed, including the root term. The estimate counts repeated paths without a sign assumption and holds uniformly in the chosen cap set.

For actual primes there is a separate saving on repeated paths. The Jacobi diagonal is \(K_{ii}=-1/n\): the sum of \(\chi(1-x)\) over nonzero squares is half the sum of \(\chi(1-x)\) and \(\chi(x(1-x))\) over \(x\ne0\), each of which equals \(-1\). For the quadratic sum one can count the solutions of \(y^2=u^2-1\) by \((u-y)(u+y)=1\), using \(\chi(-1)=1\). Thus \(B_{ii}=0\) and a nonzero path with a repeat has at least three internal coordinates. Its discarded entry contribution, summed over all lengths, is \(O(n^{-1}\rho^2)\). The term \(O(n^{-1}\rho)\) in (3) permits the paths that visit the mark along with another eliminated site.

## The equivalent first-tail test

Let \(x=C^\circ\). One may also take \(x\) to be the retained nonnegative source after the [opposite-occupation cut](delayed-window-schur-moments-and-source.md#deleting-sources-with-large-opposite-time-average). In either case define the finite-path hinge by
\[
 B_{\eta,{\rm fin}}(x)
   =\mathbf1_\Omega\left[
          -\tfrac12\big(C^\circ+J_\Omega(C^\circ-x)+S_{\rm fin}x\big)
          -(z_a)_+-\eta q
                       \right]_+.                                \tag{4}
\]
The mean term here keeps the original capped credit debit, since \(J_\Omega(C^\circ-x)+S_E x=J_\Omega C^\circ+L_E x\). Summing the original single-step energy identity gives \(\sum_{s<b}g_s^2\le(1+\tau)b\), so \(\|x\|_1\le\|C\|_1=O(T\sqrt n)\). Equation (3) hence makes the pointwise change in the raw argument \(O(T^{-7/8})=o(q)\).

With \(x=C^\circ\), the support argument for the original capped equivalence applies to the two hinges with \(S_E\) and \(S_{\rm fin}\). Their union has at most \(O_\eta(\mathcal M n/T^2)\) sites, so their norm difference is \(O_\eta(\sqrt{\mathcal M}\,T^{-3/8})\). In combination with the same-threshold equivalence this gives
\[
 \|B_{\eta,{\rm fin}}(C^\circ)-B_\eta\|
   =O_\eta(T^{1/8})\quad\hbox{in the full energy range},
 \qquad O_\eta(T^{-1/8})\quad\hbox{at critical energy}.               \tag{5}
\]
Thus the finite-path hinge test is equivalent to the original first tail at each fixed threshold.

The same path approximation works for the height cut from the preceding source estimate, when its sup norm change is \(o(q)\) and its hinge norm change is \(o(T^{1/4})\). The cutoff by the ratio of opposite occupancies is also available: (3) gives operator norm error \(O(nT^{-27/8})=O(T^{-3/8})\), so \(S_{\rm fin}-J_\Omega\) has norm at most \(1+O(T^{-3/8})\). Its response to the additional deleted source therefore has the same \(o(T^{1/4})\) bound.

## Pure Jacobi paths with the actual marked charge

The rank-one term can use the original \(C_0\) as its coefficient. With \(D=V_{b-1}-V_a\), the exact identity \(PC=PD\) gives
\[
 (B_{0\Omega}C^\circ)-C_0=-2(PD)_0-(HC_E)_0.
\]
The last term is \(O(\mu\sqrt{|E|}\|C\|)=O(\sqrt{\mathcal M}T^{1/16})\), and \((PD)_0=O(\sqrt{\mathcal M})\). Thus replacing \(B_{\Omega0}(B_{0\Omega}C^\circ)\) by \(K_{\Omega0}C_0\) has sup norm error \(O(\sqrt{\mathcal M}T^{-23/16})\), including the \(C_0/n\) constant. Its norm on the union of hinge supports is \(O_\eta(\mathcal M T^{-15/16})\). If \(x\) also uses a source cut, the further coefficient change \(B_{0\Omega}(x-C^\circ)\) is controlled by the same entry or contraction bound used for that cut.

Let \(D_4\) denote the sum of the four simple bulk path terms in (2) with every \(B\) replaced by \(K\). The difference from the earlier sum, entry by entry, is \(O(n^{-1}\rho)\): each substituted \(J\) factor saves \(O(n^{-1/2})\) relative to the uniform entry bound, and the sum over these four positive lengths contributes \(O(\rho)\). Also \((J_{\Omega\Omega}-J_\Omega)x\) has sup norm \(O(|E|\|x\|_1/n^2)\). Thus (5) holds for
\[
 \mathbf1_\Omega\left[
    -\tfrac12\big(
         C^\circ+J_\Omega C^\circ+K_{\Omega\Omega}x+C_0K_{\Omega0}+D_4x
               \big)
          -(z_a)_+-\eta q
                    \right]_+ .
\]
For the height and ratio cuts, the corresponding \(o(T^{1/4})\) comparison still holds, by the preceding bounds and the finite-path operator estimate. The signed bound on the original Jacobi transport together with the four retained path terms remains open. The second ordered Jacobi step retains its separate status.

## Shorter expansions at critical energy

For the full capped input, the actual charged row gives a stronger bound on the Neumann remainder. Set \(Z=(I-H)^{-1}G^\mathsf T C^\circ\). The eliminated rows of \(PC=PD\) give
\[
 Z=C_E-2(I-H)^{-1}(PD)_E,\qquad \|Z\|_1\ll \sqrt{|E|}\,T\sqrt{\mathcal M}.
\]
The remainder after retaining at most \(k\) internal coordinates has the form \(GH^k Z\). Its sup norm is \(O(\mu\rho^k\sqrt{|E|}\,T\sqrt{\mathcal M})\). At critical energy this is \(O(T^{5/16-3k/8})\). The earlier repeat and mark errors, and the replacement by pure \(K\) factors, still cost \(O(T^{-7/8})\) pointwise.

In particular three internal coordinates suffice at critical energy for the whole hinge, with norm error \(O_\eta(T^{-1/16})\), since the raw Neumann error is \(O(T^{-13/16})\). A [thin critical receiver](delayed-window-schur-moments-and-source.md#a-lower-occupation-cutoff-for-thinner-receivers) with normalized row \(u\) and \(\|u\|_1^2=O(T)\) needs only two internal coordinates in its signed pairing: the remainder contributes \(O(T^{1/16})=o(T^{1/4})\) against \(u\). These estimates are for the full capped input. With the height cut the additional contribution to each of these remainder bounds is controlled by the entry bound \(O(\mu)\) for the difference kernel and the deleted mass. With the ratio cut it is controlled by the operator norm bound \(O(1)\) and the deleted norm.

## One intermediate coordinate with the higher critical cap

At \(\mathcal M=O(\sqrt T)\) a cap of \(mL T^{-1/4}\) on \(C^\circ\), with fixed sufficiently large \(L\), yields a single-intermediate formula for the entire hinge. This cutoff is above the cap threshold required for the same-threshold projection. To see the improvement, put \(U=C/m\), \(E'=\{i\ne0:U_i>L T^{-1/4}\}\), and \(F=\mathbf1_{E'}U\). The charged row satisfies \(\|U\|_1=O(\sqrt n)\), \(\|U\|=O(T^{1/4})\), and \(\|P U\|=O(T^{-3/4})\) by \(PC=PD\). Apply the [prime four-shift upper bound](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) to \(F\), and use \(U=KU+JU+2P U\) and \(\|U\|_{4/3}\ll n^{1/4}T^{1/8}\). It gives
\[
 \|F\|^2\ll T^{1/8}\|F\|+T^{-1/4}\|F\|_1 .
\]
On the high set \(\|F\|_1\le T^{1/4}\|F\|^2/L\), so the last term can be absorbed with sufficiently large \(L\). Therefore
\[
 \|F\|^2=O(T^{1/4}),\qquad |E'|=O(T^{3/4}),\qquad
 \|F\|_1=O(T^{1/2}).
\]
The root recursion and the same single-step energy budget give \(\sum_{s<b}U_s(0)=O(T)\): sum \(|z_{s+1}(0)|\le |z_s(0)|/2+O(g_s)\) and use \(\sum g_s=O(T)\). Hence for \(E=\{0\}\cup E'\) we have \(\|C_E\|_1=O(T^{3/2})\), \(\rho=O(T^{-3/4})\), and \(\|Z\|_1=O(T^{3/2})\) in the reconstruction above. The Neumann remainder after the first term is bounded pointwise by \(O(\mu\rho\|Z\|_1)=O(T^{-3/4})\). On the union of hinge supports this has norm \(O_\eta(1)\).

The first Schur term uses the \(K\)-columns in \(E\), with bulk coefficients \(y_e=(K_{E'\Omega}x)_e\) computed from the capped source. The constant-factor replacements cost \(O(q\rho)\) pointwise as before. At the mark the same reconstruction estimate gives \(B_{0\Omega}C^\circ-C_0=O(T^{1/4})\), which costs \(O(T^{-5/4})\) pointwise after transport. Thus, for \(x=C^\circ\), the same-threshold hinge with transport and mean debit
\[
 J_\Omega C^\circ+K_{\Omega\Omega}x+C_0K_{\Omega0}
     +\sum_{e\in E'}K_{\Omega e}\,y_e
\]
has counting-norm difference \(O_\eta(1)\) from \(B_\eta\). In this formula the bulk coefficients are positive for sufficiently large \(T\). Indeed \(y_e=C_e-2(PD)_e-(HC_E)_e-\|C^\circ\|_1/n\); the error from \(C_e\) is \(O(T^{1/4})\) whereas \(C_e\gg T^{3/4}\). The height and ratio cuts change the transport by \(o(T^{1/4})\) in the hinge comparison at their respective admissible cutoffs. They change each bulk coefficient by \(O(\mu\|x-C^\circ\|_1)\) for the height cut and \(O(\|x-C^\circ\|)\) for the ratio cut, so the positive sign persists.

## Finite replay

The [checker](../../research/paley-delayed-schur-simple-paths-check.py) compares the exact Schur solve with depths one through four on the original charged source. On small deleted sets it independently enumerates the paths. The endpoint identity and enumeration had maximum absolute residuals below \(3.5\cdot10^{-13}\) and \(2.6\cdot10^{-17}\) on six primes through \(1000033\) and both orientations of three squares. The finite cap is \(m A/\sqrt T\) with the row-sum and receiver-disjointness checks applied directly. At \(12553\) with \(A=0.3\), the eliminated set had five sites and the smallest nonmarked Jacobi coefficient was about \(2.567\). The four-path pure-Jacobi hinge differed from the exact capped hinge by about \(0.645\) in norm on that aggressive finite cut. At \(1000033\) with \(A=1\) the norm difference was about \(0.00374\). The tighter finite choice \(A=0.05\) at \(1000033\) fails the sufficient row-sum check. These are floating-point diagnostics at the stated finite caps.

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-schur-simple-paths-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-schur-simple-paths-check.py \
  --cap 0.3 --primes 12553
~~~
