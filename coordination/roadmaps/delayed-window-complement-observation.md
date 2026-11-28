# Complement observation on the instantaneous supports

For the [instantaneous gap test](delayed-window-instantaneous-gap-recursion.md), the full signed compression gap is exactly the least complement variance of a favorable vector, after removing the local mean. The nonnegative test adds a one-sided cost on the support. On small families of compatible multiplicative cosets, the actual opposite activation supplies a quantitative lower bound on the complement variance. The deductions await independent review.

## Exact complement formulas

Keep the original positive-floor trajectory and the even instantaneous support \(S=S_{\sigma,t}^*\), including the mark. Let \(C=S^c\), and assume the support is proper and both even spaces in the comparison are nonzero. Let \(V_\sigma=\operatorname{ran}P_\sigma\) in the real even state space, and let \(\mathscr U=\{Hu:u\text{ even},\operatorname{supp}u\subset S\}\). Inside the even mean-zero space, \(\mathscr U^\perp\) consists of rows supported on \(C\) that sum to zero. Write

\[
\mathcal O_C(v)=\sum_{i\in C}|v_i-\bar v_C|^2=\min_{c\in\mathbb R}\sum_{i\in C}|v_i-c|^2\qquad(v\text{ real}).
\]

The signed even gap is \(1-\|P_\sigma\Pi_{\mathscr U}\|^2\). The adjoint has the same norm, so equivalently it is \(\inf_{v\in V_\sigma,\|v\|=1}\mathcal O_C(v)\). No normalization by \(|C|\) is used in \(\mathcal O_C\).

For the nonnegative even gap replace \(\mathscr U\) by the cone \(\mathscr U_+=\{Hu:u\ge0,\ u\text{ even},\ \operatorname{supp}u\subset S\}\). Taking the supremum of \(\langle u,v\rangle\) over unit directions in the cone and in \(V_\sigma\), in either order, gives

\[
\gamma^{\rm ev}_\sigma(S)=\inf_{v\in V_\sigma,\,\|v\|=1}\operatorname{dist}(v,\mathscr U_+)^2
=\inf_{v\in V_\sigma,\,\|v\|=1}\min_{c\in\mathbb R}
  \left(\sum_{i\in C}(v_i-c)^2+\sum_{i\in S}(v_i-c)_-^2\right).
\tag{1}
\]

Indeed the distance squared to the cone is one minus the maximum squared positive inner product with its unit directions, by minimizing over the radial scale. In the last formula use \(\|v-Hu\|^2=\min_c\|v-u-c\mathbf1\|^2\), and for each \(c\) minimize over \(u_i\ge0\) on \(S\), obtaining \(u_i=(v_i-c)_+\). The optimizer in \(c\) has \(c=-\sum_i u_i/n\le0\). The pointwise choice preserves evenness. Thus the signed observation is a sufficient lower test for the nonnegative gap.

## The opposite row as a sampling weight

Let \(D\le Q\) be a positional subgroup of order \(d\), with \(s(x)=\sigma\) on \(D\setminus\{1\}\), and write \(m=n/d\). Choose distinct cosets \(x_0D,\ldots,x_{k-1}D\), where \(x_0=1\), and assume every ratio coset \((x_j/x_l)D\) with \(j\ne l\) has sign \(\sigma\). In particular the union of the bands lies in the favorable sector after excluding \(1\). This condition can be checked directly on the integer signs. All these statements also apply to complex favorable vectors supported on the bands, with complex \(c\) in the variance.

Use the actual opposite activation \(a=A_{-\sigma,t}\) and its mass \(g=\sum_i a_i/\sqrt n\). Its forbidden projection satisfies \(\|P_\sigma a\|\le\|v_t\|\), with \(v_t=z_{t+1}-z_t\). Set

\[
\rho=\frac{\sqrt d\,\|v_t\|+\sqrt{\tau/\kappa_r}+(d/\sqrt n)a_0}{g},\qquad
Q_* =\max_B\sum_{i\in C\cap B} a_i^2 ,
\]

where \(B\) runs over the frequency cosets of \(D^\perp\), and the support ratio is \(\kappa_r\). Assume \(k\rho\le1/2\).

The indicator of a coset \(B\) lies in the constant and favorable positional spaces. Therefore \(\sum_{i\in B} a_i\) differs from \(mg/\sqrt n\) by at most \(\sqrt m\|v_t\|\). The modulation \(i(x_j/x_l)\mathbf1_B(i)\) with \(j\ne l\) is mean zero and lies in the favorable sector, so its pairing with \(a\) is at most \(\sqrt m\|v_t\|\). These assertions follow from character orthogonality on \(D^\perp\); inversion of a positional band leaves its sign unchanged. On \(S\setminus\{0\}\), the reciprocal floor and the defining ratio give \(a_i\le\sqrt{\tau/(\kappa_r n)}\). Removing the part of \(B\) outside \(C\) thus costs at most \(m\sqrt{\tau/(\kappa_r n)}+a_0\) in either type of sum.

