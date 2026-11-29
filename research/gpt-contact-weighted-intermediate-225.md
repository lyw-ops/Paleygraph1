# True-height Gram saturation on square Paley fields

The height-weighted test has an explicit obstruction among exact sector rows over square fields. The R223 cuts can select a band with \(T\ll E\ll\sqrt n\), upper height tending to zero, and a positive mark bounded away from zero. The gated R224 pairing is then \((1-o(1))E\). The same saturation occurs at the exact square plus endpoint, where \(E\asymp\sqrt n\). The intermediate-energy rows have a fixed mark deficit from their endpoint. The fixed-offset minimizing contacts through prime orders remain the open case. [R223 band construction](gpt-fast-vanishing-energy-223.md) · [R224 gated estimate](gpt-masked-two-step-224.md)

## The height-weighted sector identity

Let \(G=\widehat Q\), where \(Q\) is the subgroup of nonzero squares of the finite field, and write \(s(x)=\chi(1-x)\) on \(Q\). The unitary transform \(\mathcal F\) sends a counting vector on \(G\) to its positional vector on \(Q\), and diagonalizes \(K\) with symbol \(s\). For a nonnegative even row \(u\) of mass \(\sqrt n\), put \(L(u)=K\operatorname{diag}(u)K\). Then
\[
 (\mathcal F L(u)\mathcal F^*)_{xy}
   =\frac{s(x)s(y)}{\sqrt n}(\mathcal Fu)(xy^{-1}).
                                                               \tag{1}
\]
When \(u\in U_\sigma\) the right side vanishes for forbidden ratios. For a true height band \(A\), denote its projection by \(P_A\), let \(H=K_A^2\) on \(A\), and let \(w=P_Au\). If \(u_i\ge\ell\) on \(A\), positivity gives \(\ell H\preceq P_A L(u)P_A\). The R224 gate selects ordered pairs \(i\ne j\) by \(a_m<H_{ij}<b_m\). A matrix-order estimate for the whole compression gives no comparison after applying that entry gate. The examples below evaluate both matrix pairings on the same gate.

## The exact square block

