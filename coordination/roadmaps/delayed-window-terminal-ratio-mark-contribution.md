# The marked contribution to the terminal opposite-sector pairing

The opposite-sector pairing of the complete credit mean and a negative time mean recovers the original signed value through the marked coordinate. Removing that coordinate from the means before projection leaves a quarter of the original value in the pairing. An operator-norm test based only on the sign projections inherits the large values of the signed ratio profile. The deductions await independent review.

## Splitting the actual means before projection

Keep \(p\equiv1\bmod4\), \(n=(p-1)/2\asymp T^3\), \(R=T^{1/4}\), and \(s\asymp\sqrt T\). Let \(q\) be the [signed relative frequency profile](delayed-window-terminal-ratio-credit-pairing.md#mean-square-of-the-translated-signed-sum), with the physical short-relation and positional inversion cuts. In particular

\[
 \|q\|_\infty=O(1),\qquad \|q\|_2=O(\sqrt n/s),\qquad
 \sum_x q(x)=0.
\]

Use \(U=C/D\) for the actual full positive credit mean and \(N=N_J\) for an actual negative mean over an interval \(J\) of length \(L\gtrsim R^2\), as in the [same-floor product calculation](delayed-window-terminal-ratio-credit-pairing.md#the-original-credit-mean-and-an-actual-negative-time-mean). Write

\[
 p_\pm=P_\pm e_0,\qquad \gamma_\pm=p_\pm(0)=\tfrac12+O(n^{-1/2}),\qquad
 A=P_+U,\quad B=P_-N .
\]

Away from the mark, \(\|p_\pm\|_{\infty,\rm bulk}=O(n^{-1/2})\) by the flat kernel bound. Split the two inputs before projection by setting

\[
 A_m=U(0)p_+,\quad A_c=P_+(U-U(0)e_0),\qquad
 B_m=N(0)p_-,\quad B_c=P_-(N-N(0)e_0).
\]

The row masses are \(O(\sqrt n)\). The identities \(U=JU+KU+2P_-U\) and \(N=JN-KN+2P_+N\) at the mark, together with the flat entries, bound \(U(0),N(0)=O(1)\). The wrong sectors have norms \(O(R/T)\) and \(O(R/L)\), respectively. At the mark this gives

\[
 \begin{aligned}
 A_m(0)&=\gamma_+U(0),&
 A_c(0)&=(1-\gamma_+)U(0)+O(n^{-1/2}+R/T),\\
 B_m(0)&=\gamma_-N(0),&
 B_c(0)&=(1-\gamma_-)N(0)+O(n^{-1/2}+R/L).
 \end{aligned}                                                     \tag{1}
\]

The complete switching loss gives
\(\sum_{x\ne0}U(x)N(x)=O(\tau+R^2/L)\) and \(U(0)N(0)=1+O(R/\sqrt L)\), with \(\tau=1/T\). To replace \(U N\) by \(A B\) in the bulk sum against \(|q|\), write \(A B-U N=(A-U)B+U(B-N)\). The wrong sectors cost \(O(R^2/T+R^2/L)\) using \(\|q\|_\infty\). The constant parts cost \(O(R/s)\) using \(\|q\|_2\), the second norms of \(U,B\), and the constant heights \(O(n^{-1/2})\). Hence

\[
 \sum_{x\ne0}|q(x)A(x)B(x)|\ll\tau+R^2/L+R/s .                    \tag{2}
\]

Every bulk product involving \(A_m\) or \(B_m\) costs \(O(R/s)\) in the same weighted absolute norm, since the explicit column is \(O(n^{-1/2})\) there and the other factor has second norm \(O(R)\). Subtracting these products from \(A B\) also proves (2) for \(A_c B_c\). Thus for each \(\alpha,\beta\in\{m,c\}\) one has

\[
 \boxed{\quad
 \sum_x q(x) A_\alpha(x) B_\beta(x)
 =w_{\alpha,+}w_{\beta,-}\,q(0)
  +O\!\left(\tau+\frac{R^2}{L}+\frac{R}{\sqrt L}+\frac{R}{s}\right),
 \quad}                                                           \tag{3}
\]

where \(w_{m,\pm}=\gamma_\pm\) and \(w_{c,\pm}=1-\gamma_\pm\). In particular each of the four pieces has leading coefficient \(1/4\) for \(L/R^2\to\infty\). For \(J=I\) the marked product error is \(O(T^{-1/2})\) by the exact same-interval loss, so the error in (3) is \(O(T^{-1/4})\).

The truly unmarked projected rows are \(A-(A(0)/\gamma_+)p_+\) and \(B-(B(0)/\gamma_-)p_-\). These have zero marked entries. Their pairing against \(q\) is \(O(\tau+R^2/L+R/s)\) by the same bulk estimates. Inserting either such root-zero row alone also gives this bound. Thus a root-zero estimate at this scale loses the entire critical value in the previous signed test.

## The explicit sign-pair count

Let \(\kappa(z)=\chi(1-z)\) on \(Q\), and use counting convolution on \(Q\). The nonunitary transform of \(p_+p_-\) is exactly

\[
 {\cal F}(p_+p_-)(r)
 =\frac1n\bigl(\mathbf1_{\kappa=+1}*\mathbf1_{\kappa=-1}\bigr)(r)
 =\frac{n-2+\mathbf1_{r=1}-(\kappa*\kappa)(r)}{4n}.                \tag{4}
\]

Indeed \(\mathbf1_{\kappa=\pm1}=(1-\mathbf1_{1}\pm\kappa)/2\), and the two linear terms cancel in the convolution. At \(r=1\) the numerator vanishes by \(\kappa(z^{-1})=\kappa(z)\). At \(r\ne1\) the [complete two-column sum](delayed-window-passage-receiver-static-diagonals.md#the-complete-multiplier-on-each-physical-offset) gives \((\kappa*\kappa)(r)=O(\sqrt p)\). Thus this particular opposite-sector weight is \(1/4+O(p^{-1/2})\) on every nonidentity ratio. Its constant part reproduces \(q(0)/4\), and the centered part costs \(O(1/s)\) by the relative-frequency Parseval bound. The decomposition in (3) shows the same leading coefficient even for the two actual inputs stripped of their raw marks.

## A norm obstruction for the projected weight

Let \(M_q=P_+\operatorname{diag}(q)P_-\). Using the two unit projected columns at an arbitrary physical site \(h\), the \(h\) term in the bilinear form is \(\sqrt{\gamma_+\gamma_-}\,q(h)\). The rest costs \(O(1/s)\) since both columns are \(O(n^{-1/2})\) there and \(\|q\|_1\le\sqrt n\|q\|_2\). Consequently

\[
 \|M_q\|_{\rm op}\ge \sqrt{\gamma_+\gamma_-}\,\|q\|_\infty-O(1/s).
 \tag{5}
\]

There is also a full squared-norm identity. For real \(q\), the trace of \(M_q^*M_q\) is the sum of \(q(x)q(y)P_+(x,y)P_-(x,y)\). Entrywise \(4P_+\odot P_-=(I-J)\odot(I-J)-K\odot K\). Since \(q\) has mean zero, the first term contributes \((1-2/n)\|q\|_2^2\). The nonconstant multiplier of \(K\odot K\) is \(n^{-1}(\kappa*\kappa)(r)\), so (4) bounds the other term by \(O(p^{-1/2}\|q\|_2^2)\). Thus

\[
 \|M_q\|_{\rm HS}^2=(1/4+O(p^{-1/2}))\|q\|_2^2.                   \tag{6}
\]

The signed high-band test requires \(q(0)\gg1\), and (5) makes a small operator-norm estimate on \(M_q\) impossible in that case. Equations (2)–(4) locate the reason in the actual pairing: the original signed ratio value comes from the marked products, including after the raw marks are deleted. The time-mean sector substitution supplies a normalization identity at leading order. Cancellation in the original signed fourth moment on the actual high-credit sets and the first delayed tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-terminal-ratio-mark-check.py) uses both actual activation means on the charged interval at \(p=97,229,997\) and a prescribed quartet for \(q\), with the full positional cut at \(p=97\). It checks the sum of the four terms in (3), the exact sign count in (4), and the trace calculation in (6). The largest absolute sign-count error was below \(2.3\times10^{-16}\), and the largest squared-norm identity error was below \(1.2\times10^{-13}\). At \(p=997\), the four marked coefficients of the products were approximately \(0.249,0.224,0.226,0.203\). These finite readings check the decomposition at the given orders.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-terminal-ratio-mark-check.py
~~~
