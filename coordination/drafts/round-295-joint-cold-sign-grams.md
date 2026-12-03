# Two endpoint sign Grams and a two-dimensional correction

Use the genuine R294 decision class and the original cold and warm zero starts, two lag windows, receiver and complete price. Write \(N=T^{1/4}\), \(G=\log(2+T)\) and \(m=b-q\). Take qualifying primes at each sufficiently large fixed \(M\) before the outer limit. This calculation continues the smooth endpoint spectral cut and awaits independent review. [Audited comparison](../../research/gpt-independent-audit-294.md) · [Smooth endpoint cut and genuine injection times](round-295-joint-cold-endpoint-spectral-cut.md)

At each genuine injection \(j\), write \(\mathcal H=\operatorname{ran}P\) for the orthogonal complement of the constant, \(p_0=e_0-\mathbf1/n\), and \(q_0=Ke_0\). Keep \(z_j=Px_j\), the original \(w_j=Pf_j\), and the early or late radius \(\sigma_j=T^{-3/8}G^2\) or \(T^{-1/2}G^2\), respectively. The first gate is the signed comparison
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-(\Theta+V)+\sum_j\langle w_j,J_j z_j\rangle+O_M(1+N/G),\qquad J_j=\sigma_j^2(H_j^2+\sigma_j^2 I)^{-1}.                  \tag{1}
\]
All operators below act on \(\mathcal H\) unless specified. Only the evaluations in (1) change.

## Squaring separates the Fourier signs up to a finite-rank term

At one injection omit subscripts on the operators. Extend the actual cold signs to a diagonal involution \(D\) on the physical space by assigning \(-1\) at the mark and at bulk ties. This choice leaves \(C=PDP|_{\mathcal H}\) and \(H=K-C\) as in (1), since \(Pe_0=0\). Let \(R^+=(I+D)/2\) and \(R^-=(I-D)/2\) on the physical space. Let \(Q_+,Q_-\) be the two orthogonal \(K\)-eigenprojections on \(\mathcal H\), extended by zero on its complement. Define the two positive semidefinite operators
\[
 G_+=Q_+R^-Q_+ ,\qquad G_-=Q_-R^+Q_- ,\qquad \mathcal G=G_++G_- .       \tag{2}
\]
The anticommutator \(KC+CK\) has no off-diagonal Fourier blocks, and its two diagonal blocks are \(2Q_+C Q_+\) and \(-2Q_-C Q_-\). Since \(D^2=I\) on the physical space and \(K^2=I\) on \(\mathcal H\), one obtains the exact identity
\[
 4\mathcal G=2I-KC-CK=H^2+(I-C^2)=H^2+PD(I-P)DP .                   \tag{3}
\]

Use the orthonormal basis \(j_0=\mathbf1/\sqrt n\), \(\widehat p=p_0/\|p_0\|\), and \(\widehat q\) obtained by orthogonalizing \(q_0\) against \(p_0\) and normalizing, in the complement of \(\mathcal H\). Set \(U=(PDj_0,PD\widehat q)\) as a two-column operator and \(d=PD\widehat p\). Then (3) becomes
\[
 4\mathcal G=H^2+UU^*+dd^*.
\]
The missing-coordinate column satisfies \(\|d\|\le1/(\sqrt n\|p_0\|)\), because \(PD e_0=0\) and \(PDp_0=-PD\mathbf1/n\). Define \(J^{(2)}=\sigma^2(H^2+dd^*+\sigma^2 I)^{-1}\). Both resolvents have positive lower shift \(\sigma^2\), so the resolvent identity gives
\[
 \|J-J^{(2)}\|\le\|d\|^2/\sigma^2=O(1/(n\sigma^2)).                 \tag{4}
\]
Using \(\|z_j\|=O(N)\) on the genuine injection windows and \(\sum_j\|w_j\|=O_M(1)\), the total signed error is \(O_M(N/(n\min_j\sigma_j^2))=o_M(1)\). The smaller late radius still has \(n\sigma_j^2\gg T^2\).

