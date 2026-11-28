# Transport and offset stability for the actual signed-defect contact

The R221 minimum defect has an exact cross-offset identity that controls changes of its high-defect coordinates. In the positive bounded-defect regime, its contact spectrum and its negative defect are proportional on the bulk. Their normalized signed transport is close to one before a disjoint split, and the split can discard arbitrary relations of degree \(o(\sqrt n)\). The deductions await independent review.

## An identity between two actual minimizing rows

Use the [R221 fixed-mean test](../../research/codex-static-signed-defect-221.md#recheck-of-the-direct-criterion) for a fixed sign \(\sigma\). Let \(j=\mathbf1/\sqrt n\), \(T=\lceil n^{1/3}\rceil\), and \(a_d=r_\sigma-d/\sqrt T\) at the actual uncapped endpoint. Let \(v_d\in U_{-\sigma}\) minimize the defect at \(v_d(0)=1\) and \(\langle j,v_d\rangle=a_d\), and write

\[
 v_d=e_0+q_d-b_d,\qquad
 q_d=(v_{d,\rm bulk})_+,\quad b_d=(v_{d,\rm bulk})_-,
 \qquad F(d)=\sqrt n\|b_d\|^2 .
\]

Extend both bulk rows by zero at the mark. For the actual normalized contact \(u_d\in\mathcal C_\sigma\), put \(x_d=u_d(0)\), \(f_d=u_d-x_d e_0\), and \(E_d=\|f_d\|^2\). The [contact condition](signed-defect-contact-profile.md#the-exact-contact-spectrum) gives \(b_d=m_df_d\), \(m_d>0\), \(m_dE_d=x_d-a_d\), and \(\langle q_d,u_d\rangle=0\).

For \(d<e\), pair \(v_d\) with \(u_e\) and \(v_e\) with \(u_d\) using the opposite affine sectors. For example \(\langle b_d,u_e\rangle=x_e-a_d+\langle q_d,u_e\rangle\). Multiply the two equations by \(m_e,m_d\), respectively, and add. This gives

\[
 \boxed{\quad
 \|b_e-b_d\|^2+m_e\langle q_d,u_e\rangle+m_d\langle q_e,u_d\rangle
   =(m_e-m_d)\frac{e-d}{\sqrt T}.
 \quad}                                                          \tag{1}
\]

In particular \(m_e\ge m_d\). Both cross terms keep the actual positive part of the opposite affine row. Pairing only \(v_e\) with \(u_d\) gives
\(\langle b_d,b_e-b_d\rangle\ge m_d(a_d-a_e)\). Hence \(2\sqrt n\,m_d/\sqrt T\) is a subgradient of \(F\) at \(d\).

Assume \(F(D)\le M\) on a prime subsequence for a fixed \(D>0\). Uniformly for \(0<d\le D-\epsilon\), the subgradient bound gives \(m_d=O_{M,\epsilon}(T^{-1})\). By (1),

\[
 \sqrt n\|b_e-b_d\|^2=O_{M,\epsilon}(|e-d|)
       \qquad(0<d,e\le D-\epsilon).
 \tag{2}
\]

For example, the number of sites with \(b_e\ge2\lambda n^{-2/3}\) and \(b_d\le\lambda n^{-2/3}\) is \(O_{M,\epsilon}(|e-d|\lambda^{-2}n^{5/6})\). This is the defect height used in the R221 disjoint test. The same conclusion holds with \(d,e\) exchanged.

There is a direct support constraint on each contact. Let \(\Pi_d\) project onto the real even vectors supported on \(\operatorname{supp}u_d\) and in \(U_\sigma\). Since \(q_d\) vanishes on that support, the equality \(\langle v_d,h\rangle=a_d\langle j,h\rangle\) for every \(h\) in the projected space gives

\[
 (1+m_dx_d)\Pi_d e_0=a_d\Pi_d j+m_d u_d .                       \tag{3}
\]

Thus under \(F(D)\le M\) the marked evaluation differs from \(a_d/(1+m_dx_d)\) times mass evaluation, on this actual support subspace, by a functional of norm \(O_{M,\epsilon}(n^{-1/4})\). This follows from \(m_d\|u_d\|\le \|b_d\|+m_d x_d\).

## Near-unit transport with the proportional weights

Suppose moreover that \(F(d)\ge c_0>0\) at the selected offsets \(d\le D-\epsilon\). The exact contact equation gives

\[
 F(d)=\sqrt n\,m_d(x_d-a_d),\qquad x_d-a_d\le d/\sqrt T.
\]

Therefore \(m_d\asymp T^{-1}\), \(E_d\asymp\sqrt T\), and \(m_dE_d\asymp T^{-1/2}\), with constants depending on the fixed bounds. The branch with \(F(d)\to0\) at all interior offsets remains separate.

For this paragraph omit the index \(d\). The exact sector relation \(\sigma K u=u-j\) gives

\[
 \sigma K f-f=x e_0-j-x\sigma K e_0,\qquad
 \langle \sigma K f,f\rangle=E+O(1).
 \tag{4}
\]

The scalar error uses \(\langle j,u\rangle=1\), \(x=O(1)\), and self-adjointness. On the actual unmarked zero set of \(u\), the exterior transport in (4) is exactly \(-j-x\sigma K e_0\), of height \(O(n^{-1/2})\). The proportional test before taking away overlapping sites thus has signed value \(mE+O(m)\).

It can retain this scale with both weights in one height band of the same contact. For any \(0\le g\le u\), the [prime fourth-moment estimate](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) and \(\|u\|_{4/3}\le\|u\|_1^{1/2}\|u\|^{1/2}\) imply

\[
 \|g\|^2\le\langle g,u\rangle
 \ll E^{1/4}\bigl(\|g\|+p^{-1/8}\|g\|_1\bigr)+n^{-1/2}\|g\|_1.
 \tag{5}
\]

Taking \(g=f\mathbf1_{f>B T^{-1/4}}\) and \(B\) sufficiently large absorbs the first-norm terms into the left. This gives \(\|g\|^2=O(E^{1/2})=o(E)\). The part \(0<f<\lambda/T\) costs at most \(\lambda\sqrt n/T=O(\lambda E)\) in squared norm. Thus for \(w=f\mathbf1_{\{\lambda/T\le f\le B T^{-1/4}\}}\),

\[
 \|w-f\|=O(\sqrt\lambda\,\sqrt E)+o(\sqrt E),\qquad
 \langle \sigma K w,mw\rangle
   =mE+O(\sqrt\lambda\,mE)+o(mE).                                \tag{6}
\]

Here \(mw\) is exactly the negative part of the pinned opposite row restricted to the same band. Both supports have size \(O_\lambda(n^{5/6})\). More generally (5) gives \(\|f\mathbf1_A\|^2\ll E^{1/2}(1+p^{-1/4}|A|)\) for any set \(A\). Thus \(o(n^{1/3})\) coordinates carry \(o(E)\) of this contact's squared norm and the same relative share of the defect's squared norm.

An arbitrary set of ordered pairs of maximum row and column degree \(H=o(\sqrt n)\) costs at most \(O(mH E/\sqrt n)=o(mE)\) in (6), by the entry bound and Cauchy–Schwarz. One may enlarge it by its transpose and all pairs of coordinates within the same inversion orbit. Denote the resulting symmetric retained matrix by \(L\), using the entries of \(\sigma K\). Color the inversion orbits independently by two equally likely signs \(\varepsilon\), and restrict \(w\) to the two colors to obtain \(w_+,w_-\). The exact split is

\[
 \langle Lw_+,mw_-\rangle
 =\frac m4\left(\langle Lw,w\rangle-\langle L(\varepsilon w),\varepsilon w\rangle\right).
 \tag{7}
\]

The last quadratic form has mean zero. Its variance is \(O(E^2/n)\), since each orbit-pair coefficient is bounded by \(O(n^{-1/2})\) times the product of the two orbit second norms. Also \(\|w_\pm\|^2=\|w\|^2/2+o(E)\) with probability tending to one, since the variance of their squared norms is \(O(\|w\|_\infty^2 E)=o(E^2)\). Thus the two disjoint even restrictions retain the signed lower bound \((1/4-O(\sqrt\lambda)-o(1))mE\) with probability tending to one, after the indicated degree deletions. This test uses two parts of one genuine contact and keeps the exact opposite affine weight on its second part.

Equations (1)–(7) give constraints on the critical contact under positive bounded defect. A prime-uniform contradiction to these constraints, the alternative of vanishing interior defects, and the original first credited tail remain open.

## Finite replay

The [checker](../../research/paley-signed-defect-contact-transport-check.py) uses the existing pinned solver and certified endpoint enclosures at \(p=997,22769\). It takes the endpoint midpoints for two numerical offsets \(d=1/4,1/2\) on both signs. The maximum cross-offset identity residual in (1) was below \(1.4\times10^{-10}\). The maximum relative contact proportionality residual was below \(3.8\times10^{-7}\). The sector transport and the symmetric signed split identities had absolute residuals below \(1.7\times10^{-15}\) and \(5.6\times10^{-17}\), respectively. These are floating-point checks on approximate minimizing rows.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-contact-transport-check.py
~~~
