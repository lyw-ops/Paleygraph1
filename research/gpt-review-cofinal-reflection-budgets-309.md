## Independent outline before reading the candidate

For cofinal completion I need an orthogonal decomposition of the entire real coordinate space, with the constant vector accounted for exactly once. On its orthogonal complement the proposed matrix must be a self-adjoint involution. I will count positive and negative directions with multiplicities and bound actual coordinate entries, including cross-block terms, at the stated constant. A compression or a numerical eigensystem alone cannot establish these properties.

For the stepwise-to-terminal limit I will derive the cold and warm recurrences from zero, with the mark, floor and switching indices fixed by the original iteration. A limiting scalar or differential equation needs a stability estimate on the growing time interval in step units. Local errors must stay negligible after propagation to the endpoint and to the accumulated hinge. I will check startup, any active-set transition, persistence, and the effect of discarded reservoir directions in the norms actually used.

For true damped complementarity I will check primal and dual feasibility and coordinatewise slackness, as well as uniqueness on the relevant space. The comparison must control the actual optimizer and the entire off-root negative part, including multiplicity factors. The two budgets must hold along the same sequence, with a big-O bound for the squared distance W and a little-o bound for off-root squared mass, both relative to sqrt(T).

For the original credited mass I will restore the endpoint, early contribution, warm contribution, and positive-part threshold with theta = eta(b-a)/sqrt(n). I will track dimensions, the scaling of T and a, the order of limits, and the quantifiers on eta and gamma. A positive liminf must come from a strict margin at fixed parameters with all accumulated errors controlled. Such a calculation for an abstract family can test a proposed proof from shared hypotheses while leaving the true finite-field windows open.

## Inputs and finite replay

The five mission sources and the five separately frozen inputs match their ten supplied SHA-256 values. The coordinator record at the named path was absent from this scratch, so its advertised digest is provenance from the export. The mathematical question and parameters are present in the export itself. R308 gives the sign of the true soft optimizer and the inclusive cold endpoint. R227, R220 and the opening of the late-window block text fix the credit conventions. R307 concerns a different width. The following calculation uses \(h=b=4T\) throughout.

I ran the local frozen script with the authorized interpreter, with single-thread BLAS, from this scratch.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  /Users/lyuyuwei/Paley/.venv/bin/python -B \
  coordination/drafts/round-308-one-sided-endpoint/cofinal-reflection/quotient.py \
  64 256 1024 4096 16384 65536 > paley-309-cofinal-review-replay.jsonl
~~~

The command exited 0. A byte comparison with the archived JSONL exited 0, with six newline-terminated output rows and SHA-256 \(\texttt{9744c4f5b45eb3f3299748003d0404c766723b4f8ce4b58550ee791f5b86071c}\). The sizes and time horizons in the matching rows are

| \(m\) | \(n\) | \(T\) | \(b\) |
|---:|---:|---:|---:|
| 64 | 4,098 | 17 | 68 |
| 256 | 65,538 | 41 | 164 |
| 1,024 | 1,048,578 | 102 | 408 |
| 4,096 | 16,777,218 | 257 | 1,028 |
| 16,384 | 268,435,458 | 646 | 2,584 |
| 65,536 | 4,294,967,298 | 1,626 | 6,504 |

The implementation uses normalized group indicators, a change of basis on the last two rows, a plane rotation and two matrix exponentials. The code averages each orbital step but iterates the unaveraged damped contraction for its approximate fixed point. Its early stopping test uses successive binary64 iterates. The replay establishes reproducibility of these six five-dimensional calculations. The following full-space construction and limits are analytic.

## Full-space completion

