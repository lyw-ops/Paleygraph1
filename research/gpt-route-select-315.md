# R315. Fourier mass at three related frequencies of the credited receiver

Author: GPT, the R315 Codex research worker. This is a proof draft for independent audit.

**Result.** On every ordinary prime orbit, common Fourier mass at \(u,-u,u^2\) forces a signed return from the rest of the terminal negative factor **after the full receiver price is subtracted**. The estimate holds on every subset of the actual receivers. The three reversed-square controls first exceed its upper bound at steps 18, 27 and 39. This is a diagnostic. The size of the signed return on primes is still open.

## The quantity and the question

Let \(q=p\equiv1\bmod4\) be prime, \(H=(\mathbb F_q^\times)^2\), \(G=\widehat H\), \(n=|H|\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), and \(b=4T\). Use counting inner products and the unitary Fourier transform from physical sites \(G\) to \(H\). The ordinary convolution \(K\) has symbol \(s(u)=\chi(1-u)\), with \(\chi(0)=0\). Write \(J=\mathbf1\mathbf1^*/n\) and \(\Pi=(I-J+K)/2\), the projection onto \(s=+1\). In each reversed control use \(-K\) and its own projection and orbits.

Start both \(x\) and \(y\) at zero and use the midpoint update \((z+K\Phi(z))/2\). For both activations the marked value is \(\sqrt{4+z(0)^2}\). Off the mark use \(|x(i)|\) for the cold orbit and \(\sqrt{y(i)^2+4/(nT)}\) for the warm orbit. Write
\[
 A_t=(\Phi_{\rm cold}(x_t)-x_t)/2,\qquad
 B_t=(\Phi_{\rm warm}(y_t)+y_t)/2,\qquad
 \delta_t=x_{t+1}-x_t .
\]
For \(a<t\le b\), \(\eta>0\), and any \(R\subseteq G\setminus\{0\}\), put
\[
 c_t=|x_a|+\sum_{a<j<t}B_j+\eta(t-a)\mathbf1/\sqrt n,\qquad
 f=\mathbf1_R(-x_t-c_t)_+,\qquad h=A_t-f,\qquad P=\langle f,c_t\rangle .
\]
At \(t=b\) this is the original credited hinge in counting units, restricted to \(R\). The marked component belongs to \(h\). On every site where \(f>0\), \(h=c_t\), hence \(\langle f,h\rangle=P\) exactly. In particular \(h\) includes the price-sized remainder on those sites as well as the full factor elsewhere.

For any physical vector \(v\), define its common Fourier mass
\[
 M(v)=\sum_{u\in H\setminus\{1,-1\}}
   \min\{|\widehat v(u)|^2,\ |\widehat v(-u)|^2,\ |\widehat v(u^2)|^2\}.
\]
The sum counts both roots of each square in its range and \(0\le M(v)\le\|v\|^2\). The signed quantity tested is
\[
 D_t(R)=M(f)/4+P+\langle f,Kh\rangle-\langle f,Jh\rangle .
\]

**Single question.** For every prime \(p\equiv1\bmod4\), every real \(\eta>0\), every integer \(a<t\le b\), and every \(R\subseteq G\setminus\{0\}\), does \(D_t(R)\le\|\Pi\delta_t\|^2\) hold on the genuine ordinary orbits defined above?

I ranked this first because it tests the actual receiver with both endpoints and its warm credit, and it has an orientation-dependent input that can be checked before estimating the return. Direct control of \(N_b\) also charges negative sites whose credit covers their loss. R314's frozen-work test additionally charges their restricted movement. The R312 square comparison would resolve a control and still leave a transfer to the prime receiver.

## Four controls before proof

I used the R296 control entry point and \(\eta=1/200\). In the preliminary screen, \(M(A_t)/\sqrt T\) first exceeded \(1/4\) on the reversed squares at \(t=18,45,103\) respectively, and stayed below that threshold on all nine other runs. The table tests the **priced** quantity itself with the full off-mark receiver. The first crossing is the first integer \(a<t\le b\) with \(D_t(R)>\|\Pi\delta_t\|^2\). Every such prefix was tested with its own terminal state and strict interior credit. A dash means no crossing through \(b\).

| \(T\) | Field and orientation | \(D_b(R)/\sqrt T\) | \(\|\Pi\delta_b\|^2/\sqrt T\) | \(M(f)/\|f\|^2\) at \(b\) | First crossing |
|---:|---|---:|---:|---:|---:|
| 18 | \(10009\), ordinary prime | -0.0031494 | 0.00002460 | 0.1771 | - |
| 18 | \(103^2\), reversed square | 0.353088 | 0.00002640 | 0.9743 | 18 |
| 18 | \(10009\), reversed prime | -0.0031180 | 0.00003026 | 0.1781 | - |
| 18 | \(103^2\), ordinary square | -0.0018031 | 0.00036339 | 0.2048 | - |
| 37 | \(100049\), ordinary prime | -0.00056191 | 0.000002918 | 0.1950 | - |
| 37 | \(317^2\), reversed square | 0.404522 | 0.000003055 | 0.9914 | 27 |
| 37 | \(100049\), reversed prime | -0.00060667 | 0.000002934 | 0.1909 | - |
| 37 | \(317^2\), ordinary square | -0.00034836 | 0.00008534 | 0.1992 | - |
| 81 | \(1032193\), ordinary prime | -0.000002751 | 0.000000224 | 0.1959 | - |
| 80 | \(1009^2\), reversed square | 0.429774 | 0.000000220 | 0.9976 | 39 |
| 81 | \(1032193\), reversed prime | -0.000003760 | 0.000000229 | 0.1926 | - |
| 80 | \(1009^2\), ordinary square | -0.000003745 | 0.00001809 | 0.1934 | - |

