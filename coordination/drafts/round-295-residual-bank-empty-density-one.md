# The residual Paley bank is empty on a relative-density-one set of primes

Use the genuine prime family \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N=T^{1/4}\), \(G=\log(2+T)\) and \(d(n)\) for the divisor count. The residual exact-order set \(\mathscr D_\sharp\) uses the original R288 and R289 cuts. The statement below concerns the ambient prime family before any orbit qualification. It gives a uniform exceptional-prime count for the signed bank. The full first gate keeps its original qualifying-prime limsup. This independent argument awaits review. [Original residual-order cutoff](../../research/gpt-independent-audit-289.md)

## A necessary interval for the divisor of a shifted prime

For any \(e\in\mathscr D_\sharp\), the original symbol is a signed sum over frequencies of exact order \(e\). Thus its one-sided maximum satisfies \(M_e^-\le\varphi(e)\le e\), by the triangle inequality. The tested order range and the strict R289 cutoff imply, at large primes,
\[
 e\mid n,qquad \frac{\sqrt T}{d(n)G^4}<e\le\lfloor\sqrt T\rfloor .        \tag{1}
\]
In particular \(e\mid p-1\). This implication only uses the prescribed bank, so the mask, clipped receiver and stopping times play no role in this part of the count.

On a dyadic prime range \(X/2<p\le X\), first exclude \(d(n)>(\log X)^4\). The map \(p\mapsto n\) is injective. By the elementary divisor-sum bound \(\sum_{n\le X}d(n)\ll X\log X\), the number of these exceptions is \(O(X/(\log X)^3)\). On the other primes, (1) puts the required divisor of \(p-1\) into \((y,z]\), where we may take
\[
 y=\frac{X^{1/6}}{4(\log X)^8},\qquad z=2X^{1/6} .                       \tag{2}
\]
Indeed \(n\ge X/5\) on this slab for large \(X\), \(G\le\log X\), and \(\sqrt T\le 2X^{1/6}\). The constants in (2) allow the integer ceilings and the strict lower cut in (1).

## Count genuine exceptional primes by Ford's shifted-prime estimate

Write \(H(X,y,z)\) for the number of integers up to \(X\) having a divisor in \((y,z]\), and \(H(X,y,z;\mathcal P_{-1})\) for the count restricted to shifted primes \(p-1\). In (2) we have \(y\le\sqrt X\), \(z-y\ge(\log y)^{2/3}\), and \(z\le X\) eventually. Thus Ford's Theorem 6 for shift \(-1\) bounds the latter count by \(O(H(X,y,z)/\log X)\). In Theorem 1(v), the case \(2y\le z\le y^2\) applies. Put \(u=\log(z/y)/\log y\) and \(\delta=1-(1+\log\log 2)/\log 2>0\). Ford's estimate here is
\[
 H(X,y,z)\ll X u^\delta (\log(2/u))^{-3/2} .                              \tag{3}
\]
For (2), \(u\asymp(\log\log X)/\log X\) and \(\log(2/u)\asymp\log\log X\). Substitution and the already counted divisor-function exceptions yield
\[
 \#\{X/2<p\le X:\ p\equiv1\ (4),\ \mathscr D_\sharp\ne\varnothing\}
 \ll \frac{X}{(\log X)^{1+\delta}(\log\log X)^{3/2-\delta}}.             \tag{4}
\]
This use of (3) is over the whole polylogarithmically wide interval. Treating each dyadic divisor interval separately would lose a factor of order \(\log\log X\). Summing (4) over dyadic prime slabs above \(\sqrt X\) changes only the absolute constant, since their logarithms are comparable to \(\log X\) and their lengths sum geometrically. The primes up to \(\sqrt X\) contribute \(O(\sqrt X)\). By the prime number theorem in the progression \(1\pmod4\), the exceptional relative proportion is therefore
\[
 O\big((\log X)^{-\delta}(\log\log X)^{\delta-3/2}\big)=o(1) .            \tag{5}
\]
[Ford, Theorems 1 and 6](https://annals.math.princeton.edu/wp-content/uploads/annals-v168-n2-p01.pdf)

## Effect on the original first gate

On the complement of the counted exceptional set the residual probe, the residual bank window and its spatial correction \(e_J[\tau_{\rm bank}]\) all vanish exactly. This uses emptiness of the residual orders. The unshortened original complementary input and its original projections remain the ones in R294. On this part of the ambient prime family, the original signed first gate reduces to the positive part of the pooled marked comparison \(\sum_{s<b}w_s-L\), at scale \(N\) and with the inherited subscale error. This reduction uses the same clipped prefix, signed deep prices, warm charge and both lag windows. [Original empty-bank case and complete price](../../research/gpt-independent-audit-294.md)

Also, for every fixed sufficiently large \(M\) the normalized residual bank contribution has bounded magnitude on the genuine qualifying family by the original bounded probe and endpoint norm. Its ambient prime mean of any fixed positive power, with value zero off that qualifying family, is consequently bounded by the exceptional proportion (5), up to a constant depending on the power and \(M\). This gives a prime-average result for the bank. The ordinary qualifying limsup still includes the exceptional primes, and no density assumption on the qualifying family has entered. The signed pooled marked comparison on the bank-free primes and the full joint comparison on the exceptional primes remain open. [Original bounded probe and signed state readout](../../research/gpt-warm-class-signed-mixing-294.md)

The existing \(p=181\) R292 and R294 replays passed. In the prescribed finite R292 control the heavy list, its window and its Gram are zero, while the signed marked terms remain present. The enlarged control exercises their separation. Equation (5) follows from the divisor count above. [Existing finite companion replay](../../research/paley-292-joint-pooled-window-credit-verify.py) · [Warm mixing replay](../../research/paley-294-warm-class-signed-mixing-check.py)