Put \(M_*=mg/\sqrt n\). The weighted Gram matrix on \(C\cap B\) for the harmonics \(i(x_j)\), with weight \(a_i\), has diagonal at least \((1-\rho)M_*\) and off-diagonals at most \(\rho M_*\) in magnitude. It therefore has smallest eigenvalue at least \(M_*/2\). If \(v\) has Fourier support in the prescribed bands, then on each \(B\) the function \(v-c\) is a linear combination of these \(k\) harmonics with coefficient vector \(b_B\), since the Fourier frequencies in \(D\) are constant there. Pairing \(v-c\) against each weighted harmonic and using Cauchy–Schwarz gives

\[
\tfrac14 M_*^2\|b_B\|^2
\le k Q_*\sum_{i\in C\cap B}|v_i-c|^2 .
\]

The same harmonics are orthogonal on the whole coset, with squared norm \(m\). Summing and using \(\|v-c\mathbf1\|\ge\|v\|\) for mean-zero \(v\), we obtain

\[
\boxed{\qquad \mathcal O_C(v)\ \ge\ \frac{g^2}{4kd Q_*}\,\|v\|^2 .\qquad}
\tag{2}
\]

The case \(k=1\) just uses the subgroup \(D\). It shows more directly that every frequency coset \(B\) has \(|C\cap B|/m\ge g^2/(4dQ_B)\), where \(Q_B=\sum_{i\in C\cap B}a_i^2\). In particular no such coset can support an exact zero-gap subgroup indicator when the smallness condition holds.

The same proof permits ratio bands with both Paley signs if they carry little of the actual opposite Fourier mass. For a positional coset \(Y\) put \(\ell(Y)=g^{-1}\sum_{x\in Y:\,s(x)=-\sigma}|\widehat a(x)|\), where the hat is unitary. The Fourier coefficients of a modulated coset indicator have magnitude \(m/\sqrt n\) on its positional band and vanish elsewhere, up to reversing that band. Thus the normalized error bound for its weighted moment on \(C\cap B\) becomes \(\rho+\ell(Y)\), keeping the expected constant term for \(Y=D\). Inversion leaves \(\ell\) unchanged. Gershgorin in the same argument gives (2) whenever

\[
\max_l\sum_j\big(\rho+\ell((x_j/x_l)D)\big)\le\tfrac12 .
\tag{3}
\]

Here \(v\) still has favorable Fourier support inside the union of the bands. The ratios need not all have favorable sign. For example, when \(D=\{1\}\), an arbitrary list of \(k\) allowed positions including \(1\) works if \(k\big(\rho+\max_{x\ne1}|\widehat a(x)|/g\big)\le1/2\). The ratio-specific version (3) can be stronger than this absolute maximum test.

## What this observes at the required scale

For \(t\in I_r=[\lfloor r/4\rfloor,r)\), \(r\to\infty\), the universal late speed bound is \(\|v_t\|=O(r^{-1/4})\). The marked product equals one, and the entry estimate applied to either instantaneous row gives

\[
A_{\pm,t}(0)\le(n^{-1/2}+\sqrt{p/n})g+2\|v_t\|.
\]

It follows that \(g\gg1\) and \(a_0/g=O(1)\). Also \(Q_*\le\|a\|^2\le\|\phi_t\|^2\ll 1+E(r)\ll r\). Hence for every fixed \(0\le\epsilon<1/4\), compatible bands of total size \(kd=O(r^\epsilon)\) satisfy \(k\rho=o(1)\) uniformly, since \(r\le4T\) and \(n\asymp T^3\). Formula (2) gives a lower observation bound of order \(r^{-1-\epsilon}\) on these bands, at the scale in the [recursive gap criterion](delayed-window-instantaneous-gap-recursion.md). It also excludes nearly invisible vectors within \(o(r^{-(1+\epsilon)/2})\) of such band spaces in counting norm after normalizing to norm one, by the triangle inequality for the centered restriction. The bound concerns the indicated structured subspaces. A proof controlling all favorable vectors, with the one-sided term of (1) available, remains open.

## Finite replay

```bash
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-complement-observation-check.py
```

The [replay](../../research/paley-delayed-complement-observation-check.py) compares the signed compression with the centered restriction and the nonnegative distance with direct least squares on 16 finite time/sign cases. It checks (2) on 62 compatible-band cases, including 39 with several cosets, and (3) on 12 additional cases with a forbidden-sign ratio. The fields are five primes through \(100049\) and two prime squares, at times \(T\) and \(4T-1\). The largest tested prime band space has dimension 15. The signs are exact and the trajectories, sample Grams and comparison spectra are floating point. The replay checks the stated structured tests and gives no bound on the full favorable space.
