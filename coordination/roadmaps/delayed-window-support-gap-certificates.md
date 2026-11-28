# Certified nonnegative gaps on the common sign supports

The supports in the [common-sign partition](delayed-window-common-sign-supports.md) admit finite gap certificates on the exact positive-floor trajectory. The actual factors are even, so it suffices to certify the gap for even nonnegative rows. The certificates give positive lower endpoints in the tested prime fields and exact zero witnesses on the plus supports in the tested prime squares. The uniform prime estimate remains open.

## Even compression and the nonnegative correction

For one sign \(\sigma\), let \(S=S_\sigma\cup\{0\}\) and let \(E_S\) expand values on its inversion-orbit representatives to an even row on the full frequency group, setting the other coordinates to zero. Put

\[
B=E_S^{\mathsf T}(I-J)E_S,\qquad A=E_S^{\mathsf T} P_{-\sigma}E_S,
\qquad \gamma^{\rm ev}_\sigma(S)=\inf_{x\ge0,\,x\ne0}\frac{x^{\mathsf T}Ax}{x^{\mathsf T}Bx} .
\]

For a proper support \(B\) is positive definite, since \(\|H E_S x\|^2\ge(1-|S|/n)\|E_S x\|^2\). In the basis of representatives \(i\), with multiplicities \(c_i\in\{1,2\}\), the exact matrices are

\[
B_{ij}=c_i\mathbf1_{i=j}-\frac{c_i c_j}{n},\qquad
A_{ij}=\frac12\left(B_{ij}-\frac{\sigma c_i c_j}{2}(k_{i-j}+k_{i+j})\right),
\]

where \(k=Ke_0\). The two terms in the kernel sum come from the two possible relative signs of the representatives. The multiplicities also give the correct normalization when one or both representatives are self-inverse. By construction, the trimmed prefix and delayed-window factors belong to this nonnegative even cone.

A candidate lower endpoint \(\lambda\) is certified by any symmetric entrywise nonnegative matrix \(N\) with \(A-\lambda B-N\succeq0\). The choice \(N=0\) gives the unrestricted even compression bound. A sign-changing minimizing direction of that signed problem can give an explicit improvement. In fact, let \(s\) be the smallest generalized eigenvalue, assume it is simple, and let \(v\) span its null direction with Euclidean norm one. Write \(r=\|v_+\|\|v_-\|>0\), and let \(\rho>0\) be the second eigenvalue of \(A-sB\) in the Euclidean metric. Set \(N_0=v_+v_-^{\mathsf T}+v_-v_+^{\mathsf T}\). Then \(v^{\mathsf T}N_0v=-2r^2\) and \(\|N_0\|=r\). For \(x=av+w\) with \(w\perp v\),

\[
x^{\mathsf T}(A-sB-tN_0)x
\ge 2tr^2a^2+(\rho-tr)\|w\|^2-2tr|a|\|w\|
\ge tr^2a^2+(\rho-t(1+r))\|w\|^2.
\]

Choosing \(t=\rho/(2(1+r))\) gives \(\gamma_\sigma^{\rm ev}(S)\ge s+\rho r^2/[2(1+r)\|B\|]\). The finite verifier searches over this type of nonnegative correction and checks the resulting rational matrix, allowing a larger gain than the explicit formula.

## How the orbit and the bounds are verified

The sign multiplier is computed by integer field arithmetic. The floating-point trajectory proposes rounded states \(\tilde z_t\) on the grid of denominator \(10^{15}\). For each step an outward Arb Fourier calculation encloses the counting-norm residual \(\|(\tilde z_t+K\phi(\tilde z_t))/2-\tilde z_{t+1}\|\), by Parseval. The actual update is nonexpansive, so summing these radii from zero bounds the state error. Each scalar activation \(A_\sigma\) is 1-Lipschitz. The weighted sum of state radii therefore bounds the counting-norm error in \(L_\sigma=f_\sigma+g_\sigma\) and yields an outward enclosure of the bulk overlap \(\Delta\). Comparing the interval margins \(L_\sigma-\kappa L_{-\sigma}\) gives certified inner and outer supports. In particular a lower bound on the outer support is valid on the actual support, and a trial on the inner support gives a valid upper bound. All tested margins away from the mark were decided.