Take an odd prime \(s_0\) tending to infinity and a field of order \(P=s_0^2\). Now \(n=(P-1)/2\), \(B=\mathbb F_{s_0}^{\times}\subset Q\), and \(A_0=B^\perp\subset G\) has size \((s_0+1)/2\). Every \(x\in B\setminus\{1\}\) has \(s(x)=1\). For a coset \(yB\) with \(y\in Q\setminus B\), the norm \(N(1-yt)\) on \(t\in\mathbb F_{s_0}\) is a quadratic with nonzero discriminant and square leading coefficient \(N(y)\). Its quadratic-character sum is \(-1\). Indeed, after completing the square and removing the square leading coefficient, the number of solutions of \(b^2=t^2-c\) for \(c\ne0\) is \(s_0-1\) by \((t-b)(t+b)=c\), which gives the sum. Removing \(t=0\) gives \(\sum_{x\in yB}s(x)=-2\). The identity coset sum is \(s_0-2\). Fourier transformation on \(Q/B\) yields
\[
 nK_{ij}=
 \begin{cases}
 -1,&i=j,\\
 s_0,&i\ne j
 \end{cases}
 \qquad(i,j\in A_0).
                                                               \tag{2}
\]
This subfield compression occurs in the earlier square control. Here it applies to the actual height cut and to the gated two-step entries. [Square compression](parallel-five-4.md#critical-compressions-feasible-spectra-and-square-orders)

Let \(x_*=(s_0-1)/\sqrt n\) and \(u_*=x_*\mathbf1_{A_0}\). This is an even nonnegative row of mass \(\sqrt n\), with \(\mathcal Fu_*=\mathbf1_B\). Thus it belongs to the plus sector. It reaches the actual uncapped square endpoint. For an elementary certificate, let \(j=\mathbf1/\sqrt n\), \(J=jj^\top\), \(P_-=(I-J-K)/2\), and \(v=x_*j+2(1-x_*/\sqrt n)P_-e_0\). Then \(v\in U_-\) has root \(1\) and mean coordinate \(\langle v,j\rangle=x_*\). At \(i\ne0\),
\[
 v_i=\frac{s_0-1}{(s_0+1)n}(s_0-nK_{i0})\ge0
\]
by the Jacobi coherence bound \(|nK_{i0}|\le s_0\). Complementary pairing with \(v\) bounds the mark of every feasible plus row by \(x_*\). [Square endpoint and opposite witness](square-endpoint-uniqueness.md#least-norms)

For the bulk set \(A=A_0\setminus\{0\}\), put \(m=(s_0-1)/2\). Formula (2) gives
\[
 K_A=\frac{s_0\mathbf1\mathbf1^\top-(s_0+1)I}{n},\qquad
 H_{ij}=h_m:=\frac{m s_0^2-2s_0(s_0+1)}{n^2}\quad(i\ne j).
                                                               \tag{3}
\]
In particular \(h_m>0\) eventually and \((m-1)h_m\to1\).

For \(u_*\), the bulk energy is \(E=mx_*^2\asymp\sqrt n\), and the R223 lower height is \(\ell=\sqrt{ET}/\sqrt n=o(x_*)\), with \(T=\lceil n^{1/3}\rceil\). The actual bulk band is \(A\). Both this row and the intermediate-energy row constructed below have \(E/T\to\infty\) and \(E=O(\sqrt n)\). Hence the R224 lower transfer threshold \(a_m=(E/T)^{1/4}\sqrt m/n=O(n^{-17/24})\) is \(o(h_m)\). For the upper threshold use the R224 choice \(b_m=(Pm/n^2)(2C_2 n/(m\sqrt P))^{1/4}\), where its absolute moment constant can be taken \(C_2\ge1\). Here \(n/(m\sqrt P)=(s_0+1)/s_0\), so \(b_m>Pm/n^2\ge h_m\). Every off-diagonal pair on \(A\) is therefore in the original positive intermediate gate. With \(w=u_*\mathbf1_A\) the gated pairing equals \(m(m-1)x_*^2h_m=(1-o(1))E\).

There is also exact control of the height indicator in the positional sector. Its transform is \(\mathcal F\mathbf1_A=(|A_0|\mathbf1_B-1)/\sqrt n\). Every forbidden coefficient has absolute value \(1/\sqrt n\), and the total forbidden squared mass is at most \(1\). The saturation therefore persists when the actual indicator has bounded absolute squared leakage and vanishing relative squared leakage from the plus sector.

## The same gate at intermediate energies

Let \(P_+=(I-J+K)/2\) and define a diffuse plus row
\[
 v_{\rm diff}=j+cP_+e_0,\qquad c=\frac{\sqrt n}{s_0+1}.
\]
For \(i\ne0\), \((P_+e_0)_i=(K_{i0}-1/n)/2\), so all its bulk coordinates lie between \(1/(2\sqrt n)\) and \(3/(2\sqrt n)\). The root of \(v_{\rm diff}\) is positive and tends to \(1/(2\sqrt2)\), since \((P_+)_{00}=1/2-1/n\). The row has mass \(\sqrt n\) and belongs to \(U_+\). Its bulk height is constant on \(A\) by (2).

For any fixed \(0<\beta<1/12\) take \(t=n^{-\beta}\) and form \(u=t u_*+(1-t)v_{\rm diff}\). This is an exact nonnegative even plus row of mass \(\sqrt n\). Its common height \(z\) on \(A\) satisfies \(z\sim t x_*\), and each bulk site off \(A\) has height \(O(n^{-1/2})\). The bulk energy is
\[
 E=mz^2+O(1)\asymp t^2\sqrt n,\qquad T\ll E=o(\sqrt n).
\]
The R223 lower height \(\ell\asymp t n^{-1/12}\) separates the two bulk ranges. The R223 upper height \(h\asymp(E/\sqrt P)^{1/4}\asymp t^{1/2}\) tends to zero and still exceeds \(z\). Thus the actual doubly cut bulk set is again \(A\). Its R224 gate contains every off-diagonal entry from (3). With \(w=z\mathbf1_A\), the gated pairing is \(m(m-1)z^2h_m=(1-o(1))E\). The mark of this row tends to \(1/(2\sqrt2)\), while the true endpoint mark tends to \(\sqrt2\).

## Comparing the two Grams on the same gate

In both examples the band has constant true height \(z\), where \(z=x_*\) at the endpoint. On \(A\) define \(M=z^{-1}P_A L(u)P_A-H\). Its whole quadratic form on \(w\) is the exact off-band remainder
\[
 \langle w,Mw\rangle=z^{-1}\sum_{k\notin A}u_k(Kw)_k^2.
                                                               \tag{4}
\]
The root has \(u_0=O(1)\) and \((Kw)_0=z m s_0/n=O(z)\). Other sites outside \(A\) have \(u_k=O(n^{-1/2})\) in both examples. The contraction of \(K\) bounds (4) by \(O(z)+O(E/(z\sqrt n))=o(E)\), since \(z\sqrt n\to\infty\) and \(E\asymp mz^2\). The diagonal of \(M\) is bounded by \(P z^{-1}\sqrt n/n^2=O((z\sqrt n)^{-1})\), using the entry bound on \(K\). Its weighted diagonal contribution is \(o(E)\). Since the common gate consists of all off-diagonal entries in these examples, subtracting the diagonal from (4) proves that the two Grams have gated \(w\)-pairings differing by \(o(E)\). Both pairings saturate at \((1-o(1))E\) after division by the true common band height in the height Gram.

## Consequence for the next proof test

These exact calculations exclude a field-general fixed saving based on (1), the nonnegative sector, the actual height cuts, and a bounded positive mark. The condition \(E=o(\sqrt n)\) and small forbidden leakage of the cutoff indicator still permit saturation under those hypotheses. The square endpoint also saturates with its exact optimal mark. A subsequent estimate must use an additional prime-field restriction or quantitative optimality at the actual fixed offset. The intermediate-energy construction has positive mark bounded away from the actual endpoint, and neither example supplies a fixed-offset minimizing contact through prime orders. The prime intermediate-pairing upper bound remains open. The proof uses no numerical evidence.
