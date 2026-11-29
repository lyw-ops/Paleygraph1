# High–high payment and narrower mixed terms in the true annulus

Post-dispatch derivation pending independent review. Use the genuine R271 critical comparison, with the actual terminal slope and \(C=KPMP\) on the centered space. Put \(A=(I+C)/2\), \(D_2=(I-C)^2\), \(S_i=D_2D_2^*\), \(S_o=D_2^*D_2\), and \(J_{\rm ann}=S_i-S_o\). Both \(D_2^*=KD_2K\) and \(S_o=KS_iK\) are exact. The notation \(P_T(C)\) denotes the original central binomial polynomial. Let \(m\asymp T\), \(G=\log(2+T)\), and \(\sigma=T^{-3/4}\sqrt G\). Take the R271 orthogonal cuts at \(q=2\) on the true smoothed input \(u_i=KL_\tau Ku\) and output \(v_o=L_\tau(I-L_\rho)w\). Their norms are \(O(T^{-1/4})\) and at most one.

Write the retained endpoints as \(a_\ell+a_h\) and \(b_\ell+b_h\), where the low vectors are below or at \(\sigma^2\) in \(S_i,S_o\), respectively. The high vectors are the actual projections onto the R271 exceptional spaces in the strict upper spectra.

## A bound for two upper bands

If \(y,z\) belong to the input and output bands with \(S_i\ge h_i^2 I\) and \(S_o\ge h_o^2 I\), respectively, for \(h_i,h_o>0\), put
\[
 d=D_2^* S_i^{-1}y,\qquad e=D_2 S_o^{-1}z
\]
using zero extensions from those bands. Then \(y=D_2d\), \(z=D_2^*e\), and
\[
 \|d\|^2=\langle y,S_i^{-1}y\rangle,\qquad
 \|e\|^2=\langle z,S_o^{-1}z\rangle.
\]
The two derivatives combine in the original pairing:
\[
 \langle A^T y,z\rangle=\langle D_2^2 A^T d,e\rangle.
\]
Here the superscript \(T\) on \(A^T\) is the time exponent. The binomial variation estimate of [R271](../../research/gpt-schur-terminal-activation-271.md) gives \(\|D_2^2 A^T\|\ll T^{-2}\). Equivalently one can apply one \(D_2\) derivative in each half-time factor. Returning from \(A^T\) to the true central sum costs at most \(2T^{-2}\|y\|\|z\|\) by the inherited binomial tail, applied to \(y,z\) themselves. Consequently
\[
 |\langle P_T(C)y,z\rangle|
 \ll T^{-2}\left(\|S_i^{-1/2}y\|\|S_o^{-1/2}z\|+\|y\|\|z\|\right)
 \ll T^{-2}\bigl(1+(h_i h_o)^{-1}\bigr)\|y\|\|z\|.       \tag{1}
\]

In particular the entire high–high contribution with \(a_h,b_h\), multiplied by \(m\), is \(O(T^{1/4}/G+T^{-5/4})\). No Gram bound on the exceptional vectors is required. In a mixed term take the high end above \(\sigma\) and cut off the upper part \([T^{-3/4},\sigma]\) of the nominal low end, with the stated radii squared for \(S_i,S_o\). The corresponding multiplied pairings cost \(O(T^{1/4}/\sqrt G+T^{-5/4})\). All norms and projections here refer to genuine endpoint vectors.

## The very-low component of a mixed term

Put \(r_0=T^{-5/4}\), and let \(Q_i,Q_o\) be the original input/output projections onto \([0,r_0^2]\) for \(S_i,S_o\). In these spaces keep the actual subspaces \(\operatorname{ran}(Q_i J_{\rm ann})\) and \(\operatorname{ran}(Q_o J_{\rm ann})\), each of dimension at most eight by the rank bound of R271. The two subspaces are conjugate by \(K\).

For an output \(z\in\operatorname{ran}(Q_o)\) perpendicular to \(\operatorname{ran}(Q_o J_{\rm ann})\), Hermitian symmetry gives \(J_{\rm ann}z=0\). Hence
\[
 \|D_2^*z\|^2=\langle z,S_i z\rangle
            =\langle z,S_o z\rangle\le r_0^2\|z\|^2 .
\]
For an opposing high input \(y=D_2d\) as above, commute \(D_2\) through \(A^T\), then pair \(A^T d\) against \(D_2^*z\). Contraction bounds the pairing by \((r_0/\sigma)\|y\|\|z\|\). Exchange adjoints for low input against high output. The binomial tail adds \(2T^{-2}\|y\|\|z\|\). At the original multiplier these complements cost \(O(T^{1/4}/\sqrt G+T^{-5/4})\). For a contraction, \(\ker(I-C)^2=\ker(I-C)=\ker(I-C^*)\). The first equality follows by excluding linear growth in \(C^k x\). The second follows from equality of the centered contraction pairing with \(x\). Thus \(J_{\rm ann}\) is zero on the common exact kernel, and the very-low exceptional spaces above have no exact zero component.

## The resulting joint comparison

For each low endpoint define its mixed-term vector as the sum of its original projection onto the radius interval \((T^{-5/4},T^{-3/4})\) and the orthogonal projection of its very-low component onto \(\operatorname{ran}(Q_\bullet J_{\rm ann})\). Call these \(a_{\rm mix},b_{\rm mix}\), respectively. The interval is squared when using \(S_i,S_o\). The R271 annulus can then be scored by
\[
 -m\left(
 \langle P_T(C)a_\ell,b_\ell\rangle+
 \langle P_T(C)a_h,b_{\rm mix}\rangle+
 \langle P_T(C)a_{\rm mix},b_h\rangle
 \right)
\]
at absolute error \(O(T^{1/4}/\sqrt G+T^{-5/4})\) including the inherited R271 cut. This smaller genuine annulus test needs no centered mass hypothesis. It leaves the complete original normalized Schur solve and the original \(Y_s-Z-E_v\) at their actual values. The prime-uniform upper bound for their joint score is open.

An in-memory diagnostic added the four block pairings to the immutable [R271 Arb/Acb replay](../../research/paley-271-schur-terminal-activation-check.py). It used \(p=53,181\) at \(\eta=119/1000\) and \(p=97\) at \(\eta=1/200\), with the existing precision and certified upper projectors. The block sums enclose the original cut annulus and the multiplied high–high values are approximately \(-0.03424801684,-0.02590166791,-0.01095162749\), respectively. Each absolute value lies strictly below the Cauchy–Schwarz product of the independently propagated half-time vectors plus the binomial-tail bound. The finite contributions are nonzero and only the displayed bounds give the asymptotic payment. This diagnostic exercises (1), not the additional very-low projection.
