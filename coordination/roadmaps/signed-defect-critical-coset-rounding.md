# Rounding a critical-size frequency coset to the exact Paley cone

At energy of order \(\sqrt p\), concentration on one frequency coset of order comparable to \(\sqrt p\) can be rounded to an exact feasible row on that coset. A positive mark forces the coset to contain the mark. If the positional annihilator is large enough, the rounded row is uniform. These deductions await independent review.

## Retaining the exactly favorable positional cosets

Use \(Q=(\mathbb F_p^\times)^2\), \(n=(p-1)/2\), \(s(y)=\chi(1-y)\), and the unitary Fourier transform from the frequency group \(\widehat Q\) to \(Q\). Let \(u\) be real and nonnegative with mass \(\sqrt n\) and \(\|u\|_\infty\le L\), for fixed \(L\). Put \(\Phi=\widehat u\) and \(e=\|\mathbf1_{D_{-\sigma}}\Phi\|\). The proof applies to \(p\equiv1\pmod 4\) prime.

Suppose \(H\le Q\) has order \(h\asymp\sqrt n\), \(C=i_0+H^\perp\), and \(\epsilon=\|u\mathbf1_{C^c}\|_1/\sqrt n\). The comparison constants for \(h\) are fixed. Work with \(2\epsilon+e<1\) and let \(\zeta=\epsilon+e^2\). Write \(u_C=u\mathbf1_C\) and \(\Phi_C=\widehat{u_C}\). On each positional coset \(\Omega=yH\), \(\Phi_C(ya)=i_0(a)\Phi_C(y)\) for \(a\in H\). In particular its modulus is constant there. We have

\[
 |\Phi_C(y)|\le\epsilon+e\quad(y\in D_{-\sigma}),\qquad
 \|\mathbf1_{D_{-\sigma}}\Phi_C\|^2\le 2e^2+2L\epsilon\sqrt n .
 \tag{1}
\]

For the pointwise bound, \(|\widehat{u-u_C}|\le\epsilon\). For the norm bound, \(\|u-u_C\|^2\le L\epsilon\sqrt n\). Since \(\Phi_C(1)=1-\epsilon>\epsilon+e\), the identity coset \(H\) contains no forbidden point. Call a coset favorable when it is contained in \(\{1\}\cup D_\sigma\). Let \(S\) be the union of the favorable cosets and \(b\) their number.

