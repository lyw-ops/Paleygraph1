# Finite Paley returns for the weighted sampling inverse

The inverse energy in the R221 weighted complement test has a finite Fejér approximation with an exact nonnegative remainder. The main term uses returns of an alternating reflection on the actual sample sites. Its marked correction is determined by a two-by-two table of Paley returns. The deductions await independent review.

## An inverse-energy approximation with a quadratic remainder

Use the [weighted sampling identities](signed-defect-weighted-complement-sampling.md#changing-the-sampling-weights-on-the-same-complement), writing \(B,z,y,M=BB^*\) for the chosen weights \(w\), \(m\) for the contact multiplier and \(H=\|h\|^2=E+O(1)\). In particular \(My=mz\) and \(H=\langle z,M^+z\rangle\). Take \(b\ge\sqrt n\|w\|_\infty\) and put \(N=M/b\), a positive contraction. At \(0\le\lambda\le1\) let

\[
 r_k(\lambda)=\left(\frac{\sin(k\arcsin\sqrt\lambda)}{k\sqrt\lambda}\right)^2,
 \qquad p_k(\lambda)=\frac{1-r_k(\lambda)}{\lambda},
\]

with the removable limits at zero. The first is a polynomial of degree at most \(k-1\). It is the squared modulus of a length-\(k\) geometric mean at angle \(2\arcsin\sqrt\lambda\). For \(k\ge2\), \(p_k\) is a nonnegative polynomial of degree at most \(k-2\), and \(0\le\lambda r_k(\lambda)\le1/k^2\). It follows that

\[
 H_k=\frac{1}{b}\langle z,p_k(N)z\rangle,\qquad
 0\le H-H_k
   =\frac{b}{m^2}\int\lambda r_k(\lambda)\,d\mu_y^N(\lambda)
   \le\frac{b\|y\|^2}{m^2 k^2}.                                      \tag{1}
\]

The \(k^{-2}\) error uses the relation between the two actual sample vectors. It controls the omitted inverse contribution without a lower bound on the positive eigenvalues.

## Alternating reflections and the two return vectors

Put \(X=n^{1/4}\operatorname{diag}(\sqrt w)/\sqrt b\). The map \(\mathcal Jv=(Xv,\sqrt{I-X^2}\,v)\) is an isometry into two copies of the frequency space. Define the projections \(\mathcal C=\mathcal J\mathcal J^*\) and \(\mathcal P=P_L\oplus0\), where \(L=V_\sigma\cap e_0^\perp\). Then \(\mathcal J^*\mathcal P\mathcal J=N\). Put

\[
 U=(2\mathcal C-I)(I-2\mathcal P).
\]

The symmetric part \((U+U^*)/2\) commutes with \(2\mathcal C-I\) and has compression \(I-2N\) to the image of \(\mathcal J\). The Chebyshev recurrence therefore gives \(\mathcal J^*(U^j+U^{-j})\mathcal J/2=T_j(I-2N)\). For the uniform weights \(w=\mathbf1_{\{q>0\}}/\sqrt n\), one can instead work directly on the original space with \(\mathcal C\) the support projection and \(\mathcal P=P_L\).

Write \(\tilde z=\mathcal Jz\) and \(\tilde y=\mathcal Jy\). Expanding the geometric mean in \(r_k\) and using \(1-\cos\theta=2\lambda\) at \(\theta=2\arcsin\sqrt\lambda\) gives

\[
 \begin{aligned}
 H_k&=\frac{4}{b k^2}\sum_{j=1}^{k-1}(k-j)
               \left\|\sum_{\ell=0}^{j-1}U^\ell\tilde z\right\|^2,\\
 H-H_k&=\frac{b}{4m^2 k^2}\|(U^k-I)\tilde y\|^2 .                  \tag{2}
 \end{aligned}
\]

For the second equality use \(\lambda r_k(\lambda)=(1-T_k(1-2\lambda))/(2k^2)\) in (1). For the first, each \((1-\cos(j\theta))/(1-\cos\theta)\) is the squared modulus of the length-\(j\) geometric sum. With \(c_j=\langle\tilde z,U^j\tilde z\rangle\), the first line is equivalently

\[
 H_k=\frac{2}{3bk^2}
 \left[(k^3-k)c_0+
      2\sum_{j=1}^{k-2}((k-j)^3-(k-j))c_j\right].                 \tag{3}
\]

All coefficients in this expression are explicit, and the returns retain their signs.

Let \(r=P_\sigma e_0/\sqrt{(P_\sigma)_{00}}\) and let \(J_0\) have columns \((j,0),(r,0)\). Thus the previously defined template \(t\) lifts to \(\tilde t=(t,0)=J_0\beta\) for a known two-vector \(\beta\). As \(\mathcal P\tilde t=0\), the actual data satisfy \(\tilde z=-\sqrt b\,\mathcal C\tilde t=-\sqrt b(I+U)\tilde t/2\). Consequently \(c_j/b=(2a_j+a_{j-1}+a_{j+1})/4\), with \(a_j=\langle\tilde t,U^j\tilde t\rangle\) and \(a_{-j}=a_j\).

The base step \(U_0=(2\mathcal C-I)((J-\sigma K)\oplus I)\), where \(J=jj^{\mathsf T}\), uses the original signed Paley reflection. Since \((J-\sigma K)r=-r\),

\[
 U=U_0\bigl(I-2(r,0)(r,0)^{\mathsf T}\bigr).
\]

Define \(A_k^0=J_0^*U_0^kJ_0\), \(A_k=J_0^*U^kJ_0\) and \(e_2=(0,1)^{\mathsf T}\). Telescoping this rank-one change gives the exact recurrence

\[
 A_j=A_j^0-2\sum_{i=0}^{j-1}A_{j-i}^0e_2e_2^{\mathsf T}A_i,
 \qquad A_0=I_2 .                                                   \tag{4}
\]

Equations (3) and (4) express the inverse estimate using just the Paley returns between the two template directions with the actual observation weights. In the two-copy version \(2\mathcal C-I\) acts by a two-by-two real reflection at each coordinate. In the uniform version it acts by the sign of the actual positive-complement mask.

## A positive-floor formula with a scalar denominator

For \(0<\rho<1\) write \(G_0(\rho)=\sum_{j\ge0}\rho^jA_j^0\) and \(G(\rho)=\sum_{j\ge0}\rho^j A_j\). Summing (4) gives

\[
 G=G_0-\frac{2(G_0-I)e_2e_2^{\mathsf T}G_0}{2(G_0)_{22}-1}.           \tag{5}
\]

The denominator is the Poisson integral of the spectral measure of \((r,0)\) under the orthogonal step \(U_0\). In particular it is real and at least \((1-\rho)/(1+\rho)\). This follows by taking the real part of \((1+\rho e^{i\theta})/(1-\rho e^{i\theta})\) and using that the measure has mass one.

Set \(s=b(1-\rho)^2/(4\rho)\). At a phase \(\theta\) with \(\lambda=(1-\cos\theta)/2\), the geometric series of \(\cos(j\theta)\) is \(\tfrac12+(1-\rho^2)/(2((1-\rho)^2+4\rho\lambda))\). Apply this identity to the spectral measure of \(\tilde z\) under \(U\), using the compression to the image of \(\mathcal J\). Substituting \(c_j/b=(2a_j+a_{j-1}+a_{j+1})/4\) and summing gives

\[
 R_s:=\langle z,(M+sI)^{-1}z\rangle
   =\frac{2}{1-\rho}\left((1+\rho)\beta^{\mathsf T}G(\rho)\beta-\|\beta\|^2\right).
                                                                         \tag{6}
\]

The remaining inverse contribution obeys \(0\le H-R_s\le s\|y\|^2/m^2\), by \(My=mz\) and the scalar factor \(s\lambda/(\lambda+s)\le s\). Thus one may also estimate the single scalar in (6) at a floor \(s=o(m^2\sqrt T/\|y\|^2)\). Equations (5) and (6) only require four generating functions of the base Paley returns. The closeness of \(\rho\) to one retains the depth dependence of the problem.

There is an equivalent test with fixed positive parameters. For each fixed \(\eta>0\) take \(b\ge1\) and use

\[
 1-\rho=\frac{\eta m T^{1/4}}{\sqrt{b(1+\|y\|^2)}} .
\]

At bounded offsets, \(m=O(T^{-1/2})\) by \(mE\le d/\sqrt T\) and the bulk mass bound on \(E\). Hence \(\rho\to1\), and \(H-R_s\le \eta^2\sqrt T/(4\rho)\). Along any given sequence of bounded positive offsets, \(E=o(\sqrt T)\) is therefore equivalent to

\[
 (1+\rho)\beta^{\mathsf T}G(\rho)\beta-\|\beta\|^2
      =o\bigl((1-\rho)\sqrt T\bigr)
 \quad\text{for every fixed }\eta>0 .                               \tag{7}
\]

The reverse implication follows by taking the limsup at each fixed \(\eta\) before sending \(\eta\) to zero. The bilateral static condition \(S^-\) is equivalent to (7) for both signs on some common sequence \(d_p\to0\). Indeed \(S^-\) gives divergence of \(F(d)\) at every fixed positive offset, hence \(E_d=o(\sqrt T)\) there by \(E_d\le \sqrt n\,d^2/(TF(d))\). A slowly decreasing common \(d_p\) follows by a diagonal choice. Conversely \(E_{d_p}=o(\sqrt T)\) gives \(E_d=o(\sqrt T)\) at all fixed positive offsets by the [monotonicity of the bulk energy](signed-defect-contact-switch-law.md#evolution-on-a-fixed-support). The later-offset pairing then excludes bounded defect at every fixed positive offset. The moving floor in (7) applies also when the defect tends to zero.

## What the finite test must estimate

For the uniform weights one has \(b=1\) and \(\|y\|^2=\|q\|^2\). In the positive bounded-defect branch \(m\asymp T^{-1}\). If \(\|q\|^2=O(1)\), a depth growing faster than \(T^{3/4}\) makes the remainder \(o(\sqrt T)\). More generally \(\|q\|^2=o(\sqrt T)\) permits a choice \(k=o(T)\) with the same error. For other branches the applicable condition is \(b\|y\|^2/(m^2 k^2)=o(\sqrt T)\), or the corresponding bound on the exact remainder in (2). The needed estimate is \(H_k=o(\sqrt T)\) at a depth giving that control.

The boundedness of the two sample norms and \(My=mz\) alone do not let fixed-degree return moments determine the critical inverse energy. Fix a degree \(s\), put \(m=T^{-1}\), and take \(s+1\) distinct fixed eigenvalues \(\lambda_i\in[1/3,2/3]\) with positive fixed data masses. Add a data atom of mass \(T^{-1}\) at \(\lambda_*=T^{-3/2}\) and subtract \(T^{-1}L_i(\lambda_*)\) from the mass at \(\lambda_i\), where \(L_i\) are the Lagrange polynomials for the fixed eigenvalues. For large \(T\) all masses stay positive, and data moments through degree \(s\) agree exactly. Set the positive-spectrum mass measure of \(y\) to \(m^2\lambda^{-2}\mu_z\), with an atom at zero to give both mass vectors the same bounded norm. The inverse energies differ by \(\sqrt T+O(T^{-1})\). This is an abstract spectral comparison. It does not use the Paley sample support or the actual template.

## Finite replay

The [replay](../../research/paley-signed-defect-fejer-returns-check.py) uses the outward-certified contact supports at \(p=997\), \(d=1/2,3/4\), for both signs. It uses the capped weights \(\mathbf1_{\{q>0\}}/\sqrt n+\min(q,2/\sqrt n)\) and \(k=128\). The inverse energy agrees with the finite sum plus exact remainder to within \(10^{-14}\) in the floating-point replay. The two-vector return recurrence reproduces the finite sum to within \(3\cdot10^{-13}\). At \(\rho=3/4\), the positive-floor formula agrees with a direct solve to within \(2\cdot10^{-14}\). The computed Fejér remainder is between \(0.00074\) and \(0.01557\) across those four cases. These checks verify the normalization at one prime.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -B \
  research/paley-signed-defect-fejer-returns-check.py
~~~

The prime-uniform bound on the actual signed return sum and the first credited delayed tail remain open.