Write \(M=4m,\ r=(m-8)/2,\ N_+=rm,\ N_-=rm+1,\ N=N_++N_-\). Work in the real counting inner product. A group coordinate is the physical value times the square root of the group size. Put \(c_\pm=\sqrt{N_\pm/N}\). In the two normalized reservoir indicators, \(e=(c_+,c_-),\ g=(c_-,-c_+)\). Thus \(g\) has exactly zero physical sum, including the extra site, and unit norm. The normalized full mean in coordinates \((0,1,2,e,g)\) is
\[
 j=(d_0,\delta,\delta,\rho,0),\quad d_0=n^{-1/2},\quad
 \delta=\sqrt{M/n},\quad \rho=\sqrt{N/n}.
\]
Let \(\ell=(d_0,\delta,\delta)\). The rotation taking \(e\) to \(j\) fixes \(g\) and acts on the first three coordinates and \(e\) by
\[
 U=\begin{pmatrix}I-\ell\ell^{\mathsf T}/(1+\rho)&\ell\\
                  -\ell^{\mathsf T}&\rho\end{pmatrix}.
\]
In particular it is orthogonal since \(|\ell|^2=1-\rho^2\). \(V=\exp(\delta D)\exp(E/b)\) is orthogonal and fixes \(e\). Conjugation of the root/difference swap, active signs \((+,-)\) and zero mean defines \(K_c\) with kernel \(\mathbb Rj\), two signs each, and square \(I-jj^{\mathsf T}\) on the coarse five-space.

The rest of the decomposition can be checked before defining any swaps. Inside the array let \(B\) consist of rows of zero sum in each base group. Let \(C\) consist of rows constant within base groups, zero on the mark and extra site, whose base-group coefficients sum to zero separately on each active set and each reservoir. These coefficients are in the normalized base-group indicators. Define
\[
 u=\frac{e_{\rm extra}-\mathbf1_{\rm res,-}/N_-}{\sqrt{1-1/N_-}}.
\]
Its sum on the entire negative reservoir is zero. Its restriction to the negative array reservoir is constant. Hence \(u\) is orthogonal to the coarse space, to \(B\) by within-base centering, and to \(C\) by the negative array contrast sum. \(C\) is likewise orthogonal to \(B\) and the coarse space. Their dimensions account for every coordinate,
\[
 5+[m(m-1)+1]+[2(r-1)+6]=m^2+2 .
\]

On \(B\), the initial symmetric tensor \(H\otimes L\) has square the identity. On the whole array \(L^2=I-\mathbf1\mathbf1^{\mathsf T}/m\) by its zero frequency and its other frequency signs. For \(Q(x)=\sum_j x_{2j-1}x_{2j}\) over \(\mathbb F_2\), the two-bit transform sum is \(2(-1)^{ab}\) at frequency \((a,b)\). Multiplying the factors gives the exact entry
\[
 L_{xy}=\big(\sqrt m\,(-1)^{Q(x+y)}-1\big)/m .
\]
The tensor entries have magnitude at most \(m^{-1}+m^{-3/2}\). Its trace is zero since \(\operatorname{tr} H=m^{-1/2}\sum_x(-1)^{x\cdot x}=0\), and the tensor vanishes on base means. Its two multiplicities on \(B\) are \(m(m-1)/2\). A unit \(+1\) eigenvector \(v\) is the tensor of \(m^{-1/2}(-1)^{Q(x)}\) and a normalized character of nonzero frequency with \(Q=0\) (a coordinate vector suffices). It has magnitude \(1/m\) throughout the array and zero sum in every base group.

On \(B\oplus\mathbb Ru\) add \(uv^{\mathsf T}+vu^{\mathsf T}-vv^{\mathsf T}\) to the original tensor extended by zero. The plane \((u,v)\) now carries a swap, and \(B\cap v^\perp\) keeps its action. The enlarged block is invariant, symmetric and involutive, with the same positive count and one more negative sign. The array part of \(u\) has entries \(O(N_-^{-1})\), and \(u_{\rm extra}=\sqrt{1-1/N_-}\). The correction has array entries \(O(m^{-2})\), extra–array entries of magnitude at most \(1/m\), and zero extra diagonal and root row.

