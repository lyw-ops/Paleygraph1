# Additional complement observations from two overlapping subwindows

The favorable vector of the original delayed window can be tested on low-activation coordinates from two overlapping subwindows. The additional observation only charges the sites newly added to the original complement. The signed gap can become positive even when the two subwindows and the original window each have exact signed zero modes. The deductions await independent review.

## Pooling the three complements

Keep \(T,a,b,d,E,g_\sigma,D,P_\sigma\) and the original floor from the [absolute-height test](delayed-window-absolute-height-observation.md). Choose \(1\le \ell<d/2\), and denote the averages of \(A_{\sigma,t}\) over \([a,b-\ell)\) and \([a+\ell,b)\) by \(g_\sigma^{\rm front}\) and \(g_\sigma^{\rm back}\). Set \(h=\sqrt{\kappa/(Tn)}\) and for each sign set

\[
\begin{aligned}
C_0&=\{i\ne0:g_\sigma(i)<h\},\\
C&=C_0\cup\{i\ne0:g_\sigma^{\rm front}(i)<h\}
       \cup\{i\ne0:g_\sigma^{\rm back}(i)<h\},\\
N&=C\setminus C_0,\qquad
R_\sigma=\sum_{i\in N}(g_\sigma(i)-h)^2 .
\end{aligned}
\]

All sets depend on \(\sigma\); all cardinalities and norms use full spatial counting. The test vector is still \(x=P_\sigma g_\sigma\). For every even \(C\), the exact identity \(Q_C x=Q_C(g_\sigma+\sigma P_{-\sigma}D)\) follows from the endpoint telescope. Let \(\lambda_\sigma\) be the smallest eigenvalue of \(P_\sigma Q_C P_\sigma\) on the even favorable sector. If \(\lambda_\sigma>0\), then

\[
\|x\|^2\ll
\frac{\kappa/T+R_\sigma+E/T^2}{\lambda_\sigma}.
\tag{1}
\]

Indeed, on \(C\) split \(g_\sigma=\min(g_\sigma,h)+(g_\sigma-h)_+\). The first term has centered norm at most \(h\sqrt{|C|}/2\), by subtracting the constant \(h/2\). The second has squared norm \(R_\sigma\). The same argument applies when only a selected even subset of the added sites is used. With \(\lambda=\min_\sigma\lambda_\sigma\), if \(T^2\lambda\to\infty\) and \((\kappa/T+\sum_\sigma R_\sigma)/\lambda=o(\sqrt T)\), (1) and the favorable energy comparison give the first credited tail. Conversely, if along a subsequence \(E\ge c\sqrt T\) and \(T^{3/2}\lambda\to\infty\) with fixed \(\kappa\), then \(\sum_\sigma R_\sigma\gg \lambda E\) there.

For \(i\in N\), one of the two subwindow averages is below \(h\), so its difference from \(g_\sigma(i)\) bounds the excess \(g_\sigma(i)-h\). Each full-window average differs from its subwindow average by \(\ell/d\) times the difference of two averages, over the omitted endpoint and the subwindow. The activation \(A_{\sigma,t}\) is 1-Lipschitz as a function of \(z_t\), and nonexpansiveness gives \(\|z_t-z_s\|\le\|z_{|t-s|}\|\le\sqrt E\). Averaging this pairwise bound yields

\[
R_\sigma\le \|g_\sigma-g_\sigma^{\rm front}\|^2+
              \|g_\sigma-g_\sigma^{\rm back}\|^2
\le 2(\ell/d)^2 E.
\tag{2}
\]

For example, at fixed \(\kappa\) and \(\ell=O(T^{1/4})\), the condition \(T^{3/2}\lambda\to\infty\) suffices without a separate estimate for \(R_\sigma\). Equation (1) permits longer lags when the measured excess has an adequately small uniform bound.

## Using the added observations only on the near-zero space

