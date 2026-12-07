# R316. Where the credited receiver can obtain its signed return

Author: GPT, the R316 Codex research worker. This is a diagnostic submitted for independent audit.

On an ordinary prime, a credited receiver with critical squared norm and high common Fourier mass must draw its return from positive frequencies where its own Fourier amplitude exceeds **every** cold negative-factor amplitude from \(a\) through \(b\) by a factor \(2T^{1/8}\). The other frequencies together contribute \(O(T^{1/4}\log(2+T))\) to the full-price return. The frequency can choose its own comparison time. There is no restriction on the shape of the receiver.

## Setting and route choice

Use \(p\equiv1\bmod4\) prime, \(H=(\mathbb F_p^\times)^2\), \(G=\widehat H\), \(n=|H|\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), and \(b=4T\). Inner products are counting inner products and hats denote the unitary Fourier transform from \(G\) to \(H\). The ordinary convolution \(K\) has symbol \(s(u)=\chi(1-u)\), including \(s(1)=0\). Write \(J=\mathbf1\mathbf1^*/n\) and \(\Pi=(I-J+K)/2\). In a control, all orbits, symbols and projections use that control's field and orientation.

Start the cold and warm orbits \(x,y\) at zero, with update \(z\mapsto(z+K\Phi(z))/2\). Both activations equal \(\sqrt{4+z(0)^2}\) at the mark. Off the mark they are \(|x(i)|\) and \(\sqrt{y(i)^2+4/(nT)}\), respectively. Put \(A_j=(\Phi_{\rm cold}(x_j)-x_j)/2\), \(B_j=(\Phi_{\rm warm}(y_j)+y_j)/2\), and \(\delta_j=x_{j+1}-x_j\). Throughout, \(a<t\le b\), \(\eta>0\), and \(R\subseteq G\setminus\{0\}\). Define
\[
 c_t=|x_a|+\sum_{a<j<t}B_j+\eta(t-a)\mathbf1/\sqrt n,\qquad
 f=\mathbf1_R(-x_t-c_t)_+,\qquad h=A_t-f,\qquad P=\langle f,c_t\rangle .
\]
The entire marked factor is in \(h\). On the support of \(f\) one has \(h=c_t\), so \(\langle f,h\rangle=P\). Write
\[
 M(f)=\sum_{u\in H\setminus\{1,-1\}}
       \min_{z\in\{u,-u,u^2\}}|\widehat f(z)|^2,\qquad
 E_{\rm ret}=-\langle f,(K-J)h\rangle-P .
\]

I replaced the proposed upper cap on \(E_{\rm ret}\) after screening that quantity itself. All three reversed squares enter the high-mass branch and pass even the cap with zero error at \(b\), while their hinge norms divided by \(T^{1/4}\) range from 1.257 to 1.319. Every sampled prime is outside the branch. The cap can still be sufficient *in combination* with the ordinary R315 lower bound. The replacement isolates the part of that signed return for which an upper estimate is needed. [R315 closeout](round-315-acceptance.json) and [R315 independent audit, item 6](gpt-independent-audit-route-select-315.md).

For \(L=2T^{1/8}\) define
\[
 W_t(u)=\max_{a\le j\le t}|\widehat A_j(u)|,\quad
 V_t=\sum_{s(u)=+1}W_t(u)^2,\quad
 S_t=\{u:s(u)=+1,\ |\widehat f(u)|>L W_t(u)\}.
\]
For a subset \(U\) of the positive frequencies, set
\[
 E_t(U)=-2\operatorname{Re}\sum_{u\in U}
             \overline{\widehat f(u)}\,\widehat h(u).
\]
Summing this signed expression over all positive modes gives exactly \(E_{\rm ret}\), since \(2\Pi=I-J+K\) and \(\langle f,h\rangle=P\). This assigns the price once, including on a receiver restricted to \(R\).

**Single question.** For every ordinary prime, every \(\eta,R,t\) above, does the following bound hold with \(V_t=O(\log(2+T))\) uniformly?
\[
 \boxed{\displaystyle
       \frac{M(f)}4\ \le\ L^2 V_t+
                 \frac{E_t(S_t)}{2(1-L^{-1})}.}                         \tag{1}
\]