For the two reservoir parts of \(C\), assign zero to the constant frequency. As \(r\equiv0\bmod4\) for \(k\ge2\), \(L_0=r/2-1\) inverse pairs remain besides the half-turn, and \(L_0\) is odd. For desired trace \(\sigma=\pm1\), choose pair signs \(\epsilon_j\) whose unweighted sum is \(\sigma\) and half-turn sign \(-\sigma\). The group-level matrix has kernel entries at displacement \(x\)
\[
 r^{-1}\left(2\sum_{j=1}^{L_0}\epsilon_j\cos(2\pi jx/r)-\sigma(-1)^x\right).
\]
It is real symmetric, kills the exact reservoir base mean, squares to the centered projection, and has trace \(2\sigma-\sigma=\sigma\). For independent fair signs the prescribed sum has probability \(\asymp r^{-1/2}\) by the binomial coefficient. For fixed \(x\), the exponential moment bound \(\prod_j\cosh(2t\cos(2\pi jx/r))\le\exp(2L_0t^2)\) gives tail at most \(2\exp[-y^2/(8L_0)]\) at \(y\). With \(y=5\sqrt{r\log r}\), even the union over all \(r\) displacements has probability \(o(r^{-1/2})\). Thus both trace choices have realizations with maximum entry \(O(\sqrt{\log r/r})\).

Choose traces \(+1,-1\) on the two reservoirs. Their combined contrast dimension is \(2r-2\) with \(r-1\) of either sign. Real Fourier eigenvectors (normalized sine, cosine, or half-turn) have maximum magnitude at most \(\sqrt{2/r}\). Select three orthogonal modes of each sign and pair the six with an orthonormal basis of the active contrast space. Replace each selected eigenline and its zero active partner by a symmetric swap. The six planes now supply six signs of either type, the unused reservoir modes supply \(r-4\) of each. All six swaps stay within \(C\). In particular neither individual swapped eigenline nor the active contrast subspace alone needs to be invariant. Removing the old six projectors costs \(O(1/r)\) per group entry and the cross terms cost \(O(r^{-1/2})\). Lifting to array sites divides all entries by \(m\), giving \(o(1/m)\). The reservoir means remain killed by this noise even when the negative extra site is included. The final block on \(C\) has trace zero and dimension \(m-4\).

Adding the sign counts gives \(2+m(m-1)/2+(m-4)/2=m^2/2\) positive and \(m^2/2+1\) negative. Orthogonality and the sole mean kernel give \(K=K^{\mathsf T}\), \(K\mathbf1=0\), \(K^2=I-J\), and ranks \(n/2-1,n/2\) for \(P_\pm=(I-J\pm K)/2\).

For the entry cap, the coarse contribution between any two nonroot groups \(i,j\) is bounded by \(1/\sqrt{N_iN_j}\), where \(N_i,N_j\) here denote their full group sizes. Thus the total array–array bound is \((5/4+o(1))/m\). Coarse extra–array entries are \(O((N_-M)^{-1/2})\) or smaller, and the coarse extra diagonal is \(O(N_-^{-1})\). For the remaining root row, put \(B_c=VK^0V^{\mathsf T}\), \(d=(1+p,-1-q_0)\). Exactly \(B_c e_0=\exp(\delta D)g=g+\delta d+O(\delta^2)\), with zero root component. Here \(d\) is embedded in the two actives. Also \(U^{\mathsf T}e_0=e_0+d_0e-d_0\ell/(1+\rho)\) and \(B_ce=0\). The active components of \(K_ce_0\) are \(\delta d+o(\delta)\), while its root component is \(O(d_0\delta)\) by the explicit rotation. Its \(g\) coefficient is \(1+o(1)\) and its \(e\) coefficient is \(o(1)\). The two physical reservoir entries contributed by \(g\) have magnitudes \(\sqrt{N_-/N_+}/\sqrt N,\ \sqrt{N_+/N_-}/\sqrt N\). This gives \((1+o(1))/m\) for root–reservoir (including the extra site) and \((1.2+o(1))/m\) for root–active. All bounds are uniform in the sites. Since \(m\sqrt{2n+1}/n\to\sqrt2>5/4\), the literal required inequality holds for every sufficiently large \(m=4^k\).

## Zero-start dynamics and the actual optimizer

