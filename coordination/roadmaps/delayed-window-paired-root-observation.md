# Paired root signs reduce the stationary test to a rooted observation

The two choices of sign at the root are coupled through their normalized constant inverse vectors. This coupling removes the separate constant-susceptibility condition from the stationary test. The resulting quantity is the rooted inverse of a complement observation on one Paley sector, with the ordinary coordinate restriction to the complement. The deductions await independent review.

## Coupling the two constant responses

Use the notation of the [stationary root draft](delayed-window-stationary-root.md). In particular \(w\) is the damped zero-floor fixed point, \(E=\|w\|^2\), \(\rho=b/(b+1)\), \(\alpha=2-\rho\), \(h=\alpha-\rho\), and \(j=\mathbf1/\sqrt n\). Put \(\ell_s=\Phi(w)_0-s w_0\), \(c_s=\rho\ell_s\), and \(g=\langle j,\Phi(w)\rangle/2\), so that \(\ell_+\ell_-=4\) and \(g^2=1-hE/(2\rho^2)\). Keep the bulk diagonal fixed between \(L_+\) and \(L_-\), including the choice at any zero coordinate. Recall

\[
L_s w=c_s e_0-2\rho g j,\qquad
g_s=s\langle j,L_s^{-1}j\rangle=\frac{1+2hJ_s}{2\alpha},
\qquad \eta_s=\frac{2g}{\ell_s}.
\]

Define \(u_s=L_s^{-1}j/(s g_s)\). It has \(\langle j,u_s\rangle=1\) and \(u_s(0)=\eta_s\) by symmetry of the inverse and the mean-zero identity for \(w\). Since \(L_+-L_-=2\alpha J-2\rho e_0e_0^{\mathsf T}\),

\[
L_-(u_+-gw)=(1/g_+-2\alpha+2\rho g^2)j .
\]

The root terms cancel by \(\ell_+\ell_-=4\). The vector on the left before applying \(L_-\) has mean pairing one, so it equals \(u_-\). Consequently

\[
u_+-u_-=gw,\qquad
\frac1{g_+}+\frac1{g_-}=2h+\frac{hE}{\rho}.
\tag{1}
\]

Set \(x_s=\rho((hg_s)^{-1}-1)\). The bound \(J_s\le h^{-2}\) gives \(g_s\le h^{-1}\), hence \(x_s\ge0\). By (1), \(x_++x_-=E\). The norm of \(u_s\) is \(J_s/g_s^2\), and the centered inverse equation gives

\[
\|u_s\|^2=1+x_s-\frac{h x_s^2}{2\rho^2},\qquad
\langle u_s,w\rangle=s g x_s .
\tag{2}
\]

For the second identity, use \(\langle L_s^{-1}j,w\rangle=c_s(B_s-\eta_s J_s)\) and \(\eta_s=h B_s/g_s\). These imply
\(B_s-\eta_s J_s=\eta_s(1-h^2J_s)/(2\alpha h)\), which gives (2).

Let \(U_s=r_s-B_s^2/J_s\), the first term in the previous centered decomposition. It is the squared length of the component of \(L_s^{-1}e_0\) orthogonal to \(u_s\). Since \(L_s^{-1}e_0=w/c_s+\eta_s L_s^{-1}j\), this is also the squared length of the component of \(w/c_s\) orthogonal to \(u_s\). If \(E>0\), (2) yields

\[
U_s=\frac{E}{c_s^2}
      \frac{1+x_s(1-x_s/E)}{1+x_s-h x_s^2/(2\rho^2)} .
\tag{3}
\]

In fact the difference \(\|u_s\|^2-|\langle u_s,w\rangle|^2/E\) equals \(1+x_s-x_s^2/E\). Choose \(s_*\) with larger \(J_s\), equivalently smaller \(x_s\). Then \(x_{s_*}\le E/2\), so the fraction in (3) is at least \(1/2\). For either sign \(U_s\le E/c_s^2\) by orthogonal projection. Thus

\[
\frac{E}{2c_{s_*}^2}\le U_{s_*}\le\max_s U_s\le\max_s E/c_s^2 .
\tag{4}
\]

The inequalities also hold when \(E=0\), as both \(U_s\) then vanish. As \(c_s\asymp1\), the full energy criterion now needs only \(U_{s_*}=o(\sqrt T)\), or equivalently \(U_+,U_-=o(\sqrt T)\).

## The precise rooted observation

