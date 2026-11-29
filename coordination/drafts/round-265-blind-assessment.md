**R265 refutes the one-insertion approximation to the signed smooth terminal mean.** At the genuine prime \(p=181\), replacing only the small Woodbury inverse changes the full excess from \(+0.00200637\) to \(-0.51346399\). On the five-cell Walsh family, the same substitution loses \((c_\gamma+o(1))T^{1/4}\) along the whole sequence. The signed domination needed on growing genuine primes and the ordinary theta limit remain open.

### What carries over from R264

The original ledger is exact. With \(w=Pv\), \(\delta_b=x_{b+1}-x_b\), and \(m=d-1\),
\[
H=-m\langle\delta_b,w\rangle-Z-E_v,\qquad
Z=\frac{\eta d}{\sqrt n}\|v\|_1+
  \sum_{t\in I}\langle c_t,v\rangle+
  \langle x_l+|x_a|,v\rangle,\qquad
E_v=\langle x_b-x_l-m\delta_b,v\rangle .
\]
Thus the threshold charges \(d\) units, the warm sum contains all \(m\) activations, and the prefix and drift retain their signs. In particular, negative \(E_v\) **increases** the excess. At \(H=0\) the receiver vanishes. The first charged tail requires \(H=o(T^{1/4})\) for each fixed \(\eta>0\).

R264 also supplies the true terminal mark and bulk signs, the late speed \(\|\delta_b\|\le\|u\|\ll T^{-1/4}\), and the two expressions
\[
\delta_b=A^T u+Y_0+Y_{\rm bulk}
        =\tfrac12N^*Kf-\mu h,\qquad h=PMj.
\]
Here \(A^T\) is the actual \(T\)-th power. The self-adjoint pencil \(\Lambda=KN^2\), the estimate \(\|N^2A^T\|\ll T^{-1}\), the central binomial time cut, the binary sign blocks, and the rank bound \(\operatorname{rank}(\Lambda-\Lambda_0)\le11\) are inherited. So are the sharp two-radius reduction and the Walsh separation between the true low eigenvalue \(|\lambda_*|\asymp T^{-3}\) and the binary gap of order \(q^{-1}\). The rank bound controls count discrepancies by 11 on half-lines and 22 on bounded intervals, with the full-space constant zero included. It supplies no estimate for a weighted response.

### The full signed smooth response

R265 transfers the cut to \(L_t=k_t(\Lambda)\), \(k_t(x)=t^2/(x^2+t^2)\), with input weight \(\widehat L_t=KL_tK\). Its exact ledger is
\[
H=\mathcal A+M_{\rm true}+\mathcal Y-Z-E_v+e_{\rm out}+e_{\rm in},
\]
where
\[
\begin{aligned}
\mathcal A&=-m\langle A^T\widehat L_\tau u,L_\tau(I-L_\rho)w\rangle,\\
M_{\rm true}&=+m\mu\langle h,L_\rho w\rangle,\\
\mathcal Y&=-m\langle Y_0+Y_{\rm bulk},(I-L_\rho)w\rangle,\\
e_{\rm out}&=-m\langle A^Tu,(I-L_\rho)w\rangle-\mathcal A,\qquad
e_{\rm in}=-\tfrac m2\langle Kf,NL_\rho w\rangle .
\end{aligned}
\]
The smooth output annulus is the **product** \(L_\tau(I-L_\rho)\). The actual power stays between its two weights. At \(\tau=G/\sqrt T\), \(G=\log(2+T)\), the outer error is \(O(T^{1/4}/G)\). Replacing the power there by its actual central binomial sum of \(C^i\) discards probability at most \(2T^{-2}\) and costs a further \(O(T^{-5/4})\).

The smooth bounds \(\|NL_\rho\|\ll\sqrt\rho\) and \(\|L_\rho h\|\ll\rho^{1/4}\) give \(|e_{\rm in}|\ll m\sqrt{E_b+4}\sqrt\rho\). The following choices pay both this error and the entire outgoing pairing at \(\rho_0\) to \(O(T^{1/4}/G)\).

| Energy | \(\mu\) | \(\rho\) | \(\rho_0\) |
|---|---:|---:|---:|
| \(E_b\asymp\sqrt T\) | \(O(1)\) | \(T^{-2}G^{-2}\) | \(T^{-3}G^{-4}\) |
| \(\sqrt T\ll E_b\le8T\) | \(O(T^{1/8})\) | \(T^{-5/2}G^{-2}\) | \(T^{-7/2}G^{-4}\) |

Thus the asymptotic mean may use \(L_\rho-L_{\rho_0}\). The exact finite comparison uses \(L_\rho\). For \(E_b=o(\sqrt T)\), \(H\le\sqrt{E_b}\) already suffices.

