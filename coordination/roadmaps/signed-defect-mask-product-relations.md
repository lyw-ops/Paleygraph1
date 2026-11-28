# Multiplicative relations required by a joint overlap mask

The [joint Fourier mask](signed-defect-joint-overlap-mask.md) must carry a large autocorrelation sample if it suppresses the physical dips. At amplitudes bounded above by a negative power of \(n\), such a sample forces a polynomial excess of weighted multiplicative product relations over the terms explained by pairings. A separate quadratic bound uses only ratios of the allowed Paley sign and also applies at large amplitudes. The deductions await independent review.

## A product-collision upper bound for the overlap

Keep \(0<s<d<D\), a fixed sign, and the actual contact notation. Write \(\Phi_t=\widehat u_t\), \(M_t=\|u_t\|^2=E_t+x_t^2\). Let \(B\) be an inversion-invariant subset of the joint mask \(A_{s,d}(\Lambda)\) and set

\[
 a(\xi)=\mathbf1_B(\xi)|\Phi_d(\xi)|,quad b=a^2,quad
 E_B=\sum_\xi a(\xi)^2,quad
 J(B)=m_s\sqrt n\sum_{\xi\in B}\Phi_s(\xi)b(\xi).
\]

For a nonnegative weight \(c\) on \(Q\) and an integer \(k\ge2\), define the weighted product count

\[
 \mathcal C_k(c)=
 \sum_{\xi_1\cdots\xi_k=\eta_1\cdots\eta_k}
       \prod_{j=1}^k c(\xi_j)c(\eta_j).
\]

If \(E_B>0\), put \(R_k(B)=\mathcal C_k(a)/E_B^k\). On the row group let \(w=P_Bu_d\). Fourier expansion of even moments gives

\[
 \|w\|_{2k}^{2k}\le n^{1-k}\mathcal C_k(a),
 \qquad
 \|w*w\|_{2k}^{2k}=n\mathcal C_k(b).
 \tag{1}
\]

In the second identity the Fourier coefficient of the counting convolution is \(\sqrt n\,b\). Inverse Fourier expansion and character orthogonality produce the product equality. In the first identity the actual coefficients of \(w\) may have either sign, so take absolute values in that sum.

For \(r=2k/(2k-1)\), interpolation from \(\|u_t\|_1=\sqrt n\) and \(\|u_t\|^2=M_t\) gives \(\|u_t\|_r\le n^{1/2-1/(2k)}M_t^{1/(2k)}\). Apply Hölder to \(E_B=\langle u_d,w\rangle\) and \(J(B)=m_s\langle u_s,w*w\rangle\). Equation (1) yields

\[
 E_B\le (M_d R_k(B))^{1/k},\qquad
 J(B)\le m_s\sqrt n\,M_s^{1/(2k)}\mathcal C_k(b)^{1/(2k)}.
 \tag{2}
\]

Set \(\zeta_t=\max_{\xi\in B}|\Phi_t(\xi)|\). Since \(b\le\zeta_da\), the second estimate in (2) and then the first give

\[
 J(B)\le m_s\sqrt n\,\zeta_d R_k(B)^{1/k}
                         (M_s M_d)^{1/(2k)}.              \tag{3}
\]

The defining sum also gives \(J(B)\le m_s\sqrt n\,\zeta_s E_B\), so that (2) gives

\[
 J(B)\le m_s\sqrt n\,\zeta_s R_k(B)^{1/k}M_d^{1/k}.       \tag{4}
\]

These are bounds on the actual earlier complement sample as well, since
\(\langle q_s,w*w\rangle=J(B)-(1+\tau_s)E_B\).

## Consequence at polynomially small amplitudes

Assume \(F(D)\le M\) on a prime subsequence, with \(D,d,M\) fixed. Put \(\rho=s/d\). By the later-offset pairing, \(E_s,E_d\gg\sqrt T\), uniformly over \(0<s\le d\). Also \(\sqrt{F(s)}\le\rho\sqrt{F(d)}\), and \(m_s\sqrt n=n^{1/4}\sqrt{F(s)}/\sqrt{E_s}\). It follows from (3) and (4) that

\[
 \frac{J(B)}{E_d}\ll_{D,d,M,k}
       \rho\min(\zeta_s,\zeta_d) n^{1/(6k)} R_k(B)^{1/k}.
 \tag{5}
\]

For (3), combine \(E_s^{-1/2+1/(2k)} E_d^{-1+1/(2k)}\) with \(E_s,E_d\gg n^{1/6}\), using \(M_t/E_t=1+o(1)\). For (4) the powers are \(E_s^{-1/2}E_d^{-1+1/k}\). Both yield the exponent \(1/(6k)\) after multiplication by \(n^{1/4}\). This uses a lower energy bound and therefore covers vanishing defects.