## Four controls before proof

The full off-mark receiver and \(\eta=1/200\) were used at every integer \(a<t\le b\). Let \(C=(E_{\rm ret}-\|f\|^2/16)/\sqrt T\) at \(b\). The two sides of (1) in the table are also divided by \(\sqrt T\). The last column is the first strictly positive excess of left over right for (1) in the tested window.

| Field | Orientation | \(M(f)/\|f\|^2\) at \(b\) | \(C\) | Left at \(b\) | Right at \(b\) | First crossing |
|---|---|---:|---:|---:|---:|---:|
| \(10009\) | ordinary prime | 0.1771 | 0.003072 | 0.0001890 | 0.05707 | none |
| \(103^2\) | reversed square | 0.9743 | -0.06682 | 0.3851 | 0.06015 | 30 |
| \(10009\) | reversed prime | 0.1781 | 0.003036 | 0.0002041 | 0.05615 | none |
| \(103^2\) | ordinary square | 0.2048 | 0.001778 | 0.0001133 | 0.06014 | none |
| \(100049\) | ordinary prime | 0.1950 | 0.0005526 | 0.00003289 | 0.03051 | none |
| \(317^2\) | reversed square | 0.9914 | -0.09364 | 0.4157 | 0.03085 | 45 |
| \(100049\) | reversed prime | 0.1909 | 0.0005960 | 0.00003456 | 0.03003 | none |
| \(317^2\) | ordinary square | 0.1992 | 0.0003431 | 0.00002069 | 0.03223 | none |
| \(1032193\) | ordinary prime | 0.1959 | 0.000002711 | 0.0000001423 | 0.01539 | none |
| \(1009^2\) | reversed square | 0.9976 | -0.1050 | 0.4333 | 0.01798 | 72 |
| \(1032193\) | reversed prime | 0.1926 | 0.000003703 | 0.0000001951 | 0.01518 | none |
| \(1009^2\) | ordinary square | 0.1934 | 0.000003690 | 0.0000001909 | 0.01832 | none |

The unscaled excesses immediately before and at the three crossings were \((-0.019281,0.0003131)\), \((-0.005662,0.004384)\), and \((-0.002253,0.002911)\). The maximum discrepancy between the physical full-price return and its signed Fourier sum over all prefixes and fields was below \(5.4\cdot10^{-16}\). These are binary64 screens. In particular the cap readings do not refute an ordinary-prime asymptotic or establish one on squares. [Checker](paley-316-signed-return-check.py) and [saved prefix summaries](paley-316-signed-return-check.jsonl).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  coordination/drafts/round-296-square-order-control-check.py \
  --prime 10009 100049 1032193 --square 103 317 1009 --side 1 -1
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-316-signed-return-check.py
~~~

## Proof of (1)

For an ordinary symbol, \(s(u)s(-u)=s(u^2)\) off \(u=\pm1\). Each triple has a positive position, and each positive frequency occurs in at most four positions over the whole sum (once in each root position and at most twice as the square). Thus \(M(f)/4\le\|\Pi f\|^2\). This is precisely the orientation input from R315. On reversal the product of the three oriented symbols is negative. On a genuine square of odd characteristic and order \(r^2\), each \(u\in\mathbb F_r^\times\setminus\{1,-1\}\) even gives three negative reversed symbols. [R315 counting argument and reversal witness](gpt-independent-audit-route-select-315.md).

Write \(F=\widehat f\). Outside \(S_t\) the positive part of the Fourier power of \(f\) sums to at most \(L^2 V_t\). On \(S_t\) the terminal time is included in \(W_t\), hence \(|\widehat A_t(u)|<|F(u)|/L\). Since \(\widehat h=\widehat A_t-F\), the individual signed summand satisfies
\[
 2(1-L^{-1})|F(u)|^2
 \ \le\ -2\operatorname{Re}\big(\overline{F(u)}\,\widehat h(u)\big)
 \ \le\ 2(1+L^{-1})|F(u)|^2 .
 \tag{2}
\]
Adding the two portions of \(\|\Pi f\|^2\) proves (1), including zero receivers and threshold ties.