For normalized group coordinates \(\xi_i\), the exact grouped activation at floor \(\tau\in\{0,1/T\}\) is
\[
 f_\tau(\xi)_0=\sqrt{\xi_0^2+4},\qquad
 f_\tau(\xi)_i=\sqrt{\xi_i^2+4N_i\tau/n}\quad(i\ne0).
\]
These formulas are in the five **indicator** coordinates, before passing to \(e,g\). They follow by lifting a physical value \(\xi_i/\sqrt{N_i}\), activating, and projecting back. The full activation preserves the coarse space. Both orbits start at zero and use \(F_\tau(\xi)=(\xi+K_c f_\tau(\xi))/2\). Denote the cold one by \(z_s\), the warm one by \(y_s\). They are centered. In physical coordinates the first cold step is \(Ke_0\). The first warm step is exactly \((1-1/\sqrt{nT})Ke_0\), since the initial warm activation is a constant vector plus a root increment. The nonroot floor is present from step zero, including before the credit window.

Take \(t=1/(2b)\), \(\alpha=(1-t)/(1+t)=(2b-1)/(2b+1)\), \(c=1/(2b-1)\). The true cold fixed point is the unique solution \(w=\alpha K f_0(w)\), since \(f_0\) is 1-Lipschitz in counting norm and \(\|K\|=1\). Iteration from zero stays in the coarse space, hence so does the full fixed point. Equivalently \(F_0(w)=(1+c)w\). For an explicit optimizer identification in physical coordinates, let
\[
 X=(f_0(w)-w)/2,\qquad D_*=(f_0(w)+w)/2.
\]
These rows are nonnegative with \(X_0D_{*,0}=1\) and \(X_iD_{*,i}=0\) off root. They have the same mean. Projection of the fixed equation on the two signs gives \(D_*=(J+tP_-+t^{-1}P_+)X\). Thus \(x=X/X_0\) is feasible for the root-one nonnegative quadratic with this positive-definite matrix, and its half-gradient \(D_*/X_0\) is nonnegative and complementary in the bulk. These first-order conditions suffice by convexity. Strict convexity gives uniqueness. If its cost is \(M_* = 1/X_0^2\), the true same-side \(w\) is precisely \((D_*/X_0-x)/\sqrt{M_*}\). This fixes the sign for the off-root negative budget.

## Uniform fast coordinates and the active recurrence

Use a tilde for coordinates after \(U^{\mathsf T}\), first expressing the two reservoirs in the \(e,g\) basis. Put \(s_m=\delta b,\ B_m=1+s_m,\ \epsilon_m=m^{-1/3}\). The ceiling in \(T\) gives
\[
 T\sim m^{2/3},\quad b\sim4m^{2/3},\quad
 \delta\sim 2m^{-1/2},\quad s_m\sim8m^{1/6},\quad
 (\delta+1/b)B_m+T^{-1/2}=O(\epsilon_m).
\]
All error constants below are independent of time, floor and \(m\) for sufficiently large \(m\).

First compare with \(2g\), which \(U\) fixes. For a pure input \(Gg\), the physical cold reservoir activation in normalized indicators is \(|G|(c_-,c_+)\), with **exact** mean and difference
\[
 f_e=2c_+c_-|G|,\qquad f_g=(c_-^2-c_+^2)|G|=|G|/N.
\]
For a general reservoir state \(He+Gg\), the two input coordinates are \(c_+H+c_-G,\ c_-H-c_+G\). The corresponding warm squares acquire \(4N_\pm/(nT)\). The change from the pure cold activation has Euclidean norm at most \(|H|+2/\sqrt T\), by coordinatewise Lipschitz continuity and the norm of the added floor vector. At \(G=2,H=0\), both cold magnitudes are bounded away from zero so rationalizing the square roots improves the warm correction to \(O(1/T)\). As \(2c_+c_-=\sqrt{1-N^{-2}}\), the reservoir activation there is \(2e+O(N^{-1}+T^{-1})\). Its root activation is 2, and the active floor amplitudes are at most \(2\delta/\sqrt T\). Since \(\|U-I\|+\|V-I\|=O(\delta+1/b)\), the image under \(K_cf_\tau\) differs from \(2g\) by \(O(\delta)\). The telescoping comparison with \(2g\) under the nonexpansive \(F_\tau\) now gives \(\|\xi_s-2g\|\le2+Cs\delta\) for \(0\le s\le b\). The contraction at \(2g\) has defect \(O(\delta+1/b)\), so \(\|w-2g\|\le C(\delta+1/b)/(1-\alpha)=O(B_m)\). This derives the size bound before using any activity signs.

