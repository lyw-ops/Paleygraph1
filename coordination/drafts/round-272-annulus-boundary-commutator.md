# A defect formula for the two annular cross terms

Post-dispatch derivation pending independent review. Use the same genuine frozen \(C=KPMP\), \(R=I-C\), \(D_2=R^2=K\Lambda\), and \(S_o=D_2^*D_2\) as in the [cross term calculation](round-272-annulus-cross-prices.md). Here all operators act on \(j^\perp\), \(K^2=I\), \(C^*=KCK\), \(E=I-C^*C=\epsilon^2(Pe_0)(Pe_0)^*+hh^*\), \(h=PMj\), and \(E_o=I-CC^*=KEK\). Conjugate the input by \(K\), so each mixed pairing has one endpoint in the original high space for \(S_o\), and the other in a lower spectral band of the same operator. Self-adjointness allows either orientation to be written with the high vector first as the input.

For the calculation use the polynomial \(\widehat P(C)=\sum_{i=2}^T p_T(i)C^i\), \(p_T(i)=2^{-T}\binom Ti\), and \(\widehat B=\widehat P(C)K=\widehat B^*\). Its operator difference from the true central polynomial times \(K\) is \(O(T^{-2})\). Apply this replacement to the actual endpoints before any inverse weights, for a multiplied price \(O(T^{-5/4})\). Define
\[
 f_2(C)=R^2\sum_{i=2}^T p_T(i)C^{i-2},
 \qquad U=f_2(C)\{R K E-C K E R\}.
\]
The exact boundary formula is
\[
                 S_o\widehat B-\widehat B S_o=U-U^*.     \tag{1}
\]
In particular the right side has rank at most eight and uses the actual losses at the marked and constant columns.

To check (1), put \(f(C)=D_2\widehat P(C)=C^2 f_2(C)\). Then \(S_o\widehat B-\widehat B S_o=[D_2^*,f(C)]K\). Replace the matched products \(C^{*2}C^2\) and \(C^2C^{*2}\) by \(I-E-C^*EC\) and \(I-E_o-CE_oC^*\), respectively. Expansion gives
\[
 [D_2^*,f(C)]=f_2(C)(E_o+CE_oC^*-2CE_o)
             -(E+C^*EC-2EC)f_2(C).
\]
The displayed defect matrices are conjugate transposes under \(K\). Also \((E_o+CE_oC^*-2CE_o)K=R K E-C K E R\), proving (1). All shifted weights here use the same binomial polynomial.

## Paying one signed boundary term below \(T^{-1}\)

Let \(x\) be a retained high vector in the common output coordinates above \(\sigma=T^{-3/4}\sqrt G\). Let \(y\) lie in the true \(S_o\) band with singular radius in \([0,r]\) for \(0<r<\sigma\). Define \(x_k=S_o^{-(k+1)}x\) on the high band and \(y_k=S_o^k y\) for \(k\ge0\). From (1) and the spectral ratio,
\[
 \langle \widehat Bx,y\rangle
  =\sum_{k\ge0}\langle (U^*-U)x_k,y_k\rangle.             \tag{2}
\]
Indeed one obtains the \(k=0\) summand plus \(\langle\widehat Bx_0,y_1\rangle\) by applying (1) with \(S_o^{-1}x\). The residual after \(k\) steps has absolute value at most \((r/\sigma)^{2k}\|x\|\|y\|\). The signs in (2) refer to the pairing before the annular multiplier \(-m\).

For every fixed \(j\le5\) the shifted full binomial coefficients give
\[
 \left\|R^j\sum_{i=2}^T p_T(i)C^{i-2}\right\|\ll T^{-j/2}.
\]
Translate the zero-extended sequence \(p_T\) by two and bound its \(j\)-th differences using \(j\) almost equal blocks and their first differences. The missing two initial coefficients have exponentially small total variation at every fixed order. Since \(x_k=D_2^* z_k\) with \(\|z_k\|\le\sigma^{-1}\|x_k\|\), this gives
\[
 \|f_2(C)^*x_k\|\ll T^{-2}\sigma^{-1}\|x_k\|,\qquad
 \|R^* f_2(C)^*x_k\|\ll T^{-5/2}\sigma^{-1}\|x_k\|.
\]
On the low end, \(\|R^2y_k\|\le r\|y_k\|\) and contraction gives \(\|Ry_k\|\ll\sqrt r\|y_k\|\). For the latter, compare \(dRy_k\) with \((I-C^d)y_k\) using two telescopes and take \(d\asymp r^{-1/2}\). For any \(z\), \(\|Ez\|^2\le\langle z,Ez\rangle\le2\|z\|\|Rz\|\). Applying this to \(y_k\) and \(Ry_k\) gives \(\|Ey_k\|\ll r^{1/4}\|y_k\|\) and \(\|ERy_k\|\ll r^{3/4}\|y_k\|\).

Thus the part of (2) with \(U^*\), which tests \(U\) on the low end, obeys
\[
 \left|\sum_{k\ge0}\langle U^*x_k,y_k\rangle\right|
 \ll \frac{T^{-5/2}r^{1/4}+T^{-2}r^{3/4}}
             {\sigma^3(1-r^2/\sigma^2)} \|x\|\|y\| .
\]
At \(r=T^{-1}\), either genuine mixed term multiplies this estimate by at most \(m\|x\|\|y\|=O(T^{3/4})\). Its \(U^*\) contribution therefore costs \(O(T^{1/4}/G^{3/2})\), plus the central replacement error. The \(U\) contribution retains its sign and full shifts. Equations (1)–(2) can also be used on the interval \((T^{-1},T^{-3/4})\) during the original mixed comparison, with both signs retained. The low–low term, complete Schur solve, signed drift and genuine unpaid activity remain in the main test. The estimates require no centered mass premise.

The same bound at \(r=G/T\) is \(O(T^{1/4}/G^{3/4})\) after multiplication. This radius satisfies \(Tr\to\infty\), so it can be used with the high-output ledger price proposed in the [R272 investigator report](../../research/gpt-signed-annulus-defect-pairing-272.md). If that price is applied, the surviving high-input/low-output term at this radius is equivalent to the single signed \(U\)-series in (2). The positive sign of its annular coefficient is \(+m\) because (2) contains \(-U\) before the annular multiplier.

An in-memory extension of the [R271 interval replay](../../research/paley-271-schur-terminal-activation-check.py) checked (1) and fourteen terms of (2), always with the original certified high input and the \(r=T^{-1}\) projected output. It used the genuine \(p=53,181\) orbits at \(\eta=119/1000\) and \(p=97\) at \(\eta=1/200\). The residual enclosures agree with the fourteenth-step boundary pairing and lie inside the geometric bound. After multiplication by \(m\), the absolute residuals are below \(8\cdot10^{-21}\) at each input. These finite computations check the signed formula and its truncation without making a uniform claim about the remaining \(U\) term.
