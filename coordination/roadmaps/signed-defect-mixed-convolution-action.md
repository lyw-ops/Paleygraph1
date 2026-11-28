# A mixed-convolution criterion from the contact path

For the R221 static question, it suffices to bound an offset integral of a clipped mixed convolution on the actual minimizing rows. The contact path gives a lower bound of order \(\sqrt T\) on every bounded-defect subsequence. This applies even when all the interior defects vanish. The deductions await independent review.

## The mixed convolution on one sign

Fix \(\sigma\), let \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and let \(t\) be the offset at the actual uncapped endpoint \(r_\sigma\). Write the minimizing opposite row as \(v_t=e_0+q_t-b_t\), with mean \(a_t=r_\sigma-t/\sqrt T\) in mass-\(\sqrt n\) units. Use the [contact notation](signed-defect-contact-transport.md#an-identity-between-two-actual-minimizing-rows)

\[
 u_t=x_t e_0+f_t,\qquad b_t=m_t f_t,\qquad
 E_t=\|f_t\|^2,\qquad F(t)=\sqrt n\,m_t^2 E_t .
\]

The Fourier transform from the cyclic frequency group to \(Q\) is unitary here. Convolution in the frequency group is the unnormalized sum, so its Fourier multiplier includes \(\sqrt n\). All transforms below are real by inversion-evenness. Let \(D_\sigma\) be the nonidentity positional sector of sign \(\sigma\). Since \(P_\sigma v_t=0\), for \(\xi\in D_\sigma\) we have

\[
 z_\xi(t)=\sqrt n\,\widehat b_t(\xi),\qquad
 \sqrt n\,\widehat q_t(\xi)=z_\xi(t)-1,\qquad
 \widehat{q_t*f_t}(\xi)=(z_\xi(t)-1)\widehat f_t(\xi).
\]

In particular these expressions on \(D_\sigma\) are independent of the choice of minimizing \(q_t\). Define

\[
 W(t)=\sum_{\xi\in D_\sigma} |\widehat f_t(\xi)|^2
                      \min\{1,|z_\xi(t)-1|^2\}.
 \tag{1}
\]

Then \(0\le W(t)\le E_t\) and \(W(t)\le\|P_\sigma(q_t*f_t)\|^2\). The minimum in (1) only clips the multiplier of the positive part, once its modulus exceeds one.

## An integrated lower bound

For fixed \(D>0\), put \(\ell(t)=\sqrt{n/T}\,m_t=F'(t)/2\) and \(B(t)=n^{1/4}b_t\). The [two-offset identity](signed-defect-contact-transport.md#an-identity-between-two-actual-minimizing-rows) implies, for \(0<s<t\le D\),

\[
 \|B(t)-B(s)\|^2\le (t-s)(\ell(t)-\ell(s)).
 \tag{2}
\]

In particular \(B\) is absolutely continuous on each compact subinterval of \((0,D]\). For disjoint subintervals, Cauchy–Schwarz bounds the sum of the changes of \(B\) by the square root of their total length times the square root of the total increase of \(\ell\). At points of differentiability of both functions, (2) gives \(\|B'(t)\|^2\le\ell'(t)\). Monotonicity of \(\ell\), Plancherel, and restriction to \(D_\sigma\) give

\[
 \frac{1}{\sqrt n}\int_s^t \sum_{\xi\in D_\sigma}|z_\xi'(v)|^2\,dv
 \le \ell(t)-\ell(s).
 \tag{3}
\]

Let \(\Psi(y)=\int_0^y v\min\{1,|1-v|\}\,dv\). For all real \(y\) we have \(y^2/24\le\Psi(y)\le y^2/2\). For \(y<0\) the value is \(y^2/2\). For \(0\le y\le1\) it is \(y^2/2-y^3/3\), for \(1\le y\le2\) it is at least \(1/6\), and past \(2\) the integrand is \(v\). Define

\[
 H(t)=\frac{1}{\sqrt n}\sum_{\xi\in D_\sigma}\Psi(z_\xi(t)),\qquad
 V(t)=\frac{1}{\sqrt n}\sum_{\xi\in D_\sigma}|\Psi'(z_\xi(t))|^2
      =\sqrt n\,m_t^2 W(t).
\]

The chain rule and (3) give the bound across any support switches,

\[
 |H(t)-H(s)|^2
     \le (\ell(t)-\ell(s))\int_s^t V(v)\,dv .
 \tag{4}
\]

On a prime subsequence with \(F(D)\) bounded, the [later-offset pairing](../../research/codex-static-contact-interaction-221.md#exact-slope-at-the-true-endpoint) gives \(E_d\gg_{D,M}\sqrt T\) for all \(d\in[D/3,2D/3]\), where \(M\) is an upper bound for \(F(D)\). Since \(P_{-\sigma}f_d=-x_dP_{-\sigma} e_0\), and its constant coefficient is \(1-x_d/\sqrt n\), we have \(\|P_\sigma f_d\|^2=E_d-O(1)\). For all sufficiently large primes in the subsequence this gives \(H(d)\ge F(d)/48\). Convexity and \(F(0)=0\) give \(H(d/100)\le F(d/100)/2\le F(d)/200\). Apply (4) with \(s=d/100\). By \(m_t\le m_d\) over that interval,

\[
 \begin{aligned}
 \int_{d/100}^d W(t)\,dt
 &\ge \frac{1}{\sqrt n\,m_d^2}\int_{d/100}^d V(t)\,dt\\
 &\ge \frac{F(d)^2}{10^4\ell(d)\sqrt n\,m_d^2}
  = \frac{\sqrt n}{10^4 T}\frac{F(d)^2}{\ell(d)^3}.
 \end{aligned}
 \tag{5}
\]

The choice of offset in (5) can use \(F^{1/3}\). The mean-value theorem on \([D/3,2D/3]\), with \(F>0\) at positive offsets, supplies \(d\) with

\[
 \frac{2\ell(d)}{3F(d)^{2/3}}
     =(F^{1/3})'(d)
     \le \frac{3F(D)^{1/3}}{D}.
\]

Therefore the fixed band satisfies

\[
 \boxed{\quad
 \int_{D/300}^{2D/3} W(t)\,dt
       \ \ge\ c D^3\frac{\sqrt n}{T F(D)} .
 \quad}
 \tag{6}
\]

Here \(c>0\) is absolute and the large-prime cutoff can depend on \(D,M\). This argument retains the factor \(1/F(D)\) if \(F(D)\to0\). In the positive bounded-defect branch, take a fixed \(d<D\) with \(F(d)\) bounded below. Then \(\ell(d)\) is bounded, and (4) gives \(\int_{d/100}^d V\gg1\). Since \(V(t)\le F(t)\le F(d)\), on a set of offsets of measure bounded below a positive fraction of the squared \(D_\sigma\) mass of \(f_t\) has \(|z_\xi(t)-1|\) bounded below. This follows by first excluding offsets on which \(V(t)\) is smaller than a fixed constant, then bounding the contribution of modes where \(|z_\xi(t)-1|^2\) is below a second fixed constant.

There is also an unconditional quantitative bound for all sufficiently large target primes at fixed \(D\). The later-offset pairing gives \(E_d\ge (D-d)^2\sqrt n/(T F(D))\). The proof of (6) only needs this to be at least twice the uniform \(O(1)\) loss in \(\|P_\sigma f_d\|^2\). This holds throughout the middle third when \(F(D)\le c_0D^2\sqrt n/T\) for a sufficiently small absolute \(c_0>0\). Above that threshold the defect already exceeds a fixed multiple of \(\sqrt n/T\). Combining the cases gives

\[
 F(D)\ \gg_D\
       \frac{\sqrt n/T}{1+\int_{D/300}^{2D/3}W(t)\,dt}.
\]

## Consequence for the first tail

An equivalent test for the bilateral static sufficient criterion \(S^-\) is

\[
 \int_{D/300}^{2D/3}\sum_{\xi\in D_\sigma}
      |\widehat f_t(\xi)|^2\min\{1,n|\widehat q_t(\xi)|^2\}\,dt
       =o(\sqrt T)
 \tag{7}
\]

for each fixed \(D>0\) and each sign as \(p\equiv1\pmod4\) tends to infinity through primes. If (7) holds at \(D,\sigma\), (6) excludes bounded \(F_{p,\sigma}(D)\). In the other direction the static criterion gives \(E_{D/300}=o(\sqrt T)\) by \(F(t)=\sqrt n(x_t-a_t)^2/E_t\) and \(x_t-a_t\le t/\sqrt T\). The [monotonicity of \(E_t\)](signed-defect-contact-switch-law.md#evolution-on-a-fixed-support) and \(W(t)\le E_t\) then give (7).

This uses actual minimizers along an interval of offsets. Small \(|\widehat q_t(\xi)|\) enter with a quadratic discount, and the contribution of the larger modes is bounded by their contact energy. The remaining prime-specific estimate is (7), or an arithmetic bound on the same quantity under the bounded-defect hypothesis. The first credited tail remains open.

## Finite outward check

The [replay](../../research/paley-signed-defect-mixed-convolution-check.py) uses the existing outward support reconstruction at \(p=997\) and offsets \(3/4,1\) on both signs. It directly convolves the two bulk rows before transforming them. The largest upper bound on the absolute discrepancy of the Fourier identities was below \(8\times10^{-10}\). The fractions \(W(t)/\|P_\sigma f_t\|^2\) were enclosed between \(0.5018\) and \(0.6169\). The slack in (2) between the two offsets was greater than \(0.000901\) on plus and \(0.002069\) on minus. These four contacts check the finite identities and scaling used in (1) and (2).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-mixed-convolution-check.py
~~~
