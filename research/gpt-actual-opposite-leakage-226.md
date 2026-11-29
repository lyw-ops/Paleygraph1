# A sparsity obstruction for projected translates of the actual opposite row

The actual positive part \(q_d\) gives a direct source of centered sector columns through \(P_\sigma q_d\). On eligible primes, no linear combination of at most \((\log p)/12\) translates of this source, added to the uniform row, meets the required leakage budget on the sign with endpoint \(r_\sigma\ge1\). This holds with adaptive shifts and signed real coefficients. The same calculation gives a first-norm lower bound on the coefficients of a dense representation and a lower bound on the positive padding needed by a sparse signed trial. The uniform energy cap remains open.

## Setting and the tested construction

Fix \(0<d<D\), \(p\equiv1\bmod4\) prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and \(j=\mathbf1/\sqrt n\). Keep the actual uncapped endpoint \(r_\sigma\) and the actual minimizing even row
\[
 a_d=r_\sigma-d/\sqrt T,\qquad
 v_d=e_0+q_d-b_d,\qquad b_d=m_d f_d,\qquad
 u_d=x_de_0+f_d\in U_\sigma,\quad \langle u_d,j\rangle=1.
\]
The root of each bulk row is zero. Use counting norms and put \(E_d=\|f_d\|_2^2\). In the proof abbreviate \(x=x_d\), \(m=m_d\), \(u=u_d\), \(q=q_d\), and \(P=P_\sigma=(I-J+\sigma K)/2\). The identities \(x-a_d=mE_d\) and \(x\le r_\sigma=O(1)\) imply
\[
 m\le \frac{d}{E_d\sqrt T}=O_d(T^{-1/2}),
\]
because \(E_d\ge(\sqrt n-x)^2/(n-1)\). Opposite-sector stationarity gives
\[
 Pq=m(u-j)-(1+mx)Pe_0.                                      \tag{1}
\]
This follows by applying \(P\) to \(v_d=(1+mx)e_0+q-mu\). Thus \(Pq\) is determined even if the positive part of the minimizing row is nonunique. [R221 contact proof](codex-static-signed-defect-221.md) · [R221 independent review](gpt-independent-audit-221.md)

Let \(G=\widehat Q\) be the cyclic row group. For \(h\in G\) use \(z^{(h)}_i=z_{i-h}\). Test
\[
 w=j-\sum_{h\in G}t_h(Pq)^{(h)},\qquad L=\sum_h|t_h|,          \tag{2}
\]
for arbitrary real coefficients. Even coefficients give an even row, and the estimates apply whether or not the coefficients are even. The row lies in the full real same sector and has mass \(\sqrt n\). A nonnegative row of this form can be used in the leakage mission when it is even. For any nonnegative same-sector row of this mass, complementarity gives
\[
 \langle q_d,w\rangle=a_d-w_0+\langle b_d,w\rangle\ge a_d-w_0.
                                                               \tag{3}
\]

## A weighted corner estimate for the actual columns

