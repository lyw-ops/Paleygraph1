# Exterior negative mass after splitting inversion orbits

A joint mask can be split into two even submasks while each retains a fixed fraction of its overlap. If its inversion orbits have enough squared mass on the opposite endpoint, one of these submasks has exterior positive and negative sample masses of order the square root of the full mask energy. This leaves a specific alternative involving endpoint Fourier values close to \(-1\) at squared receiver frequencies. The deductions await independent review.

## The diagonal contribution of each inversion orbit

Fix a sign and a subsequence with \(F(D)\le M\) and \(0<d<D\) fixed. Use a nonnegative opposite row \(v\) of mark one and normalized mass \(a=r_\sigma+O(T^{-1/2})\). This can be the exact opposite endpoint. Put \(q=v-e_0\ge0\) and \(\Psi=\widehat v/a\). Opposite pairing gives \(0\le\langle q,u_d\rangle=a-x_d=O(T^{-1/2})\).

Take an actual [joint mask](signed-defect-joint-overlap-mask.md) \(B\), with \(s/d=\rho\to0\), later cutoff \(\Lambda\to\infty\), and \(J(B)\ge cE_d\) for a fixed \(c>0\). Write \(E_B=\sum_B|\Phi_d|^2\). For each inverse orbit \(o\subset B\), put \(w_o=P_ou_d\), \(E_o=\|w_o\|^2\), and \(D_o=\sqrt n\langle q,w_o^2\rangle\). Set \(D_B=\sum_oD_o\). By expanding the one- or two-frequency polynomial,

\[
 \frac{D_o}{E_o}
   =\begin{cases}
       a(1+\Psi(\xi^2))-2/\sqrt n,& o=\{\xi,\xi^{-1}\},\quad \xi^2\ne1,\\
       a-1/\sqrt n,&o=\{\xi\},\quad\xi^2=1 .
     \end{cases}                                             \tag{1}
\]

Here \(\Phi_d\) and \(\Psi\) are real and even. For two frequencies, the two identity-ratio contributions and the two ratios \(\xi^{\pm2}\) give (1). Nonnegativity gives \(D_o\ge0\).

The Paley signs give an explicit class of orbits with \(D_o\gg E_o\). When \(\xi^2\ne1\) and \(s(-\xi)=+1\), the identity \(s(\xi^2)=s(\xi)s(-\xi)\) places \(\xi^2\) in \(D_\sigma\), where \(\Psi\) is zero. The self-inverse orbit also has \(D_o\gg E_o\).

## Simultaneous retention of overlap and absolute sample

Suppose \(D_B\ge c_1E_B\) for a fixed \(c_1>0\). Independently give each inverse orbit a random sign \(\varepsilon_o\) of either sign with probability one half, and let \(B_+,B_-\) be the two classes. Put \(R=\sum_o\varepsilon_o w_o\). For each row index \(i\), the sign second moment is \(A_i=\sum_o w_o(i)^2\) and the fourth moment is at most \(3A_i^2\). Interpolation gives \(\mathbb E|R(i)|\ge\sqrt{A_i/3}\).

Fourier inversion on each orbit gives \(A_i\le2E_B/n\). Thus for \(X=\langle q,|R|\rangle\),

\[
 \begin{aligned}
 \mathbb E X
 &\ge\frac{1}{\sqrt3}\sum_i q_i\sqrt{A_i}
 \ge\frac{D_B}{\sqrt{6E_B}},\\
 \mathbb E X^2
 &\le\|q\|_1\sum_i q_iA_i
  =\frac{\|q\|_1}{\sqrt n}D_B
  \ll D_B .
 \end{aligned}                                                \tag{2}
\]

The last step uses \(a=O(1)\). These bounds give a fixed positive probability that \(X\gg\sqrt{E_B}\). For example, apply Cauchy–Schwarz to the part where \(X\ge(\mathbb EX)/2\) to bound its probability below by \((\mathbb EX)^2/(4\mathbb EX^2)\).