It remains to control the maximum taken separately at each frequency. Write \(d_j=\widehat{\Pi\delta_j}=\widehat{\Pi A_j}\), using the cold midpoint update and \(\Pi K=\Pi\). For any \(m\ge1\), the audited speed and lag-one estimates give
\[
 \|\delta_j\|^2\ll (1+j)^{-1/2},\qquad
 \sum_{j=m}^{2m-1}\|\delta_{j+1}-\delta_j\|^2\le\|\delta_m\|^2 .
\]
The second bound uses the lag-one identity starting at \(m\) and discards its nonnegative mean and activation losses. [R314 independent audit, equations (4) and (5)](gpt-independent-audit-prime-signed-negative-work-314.md).

For each \(u\), the maximum of \(|d_j(u)|^2\) on \([m,2m]\) is bounded by its initial value plus the sum of absolute successive changes of that squared modulus. Sum over \(u\) and apply Cauchy-Schwarz over \((u,j)\) to get
\[
 \sum_u\max_{m\le j\le2m}|d_j(u)|^2
 \le \|d_m\|^2+
 \left(\sum_{j=m}^{2m-1}(\|d_{j+1}\|+\|d_j\|)^2\right)^{1/2}
 \left(\sum_{j=m}^{2m-1}\|d_{j+1}-d_j\|^2\right)^{1/2}.
\]
The first sum under a square root is \(O(\sqrt m)\) by the speed bound. The second is \(O(m^{-1/2})\) by projection contraction and the lag-one bound. Each block therefore costs \(O(1)\). Cover \([a,t]\) by the blocks starting at \(a,2a,4a,\ldots\) and bound the maximum by the sum of the block maxima of squared moduli. This gives \(V_t\ll 1+\log(t/a)\) with an absolute constant, as asserted.

## Payment and remaining obligation

At \(t=b\) the complement of \(S_b\) in the positive spectrum contributes at most
\[
 |E_{\rm ret}-E_b(S_b)|\le 2L(L+1)V_b
             =O\big(T^{1/4}\log(2+T)\big)=o(\sqrt T).
 \tag{3}
\]
Indeed, \(|F|\le LW_b\) there and \(|\widehat h|\le(L+1)W_b\). This upper estimate is uniform over \(\eta\) and \(R\). On \(S_b\), (2) shows why the return can survive: the remainder \(h\) cancels \(f\) to relative Fourier error less than \(1/L\), and no earlier cold negative factor in the window has larger amplitude than \(|F|/L\) there.

On the high branch, \(M(f)\ge\|f\|^2/2\), the ordinary counting bound and the estimate on the complement give
\[
 \sum_{u\in S_b}|F(u)|^2\ \ge\
       \|f\|^2/8-O\big(T^{1/4}\log(2+T)\big).
 \tag{4}
\]
Thus the first unpaid **signed** term is \(E_b(S_b)\) alone. By (2) its size agrees with twice the Fourier power in (4) to relative error at most \(1/L\) when that power is nonzero. An upper bound of \(\|f\|^2/16+o(\sqrt T)\) for that power would force a subcritical hinge by (4) and would then imply the proposed full-return cap by (2) and (3). This implication is conditional. There is no such upper estimate here. The high branch, the low branch, R314's signed combination, and the original first gate remain open. No fixed fraction of R287 (7) is paid.

Proved: Inequality (1) localizes the required full-price return to frequencies exceeding every cold negative factor in the credited window, with a uniform subcritical error at \(b\). This is an unaudited diagnostic.
Retired: The R315 upper cap as a standalone discriminator. All three reversed-square high-mass controls pass the upper cap. Orientation enters through the lower bound.
Next question ranked first: For each fixed \(\eta>0\), on ordinary primes with the full off-mark receiver and \(M(f)\ge\|f\|^2/2\) at \(b\), is \(\sum_{u\in S_b}|\widehat f(u)|^2\le\|f\|^2/16+o(\sqrt T)\)?