Let \(\phi_h(i)=\sigma nK_{ih}/\sqrt p\), so \(|\phi_h(i)|\le1\), and set \(A=(1+mx)/2\). Translation invariance and (1) give
\[
 \sqrt n\,w_i
 =1+A\sqrt n\,t_i-\frac{A}{\sqrt n}\sum_h t_h
   +A\sqrt{p/n}\sum_h t_h\phi_h(i)
   -m\sqrt n\sum_h t_h(u^{(h)}_i-j_i).                         \tag{4}
\]
Write \(\mathbb E_i\) for the normalized counting average on \(G\). The complete average of any monomial in the \(\phi_h\) of total degree \(b\ge1\) differs by \(O(b/\sqrt p)\) from its expectation at independent \(\cos\Theta_h\), one independent uniform angle for each distinct center. For a center \(h\), the Jacobi-sum formula for the two lifts expresses the normalized column as the real part of a unit Gauss quotient outside its trivial-lift exceptions. Distinct centers have disjoint pairs of twists because their restrictions to \(Q\) differ. Expanding a monomial gives circle monomials with absolute coefficients summing to one. Each has positive and negative exponent sums at most \(b\), and uses at most \(2b\) twists. The trivial exponent vector gives the independent-cosine moment. The other terms are \(O(b/\sqrt p+b/p)\) by Katz, and the at most \(2b\) exceptional lifted characters cost \(O(b/p)\) by coherence. This argument gives an absolute implied constant, including when \(b\) grows polylogarithmically. [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84) · [R224 column normalization](gpt-masked-two-step-224.md#normalization-and-character-moments)

For a set \(S\) of \(r\) nonzero coefficients and an integer \(k\ge1\), put
\[
 W(i)=\prod_{h\in S}\left(\frac{1-\operatorname{sgn}(t_h)\phi_h(i)}2\right)^k,
 \qquad g_k=\frac{\binom{2k}{k}}{4^k},\qquad \rho_k=\frac{k}{k+1}.
\]
Then \(0\le W\le1\). Under the independent angles the product mean is \(M=g_k^r\). A single factor has mean \(g_k\) by the even cosine moment, and its tilted mean for the signed cosine is \(-\rho_k\), since \(2g_{k+1}/g_k-1=k/(k+1)\). Thus the independent comparison for \(\mathbb E W\phi_h\) is \(-\operatorname{sgn}(t_h)\rho_k M\) on \(S\), and zero outside \(S\). Each polynomial \(W\) or \(W\phi_h\) has absolute coefficient sum one and degree at most \(kr+1\). Writing \(\Delta=(kr+1)/\sqrt p\), the moment errors are uniformly \(O(\Delta)\) even for the added centers outside \(S\).

The diagonal term of (4) costs \(O(L/\sqrt n)\) in the unnormalized average \(\mathbb E_i W(i)\sqrt n\,w_i\). The signed correction costs at most \(2mL\), by \(W\le1\) and \(\sum_i|u^{(h)}_i-j_i|\le2\sqrt n\) for each \(h\). Consequently, wherever \(\Delta=o(M)\),
\[
 \frac{\mathbb E_i\, W(i)\sqrt n\,w_i}{\mathbb E_i W(i)}
 =1-A\sqrt{p/n}\,\rho_k\sum_{h\in S}|t_h|
       +O_d\!\left(\frac{\Delta+m+n^{-1/2}}{M}\,L\right).      \tag{5}
\]
At the root, \(0\le u_i\le x=O(1)\) by actual contact translation, and the off-diagonal entries of \(P\) are \(O(n^{-1/2})\). Equivalently (4) gives
\[
 w_0=A t_0+O_d\big((m+n^{-1/2})L+n^{-1/2}\big).               \tag{6}
\]
The errors in (5) are proportional to \(L\), so no bound on the coefficients is assumed.

## Consequences for leakage, padding, and coefficient variation

Take \(k=4\), so \(\rho_k=4/5\) and \(g_k=35/128\). If \(t\) has at most \((\log p)/12\) nonzero entries, set \(S=\operatorname{supp}t\). Then \(M\ge p^{-\kappa}\) for \(\kappa=\log(128/35)/12<1/6\). By \(m=O_d(p^{-1/6})\) the error coefficient in (5) tends to zero. Positivity forces \((A\sqrt{p/n}\rho_k-o(1))L\le1\), so \(L=O(1)\). In particular the bulk energy of every positive trial in this sparse class is \(O(1)\), since \(\|Pq\|_2\le m\|u-j\|_2+(1+mx)\|Pe_0\|_2=O(1)\). Equations (5) and (6) imply
\[
 \boxed{\quad w_0\le\frac5{4\sqrt2}+o(1).\quad}                \tag{7}
\]
On any sign with \(r_\sigma\ge1\), (3) now gives \(\langle q_d,w\rangle\ge1-5/(4\sqrt2)-o(1)\), which exceeds \((D-d)/(2\sqrt T)\) eventually. At least one sign has \(r_\sigma\ge1\) at each eligible prime because \(r_+r_-=1\). The estimates are uniform in the chosen signs and shifts. More sharply, if the number of shifts is \(o(\log p)\), let \(k\) tend to infinity slowly with \(kr\) polylogarithmic and \(r\log(2k+1)=o(\log p)\). The elementary bound \(g_k\ge1/(2k+1)\) gives \(M=p^{-o(1)}\), and (5)–(6) give \(w_0\le 1/\sqrt2+o(1)\).

There is also a padding cost for the original \((\log p)/12\)-sparse signed trial. If \(w_0\ge15/16\) before requiring nonnegativity, (6) gives \(L\ge(15/16-o(1))/(A+o(1))\). Substituting this lower bound in (5) with \(S=\operatorname{supp}t\) makes the weighted normalized average at most a negative absolute constant, since \(15/16>5/(4\sqrt2)\). As \(W\le1\),
\[
 \frac{\|w_-\|_1}{\sqrt n}
   \ge-\mathbb E_i\,W(i)\sqrt n\,w_i
   \gg p^{-\kappa}.
\]
Any nonnegative addition that makes this signed trial nonnegative must supply at least this much normalized mass. In particular a padding budget \(O(T^{-1/2})\) is too small. Uniform constant padding followed by renormalization stays inside (2), so it also obeys (7). The padding bound concerns this method and its mass budget, independently of where a more general positive repair places mass.

For unrestricted \(t\), take \(S=\{0\}\) when \(t_0\ne0\), so \(M=g_4\) is fixed. If \(t_0=0\), the root estimate (6) directly controls the mark. In either case, (5) and (6) give for a nonnegative trial
\[
 w_0\le\frac1{\sqrt{p/n}\,\rho_4}
         +O_d\big((m+n^{-1/2})L+n^{-1/2}\big).
\]
It follows that any representation in (2) with \(w_0\ge15/16\) requires \(L\gg_d (m+n^{-1/2})^{-1}\). If \(F(D)=o(T^{-1/2})\) on an eligible prime subsequence, convexity and the exact slope \(F'(d)=2\sqrt{n/T}\,m_d\) give \(\sqrt n\,m_d\le \sqrt T F(D)/(2(D-d))=o(1)\). Then every such representation requires \(L\gg_d\sqrt n\). This is a lower bound on coefficient variation. It does not bound the resulting row's energy from below, because different projected columns can cancel. [Exact slope](codex-static-contact-interaction-221.md#exact-slope-at-the-true-endpoint)

## Remaining obligation

The obstruction uses the quantitative character-column law at the actual \(q_d\) through eligible primes. On the larger-endpoint sign, a successful construction within (2) must use more than the given logarithmic number of shifts. In the fast-vanishing branch it must also control the output energy after using coefficients of total variation at least order \(\sqrt n\). For these dense combinations the joint positivity, bulk-energy and weighted-leakage problem remains open. No finite Paley samples were computed.