For the overlap, each inverse orbit contributes at most \(2m_s\sqrt n\ll\rho E_d\), using \(|\Phi_s|,|\Phi_d|\le1\). The nonnegative orbit contributions sum to \(J(B)\). Hence the variance of \(J(B_+)-J(B_-)\) is at most \(O(\rho J(B)^2)\), and both classes carry at least \(J(B)/4\) with probability tending to one. A splitting with both properties exists. Since \(R=P_{B_+}u_d-P_{B_-}u_d\), one class \(B'\) satisfies

\[
 J(B')\ge J(B)/4,qquad
 \langle q,|P_{B'}u_d|\rangle\gg\sqrt{E_B}.              \tag{3}
\]

Write \(w'=P_{B'}u_d\) and \(y'=u_d-w'\). The bound \(\langle q,u_d\rangle=O(T^{-1/2})\) gives \(\langle q,|y'|\rangle\ge\langle q,|w'|\rangle-O(T^{-1/2})\). Exact opposite pairing with the centered row \(w'\) gives \(\langle q,w'\rangle=-w'(0)\), and \(|w'(0)|\le m_dE_B/\Lambda=O(T^{-1/2})\). Thus

\[
 \langle q,y'_+\rangle,\ \langle q,y'_-\rangle\gg\sqrt{E_B},
 \qquad
 \sqrt n\langle q,(w')^2\rangle\gg E_B\ge E_{B'} .        \tag{4}
\]

The second bound also follows from (3) by Cauchy–Schwarz. The sign split in (4) uses \(E_B\gg\rho^{-1}\), which follows from \(J(B)\ge cE_d\) and \(m_s\sqrt n/E_d\ll\rho\).

For an exact endpoint the [external sum after removing the marked term](signed-defect-internal-external-ratios.md) is therefore negative of order at least \(E_{B'}\), by its formula with \(L_0(B')\). The same formula holds for the positive near-endpoint row in this note, with its mean in place of \(r_\sigma\), since the error only needs \(\langle q,u_d\rangle=O(T^{-1/2})\). A nonnegative addition to \(y'\) before normalization needs added mass in the \(j\)-coordinate of order at least \(\sqrt{TE_B}\) to retain an \(O(T^{-1/2})\) marked shortfall. To see this, the repaired row carries \(q\)-sample at least \(\langle q,y'_+\rangle\), and a normalized marked shortfall of that order gives a \(q\)-sample of order at most \(T^{-1/2}\), also when \(a=r_\sigma+O(T^{-1/2})\).

## The remaining negative endpoint coefficients

Fix \(\delta>0\). On the orbits with \(\Psi(\xi^2)\ge-1+\delta\), equation (1) gives \(D_o\gg_\delta E_o\). Include any self-inverse orbit with these. If this submask carries a fixed fraction of the original overlap on a prime subsequence, the preceding splitting applies to it. Thus a failure to obtain (3)–(4) on any overlap-carrying submask requires

\[
 \sum_{\substack{\xi\in B\;:\;\xi^2\ne1,\ \Psi(\xi^2)<-1+\delta}}
     Z_s(\xi)|\Phi_d(\xi)|^2
       =(1-o(1))J(B)
 \quad\text{for every fixed }\delta\in(0,1).              \tag{5}
\]

The square map has fibers of size at most two, so the number of modes in this last sum is at most \(2\|\Psi\|_2^2/(1-\delta)^2\). With \(\zeta=\max_B|\Phi_d|\), their overlap is \(O_\delta(\rho\zeta^2\|\Psi\|_2^2 E_d)\). In particular, a positive opposite near-endpoint row with \(\rho\zeta^2\|\Psi\|_2^2=o(1)\) suffices to force the exterior alternative on an overlap-carrying submask. This includes moderate later amplitudes \(\zeta=O(n^{-1/12})\) if that row has energy \(O(\sqrt T)\).

There is a refinement using the [prime near-unit count](signed-defect-coset-mark-obstruction.md#the-marked-value-and-the-near-unit-modes). If \(\|\Psi\|_2^2=o(\sqrt p)\) and \(\rho\zeta^2\|\Psi\|_2^2=O(1)\), that count bounds the relative overlap of the bad squares by \(O_k(\sqrt\delta)+o(1)\). Indeed the row \(v/a\) has normalized mark bounded below and exact opposite sign, and the bound is a constant times \(\rho\zeta^2(\sqrt\delta\|\Psi\|_2^2+\|\Psi\|_2^{2/(k+1)})\). Its second term tends to zero whether \(\|\Psi\|_2\) is bounded or grows. Taking a sufficiently small fixed \(\delta\) leaves a fixed fraction of the overlap for (3)–(4).

The bad squares also impose product growth. Let \(C\) be any set of the bad receiver frequencies with a fixed \(\delta<1/4\), and let \(A=\{\xi^2:\xi\in C\}\). Under the probability row \(v/(a\sqrt n)\), each character \(\chi_{\xi^2}\) with \(\xi\in C\) has squared distance at most \(2\delta\) from the constant \(-1\). Hence for any \(b,b'\in A\), the character \(\chi_{b/b'}\) has squared distance at most \(8\delta\) from one. In particular \(\operatorname{Re}\Psi(b/b')\ge1-4\delta>0\), so each nonidentity ratio in \(A/A\) belongs to \(D_{-\sigma}\). Apply the [reference product bound](signed-defect-multiple-frequency-references.md#product-growth-and-a-bound-for-repeated-translates) at \(t=d\) with these unweighted orthogonal references. Since \(|A|\ge|C|/2\) and \(AC\subset C^3\),

\[
 |C^3|\ge\tfrac12|C|E_C.
\]

Thus a bad-square set with \(J(C)\gg E_d\) must have \(|C^3|\gg |C|/\rho\). In particular, a bad-square mask with bounded product tripling contributes \(o(E_d)\) in the growing-cutoff regime.

The main prime estimate still needs to rule out the exterior sample in (4) or control the endpoint concentration in (5), together with the physical dip alternative. The uniform first credited tail remains open.

## Finite replay

The [checker](../../research/paley-signed-defect-orbit-thinning-check.py) uses both exact endpoints at \(p=997\), offsets \(1/16,1/2\), and the secondary joint thresholds \((1/50,1/5)\). The two receiver masks have 27 and 19 inverse orbits. It proposes a split using a fixed floating-point search and certifies the orbit diagonal, retained overlap, and two signs of the exterior sample with interval arithmetic. The full orbit diagonals divided by their energies are approximately \(0.95592\) and \(0.94814\). The chosen parts retain approximately \(0.48975\) and \(0.67592\) of the original overlaps. The exterior negative samples divided by the square roots of the full mask energies are approximately \(0.18916\) and \(0.20472\). The identity residuals are below \(1.1\cdot10^{-49}\).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-orbit-thinning-check.py
~~~