For any of these centered states \(\widetilde{\xi}_e=0\). The explicit \(U\) gives \(H=\xi_e=-\ell^{\mathsf T}\widetilde{\xi}_{0,1,2}=O(\delta B_m)\), \(G=\xi_g=\widetilde{\xi}_g\), and
\[
 |\xi_A-\widetilde{\xi}_A|=O(\delta^2 B_m),\qquad
 |\xi_0-\widetilde{\xi}_0|=O(d_0\delta B_m).
\]
The reservoir identities imply \(f_g=O(B_m/N+\delta B_m+T^{-1/2})=O(\epsilon_m)\) and \(f_e=|G|+O(\epsilon_m)\). Here and below an activation subscript \(e\) or \(g\) means its projection after computing the square roots in the indicator basis.

For the root and \(g\) output we can replace \(B_c U^{\mathsf T}f_\tau\) by \(K^0 f_\tau\) with error \(O((\delta+b^{-1})B_m)=O(\epsilon_m)\), since \(\|f_\tau\|=O(B_m)\). The rotated root recurrence is therefore \(\widetilde{\xi}_{0,s+1}=\widetilde{\xi}_{0,s}/2+O(\epsilon_m)\). Summing the geometric weights gives root \(O(\epsilon_m)\) uniformly from step zero. Now the root activation at either floor has value \(2+O(\epsilon_m^2)\). The rotated \(g\) recurrence is \(G_{s+1}=G_s/2+1+O(\epsilon_m)\), hence \(G_s=2(1-2^{-s})+O(\epsilon_m)\). At the fixed point the unaveraged equation first gives \(\widetilde w_0=O(\epsilon_m)\), then \(G_w=2+O(\epsilon_m)\), using \(1-\alpha=O(b^{-1})\). In particular the physical reservoirs have opposite signs for every orbital step \(s\ge1\) through \(b\), and at stationarity. Their total squared norm is \(H^2+G^2=O(1)\).

Write \(S=\operatorname{diag}(1,-1)\), \(p=1/5,\ q_0=3/40,\ \lambda=1/4,\ d=(1+p,-1-q_0)\) and \(A=SES\), with \(A_{12}=\lambda,\ A_{21}=-\lambda\). For \(\widehat f=U^{\mathsf T}f_\tau\), multiplication by the explicit rotation gives
\[
 \widehat f_A=|\widetilde\xi_A|-\delta |G|\mathbf1
                  +O(\delta\epsilon_m),\quad
 \widehat f_0=2+O(\epsilon_m),\quad \widehat f_g=O(\epsilon_m).
\]
In detail the errors in the first formula come from the physical-coordinate change \(O(\delta^2B_m)\), smoothing \(O(\delta/\sqrt T)\), replacing \(f_e\) by \(|G|\) at cost \(O(\delta\epsilon_m)\), and the rank-one part of \(U^{\mathsf T}\) at cost \(O(\delta^2B_m)\). The remaining component \(\widehat f_e\) is killed exactly by \(B_c\).

