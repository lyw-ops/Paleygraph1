# A smaller displacement range for deep receivers from the Paley fourth moment

Use the genuine R294 decision family and the same cold and warm zero starts, original receiver \(v=g/H\), \(H\ge\varepsilon N\), original lag blocks and complete price. Keep the notation of the [receiver depth and displacement test](round-295-joint-cold-receiver-depth-displacement.md), including \(N=T^{1/4}\), \(\theta=\eta(b-a)/\sqrt n\asymp_\eta T^{-1/2}\), the actual displacement size \(d_s=(|u_s|^2+|P_Z^-u_s|^2)^{1/2}\), the true low-weight rows \(F_s\), and \(z_s=(Q-P_Z^-)u_s\). Take qualifying primes first at every sufficiently large fixed \(M\), then take \(M\to\infty\). This independent draft awaits review.

## Combine the entry bound with the fourth moment on the same receiver

Use dyadic receiver pieces \(v_j=v\mathbf1_{\{2^j\theta<r\le 2^{j+1}\theta\}}\), \(j\ge0\), with \(r_i=-x_b(i)>\theta\) on the support. These are disjoint and satisfy
\[
\sum_j\|v_j\|^2=1,\qquad
\sum_j2^j\|v_j\|_1\le\theta^{-1}\sum_i r_i v_i\ll N/\theta .             \tag{1}
\]
The first-moment bound in (1) is Cauchy–Schwarz against the terminal negative depth. Use the following cutoffs, with \(h_*=T^{-5/4}\),
\[
 h_j^{(1)}=\sqrt M\,\theta 2^{-j},\qquad
 h_j^{(4)}=M\max(h_*,\theta 2^{-2j}),\qquad
 h_j=\min(h_j^{(1)},h_j^{(4)}).
\]
Let
\[
 \mathcal L_s v=\mathbf1_{F_s}\sum_j(1-d_s/h_j)_+Kv_j .                  \tag{2}
\]
All coefficients in (v_j) are the original ones. The physical sum in (2) preserves the signs of the actual kernel. The allowed set depends on the receiver depth piece and can still contain persistent nonpositive sites. The estimate is
\[
 \boxed{\ \|\mathbf1_{F_s}Kv-\mathcal L_s v\|\ll_\eta M^{-1/2}.\ }        \tag{3}
\]
It holds at every actual aligned start in the earlier test, before averaging. There is also a hard version of (2) with \(\mathbf1_{d_s\le h_j}\) and the same bound.

For the pieces which use \(h_j^{(1)}\), bound the omitted ramp by \(d_s/h_j^{(1)}\). The entry bound and \(\|d_s\|\ll N\) give a total of at most
\[
 C\frac{N}{\sqrt n\sqrt M\,\theta}\sum_j2^j\|v_j\|_1
 \ll_\eta M^{-1/2},
\]
using \(N^2/(\sqrt n\,\theta^2)=O_\eta(1)\). At a tie assign the piece to this entry-bound calculation.

For the remaining pieces use the reviewed four-shift inequality in counting norms,
\[
 \|Kw\|_4\ll n^{-1/4}(\|w\|+p^{-1/8}\|w\|_1).                         \tag{4}
\]
The row can depend on the orbit. In fact \(\|min(1,d_s/h)\|_4\le(\|d_s\|/h)^{1/2}\), by bounding its fourth power pointwise by \(d_s(i)^2/h^2\). For the hard version the indicator of \(d_s>h\) satisfies the same bound. Hölder first makes the cost on a piece with cutoff \(h\)
\[
 \ll n^{-1/4} N^{1/2}h^{-1/2}\bigl(\|w\|+p^{-1/8}\|w\|_1\bigr).          \tag{5}
\]
Use (5) once on the sum of all pieces which use the fourth-moment cutoff at its floor \(Mh_*\). They have the same physical multiplier. Each remaining fourth-moment piece has cutoff \(M\theta 2^{-2j}\), and these cutoffs decrease geometrically. Cauchy–Schwarz and the disjoint squared masses in (1) bound the full \(\ell^2\) part of the sum of (5) by
\[
 C n^{-1/4}N^{1/2}
 \left(\frac1{Mh_*}+\sum_{j:\theta 2^{-2j}>h_*}\frac{2^{2j}}{M\theta}\right)^{1/2}
 \ll M^{-1/2}.
\]
Here \(n^{-1/4}N^{1/2}\asymp T^{-5/8}\). For the \(\ell^1\) part, including every constituent of the floor piece, use \((h_j^{(4)})^{-1/2}\le 2^j/(\sqrt M\sqrt\theta)\). By (1) this gives
\[
 C n^{-1/4}p^{-1/8}N^{1/2}\frac{N}{\sqrt M\,\theta^{3/2}}
 \ll_\eta M^{-1/2}.
\]
Together these prove (3). Combining the common floor before applying Hölder is what makes the bound independent of how many depth intervals occur there. [Reviewed four-shift inequality](../../research/gpt-independent-audit-275.md) · [Earlier fourth-moment depth summation for the occupation mean](../../research/gpt-independent-audit-276.md)

## Consequence for the signed test on both blocks

If a depth piece contains a receiver with \(r>M\theta\), then \(2^j>M/2\). For that receiver the term in (2) uses only displacements with
\[
 d_s< h_j\le M T^{-5/4}+4\theta/M .                                    \tag{6}
\]
For every fixed \(M\), the floor \(M T^{-5/4}\) is \(o(\theta/M)\) as qualifying primes grow. The entry cutoff remains available on all pieces, so the shallow side still uses \(d_s\le\sqrt M\,\theta\). Both bounds intersect the same physical \(F_s\) from the earlier trial.

Because \(Kz_s=-z_s\) and \(\|z_s\|=O(N)\), (3) changes the original pairing on \(F_s\) by \(O_\eta(N M^{-1/2})\). On the complement the weighted trial still pays \(O_\varepsilon(N/G)\) on average. Thus on each original aligned block and on the auxiliary fixed-fraction interval,
\[
 \frac1N\mathbb E_s\langle\mathcal L_s v,z_s\rangle
 \ge \varepsilon/2-O_\eta(M^{-1/2})-O_\varepsilon(G^{-1}).                \tag{7}
\]
The constants also use the fixed energy parameters. The same shifted Gram bound holds with \(\|\widehat Q\mathcal L_s v\|+O_\eta(M^{-1/2})+G^{-1}\) on the right of the square-root inequality. Equation (7) narrows the necessary signed correlation of the complete original receiver. Payment of the retained signed correlation and the original comparison against the full price remain open. [Original joint comparison](../../research/gpt-independent-audit-294.md)

## Finite replay

On the genuine \(p=181\) pair \((2,20)\), both original receiver depths lie in \((2\theta,4\theta)\). With illustrative usable threshold \(3/4\), there are 16 low-weight physical rows. Three finite choices isolate the entry cutoff, the geometric fourth-moment cutoff and its floor. They retain 12, 2 and 4 rows, respectively. The 1024-bit Arb calculation bounds the omitted hard and ramp fields by the entry bound or by Hölder using the explicitly computed fourth norm on the same kernel. It also encloses the signed pairing decompositions below \(10^{-50}\) in absolute value. This single receiver depth band exercises the cutoff formulas. The log-free sum over many bands follows from (1) and (5). [Replay script](round-295-joint-cold-receiver-fourth-moment-depth-cut-check.py)
