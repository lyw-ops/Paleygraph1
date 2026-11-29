# A smooth spectral split and the finite-rank part of the signed mean

Unreviewed starting calculation for R265. Keep all genuine prime inputs, the exact normalized hinge \(v\), debit \(Z\) and signed replacement \(E_v\) of [R264](../checkpoints/round-264.md). Use the true centered contraction \(C=KS\), \(S=PM_bP\), \(A=(I+C)/2\), \(N=I-C\) and real self-adjoint \(\Lambda=KN^2\). As in R264, \(u=\delta_{3T}\), \(w=Pv\), \(f=\phi^0(x_b)\), \(j=\mathbf 1/\sqrt n\), \(\mu=\langle j,f\rangle/2\), and \(h=PM_bj\). Thus the actual step is
\[
 \delta_b=A^T u+Y=N^*Kf/2-\mu h,
\]
where \(Y\) is the complete signed late activity. The exact score is \(H=-m\langle\delta_b,w\rangle-Z-E_v\).

## A smooth version of the jointly charged spectral comparison

On the centered space set \(L_\beta=\beta^2(\Lambda^2+\beta^2 I)^{-1}\) for \(\beta>0\). The high output space in the R264 proof can be replaced by \(I-L_\tau\): it is \(\Lambda g_\tau(\Lambda)\), with \(\|g_\tau\|_\infty\le1/(2\tau)\). With \(K L_\tau K\) on the input, the same binomial derivative bound gives a multiplied error \(O_\eta(T^{1/4}/G)\) at \(\tau=G/\sqrt T\), \(G=\log(2+T)\).

For the inner filter, \(\|L_\rho\|\le1\) and \(\|\Lambda L_\rho\|\le\rho/2\). The R264 interpolation, applied directly to \(L_\rho w\), gives \(\|N L_\rho\|\ll\sqrt\rho\), and the terminal equation leaves
\[
 -m\langle\delta_b,L_\rho w\rangle
   =m\mu\langle h,L_\rho w\rangle+O(m\sqrt{E_b+4}\sqrt\rho).
\]
In the complement, localizing the output after applying \(I-L_\rho\) gives the weight \(L_\tau(I-L_\rho)\). The filters commute with each other. No commutation with \(A\) is needed. In particular at critical energy with \(\rho=T^{-2}G^{-2}\),
\[
 H=-m\langle A^T K L_\tau K u,L_\tau(I-L_\rho)w\rangle
       +m\mu\langle h,L_\rho w\rangle
       -m\langle Y,(I-L_\rho)w\rangle-Z-E_v+O(T^{1/4}/G).
 \tag{1}
\]
A proved norm price or this exact smooth complementary scalar price suffices for the activity in (1). A price on just the sharp R264 complement or the whole terminal cannot be imported automatically. The true middle power, original warmed occupation, signed prefix and \(E_v\) all stay in this comparison. One can retain the larger-energy R264 rate for \(\rho\) when needed.

## The unperturbed binary mean is subcritical

Extend the genuine \(\Lambda\) by zero on the constants. For comparison only, \(Q=K+J\), with \(D_b\) the positive-root binary completion, and \(\Lambda_0=Q-2D_b+D_bQD_b\). Write \(P_-\) in this paragraph for the coordinate projection onto the negative \(D_b\) block. Then
\[
 \Lambda_0|_{P_-}=2(P_- Q P_-+I_-)=4P_-(\Pi_++J)P_-,
\]
where \(\Pi_+=(P+K)/2\) is the true plus spectral projection. The negative block excludes the root and contains \(v\). With \(L_\rho^0=\rho^2(\Lambda_0^2+\rho^2 I)^{-1}\), the vector \(z=L_\rho^0 v\) stays in that block. Since \(j\) belongs to the range of \(\Pi_++J\),
\[
 |\langle j,z\rangle|^2\le\|(\Pi_++J)z\|^2
 =\tfrac14\langle z,\Lambda_0 z\rangle\ll\rho\|v\|^2.
\]
On precisely that block \(h=-(1+\langle j,M_bj\rangle)j\) coordinatewise. Thus \(|m\mu\langle h,L_\rho^0 v\rangle|\ll m\mu\sqrt\rho\). This is \(O(1/G)\) at critical energy and the inner radius above. The same calculation works for the sharp binary inner projector and an upper bound \(\rho\) on its positive block. The genuine scalar may have a decision-scale contribution. The bound shows that all such contributions are in the weighted finite-rank change, and gives no right to substitute the binary projector.

## The exact low-dimensional correction

As checked in R264, \(\Delta=\Lambda-\Lambda_0\) is a real symmetric perturbation of rank \(r\le11\). Choose a real matrix \(X\) with orthonormal columns spanning its range, and \(B_\Delta=X^\mathsf{T}\Delta X\), invertible if \(r>0\). For \(z=i\rho\) set \(R_0=(\Lambda_0-z I)^{-1}\). Then the exact resolvent difference is
\[
 (\Lambda-z I)^{-1}-R_0
   =-R_0 X(B_\Delta^{-1}+X^\mathsf{T}R_0 X)^{-1}X^\mathsf{T}R_0.
\]
The small inverse exists because the imaginary part of \(X^\mathsf{T}R_0 X\) is strictly positive. In rank zero the correction vanishes. Since \(h\) is centered, the true full-space filter on \(v\) has the same tested value as its centered filter on \(Pv\). Taking \(\rho\) times the imaginary part now gives
\[
 m\mu\langle h,L_\rho w\rangle
 =-m\mu\rho\,\mathrm{Im}\left[
 h^\mathsf{T}R_0 X(B_\Delta^{-1}+X^\mathsf{T}R_0 X)^{-1}
       X^\mathsf{T}R_0 v\right]+O(m\mu\sqrt\rho).
 \tag{2}
\]
Here the transposes are the indicated bilinear contractions with real exterior vectors. This is a joint signed test of the true perturbation, not the sum of bounds for individually propagated marked and mean channels. The two unperturbed projected rows and the at-most-eleven-dimensional inverse use the same actual terminal signs. In particular a count estimate for the binary spectrum alone does not control the correction. A promising discriminator is a true prime upper bound for its joint contribution with the first term of (1), or a precise limitation of a proposed small-matrix estimate. In the R264 Walsh model the genuine inner eigenline has size \( |\lambda_*|\asymp T^{-3}\), so its smooth filter multiplier tends to one at this \(\rho\). The remaining genuine cell eigenvalues are bounded away from zero and receive \(O(\rho^2)\) weights. The signed mean on that eigenline is of order \(T^{1/4}\), while the unperturbed binary mean still has the small price just proved. Thus the same model prohibits reflection-uniform removal of the smooth correction at the original debit.