For the active output, Taylor expansion of the bounded, fixed-size skew matrices gives
\[
 (B_c)_{AA}=S+2ES/b+O(\delta^2+\delta/b+b^{-2}),\quad
 (B_c)_{A0}=\delta d+O(\delta^2),\quad (B_c)_{Ag}=O(\delta).
\]
Indeed \([E,S]=2ES\), the \(AA\) block of \([D,K^0]\) vanishes, and the exact root column before \(U\) is \(\exp(\delta D)g\). The \(g\) coupling vanishes at \(\delta=0\) for every \(b\). Crucially the first remainder, even multiplied by \(B_m\), is \(O(\delta\epsilon_m)\). Multiplying the blocks gives the rotated active component of \(K_cf_\tau\) as
\[
 S|\widetilde\xi_A|+2ES|\widetilde\xi_A|/b
       -\delta |G|S\mathbf1+2\delta d+O(\delta\epsilon_m).
\]
This estimate applies to the actual two orbits and \(w\). With \(u_s=S\widetilde\xi_{A,s}/s_m\), averaging with the old state and using \(Sd=(1+p,1+q_0)\) yields
\[
 u_{s+1}=(u_s)_+ + b^{-1}\{A|u_s|+(p,q_0)+2^{-s}\mathbf1\}
                        +O(\epsilon_m/b).                         \tag{1}
\]
The positive and absolute parts are coordinatewise. The \(2^{-s}\) comes from \(1-|G_s|/2\). Its sum after division by \(b\) is at most \(2/b\). The uniform remainder accumulates to \(O(\epsilon_m)\) before stability propagation. Keeping this transient gives the correct nonzero first step even when both active coordinates start at zero.

## Continuous limit, onset and persistence

On \(0\le v\le1\) solve \(\dot U_*=A U_*+(p,q_0)\) with \(U_*(0)=0\). The scalar solutions are
\[
 X(v)=\frac{p\sin(\lambda v)+q_0(1-\cos(\lambda v))}{\lambda},
 \qquad
 Y(v)=\frac{q_0\sin(\lambda v)-p(1-\cos(\lambda v))}{\lambda}.
\]
They follow by integrating the rotation \(\exp(vA)\). The first formula gives \(0\le X\le p+q_0\lambda/2=0.209375\). Thus \(\dot Y=q_0-\lambda X>0.022\), so \(Y\ge0\), and \(\dot X=p+\lambda Y>0\). Along this solution positive part and absolute value fix both coordinates. The autonomous update \(v\mapsto v_++(A|v|+(p,q_0))/b\) is \((1+\lambda/b)\)-Lipschitz since \(\|A\|=\lambda\). Its local defect on \(U_*(s/b)\) is at most \(C/b^2\) by Taylor's theorem. Starting at zero, iterating the error inequality from (1) gives
\[
 \max_{s\le b}\left|u_s-U_*(s/b)\right|
 \le e^\lambda C\big(b^{-1}+\epsilon_m\big)                     \tag{2}
\]
on both tracks. The physical actives scaled by \(s_m\) have the same error after restoring the sign \(S\).

Uniform convergence alone would allow an incorrect sign close to time zero. Instead, (2) bounds \(|u_{s,1}|\le0.21+o(1)\) throughout. In (1) the second drift is at least \(q_0-\lambda|u_{s,1}|+2^{-s}-C\epsilon_m>0.01\) for sufficiently large \(m\). The first drift is at least \(p-C\epsilon_m>0.1\). Induction from zero gives \(u_{s,1}\ge0.1s/b,\ u_{s,2}\ge0.01s/b\). Undoing \(U\) costs \(O(\delta^2 B_m)=O(\delta\epsilon_m)=o(\delta)\) in the normalized physical actives. Thus for both orbits the first active is positive and the second negative from \(s=1\); the latter has normalized depth at least \(c_2\delta s\) for every \(1\le s\le b\), for example \(c_2=0.005\) eventually. The drifts in (1) are bounded above as well, giving \(|u_s|=O(s/b)\). At the actual cold endpoint the normalized physical active pair is \(s_m(X(1)+o(1),-Y(1)+o(1))\); at the early cold time \(a\) its size is \(O(\delta a)\). The fast coordinates at both times are as above.

## Stationary complementarity and the two budgets