The matrix \(A\) uses an outward inverse Fourier transform of the integer multiplier. The verifier rounds its entrywise nonnegative correction and a triangular congruence matrix to rationals. Outward row diagonal dominance for the congruence certifies strict positive definiteness of \(A-\lambda B-N\). For the upper bound, it evaluates the Rayleigh quotient of an explicitly rounded nonnegative trial on the inner support. Neither eigenvalue proposals nor the trial optimization are needed as trusted computations. Reported decimal endpoints are rounded outward.

For a zero certificate, one checks a positional subgroup \(D\le Q\) whose sign is \(\sigma\) away from \(1\) and whose frequency annihilator \(D^\perp\) lies in the certified inner support. The indicator of \(D^\perp\) is even and nonnegative, and its only Fourier coefficients are on \(D\). It has exactly zero forbidden projection and nonzero centered energy for \(|D|>1\). The square controls below have such plus witnesses.

## A joint overlap and gap condition for the first tail

Use the notation \(M=1+E(4T)\), \(\Delta=\langle L_+,L_-\rangle_{i\ne0}\) from the preceding draft. In its retained bilinear test, each truncated constant product \(\langle J f_\sigma', Jg_\sigma'\rangle\) is at most the original \(\mu_f\mu_g\), since both rows are nonnegative and restriction can only lower their masses. The centered part of \(R_\sigma=\sigma K+J\) has norm at most one. Hence for positive gap lower bounds \(\underline\gamma_\sigma\),

\[
\widetilde{\mathcal C}_{T,[a,4T)}
\le\sum_\sigma\frac{\|P_{-\sigma}f'_{\sigma}\|\,\|P_{-\sigma}g'_{\sigma}\|}{\underline\gamma_\sigma}
   +O(\kappa\Delta+M/T).
\]

With \(\underline\gamma=\min_\sigma\underline\gamma_\sigma\), the exact overlap and gap bounds from the common-sign draft then give

\[
E(4T)\ll 1+\frac{\kappa\Delta}{\underline\gamma}
\quad\text{along families with }T^2\underline\gamma\to\infty.
\]

Here the errors proportional to \(M/T\) and \(M/(T^2\underline\gamma)\) are absorbed using comparability of the covariance to \(E(4T)\). For fixed \(\kappa\), a uniform \(\underline\gamma\gtrsim T^{-1}\) together with \(\Delta=o(T^{-1/2})\) would already give the original first credited tail. A bound \(\Delta=O(T^{-1})\) with the same gap would give bounded full-window energy. The overlap and gap still require uniform arithmetic estimates.

## Finite replay

```bash
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-common-support-gap-certificate.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-common-support-gap-certificate.py \
  --primes 401 4093 8209 --square-roots 61 --ratios 8 --precision 192
```

The [replay](../../research/paley-delayed-common-support-gap-certificate.py) uses the actual positive-floor orbit and original time windows. In the first run both signs have positive lower endpoints at five primes with both ratios, and the plus gap is exactly zero at \(19^2\) and \(31^2\) for both ratios. The second run adds two primes and one square at ratio 8. Some of the outward intervals follow.

| Order | Ratio | Sign | Signed lower | Even nonnegative interval |
| ---: | ---: | :---: | ---: | ---: |
| 401 | 2 | + | 0.0000412390 | [0.0000889615, 0.0001347822] |
| 997 | 8 | − | 0.0066515781 | [0.0069077334, 0.0069423155] |
| 1597 | 8 | + | 0.0068687498 | [0.0070752123, 0.0071089482] |
| 4093 | 8 | − | 0.0043552414 | [0.0043934127, 0.0043983936] |
| 8209 | 8 | + | 0.0024852605 | [0.0025229035, 0.0025242289] |
| 8209 | 8 | − | 0.0025918667 | [0.0026424909, 0.0026486540] |
| \(19^2\) | 8 | − | 0.0007190962 | [0.0093445835, 0.0118831094] |
| \(61^2\) | 8 | + | 0 | [0, 0] |

At \(p=401\), ratio 2 and sign plus, the signed upper endpoint is \(0.0000412433\), below the nonnegative lower endpoint \(0.0000889615\). At \(p=8209\) the overlap satisfies \(T\Delta\in[4.967755307,4.967755308]\). The plus zero witnesses at \(19^2,31^2,61^2\) use subgroups of orders \(18,30,60\), respectively. These are finite results. In particular the certificates give no prime-uniform rate for either \(\underline\gamma\) or \(\Delta\).
