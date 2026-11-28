# Translation constraints on the common receiver mask

At critical energy, the two actual receiver blocks admit a common mask of size \(O(T^{5/2})\) if the compressed spectral interval has fixed width. A critical overlap forces that mask to have few near periods in the physical character group. For receivers with first norm of order \(T^{3/4}\), the mask needs at least order \(T\) cyclic intervals in every generator order, even after a small change in symmetric difference. The deductions await independent review.

## A smaller common mask with fixed spectral width

Use the [common sector construction](delayed-window-passage-receiver-common-sector-mask.md) on the original positive-floor orbit. Keep the critical-energy bound, the actual starts \(u,u+H\), \(n=(p-1)/2\asymp T^3\), \(R=T^{1/4}\), and the actual credited receiver \(0\le f\le B_\eta\) with off-mark support \(G\), \(\|f\|\asymp R\), and \(\|f\|_1=\beta T\). The [height refinement](delayed-window-passage-receiver-static-diagonals.md#a-nonnegative-inverse-probe-and-a-sharper-source-band) retains a fixed signed margin and gives \(T^{-1/4}\ll\beta\ll1\), where the implicit upper constant can depend on the original receiver bounds. Fix a spectral width \(0<\epsilon<1/2\) and a sufficiently small tolerance \(\sigma>0\) depending on the signed margin and \(\epsilon\).

Use the actual synchronized blocks of length \(L=\lfloor c_0 R^2\rfloor\) with \(c_0>0\) sufficiently small. The individual activation rows differ from their block means by \(O(\sqrt L)\le\sigma R\), and the block means retain the signed margin. The mass and marked recursion in the common sector construction now give \(\ell^1\) mass \(O_{c_0}(\sqrt n)\) and marked values \(O_{c_0}(1)\) for each mean. Every off-mark product \(\langle\bar U_i,\bar V_j\rangle_{\rm bulk}\) is \(O_{c_0}(1)\) by the [four mean-product budgets](delayed-window-passage-receiver-short-block-resolvent.md#averaging-the-switching-charge).

With fixed positive constants \(d_0,d_1\), put \(\nu=d_0/T\), \(\lambda=d_1T^{-1/2}\), and let \(N\) contain \(G\) and all off-mark sites where \(\max_j\bar V_j\ge\nu\) and \(\max_j\bar U_j\le\lambda\). The first norms of the negative means give \(|N|=O_{c_0,d_0}(T^{5/2})\), including \(|G|=O(\sqrt n)\). On \(N\setminus G\) the positive squared norms are \(O_{c_0}(\lambda/\nu)=O_{c_0}((d_1/d_0)R^2)\). On \(G\) the full original positive credit gives \(O(R/L)\) in norm, including the possible one row outside the charged credit. The negative squared norm below \(\nu\) is \(O_{c_0}(d_0R^2)\). For the part where \(\max_j\bar U_j>\lambda\), use the [four-shift height inequality](delayed-window-receiver-fourth-moment.md#critical-energy-cannot-concentrate-on-fewer-than-order-t-sites) for the negative means. Their normalized first mass is bounded, and \(\|P_+\bar V_j\|\le O(R/L)\) by telescoping the mean velocity. The part above \(C_{c_0}/R\) costs \(O_{c_0}(T^{1/4})\) in squared norm by (4) of that inequality. The capped part costs \(O_{c_0}(1/(R\lambda))=O_{c_0,d_1}(T^{1/4})\) by the mean-product budgets. The mark costs \(O_{c_0}(1)\). Choose \(d_0\) small after \(c_0\), then choose \(d_1/d_0\) small. The wrong-sector activation norms for all actual times in the two blocks are then \(O(\sigma R)\), with an absolute factor in the tolerance.

Write \(Q_0=K+J_0\), \(A_N=(Q_0)_{N,N}\), and \(\Pi_N^-={\bf1}_{[-1,-1+\epsilon]}(A_N)\). The same compression argument as in the common sector construction gives \(\|(I+A_N)(V_t)_N\|=O(\sigma R)+O_{c_0}(1)\) on both blocks. The constant sector here costs \(O_{c_0}(1)+O(\sqrt L)\) by comparison with the block mean. The other compressed sector has the same error bound. By taking \(\sigma\) sufficiently small relative to \(\epsilon\), the critical receiver margin implies \(\|\Pi_N^- f\|\gg R\). In particular
\[
 \|\mathbf1_N Q_0 f\|^2=\|A_N f\|^2\ge (1-\epsilon)^2\|\Pi_N^- f\|^2\gg R^2.       \tag{1}
\]

## Transfer to translated masks

Work on the physical group \(X=\widehat Q\) in additive notation, with \(M=\mathbf1_N\), \(\rho=|N|/n\), \(W(x)=|(Q_0 f)(x)|^2\), and
\[
 F(s)=\sum_x M(x-s)W(x),\qquad C(z)=\sum_x W(x)\overline{x(z)}\quad(z\in Q).
\]
Use normalized Fourier coefficients \(\widehat M(z)=n^{-1}\sum_x M(x)\overline{x(z)}\), and the same normalization for \(\widehat F\). Direct summation gives \(\widehat F(z)=\overline{\widehat M(z)} C(z)\), with \(\widehat F(1)=\rho\|f\|^2\) because \(Q_0\) is an involution.

For a nonconstant \(z\), each character-weighted product of two translates of the \(Q_0\) kernel is a unit phase times the [diagonal multiplier](delayed-window-passage-receiver-static-diagonals.md#the-complete-multiplier-on-each-physical-offset) with the sign at unity changed from zero to one. This changes the multiplier by at most \(2/n\), from the two terms where one of its sign arguments is unity. The two distinct quadratic roots in the complete sum give a bound \(O(p^{-1/2})\), uniformly in the two translates and the nonconstant \(z\). Expanding \(W\) and summing absolute input weights gives
\[
 \sup_{z\ne1}|C(z)|\ll p^{-1/2}\|f\|_1^2\ll\beta^2R^2.
 \tag{2}
\]
The character-sum bound is the pure multiplicative case of [Cochrane and Pinner, Theorem 1.2](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf#page=4).

Fourier inversion and Parseval now give
\[
 \begin{aligned}
 F(0)&\le\rho\|f\|^2+O\left(\beta^2R^2\sum_{z\ne1}|\widehat M(z)|\right),\\
 \frac1n\sum_s |F(s)-\rho\|f\|^2|^2&\ll\beta^4 R^4\rho(1-\rho).
 \end{aligned}                                                     \tag{3}
\]
Thus (1) forces nonconstant Fourier \(\ell^1\) norm \(\gg\beta^{-2}\). For any fixed positive threshold in units of \(R^2\), the number of translations above that threshold is \(O(\beta^4|N|)\). This uses \(\rho=o(1)\) and estimates every translation of the original mask by the same fixed probe.

## Near periods and interval complexity

The four-shift estimate also applies to \(Q_0 f=Kf+J_0f\), since \(\|J_0 f\|_4=n^{-3/4}\|f\|_1\). It yields \(\|Q_0 f\|_4\ll\beta T^{-1/8}\) using \(\beta\gg T^{-1/4}\). For every set \(D\),
\[
 \sum_{x\in D}W(x)\ll\beta^2 T^{-1/4}\sqrt{|D|}.                 \tag{4}
\]
Consequently every shift satisfying \(|(N+s)\triangle N|\le cT^{3/2}/\beta^4\), with \(c>0\) small enough, retains a fixed positive fraction of the critical value in (1). By (3) there are \(O(\beta^4|N|)\) such shifts.

The same argument applies to any \(N'\) with \(|N'\triangle N|\le c T^{3/2}/\beta^4\), taking \(c\) smaller if needed. Then \(|N'|\asymp|N|\), since (1) and (4) force \(|N|\gg T^{3/2}/\beta^4\). Suppose \(N'\) is a union of \(k\) intervals in the order given by a cyclic generator of \(X\). An integer shift of size at most \(h\) in this order changes at most \(2kh\) sites. Taking \(h=\lfloor cT^{3/2}/(2k\beta^4)\rfloor\) gives \(1+h\) distinct near periods, since \(T^{3/2}/\beta^4=O(T^{5/2})=o(n)\). It follows that
\[
 k\gg \frac{T^{3/2}}{\beta^8|N|}\gg\frac{1}{\beta^8 T}.         \tag{5}
\]
At \(\beta\asymp T^{-1/4}\) this gives \(k\gg T\), uniformly over the generator. This is a restriction on structured approximations to the actual mask. A prime-uniform bound for its overlap in (1) and the original first tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-mask-translations-check.py) constructs the common mask from two actual pairs of blocks. It compares the full translated profile with direct shift sums, checks the variance identity and the symmetric-difference estimate, and compares Fourier coefficients of two kernel columns with their complete diagonal sum. Both settings passed at \(p=997,12553,100049\). The largest absolute residual across these checks was below \(5.9\times10^{-17}\). These floating-point checks concern the identities at the indicated finite cutoffs.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-mask-translations-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-mask-translations-check.py --primes 997 12553 100049 \
  --width-factor 1.25 --positive-factor .04 --negative-factor .42 --block 2 --credit-cap 1
~~~