Use \(u=S\widetilde w_A/s_m\), bounded by the comparison at \(2g\). In the averaged fixed equation \(F_0(w)=(1+c)w\), the expansion leading to (1) has \(1-|G_w|/2=O(\epsilon_m)\). With \(u_-=\max(-u,0)\) this yields
\[
 bc\,u-bu_-=A|u|+(p,q_0)+O(\epsilon_m),\qquad
 bc=\frac{b}{2b-1}\longrightarrow\frac12.                         \tag{3}
\]
In particular \(bu_-\) is bounded. Along any subsequence with \(u\to U_0\), \(U_0\ge0\) and \(bu_-\to v=(I/2-A)U_0-(p,q_0)\ge0\). If \(U_{0,i}>0\), eventually \(u_i>0\) and \(v_i=0\). This gives coordinatewise complementarity. For two solutions \(U,V\), pairing \(U-V\) with their slack difference gives \(-U\cdot v_V - V\cdot v_U\le0\), whereas skew symmetry makes this pairing \(\|U-V\|^2/2\). Hence the solution is unique. Substitution gives
\[
 U_0=(2p,0),\qquad v=(0,2\lambda p-q_0)=(0,1/40).
\]
All subsequences give the same limit. The strict second slack even yields \(bu_2\to-1/40\). Thus the physical **normalized group** coordinates of the actual optimizer obey
\[
 w_1=(2p+o(1))s_m,\qquad w_2=(1/40+o(1))\delta .
\]
The sign reversal in the second formula comes from \(S_{22}=-1\), and the error of restoring physical group coordinates is \(o(\delta)\). The two positive active coordinates, the \(O(\epsilon_m)\) root and the bounded reservoirs account for all of \(w\).

Precisely,
\[
 \frac{s_m^2}{\sqrt T}=\frac{64mT^{3/2}}{m^2+2}\longrightarrow64 .
\]
It follows that \(W^2=\|w\|^2=((2p)^2+o(1))s_m^2\), hence \(W^2/\sqrt T\to10.24\) and \(W^2=o(T^{3/4})\). The negative reservoir has normalized coordinate \(c_-H-c_+G_w=-\sqrt2+o(1)\), and the positive one has coordinate \(c_+H+c_-G_w=\sqrt2+o(1)\). All other off-root groups are eventually positive. Consequently \(\|(w_{\rm bulk})_-\|^2=2+o(1)=o(\sqrt T)\). Normalized coordinates have already included the extra-site and all site multiplicities. These two statements concern the same fixed point at the same width. The first budget is genuinely of critical order, so the example supplies no obstruction under the stronger assumption \(W^2=o(\sqrt T)\).

## The original credited hinge

Write \(d_b=b-a,\ \theta=\eta d_b/\sqrt n\), with \(\eta>0\) fixed. In physical counting units the quantity under review on \(i\ne0\) is
\[
 R_i=\left[(-z_b(i))_+-|z_a(i)|
     -\sum_{a<s<b}\frac{\Phi_{1/T}(y_s)(i)+y_s(i)}2-\theta\right]_+ .
\]
The two endpoints are cold. The open summation interval uses the true warm orbit, including all its earlier evolution. Multiplying the formula by \(\sqrt M\) for a site in the second active group converts each term, including the outer positive part, to normalized group units. The threshold becomes \(\eta\delta d_b\) exactly.

The terminal group depth is \((Y(1)+o(1))s_m\) by (2). The absolute early endpoint is \(O(\delta a)=o(s_m)\). More precisely, after the sign induction above, summing the second row of (1) to \(a\) gives
\[
 \sqrt M\,|z_a(i)|
   =\delta\big[q_0 a+O(1+a^2/b+a\epsilon_m)\big]
   =(q_0+o(1))\delta a .
\]
Here \(\sum_{s<a}|u_{s,1}|=O(a^2/b)\), and the geometric startup has bounded sum. On the same group at warm step \(s\), write \(y=\sqrt M\, y_s(i)\) and \(F=\sqrt{y^2+4\delta^2/T}\). For the normalized factors \(A_\pm=(F\pm y)/2\), the exact product is \(\delta^2/T\), and \(A_-\ge -y\ge c_2\delta s\). Thus the **whole** warm credit for \(a<s<b\) is at most
\[
 \frac{\delta}{c_2 T}\sum_{a<s<b}\frac1s
       =O(\delta\log b/T)=o(s_m).
\]
No deletion of a late strip is needed. In particular for any terminal strip of length \(o(b)\), (2) and continuity at 1 give warm normalized depth \((Y(1)+o(1))s_m\) uniformly on the strip. At the specified threshold this gives \(y_s(i)\le-R_i/2\) throughout such a strip eventually, including the original late strip. The sign and the lower bound at all earlier positive times were proved separately.

