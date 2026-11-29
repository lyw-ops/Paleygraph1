**R263 gives a new conditional bound for the entire marked activity and an unconditional saving for one marked coefficient on genuine primes. The homogeneous comparison against the full signed debit remains open.** R262 already had the forward ledger, the signed root and mean forcing, and the critical-energy Walsh obstruction. R263 identifies exactly how that forcing transfers to the true smooth-root tangent. One sentence following its equation (1) needs a qualification about the homogeneous term.

### The inherited ledger

At fixed \(\eta>0\), the comparison keeps \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(l=a+1\), \(b=4T\), \(d=b-a\), and \(m=d-1\). Both genuine orbits start at zero. Both have root weight one, and their bulk weights are zero for cold \(x\) and \(1/(nT)\) for warm \(z\). The hinge excludes the root and uses the original counting norm. With \(I=\{l,\ldots,b-1\}\), the support identity gives
\[
 H=-\langle x_b,v\rangle-\langle |x_a|,v\rangle-D-C_v
   =-m\langle\delta_b,v\rangle-Z-E_v .
\]
Here \(D=(\eta d/\sqrt n)\|v\|_1\) retains all \(d\) threshold units, \(C_v=\sum_{t\in I}\langle c_t,v\rangle\) retains all \(m\) warm occupations, and \(Z=D+C_v+\langle x_l+|x_a|,v\rangle\) retains the signed prefix. The displacement ends at \(x_b\), while \(\delta_b=x_{b+1}-x_b\) requires the outgoing cold update. The identity holds on every visit history, including \(H=0\) with \(v=0\).

The sign of \(E_v=\langle x_b-x_l-m\delta_b,v\rangle\) matters at the original decision scale \(T^{1/4}\). Negative drift increases the hinge. If \((E_v)_-=o(T^{1/4})\), dropping \(E_v\) gives a sufficient upper target whose failure alone establishes no violation. Two-sided \(|E_v|=o(T^{1/4})\) gives equivalence.

### What the centered freeze changes

R262 already used the terminal smooth slope \(M(0)=x_b(0)/\gamma_b\), the terminal bulk signs, and the residual \(r_t=(\phi_t-\phi_b-M(x_t-x_b))/2\), with \(r_b=0\). Its plus-root binary completion \(B=(I+(K+J)D_b)/2\) propagated the two signed forces and the activity. R263 instead iterates the actual tangent \(A=(I+KM)/2\) on the centered space \(P\mathbb R^n\), where \(P=I-J\). There \(C=KM\) is a contraction and \(A=(I+C)/2\). For \(F=A-B\),
\[
 F\delta_t=\tfrac12(M(0)-1)\delta_t(0)k-\tfrac12JD_b\delta_t .
\]
These are the inherited root and mean inputs. Their contribution to the score is **\(-m\) times the pairing of their propagated sum with \(v\)**. The positive root and mean losses in the lag identity supply no sign for this sum.

For \(s=b-L\), \(h=b-1-t\), write \(Y_U=\sum_{t=s}^{b-1}U^hK\Delta r_t\). The two endpoint recurrences give the exact relation
\[
 \sum_{t=s}^{b-1}B^hF\delta_t
 =(A^L-B^L)\delta_s+Y_A-Y_B .
\]
Thus adding \(Y_B\) to the joint response gives **\((A^L-B^L)\delta_s+Y_A\)**. Only the activity difference becomes \(Y_A\) by that addition. Restoring \(B^L\delta_s\) gives the complete centered endpoint \(A^L\delta_s+Y_A=\delta_b\). The exponent-zero difference vanishes, although the last activity itself can survive. For either propagator its Abel form starts with \(-U^{L-1}Kr_s\), has zero right endpoint, and at \(L=1\) equals \(-Kr_s\).