A norm payment \(m\|Y\|=o(T^{1/4})\) covers either complementary test. A scalar payment covers only its stated receiver. R264’s sharp-complement payment therefore leaves the smooth \(\mathcal Y\) outstanding, and a whole-receiver payment alone cannot be redistributed. Each unpaid marked or bulk stream keeps its sign. The inner test uses the **true outgoing step** and already includes its inner activity. Honest empty visits erase the honest affine defect but allow other donors to switch. The signed prefix and \(O(1+G^2)\) static Abel cost persist. Visiting histories retain the second rectangle, temporal charges and signed affine correction under their original payment conditions.

### Binary baseline and finite-rank correction

The binary baseline uses the **uncentered** exterior \(v\). On its negative sign block, \(\Lambda_0=4P_-(\Pi_++J)P_-\). For \(z=k_\rho(\Lambda_0)v\), this gives \(|\langle j,z\rangle|^2\le\langle z,\Lambda_0z\rangle/4\ll\rho\). Since \(h\) restricts to \(-(1+\langle j,Mj\rangle)j\) there,
\[
|M_0|=m\mu|\langle h,k_\rho(\Lambda_0)v\rangle|
\ll m\mu\sqrt\rho .
\]
This is \(O(G^{-1})\) at critical energy and \(O(T^{-1/8}G^{-1})\) on the larger branch. On the genuine side \(h\perp j\), so the zero extension gives \(\langle h,k_\rho(\Lambda)v\rangle=\langle h,L_\rho Pv\rangle\).

Writing \(\Delta=XB_\Delta X^\mathsf T\), \(R_0=(\Lambda_0-i\rho I)^{-1}\), and \(W=B_\Delta^{-1}+X^\mathsf TR_0X\), the two means are
\[
\begin{aligned}
M_{\rm true}&=M_0-m\mu\rho\,\operatorname{Im}
 [h^\mathsf TR_0XW^{-1}X^\mathsf TR_0v],\\
M_1&=M_0-m\mu\rho\,\operatorname{Im}
 [h^\mathsf TR_0\Delta R_0v].
\end{aligned}
\]
The minus sign and the factor \(\rho\) follow from the resolvent identity and \(k_\rho(x)=\rho\,\operatorname{Im}(x-i\rho)^{-1}\). Both endpoint contractions use ordinary transpose. The adjoint enters the positivity identity \(\operatorname{Im}W=\rho X^\mathsf TR_0^*R_0X>0\). The shortcut retains the full \(\Delta\), including cross-channel entries, and replaces only \(W^{-1}\) by \(B_\Delta\). At rank zero both means equal \(M_0\).

In R265’s normalized coordinates the exact correction is \(-m\mu\,\operatorname{Im}[h^\mathsf TU(B+iI)^{-1}U^\mathsf Tv]\). The \(\sqrt\rho\) in each \(U\) absorbs the explicit \(\rho\). At critical energy, omitting \(|B|>T^{3/4}G\) costs \(O(T^{1/4}/G)\) by the isometry of \(U\). The remaining prime test compares the **sum** of the central annulus, this signed retained correction, and any unpaid \(\mathcal Y\) against \(Z+E_v+o(T^{1/4})\). The cutoff can retain every direction. The report gives no bound on their joint prime weights.

### What the examples establish

- **Finite genuine primes.** R264’s \(p=97,389\) rows at \(\eta=1/200\) give opposite signs for the sharp terminal mean. R265 tests a different substitution at the common \(\eta=119/1000\). At \(p=181\), \(\mathcal A=+0.05308630\), \(\mathcal Y=+0.01789325\), the two remainders are \(-0.04652286\) and \(+0.00280337\), and \(Z+E_v=0.01897576\). These reproduce the positive excess with \(M_{\rm true}=-0.00627793\) and the negative excess with \(M_1=-0.52174829\). At \(p=53\), the mean moves from \(-0.01404804\) to \(+0.31339367\), while the total excess stays positive. Thus the approximation error takes both signs, and only the \(181\) row reverses the full decision. The report describes outward enclosures checked against a direct solve, with reconstruction price below \(10^{-45}\). The examples were selected after exploration and give no eventual prime rate or activity payment.
- **Walsh model sequence.** R265 identifies an exact opposite binary pair \(\pm a_q\), \(a_q\asymp q^{-1}\). Evenness gives \(k_\rho[-a_q,a_q]=0\) exactly. The negative-eigenvalue line has zero input, and on the positive line \(|t^\mathsf T\Delta t|=O(a_q)\). Its weighted derivative is therefore \(O((\rho/a_q)^2)\). Including the other blocks gives \(|M_1|/T^{1/4}\ll q^{-1/6}G^{-4}\), whereas \(M_{\rm true}/T^{1/4}\to c_\gamma\). With the original drift and charges, the normalized excess changes from \(c_\gamma-c_\eta>0\) to \(-c_\eta<0\). This whole-sequence result refutes reflection-uniform control by one insertion even with norm-paid activity. It supplies neither a growing prime counterexample nor a failure theorem for higher finite orders.

The two reports establish these mathematical dependencies and describe a ranked future test. They do not establish precedence or actual launch timing.
