**R279 gives a two-sided reduction of R278 (9). The verdict on (9) remains inconclusive.** Equation (11) preserves the original receiver allocation and bounds the change in the normalized remainder by \(O_\eta(M^{-1/2})\) after the prime limsup at fixed \(M\). This suffices to preserve the outer positive-part limsup. The missing estimate is on the signed flux that remains after localization.

### The exact quantity being compared

On each original receiver, the edge is \(f_{ij}=-K_{ij}D_j\mathbf1_{r_i s_j\le\ell/T}\). Its positive mass is adverse and its negative magnitude is favorable. The selector stages are
\[
m_0=\gamma\mathbf1_{|F|>h_0},\qquad
m_1=m_0\mathbf1_{W\le G^3|F|},\qquad
m_{2,i}=m_1\mathbf1_{|F|\le h_{R_i}}=\Gamma_{R_i}.
\]
Here \(W\) uses the original prefix, suffix and \(\alpha\)-weighted interior means. The row height cutoff acts on \(|F|\), while the product cutoff acts on \(r_i s_j\). Equality is retained at both upper cutoffs.

With \(A_i,N_i\) the unmasked sign masses and \(p_i,n_i\) the stage-two masses, the original fraction and debit are
\[
t_i=\min\!\left\{\frac{p_i}{A_i},\frac{n_i}{N_i},
  1-\frac1{2\sqrt M},\frac{b_i+\beta_i}{\theta+\beta_i}\right\},
\qquad
\rho_i=b_i+\beta_i-t_i(\theta+\beta_i),
\]
using fraction one for an empty sign class. The threshold is the signed row value \(b_i=\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i\). Both \(B_{\rm th}=\sum_Sv_i b_i\) and the timed debit \(V=\sum_Sv_i\beta_i\) cover all of \(S\). Thus the exact remainder and physical score are
\[
\mathcal R_M=\sum_S v_i\big[(p_i-t_iA_i)-(n_i-t_iN_i)-\rho_i\big]
                 +\langle u_0,y\rangle,\qquad
\mathcal J_M=-\langle D,k\rangle-V-B_{\rm th}+\langle u_0,y\rangle .
\]
The matched hinge contributes \(c_MH\), since \(g_i=Hv_i\) and \(c_M=\sum_S t_i v_i^2\). The exact finite identity retains the **plus** sign on the full compensation,
\[
(1-c_M)\mathcal J_M
=\mathcal R_M+\langle D,y-k\rangle+E_{\rm cut}
 +\sum_S v_it_ie_i+c_M(H-\mathcal J_M).
\]
Here \(E_{\rm cut}\) is the signed deleted masked flux. The first three errors vanish after normalization in the fixed-\(M\) prime limit. The compensation costs \(O_\eta(M^{-1/2})\) after division by the slack. For an empty hinge the scores vanish and the slack is one.

### What the signed estimates prove

The centered contrast \(C^s=J^s-q^s\sigma\), with \(\sigma=A-N\), satisfies the exact identity \(\Delta C=\Delta J+(q^{\rm old}-q^{\rm new})\sigma\). The share loss cancels against the change of \((q-t)\sigma\) in the original brace. This distinction matters for both filters.

