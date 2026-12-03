# Centering removes the warm smoothing source from the signed bank

Use the same genuine R292 decision family, retained signed window tests, original spatial correction, and pooled marked score against the complete original price. The qualifying-prime limit comes first at each sufficiently large fixed \(M\), then \(M\to\infty\). This derivation awaits independent review. [R292 independent audit](../../research/gpt-independent-audit-292.md) · [Previous warm quotient estimate](round-292-warm-quotient-floor.md)

## A centered warm quotient with only sign mixing as a leading source

Let \(b_j\) be the actual signed R292 state tests and \(b_{e,j}=\Pi_e b_j\) their exact-order components. The compression and all class selections come from the original cold-side test. The same-start bound \(\sup_j\|y_j-x_j\|=O(1)\) and \(\sum_j\|b_j\|=O_M(1)\) give \(B_{\mathcal H}=\sum_j\langle b_j,y_j\rangle+O_M(1)\). Use \(z_{e,s}=\mathcal A_e y_s\), \(f=1/(nT)\), \(\phi_f(u)=\sqrt{u^2+4f}\), and \(\ell_f(u)=\phi_f(u)-|u|\). Set
\[
 J_{e,s}=\mathcal A_e|y_s|-|z_{e,s}|,
 \qquad \beta_{e,s}=2\sqrt f-\mathcal A_e\ell_f(y_s)\in[0,2\sqrt f].
\]
In the actual warm quotient recurrence the input before the Paley operator, including the mark, is
\[
 |z_{e,s}|+J_{e,s}+\mathcal A_e\ell_f(y_s)+m_s\mathcal A_e e_0,
 \qquad m_s=\sqrt{y_s(0)^2+4}-\phi_f(y_s(0)).
\]
Here \(J_{e,s}=2\min(\mathcal A_e(y_s)_+,\mathcal A_e(-y_s)_+)\) and \(0\le m_s\le2\). Since \(K\mathbf1=0\), subtract \(2\sqrt f\) uniformly from this input. The only resulting term outside the sign mixing and mark is \(t_{e,s}=|z_{e,s}|-\beta_{e,s}\).

For real \(z,t\), write \(t=dz+r\) with
\[
 d=\begin{cases}
 t/z,& |t|\le |z|,\ z\ne0,\\
 0,&t=z=0,\\
 z/t,& |t|>|z|,
 \end{cases}
 \qquad r=t-dz.                                                       \tag{1}
\]
This has \(|d|\le1\) and \(r^2=(1-d^2)[t^2-z^2]_+\), including ties. For \(t=|z|-\beta\) the last branch is possible only if \(\beta>2|z|\), and there \(t^2-z^2=\beta^2-2\beta|z|\le4f\). Thus in every class \(|r|\le2\sqrt f\sqrt{1-d^2}\). The slope is a function of the actual warm class mean and smoothing mean. It changes the adjoint used to represent the bank. The original pooled marked score keeps its original adjoint.

With \(D_{e,s}=\operatorname{diag}d_{e,s}\), \(L_{e,s}=(I+KD_{e,s})/2\), the exact quotient recurrence is
\[
 z_{e,s+1}=L_{e,s}z_{e,s}+
       \tfrac12 K\big(J_{e,s}+r_{e,s}+m_s\mathcal A_e e_0\big).        \tag{2}
\]
Define \(\lambda_{e,b}=b_{e,b}\), \(\lambda_{e,s}=b_{e,s}+L_{e,s}^*\lambda_{e,s+1}\), and \(q_{e,s}=K\lambda_{e,s+1}\). As before, \(\|\lambda_{e,s}\|\le B_e\) with \(\sum_e B_e^2=O_M(1)\). The midpoint identity and superposition of the terminal tests give \(\sum_{e,s}\|\sqrt{1-d_{e,s}^2}\,q_{e,s}\|^2\le2\sum_e B_e^2\). Thus the sum of absolute residual work is \(O_M(\sqrt{k})\) by Cauchy–Schwarz, using \(4fbnk=O(k)\). The direct quotient mark costs \(O_M(\sqrt{k}T^{-1/4})\) by the rank estimate for each \(e\)-periodic grid. Neither cost uses any part of \(P_M^*\).

Equations (1)–(2) yield the two-sided comparison
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]+D_{\rm sep}
       +\tfrac12\sum_{e,s}\langle J_{e,s},q_{e,s}\rangle
       +O_M(N_T/G+\sqrt{k}+1).                                       \tag{3}
\]
In this representation the only leading source on the bank side is actual warm sign mixing. In particular a class-time pair of uniform warm sign has zero leading source, with no ratio threshold. The signed class adjoint changes from the earlier smooth-quotient representation and is essential in (3). It need not have the same sign there as before.

## A stronger conditional test using a free class-independent offset

There is an exact test for jointly absorbing part of the sign mixing. Put \(\Phi_{e,s}=\mathcal A_e\phi_f(y_s)\) with the direct mark still split out. At any order and time, choose a scalar \(a\) and apply (1) with \(t=\Phi_{e,s}-a\) instead. The subtraction is free since \(K\mathbf1=0\). The whole internal source now has dissipation numerator
\[
 \Psi_{e,s}(a)=\frac ne\sum_{c\bmod e}
     [\,(\Phi_{e,s}(c)-a)^2-z_{e,s}(c)^2\,]_+.                       \tag{4}
\]
Each summand is convex in \(a\). The minimum is zero precisely when the intervals \([\Phi(c)-|z(c)|,\Phi(c)+|z(c)|]\) over the actual classes have a common point. The cost also has a pointwise optimality property among allowed slopes, since \((t-dz)^2-(1-d^2)(t^2-z^2)=(z-dt)^2\). With residual zero at \(|d|=1\), take its dissipation numerator to be zero. For any choices of the offsets the summed residual work has absolute upper bound \(O_M((\sum_{e,s}\Psi_{e,s}(a_{e,s}))^{1/2})\), by the same contraction. In particular \(\sum_{e,s}\inf_a\Psi_{e,s}(a)=o_M(N_T^2)\) is sufficient to pay the entire signed bank. The uniform estimate in (4), the signed sign-mixing estimate in (3), and the original joint upper bound still require work on the genuine decision family.

## Finite replay

Exact rational checks cover 289 scalar inputs, including ties and zero quotients. The 1024-bit Arb replay on the nonzero enlarged R292 control at \(p=181\) reproduces the signed warm window \(+0.001385866399\) under both slope choices. With the floor-cap subtraction of (3), the signed mixing work is \(-0.000265853538\), the residual work is \(-0.000662556865\), and direct mark work is \(+0.002314276803\). For (4), this order-2 quotient has \(|z(0)|=|z(1)|\). Convexity and symmetry make the average of the two values of \(\Phi\) a minimizing offset, giving cost \(n[(\Phi(0)-\Phi(1))^2/4-z(0)^2]_+\) at each time. All 20 such time costs vanish in the finite control. For that comparison, the entire finite warm window comes from direct quotient mark work. The direct mark bound used in (3) is asymptotic, and the zero internal cost of this example supplies no growing-prime estimate. Equality residuals are enclosed with absolute bounds below \(10^{-50}\). [Replay script](round-292-centered-warm-quotient-check.py)
