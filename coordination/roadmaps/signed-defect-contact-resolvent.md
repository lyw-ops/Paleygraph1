# Rooted inverse and homogeneous mass in the signed-defect contact

The energy of an actual R221 contact splits exactly into a rooted inverse on the complement of its bulk support and a mass projection onto the exact sector inside its bulk support. The positive part of the pinned opposite row satisfies a simultaneous linear equation on that same complement. The deductions await independent review.

## Decomposition on the actual contact support

Use the [R221 fixed-mean minimum](signed-defect-contact-transport.md#an-identity-between-two-actual-minimizing-rows) for \(p\equiv1\bmod4\), \(n=(p-1)/2\), and \(T=\lceil n^{1/3}\rceil\). At offset \(d>0\) put \(a=r_\sigma-d/\sqrt T>0\), \(j=\mathbf1/\sqrt n\), and write the pinned opposite minimizer and its normalized contact as

\[
 v=e_0+q-b,\qquad u=x e_0+f,\qquad
 b=mf,\quad x-a=mE,\quad E=\|f\|^2,\quad F(d)=\sqrt n\,m^2E .
\]

The bulk parts \(q,b,f\) vanish at the mark. Here \(f,q\ge0\) and \(f q=0\) pointwise. Let \(S=\operatorname{supp} f\) and \(C=S^c\), which contains the mark. Put \(P=P_{-\sigma}\) and use its blocks

\[
 P=\begin{pmatrix}A&L^{\mathsf T}\\ L&H\end{pmatrix}
 \quad\text{on }S\oplus C,\qquad G=I_C-H,\qquad e=e_0|_C .
\]

Let \(\Pi\) project onto \(\ker A\) and use \(+\) as a superscript for the Moore–Penrose inverse. Reflection preserves all the blocks and the vectors below. They may be calculated in the full real space, where complementary affine pairing still holds.

The equation \(Pu=0\) gives \(Af=-xL^{\mathsf T}e\) and \(Lf=-xHe\), with \(f\) restricted to \(S\). If \(y\in\ker G\), its extension by zero to \(S\) lies in \(\operatorname{ran}P\), by the positive semidefinite projection \(I-P\). Pairing with \(u\) shows \(e\perp\ker G\). The same reasoning with \(j\) gives \(j_C\perp\ker G\).

Since \(P^2=P\), \(AL^{\mathsf T}=L^{\mathsf T}G\) and \(LL^{\mathsf T}=G-G^2\). The range component of \(f\) is therefore \(-xL^{\mathsf T}G^+e\). Indeed this solves the \(A\) equation and lies in its range, because \(L\ker A=0\). To get the kernel component, extend \(h\in\ker A\) by zero to \(C\), so \(h\in U_\sigma\) and \(q,e_0\) have zero pairing with \(h\). The exact affine pairing gives

\[
 -m\langle f,h\rangle=\langle v,h\rangle=a\langle j_S,h\rangle .
\]

Consequently

\[
 \boxed{\quad f=-xL^{\mathsf T}G^+e-\frac{a}{m}\Pi j_S .\quad}     \tag{1}
\]

In particular the kernel on the actual bulk support contains no nonzero nonnegative row. Such a row would have positive mass and nonnegative pairing with \(f\), contradicting the displayed affine equality.

Let \(\mu_e\) be the spectral measure of \(G\) at \(e\), a probability measure on \([0,1]\) with \(\mu_e(\{0\})=0\), and put

\[
 {\cal R}=\int_{(0,1]}\frac{1-\lambda}{\lambda}\,d\mu_e(\lambda),
 \qquad {\cal H}=\|\Pi j_S\|^2 .
\]

The two terms of (1) are orthogonal. The square of the first term is \(x^2{\cal R}\), by \(LL^{\mathsf T}=G-G^2\). This gives two nonnegative contributions to both energy and defect:

\[
 \boxed{\quad
 E=x^2{\cal R}+\frac{a^2}{m^2}{\cal H},\qquad
 F(d)=\sqrt n\,m^2 x^2{\cal R}+\sqrt n\,a^2{\cal H}.
 \quad}                                                          \tag{2}
\]

## The simultaneous equation for the opposite positive part

Set \(Q_C=(1+mx)e+q_C\). Its zero extension is \(v+mu\), so it is nonnegative and supported on \(C\). Projecting this identity by \(I-P=J+P_\sigma\) gives both block equations

\[
 G Q_C=a j_C+mx e,\qquad -L^{\mathsf T}Q_C=a j_S+mf .            \tag{3}
\]

Thus the same actual complement must admit a positive solution with marked value \(1+mx\). Put \(B_0=\langle j_C,G^+e\rangle\). Since \(Pj=0\), \(Lj_S=-Hj_C\), and (1) gives

\[
 x B_0=1+\frac a m{\cal H}.
\]

Taking the marked value from (3), using \(e\perp\ker G\) and \(\langle e,G^+e\rangle=1+{\cal R}\), gives

\[
 aB_0+mx{\cal R}=1,\qquad 1/x\le B_0\le 1/a.                    \tag{4}
\]

There is also the exact mass response \(\langle j_C,G^+j_C\rangle=1-{\cal H}\). In fact, \( (I-P)I_C^*G^+j_C\) is the orthogonal projection of \(j\) onto the range of \((I-P)I_C^*\), where \(I_C^*\) extends by zero to \(S\). Its orthogonal complement inside \(U_\sigma\) is exactly \(\ker A\) extended by zero to \(C\). The squared norm of that projection is \(\langle j_C,G^+j_C\rangle\). Equations (2)–(4) thus express the two energy contributions using the same actual support and its opposite row.

## Scale of the two spectral terms

The [bounded positive defect regime](signed-defect-contact-transport.md#near-unit-transport-with-the-proportional-weights) gives \(m\asymp 1/T\) and \(E\asymp\sqrt T\) when \(F(d)\) stays bounded and bounded away from zero at a fixed distance from a later bounded offset. In this regime (2) forces

\[
 {\cal R}/\sqrt T+\sqrt n\,{\cal H}\asymp 1.                      \tag{5}
\]

In particular either the rooted inverse is critical or the projection of constant mass onto the exact sector on the unmarked support has squared norm of order \(n^{-1/2}\). Proving both \({\cal R}=o(\sqrt T)\) and \({\cal H}=o(n^{-1/2})\) for the actual contacts would exclude this branch. If \({\cal R}\ge c\sqrt T\), the part of the integral over \(\lambda>B/\sqrt T\) is at most \(\sqrt T/B\). A sufficiently large fixed \(B\) therefore locates a fixed fraction of the required inverse energy at \(0<\lambda\le B/\sqrt T\).

The prime kernel gives an explicit moment at the same support. The diagonal \(P_{00}=1/2+O(n^{-1/2})\) and the flat entries off the mark give

\[
 \int(1-\lambda)\,d\mu_e=P_{00},\qquad
 \int\lambda(1-\lambda)\,d\mu_e=\|L^{\mathsf T}e\|^2\ll |S|/n.
 \tag{6}
\]

By Cauchy–Schwarz, \({\cal R}\gg n/|S|\). Also, if \(|S|=o(n)\), a fixed fraction of the root measure must lie at \(0<\lambda\le B|S|/n\) for a sufficiently large absolute \(B\). For the latter claim, the first weighted integral over larger \(\lambda\) is at most \(O(1/B)\) by the second identity in (6). Thus an upper bound based only on flat entries has the rooted inverse inequality in the opposite direction at sparse supports. A further estimate must use the actual support or the simultaneous positivity in (3).

For interior offsets where \(F(d)\to0\), (2) implies \(\sqrt n\,{\cal H}\to0\) and \(\sqrt n\,m^2{\cal R}\to0\). The factor \(m^2\) can be smaller than \(T^{-2}\) in this branch. The resulting vanishing-defect case and the first credited tail remain open.

## Finite replay

The [checker](../../research/paley-signed-defect-contact-resolvent-check.py) uses the existing pinned solver with certified endpoint midpoints at \(p=997\). It selects the numerical active support with \(b_i>10^{-10}\) and uses an eigenvalue cutoff \(10^{-9}\) for the two compressions. Across both signs and offsets \(1/4,1/2\), the maximum residual in the reconstruction (1) was below \(1.3\times10^{-6}\). The block equation (3) and the scalar equations (4) had residuals below \(1.8\times10^{-9}\). All four numerical contacts had both contributions in (2), with most energy in the rooted term. These readings use approximate minimizing rows and numerical active supports.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-contact-resolvent-check.py
~~~