- **Height.** R279 proves \(\limsup_p T^{-1/4}\sum_Sv_i|J_i^2-J_i^1|\ll_\eta M^{-1}\). The fourth-moment argument permits a receiver sign chosen after observing its summed flux, including on blocks tied at \(h_0\). The absolute value comes *after* summing the signed edges in each row. The estimate therefore controls the raw signed increment. The centered increment still contains the lost-share term, and the separate gross sign masses can be large.
- **Time.** On the complement of \(\mathcal P=\{W\le L|U|\}\), the positive and negative fields have norm prices \(O(T^{1/4}L^{-1/2})\) and \(O(T^{1/4}L^{-1/3})\). Taking \(L=M^3\) pays for both the common stage-zero flux and the matched subtraction there. Inside \(\mathcal P\), the surviving correction comes from \(X\), where \(|F|>h_0\), \(G^3|F|<W\le L|U|\), \(\gamma>1/G\), \(U>0\), \(t_1<u_2=A_b\le Mt_1\), and \(A_a\le Lu_2/G^2\). Deletion of the edges with sign \(-K_{ij}D_j\) gives the **positive kernel sign** in
  \[
  d_i^*=\mathbf1_{r_i\le M\theta}(K[m_0\mathbf1_Xu_2])_i .
  \]
  The correction \(d_i^*\) itself can have either sign. Replacing \(J^1-J^0\) by \(d^*\) costs \(O_\eta(M^{-1})\) in the same scaled row norm after the prime limit. For the centered increment one must also retain \((q^0-q^1)(g+\theta+\beta)\).
- **Payment.** For the actual lower envelope \(b_i^{\rm lo}\ge\theta/4\), the difference \(b_i-b_i^{\rm lo}\) is twice the positive-\(K_{ij}\) contribution of the excluded deep field. Since \(X\) was time-rejected, \(2[d_i^*]_+\le b_i-b_i^{\rm lo}\). In particular \(t_i(\theta+\beta_i)\le b_i^{\rm lo}+\beta_i\) suffices for \(\rho_i\) to cover the positive correction. This is an allowance within the existing threshold. The sender-count lower bound applies only if the time correction itself has decision size. The baseline flux can still produce an excess when \(X\) is empty.

### Decision test and evidence

The readable equation (11) compares \(\mathcal R_M\) to
\[
\widehat{\mathcal R}_M
=\sum_Sv_i\left[\sum_{j\in\mathcal P}f_{ij}(m_0(j)-t_i)
                         +d_i^*-\rho_i\right]+\langle u_0,y\rangle .
\]
All allocations, the hinge coefficient and the shallow return retain their original values. The row errors cost \(O_\eta(M^{-1})\) in units of \(T^{1/4}\) after the prime limsup. Division by \(1-c_M\ge1/(2\sqrt M)\) gives (11). By the Lipschitz property of positive part, R278 (9) therefore has the same outer limsup with either remainder:
\[
\limsup_{M\to\infty}\ \limsup_{\substack{p\to\infty\\p\ {\rm qualifying}}}
\frac{[\mathcal R_M]_+}{(1-c_M)T^{1/4}} .
\]
Failure is equivalent to a fixed positive normalized excess for the localized sum on arbitrarily large primes at each of arbitrarily large fixed \(M\), allowing a smaller excess constant in the reverse direction. Equality of the two inner limsups at a particular \(M\) does not follow. A diagonal \(M(p)\) would change the test.

The prose around damaged (12) supports a separate **one-sided** consequence. The identity \(t_i\sigma_i+\rho_i=t_ig_i+t_ie_i+b_i+\beta_i\), together with \(b_i-d_i^*\ge(b_i+b_i^{\rm lo})/2\), leaves the whole timed debit, \(c_MH\), and the averaged threshold against the baseline flux. A positive upper bound there cannot certify failure. The unresolved step is to control the actual common-mask signed Paley sum against its matched subtraction and \(\rho_i-d_i^*\), with the shallow return included, at scale \((1-c_M)T^{1/4}\).

The reported finite centered time increments have opposite signs, approximately \(-0.00512952\) at \((53,119/1000,2)\) and \(+0.00169120\) at \((2069,1/200,2)\). They refute either universal finite sign rule. The supplementary depth example exercises the last cutoff. Every checked \(X\) was empty, so the nonempty-\(X\) payment has analytic support only. These are reported genuine finite orbits, with no model counterexample or qualifying asymptotic family established. The inherited activity and signed first-rectangle premises still apply to transfer through the complete hinge. The supplied texts do not establish dispatch timing.