## The remaining correction has two signed coefficients per endpoint

Let \(W=(4\mathcal G+\sigma^2 I)^{-1}\) and \(S=I_2-U^*W U\). The matrix \(S\) is positive definite, because \(4\mathcal G+\sigma^2 I-UU^*=H^2+dd^*+\sigma^2 I\succ0\). The rank-two inverse identity now gives
\[
 \langle w,J^{(2)}z\rangle=\sigma^2\langle w,Wz\rangle
  +\sigma^2 (U^* W w)^*S^{-1}(U^* W z).                              \tag{5}
\]
This formula remains valid when one column is zero or the columns are dependent, since the shift makes \(S\) invertible. The correction operator \(\sigma^2 W U S^{-1}U^*W\) is positive semidefinite and bounded by the identity, as it is \(J^{(2)}-\sigma^2 W\). Its work in (5) is a bilinear pairing of the actual test and state. The sign of that work is part of the comparison.

In the first term of (5) the action on each Fourier sector is just \(\sigma^2(4G_\pm+\sigma^2I)^{-1}\) on that sector. Its operator norm on eigenvalues \(>\sigma^2 G\) is at most \(1/(1+4G)\). Thus one can retain in the first term only the two PSD Gram intervals
\[
 \lambda(G_\pm)\le T^{-3/4}G^5\text{ at the early injections},\qquad
 \lambda(G_\pm)\le T^{-1}G^5\text{ at the late injection}.             \tag{6}
\]
The total absolute additional cost is \(O_M(N/G)\) by the actual state sizes and bounded test sum. Compute both entries of each \(U^*W\) in the correction using the full \(W\). In particular (6) cuts the base term of (5), with its tail paid separately. The two Gram spaces have explicit geometric meaning in (2): each Fourier sector is tested only for its mass on the opposite physical sign of the actual cold endpoint.

Inserting (5) with the base term cut at (6) into (1) gives an equivalent first-gate condition, with two square-scale PSD spectra and a two-dimensional signed correction at each actual injection. The comparator still uses every original warm row, and the spatial Gram \(e_J[\tau]\) is the original one. The sum of the two spectra terms **and** the bilinear corrections must be bounded against \(\Theta+V-e_J[\tau]\).

## Optional two-time form of the same first gate

One may first gather all the early tests at \(a_0\) in the exact cold endpoint pairing, prior to taking any spectral cutoff. In fact nonexpansiveness of the autonomous cold map and the zero start give \(\|x_{a_0}-x_j\|\le\|x_{a_0-j}\|\le\sqrt{2q}\) for every early injection. Thus set \(w_{a_0}^{\rm sum}=\sum_{a_0-q\le j\le a_0} w_j\) and keep \(w_m\). This step costs \(O_M(\sqrt q)=O_M(N/\sqrt G)\). The endpoint spectral cut applies to these two tests as before. In this version (5)–(6) use just the Gram operators at \(a_0\) and \(m\), with two correction coordinates at each. Both signed sums still enter the complete gate with a subscale absolute error.

## Finite replay

On the existing enlarged \(p=181\), \(m=18\) physical fixture, with smooth radii \(1/8\) early and \(1/16\) late, the Gram base has signed total \(+0.00063589428220\). The two-dimensional correction is \(-0.00025872704581\) at \(j=2\) and \(+0.00003164537392\) at \(j=18\), giving signed total \(-0.00022708167189\). In particular the bilinear correction can change sign across two actual tests even though each correction operator is positive semidefinite. Restoring the one-coordinate work \(-0.00000254835862\) gives the direct low-pass total \(+0.00040626425169\). The 1024-bit Arb replay checks (3), the positive two-dimensional pivot, the separated Gram solves and the full signed decomposition, with equality residuals enclosing zero and absolute bounds below \(10^{-50}\). [Replay script](round-295-joint-cold-sign-grams-check.py)
