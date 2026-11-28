# A two-scale gap test using instantaneous activation supports

This route uses the same positive-floor trajectory and first credited tail as the [joint overlap and gap test](delayed-window-support-gap-certificates.md#a-joint-overlap-and-gap-condition-for-the-first-tail). It tests gaps on instantaneous sign supports. The instantaneous reciprocal product gives an explicit restriction cost, so the resulting sufficient condition dispenses with a uniform estimate of the macroscopic overlap \(\Delta\). The deductions await independent review.

## Late activation means and the velocity budget

Keep the original \(T=\lceil n^{1/3}\rceil\), \(\tau=1/T\), \(b=4T\), and \(z_0=0\). Write \(E(r)=\max_{t\le r}\|z_t\|^2\), \(v_t=z_{t+1}-z_t\), \(\phi_t=\sqrt{z_t^2+4w}\), and \(H=I-J\). For any integer \(4\le r\le b\), let \(h=\lfloor r/4\rfloor\), \(I_r=[h,r)\), and \(a_r=\lfloor\sqrt r\rfloor\). The floor stays at \(1/T\) even when \(r\) is much smaller than \(b\).

Use the [filtered-prefix identity](delayed-window-filtered-prefix-contact.md#an-exact-identity-for-overlapping-windows) with prefix length \(h\) and second interval \(I_r\). Its second inequality in (3) applies since the second interval starts at the prefix endpoint and has length at least \(3h\). The resulting covariance is \(\gg E(h)\). Its first factor has norm at most \(\sqrt{E(h)}\) after centering. Nonexpansiveness and the zero start give \(E(r)\le \lceil r/h\rceil^2 E(h)\). Thus for an absolute positive constant,

\[
\left\|H\frac1{|I_r|}\sum_{t\in I_r}\phi_t\right\|\gg\sqrt{E(r)} .
\tag{1}
\]

The [backward velocity estimate](delayed-window-zero-floor-curvature.md#the-early-energy-controls-the-whole-velocity-charge) applies with the shorter lag \(a_r\). For \(t\in I_r\), \(t-a_r+1\ge0\), since \(\lfloor r/4\rfloor\ge\lfloor\sqrt r\rfloor-1\). The \(a_r\)-term backward velocity average has squared norm at most \(E(a_r)/a_r^2\). Jensen and the two-time loss budget bound the sum of squared differences from that average by \(a_r^{-1}\sum_{j<a_r}\|z_j\|^2\). Consequently

\[
\sum_{t\in I_r}\|v_t\|^2\ll E(a_r).
\tag{2}
\]

## A one-step recursion from the instantaneous gaps

For a ratio \(\kappa_r>1\) and time \(t\in I_r\), let

\[
S_{\sigma,t}^*=\{0\}\cup\{i\ne0:A_{\sigma,t}(i)\ge\kappa_r A_{-\sigma,t}(i)\},
\quad u_{\sigma,t}=\mathbf1_{S_{\sigma,t}^*}A_{\sigma,t}.
\]

Equivalently the bulk condition is \(\sigma z_t(i)\ge(\kappa_r-1)\sqrt{\tau/(n\kappa_r)}\). Both sides of the floor identity \(A_{+,t}(i)A_{-,t}(i)=\tau/n\) are at the very same time. On each removed bulk site, \(A_{\sigma,t}(i)^2\le\kappa_r\tau/n\). Also \(P_{-\sigma}A_{\sigma,t}=-\sigma P_{-\sigma}v_t\). Hence

\[
\|A_{\sigma,t}-u_{\sigma,t}\|^2\le\kappa_r\tau,
\qquad
\|P_{-\sigma}u_{\sigma,t}\|^2\le2\|v_t\|^2+2\kappa_r\tau.
\tag{3}
\]

Let \(\gamma_t=\min_\sigma\gamma^{\rm ev}_\sigma(S_{\sigma,t}^*)\) use the [even nonnegative gap](delayed-window-support-gap-certificates.md#even-compression-and-the-nonnegative-correction). The actual orbit and the retained factors are even. For \(\gamma_t>0\), (3) and the two factor decomposition of \(\phi_t\) give

\[
\|H\phi_t\|\ll \frac{(\|v_t\|^2+\kappa_r\tau)^{1/2}}{\sqrt{\gamma_t}}.
\tag{4}
\]

In fact \(\|H u_{\sigma,t}\|\le\|P_{-\sigma}u_{\sigma,t}\|/\sqrt{\gamma_t}\), and the two discarded parts contribute at most \(2\sqrt{\kappa_r\tau}\). The latter is absorbed since \(\gamma_t\le1\).

Fix an absolute sufficiently small \(\delta_0>0\). Suppose there are subsets \(G_r\subset I_r\) with \(|I_r\setminus G_r|\le\delta_0|I_r|\) and \(\gamma_t>0\) on \(G_r\), and for a constant \(A\) independent of the field and horizon,

\[
\frac1{|I_r|}\sum_{t\in G_r}\gamma_t^{-1}\le A r.
\tag{5}
\]

For example, (5) follows from \(\gamma_t\ge1/(Ar)\) on those times. Apply Cauchy–Schwarz to the average of (4) over \(G_r\), and use (2) and \(|I_r|\asymp r\). The omitted times contribute at most \(\delta_0\sqrt{E(r)+4W}\) to the norm in (1), since \(\|\phi_t\|^2=\|z_t\|^2+4W\). Absorbing this fixed small fraction of \(\sqrt{E(r)}\), with \(W\le2\), gives

\[
\boxed{\qquad E(r)\ll_A 1+ E(\lfloor\sqrt r\rfloor)+\kappa_r\tau r .\qquad}
\tag{6}
\]

## Two horizons suffice for the original first tail

Use (5) only at \(r=b\) and \(r=\lfloor\sqrt b\rfloor\), at the same original floor in both. The elementary orbit energy bound gives \(E(\lfloor\sqrt{\lfloor\sqrt b\rfloor}\rfloor)=O(T^{1/4})\). Inserting it into the two applications of (6) gives

\[
E(b)\ll_A 1+T^{1/4}+\kappa_b+\kappa_{\lfloor\sqrt b\rfloor}/\sqrt T .
\tag{7}
\]

Fixed ratios would give \(E(b)=O(T^{1/4})\). More generally \(\kappa_b=o(\sqrt T)\) and \(\kappa_{\lfloor\sqrt b\rfloor}=o(T)\) suffice for \(E(b)=o(\sqrt T)\). The smaller time scale can therefore use much stronger trimming. In either case \(\|B_\eta\|^2\le E(b)\) gives the original credited tail for every fixed \(\eta>0\). The uniform estimate (5) on the actual instantaneous supports is open. The macroscopic overlap estimate is also open and is unnecessary for this sufficient condition.

One can instead start with a sublinear horizon \(r=\lfloor T^\beta\rfloor\). If (5) is available at \(r\) and its first \(m-1\) successive integer square roots with fixed ratio and fixed \(m\), then \(E(r)=O_{A,m}(r^{2^{-m}})\) by (6), since \(\tau r\le1\). Nonexpansiveness gives \(E(b)\le\lceil b/r\rceil^2E(r)\), so the original tail follows if \(2(1-\beta)+\beta 2^{-m}<1/2\). This permits any \(\beta>6/7\) with two steps, or any \(\beta>3/4\) with sufficiently many fixed steps. The positive floor is still the original one in this test.

The dependence on the right side of (5) is linear. If that side is \(A_r r\) with \(A_r\ge1\), the same argument gives \(E(r)\ll 1+A_r(E(\lfloor\sqrt r\rfloor)+\kappa_r\tau r)\), with an absolute constant and the same allowed bad-time fraction. In particular for fixed ratios, a bound \(A_r=O(r^\epsilon)\) at successive square-root horizons gives

\[
E(b)=O_m\big(T^{2\epsilon+(1-2\epsilon)2^{-m}}\big)
\]

after \(m\) steps, with constants also depending on the inverse-gap bound and the ratio. Thus gaps of order \(r^{-1-\epsilon}\) on the required fraction of times suffice for every fixed \(\epsilon<1/4\) if enough fixed square-root steps are used. With two steps it suffices to take \(\epsilon<1/6\).

## Finite instantaneous support certificates

```bash
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-instantaneous-gap-certificate.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-instantaneous-gap-certificate.py \
  --primes 1597 4093 --square-roots --precision 1024
```

The [checker](../../research/paley-delayed-instantaneous-gap-certificate.py) encloses the actual positive-floor orbit by applying both Fourier transforms and the scalar activation in Arb. It certifies each support from the equivalent height threshold following the definition of \(S_{\sigma,t}^*\). For the gap it uses the signed even compression certificate, with no entrywise correction needed at the displayed threshold. The matrix verification is outward and the sign multipliers are exact. A candidate zero witness is checked by integer subgroup signs and inclusion of its annihilator in the certified inner support.

At ratio 8 and threshold \(1/(100r)\), both positive gap bounds hold at all times of both bands at \(p=97,401,997,1597,4093\). These cover 144 times across the five primes and the two horizons. At \(19^2\) and \(31^2\), exact zero-gap witnesses appear at all times of both bands, using positional subgroups of orders 18 and 30 respectively. These finite replays leave the uniform gap estimate open.