R263 also makes the cumulative displacement explicit. With \(\varepsilon_b=2/\gamma_b\), \(\xi_s=\delta_s-Kr_s=(A-I)x_s+\varepsilon_b k\), \(S_L=\sum_{j<L}A^j\), and \(W_s=\sum_{t=s}^{b-1}A^hKr_t\),
\[
 x_b-x_s=S_L\xi_s+W_s,\qquad
 \delta_b=A^L\xi_s+(A-I)W_s .
\]
For \(s=3T,L=T\), their difference after multiplying the endpoint by \(L\) gives only the late drift. Recovering \(E_v\) also requires \(x_s-x_l-(m-L)\delta_b\) before pairing. At \(s=l,L=m\) the full state ledger is
\[
 H+D+C_v+\langle A^m x_l+|x_a|+\varepsilon_b S_mk+W_l,v\rangle=0.
\]
A late estimate on \(W_{3T}\) therefore leaves an earlier displacement to account for.

### New marked-activity bounds

The substantive gain comes from the true smooth-root defect. With \(j=\mathbf1/\sqrt n\) and \(w\) centered,
\[
 \|w\|^2-\|C^*w\|^2
 =\varepsilon_b^2|\langle k,w\rangle|^2+|\langle KMj,w\rangle|^2,
 \qquad C^*w=PMKw .
\]
Telescoping along powers of \(C^*\) and using duality gives
\(\|\varepsilon_b\sum_j f_j C^jk\|\le\|f\|_2\). This controls inputs in the marked column. For the full endpoint marked activity \(Y_0=\sum A^hk\,\Delta r_t(0)\), put \(u_t=\operatorname{arsinh}(x_t(0)/2)\) and \(U_s=\max_{s\le t\le b}|u_t-u_b|\). The identity \(r_t(0)/\varepsilon_b=\cosh(u_t-u_b)-1\) makes the binomial expansion of \(A^h\) effective. Summation by parts includes the left-block endpoint, and the variation of \(2^{-h}\binom hj\) in \(h\), including its terminal drop to zero, is \(O((j+1)^{-1/2})\). Squaring and summing yields
\[
 \|Y_0\|\ll\sqrt{\log(2+L)}\,(\cosh U_s-1).
\]
At \(L=T\), this pays \(m\|Y_0\|=o(T^{1/4})\) if \(U_s=o(T^{-3/8}\log(2+T)^{-1/4})\). The same condition on the raw height excursion \(R_s\) suffices since \(U_s\le R_s/2\). This includes \(R_s=O(T^{-1/2})\) and requires no bound on the number of oscillations. The actual coefficient condition \(\|f\|_2=o(T^{-3/4})\) also suffices.

The forward-loss argument overlaps with R261’s consecutive-lag identity. Its new use is the exact weighting
\[
 2|\Delta r_t(0)/\varepsilon_b|^2
 =\sinh^2\!\left((u_{t+1}+u_t)/2-u_b\right)\ell_t .
\]
A sum of these weighted losses of order \(o(T^{-3/2})\) pays the endpoint stream. With the inherited late speed, \(R_s=o(T^{-1/2})\) suffices by this route, already improving the draft’s \(o(T^{-1/2}/\log^2(2+T))\) radius. Alternatively \(Q_s=\sum\ell_t=o(T^{-5/4})\) suffices because \(U_s^2\le LQ_s/2\) and then \(\|Y_0\|\ll\sqrt L\,Q_s\). The inherited speed gives only \(Q_s=O(T^{-1/2})\). For the **unmultiplied** marked displacement \(W_s^0\), the bound is \(\sqrt{2L}(\cosh U_s-1)\), so \(U_s=o(T^{-1/8})\) suffices at \(L\asymp T\). That radius prices a different quantity.

The unconditional prime saving is narrower. The \(j=0\) coefficient, including its last step, has multiplied absolute pairing \(O_\eta(T^{-1/2}\sqrt{E_b})\) by late speed, the prime column bound and \(D\le\sqrt{E_b}\). This is \(O_\eta(T^{-1/4})\) at critical energy and \(O_\eta(1)\) throughout \(E_b\le8T\). It is subcritical on every visit history. The \(j\ge1\) coefficients and the bulk stream still require payment.

