**R287 advances (17) by reducing the part that still needs a two-crossing estimate.** Within R286’s original high-level set \(\mathcal Y\), it pays the signed contribution on \(\mathcal L\), replaces it by one signed quotient scalar per height on \(\mathcal C\), and retains both original crossing magnitudes on \(\mathcal R\). The total replacement error is \(O(N_T/G)\) in counting units. This proves equivalence of R287 (7) and R286 (17). The upper payment against \(P_M^*\), the fraction removed on a cofinal family, and the existence of such a qualifying family all remain open.

### The physical quantity being compared

The early block still enters in full through \(D_f=aK(\nu Kf)\), with the original clipped mask, even lift, coefficient and displacement cuts, and frozen receiver \(\nu_i=v_i/\max(g_i+\pi_i,z_i)\) on \(S\cap\{z_i>0\}\), zero elsewhere. The late block supplies \(\gamma_h(t)=\Pr_{k\in B_h}(t<b-k)\). Thus the terminal time \(b-k\) contributes no interior visit for that lag. The adjoint is still \(w'=R_{J'}D_f\).

The ranked height is the actual sum of tapered cold visits \(\gamma_h(t)C_t(i)\), zero on \(J'\cup S\). A visit enters exactly when
\[
 \frac{N_T\sqrt t}{G^4}\sum_{s=1}^{q}
 \frac{A^I_{t-s}(i)+A^I_{t+s}(i)}{s^3}
 \le \theta\min(1,|w'_i|\sqrt T/G).
\]
Both directions include \(s=q\), \(A^I\) is zero-extended, and equality passes, including zero depth at zero threshold. R287 applies its new tests **after** this summation, to \(E_y=\{F_i>y\}\). They do not alter a visit or its taper.

The primary order is R286’s adaptive Legendre unit \(k\). All \(D=2s_0+1\) translated weights \((1+H_{s_0})/(2D)\) remain in place. The positive run gives equal signed-side mass at each center. Both mass axes are split at width \((\delta(k)+1/n)/D\), including split site masses and the last partial bin. Sorting by the original \(F\) inside each bin preserves the two counting marginals, their zero-height pieces, and R286’s distance bound in the \(k\)-order. On these very pairs, \(u(y)\) counts positive-adjoint endpoints above \(y\) with their negative partners below or at \(y\). \(v_-(y)\) counts the reverse. Consequently
\[
 \sigma(y)=u(y)-v_-(y)=\sum_{i\in E_y}w'_i .
\]
This identity is what permits a new estimate of the net while keeping both gross crossings well defined.

### What R287 proves on the original levels

For each tested \(d\mid n\), \(2\le d\le\max(2,\lfloor\sqrt T\rfloor)\), split the level indicator into its class densities \(\rho_c(y)\) and its centered remainder. The class-constant part contributes exactly \(b_d(y)=\sum_c\omega_c\rho_c(y)\), where \(\omega_c\) is the actual adjoint total on that class. Three bounds hold simultaneously:
\[
 |\sigma-b_d|\le C_{d,u}
 =\min\!\left\{\sum_cD_cr_c,\;2\|w'\|_\infty V_d,\;
                         \|w'\|_2\sqrt{N_d}\right\}.
\]
The first follows by differencing centered prefixes on each cyclic run, including a wrapping run. The auxiliary unit \(u\) orders sites **within residue classes** for this calculation. Counting the at most \(d\gcd(t,n/d)\) lifts of a row frequency and averaging squared prefix oscillations gives one unit with \(\|(D_c)_c\|_2\le n^{o(1)}\|w'\|_2\) simultaneously over divisors. The levelwise minimum may use other units. None of these choices rematches a pair or changes \(\mathcal Y\).

The other two bounds use \(\|e_y-\rho\|_1=2V_d\) and \(\|Q_-(e_y-\rho)\|_2^2=N_d\). Thus \(N_d\) counts exactly the negative Fourier energy **outside** the quotient. Inside the quotient, every negative mode still contributes with its sign through (4). A tested periodic level has zero centered error but can carry a nonzero debit. At \(d=2\), the debit vanishes for \(p\equiv1\bmod8\) and equals \(\omega_0(\rho_0-\rho_1)\) for \(p\equiv5\bmod8\). The near-preservation of the parity character by spatial compression in the latter branch gives no lower bound on the physical parity coefficient. The run also annihilates \(hk+n/2\) for \(1\le |h|\le\lfloor s_0/2\rfloor\). These are exact parity-restricted moment identities on the original marginals. Multiplying by visit height or conditioning the matching on parity would require a further argument.

There is one new **gross** bound. With \(m_y=\min(|E_y|,n-|E_y|)\), summing endpoint mass on the smaller side counts each crossing once and gives
\[
 u(y)+v_-(y)\le K_y=\min(\|w'\|_\infty m_y,\|w'\|_2\sqrt{m_y}).
\]
This distinction determines precisely what is paid. Write \(t_y=N_T/[G^2(y+1/n)]\) and \(C=\min_{d,u}C_{d,u}\).

| Levels inside the original strict \(\mathcal Y\) | Sufficient criterion | Contribution retained |
|---|---|---|
| \(\mathcal L\) | \(K_y\le t_y\), or some \(|b_d|+C_{d,u}\le t_y\) | Zero, with \(|\sigma|\le t_y\). The \(K_y\) criterion also pays both gross crossings. |
| \(\mathcal C\) | Outside \(\mathcal L\), with \(C\le t_y\) | The signed \(b_{d(y)}\) for the selected minimizer, with error at most \(t_y\). |
| \(\mathcal R\) | Both preceding tests fail | The original \(u(y)-v_-(y)\), with both orientations retained. |

On \(\mathcal R\), \(K_y>t_y\), and **every** tested divisor must satisfy \(N_d>(t_y/\|w'\|_2)^2\) and \(2\|w'\|_\infty V_d>t_y\). Every tested order has \(\sum_cD_cr_c>t_y\). At \(y\asymp T^{-1/2}\) this requires \(\gg T^{3/2}/G^4\) sites on each side and that much squared negative Fourier energy outside each tested quotient. In the simultaneous order the within-class run vector has norm at least \(T^{3/4-o(1)}\) for each tested divisor. This strengthens R286’s run requirement in the primary order. These are necessary conditions for surviving the tests. They imply neither large signed excess nor its upper payment.

### Quantitative transfer and the open estimate

Set \(Z_{287}=U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}\,dy\). The finite identity and its error are
\[
 B_{\mathcal Y}=Z_{287}+E_{287},\qquad
 |E_{287}|\le\frac{N_T}{G^2}\log(1+nF_{\max})=O(N_T/G).
\]
The disjoint sets spend the logarithmic budget once, irrespective of how often the divisor or order changes. \(E_{287}\) can have either sign. R286 separately controls the **sum** of both discarded crossings outside \(\mathcal Y\), yielding the signed \(E_{\rm few}\) there. Within \(\mathcal L\), cancellation can pay a level even when both crossings are substantial.

In the physical ledger the exact residual is
\[
 B_0-P_M^*=Z_{287}-P_M^*+E_{287}+E_{\rm few}+D_+-D_-
       +\langle D_f,(R_J-R_{J'})Q_-O_h\rangle .
\]
The discarded times satisfy \(D_++D_-\ll N_T/G\). The inherited spatial compensation acts on the **entire** \(Q_-O_h\), including complementary columns, at cost \(O(T^{5/28}+N_T/\sqrt G)\). R287’s class averaging and spectral projection evaluate level indicators. They add zero spatial compensation to the forcing. The arithmetic ledger likewise keeps its two line deletions, intersection correction, zero atom, projected prefix and positive-sector endpoint payment.

The comparison uses **all** of \(P_M^*=\sum_Sv_i\pi_i\), including the strict warm suffix with its cold-depth and forward-mean conditions, clipped prefix, signed deep rectangle, and every \(z_i\le0\) row. The original ordered donor cutoff \(\Xi\) and positive-row weight \(\mathbf1_{S,z>0}v_i/\pi_i\) still give the residual with full slack
\[
 \mathcal V=\sum_Sv_i\left(\frac{([z_i]_+-\pi_i)^2}{\pi_i}
                                      +2[-z_i]_+\right).
\]
A zero row contributes \(v_i\pi_i\) to each of price and slack. A negative row also contributes \(2v_i[-z_i]_+\) to slack. At sufficiently large fixed \(M\), the normalized prime-limsups of \(|Z_{287}-P_M^*-H|\) and \(|X_\Xi-P_M^*-\mathcal V-2(Z_{287}-P_M^*)|\) are both \(O(e_M)\). The signed errors \(E_{\rm few}+E_{287}\) enter the score with coefficient one and the donor residual with coefficient two.

The positive part is 1-Lipschitz, so the normalized tests in (7) and (17) differ by \(O(1/G)\) **before** taking limits. The qualifying-prime limsup comes first at each sufficiently large fixed \(M\), then the \(M\)-limsup. Proving that the resulting positive excess over \(P_M^*\) vanishes is the open estimate. The inherited lower transfer shows why it matters: a decision hinge on a qualifying prime family would force excess at least \(\varepsilon N_T/2\) eventually for sufficiently large fixed \(M\). It supplies no such family. The first-tail interpretation also still requires the inherited activity or matched smooth signed activity, pre-\(3T\) drift, and actual signed first-rectangle prefix with its payments.

### Finite evidence and optional claims

The study reports a 1024-bit interval replay of the pinned 24-row baseline and eight adaptive timing/cut combinations. It reconstructs both marginals and both crossings on each of the three new sets. Six of eight rows have positive-measure \(\mathcal L\). On the main original \(p=181\) allocation, width \(0.94515453\) is paid despite carrying \(0.00703249\) forward and \(0.00263806\) reverse crossing. A further width \(0.07550199\) reduces to a quotient debit of \(-0.00127093\). On the main original \(p=97\) allocation, \(Z_{287}=0.15463281\) still exceeds \(P_M^*=0.01101761\). The \(p=53\) auxiliary-spatial example has **negative** \(E_{287}\). These checks demonstrate finite strictness and the importance of both signs. Only \(d=2\) enters the numerical ranked cut. Illustrative small lags, auxiliary timing and auxiliary spatial controls have their stated finite scope. The general-divisor bound is analytic. I assessed the supplied texts only and did not replay the archive.

The inherited audited R284 forcing cut is used through \(J'\) and its whole-forcing payment. R287 (1)–(7) use none of the three unreviewed R286 drafts. The sparse-frequency calculation changes the adjoint, compensates it on the entire forcing, and compares a uniform-gate height. R287 obtains no transfer from that substitution. The translated-contact and short-order calculations overlap in describing raw contacts or counts of shifts. Using either for the original sorted coupling would require a bound on its **mass** on atypical shifts. The fixed-order Chebyshev coupling is a separate audited representation with normalized far-pair cost \(O(GT^{-\kappa})\), \(\kappa=(27/20)\log_2 3-2\). That cost is not added to the adaptive transfer.

Finally, the coherent-control reflection supplies the same model obstruction already audited in R286, with its own coefficient cutoff and empty displacement deletion. Its analytic positive excess limits what flatness, depth and compensation alone can prove. It provides no qualifying Legendre trajectory or payment for (7). The texts establish no dispatch chronology.