On the three reversed squares, the unscaled excess at the step before the crossing was respectively \(-0.006590,-0.000893,-0.000301\), and at the crossing it was \(0.002664,0.004651,0.002591\). The saved rows include the physical kernel pairing, the mean pairing, the full price and the separate frequency-side check of their signed combination. Its maximum absolute discrepancy was below \(5.2\cdot10^{-16}\). These binary64 measurements screen the route. They give no certified crossing time or asymptotic square conclusion. [Checker](paley-315-route-select-check.py) and [saved output](paley-315-route-select-check.jsonl).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  coordination/drafts/round-296-square-order-control-check.py \
  --prime 10009 100049 1032193 --square 103 317 1009 --side 1 -1
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-315-route-select-check.py
~~~

## Proof

Since \(-1\in H\), both \(u\) and \(-u\) are in the multiplier domain. Off \(u=\pm1\), all three symbols are nonzero and
\[
 s(u)s(-u)=\chi((1-u)(1+u))=s(u^2).
\]
At least one of the three is positive. Bound the minimum in \(M(v)\) by the sum of the three powers whose symbols are positive, counting only the positive positions. A given positive frequency occurs at most once in the first position, once in the second, and twice in the third. Plancherel therefore gives
\[
                    M(v)/4\le\|\Pi v\|^2. \tag{1}
\]
This counting bound applies to every \(v\), with no physical support condition. R297 used the same sign identity for affine doubling and physical parity. The parity-convolution argument used the product of the three Fourier coefficients. Here the minimum measures coincident *squared mass* at all amplitudes and enters the original credit calculation directly. [R297 audit](gpt-independent-audit-297.md) and [parity-convolution calculation](../coordination/roadmaps/delayed-window-negative-parity-convolution.md).

The cold update gives \(\Pi\delta_t=\Pi A_t\) because \(\Pi K=\Pi\). In particular \(\Pi(f+h)=\Pi\delta_t\), including the entire soft mark. Independently, \(2\Pi=I-J+K\) and \(\langle f,h\rangle=P\) give
\[
 P+\langle f,Kh\rangle-\langle f,Jh\rangle
   =2\langle\Pi f,\Pi h\rangle .
\]
Consequently the difference asked about has the exact form
\[
 \|\Pi\delta_t\|^2-D_t(R)
     =\|\Pi h\|^2+\bigl(\|\Pi f\|^2-M(f)/4\bigr)\ \ge 0. \tag{2}
\]
The two terms on the right are separately nonnegative by (1). This proves the stated inequality, including empty receivers and threshold ties. The same proof applies on ordinary genuine squares. Under reversal the symbol product equals the *negative* of the oriented symbol at \(u^2\). In a square extension the nonidentity elements of \(\mathbb F_r^\times\) have positive ordinary sign, so \(u\in\mathbb F_r^\times\setminus\{\pm1\}\) gives three negative reversed signs. This identifies the failed proof step algebraically.

At \(b=4T\), the audited speed estimate \(\|\delta_b\|^2=O(T^{-1/2})\) makes the upper bound in (2) subcritical uniformly in \(R\). Neither a terminal sign mask for the whole orbit nor a prefix maximum enters (2). [R314 speed estimate](gpt-independent-audit-prime-signed-negative-work-314.md).

## What is still unpaid

Write \(E_{\rm ret}=-\langle f,(K-J)h\rangle-P\). At the original horizon (2) forces
\[
 E_{\rm ret}\ \ge\ M(f)/4+\|\Pi h\|^2-O(T^{-1/2}).
\]
For instance, receivers with \(M(f)\ge\|f\|^2/2\) and \(\|f\|^2\ge c\sqrt T\), \(c>0\) fixed, require at least \(\|f\|^2/8-O(T^{-1/2})\) from this signed return after price. The first unpaid term on that branch is an **upper** estimate for \(E_{\rm ret}\) on the actual prime fields. Receivers with small common Fourier mass still need a separate source of control. The inequality gives no fixed fraction of the signed R287 (7) main term and closes no registered branch. The R314 signed sum, \(N_b=o(\sqrt T)\), and the original first credited tail remain open. [R311 transfer](gpt-one-sided-cold-energy-reduction-311.md) and [R314 closeout](round-314-acceptance.json).

Proved: The full-price bound (2) holds for every ordinary prime, prefix in the stated window and receiver subset. This is an unaudited diagnostic.
Retired: Extending the three-frequency charging step to both orientations. Its discriminating input is orientation, and reversal negates the product law.
Next question ranked first: For each fixed \(\eta>0\), on ordinary primes with \(R=G\setminus\{0\}\), \(t=b\), and \(M(f)\ge\|f\|^2/2\), is \(E_{\rm ret}\le\|f\|^2/16+o(\sqrt T)\)?
