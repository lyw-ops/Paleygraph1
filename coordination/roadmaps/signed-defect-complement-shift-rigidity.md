# Prime bounds on almost-preserving shifts of the positive complement

The actual positive complements in R221 have a restriction on their weighted translation symmetries. At the positive bounded-defect scale, only logarithmically many shifts can have absolute loss at most \(1-\eta\) for any fixed \(\eta>0\). A polynomial family of such shifts forces energy at the larger \(\sqrt n\) scale and pins the preceding defects to their smallest order. The deductions await independent review.

## Peak counts from growing Jacobi moments

Let \(p\equiv1\bmod4\) be prime and \(n=(p-1)/2\). Use the counting norms and the [Paley Fourier convention](../../research/fourier.md#joint-distribution-on-the-even-modes). For real rows \(z\) and integers \(k\ge2\) with \(8k<p-1\),

\[
 \|Kz\|_{2k}\le C n^{-1/2+1/(2k)}
          \left(\sqrt{k}\|z\|+\left(\frac{k}{\sqrt p}\right)^{1/(2k)}\|z\|_1\right)
                                                                         \tag{1}
\]

with an absolute \(C\). Here is the quantitative extension of the [fixed-degree comparison](delayed-window-mixed-difference-spikes.md#a-lower-moment-outside-the-exceptional-shifts). Normalize the Jacobi columns first by \(\lambda_i/\sqrt p\). For a product of total degree \(2k\), identify repeated centers and expand the real Gauss quotient for each center into its two phases. Distinct centers have disjoint pairs of lifted twists. Each expansion is an average of unit-circle monomials with absolute coefficients summing to one, so the nonconstant terms cost \(O(k/\sqrt p)\) in total per ordered tuple. In detail, the positive and negative exponent sums in a monomial are each at most \(2k\), and the number of distinct twists is at most \(4k\). Katz's quantitative bound for a nontrivial monomial is the larger exponent sum divided by \(\sqrt p\) plus twice the twist count divided by \(p-1\). The omitted trivial lifts also cost \(O(k/p)\), since the product of the normalized Jacobi entries has modulus at most one. The zero-exponent terms are precisely the moment of independent cosines, with one angle per distinct center. [Katz, Theorem 9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84)

Thus the error in the \(2k\)-th moment of the linear combination is \(O(kp^{-1/2}\|z\|_1^{2k})\). For the independent-angle term, each cosine is symmetric and bounded by one. Its exponential moment is bounded by \(\exp(t^2/2)\), by comparison to \(\cosh t\). The \(2k\)-th moment of the linear combination is therefore at most \((C\sqrt{k}\|z\|)^{2k}\). Taking roots and converting to the counting norm of \(Kz\) gives (1). The independent term's \(\sqrt{k}\) factor is absent from the arithmetic error term.

For a nonnegative normalized cone row \(u\in U_\sigma\) put \(M=\|u\|^2\) and \(z=\mathbf1_Au\) for any frequency set \(A\). Using \(u=j+\sigma Ku\), Hölder and \(\|u\|_1=\sqrt n\), we get

\[
 \|z\|^2\le C\sqrt k\, M^{1/(2k)}\|z\|
       +\left[C(kM/\sqrt p)^{1/(2k)}+\frac1{\sqrt n}\right]\|z\|_1 . \tag{2}
\]

Indeed \(\|u\|_{2k/(2k-1)}\le n^{(1-1/k)/2}M^{1/(2k)}\). Two useful forms of (2) are the following.

- If \(M=o(\sqrt p)\), then for any fixed \(k\) and \(\theta>0\) one has \(|\{i:u_i\ge\theta\}|\ll_{k,\theta} M^{1/k}\). On that set, \(\|z\|_1\le\|z\|^2/\theta\), so the last term in (2) can be absorbed for large \(p\).
- If \(M\le p^{1/2-\nu}\) for fixed \(\nu>0\), choose \(k=\lfloor c_{\nu,\theta}\log p\rfloor\) with a sufficiently small constant. The coefficient of \(\|z\|_1\) is at most \(\theta/2\), because \((k p^{-\nu})^{1/(2k)}\le \exp(-\nu/(4c_{\nu,\theta}))\) eventually. Hence \(|\{i:u_i\ge\theta\}|\ll_{\nu,\theta} kM^{1/k}\ll_{\nu,\theta}\log p\).

For a nonempty \(A\), Cauchy–Schwarz gives \(\|z\|_1\le\sqrt{|A|}\|z\|\). Dividing (2) then gives the unconditional average bound

\[
 \frac{1}{|A|}\sum_{h\in A}u_h
 \le C\sqrt k\,M^{1/(2k)}|A|^{-1/2}+C(kM/\sqrt p)^{1/(2k)}+n^{-1/2}. \tag{3}
\]

## A condition on the actual translated positive masks

Fix one sign and bounded positive offsets \(t,s\). Take the [actual opposite row](signed-defect-contact-transport.md#an-identity-between-two-actual-minimizing-rows) \(v_t=(1+\tau_t)e_0+q_t-m_tu_t\) and the actual contact \(u_s\). Let \(C_s=\operatorname{supp}q_s\), with any choice of minimizing opposite row at \(s\). Define the absolute escaped positive mass

\[
 L_{t,s}(h)=\sum_{\{i:\,i-h\notin C_s\}}q_t(i).
\]

There is no division by the total positive mass. Since \(u_s\) vanishes on \(C_s\) and is bounded above by its marked value \(x_s\), the pairing \(\langle q_t,u_s^{(h)}\rangle\) is at most \(x_s L_{t,s}(h)\). Exact complementary pairing with \(v_t\) gives

\[
 \langle q_t,u_s^{(h)}\rangle
      =a_t+m_t\langle u_t,u_s^{(h)}\rangle-(1+\tau_t)u_s(h)
      \ \ge\ a_t-(1+\tau_t)u_s(h).
                                                                         \tag{4}
\]

In particular \(L_{t,s}(h)\le1-\eta\) for fixed \(\eta>0\) forces \(u_s(h)\ge c\eta\), uniformly at all bounded offsets and sufficiently large primes, because \(a_t/x_s=1+O(T^{-1/2})\) and \(\tau_t=O(T^{-1/2})\). The conclusions apply across distinct supports and across switches. They also apply to the maximal positive complements used in the [unmarked mass criterion](signed-defect-unmarked-constant-returns.md#common-zeros-and-the-actual-positive-complement).

If \(M_s=\|u_s\|^2\le p^{1/2-\nu}\), the set of such shifts has size \(O_{\eta,\nu}(\log p)\). In the positive bounded-defect branch \(M_s\asymp\sqrt T\) at the relevant fixed interior offsets, so a fixed \(\nu>0\) is available. If \(M_s=o(\sqrt p)\), the set has size \(p^{o(1)}\), by choosing \(k\) arbitrarily large and fixed in the first consequence of (2).

More quantitatively, suppose \(A\) is any set of at least \(p^\gamma\) shifts with \(\gamma>0\) fixed. From (3) and (4), under \(M_s\le p^{1/2-\nu}\) for fixed \(\nu>0\), the average of \(L_{t,s}\) on \(A\) is at least \(1-O_{\gamma,\nu}(p^{-c_{\gamma,\nu}})\) for some \(c_{\gamma,\nu}>0\). Choose fixed \(k\) sufficiently large that the exponent \((1/2-\nu)/(2k)-\gamma/2\) is negative. Under \(M_s=o(\sqrt p)\) the same average is at least \(1-o(1)\), by a fixed \(k>1/(2\gamma)\). In the other direction,

\[
 \frac{1}{|A|}\sum_{h\in A}L_{t,s}(h)\le1-\eta,\quad |A|\ge p^\gamma
 \quad\Longrightarrow\quad
 M_s\gg_{\gamma,\eta}\sqrt p .                                      \tag{5}
\]

Indeed (4) gives a positive lower bound on the average of \(u_s\) on \(A\). With fixed \(k>1/(2\gamma)\), the first term in (3) is \(o(1)\) by the pointwise cap \(M_s=O(\sqrt n)\). Thus the second term in (3) forces the asserted scale.

By the monotonicity of the actual contact energy and \(m_dE_d\le d/\sqrt T\), (5) forces \(F(d)\ll_{\gamma,\eta}d^2/T\) for all \(0<d\le s\). The endpoint trial in the [contact ratio formula](signed-defect-contact-profile.md#the-exact-contact-spectrum), whose bulk squared energy is at most \(r_\sigma\sqrt n\), gives \(F(d)\ge d^2/(r_\sigma T)\). Therefore a polynomial family with small weighted escape pins the entire earlier prefix at \(F(d)\asymp d^2/T\). It cannot occur in the positive bounded-defect branch at \(s\).

For example, on a subgroup \(H\) of shifts, the average of \(L_{t,s}\) is \(\sum_D q_t(D)|D\setminus C_s|/|H|\), over cosets of \(H\). In particular the exact translation stabilizer of \(C_s\) has size \(O(\log p)\) in the positive bounded-defect branch, by taking \(t=s\). The estimates do not exclude large contact energy on masks with few approximately preserving shifts.

## Finite replay

The [checker](../../research/paley-signed-defect-complement-shifts-check.py) uses \(p=997\), both signs, and all ordered pairs of offsets from \(\{1/2,3/4\}\). It uses the existing outward support reconstruction and evaluates \(L_{t,s}(h)\) with interval arithmetic at every cyclic shift. For all eight pairs the nonzero-shift escape exceeds \(6.81\), and the slack \(x_sL_{t,s}(h)-a_t+(1+\tau_t)u_s(h)\) exceeds \(0.236\) at every shift. These are finite checks of the actual masks and the normalization in (4).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-complement-shifts-check.py
~~~

The all-prime lower bound for the constant projection mass of these complements and the first credited delayed tail remain open.
