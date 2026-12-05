# R307 post-dispatch elimination · static fifth-moment bound and the 2-norm endpoint

The source is session `01a23680-e24b-7361-b9dd-4c7e8dcfc1e5`. The exact construction is recorded as given in the submission and awaits independent review. This supplementary note belongs to the positive budget of `cand:delayed-window-negative-tail`. [R307 checkpoint](round-307.md) · [Limited acceptance](../../research/round-307-acceptance.json)

## Scope of the elimination

Let \(p\equiv1\bmod4\) be a genuine prime, \(n=(p-1)/2\), and take the original width \(h=\lceil2T^{9/10}\rceil\), where \(T=\lceil n^{1/3}\rceil\), \(L=2h^2/T^{3/2}\asymp n^{1/10}\). Let \(k=\lceil\sqrt n\rceil\), \(m=\lfloor n/(2\sqrt p)\rfloor\). For a non-root set \(I\), the counting norm and the cross-set sums are kept as before:
\[
 S_I(d)=\sum_{i\in I}d_i,\qquad
 R_I(d)=\sum_{j\notin I\cup\{0\}}d_j(K\mathbf1_I)_j.
\]
The submission constructs an even, nonnegative, root-one static row \(d\in\operatorname{ran}(J+P_+)\). For each fixed \(0<r\le5\), its non-root normalized moment is \(n^{r/2-1}\sum_{i\ne0}d_i^r=O(1)\). Its counting 2-norm distance from the uniform-scale positive hard witness \(b\) is \(O(n^{-3/20})\), while \(S_k(d)\gtrsim L\), and for some \(|I|\le m\) one has \(R_I(d)\gtrsim L\). Therefore static purity, the ordinary bounded fifth moment and directionless 2-norm control at this endpoint precision, even used together, still cannot yield the positive budget. The KKT conditions of the actual soft optimizer are not imposed in this construction. [Cross-set formulation](../drafts/round-307-post-dispatch-general-cross-set.md)

## Construction and scales

Take
\[
 b=\frac{(2/\sqrt n)\mathbf1+P_+e_0}{2/\sqrt n+(P_+)_{00}},
 \qquad
 v=b+n^{-2/5}P_+\mathbf1_I,\qquad d=v/v_0 .
\]
The base row is root-one and even. By \(P_+=(I-J+K)/2\) and the Jacobi entry bound, the non-root \(b_i\asymp n^{-1/2}\).

Avoiding \(0,n/2\), on the remaining coordinates do independent Bernoulli sampling by inversion pairs \(\{i,-i\}\), choosing the probability so that \(\mathbb E|I|=m/2\). For each coordinate, the pairwise coefficients of \((K\mathbf1_I)_j\) are \(O(n^{-1/2})\), the variance is \(O(n^{-1/2})\), and after using \(K\mathbf1=0\) the mean is \(O(n^{-1})\). Bernstein's inequality, the union bound and concentration of the sample count give \(|I|\asymp\sqrt n\), \(|I|\le m\) and
\[
 \|K\mathbf1_I\|_\infty=O(n^{-1/4}\sqrt{\log n}).
\]
This follows the method of the [R302 static Bernoulli projection construction](../drafts/round-302-triangular-covariance-screen.md).

Inside \(I\) the projection perturbation adds \(\Theta(n^{-2/5})\); outside \(I\) and at the root it is \(O(n^{-13/20}\sqrt{\log n})\). Root normalization preserves positivity, evenness and the exact sector. The contribution of the high entries to the normalized moment of order \(r\) is \(O(n^{r/10-1/2})\). Projection contraction and root normalization give \(\|d-b\|_2=O(n^{-2/5}\sqrt{|I|})=O(n^{-3/20})\). \(I\) is the actual set of the top \(|I|\) positions, so \(S_k(d)\ge S_I(d)\asymp n^{1/10}\). On the other hand \(Kd=d-Jd\), so
\[
 R_I(d)=S_I(d)-\langle\mathbf1_I,Jd\rangle-d_0(K\mathbf1_I)_0
              -\langle K\mathbf1_I,d\mathbf1_I\rangle
        \ \ge\ \tfrac12 S_I(d)-O(1).
\]
Here the total mass \(O(\sqrt n)\), root-one and \(|I|\le m\) control the mean and root terms, and the entry bound gives \(|\langle K\mathbf1_I,d\mathbf1_I\rangle|\le S_I(d)/2\). The same cross-set sum for the base row is \(O(1)\). When the top sum is paid with the Cauchy bound \(\sqrt{k}\|d-b\|_2\), \(o(n^{-3/20})\) suffices, whereas the endpoint \(O(n^{-3/20})\) alone is insufficient in the static class above.

## Fifth-moment tail condition for the same positive budget

For the original soft optimizer \(d_-\), on its non-root coordinates set \(Z_i=\sqrt n\,d_{-,i}\). If, along all the prescribed genuine primes, for every fixed \(\varepsilon>0\) one has
\[
 \frac1n\sum_{\substack{i\ne0\\Z_i>\varepsilon L}} Z_i^5=o(1),
\]
then the contribution of the high entries among the \(k\) selected points is bounded by Hölder as \(o(L)\), and the contribution of the low entries is at most \(k\varepsilon L/\sqrt n=(\varepsilon+o(1))L\), hence \(S_k(d_-)=o(L)\). The ordinary bounded fifth moment does not exclude the static counterexample above. The fifth-moment tail remains to be proved for the actual optimizer, and the same price gap also needs the non-root squared-energy budget of the opposite side \(d_+\).

The submission reports a binary64 static re-check over eight finite fields and two kinds of sector. In the positive/negative comparison of the genuine prime \(1032193\) and its paired genuine square, \(R_I/L\) is about \(0.108\). These readings serve as a comparison for the static construction and were not replayed by the coordinator side.