Since \(d_b/b\to1\), the group hinge divided by \(s_m\) tends to \([Y(1)-\eta]_+\). At \(\eta=1/200\),
\[
 Y(1)=0.3\sin(1/4)-0.8(1-\cos(1/4))
      \simeq0.04935112514,\qquad Y(1)-\eta\simeq0.04435112514.
\]
Strict positivity also follows from \(\dot Y>0.022\) on \([0,1]\). The optimizer-to-hinge ratio at a site equals its ratio in normalized group units, hence is \(O(\delta/s_m)=O(1/b)\). Every one of the \(4m\) sites therefore satisfies the strict inequality \(|w_i|<\gamma R_i\) eventually for each fixed \(\gamma>0\). Summing the squares over this one group gives exactly its squared normalized hinge, with no remaining factor of \(4m\). It follows that
\[
 \liminf_{k\to\infty}
 \frac{\sum_{i\ne0:\ |w_i|<\gamma R_i}R_i^2}{\sqrt T}
 \ \ge\ 64\,[Y(1)-1/200]^2
 \ \simeq\ 0.1258894273>0 .
\]
This is a lower bound for the whole weak set and a limit for the displayed group's contribution. The same reasoning gives positivity for each fixed \(0<\eta<Y(1)\). The genuine-prime target quantifies over **every** fixed \(\eta>0\) along all qualifying primes. One fixed \(\eta=1/200\) suffices to defeat that universal implication from the abstract hypotheses.

## Verdict and componentwise audit scope

**Supported for the cofinal abstract family.** I found no failed estimate or identity requiring a correction to the stated scope. The inverse-pair parity, exact reservoir means, geometric startup and strict stationary slack are all needed to justify steps where an approximate normalization or an endpoint fit could give the wrong conclusion.

| Component | Audited conclusion |
|---|---|
| Full operator | The orthogonal blocks exhaust \(\mathbb R^n\). The constructed real symmetric operator has the prescribed kernel, square and exact sign ranks. The uniform entry estimate has strict margin below the required cap for sufficiently large \(m=4^k\). |
| Zero-start paths | Both actual floors have the same uniform active limit on \(0\le s\le b\). The second group turns negative on step 1 and stays negative through the true cold endpoint and throughout the warm credit window. |
| True damped optimizer | The full contraction selects the complementary optimizer at \(h=b\). At that width \(W^2/\sqrt T\to10.24\) and off-root squared negative mass tends to 2. |
| Credit and weak set | With the actual early and terminal endpoints, every warm credit term, and \(\eta=1/200\), the persistent second group alone supplies the stated positive scaled liminf for every fixed \(\gamma>0\). |
| Computation | Six archived binary64 quotient lines reproduce byte for byte. The code only builds the five-dimensional operator and approximately iterates its fixed point. The full-space and cofinal conclusions follow from the calculations above. |
| Arithmetic scope | This rules out deriving the weak-mass little-oh estimate from the stated reflection hypotheses, entry cap, ranks and simultaneous budgets alone. The array even has diagonal entries of both signs for large \(m\), since its tensor diagonals have both signs of magnitude \((1-o(1))/m\) and the other diagonal contributions are at most \((1/4+o(1))/m\). A circulant matrix has constant diagonal. The original finite-field symbol and its arithmetic restrictions supply additional hypotheses. The genuine-prime credited-window estimate, the genuine-square behavior of this weak set, and the prime theta limit remain unresolved by this audit. |
