# Proposed R256 calculation on affine sampling of the fixed prime symbol

This is a coordinator calculation for possible review after R255. It keeps the actual D2 receiver, both floors, the warm window, the signed start, and the full threshold and occupation. It uses R255's observation-selected partition but does not use its cutoff or the additional discarded-charge condition.

## The fully charged pairing

Keep the notation of the R255 report. For either sign on a block, put
\[
 f_{\sigma J}=\frac{2}{\sqrt n}\operatorname{Re}\mathcal U
       (1_{\{i\ne0\}}P_\sigma V_{\sigma J}),
 \qquad V_{\sigma J}=\sum_{t\in J}q_{\sigma,t}u_{t+1} .
\]
Extend this function on the squares by zero to \(\mathbb F_p\), and extend the multiplier by \(c(x)=\chi_p(1-x)\). The contributions \(\sum_{i\ne0} Z_{\sigma Ji}\) may be replaced by \(\langle c,f_{\sigma J}\rangle\) with total absolute block error \(O(E_L+1)\) for any schedule. Indeed the vector identity in R255 gives the increment correction on \(k-k_0e_0\). The term on \(k\) uses marked Abel, and the mark term uses \(|k_0|\ll n^{-1/2}\), \(\sum q_\sigma^2\ll T\), and the observation energy. The mean correction uses \(\sum_i k_i=0\) and the same mark bound. Choose \(L=\lceil T^{1/3}\rceil\) as in R255. Therefore uniformly in all block signs,
\[
 H=-B-D-C_v-\sum_J\langle c,f_{\sigma_J J}\rangle+O(E_L+1),
 \qquad
 \sum_{J,\sigma}\|f_{\sigma J}\|_2\ll T/\sqrt n .                 \tag{1}
\]
The norm bound follows by unitarity and projection, then \(\sum_{J,t\in J,\sigma}q_{\sigma,t}\ll T\). Formula (1) retains the positive credit exactly outside the sampled pairing. It also allows any fixed block sign.

## One affine progression simultaneously for all blocks and both signs

Let \(\Lambda\subseteq\mathbb F_p\) be any fixed set of size \(m\), let \(\rho=m/p>0\), and choose \(A=h+d'\Lambda\) with \((h,d')\) uniform in \(\mathbb F_p\times\mathbb F_p^\times\). For an array \(a\), put \(X_A(a)=\sum_{j\in A}a(j)\). Transitivity on ordered distinct pairs gives
\[
 \mathbb E X_A(a)=\rho\sum_j a(j),\qquad
 \mathbb E|X_A(a)-\mathbb E X_A(a)|^2
 =\frac{p\rho(1-\rho)}{p-1}
   \left(\sum_j |a(j)|^2-\frac{|\sum_j a(j)|^2}{p}\right).       \tag{2}
\]
In fact the membership probabilities for one and for two distinct frequencies are \(m/p\) and \(m(m-1)/(p(p-1))\); the formula follows by expanding the square. No independence between the blocks or signs is needed.

Take \(a_{\sigma J}(j)=\operatorname{Re}(\overline{\widehat c(j)}\widehat f_{\sigma J}(j))\) with unitary additive transform. The coefficients of the actual prime symbol satisfy \(|\widehat c(j)|\le1\), hence \(\|a_{\sigma J}\|_2\le\|f_{\sigma J}\|_2\). Use the same affine map for all blocks and signs. The triangle inequality in the probability \(L^2\) norm gives
\[
 \left\|\sum_{J,\sigma}\left|\rho^{-1}X_A(a_{\sigma J})
               -\langle c,f_{\sigma J}\rangle\right|\right\|_{L^2(A)}
 \ll \rho^{-1/2}T/\sqrt n = O(T/\sqrt m).                         \tag{3}
\]
The equality of scales uses \(n=(p-1)/2\). Positive charges have no sampling variance in (3). Taking real parts makes it unnecessary for the selected frequencies to be closed under negation.

Choose \(\Lambda=\{0,\ldots,m-1\}\) with \(m=\min(p,\lceil\sqrt p\log^4(2+T)\rceil)\). By (3), all normalized sampled comparisons
\[
 B+D+C_v+\rho^{-1}\sum_J X_A(a_{\sigma_J J})
\]
equal \(-H+O(E_L+1+T^{1/4}/\log(2+T))\) simultaneously outside an \(O(\log^{-2}(2+T))\) fraction of the affine maps. For large primes this follows from (3) and Chebyshev at threshold \(T^{1/4}/\log(2+T)\); small primes for which \(m=p\) have zero sampling error. The medians over the affine maps consequently give an equivalent signed D2 test, including the original requirement at every fixed \(\eta>0\). It would suffice to prove the uniform sampled signed lower bound with error \(o(T^{1/4})\) on any fixed positive proportion of these maps, with any one allowable sign schedule for each successful map. The conclusion also shows why existence of an arbitrarily exceptional favorable map would be inadequate.

The argument only samples the uncharged signed pairing. Adding the whole charge density to the sampled array requires its own second moment and changes the sampling scale. If one instead samples R255's small-cutoff signed pairing while keeping that comparison's retained charges exact, the same norm estimate works, and that version still carries the additional discarded-charge condition.

## Remaining test

The pattern can be a consecutive interval before its affine map. For \(j\ne0\), \(\widehat c(j)=\alpha\chi_p(j)e_p(-j)\) with \(|\alpha|=1\), so the required sampled kernel is an incomplete quadratic character progression against the actual masked, sector-projected warm adjoint. The affine concentration proves that such progressions are representative at the target scale. It supplies no sign estimate on them. A research call would need to exploit this structure, for example by testing whether the same \((h,d')\) across times allows applying the completion formula at the level of actual adjoint and actual occupation with a strict saving. A direct restatement of the concentration proof would not advance the target. The stationary-window backup and ordered nonzero-frequency Jacobi obligation are unaffected.