When \(C_0\ne\varnothing\), let \(L=Q_C-Q_{C_0}\). The centered spaces are nested, so \(L\) is an orthogonal projection and is orthogonal to \(Q_{C_0}\). For any real even row \(f\), writing \(\mu_0=\overline f_{C_0}\) gives the exact incremental variance

\[
\|Lf\|^2=\sum_{i\in N}(f_i-\mu_0)^2-
           \frac{1}{|C|}\left(\sum_{i\in N}(f_i-\mu_0)\right)^2.
\tag{3}
\]

To see this, first subtract \(\mu_0\) over \(C\), then subtract the remaining mean over \(C\). For \(f=g_\sigma\), we have \(0\le\mu_0\le h\) and \(g_\sigma\ge h\) on \(N\). Consequently, using \(x=g_\sigma-Jg_\sigma+\sigma P_{-\sigma}D\) again,

\[
\|Lx\|^2\ll h^2|N|+R_\sigma+E/T^2,\qquad
\|Q_{C_0}x\|^2\ll \kappa/T+E/T^2.
\tag{4}
\]

The floor charge for the added rows is proportional to \(|N|\), even when the old complement is dense. On the exact old kernel, \(f\) is constant on \(C_0\). Equation (3) then shows that a vector survives in the pooled kernel precisely when it has that same constant value at every site in \(N\). Each added inversion orbit can remove at most one old null direction.

There is also a weighted estimate for the entire near-zero space, including positive old eigenvalues below a cutoff. On the favorable space put \(A=P_\sigma Q_{C_0}P_\sigma\) and \(B=P_\sigma L P_\sigma\). With \(\lambda_0=T^{-2+\delta}\) for \(0<\delta<1\), let \(\mathcal V_{\rm lo}\) be the spectral space of \(A\) below \(\lambda_0\) and \(\mathcal V_{\rm hi}\) its orthogonal complement. For \(w>0\) define

\[
G_\sigma(w)=
\inf_{\substack{u\in\mathcal V_{\rm lo},\,\|u\|=1\\ v\in\mathcal V_{\rm hi}}}
\langle u+v,(wA+B)(u+v)\rangle.
\]

Equivalently \(G_\sigma(w)\) is the smallest eigenvalue of the Schur complement in \(wA+B\) after eliminating the block on \(\mathcal V_{\rm hi}\), which is at least \(w\lambda_0 I\) on that space. With no near-zero space the next estimate is unnecessary. If \(G_\sigma(w)>0\), (4) gives

\[
\|\Pi_{\rm lo}x\|^2
\ll\frac{w\kappa/T+\kappa|N|/(Tn)+R_\sigma+(1+w)E/T^2}{G_\sigma(w)}.
\tag{5}
\]

