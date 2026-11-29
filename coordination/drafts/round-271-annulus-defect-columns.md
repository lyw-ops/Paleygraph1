# Actual marked and constant columns for the annular exceptions

Post-dispatch extension of the [linear rank bound](round-271-annulus-linear-exception.md). Use all original operators and cuts defined there. The high exceptional space can be generated using the terminal mark and the constant-loss column \(h=PMj\), with the true powers in the central sum.

On \(j^\perp\) put \(R=I-C\) and \(D_2=R^2\). For nonnegative integers \(a,b\) define the actual column spaces
\[
 \begin{aligned}
 W&=\operatorname{span}\{KPe_0,Kh\},& W'&=KW,\\
 X_{a,b}&=\sum_{k=0}^{a-1}C^kW+\sum_{k=0}^{b-1}(C^*)^kW',&
 X&=X_{2q,2q}.
 \end{aligned}
\]
Then \(X\) contains both \(\operatorname{ran}F_i\) and \(\operatorname{ran}F_o\), with \(\dim X\le8q\) and \(KX=X\). One may use \(Z_i X\) as the high space and its \(K\)-transform at the other endpoint, with the same annular error. Here \(Z_i=S_i^{-q}\mathbf1_{(\sigma^2,\infty)}(S_i)\).

To verify the spaces, write \(S=PMP\), \(e_c=Pe_0\) and \(c=j^\mathsf T Mj\). The exact identities
\[
 Se_c=M(0)e_c-h/\sqrt n,\qquad
 Sh=-\epsilon^2 e_c/\sqrt n-ch
\]
show \(SW'\subset W'\), hence \(CW'\subset W\) and \(C^*W\subset W'\). We also have \(\operatorname{ran}(I-CC^*)\subset W\) and \(\operatorname{ran}(I-C^*C)\subset W'\). For \(w'\in W'\) and \(k\ge1\),
\[
 C(C^*)^k w'=(C^*)^{k-1}w'-(I-CC^*)(C^*)^{k-1}w'.
\]
There is the analogous identity for \(C^*C^k w\) with \(w\in W\). These formulas give
\[
 R X_{a,b}\subset X_{a+1,b},\qquad
 R^*X_{a,b}\subset X_{a,b+1}.
\]

In the orthogonal comparison \(U\) from the linear rank argument, the range of \(C-U\) is contained in \(W\), and its adjoint range lies in \(W'\). Write \(R_0=I-U\). Both \(S_i^q=(R^2(R^*)^2)^q\) and \(D_2^q(D_2^*)^q=R^{2q}(R^*)^{2q}\) are words of \(2q\) factors \(R\) and \(2q\) factors \(R^*\). Their respective replacements by \(R_0,R_0^*\) are equal by normality. Telescope each word against its replacement with the actual factors to the left of the differing factor. A term whose differing factor is \(R-R_0\) starts in \(X_{1,0}\) and its left factors include at most \(2q-1\) copies of \(R\) and \(2q\) of \(R^*\). Its range lies in \(X\) by the preceding inclusions. For the difference \(R^*-R_0^*\) the same argument starts in \(X_{0,1}\). The two telescoping sums give \(\operatorname{ran}F_i\subset X\). Since \(C^*=KCK\), \(F_o=KF_iK\), \(X=KX\) and \(Z_o=KZ_iK\). The discarded input \(y\) is orthogonal to \(Z_iX\), hence \(F_iZ_i y=0\) as before. The output argument follows by \(K\).

Using just the common upper cut, write \(\Pi_o=K\Pi_iK\), and \(B_c=\sum_{i\in J_T}2^{-T}\binom Ti C^i\) for the genuine central operator. The restricted annulus then pairs the real self-adjoint compression \(\Pi_o B_c K\Pi_o\) between \(L_\tau Ku\) and \(L_\tau w'\). This follows from \((C^iK)^*=C^iK\). The extra tiny output cut can be applied to \(L_\tau w'\) before this pairing. Thus the two high exception lists are determined by one list from the true marked and constant-loss columns. The resulting signed bound remains to be proved.

A binary64 diagnostic used the finite cold orbits and the compressed counting matrices on centered even coordinates at \(p=97,389,997\). For \(q=2,4\), the relative Frobenius residual of the inclusions for \(F_i,F_o\) in the column space \(X\) was below \(6.0\cdot10^{-13}\) using numerical orthogonalization. This checks the finite inclusion formula without an interval enclosure or a rank decision on exponentially small singular values.
