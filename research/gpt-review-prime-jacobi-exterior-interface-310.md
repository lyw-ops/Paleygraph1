# Independent audit of the recovered R309 prime interface

## Independent outline before reading the candidate

I expect the cold fixed point to give an exact way of eliminating the cold baseline. Write the affine input as (Bz+d), the activation as (F), the true cold point as (c), and the actual endpoints as (z_-,z_+). In this provisional notation the fixed-point equation is (c=F(Bc+d)); for the iteration with that same affine input the difference of outputs is the coordinatewise secant of (F) times (B(z-c)). More generally one must take the difference of the two *actual* inputs to (F), retaining any mark or forcing term. At equal inputs the choice of slope does not affect the product. Summing the resulting increments over a late window should telescope between the original endpoints. To compare a signed receiver sum with the desired upper bound I would first move all the terms of the original credit to the same side, without taking absolute values. Any errors incurred by shortening the window, replacing a secant or deleting receivers have to be bounded on the scale of that original comparison. The precise map, normalization, endpoint indexing and price still have to be identified from the sources.

For a receiver test (r), source vector (v), signed matrix (A), and a source block projection (P), I would distinguish the linear quantity (r^*APv) (one projection and the actual signed weights) from the quadratic quantity (v^*PA^*APv) (two projections and a conjugate column). A receiver restriction inserts a separate projection between the two factors. The unmasked linear quantity (r^*Av) includes the entire complementary source sum. Only in the latter comparison would I expect an exact fixed-point identity to expose the complete price directly. Fourier transforms must keep track of counting measure on every summed index.

Blind overlap assessment. This one audit overlaps the delayed-window tail question in its target and likely overlaps earlier energy tests in using Cauchy–Schwarz. Its distinct job is to check whether the exact prime weights, signs, masks, normalization and price survive the proposed reductions. A conditional test or an obstruction to a norm argument could survive even if the prime tail remains open. This gives no independent second attempt at proving that tail.

## The actual endpoints, floor and price

The candidate fixes the map more precisely than my provisional outline. The activation precedes the linear map, and the true comparison point is fixed by a *damped* map. Both the block and complete-source identities recover the price. Below, equation numbers (1)–(11) refer to the [recovered report](gpt-prime-jacobi-exterior-interface-309.md).