In fact take \(u,v\) to be the two projections of \(x\), normalized by \(\|u\|\). A weight \(w<1\) permits the data on the old complement to be charged less when the added set is small. The Schur complement accounts for cancellation by the other old modes. When \(\delta<1-\epsilon\), (5) can replace the near-zero sum in the [three-range criterion](delayed-window-absolute-height-observation.md#how-the-actual-low-modes-are-excited). In particular this is sufficient if the intermediate reciprocal terms there are \(o(\sqrt T)\) and the field-dependent right side of (5), summed over signs, is \(o(\sqrt T)+o(E)\). The needed prime-uniform gap and migration estimates remain open.

The Schur complement can be formed by an inverse on the added observation space. Let \(R_j=L|_{\mathcal V_j}\) and \(A_j=A|_{\mathcal V_j}\) for \(j\) equal to \(\mathrm{lo}\) or \(\mathrm{hi}\). For fixed \(u\), minimize \(w\langle v,A_{\rm hi}v\rangle+\|R_{\rm lo}u+R_{\rm hi}v\|^2\) over \(v\). The normal equations give the Schur complement as

\[
w A_{\rm lo}
+R_{\rm lo}^*
 \big(I+w^{-1}R_{\rm hi}A_{\rm hi}^{-1}R_{\rm hi}^*\big)^{-1}
R_{\rm lo}.
\tag{6}
\]

In particular the gain depends on how strongly the other modes can reproduce the new measurements. With \(K_{\rm new}=R_{\rm hi}A_{\rm hi}^{-1}R_{\rm hi}^*\), the inverse appearing here tends to the projection onto \(\ker K_{\rm new}\) as \(w\downarrow0\) for each fixed field. Directions in \(\operatorname{ran}K_{\rm new}\) lose their gain in this limit. Thus reducing \(w\) in (5) requires controlling the corresponding change in \(G_\sigma(w)\).

There is a rank limit on this weighted test. Let \(r=\operatorname{rank}R_{\rm lo}\), and order the old observation eigenvalues \(\lambda_j\) increasingly. If \(r<\dim\mathcal V_{\rm lo}\), the span of the first \(r+1\) old eigenvectors contains a unit \(u\in\ker R_{\rm lo}\). Using \(v=0\) in the infimum gives \(G_\sigma(w)\le w\lambda_{r+1}\). In particular when \(0<\delta<1/2\), a rank-deficient added observation cannot make the full right side of (5) small enough at fixed \(\kappa\) using its old floor charge \(w\kappa/T\). The ratio of this charge to \(G_\sigma(w)\) is at least \(\kappa/(T\lambda_{r+1})>\kappa T^{1-\delta}\) whenever the gain is positive.

In this case the added data still determine the observable part of the old near-zero projection. Let \(\mathcal U=\mathcal V_{\rm lo}\ominus\ker R_{\rm lo}\) and \(f=g_\sigma+\sigma P_{-\sigma}D\). In the old orthonormal observation eigenbasis \(v_j\), set \(q_j=Q_{C_0}v_j/\sqrt{\lambda_j}\) for \(\lambda_j>0\). Then

\[
\Pi_{\mathcal U}x
=R_{\rm lo}^{\dagger}\!\left[
  L f-
  \sum_{\lambda_j\ge\lambda_0}
  \frac{\langle q_j,f\rangle}{\sqrt{\lambda_j}}\,L v_j
\right].
\tag{7}
\]

Here the pseudoinverse inverts \(R_{\rm lo}\) on \(\mathcal U\). The bracket is \(R_{\rm lo}\Pi_{\rm lo}x\) by the old coefficient identity. Thus it is possible to retain the actual intermediate and high coefficients in this subtraction, and the remaining low component requiring a separate bound lies in \(\ker R_{\rm lo}\). Lifting old exact zeros alone does not guarantee that the near-zero interval has enough independent new measurements.

## Outward finite checks

The [checker](../../research/paley-delayed-pooled-complement-check.py) constructs the three actual averages and their supports in Arb. It bounds \(TR_\sigma\) outward and uses the signed even compression certificate to lower-bound the pooled observation gap.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-pooled-complement-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-pooled-complement-check.py \
  --primes 97 --square-roots --kappa 8 --lag sqrt --denominator 20
```

With \(\kappa=1\) and \(\ell=T\), the following pooled gaps exceed \(1/(100000T)\). The nullity lower bounds refer in order to the original, front, and back complements. Site counts in this table count inversion orbits.

| Prime | Sign | Individual nullity lower bounds | Added orbits | Outward upper bound for \(TR_\sigma\) |
| ---: | :---: | :--- | ---: | ---: |
| 1597 | \(-\) | \(2,4,1\) | 5 | \(0.000318503\) |
| 8209 | \(+\) | \(12,12,0\) | 21 | \(0.000434498\) |
| 8209 | \(-\) | \(21,21,8\) | 27 | \(0.000612596\) |

At \(p=97\), \(\kappa=8\) and \(\ell=\lfloor\sqrt T\rfloor\), the pooled gaps on both sides exceed \(1/(20T)\). The minus side adds one orbit with \(TR_-\le0.000156629\). The plus sides at \(19^2\) and \(31^2\) retain exact subgroup-annihilator zero witnesses of orders 18 and 30 even after pooling. These results certify finite geometry and excesses on the exact orbits.
