# Additive-frequency products in the Paley receiver covariance

This draft continues the [temporal-mode reduction](delayed-window-temporal-modes.md) for the first credited tail. It uses complete character sums in the prime field to group the retained covariance by a product of two additive-frequency indices. Entire groups can be deleted at a cost controlled by the trace of the actual masked covariance. The signed sum over the remaining groups and the excess negative occupation are open. The mathematical deductions await independent review.

## A positive covariance matrix on prime-field positions

Keep \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and the original positive floor. Use the receiver \(m\) from (6) of the [masked covariance draft](delayed-window-masked-covariance.md#a-receiver-weight-that-keeps-the-credit-explicit). Write \(\Phi_j,\lambda_j\) for the true time-cosine coefficients and filter weights in (7) of the temporal-mode draft. All formulas below also apply with a real nonnegative mask \(0\le m_i\le1\) other than that receiver.

Let \(Q\) be the nonzero squares, let \(i(x)\) denote the \(i\)-th multiplicative character of \(Q\), and put \(F_j(x)=n^{-1/2}\sum_i\Phi_j(i)i(x)\) on \(Q\). Extend \(F_j\) by zero to \(\mathbb F_p\). Write \(e_p(x)=e^{2\pi i x/p}\) and \(s(x)=\chi(1-x)\) on the whole field. Define, on \(Q^2\),

\[
D(x,y)=
\left(\sum_j\lambda_j^2 F_j(x)\overline{F_j(y)}\right)
\left(\frac1n\sum_i m_i\,\overline{i(x)}\,i(y)\right)
\]

and set \(D(x,y)=0\) on the other entries. The matrix is positive semidefinite. Its terms indexed by \(j,i\) are nonnegative multiples of the rank-one matrices of \(F_j(x)\overline{i(x)}\). With \(\mathbf1\) on the full field, the exact retained covariance is

\[
\Gamma_S(m)=s^*Ds-N,\qquad
N=\mathbf1^*D\mathbf1=\sum_j\lambda_j^2\|\Phi_j\|_m^2\ge0 .
\tag{1}
\]

The trace is \((\sum_i m_i)/n\) times \(\sum_j\lambda_j^2\|\Phi_j\|^2\). Write \(\mathcal M=1+\max_{t\le b}\|z_t\|^2\). The latter sum is \(O(\mathcal M)\) by Parseval in time and \(\|\phi_t\|^2=\|z_t\|^2+4W_0\). On the actual receiver, \(\sum_i m_i/n=O_\eta(\mathcal M/T^2)\) by its terminal threshold. Consequently

\[
\operatorname{tr}D=O_\eta(\mathcal M^2/T^2).
\tag{2}
\]

Erase row and column \(1\) in \(D\) to form \(D^\circ\). This preserves positive semidefiniteness and \(s^*Ds=s^*D^\circ s\), since \(s(1)=0\). The debit \(N\) remains the full quantity in (1).

## Exact grouping by the product

Let \(E\) be \(D^\circ\) conjugated by the unitary additive Fourier transform with kernel \(p^{-1/2}e_p(-\xi x)\). Put \(q=\operatorname{tr}E\). For \(h,k\in\mathbb F_p\) define

\[
\mathcal A(h,k)=\sum_{\xi\in\mathbb F_p} E_{\xi,\xi+h}e_p(-k\xi).
\]

The Gauss sum identity gives \(\widehat{s}(\xi)=\gamma_\chi\chi(\xi)e_p(-\xi)\) where \(|\gamma_\chi|=1\), including \(\widehat{s}(0)=0\). Therefore

\[
s^*D^\circ s
=\sum_h e_p(-h)\sum_\xi \chi(\xi(\xi+h))E_{\xi,\xi+h}.
\tag{3}
\]

At \(h=0\) the inner sum is \(q-E_{00}\). For \(h\ne0\) the complete quadratic character sum is \(-1\), so the \(k=0\) coefficient contributes \(-\mathcal A(h,0)/p\). Summing it with the phase \(e_p(-h)\) gives \(q/p\), since
\(\sum_h e_p(-h)\mathcal A(h,0)=p D^\circ(1,1)=0\).

For \(hk\ne0\), the exact finite-field identity is

\[
\sum_{\xi}\chi(\xi(\xi+h))e_p(k\xi)
=e_p(-kh/2)\mathcal K(kh),\qquad
\mathcal K(u)=\sum_{v\in\mathbb F_p^\times} e_p\big(u(v+v^{-1})/4\big).
\tag{4}
\]

Translate \(\xi\) by \(h/2\) and count \(y^2=x^2-(h/2)^2\). The constant \(1\) in the count \(1+\chi(x^2-(h/2)^2)\) contributes zero at \(k\ne0\). The solutions are parametrized by \(x=(h/4)(v+v^{-1})\) with \(v\ne0\). This proves (4) and at \(k=0\) gives the complete sum \(-1\). The Kloosterman trace bound gives \(|\mathcal K(u)|\le2\sqrt p\) for \(u\ne0\), by rescaling \(v\) or by the rank-one additive character sheaf with simple poles at \(0,\infty\). [Deligne, Weil II](https://numdam.org/articles/10.1007/BF02684780/)

Set

\[
\mathcal Z(u)=\sum_{h\ne0}e_p(-h)\mathcal A(h,u/h).
\]

Additive inversion in \(\xi\) in (3) and (4) now give

\[
\boxed{\quad
\Gamma_S(m)=(1+p^{-1})q-E_{00}-N+
\Re\sum_{u\ne0}\frac{e_p(-u/2)}p\,\mathcal K(u)\mathcal Z(u).
\quad}
\tag{5}
\]

In particular the constant part of each additive-frequency diagonal is completely accounted for. The two nonnegative debits are explicit, and \(E_{00}\le q\). No assumption on how the receiver frequencies are arranged is used.

## A uniform bound for an entire product group

The definition of \(E\) also gives

\[
\mathcal A(h,k)=\sum_x D^\circ(x,x+k)e_p\big(h(x+k)\big).
\]

For \(u\ne0\), group by \(k=y-x\ne0\). This yields the exact formula

\[
\mathcal Z(u)=\sum_{x\ne y}D^\circ(x,y)e_p\!\left(u\frac{y-1}{y-x}\right).
\tag{6}
\]

Translate both arguments by \(1\). On nonzero translated coordinates, the matrix paired in trace with \(D^\circ\) has entry in row \(y-1\), column \(x-1\) equal to \(e_p(u/(1-c))\) for \(c=(x-1)/(y-1)\ne1\), and diagonal zero. This matrix is multiplicative convolution on \(\mathbb F_p^\times\). Its eigenvalues over all multiplicative characters \(\psi\) are

\[
\sum_{c\ne0,1}\psi(c)e_p(u/(1-c))
=\sum_{t\ne0,1}\psi(t-1)\overline{\psi(t)}e_p(ut).
\tag{7}
\]

The substitution is \(t=(1-c)^{-1}\). The mixed complete sum has magnitude at most \(2\sqrt p\), uniformly in \(\psi\) and \(u\ne0\). For a cohomological verification, the rank-one Kummer factor on \(\mathbb A^1\setminus\{0,1\}\) is tame, and the additive factor has Swan conductor one at infinity. Grothendieck–Ogg–Shafarevich gives compactly supported middle dimension two. The extreme groups vanish, using nonproperness and the nontrivial geometric monodromy at infinity. The weight bound gives the asserted estimate. For the trivial \(\psi\) the sum is also the negative of two omitted terms of a complete additive sum. [Grothendieck–Ogg–Shafarevich formula and weight bound](https://javier.fresan.perso.math.cnrs.fr/convolution-equidistribution.pdf) · [Deligne, Weil II](https://numdam.org/articles/10.1007/BF02684780/)

Since the convolution matrix is normal, its operator norm is at most \(2\sqrt p\). Pairing it in trace with the positive semidefinite \(D^\circ\) in (6) proves

\[
|\mathcal Z(u)|\le2\sqrt p\, q,\qquad
\left|\frac{e_p(-u/2)}p\,\mathcal K(u)\mathcal Z(u)\right|\le4q.
\tag{8}
\]

This accounts for all \(p-1\) pairs \((h,k)\) with \(hk=u\) together. At critical energy \(\mathcal M=O(\sqrt T)\), (2) gives \(q=O_\eta(T^{-1})\), so any \(o(\sqrt T)\) selected nonzero products may be deleted at cost \(o(T^{-1/2})\), even if selected after seeing the entire orbit. Each single pair has bound \(2q/\sqrt p\), since \(|\mathcal A(h,k)|\le q\) by positive semidefiniteness and Cauchy–Schwarz. Thus an arbitrary collection of \(o(\sqrt{pT})\) individual pairs can also be deleted at that scale.

On any sequence with \(\mathcal M=o(T^{3/4})\) the explicit trace and \(E_{00}\) in (5) are \(o(T^{-1/2})\). A positive covariance \(\Gamma_S(m)\gg T^{-1/2}\) then needs \(\gg_\eta T^{3/2}/\mathcal M^2\) products with positive real contribution, by (2) and (8). In particular critical-energy failure needs \(\Omega_\eta(\sqrt T)\) product values. Taking the time cutoff \(\ell=\lceil C\sqrt T\rceil\) with a sufficiently large fixed \(C\) transfers a positive covariance obstruction from the original window to this finite-mode test.

The remaining signed estimate is the sum over the actual retained nonzero products in (5) after the debit \(N\). The positive kernel budget and the other term in the credited-tail reduction are still required. The deletion argument does not control a contribution spread over many products.

## Finite replay

```sh
.venv/bin/python -B research/paley-delayed-covariance-products-check.py 5 29 97 401 997
```

The replay uses the original positive floor and rectangular endpoints with \(\eta=0.005\). The time kernel uses \(\ell=\min(\lfloor d/4\rfloor,\operatorname{round}(\sqrt T))\) on these inputs. It compares (5) to the direct time-mode covariance and (6) to the additive-frequency grouping. It also checks (4) for every \(h\ne0\) and every \(k\), and the magnitudes from (7) for all nonzero products and all multiplicative characters. A fixed nonnegative control mask exercises the formulas even when the receiver is empty.

| \(p\) | Receiver sites | \(\sqrt T\,\Gamma_S(m)\) on the actual receiver |
| ---: | ---: | ---: |
| 5 | 0 | \(0\) |
| 29 | 2 | \(-0.0022610\) |
| 97 | 2 | \(-0.0000670\) |
| 401 | 10 | \(-0.0047652\) |
| 997 | 32 | \(-0.0104883\) |

Across these fields, the maximum absolute discrepancy in (4) was below \(10^{-13}\), and those in the covariance and product reconstructions were below \(1.2\times10^{-17}\). These are floating-point checks on the stated finite inputs. They place no uniform bound on the positive part of the covariance.