Take \(G=\widehat H\), \(H=(\mathbb F_p^\times)^2\), \(p\equiv1\bmod4\) prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil,\ a=\lfloor\sqrt T\rfloor,\ h=b=4T,\ D=b-a,\ t=1/(2b)\). Use counting norms unless an average is displayed. For \(K'=\sigma K,\ \sigma=\pm1\), set \(J=\mathbf1\mathbf1^*/n\). The real symmetric multiplier \(K'\) kills the constant mode and squares to \(I-J\). For each sign separately take
\[
 G_\tau x=(x+K'\Phi_\tau(x))/2,\qquad
 (\Phi_\tau(x))_i=\sqrt{x_i^2+4\omega_i^\tau},\qquad
 \omega_0^\tau=1,\quad\omega_{i\ne0}^\tau=\tau/n .
\]
Write \(z_s=G_0^s(0),\,y_s=G_{1/T}^s(0),\,\Phi=\Phi_0\), and let \(w=\kappa^{-1}K'\Phi(w)\) with \(\kappa=(2b+1)/(2b-1)\). The contraction factor \(\kappa^{-1}<1\) gives uniqueness. All vectors, blocks and prices below belong to the chosen sign.

Off the mark the debit is \(L_i=(-z_b(i))_+\). The price per site is \(C_i+\theta\) where
\[
 C_i=|z_a(i)|+\sum_{a<s<b} A^+_s(i),\quad
 A^\pm_s=(\Phi_{1/T}(y_s)\pm y_s)/2,\quad
 \theta=\eta D/\sqrt n,\quad R_i=(L_i-C_i-\theta)_+ .
\]
Set \(R_0=0\). Restrict \(R\) to the sites with \(|w_i|<\gamma R_i\) and \(y_s(i)\le -R_i/2\) throughout \(b-\ell\le s<b\); extend by zero to form \(r\). Fix \(\eta>0,\ 0<\gamma\le1/8\) before the prime limit, and take any positive integer sequence \(\ell=o(\sqrt T)\). On this support \(L=-z_b=r+C+\theta\). The price paired against the original receiver is \(P=\langle r,C+\theta\mathbf1\rangle\ge0\). R220 §E and R227's D2 transfer use \(\sqrt n\)-scaled coordinates, the length \(D\), and a counting-norm remainder \(O(n^{1/6}\log(2+T))=o(n^{1/4})\) after division by \(D\). Thus the *whole* credited numerator at the same fixed threshold has squared target \(o(n^{7/6})\), or \(\|R\|^2=o(\sqrt T)\) here. The strictly interior warm sum, the two cold endpoints and the fixed threshold all enter this conversion. D2 is the ordinary-orientation application. [R220](gpt-isolated-audit-220.md) · [R227](gpt-damped-trial-audit-227.md)

## Block comparison and replacement estimates

Partition the support into blocks \(S\) of at most \(\lfloor n/(4\sqrt p)\rfloor\) sites, feasible for all sufficiently large primes. Write \(A=\bigoplus K'_{SS}\), \(B=\bigoplus(I_S+A_S)^{-1}\), extended by zero, \(f=Br\), \(\psi=K'f-Af\). The Jacobi entry estimate below bounds the maximum row and column absolute sums of \(A\) by \(1/4\). Hence \(\|A\|_{2\to2}\le1/4\), \(\tfrac45\|r\|\le\|f\|\le\tfrac43\|r\|\), \(\|\psi\|\le\tfrac53\|r\|\). On column \(j\) only its own block \(S(j)\) is deleted. For example, with two distinct blocks a row in the second block still sees columns from the first. These facts hold for any such partition, including one chosen from the orbit.

Set \(H_b=\Phi(z_b)-\Phi(w),\ \delta=z_{b+1}-z_b,\ e_s=\Phi_{1/T}(y_s)-\Phi(w),\ e=\ell^{-1}\sum_{b-\ell\le s<b}e_s\). The update and the damped equation give \(K'H_b=z_b+2\delta-\kappa w\). On \(S\), \(H_{b,S}=L_S-|w_S|\), hence
\[
 K'_{S,S^c}H_{b,S^c}=-(I_S+A_S)L_S+g_S,\quad
 g_S=2\delta_S-\kappa w_S+A_S|w_S|.
\]
Pair with \(f_S\) and sum. Self-adjointness moves \(I_S+A_S\) onto \(f_S\), giving \(r_S\); disjointness gives \(\sum_S\langle r_S,L_S\rangle=\|r\|^2+P\). Therefore
\[
 \mathcal Q=-\langle e,\psi\rangle-P
 =\|r\|^2-\langle f,g\rangle-\langle\psi,e-H_b\rangle . \tag{1 checked}
\]
The energy comparison uses \(|\langle f,g\rangle|\le (4/3)(\kappa+1/4)\gamma\|r\|^2+(8/3)\|r\|\|\delta\|\), with first coefficient at most \(3\gamma\) here. The mark contributes \(-e_0(K'f)_0\) and has no block or price. Centering \(e\) drops \(+\langle Je,Af\rangle\).

The reverse triangle inequality on \((x_i,2\sqrt{\omega_i})\) gives \(\|\Phi_{1/T}(y)-\Phi(z)\|^2\le\|y-z\|^2+4(1-1/n)/T\). Convexity of the squared norm in the averaged update gives \(\|y_s-z_s\|^2\le 2s(1-1/n)/T=O(1)\) through \(b\). For either fixed floor the map is nonexpansive. Thus \(\|\delta\|\le\|z_1\|\le1\), and \(\|z_b-z_s\|\le\|z_{b-s}\|\le\sqrt{2(b-s)}\) by the cold one-time energy budget. Averaging gives \(\|e-H_b\|\ll1+\sqrt\ell=o(T^{1/4})\). In units \(x=\|r\|/T^{1/4}\), (1) lies between \((1\mp3\gamma)x^2\mp o(1)x\) after division by \(\sqrt T\), with the smaller expression using the minus signs. The lower coefficient is positive. It follows even when \(x\) is unbounded on a subsequence that \(\limsup\mathcal Q/\sqrt T\le0\) iff \(x\to0\).

For persistence, let \(v_s=y_{s+1}-y_s\) and \(M_a=\max_{j\le a}\|y_j\|^2\). Firm nonexpansiveness follows from the parallelogram identity for the average of the identity and a contraction (of Lipschitz constant at most one). Comparing times \(k,k+j\) and telescoping gives \(\sum_{k\ge0}\|v_{k+j}-v_k\|^2\le\|y_j\|^2\). Each forward \(a\)-step average \(\bar v_k=(y_{k+a}-y_k)/a\) has norm at most \(\sqrt{M_a}/a\). Jensen gives \(\sum_k\|v_k-\bar v_k\|^2\le M_a\). On \([\lfloor s/2\rfloor,s]\) the step norms decrease, hence \(\|v_s\|\le\sqrt{M_a}/a+O(\sqrt{M_a/s})\). The warm energy budget is \(\|y_j\|^2\le2j[1+(1-1/n)/T]\); at \(s\asymp b\) this yields \(O(T^{-1/4})\) without an energy hypothesis on \(w\).

Cross floors once at \(b\). By the triangle inequality, the counting norm of the coordinatewise maximum of \(|y_s-z_b|\) on the strip is bounded by \(\|y_b-z_b\|+\sum_{s=b-\ell}^{b-1}\|v_s\|\). If a formerly weak site fails persistence then \(z_b(i)=-L_i\le-R_i\), so this maximum exceeds \(R_i/2\). The squared mass deleted is \(O(1+\ell^2/\sqrt T)=o(\sqrt T)\). On retained bulk sites \(A_s^-\ge R_i/2\) and \(A_s^+A_s^-=1/(nT)\). The last \(\ell\) warm terms contribute between zero and \(2\ell/T\) to \(P\), since there are at most \(n\) sites. The strip lies strictly after \(a\) eventually. Omitting those terms would raise the signed test by this charge. All displayed tests here keep it. [Frozen block test](../coordination/drafts/round-308-one-sided-endpoint/blocked-late-window/block-test.md)

## Secant and Gram

Write \(U_i=\Phi_{1/T}(y_s)_i+\Phi(w)_i>0,\ D_s(i)=(y_s(i)+w_i)/U_i,\ F_s(i)=4(\omega_i^{1/T}-\omega_i^0)/U_i\). Factoring the difference of squares gives \(e_s=D_s(y_s-w)+F_s\); \(|D_s|\le1,\ F_s(0)=0,\ 0\le F_s(i)\le2/\sqrt{nT}\) in the bulk. With \(c_s=\Phi_{1/T}(y_s)-\kappa^{-1}\Phi(w)\) one has \(y_s-w=K'c_s-2v_s\). Let \(E_{ij}=\mathbf1_{i\notin S(j)}K'_{ij}\) on block columns. Expanding \(\psi=Ef\) gives (2) with coefficient \(-f_j c_s(k)/\ell\), inner sum \(\sum_i\mathbf1_{i\notin S(j)}D_s(i)K'_{ij}K'_{ik}\), and residuals \(+2\langle\psi,D_sv_s\rangle-\langle\psi,F_s\rangle\) averaged in \(s\). The total residual in absolute value is \(O((T^{-1/4}+T^{-1/2})\|r\|)\). All \(k\), including the mark and sites in \(S(j)\), occur. Unrolling the zero-start warm recursion gives \(y_s=K'\sum_{m<s}2^{m-s}\Phi_{1/T}(y_m)\), which gives the alternative \(c_s\) without the velocity residual. Both alternatives keep \(-P\).

For \(r=0\), \(f=P=\mathcal Q=0\); no unit vector or division is needed. Otherwise set \(u=f/\|f\|,\ V=Eu,\ m_i=|e_i|,\ L_m=\sum m_i\). Weighted Cauchy gives \(\mathcal Q\le\|f\|\sqrt{L_m M_E}-P,\ M_E=\sum m_i V_i^2\). Its expansion has weights \(u_j u_k\) and row weight \(m_i\mathbf1_{i\notin S(j)\cup S(k)}\), which proves (3). In the two-block example a row inside \(S(k)\) but outside \(S(j)\) can contribute in (2) and contributes zero for that pair in (3). This tests the mask distinction even for synthetic partitions. The secant diagonal is signed and involves \(c_s(j)\); the Gram diagonal is a nonnegative square. Removing both masks from the Gram of \(f\) estimates only \(-\langle e,K'f\rangle\) and still leaves \(+\langle e,Af\rangle-P\). The full-source comparison derived below uses \(r\) itself. In every two-column kernel \(\sigma^2=1\). The linear output \(V\), the secants, source and receiver weights, and price must still be computed for that orientation.


## Two columns and their Mellin fibers

Use characters \(\eta_i\) of \(H\) indexed additively by \(G\). The kernel and unitary Fourier transform have different prefactors,
\[
 k(i)=n^{-1}\sum_{v\in H}\chi(1-v)\eta_i(v),\qquad
 \widehat q(x)=n^{-1/2}\sum_i q_i\overline{\eta_i(x)} .
\]
Thus \(\|\widehat q\|_{2,H}=\|q\|_{2,G}\) in counting units. The symbol is real, even under inversion on \(H\) and vanishes only at \(1\). This proves the operator assertions above. Extending the sum to units with \((1+\chi)/2\) gives \(nk(i)=[J(\alpha,\chi)+J(\alpha\chi,\chi)]/2\) for either lift \(\alpha\) of \(\eta_i\). At the trivial site both Jacobi sums are \(-1\). Else both have modulus \(\sqrt p\). In particular \(k(0)=-1/n\) and \(\sup|k|\le\sqrt p/n\).

For any real signed \(q_i\) expand \(G_q(j,k)=\sum_i q_i k(i-j)k(i-k)\) with two **positive** Fourier phases, valid since the entries are real. At \(x=vw\) the site factor is \(\sqrt n\,\overline{\widehat q(x)}\), and the remaining phase is \(\overline{\eta_k(x)\eta_{j-k}(v)}\). The factor \(\chi(v)^{-1}=1\) converts the symbol product into \(\chi((1-v)(v-x))\). Thus
\[
 G_q(j,k)=n^{-3/2}\sum_{x\in H}\overline{\widehat q(x)\eta_k(x)} B_{j-k}(x),\qquad
 B_d(x)=\tfrac{\sqrt p}{2}(T_\nu(x)+T_{\nu\chi}(x)),
\]
where \(\nu|_H=\eta_d,\ T_\nu(x)=p^{-1/2}\sum_{v\ne0}\bar\nu(v)\chi((1-v)(v-x))\). Swapping the two lifts preserves the value. Swapping the columns changes both \(d\) and the outside character (equivalently, substitute \(v\mapsto x/v\) in the square sum). Plugging in the row weight from (2) or (3) proves (4) for the actual sign and mask.

At \(x=1\) the summand on \(H\setminus\{1\}\) is \(\bar\eta_d(v)\). Consequently \(B_d(1)=n\mathbf1_{d=0}-1\). This gives \((\sum q_i/n)(\mathbf1_{j=k}-1/n)\). Averaging over common translations of the two columns at a **frozen** \(q\) gives the same quantity by \(K^2=I-J\). If the mask varies with the pair, this is a calculation for that pair with its row weight held fixed. For example \(q=1\) gives exactly \(I-J\), while \(q=\mathbf1_{\{i_0\}}\) gives the product of the two actual row entries. The physical diagonal of (3) costs at most \(pL_m/n^2\), as does \(j=-k\) by \(\sum_j|u_j u_{-j}|\le1\). Their intersection consists of the sites \(2j=0\). The off-diagonal \(x=1\) contribution is bounded by \(L_m\|u\|_1^2/n^2\). None of these positive Gram payments prices a general signed diagonal in (2).

For (5) take all multiplicative characters zero at zero. Set \(x=vz\) in the *unnormalized* Mellin transform against \(\rho(x)\). Separating \(z\) and \(v\) gives \(p^{-1/2}J(\rho,\chi)J(\rho\bar\nu\chi,\chi)\). For the same nontrivial additive character \(\xi\), one can use \(J(A,\chi)=p^{-1}G(A)G(\chi)\overline{G(A\chi)}\) even at the two exceptions \(A=1,\chi\), by direct evaluation \(J(1,\chi)=-1,\ J(\chi,\chi)=-\chi(-1)\), \(G(1)=-1,\ G(\chi)^2=p\) here. The product is
\[
 p^{-3/2}G(\rho\bar\nu\chi)G(\rho)\overline{G(\rho\bar\nu)G(\rho\chi)} .
\]
For \(d\ne0\) one factor has modulus one at exactly \(\rho\in\{1,\chi,\nu,\nu\chi\}\); the Mellin modulus there is \(1\), elsewhere \(\sqrt p\). This includes \(d=n/2\) and its order-four lifts. For \(d=0\) the two exceptional parameters \(1,\chi\) each give modulus \(p^{-1/2}\), all others \(\sqrt p\).

At \(x=1\), \(T_1=(p-2)/\sqrt p\) and every nontrivial \(T_\nu=-1/\sqrt p\). For \(x\ne0,1\) the distinct-root quadratic character sum over the field is \(-1\) (change variables by \((v-1)/(v-x)\)); subtracting \(v=0\) gives \(T_1=(-1-\chi(x))/\sqrt p\). The other diagonal lift \(T_\chi\) is \(p^{-1/2}\sum_v\chi(v(v-1)(v-x))\), the Legendre elliptic sum up to trace sign. Thus a generic off-diagonal trace bound cannot be applied at the trivial-lift spike.

Mellin inversion multiplies by \(\bar\rho(x)/(p-1)\) and sums over \(\rho\). Orthogonality imposes \(v_1v_2=xw_1w_2\), phase \(\xi(v_1+v_2-w_1-w_2)\), upper characters \((\bar\nu\chi,1)\) and conjugated lower characters \((\bar\nu,\chi)\), with prefactor \(p^{-3/2}\). Katz's trace has the conventional minus sign for type \((2,2)\). A constant twist by \(-1\) implements that sign on degree-one points; its trace in extension degree \(m\) is \((-1)^m\). When comparing two pullbacks over extensions use the same Katz normalization on both sides. For \(d\ne0\) the lists are disjoint and have the same product. Section 2 of Katz gives geometric irreducibility, rank two, generic weight three before normalization, tame inertia at \(0,\infty\) and a tame pseudoreflection at \(1\), of determinant one here. The latter has a single nontrivial unipotent Jordan block. Its powers have connected unipotent closure. A solvable geometric group would have a triangularizable identity component fixing a line; the unipotent forces that line to be unique, and normality makes it invariant under the entire group. This contradicts irreducibility. Generic weight zero after normalization and middle extension give mixed weights at most zero, with bounded conductor from rank, three punctures and zero Swan conductors. This argument concerns each disjoint lift, including the order-four case. It gives no irreducibility assertion for their sum. I checked the trace convention, hypotheses and local monodromy statements in Katz's §2, pp. 3–5, and used those theorems as inputs. [Katz, *G₂ and hypergeometric sheaves*](https://web.math.princeton.edu/~nmk/g2hyper62finalcorrected.pdf#page=3)

## Energy budgets at this width

Write \(W=\|w\|\), \(s_0=p^{1/12}\asymp T^{1/4}\). The two uses of \(W\) in the literature must be distinguished. Here \(G_0(w)-w=w/(2b-1)\). Contraction along the cold orbit gives \(\max_{j\le b}\|z_j\|\le(2+b/(2b-1))W\), including the endpoint. The cross-floor comparison gives \(\|y_j\|\ll W+1\); the lag proof above with \(M_a\ll(W+1)^2\) yields \(\|v_s\|\ll(W+1)/\sqrt T\) on the strip. R227 and the receiver fourth-moment roadmap instead have \(G_0(w)-w=w/b\) for their own damped point. Their stationary vector or its energy hypothesis cannot simply be inserted at this width. [R308 prefix](gpt-review-direct-optimizer-energy-308.md) · [Earlier fourth-moment roadmap](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md)

Let \(\Omega=1+(1-1/n)/T\) be the warm sum of floor weights. Since \(K'\Phi_{1/T}(y_s)=y_s+2v_s\), squaring and using \(K'^2=I-J\) gives
\[
 g_s^2=\Omega-\langle y_s,v_s\rangle-\|v_s\|^2,\qquad g_s=\|\Phi_{1/T}(y_s)\|_1/(2\sqrt n).
\]
Likewise \(\|J\Phi(w)\|^2=4-(\kappa^2-1)W^2\). Under \(W^2\le C\sqrt T\), this proves \(g_s=O_C(1)\) late, \(L_m\le\mathrm{avg}_s\|\Phi_{1/T}(y_s)\|_1+\|\Phi(w)\|_1=O_C(\sqrt n)\) and \(\|e\|_2\ll_C s_0\) by the activation squared norms. The entry bound applied to \(K'\Phi_{1/T}(y_s)=y_s+2v_s\) and \(K'\Phi(w)=\kappa w\) gives \(e_0=O_C(1)\). Finally \(\|r\|\le\|z_b\|\ll_C s_0\), and \(\#\operatorname{supp}u\le\#\{L>\theta\}\le\|z_b\|^2/\theta^2\ll_{C,\eta}\sqrt p\), since \(f\) stays within the blocks. Thus \(\|u\|_1^2\ll_{C,\eta}\sqrt p\). At these scales the diagonal costs \(O(p^{-1/2})\) and the off-diagonal singular fiber \(O(p^{-1})\). All critical conclusions below fix \(C\) along the sequence.

## What a bilinear bound would need to sum

For a nonnegative row \(q\), the unitary transform of \((\sqrt q)^2\) is \(n^{-1/2}\widehat{\sqrt q}*\widehat{\sqrt q}\) under multiplicative convolution on \(H\). In (6) the two coefficient rows are both \(\overline{\widehat{\sqrt q}(x)\eta_k(x)}\) and the kernel is \(T_\nu(xy)\), with prefactor \(\sqrt p/(2n^2)\). Their counting norms are \(\|q\|_1^{1/2}\). For a signed \(q\) use \(\sqrt{|q|}\) and \(\operatorname{sgn}(q)\sqrt{|q|}\). The second field variable ranges over squares and a short interval of exponents parametrizes a geometric progression there. Neither time nor column separation supplies a dyadic integer interval for a coefficient row.

On \(H\) the unnormalized multipliers of \(T_\nu\) are half-sums of the two ambient Mellin coefficients at the lifts of the testing character. Their moduli are \(\le\sqrt p\); inversion in the product kernel is unitary. Hence a single pair after (6) and both lifts costs \(O(p^{-1}\|q\|_1)\). At critical energy, summing its modulus gives \(O(p^{-1}L_m\|u\|_1^2)=O(1)\) against the sufficient Gram target \(o(p^{-1/3})\). More explicitly, a saving \(p^{-\delta}\) over \(p\|q\|_1\) before the \(O(p^{-3/2})\) prefactor gives \(O(p^{1/2-\delta})\) after summing. The endpoint \(\delta=5/6\) needs a little-oh; the Mellin operator norm supplies only \(\delta=1/2\). This compares upper bounds at the allowed sizes. It gives no lower bound on the signed work.

For a common row \(q\), grouping by \(d=j-k\) before estimating gives (7) with \(W_d(x)=\sum_k u_{k+d}u_k\bar\eta_k(x)\). Parseval gives \(\sum_{d,x}|W_d(x)|^2=n\sum_{d,k}u_{k+d}^2u_k^2=n\). Away from the paid fibers \(|B_d|\ll\sqrt p\); Cauchy on the grouped expression gives at best \(n^{-3/2}\sqrt n\sqrt{O(np)}\,\|q\|_2=O(\|q\|_2)\). With the two masks the pair-dependent transformed row belongs *inside* the \(k\)-sum. Even there \(|G_q|\le pL_m/n^2\) allows deletion of pairs of total absolute weight \(o(p^{1/6})\), in particular that many offsets, because \(\sum_k|u_{k+d}u_k|\le1\).

I checked FKMS v4 (October 2026), Definition 1.2 and Theorem 1.3(2). In the product case the theorem allows an arbitrary first set of size \(M\), but the second variable is \(y\sim N\) with \(10p^{3/(2l)}\le N\le p^{1/2+3/(4l)}\), fixed integer \(l\ge2\). The factor after \(p^\varepsilon\|\alpha\|_2\|\beta\|_2\sqrt{MN}\) is \([M^{-1}+(p^{3/4+7/(4l)}/MN)^{1/l}]^{1/2}\). The normalized individual disjoint lifts meet the geometric condition above. Taking \(N=n\) is outside the range. A decomposition would have to control the sum of its pre-prefactor bounds and remainders, with \(|u_j u_k|\) and both lifts, by \(o(p^{7/6})\). No such localization or aggregate bound is established. [Fouvry–Kowalski–Michel–Sawin, *Bilinear forms with trace functions*, pp. 4–5](https://arxiv.org/pdf/2511.09459v4#page=4)

I checked Xi v3, Theorems 1.1–1.2 and Definition 2.3. Arbitrary field subsets are allowed by 1.1, with bound proportional to \(\|\alpha\|_{2r'/(2r'-1)}(p^{1/(2r')}N^{1/2-1/(2r')}\|\beta\|_{2r'}+p^{1/(4r')}\|\beta\|_1)\). It requires a bountiful sheaf or a specified Kloosterman or elliptic symmetric power. Substitution \(v=z/x\) gives \(T_\nu(1/x)=\nu(x)T_\nu(x)\) over each extension with norm-lifted characters. In Katz normalization the two scalar signs cancel in this comparison. Trace determination of semisimple lisse sheaves on the common open gives the inversion pullback as a Kummer twist. This places inversion in the projective automorphism group, contrary to the triviality required in Definition 2.3. Also the determinant character at zero is \(\bar\nu\chi\) up to inertia convention, nontrivial for these off-diagonal lifts. An untwisted elliptic \(H^1\) has geometrically constant determinant, and its rank allows only the first symmetric power here. No identification after a further twist is established. The Kloosterman alternatives are lisse at \(1\); our local pseudoreflection is nontrivial there. Theorem 1.2 specifically concerns a dilated hyper-Kloosterman trace and additive small doubling of the second field set. Neither theorem sums the moving \(d\), masked coefficient rows and \(u_j u_k\). These exclusions use the particular sheaf and theorem statements. The absolute-summation loss already follows independently from the coefficient budgets. [Ping Xi, *Bilinear forms with trace functions over arbitrary sets, and applications to Sato–Tate*](https://arxiv.org/html/2211.14702)


There is a range qualification when citing Xi. After Theorem 1.2 Xi gives \(M>p^\varepsilon,\ M^{4/3}N>p^{1+\varepsilon}\) as a nontrivial range for bounded coefficients and fixed additive doubling. Its displayed estimate has extra factors for \(N>p^{2/3}\). For instance, with \(N=p,\ M\asymp p^{1/10}\), the product inside its \(1/(8r')\) power is at least of order \(p^{3/5}\): the two factors involving \(N^{3/2}/p\) contribute at least \(p^{1-9\lambda/(4r')}\). The displayed right side alone gives no saving in that example. For eligible hyper-Kloosterman kernels the large-\(N\) range can instead use Theorem 1.1 with the two sets interchanged. The stated range for those kernels supplies no exponent for the transformed orbit rows. [Xi, §1.2](https://arxiv.org/html/2211.14702)

## Fourth moment and effective support

The arithmetic input needed from the archived four-shift argument is a **complete row average**. For four distinct centers, lift a variable row character to \(\alpha\) and lift the four negative shifts to \(\beta_j\). The eight twists \(\beta_j,\beta_j\chi\) are distinct because restrictions distinguish different centers. Outside the at most eight exceptional \(\alpha\)'s, each normalized entry \(\sqrt n\,k(i-j)\) is \(\sqrt{p/n}\,(G(\chi)/\sqrt p)\operatorname{Re}[G(\alpha\beta_j)/G(\alpha\beta_j\chi)]\). The ratio has modulus one. Every term after expanding four real parts is a torus character with exponent \(+1\) on one twist and \(-1\) on its partner for each center (or the reverse). Its positive and negative total degrees are both four. Katz's quantitative Theorem 9.6 gives \(O(p^{-1/2})\) for its good-character mean, uniformly over the distinct twists. The exceptional terms cost \(O(p^{-1})\) by flatness. Averaging both lifts over the full character group recovers the physical mean because the real parts are invariant under swapping lifts. In particular reflected centers and the element of order two cause no further coincidences among distinct centers. I compared the hypothesis and fixed-degree bound on printed pp. 159–161 with the R199 transcription; the book scan's extracted equation has imperfect OCR, so I also used that transcription for the degree constant. No growing-degree estimate is needed. [Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, §9.4 and Thm. 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84) · [R199](native-claude-audit-199.md) · [Archived four-shift comparison](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md)

Set \(h_{ij}=\sqrt n E_{ij}\). For *each* ordered distinct quartet the adaptive deletion changes the original mean by at most
\[
 \frac{|\bigcup_{a=1}^4 S(j_a)|}{n}\sup_i\prod_{a=1}^4|\sqrt n K'_{ij_a}|
 \ll p^{-1/2}.
\]
The denominator stays \(n\). This uses only the union size for that quartet, so the deleted rows may depend on all the observed weights. Bounding the union of all blocks instead would lose this estimate. Thus the masked moment \(m_E=\mathbb E_i\prod_a h_{ij_a}\) has the same order per distinct quartet. No theorem for an incomplete character sum is invoked.

For repetitions write \(p_k(i)=\sum_j(u_jh_{ij})^k,\ X=p_1=\sqrt n V_i\). The ordered repeated-index polynomial is \(6X^2p_2-3p_2^2-8Xp_3+6p_4\), by subtracting \(24\) times the fourth elementary symmetric polynomial from \(X^4\). Pointwise \(|p_k|\ll1\) for \(k=2,3,4\), since \(\|u\|_2=1\) and \(h\) is bounded. Also \(\mathbb E X^2=\|Eu\|^2\le(5/4)^2\) because \(E=K'-A\) on the block columns. The mean *absolute value of this polynomial* is \(O(1)\); this does not require bounding the absolute sum of each repeated tuple individually. Consequently, with counting \(\ell^4\) norm,
\[
 n\|V\|_4^4=\mathbb E X^4
 = O(1)+\sum_{\rm ordered\ distinct}u_{j_1}\cdots u_{j_4}\,m_E(j_1,\ldots,j_4)
 \ll 1+p^{-1/2}\|u\|_1^4.
\]
This proves (8) at any energy. The archive's complete unrestricted comparison has independent-angle main term \((p^2/(4n^2))(3\|u\|_2^4-\tfrac32\sum u_i^4)\). No such exact main term for the masked repeats is needed here. Its older pairing with a nonnegative source and its projections refers to a different receiver and damping.

Hölder applied after assembling \(V\) gives
\[
 |\mathcal Q+P|\le\|f\|\|e\|_{4/3}\|V\|_4
 \ll\|f\| L_m^{1/2}\|e\|_2^{1/2} n^{-1/4}
       (1+p^{-1/8}\|u\|_1).
\]
Here interpolation uses counting norms on both factors. Under critical energy the factor \(L_m^{1/2}\|e\|_2^{1/2}n^{-1/4}\) is \(O(p^{1/24})\). To make this bound per unit \(\|f\|\) little-oh of \(s_0\), it suffices that \(\|u\|_1=o(p^{1/6})\), i.e.
\[
                 \frac{\|Br\|_1^2}{\|Br\|_2^2}=o(p^{1/3}).
\]
The \(1\) term alone is already subcritical. Since \(P\ge0\) and \(\|f\|\ll_C s_0\), this proves the signed upper bound on those sequences. At \(O(p^{1/3})\) alone the second term can still be critical in this calculation. The absolute pair bound only pays \(\|u\|_1^2=o(p^{1/6})\). An alternative sufficient input is an upper \(o(p^{1/6})\) for the actual signed distinct-quartet sum; the units follow from \(p^{1/24}(o(p^{1/6}))^{1/4}=o(p^{1/12})\). At the permitted support \(O_\eta(\sqrt p)\) the termwise quartic estimate can give \(O(p^{1/2})\), a loss of \(p^{1/3}\). The block Neumann series also gives \(\|B\|_{1\to1}\le4/3\), while \(\|Br\|\ge4\|r\|/5\). A sufficiently small effective support for \(r\) therefore transfers. The stated energy and persistence hypotheses establish only the larger support budget.

## Fixed-alignment incidence

For nonzero \(r\) at critical energy, \(\|V\|_2\le5/4,\ \|V\|_\infty\le(\sqrt p/n)\|u\|_1=O_{C,\eta}(p^{-1/4})\). Fix \(0<\lambda<1\). Keep \(I_\lambda\) where \(e_iV_i<0,\ |V_i|\ge\lambda p^{-5/12}\), and \(\lambda s_0|V_i|\le |e_i|\le\lambda^{-1}s_0|V_i|\). In the signed upper comparison one may drop the sites with \(e_iV_i\ge0\). The three discarded classes of opposite signs cost, per unit \(\|f\|\), at most
\[
 \lambda p^{-5/12}L_m,\qquad
 \lambda s_0\|V\|^2,\qquad
 (\lambda/s_0)\|e\|^2 .
\]
Their sum is \(O_{C,\eta}(\lambda s_0)\), with constant independent of \(\lambda\). This proves (10) including the subtraction of \(P\). On \(I_\lambda\), \(\lambda^2p^{-1/3}\le |e_i|\ll_{C,\eta}\lambda^{-1}p^{-1/6}\). At the root the work per unit \(\|f\|\) is \(O(p^{-1/4})\). At a retained receiver row \(e_i\ge(1/2-\gamma)r_i>0\), so incidence on such a row needs \(V_i<0\); the sum over \(I_\lambda\) otherwise ranges over **all** outputs.

**Sufficiency.** Suppose at each fixed \(\lambda\), along every critical-energy sequence with \(\|r\|\ge c s_0\) for a fixed \(c>0\),
\[
 \sum_{I_\lambda} e_i^2\le
     (\lambda s_0/\|f\|)P+o_\lambda(s_0^2).
\]
Then \(|e_iV_i|\le e_i^2/(\lambda s_0)\) on the retained set. After multiplying by \(\|f\|\) the priced term cancels \(P\) exactly once. Divide (10) by \(s_0^2\), take the prime limsup **with \(\lambda\) fixed**, and then send \(\lambda\downarrow0\). The residual \(o_\lambda(1)/\lambda\) vanishes in the first limit. This gives the required upper bound, contradicting (1) on every such nonvanishing-mass sequence. For \(\|r\|=o(s_0)\) equation (1) already pays the branch, and for \(r=0\) the test vanishes exactly. Subsequence extraction covers oscillating sizes. In (11), \(\|r\|\gg s_0\) means bounded below by a positive constant times \(s_0\), allowing \(\|r\|\asymp s_0\). A requirement imposed only when \(\|r\|/s_0\to\infty\) would be vacuous here. An alternative sufficient premise is \(|I_\lambda|=o(\sqrt p)\) for each fixed \(\lambda\), since \(\sum_{I_\lambda}|e_iV_i|\le\|e\|_2\|V\|_\infty\sqrt{|I_\lambda|}\).

**Necessary consequences of failure.** Pass to a critical-energy subsequence on which \(\|r\|\ge c s_0\). Equation (1) gives \(\mathcal Q\ge c' s_0^2\) eventually. As \(\|f\|\asymp\|r\|=O_C(s_0)\), choose one sufficiently small **fixed** \(\lambda\) so that the cutoff error absorbs at most half of this excess. Then
\[
 \sum_{I_\lambda}|e_iV_i|\ \ge\ P/\|f\|+c''s_0.
\]
The preceding count inequality forces \(|I_\lambda|\gg_{c,C,\eta}\sqrt p\). Cauchy with \(\|V\|_2\le5/4\) forces \(\sum_{I_\lambda}e_i^2\gg s_0^2=p^{1/6}\); the full energy bound also bounds this sum by \(O_C(s_0^2)\). In fact the lower ratio cutoff gives an excess of at least \(c''\lambda s_0^2\) over the priced allowance in (11). These are necessary scales for a failing subsequence. A large count or a failure of the sufficient upper test alone leaves the signs and full debit unresolved.

For a fixed \(e\), translating the entire exterior output, with its columns and blocks translated together, gives \(\mathbb E_z\sum_i |e_i| V_{i-z}^2=L_m\|V\|^2/n=O_C(p^{-1/2})\). Markov at \(\epsilon p^{-1/3}\) leaves a fraction \(O_{C,\epsilon}(p^{-1/6})\). The point selected by the common soft mark is exactly \(z=0\); this point may belong to that fraction for every prime. The passage-Gram roadmap translates different masked sources, with \(K+J\) in one factor and an endpoint telescope. Its mean controls no incidence weight at this specified point. [Passage-Gram roadmap](../coordination/roadmaps/delayed-window-passage-gram.md)

## Complete-source comparison at general energy

Pair the *whole* identity \(K'H_b=z_b+2\delta-\kappa w\) with \(r\). Since \(-\langle z_b,r\rangle=\|r\|^2+P\), self-adjointness gives
\[
 \mathcal Q_{\rm full}:=-\langle e,K'r\rangle-P
  =\|r\|^2+\kappa\langle w,r\rangle-2\langle\delta,r\rangle
                  -\langle e-H_b,K'r\rangle .
\]
This has no block inverse, correction or missing column. Both signed tests measure the same small-mass branch, although their values can differ. The right side differs from \(\|r\|^2\) by at most \(\kappa\gamma\|r\|^2+O((1+\sqrt\ell)\|r\|)\), where \(\kappa\gamma\le3/8\). The same coercive quadratic comparison as for (1) proves equivalence of \(\limsup\mathcal Q_{\rm full}/\sqrt T\le0\) and \(\|r\|^2=o(\sqrt T)\), with **no** critical-energy restriction. [Full-source supplement](../coordination/drafts/round-309-full-source-interface.md)

If \(r\ne0\), now use \(\tilde u=r/\|r\|\) and \(M=\sum_i|e_i||K'\tilde u(i)|^2\), with no masks. In general \(\mathcal Q_{\rm full}\le\|r\|\sqrt{L_m M}-P\). Thus \(L_m M=o(p^{1/6})\) suffices even if \(\|r\|/s_0\) is unbounded: combine the lower comparison with \(P\ge0\) and divide by \(\|r\|\) to obtain \((1-\kappa\gamma)\|r\|\le\sqrt{L_m M}+O(1+\sqrt\ell)=o(s_0)\). At \(r=0\) no \(M\) need be defined. The critical mass bound already proved gives the sufficient \(M=o(p^{-1/3})\).

For general energy use the *instantaneous* mass estimate of the zero-start warm orbit. Its parameter in the older lemma is the total floor weight \(\Omega\), uniformly bounded here, independent of \(W=\|w\|\). For clarity the two-time parallelogram identity yields \(\sum_k(g_{k+j}-g_k)^2\le\|y_j\|^2/2\le\Omega j\) by retaining the \(J\)-loss in the lag comparison. The one-time energy identity gives \(\sum_{k<N}g_k^2\le\Omega N\). Starting at any integer \(s\ge1\), compare adjacent blocks of length \(2^j\): the change in the forward mean on doubling is at most \(\sqrt\Omega/2\). At length \(2^{\lceil\log_2 s\rceil}\ge s\) the energy budget bounds the mean by \(\sqrt{2\Omega}\). Telescoping gives \(g_s\le\sqrt\Omega(\sqrt2+\lceil\log_2 s\rceil/2)\). Apply it at the actual late times \(s\asymp b\), for the fixed floor belonging to each prime, and add the stationary mass \(\|\Phi(w)\|_1\le2\sqrt n\). This proves \(L_m=O(\sqrt n\log(2+T))\). Therefore \(M=o(p^{-1/3}/\log(2+T))\) suffices on general sequences. The estimate uses §§1–3 of the older note, valid at positive floors and at every depth. Its later fixed-depth, field-first mixing conclusion gives no rate for \(T=\lceil n^{1/3}\rceil\). [Instantaneous mass lemma](astra-iterate-8.md)

## Evidence and provenance

All 17 supplied frozen paths matched their specified SHA-256 digests. The recovered report hashes to \(\texttt{61d3ce64…e64de2}\), and the separate full-source supplement to \(\texttt{7a91ef18…7290d}\). The recovery record records successful writes and no normal terminal event; it identifies the bytes, without certifying their argument. The coordinator record named in the mission is absent from this export, so its stated digest was not independently verified. The frozen R309 acceptance covers an abstract noncirculant obstruction; its example supplies no prime-orbit data. R308's accepted sufficient condition is the sum of *both* actual off-root dual squared norms \(o(\sqrt T)\) at one integer \(b\le h(p)\le4T^2\) for each eligible prime. The comparison here uses only \(h=b\). The earlier prescribed-width scalar and trial conditions retain their original scopes. [R309 acceptance](round-309-acceptance.json) · [R308 acceptance](round-308-acceptance.json) · [R307 acceptance](round-307-acceptance.json) · [Recovery record](../coordination/drafts/round-309-prime-rollout-recovery.json)

I ran the unchanged checker with the prescribed interpreter, one BLAS/vecLib thread and \(-B\). Its stdout was identical to the archived JSONL, all 1,024 bytes, SHA-256 \(\texttt{99dfe9bcff45ef95806726be8b0630fb6786fade29038c9b3aee0a6d6f29a7d0}\). At \(p=13,29,101,173\) it tests every ambient Mellin pair and every **unrestricted** column pair for the ordinary kernel with binary64 \(q=|\text{warm late mean}-\text{approximate cold damped activation}|\). Maximum absolute errors across the rows were \(3.42\cdot10^{-14}\) for Mellin and \(5.56\cdot10^{-17}\) for columns (rounded up). It checks the \(d\ne0,\ x=1\) fiber and a diagonal cap. Its finite choice \(\ell=\lfloor\sqrt T\rfloor\) does not form an \(o(\sqrt T)\) sequence. It does not construct \(r,f,P\), impose the one- or two-block masks, or test a nonzero marked signed incidence. Those conclusions above are analytic. The candidate's other in-memory checks are author-reported only. [Checker](../coordination/drafts/round-309-jacobi-two-column-input/check.py) · [Diagnostic](../coordination/drafts/round-309-jacobi-two-column-input/diagnostic.md) · [Archived rows](../coordination/drafts/round-309-jacobi-two-column-input/replay.jsonl)

## Verdict

**Supported as conditional prime interfaces.** Equations (1)–(3) retain the original endpoints, activation differences, full price and correct column masks. Equations (4)–(9) have the stated counting powers, with the quartic effective-support threshold \(o(p^{1/3})\) restricted to \(W^2=O(\sqrt T)\). Equations (10)–(11) give a sufficient priced incidence bound in that regime and necessary obstruction scales on a failing subsequence. The complete-source identity and equivalence hold at general energy, with the unmasked unit receiver \(r/\|r\|\) for its Cauchy test. No numbered identity needs a sign or exponent correction. The large-set qualification on citing Xi’s displayed estimate is given above. The mask, energy restriction, zero branch and order of limits are essential when citing the criteria.

**First unpaid estimate.** At every fixed \(\eta,\gamma\) and the prescribed width, one still needs, along all genuine eligible primes for the ordinary \(+K\) orbit,
\[
 \limsup_{p\to\infty}
 \frac{-\langle e,(K'-A)Br\rangle-\langle r,C+\theta\mathbf1\rangle}{\sqrt T}\le0
 \qquad(K'=K).
\]
Equivalently one may seek the same upper bound with \(K'r\) in the first pairing and the identical price. The missing premise on the critical incidence route is (11) at the actual marked alignment with these weights; the available support bound is \(O_\eta(\sqrt p)\) at fixed critical energy. Per-pair Type II estimates followed by absolute summation, the translated mean, and the four finite rows give no such bound. A failed sufficient test gives no cofinal counterexample. Larger energies, other receiver branches, R308's two-dual sufficient estimate and the original prime tail remain open. The reverse orientation would require its own signed work and price.

