# A shallow receiver block forced by a large priced first norm

Use the genuine R295–R296 cold and warm zero starts \(x,y\), the original \(S=\{g>0\}\), \(H=\|g\|\ge\varepsilon N\), \(v=g/H\), \(\theta=\eta(b-a_0)/\sqrt n\), \(N=T^{1/4}\), and the full price \(\pi_i\). Here \(b=4T\), \(a_0=\lfloor\sqrt T\rfloor\), and the original prime limsup is at each sufficiently large fixed \(M\) before \(M\to\infty\). Put \(h_i=\pi_i+(1-\delta)g_i\) for fixed \(0<\delta<1\), \(Y=-K(a_{\rm keep}(A_b-A_{a_0}))\), and \(w_i=Hv_i^2/h_i\) on \(S\). This draft treats the large first-norm range and awaits independent review. [Original prices and sender](../../research/gpt-physical-sender-squared-receiver-mass-296.md)

## Choose a dense shallow block before testing \(Y\)

Suppose \(\sum_{i\in S}w_i\ge\kappa N^3\) for fixed \(\kappa>0\). This includes the range where the price-weighted probe on the original strictly successful rows has \(\Lambda\) comparable to \(N\). Since \(\pi_i\ge\beta_i+\theta/4\), the prices on \(S\) are positive. Also \(|S|\ll_\eta\sqrt n\), \(r_i=-x_b(i)>\theta\), and
\[
               r_i=g_i+|x_{a_0}(i)|+\Omega_i+\theta,
 \qquad \Omega_i=\sum_{a_0<s<b}C_s^y(i).
\]
First discard \(h_i>C_h\theta\). The discarded first norm is at most \(H/(C_h\theta)=O_\eta(N^3/C_h)\). Next discard \(g_i<c_g\theta\). Since \(w_i\le g_i/((1-\delta)H)\), this costs \(O_{\eta,\varepsilon,\delta}(c_gN^3)\). On the remaining rows \(w_i=O_{\eta,\delta}(C_hN^{-3})\). The tail \(r_i>C_r\theta\) has \(O_\eta(\sqrt n/C_r^2)\) sites by the terminal squared energy bound, so its first-norm cost is \(O_{\eta,\delta}(C_hN^3/C_r^2)\). Choose \(C_h\) large, \(c_g\) small and \(C_r\) large in this order. Positive first norm of order \(N^3\) remains. The surviving even set \(B\) has \(|B|\asymp\sqrt n\), and its rows obey
\[
 c_g\theta\le g_i,\qquad \theta/4\le h_i\le C_h\theta,\qquad
 \theta<r_i\le C_r\theta,\qquad |x_{a_0}(i)|,\ \Omega_i\le C_r\theta.    \tag{1}
\]
The selection uses the original depths and prices. The full \(\pi_i\), including its signed terms, still determines \(h_i\).