Let \(Q_s\) be the stationary sign support including the root, \(Q_s^\perp\) the ordinary coordinate projection onto its complement, and \(j_I=Q_s j\). Put \(\kappa=\alpha\rho\). On the root support write \(F_s=h^2I+4\kappa Q_sP_{-s}Q_s\), with \(J_I=\langle j_I,F_s^{-1}j_I\rangle\). The [stationary block formula](delayed-window-stationary-root.md#positive-compressions-and-the-uncentered-obstruction) gives \(J_s=\kappa J_I+1/4\), and \(r_s,B_s\) are the root diagonal and root-constant pairing of \(F_s^{-1}\).

Adding the rank-one mean term gives

\[
D_s^{\rm obs}=F_s+4\kappa j_Ij_I^{\mathsf T}
=4I-4\kappa Q_s P_s Q_s ,
\]

since \(h^2+4\kappa=4\). By the rank-one inverse formula and \(1+4\kappa J_I=4J_s\),

\[
\langle e_0,(D_s^{\rm obs})^{-1}e_0\rangle
=r_s-\kappa B_s^2/J_s
=U_s+\frac{h^2B_s^2}{4J_s}.
\tag{5}
\]

On \(V_s=\operatorname{ran}P_s\) set

\[
\mathcal A_s=P_s Q_s^\perp P_s,\qquad
\mathcal Z_s=
\left\langle P_s e_0,\ (h^2 I_{V_s}+4\kappa\mathcal A_s)^{-1}P_s e_0\right\rangle .
\]

The identity for \((4I-4\kappa TT^*)^{-1}\), with \(T=Q_s|_{V_s}\), expresses the left side of (5) as \(1/4+\kappa\mathcal Z_s\). Cauchy–Schwarz gives \(B_s^2/J_s\le r_s\le h^{-2}\). Thus in both signs,

\[
\boxed{\qquad U_s-\tfrac14\le\kappa\mathcal Z_s\le U_s.\qquad}
\tag{6}
\]

This avoids replacing the actual root probe by an uncentered inverse on its own support. The rank-one mean term is included in the matrix in (5), and the final observation \(Q_s^\perp\) simply restricts coordinates without subtracting a spatial mean. Equations (4) and (6) show that the whole-window energy bound is equivalent to \(\mathcal Z_{s_*}=o(\sqrt T)\), and to \(\max_s\mathcal Z_s=o(\sqrt T)\). Each gives the original first credited tail by the [damped window comparison](delayed-window-damped-energy.md).

Equivalently let \(\mu_s\) be the spectral measure of \(\mathcal A_s\) at \(P_se_0\). The statistic is \(\int (h^2+4\kappa\lambda)^{-1}\,d\mu_s(\lambda)\). For example, \(\mu_s([0,u])\ll u^{3/4+\epsilon}\) uniformly for \(h^2\le u\le1\) with any fixed \(0<\epsilon<1/4\) would suffice, by a dyadic sum. The mass below \(h^2\) is included. This is a bound on the actual rooted spectral mass on the opposite spatial sign set. The prime-uniform estimate remains open.

One may also use the exact variational expression

\[
\mathcal Z_s=\sup_{v\in V_s,\ v\ne0}
\frac{|v_0|^2}{h^2\|v\|^2+4\kappa\|Q_s^\perp v\|^2}.
\tag{7}
\]

If the energy criterion fails at scale \(\sqrt T\), then for the selected sign there is a unit \(v\) with \(|v_0|\gg T^{-3/4}\) and \(\|Q_s^\perp v\|\ll T^{-1/4}|v_0|\). A unitary Fourier transform gives \(|v_0|\le n^{-1/2}\|\widehat v\|_1\), so such a vector must have \(\|\widehat v\|_1^2\gg\sqrt n\). In particular the failure cannot be contained in a positional space with \(o(\sqrt n)\) Fourier coordinates. More generally one can delete the projection of the input \(P_s e_0\) onto any \(o(\sqrt n)\) positional coordinates at an \(o(T^{1/4})\) cost in inverse-square-root norm: its ordinary norm is \(\sqrt{|\Lambda|/n}\), and the inverse-square-root norm costs at most \(1/h\) times that.

## Outward finite replay

The [checker](../../research/paley-delayed-paired-root-check.py) checks the paired identities numerically and verifies the stationary bulk signs by the outward contraction residual. It encloses \(\mathcal Z_s\) directly on each sign set without subtracting large root and constant inverses. If \(M=h^2I+4\kappa P_sQ_s^\perp P_s,\ q_s=P_s e_0\), and \(v\) is an exact rounded trial, it uses

\[
2\langle q_s,v\rangle-\langle v,Mv\rangle
\le \mathcal Z_s
\le 2\langle q_s,v\rangle-\langle v,Mv\rangle+h^{-2}\|q_s-Mv\|^2 .
\]

This follows by expanding the energy of \(v-M^{-1}q_s\). The products and residuals use outward Fourier evaluation.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-paired-root-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-paired-root-check.py \
  --primes 100049 --square-roots 313
```

Both signs were enclosed on eight primes and four square controls. The following are outward upper bounds. In every prime case both rooted inverses were below \(0.712\).

| Field order | \(\mathcal Z_+\) | \(\mathcal Z_-\) |
| ---: | ---: | ---: |
| 997 | 0.644346128 | 0.625827124 |
| 8209 | 0.657664979 | 0.677453003 |
| 22769 | 0.711279267 | 0.699762197 |
| 100049 | 0.699610514 | 0.697338227 |
| \(97^2\) | 2.731582110 | 0.695661471 |
| \(313^2\) | 3.707744849 | 0.714204192 |

The largest floating error in \(u_+-u_-=gw\) in these runs was below \(1.7\cdot10^{-9}\). The tables certify finite rooted inverses. They leave the required bound along all primes open.