Every coset with at least \(h/4\) forbidden sites contributes at most four times its forbidden squared mass to \(\|\Phi_C\|^2\). Among the other cosets there are \(O(1)\) that have any forbidden sites. Indeed \(|\sum_{\Omega}s|\ge h/2-1\) on each of those cosets, and the [exact sign second moment](../../research/subgroup-modes.md#which-scalar-blocks-can-approach-norm-one) over the cosets in \(\mathbb F_p^\times\) is \(p-2h\). The moment follows by expanding \(\sum_{y\in\mathbb F_p}|\sum_{a\in H}\chi(1-ya)|^2\). The \(h\) diagonal correlations are \(p-1\), each of the \(h(h-1)\) others equals \(-1\), and the value at \(y=0\) is \(h^2\). Remove that value and divide by \(h\). On each mixed coset with fewer than \(h/4\) forbidden sites, the modulus of \(\Phi_C\) is at most \(\epsilon+e\) by (1). This gives

\[
 \|\Phi_C\mathbf1_{Q\setminus S}\|^2\ll_L \zeta\sqrt n .
 \tag{2}
\]

The same moment gives \(b=O(1)\). At primes there is also the exact bound \(b h^2\le n+h\). All nonzero differences between \(S\) and \(H\) have sign \(\sigma\), since \(H\subset Q\) and each member of \(S\) remains in \(S\) under division by \(H\). Dilate both sets by a nonsquare when \(\sigma=-1\) and apply the sumset bound to \(S+(-H)\). The intersection term is \(h\). If \(S\) includes any nonidentity coset \(\Omega\), the set \(H\cup\Omega\) itself has all nonzero differences of sign \(\sigma\). The cross differences use the sign on \(\Omega\), while the internal differences use the sign on \(H\). In particular,

\[
 2h(2h-1)>n\quad\Longrightarrow\quad S=H .
 \tag{3}
\]

[Hanson–Petridis, Theorem 1.2 and Corollary 1.5](https://arxiv.org/abs/1905.09134)

## Exact nonnegative rounding on the same frequency coset

Take \(v\) with Fourier transform \(\Phi_C\mathbf1_S\). Restricting to \(S\) preserves the \(H\)-equivariance, so \(v\) is supported on \(C\). It is real because \(u_C\) is real and \(S\) is inversion invariant. If \(u\) is even and \(\epsilon<1/2\), then \(C=-C\) by the mass assumption, and \(v\) is even as well. Its mass is \((1-\epsilon)\sqrt n\) since \(1\in S\).

For each \(\Omega\subset S\) choose a representative \(y_\Omega\). For \(i\in C\) the inverse Fourier transform is

\[
 v_i=\frac{h}{\sqrt n}\sum_{\Omega\subset S}
                   \Phi_C(y_\Omega)\overline{i(y_\Omega)} .
 \tag{4}
\]

The sum of the absolute values of these coefficients is at most \(b h/\sqrt n=O(1)\). Write \(A=H^\perp\) and \(\eta=\|v_-\|_\infty\). If \(\eta>0\), choose \(i\in C\) with \(v_i=-\eta\). At \(i+a\) it stays at most \(-\eta/2\) for all \(a\in A\) with \(|a(y_\Omega)-1|\le c\eta\) for every \(\Omega\subset S\), for a sufficiently small constant \(c\). There are \(\gg_b \eta^b |A|\) such \(a\). To see this, partition each of the \(b\) phase circles into \(O(1/\eta)\) intervals and take a largest box in the image of \(A\). Differences from one fixed representative of this box satisfy all the phase conditions.

Since \(u_C\ge0\), (2) gives \(\eta^{b+2}|A|\ll\zeta\sqrt n\). Here \(|A|=n/h\asymp\sqrt n\), so \(\eta\ll\zeta^{1/(b+2)}\). Add \(\eta\mathbf1_C\) to \(v\). This correction has Fourier support in \(H\subset S\). The resulting row is nonnegative, supported on \(C\), and in the exact sector \(U_\sigma\). Normalize it to mass \(\sqrt n\) and call it \(w\). By (2), Cauchy–Schwarz on \(C\), and the bound on the normalization change,

\[
 \frac{\|u-w\|_1}{\sqrt n}\ll \zeta^{1/(b+2)} .
\]

Since \(u-w\) has mean zero, \(u-w=\sigma K(u-w)+2P_{-\sigma}u\). The Jacobi entry bound therefore gives

\[
 \boxed{\quad
 \frac{\|u-w\|_1}{\sqrt n}+\|u-w\|_\infty\ll\zeta^{1/(b+2)}.
 \quad} \tag{5}
\]

If (3) holds, then \(v=(1-\epsilon)h\mathbf1_C/\sqrt n\) is already nonnegative and \(w=h\mathbf1_C/\sqrt n\). In that case (2) gives \(O(\sqrt\zeta)\) in (5) without the positivity correction.

In particular, if \(u_0\) stays bounded below and \(\zeta\to0\), then \(C\) must contain \(0\) for sufficiently large primes. For an actual R221 contact at any fixed interior offset the rounded row then has mark \(r_\sigma-o(1)\). Under (3) this requires \(r_\sigma=h/\sqrt n+o(1)\).

## Consequences for very large Fourier amplitudes

Suppose \(\delta_p\to0\) and \(\#\{y:|\Phi(y)|\ge1-\delta_p\}\ge c_0\sqrt n\) for some fixed \(c_0>0\). Since \(\|\Phi\|^2=\|u\|^2\le L\sqrt n\), the [near-unit packing argument](signed-defect-coset-mark-obstruction.md#the-marked-value-and-the-near-unit-modes) gives a subgroup \(H\) of order comparable to \(\sqrt n\). In detail, for each fixed \(j\), the \(j\)-fold products of the near-unit set have \(|\Phi|\ge1-j^2\delta_p\) and hence size at most \(4L\sqrt n\) for large \(p\). Choosing \(j\) large in terms of \(L,c_0\), the disjoint neighborhoods along a length-\(j\) geodesic would exceed that bound. Thus every element of the generated subgroup is a product of at most \(j\) such points. Averaging \(|\Phi|^2\) on \(H\) shows that one frequency coset of \(H^\perp\) contains mass \(1-O_{L,c_0}(\delta_p)\).

When \(e=o(1)\) and the mark is bounded below, (5) now forces concentration on the marked coset \(H^\perp\) and gives an exact comparison row. The subgroup is one of the [balanced divisors absent on a relative-density-one set of primes](../../research/coset-progression-gap.md#removing-the-exception-on-density-one-primes). The marked-coset conclusion also applies on the exceptional primes where such divisors occur. [Ford, Theorems 1 and 6](https://annals.math.princeton.edu/wp-content/uploads/annals-v168-n2-p01.pdf)

## Pairing with the actual opposite row

The argument applies also to \(u'=(e_0+q)/\beta\), where \(v=e_0+q-mf\) is the actual minimizing opposite row, \(u=xe_0+f\) is its contact, and \(\beta=\langle j,e_0+q\rangle=a+m(1-x/\sqrt n)\). Its nominal sign is \(-\sigma\) and its wrong-sign norm is at most \(\|mf\|/\beta=o(1)\) on bounded-defect subsequences. At fixed interior offsets \(x-a\le d/\sqrt T\) and \(\|f\|^2\gg1\) give \(m=o(1)\) and \(x/\beta\to1\).

The bound on the positive entries needed for (5) follows directly from complementary convolution. At a site with \(q_i>0\), both \(f_i\) and \(u_i\) vanish and

\[
 xq_i+(q*f)_i=a+m(f*f)_i\le a+m\|f\|^2=x .
\]

Thus \(q_i\le1\), and \(u'\) has uniformly bounded coordinates. Suppose both \(u\) and \(u'\) concentrate on critical-size frequency cosets. The rounded supports are \(A_\pm=H_\pm^\perp\). The positional subgroups intersect trivially because their signs are opposite, so their orders are coprime. Also \(A_++A_-=\widehat Q\). Let \(D=A_+\cap A_-\), of bounded order \(d_0=n/(h_+h_-)\). The exact rounded rows satisfy \(w_+*w_-=1\) by their complementary Fourier support. For \(i\in A_+\) and \(j\in A_-\) this gives

\[
 \sum_{a\in D} w_+(i+a)w_-(j+b-a)=1\qquad (b\in D).
\]

Summing over \(j\in A_-\) shows that every \(D\)-coset in \(A_+\) has total weight \(\sqrt n/h_-\), and symmetrically the total in \(A_-\) is \(\sqrt n/h_+\). After normalization by these sums, the two probability rows on \(D\) convolve to the uniform row for every pair of cosets. In particular, their normalized marks in the two zero cosets have product \(1/d_0+o(1)\) because (5) and \(x/\beta\to1\) give \(w_{+,0}w_{-,0}=1+o(1)\). This leaves a finite quotient problem even when neither rounded row is uniform.

If both have only the identity positional coset favorable, their marks are \(h_+/\sqrt n\) and \(h_-/\sqrt n\), so \(h_+h_-/n\to1\) and \(d_0=1\) eventually. The exact subgroup bound \(h_\pm(h_\pm-1)\le n\) then forces both orders to be \((1+o(1))\sqrt n\).

This contradicts the negative subgroup bound \(2h_--3\le\sqrt p\). A negative subgroup of order greater than two is odd, by \(s(y^2)=s(y)s(-y)\). On its antipodal union, the vector equal to \(+1\) on the subgroup and \(-1\) on its negative gives a signed additive Paley Rayleigh quotient at most \(-(2h_--3)\), since only the ordered antipodal pairs can have the opposite contribution. The additive Paley operator has norm \(\sqrt p\) by the quadratic Gauss sum. Thus both actual rows cannot concentrate in these uniform cases at the same offsets.

The remaining cases include high-energy contacts with dispersed frequency mass, marked-coset concentration with more general exact quotient rows, and the intermediate amplitudes in the mixed-convolution test. The first credited tail remains open.

## Finite replay

The [checker](../../research/paley-signed-defect-critical-coset-rounding-check.py) uses order-three subgroups at \(p=193\) for a marked and an unmarked frequency coset, and a negative order-two subgroup at \(p=13\) for the uniform case. The integer sign tests check the favorable block counts against (3) and the second-moment bound. The floating-point projection and positivity correction preserve frequency support, normalization and the exact sector up to the stated \(10^{-12}\) replay tolerance. The correction at \(p=193\) has height approximately \(0.01212\), and the unmarked example has a rounded mark of zero within tolerance. Separately the outward support reconstruction gives an upper bound below \(0.293\) for the positive entries \(q_i\) at \(p=997\) on both signs and both offsets \(1/2,3/4\).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-critical-coset-rounding-check.py
~~~