The accepted \(v\)-weighted calibration \(\limsup_{p\ {\rm qual}}\|Y-g-\pi\|_{v,1}/N\ll_\eta M^{-1}\) on \(S\) gives a separate consequence for \(B\). On \(B\), \(v_i\ge c_g\theta/H\). Therefore the number of rows with \(|Y_i-g_i-\pi_i|\ge\delta c_g\theta/2\), divided by \(\sqrt n\), has prime limsup \(O_{\eta,\kappa,\varepsilon,\delta}(M^{-1})\). All other rows in \(B\) have \(Y_i>h_i\). Thus a bound on the number of successes in just the class (1), uniform at fixed sufficiently large \(M\), can address this range. This calibration is used only for the statement about success. [Accepted receiver calibration](../../research/gpt-independent-audit-295.md#optional-draft-3--common-sender-orientation-and-squared-receiver-mass)

## Both floors stay strictly negative on a genuine late strip

Let \(L_0=\lfloor c_0\sqrt T\rfloor\) for a small fixed \(c_0>0\), and \(m=b-L_0\). Both actual paths have step norm \(O(N^{-1})\) for \(m\le s\le b\). The same-start bound on \(\|y_b-x_b\|\) and the triangle inequality in counting norm yield
\[
 \left\|\max_{m\le t\le b}|x_t-x_b|\right\|_2+
 \left\|\max_{m\le t\le b}|y_t-x_b|\right\|_2
                  \ll 1+c_0 N .
\]
The maxima are coordinatewise. At most \(O_\eta((c_0^2+N^{-2})\sqrt n)\) rows can exceed \(\theta/2\) in either maximum. Choose \(c_0\) small relative to the lower bound on the size of \(B\). Remove these rows and choose an even subset \(D\) of the remainder with \(|D|\asymp\sqrt n\) and \(L_K|D|/\sqrt n\le1/4\), where \(L_K=\sqrt n\max_{ij}|K_{ij}|\). It can still be selected before testing \(Y\). On all of \(D\) and at every \(m\le t\le b\), both real states are at most \(-\theta/2\). The strip includes the full original late lag range \(1\le j\le q\) eventually, since \(q=\lfloor a_0/G\rfloor=o(\sqrt T)\). In the original early lag range, the drift \(\|x_{a_0-j}-x_{a_0}\|_2\le\sqrt{2j}\) and the bounded warm–cold gap imply one more optional deletion of \(o(\sqrt n)\) rows. For the remaining rows the two actual states differ from \(x_{a_0}(i)\) by at most \(G^{-1/8}\theta\) for all but \(O(G^{-1/8})\) of the lags in each original window. Indeed the average failed count over lags is \(O_\eta((q+1)G^{1/4}/\theta^2)\) by Markov, and discarding rows with failure fraction above \(G^{-1/8}\) costs \(o(\sqrt n)\). [Genuine same-start and speed bounds](../../research/gpt-independent-audit-294.md)

On this entire late strip the original gate summand \([y_t(i)]_+\) is zero on \(D\). The full warm factor obeys \(C_t^y(i)\le2/(nT\theta)\) there. Thus the warm occupation over \(m\le t<b\) on \(D\) has counting norm \(O_{\eta}(N^{-9})\). For \(E=D^c\) and \(P_D=(I+K_{DD})^{-1}\), the terminal and late values on \(D\) also satisfy the stationary exterior readout
\[
 x_t|_D=P_D K_{D,E}\phi^0(x_t)|_E+O_2(N^{-1}),\qquad
 y_t|_D=P_D K_{D,E}\phi^w(y_t)|_E+O_2(N^{-1})\quad(m\le t\le b).       \tag{2}
\]
Here \(O_2\) is in counting norm. The exact equations have errors \(-2P_D\delta_t^x|_D\) and \(2P_D(K_{DD}C_t^y|_D-\delta_t^y|_D)\), respectively. The inverse norm is at most \(4/3\). The common unit mark remains in \(E\). [Cold persistent receiver equation](round-296-persistent-receiver-spectral-reduction.md#the-cold-receiver-has-one-exact-propagation-matrix)

## Localize the earlier warm debit on the same block

For the original charged clocks before \(m\), use the genuine dyadic lag budget with slabs \([R,\min(2R,m))\) starting at \(R=a_0+1\). Average \(A_{s+j}^x,A_{s+j}^y\) over \(|j|\le h_R=\lfloor\min(R^{3/4}/\sqrt T,R/4,b-m)\rfloor\), obtaining \(D_{si}^x,D_{si}^y\), respectively. The lag products satisfy
\[
 \sum_{a_0<s<m,i\ne0}(D_{si}^x+D_{si}^y)C_s^y(i)=O(1)
\]
by summing the \(O(R/T)\) bounds on the two actual traces. On \(D\), let \(\beta^{(L)}\) keep the original three gates and also require \(\max(D_{si}^x,D_{si}^y)\le L/T\) and \([y_s(i)]_+\ge1/(LT^{3/2})\), where \(L\ge1\) is fixed. Then
\[
 0\le\beta-\beta^{(L)}\quad\text{on }D,\qquad
 \|(\beta-\beta^{(L)})|_D\|_1\ll_\eta T/L,\qquad
 \|(\beta-\beta^{(L)})|_D\|_2\ll_{\eta,\kappa,\varepsilon,\delta} N/\sqrt L .
\]
The two deletions cost \(O(T/L)\) from the lag budget and \(|D|\,b/(LT^{3/2})\), respectively. The late part was already zero. The second norm uses the per-row cap \(\beta_i\le\Omega_i\le C_r\theta\) in (1). Both \(\beta\) and the full price used to select \(D\) retain their original meaning. [Genuine dyadic contact budget](round-296-deep-price-common-exterior-time-gate.md#a-dyadic-lag-budget-for-all-four-physical-pairings)

For \(w_D=\mathbf1_D/\sqrt{|D|}\) the original hinge, (2), and the accepted counting bound \(\|(\Omega-\beta)|_S\|\ll_\eta 1+N/G\) give
\[
 \langle w_D,g\rangle=
 -\langle w_D,P_D K_{D,E}\phi^0(x_b)|_E\rangle
 -\langle w_D,|x_{a_0}|\rangle-\theta\sqrt{|D|}
 -\langle w_D,\beta^{(L)}\rangle
 +O_{\eta,\kappa,\varepsilon,\delta}(1+N/G+N/\sqrt L).
\]
The left side is \(\gg N\) by (1). Thus a uniform upper bound on the displayed exterior term by the displayed three payments, up to \(o(N)\) after allowing large \(L\), would exclude this large-first-norm branch. The signed exterior bound, smaller-first-norm branches and complete R287 (7) remain open. [Accepted counting estimate for the original debit](../../research/gpt-independent-audit-277.md)

## Finite replay

The 1024-bit Arb checker verifies both late-readout identities and the debit calculation on genuine \(p=389\) and \(p=2069\) rows using illustrative two-step strips and lag radius one. On the two \(p=389\) rows the original gated debit is zero. On the two \(p=2069\) rows it is about \(0.00103558\) in first norm. The illustrative cut \(L=1\) removes it, and \(L=128\) retains it. The largest finite late-readout errors in counting norm are approximately \(0.0108651\) and \(0.000749103\), respectively. The density and asymptotic errors come from the analytical estimates above. [Replay](round-296-diffuse-priced-receiver-negative-strip-check.py)
