# The odd sector of the exact signed exterior transfer

Unreviewed deduction on the same prime orbit and terminal as R258. Reflection is \(Jx(i)=x(-i)\) in cyclic frequency coordinates. Its odd projection \(Q_-=(I-J)/2\) commutes with \(K,P,M_t\), since the kernel and the actual warm state are even. The original full marked coefficient \(f=(I+M_t)k\) is even.

For any terminal piece \(B\subseteq S\), including one not closed under inversion, let \(a=Q_-h^B\), \(F_B=\{i\ne0\}\setminus B\), \(C_B=K_{BB}\), \(\ell_B=f|_B\), and \(g_B=(I-M_B C_B)^{-1}\ell_B\). Write \(f|_{F_B}\) for the exterior restriction. The same backward equation holds for \(a\) with increment \(Q_-\Delta^B\). Since \(a(0)=0\), its exact inside equation is
\[
(I-C_BM_B)a_B=K_{BF_B}M_{F_B}a_{F_B}+2(KQ_-\Delta^B)_B.
\]
Also \(\langle f|_{F_B},a_{F_B}\rangle=-\langle\ell_B,a_B\rangle\) by even-odd orthogonality. Transposing the inside inverse therefore gives the exact equality
\[
\langle f|_{F_B}+M_{F_B}K_{F_BB}g_B,a_{F_B}\rangle
=-2\langle g_B,(KQ_-\Delta^B)_B\rangle .
\]
By the R257 midpoint bound \(\sum_{t,B}\|\Delta^B\|^2\le1\), the absolute value on each piece and time can be summed with weight \(q_t\) for cost \(O(\sqrt T\|k_S\|)=O_\eta(1)\), provided \(\sup_B\|C_B\|\le\rho<1\) with \(\rho\) bounded away from one. This holds on the R258 cap. With the leading exterior coefficient on the selected partition there is also the already paid Schur price. The statement concerns the combined signed exterior acting on the odd part of the complete response. Projecting to the piece-column span first can mix even and odd components when \(B\) is asymmetric.

The exact identity was checked in double precision on the actual time windows at \(p=53,97,373,997\) with the original regularization and \(\eta=.005\), using a fixed pseudorandom partition of the genuine receiver at each prime. The largest local identity discrepancy was \(1.2\cdot10^{-17}\). The norm cleanup from folding inversion pairs is therefore distinct from the remaining signed estimate, whose odd-sector contribution is already subcritical for the exact coefficient. The even exterior and the original debit remain in the first-tail comparison.
