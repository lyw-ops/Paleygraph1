# The opposite-sector pairing on disjoint spatial supports

In the static endpoint test one can separate the receiver from the output mask while retaining a fixed fraction of the critical positive pairing. After this separation, the small-coefficient sum equals a pairing from the positive Paley sector of the receiver to the negative sector of the capped displacement, up to \(o(\sqrt T)\). This removes all same-sector terms without assuming that the original receiver and output mask were disjoint. The deductions await independent review.

## A disjoint receiver and mask from the actual orbit

Use the [single-mask test](delayed-window-passage-static-relations.md#keeping-the-signed-displacement-in-one-pairing) with \(T=\lceil n^{1/3}\rceil\), \(R=T^{1/4}\), \(\ell=\log(2+T)\), \(a=\lfloor\sqrt T\rfloor\), \(r=b-1\), and \(D=V_r-V_a\). Work at critical energy \(\mathcal M=O(R^2)\), with a failure at some fixed \(\eta>0\). The robust receiver \(F\le B_\eta\) has \(\|F\|=O(R)\), \(\|F\|_\infty=O(T^{-1/4})\), and \(\|F\|_1=O(T)\). The output set \(E\) satisfies \(|E|/n=O(T^{-1/2})\), \(\sup_{i\in E}|D_i|=O(T^{-1/2})\), and
\[
-\langle KF,\mathbf1_E D\rangle\gg R^2.
\]
All mask cuts use the original positive-floor trajectory and its full credit.

Partition the spatial group into pairs \(\{x,-x\}\), including singletons at the fixed points. Put each pair independently into a set \(A\) with probability \(1/2\). Use \(f=\mathbf1_A F\) and the candidate mask \(M_0=E\cap A^c\). Then
\[
\mathbb E_A[-\langle Kf,\mathbf1_{M_0}D\rangle]
=-\tfrac14\sum_{\substack{y\in E,\,x\\y\notin\{x,-x\}}}
                      K_{yx}F_xD_y
=-\tfrac14\langle KF,\mathbf1_E D\rangle+O(n^{-1/2}R^2).
\]
For the error, use flatness of \(K\) and Cauchy–Schwarz on the two permutation relations. Thus there exists a choice with pairing \(\gg R^2\). Delete any sites from \(M_0\) where \((Kf)_iD_i\ge0\), obtaining \(M\subseteq E\). The pairing can only increase. The receiver and mask are even and satisfy
\[
\operatorname{supp} f\cap M=\varnothing,\qquad
-\langle Kf,\mathbf1_M D\rangle\gg R^2,\qquad
\|f\|\asymp R .
                                                               \tag{1}
\]
The lower norm bound follows by contraction of \(K\). The new receiver is a restriction of \(F\) and inherits its height cap and original debit. The mask uses the original low-height sites and the sign of \(Kf\) after the restriction.

## Passing the spatial cap through the spectral projections

Let \(M\) also denote the coordinate projection when used as an operator and let \(\rho_M=|M|/n\). Let \(D^\circ=D-D(0)e_0\) and \(d=D^\circ\mathbf1_{\{|D^\circ|\le H T^{-1/4}\}}\), with \(1\ll H=H_T=o(R^2)\). The cap leaves \(D\) unchanged on \(M\), since \(M\) excludes the mark and \(\sup_M|D|=O(T^{-1/2})\). Put \(u=D^\circ-d\), so \(Mu=0\).

On the full space \(P_\pm=(I-J\pm K)/2\). The endpoint velocity relation gives \(\|P_+D\|\ll T^{-1/8}\). Moreover,
\[
M P_+u=\tfrac12 M(Ku-Ju),\qquad
\|u\|_1\ll T^{3/4}/H .
\]
The [masked fourth-moment bound](delayed-window-passage-static-relations.md#capping-the-displacement-within-the-pairing) bounds \(MKu\) by \(O(R(\rho_M^{1/4}+H^{-1}))\), and \(\|MJu\|\le\sqrt{\rho_M}\|u\|\). The marked term \(D(0)P_+e_0\) costs \(O(\ell\sqrt{\rho_M})\) on the mask, using flatness and \(0\notin M\). Hence
\[
\|M P_+d\|
\ll T^{-1/8}+R(\rho_M^{1/4}+H^{-1})+\ell\sqrt{\rho_M}
=o(R).                                                        \tag{2}
\]

Write \(f_+=P_+ f\) and \(d_-=P_-d\). Using \(K=P_+-P_-\), \(Mf=0\), and \(Kf=2P_+f-f+Jf\), one gets the exact identity
\[
\langle Kf,MKd\rangle=
-2\langle f_+,M d_-\rangle+\langle Kf,M P_+d\rangle
-\langle Jf,M d_-\rangle .
\]
The last two terms are \(o(R^2)\) by (2) and \(\|f\|_1/\sqrt n=O(T^{-1/2})\). Let \(H_M=KMK-\rho_M(I-J)\). Its mean and diagonal cost \(O(\rho_M R^2)\), and its entries above \(\lambda=C\sqrt{\rho_M}p^{-1/4}\) cost \(O(H)\) by the [static coefficient count](delayed-window-passage-static-relations.md#which-ordered-pairs-can-still-contribute). The spatial cap changes the centered pairing in (1) by \(o(R^2)\). It follows that
\[
\boxed{\quad
\sum_{\substack{x\ne y\\ |H_M(x,y)|\le\lambda}}
             f_x H_M(x,y)d_y
=-2\langle f_+,M d_-\rangle+o(R^2)\gg R^2 .
\quad}                                                         \tag{3}
\]
Thus the kept small-coefficient sum can be studied entirely on two opposite Paley sectors. Any further spatial relation deletion proved at \(o(R^2)\) in the single-mask test is also permitted on the left of (3).

## Fourier differences and removable frequencies

Use the unitary Fourier transform \(\widehat h(k)=n^{-1/2}\sum_x h_x e^{-2\pi ikx/n}\) on \(\mathbb Z/n\mathbb Z\). Write \(\Gamma_\pm\) for the multiplier sign sets of \(K\) and \(\mu(h)=n^{-1}\sum_{x\in M}e^{-2\pi ihx/n}\). Then
\[
\langle f_+,M d_-\rangle
=\sum_{h\ne0}\mu(h)
    \sum_{\substack{k\in\Gamma_+\\k-h\in\Gamma_-}}
      \overline{\widehat f(k)}\,\widehat d(k-h).                  \tag{4}
\]
The zero mask frequency vanishes because the sector sets are disjoint. Each inner sum is \(O(R^2)\) by Cauchy–Schwarz. Thus any set of mask differences with total absolute \(\mu\)-weight \(o(1)\) can be removed at subcritical cost. This includes any \(o(1/\rho_M)\) prescribed differences, since \(|\mu(h)|\le\rho_M\).

One may also omit any \(o(T^{3/2})\) positive receiver frequencies and any \(o(\sqrt T)\) negative source frequencies. For the receiver, \(\|\widehat f\|_\infty\le\|f\|_1/\sqrt n=O(T^{-1/2})\) gives a removed norm \(o(R)\). For the source, let \(A_L=L^{-1}\sum_{s=a}^{a+L-1}V_s\), with \(1\le L\le\lceil R^2\rceil\). The early-average estimates give
\[
\|A_L\|_1/\sqrt n\ll 1+R/\sqrt L,\qquad
\|A_L-V_a\|\ll\sqrt L .
\]
The second bound uses same-orbit lag contraction from time zero and \(\|z_j\|=O(\sqrt j)\) from the one-step energy identity. The first uses the energy telescope and Jensen. The terminal normalized first norm is bounded. Uniformly over any set \(\Omega\) of \(m\) frequencies, \(1\le m\le R^2\),
\[
\|\mathbf1_\Omega\widehat D\|
\ll \sqrt L+\sqrt m(1+R/\sqrt L)
\ll R^{1/2}m^{1/4}
\]
by taking \(L=\lceil R\sqrt m\rceil\). Replacing \(D\) by \(d\) changes its Fourier coefficients by at most \(O((\ell+T^{3/4}/H)/\sqrt n)\) each, from the root and the first norm of \(u\). Thus removing \(o(R^2)\) negative frequencies from the capped source costs \(o(R)\) in norm. Each input frequency deletion changes (4) by \(o(R^2)\) because the mask is a contraction.

## The unrestricted sector operator has norm close to one half

Let \(S=|M|>0\), and write \(K_M=MKM\), \(J_M=MJM\) on the range of \(M\). For \(B=P_+MP_-\), cyclicity of the trace gives
\[
\begin{aligned}
\|B\|_{\mathrm F}^2
 &=\operatorname{tr}_{M}\big((MP_+M)(MP_-M)\big) \\
 &=\tfrac14\operatorname{tr}_{M}\big((I_M-J_M)^2-K_M^2\big)\\
 &=\tfrac14\big(S-2\rho_M+\rho_M^2-\|K_M\|_{\mathrm F}^2\big).
\end{aligned}
\]
The mixed terms cancel in the trace. Flatness gives \(\|K_M\|_{\mathrm F}^2=O(S\rho_M)\). On the other hand,
\[
\|B\|\le\|M-\tfrac12 I\|=\tfrac12
\]
by \(P_+P_-=0\), and \(\operatorname{rank} B\le S\). Counting its singular values with zeros up to \(S\), their total deficit from \(1/4\) in squared value is \(O(S\rho_M)\). For every fixed \(\varepsilon>0\), all but \(O_\varepsilon(S\rho_M)\) are therefore at least \(1/2-\varepsilon\). In particular \(\|B\|=1/2-O(\rho_M)\) for nonempty masks with \(\rho_M\to0\), including the actual masks in (1).

The same obstruction survives the permissible frequency deletions above. In (1), flatness gives \(\|Kf\|_\infty=O(T^{-1/2})\), and \(|D_i|=O(T^{-1/2})\) on the mask. Its critical pairing forces \(S\gg T^{3/2}\). Removing \(o(T^{3/2})\) positive and \(o(\sqrt T)\) negative frequencies changes \(B\) by a matrix of rank \(o(S)\). At least half of the original \(S\) singular values are at least \(1/2-O(\rho_M)\) by the deficit bound. Intersect their right singular subspace with the kernel of the change. This still contains a nonzero vector, so the new unrestricted norm is also \(1/2-O(\rho_M)\).

The remaining obligation is a prime-uniform bound on (4) for the restricted \(f\), capped displacement \(d\), and signed mask \(M\). The norm calculation rules out an \(o(1)\) operator estimate based on mask sparsity alone. The source and receiver restrictions in (3) remain available. This formulation is inside the first delayed tail. The separate nonzero-frequency Jacobi estimate after that tail remains open.

## Finite replay

The [checker](../../research/paley-delayed-passage-static-cross-sector-check.py) chooses disjoint supports using even coordinate partitions on the original positive-floor orbit. It checks the exact opposite-sector identity with its two correction terms, the full Fourier reconstruction and individual difference correlations, and the measured early-average bound on the largest source frequencies. Six primes through \(1000033\) and both orientations of two square orders passed. The maximum absolute residual among the sector and Fourier identities was below \(3\times10^{-17}\).

At \(p=1000033\), the original signed mask pairing was about \(0.00595275\), and the retained disjoint mask of \(34938\) sites gave about \(0.00164892\) before centering and capping. The capped two-pass pairing was about \(0.00155424\), with opposite-sector term \(0.00160285\). The second replay uses a smaller finite cap and checks the exact identity even when its correction affects the sign. The sampled partitions and all reported values are floating-point diagnostics.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-static-cross-sector-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-static-cross-sector-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --source-height .02 \
  --partitions 36 --primes 997 12553 100049
~~~
