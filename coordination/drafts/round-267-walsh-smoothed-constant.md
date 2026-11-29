# The smoothed constant mass in the inherited Walsh example

Post-dispatch calculation pending independent review. It tests the smoothed constant mass hypothesis in the R267 marked-mean criterion on the corrected five-cell model from the [R265 independent audit](../../research/gpt-independent-audit-265.md#independent-discriminator-checks). It uses the inherited eventual terminal mask \(D=\operatorname{diag}(1,-1,-1,1,-1)\), its positive block \(B=(0,E_+)\), counting norm, cell sizes \((1,q-1,q,q^2-q,q^2-q)\), \(q=2^k\), and \(n=2q^2\). Keep \(t=\rho/4\) at \(\rho=T^{-2}\log^{-2}(2+T)\), \(T=\lceil n^{1/3}\rceil\).

Write \(Q=I-2RR^{\mathsf T}\) with the two orthonormal columns of the inherited model, and \(\mathcal Q_+=(I+Q)/2\). On its three-dimensional plus space put \(F=\mathcal Q_+ P_N\mathcal Q_+\), \(P_N=I-P_B\). The R265 binary block computation shows that the eigenvalues of \(F\) are \(\lambda_q,\lambda'_q,1\), with \(\lambda_q\asymp q^{-1}\), \(\lambda'_q\to3/4\). In detail the nontrivial pair equals the two eigenvalues of \(R_B R_B^{\mathsf T}=P_B(I-\mathcal Q_+)P_B\) on \(B\). The identity \(P_B\mathcal Q_+P_B=I_B-R_B R_B^{\mathsf T}\) and the nonzero eigenvalues of the two products of \(P_B\mathcal Q_+\) give the pair on the plus space. Its extra dimension contributes the eigenvalue one of \(F\).

The second restricted negative column in R265 converges to \((1/\sqrt2,-1/2)\) and the first converges to zero. The unit vector \(f_B\) for the small eigenvalue converges up to sign to \((1/\sqrt3,\sqrt{2/3})\), the unit null direction of this limiting rank-one form. For the full constant unit vector \(j\) one has \(P_Bj\to(0,1/\sqrt2)\). On the plus space the matching unit vector is \(f=\mathcal Q_+ f_B/\sqrt{1-\lambda_q}\) with \(f_B\) extended by zero. Thus
\[
 |\langle j,f\rangle|^2=\frac{|\langle P_Bj,f_B\rangle|^2}{1-\lambda_q}
 \longrightarrow \frac13.
\]
The R265 determinant expansion for \(R_B\) gives
\(\lambda_q\sim (1-1/\sqrt2)^2/(3q)\), since the larger eigenvalue tends to \(3/4\).

Consequently for the same smoothed constant scalar as in the prime criterion,
\[
 \alpha_\rho=\left\langle j,-it(F-itI)^{-1}j\right\rangle,\qquad
 \frac{|\alpha_\rho|}{tq}\longrightarrow \frac{1}{(1-1/\sqrt2)^2}.
\]
Indeed \(tq\to0\). The small line contributes an imaginary part \(-t(1+o(1))/(3\lambda_q)\) and a real part \(O((tq)^2)\), and the two large lines cost \(O(t)\). In this model \(q\asymp T^{3/2}\), so \(|\alpha_\rho|\asymp T^{-1/2}\log^{-2}(2+T)\), well below the sufficient \(T^{-1/6}\) scale in R267. This separates the smoothed constant hypothesis from the inherited correct model velocity, energy and visit premises. It establishes no uniform prime estimate for the hypothesis.