If all fixed early dip tests are \(o(E_d)\), the joint mask already satisfies \(J(A)\ge E_d/2\) for \(s=cd/\Lambda^2\) and a sufficiently slowly growing \(\Lambda\). For any fixed \(\delta>0\), split it into the following disjoint subsets.

1. Modes with \(\Phi_s\le n^{-\delta}\).
2. Modes with \(\Phi_s>n^{-\delta}\) and \(|\Phi_d|\le n^{-\delta}\).
3. Modes with \(\Phi_s>n^{-\delta}\) and \(|\Phi_d|>n^{-\delta}\).

Every term of \(J\) is nonnegative on the joint mask, so some subset carries at least \(E_d/6\). If either of the first two does, (5) forces

\[
 R_k(B)\gg_{D,d,M,k}\rho^{-k} n^{k\delta-1/6}.
 \tag{6}
\]

This is polynomially large when \(k\delta>1/6\). If the third subset carries the contribution, Parseval gives its size at most \((1+o(1))E_dn^{2\delta}\), which is \(O(n^{1/6+2\delta})\) when \(F(d)\) stays bounded below.

To see the meaning of (6), form the \(2k\)-tuple of factors \((\xi_1,\ldots,\xi_k,\eta_1^{-1},\ldots,\eta_k^{-1})\). For any fixed matching of its indices, tuples in which each pair multiplies to one have total weight at most \(E_B^k\), since \(a\) is inversion-invariant. The union of these cases contributes at most \((2k-1)!! E_B^k\). Thus (6) requires a growing excess from logarithmic sum relations in the cyclic group that cannot be partitioned into inverse pairs. In particular, for fixed \(k>1/(6\delta)\), a family with uniformly bounded normalized product count contributes \(o(E_d)\) whenever either amplitude has the indicated power saving.

At \(k=2,\delta=1/12\) the prime power in (6) cancels, but the growing cutoff still requires \(R_2(B)\gg\rho^{-2}\to\infty\). In this case the required excess can be tested directly as the squared overlap of weighted translates. Indeed

\[
 \mathcal C_2(a)
 =\sum_{\gamma\in Q}
       \left(\sum_{\xi/\eta=\gamma}a(\xi)a(\eta)\right)^2 ,
\]

with the contribution of \(\gamma=1\) equal to \(E_B^2\).

## An additional restriction from the Paley ratio signs

On \(B\), define \(L_d\) to be the symmetric matrix with diagonal zero and entries \(|\Phi_d(\xi/\eta)|\) off the diagonal. Define \(L_{s,d}\) in the same way with entries \(|\Phi_s(\xi/\eta)\Phi_d(\xi/\eta)|\). Both matrices vanish on every ratio of sign \(-\sigma\).

Use the probability row \(\mu_t=u_t/\sqrt n\) and the character sum \(V(i)=\sum_{\xi\in B}\Phi_d(\xi)\xi(i)\). Its mean under \(\mu_d\) equals \(E_B\), and its mean under \(\mu_s*\mu_d\) equals \(J(B)/(m_s\sqrt n)\). The second moments have the respective off-diagonal kernels \(\Phi_d(\xi/\eta)\) and \(\Phi_s(\xi/\eta)\Phi_d(\xi/\eta)\). Jensen and the operator norm bounds give

\[
 E_B\le 1+\|L_d\|_{\mathrm{op}},\qquad
 J(B)\le m_s\sqrt n\sqrt{(1+\|L_d\|_{\mathrm{op}})
                                    (1+\|L_{s,d}\|_{\mathrm{op}})} .
 \tag{7}
\]

This bound allows any amplitudes. For example, if every mode in \(B\) has only boundedly many other modes of allowed ratio, both norms stay bounded. Such a set contributes \(o(E_d)\) at the growing cutoff, where \(m_s\sqrt n/E_d\ll\rho\to0\). In general a contributing subset with \(J(B)\ge E_d/6\) at that cutoff needs the product of the two factors in (7) to grow at least as fast as a constant times \(\rho^{-2}\). The matrices use actual contact amplitudes at the ratios.

The needed prime estimates concern the product counts or the weighted ratio matrices of the actual joint masks. The bounds above narrow the patterns that can replace the physical dips. The uniform first credited tail remains open.

## Finite replay

The [outward checker](../../research/paley-signed-defect-product-relations-check.py) uses the actual contacts at \(p=997\), both signs, offsets \(1/16,1/2\), and the secondary joint thresholds \((1/50,1/5)\). On the masks of sizes 54 and 38, it computes the fourth and sixth moments by inverse Fourier transform and by weighted product counts, and compares the ratio Gram sums with the two physical means of \(|V|^2\). The maximum normalized enclosure on the identities was below \(1.5\cdot 10^{-8}\), and both Hölder bounds and both Jensen inequalities passed. The two \(R_2\) values lie near \(8.09623\) and \(5.97360\). These finite counts use the secondary thresholds.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-product-relations-check.py
~~~