### The remaining test and the evidence

For every prime and history, with \(V_A=-m\langle A^L\delta_s,v\rangle\), the exact test is
\[
 [V_A-m\langle Y_0+Y_{\rm bulk},v\rangle-Z-E_v]_+=H.
\]
R262’s whole-orbit variation premise \(\sum\|\Delta r_t\|=o(T^{-3/4})\) pays both activities. R263 also permits that rate on the bulk alone together with a marked price. On the original premise the joint binary forcing score equals \(V_A-V_{\rm slow}+o(T^{1/4})\), using R262’s \(O(T^{-1/4})\) complementary homogeneous arc bound. On the enlarged class the simplification applies to the joint forcing **together with** binary activity. A centered marked price gives no separate estimate for the binary activity differences. R262’s fixed-space cancellation and inner-arc bound concern the tested actual outgoing velocity under the plus-root completion. They give no corresponding orthogonal truncation of \(A^T\).

On a paid class at \(L=T\), the new discriminator is \(V_A\le Z+E_v+o(T^{1/4})\). Restricting its binomial average of the signed \(\langle C^j\delta_{3T},v\rangle\) to \(|j-T/2|\le\sqrt{T\log T}\) costs \(O(T^{-5/4})\) after multiplication by \(m\). The remaining signed average still needs a prime estimate. The older rooted resolvent measures one frozen map on \(k\) and does not bound that average on the actual \(\delta_{3T}\).

Honest empty visits mean \(x_t(i)\le0\) on every charged receiver row, with minus at exact bulk zeros in even atoms. Donors elsewhere can switch. Global terminal-sign agreement on the late bulk kills \(Y_{\rm bulk}\); empty receiver visits alone do not. For the empty-visit adjoint interpretation the actual signed prefix \(B^c(v)\) remains, the honest affine defect vanishes, and static Abel costs are \(O(1+\log^2(2+T))\). The primal identity also covers visiting primes. Their adjoint comparison retains the second rectangle, temporal costs and signed affine correction under the original payment hypotheses.

| Evidence | What the two reports establish |
|---|---|
| Finite genuine primes | R262’s selected \(97,149\) checks reverse the outgoing comparison in opposite directions, with a drift-restored sign failure at \(149\). In R263’s reported enclosures, at \(389\) the signed power difference is \(-0.0126812\) and the joint forcing is \(+0.0144607\). At \(53\), deleting centered activity gives \(-0.0056853\) against the full debit while \(H=+0.0088083\). At \(13\), late bulk agreement coexists with a nonzero marked propagator difference. The \(5\) row is zero. All four R263 receivers have zero strict visits. These checks distinguish exact replacements at finite size and establish no little-oh failure. |
| Growing reflection | The inherited dyadic Walsh model has fixed late bulk signs, paid variation, \(E_b/\sqrt T\to8\sqrt2(\sqrt2-1)^2\), and \(E_v=o(T^{1/4})\). Consequently the centered excess tends to \(c_\gamma-c_\eta>0\) after normalization on the **whole model sequence**, where \(\gamma=\sqrt2-1\) and \(c_u=4\,2^{-1/4}u\). The lower bound \(c_\gamma-o(1)\) for the normalized power-difference score uses the **oscillating subsequence** and the inherited binary slow-plane calculation. This obstructs a proof from contraction and small activity alone. It supplies no genuine-prime or square-Paley sequence. |
| Prime-uniform conclusion | \(H\le\sqrt{E_b}\) settles \(E_b=o(\sqrt T)\). Both \(E_b\asymp\sqrt T\) and \(E_b/\sqrt T\to\infty\) through \(E_b\le8T\) remain unresolved. At fixed \(\eta\), a positive normalized limsup in an equivalent, fully paid comparison along qualifying primes would violate the first tail there. Neither report establishes such a sequence or a uniform upper bound in either branch. The ordinary Lovász theta limit remains open. |

This comparison establishes mathematical dependence and overlap relative to R262. The two reports do not establish actual launch timing or who previously recognized any of the arguments.
