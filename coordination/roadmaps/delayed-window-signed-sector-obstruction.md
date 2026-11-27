# Signed terminal transport and its negative-sector obstruction

2026-11-27. Research draft. Use the same delayed window
\(T=\lceil n^{1/3}\rceil\), \(\tau=1/T\),
\(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\).
The all-prime tail estimate remains open. The second Jacobi estimate
is separate. R218 remains on hold.

## The actual signed convolution

Use the notation of the [zero-floor transport reduction](delayed-window-zero-floor-transport.md).
Let \(y=y_b^0\), \(\psi=\psi_b^0\), \(\delta=y_{b+1}^0-y_b^0\),
\(\mathcal L=\log(2+T)\), and \(B=\sqrt T/\mathcal L^2\).
Split its source \(W\) by the actual sign of \(y\):
\[
 W_s(i)=\mathbf1_{i\ne0}(s y(i)-B)_+,qquad s=\pm1,qquad W=W_++W_-.
\]
Write \(A_s=(\psi+s y)/2\). The recurrence and \(K^2=I-J\) give
\[
 (K-sI)A_s=(I-sK)\delta-\tfrac{s}{2}J\psi.
 \tag{1}
\]
Indeed \(K\psi=y+2\delta\) and
\(Ky=(I-J)\psi-2K\delta\).
The [terminal speed bound](delayed-window-terminal-occupation.md#末端速度)
gives \(\|\delta\|_2^2=O(n/\sqrt T)\). The
[instantaneous mass estimate](../../research/astra-iterate-8.md#3-a-logarithmic-bound-for-instantaneous-mass)
gives \(\|\psi\|_1=O(n\mathcal L)\). The same mass estimate
applies to each preceding \(\psi_t^0\), \(t\le b\). Since
\(y_b^0=\sum_{j=1}^b2^{-j}K\psi_{b-j}^0\) and
\(|K_{ij}|\le\sqrt p/n\), it follows that
\(\|y\|_\infty=O(\sqrt n\mathcal L)\). This also bounds the
omitted entry \(A_s(0)\). On the bulk, \(A_s=(s y)_+\) and
\(\sum_{i\ne0}\min((s y_i)_+,B)^2=O(nB\mathcal L)\).
Thus uniformly over the eligible primes,
\[
 \|r_s\|_2^2
 :=\|(K-sI)W_s\|_2^2
 \ll n/\sqrt T+n\mathcal L^2+n B\mathcal L
 \ll d^2\sqrt n/\mathcal L.
 \tag{2}
\]

For any nonnegative test \(v\), including the one on the actual
negativity frequencies, (2) yields
\[
 -\langle v,KW_+\rangle\le O(d n^{1/4}/\sqrt{\mathcal L})\|v\|_2,
 \qquad
 -\langle v,KW_-\rangle
 =\langle v,W_-\rangle+O(d n^{1/4}/\sqrt{\mathcal L})\|v\|_2.
 \tag{3}
\]
The first estimate also holds in absolute value on tests supported
where \(y_b^0<0\), since there \(\langle v,W_+\rangle=0\).
On arbitrary nonnegative tests only the harmful sign is bounded in
the first estimate.
Equivalently, in the terminal source formula one can replace
\(-KW/d\) by \((W_--W_+)/d\) with a counting-norm error
\(o(n^{1/4})\). For every fixed \(\eta>0\) and every
nonnegative retained occupation \(C^{\rm keep}\), its unperturbed
hinge agrees pointwise with
\(((W_--C^{\rm keep})/d-\eta)_+\): the two sources have disjoint
supports, and the positive source cannot create a deficit. This
makes the limitation of a full-convolution cancellation estimate
explicit at the requested scale.

In particular let \(F=E-U\) for the **original positive-floor window**
and \(v=(F-\eta)_+\), with fixed \(\eta>0\) and root omitted.
The endpoint formula in the transport reduction reads
\(F=(x-C)/d+e+u\), with \(x=(-y_b^0)_+\), \(C\ge0\),
\(\|e\|_2^2=O(n^{1/3})\), and \(\|u\|_\infty=o(1)\).
Moreover \(\|x-W_-\|_{2,\mathrm{bulk}}^2=O(nB\mathcal L)\).
Pair the formula with \(v\) and retain the threshold and occupation.
Then
\[
 \frac{\langle v,W_-\rangle}{d}
 \ge \|v\|_2^2+(\eta-o(1))\|v\|_1+\frac{\langle v,C\rangle}{d}
     -O(n^{1/4}/\sqrt{\mathcal L})\|v\|_2.
 \tag{4}
\]
Consequently, along any sequence with \(\|v\|_2^2\gg\sqrt n\),
the error in (3) is \(o(d\|v\|_2^2)\) and the negative-source
term in (3) is at least \((1-o(1))d\|v\|_2^2\).
This rules out trying to cancel the two source signs on a putative
failing sequence. The same-sign negative component is almost
unchanged by \(-K\).

## A necessary compression and mass scale

With \(S=\operatorname{supp} W_-\), if the tail fails at a fixed
threshold then (4) implies \(\|W_-\|_2\gg d n^{1/4}\).
Since the spectrum of \(I+K\) is contained in \(\{0,1,2\}\),
\[
 0\le \langle W_-,(I+K)W_-\rangle
    \le \|(I+K)W_-\|_2^2.
\]
Thus on a failing sequence
\[
 \lambda_{\min}(K_{S,S})\le -1+O(\mathcal L^{-1}),
 \qquad |S|\ge (1-O(\mathcal L^{-1}))\,n/\sqrt p.
 \tag{5}
\]
For the cardinality bound use the nonnegative vector \(W_-\),
\(-\langle W_-,KW_-\rangle\le(\sqrt p/n)\|W_-\|_1^2\)
and Cauchy–Schwarz on its support. The same entry bound and (4)
give \(\|W_-\|_1\gg d\sqrt n\).
The known upper on \(|S|\) is \(O(n\mathcal L^3/\sqrt T)\);
(5) permits substantial support above the coherence scale.
An actual-support compression gap
\(\mathcal L(1+\lambda_{\min}(K_{S,S}))\to\infty\), uniformly
through primes with \(W_-\ne0\), would suffice for the first tail:
it gives \(\|W_-\|_2=o(d n^{1/4})\) by (2) and hence the tail
claim by (4). It is a sufficient condition, not an asserted estimate.

## An exact coherent-reflection obstruction at the same window

The field-general data used in the energy estimates and the entry
bound do not alone imply the first tail result, even for the genuine
damped nonlinear orbit of a coherent reflection. Here is an explicit
family, with no claim that its matrix is a Paley multiplier.

Let \(m=2^k\ge4\), \(n=2m^2\), and let the coordinates be
\((u,v,j)\in\mathbb F_2^k\times\mathbb F_2^k\times\mathbb F_2\).
Take the full normalized Walsh matrix \(H\) with kernel
\[
  H_{(u,v,j),(u',v',j')}
      =n^{-1/2}(-1)^{u\cdot v'+v\cdot u'+jj'} .
\]
It is symmetric orthogonal. In each sheet \(j\), partition into
the singleton \(r_j=(0,0,j)\), the remainder of
\(A_j=\{(u,0,j)\}\), and the two exterior cells \(v\ne0\)
with \(c(u,v)=(-1)^{u\cdot v}=\pm1\). The cell-constant space
\(D\) is invariant under \(H\). Indeed the first two factors'
Walsh transform exchanges the constant and the normalized
\((0,0)\) atom, fixes \(\mathbf1_{v=0}\), and fixes \(c\).
Therefore it also fixes \(c\mathbf1_{v\ne0}=c-\mathbf1_{v=0}\).
The last two-point Walsh factor only mixes the sheets.

Let \(E\) denote the union of the exterior cells, and let
\(\alpha=m/n\). The following are orthonormal in \(D\):
\[
 j_* = n^{-1/2}\mathbf1,\qquad
 V=(\mathbf1_{A_0}-\alpha\mathbf1)/\sqrt{m(1-\alpha)},\qquad
 U_j=(e_{r_j}-\mathbf1_{A_j}/m)/\sqrt{1-1/m},
\]
\[
 W_0=c\mathbf1_E/\sqrt{|E|},\qquad
 W_1=(-1)^j W_0.
\]
Balance of \(c\) on each exterior sheet gives the orthogonality
to constants on that sheet. Define \(K\) on \(D\) by killing
\(j_*\), sending \(V\) to \(-V\), swapping each \(U_j,W_j\),
and acting as the identity on the remaining orthogonal complement
in \(D\). Set \(K=H\) on \(D^\perp\). Then \(K=K^T\),
\(K\mathbf1=0\), and \(K^2=I-J\).

There is a uniform entry bound \(|K_{ij}|\le C/\sqrt n\).
The contribution from \(D^\perp\) has matrix \(H-P_D H P_D\).
Each entry of \(P_D H P_D\) is a cell average of entries of
\(H\), so this contribution is bounded by \(2/\sqrt n\).
Inside \(D\), the \(VV^T\) bound is \(O(1/m)\), and each
swap term has entry bound \(O(1/\sqrt n)\). The remaining
projection acts on vectors constant on **all of** each \(A_j\)
by orthogonality to \(U_j\). The cells of this coarser partition
have size at least \(m\), so each entry of its subspace
projection has modulus at most \(1/m\).

Run the original weight rule and original delayed window at root
\(r_0\) on this \(K\). The orbit is constant on the five cells
\(r_0,A_0\setminus\{r_0\},A_1,E_+,E_-\), with exterior sign
cells merged across sheets. The space spanned by their indicators
has orthonormal basis \(j_*,V,U_0,W_0,V_1\), where \(V_1\) is
the normalized vector
\(\mathbf1_{A_1}-\frac{m}{n-m}\mathbf1_{A_0^c}\).
It is invariant under \(K\) and the coordinatewise activation.
The energy bound gives \(\|z_t\|_2=O(\sqrt T)\) for \(0\le t\le b\).
Thus the exterior values of \(z_t\) are
\(\ell_t\pm c_t/\sqrt{|E|}\), where
\(|\ell_t|=O(\sqrt T\,\sqrt m/n)\)
because \(V,V_1\) are each \(O(\sqrt m/n)\) on the exterior.
The two signs have equal cardinality. Evenness and the
1-Lipschitz property of the bulk activation imply
\[
 |\langle W_0,\phi_t\rangle|\le\sqrt{|E|}|\ell_t|
   =O(\sqrt{T/m}).
\]
The update for the \(U_0\) coefficient halves its previous
value plus this pairing. Starting from zero its modulus is
\(O(\sqrt{T/m})\), uniformly through \(b\). Since
\(V(r_0)=O(m^{-1/2})\) and \(V_1(r_0)=W_0(r_0)=0\),
this proves \(z_t(r_0)=O(\sqrt{T/m})=o(1)\).

For the original projected row \(R_+=U-E\), therefore,
\(R_+(r_0)/\sqrt n=1+o(1)\).
In fact the raw marked average tends to one in physical units,
and the endpoint correction in those units is bounded by
\(\|z_b-z_a\|_2/d=O(T^{-1/2})\).
Its mean \(g\le1+o(1)\) follows by the same energy telescope
and \(a=o(d)\). Also \(R_+\) is orthogonal to \(V\)
by construction, so \(\sum_{A_0}R_+=m g\).
It is constant over \(A_0\setminus\{r_0\}\), and hence there
\[
 R_+(i)=\frac{m g-R_+(r_0)}{m-1}\le1-\sqrt2+o(1).
\]
For every fixed \(0<\eta<\sqrt2-1\) this gives the **actual**
tail lower bound
\[
 \liminf_{k\to\infty}\frac1{\sqrt n}
 \sum_i(E_i-U_i-\eta)_+^2
 \ge\frac{(\sqrt2-1-\eta)^2}{\sqrt2}>0.
\]
The comparison uses the same floor, window, projection, zero start,
and marked weight. It uses a coherent Walsh-based reflection
with a deliberately planted negative mode. It leaves open whether
the actual prime Paley trajectory can produce the corresponding
large negative-sector concentration.

## Finite consistency checks

Run `OPENBLAS_NUM_THREADS=1 .venv/bin/python -B coordination/roadmaps/delayed-window-signed-sector-check.py`.
The [checker](delayed-window-signed-sector-check.py) verifies (1)
on the actual terminal states at prime orders \(101,9413,37253\),
with maximum absolute residual \(5.05\cdot10^{-14}\). It pairs
each split source with the positive-floor receiver at threshold
\(0.005\). It also constructs the full Walsh comparison at
\(m=4,8\), verifying the reflection identity, the entry bound
and the invariant five-cell operator, and then runs that reduced
operator through \(m=262144\). At the latter size the small block
has row value approximately \(-0.41342\), and the normalized
square tail at threshold \(0.1\) is approximately \(0.06946\).
These are floating-point checks. The asymptotic lower in the
comparison comes from the algebraic argument above.
