# R250 mixed boundary deficit at half regularization

At the half regularization \(\eta_0^2=\gamma^2/\delta\), one real mixed entry of the genuine hard boundary response measures the whole critical energy deficit. Its deficit is comparable to \(r^2E(1+E)\) throughout the actual endpoint range. The same energy test follows from either of two nonnegative scalar remainders of the frozen root Gram. Their prime-uniform smallness remains open. [R250 mission](../coordination/missions/round-250/mixed-boundary-deficit.md)

## Actual endpoint and centered identities

Use eligible primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and the true zero-floor stationary width \(t_*=\frac12\log(4T+1)\). Write
\[
 r=(4T+1)^{-1},\qquad \rho=1-r,\qquad
 \alpha=1+r,\qquad \kappa=1-r^2,\qquad
 \delta=\rho/\alpha,\qquad\gamma=1-\delta .
\]
All norms and inner products count coordinates. Let \(w=\delta Ku\) with \(u_i=|w_i|\) off the mark and \(u_0=\sqrt{w_0^2+4}\). Set \(E=\|w\|^2\), \(j=\mathbf1/\sqrt n\), \(P=I-jj^{\mathsf T}\), and \(g=\langle j,u\rangle/2\). The exact mass identity is \(1-g^2=rE/\rho^2\). The allowed Paley entry bound gives \(w_0=O(1)\) and \(g\gtrsim1\), uniformly over \(E=O(T)\). [R248 hard endpoint](gpt-hard-root-schur-reduction-248.md#hard-endpoint-identities)

The actual hard mask is \(D_0=w_0/u_0\) and \(D_i=\operatorname{sgn}w_i\) off the mark, with a consistent sign choice in \(\{+1,-1\}\) at bulk zeros. Put
\[
 q=Pe_0,\qquad v=PDj,\qquad \varepsilon=1-D_0^2=4/u_0^2,\qquad
 v_1=\sqrt\varepsilon\,q,\qquad V=[v_1,v].
\]
On the centered space \(K^2=I\), \(F=PDP\) has \(I-F^2=VV^{\mathsf T}\), and \(L=K-F\) is the frozen undamped pencil. Use \(A_\delta=K-\delta F\) for the genuine damping. The identities \(Du=w\), \(Dw=u-4e_0/u_0\), and \(Kw=\delta Pu\) give
\[
 L(Pu)=\frac{\gamma}{\delta}w+2gv,\qquad
 Lw=2v_1-\frac{\gamma}{\delta}Kw,\qquad
 A_\delta w=2\delta v_1 .                                             \tag{1}
\]
These formulas keep the actual row and sign mask unchanged.

## The exact mixed boundary entry

Order the two boundary coordinates as in R249, with the additional marked coordinate first and \(j\) second. Let \(B_{\mathcal C}=Q^{\mathsf T}\widetilde DQ\) be the boundary block of the extended hard involution. Its mixed entry is \(\sqrt\varepsilon/\sqrt n\). At
\[
 \eta_0^2=\frac{\gamma^2}{\delta}=\frac{4r^2}{\kappa},\qquad
 R=(L^2+\eta_0^2 I)^{-1},\qquad \mathcal J=V^{\mathsf T}RV,
\]
write \(C=C_{\eta_0}=B_{\mathcal C}+V^{\mathsf T}LRV\). This \(C\) is real symmetric. The signed boundary identity from R249 gives
\[
 I_2-C^2=\eta_0^2(I_2+\mathcal J)\mathcal J\succeq0.                    \tag{2}
\]
[R249 signed boundary identity](gpt-frozen-pair-boundary-identity-249.md#two-auxiliary-directions-and-positive-sector-reciprocity)

Use the first identity of (1) to replace \(v\), commute \(L\) with \(R\), then apply the second identity of (1):
\[
 \begin{aligned}
 2g\,v_1^{\mathsf T}LRv
 &=v_1^{\mathsf T}L^2R(Pu)-\frac{\gamma}{\delta}v_1^{\mathsf T}LRw\\
 &=v_1^{\mathsf T}Pu-2\frac{\gamma}{\delta}\mathcal J_{11}
   +\left[\left(\frac{\gamma}{\delta}\right)^2
       -\frac{\eta_0^2}{\delta}\right]v_1^{\mathsf T}RKw .
 \end{aligned}
\]
The bracket is zero at the prescribed \(\eta_0\). Also
\(v_1^{\mathsf T}Pu=\sqrt\varepsilon(u_0-2g/\sqrt n)=2-2g\sqrt\varepsilon/\sqrt n\), so the boundary entry of \(B_{\mathcal C}\) cancels the last mean contribution exactly. Thus
\[
 \boxed{\quad C_{12}=\frac1g
         \left(1-\frac{\gamma}{\delta}\mathcal J_{11}\right).\quad}     \tag{3}
\]

## Root correction and the full-range deficit

Expanding the two pencils on the centered space gives the positive update
\[
 A_\delta^2=\delta\bigl(L^2+\eta_0^2I+\gamma VV^{\mathsf T}\bigr),\qquad
 \mathcal H:=\delta V^{\mathsf T}A_\delta^{-2}V
       =\mathcal J(I_2+\gamma\mathcal J)^{-1}.
\]
For the second identity, multiply \(RV\) by \(R^{-1}+\gamma VV^{\mathsf T}\) and invert \(I_2+\gamma\mathcal J\). A linear dependence of the columns does not affect the identity. From \(A_\delta w=2\delta v_1\) one obtains
\[
 \mathcal H_{11}=\frac{E}{4\delta},\qquad
 \mathcal J_{11}-\frac{E}{4\delta}
       =\gamma\,\bigl[\mathcal J^2(I_2+\gamma\mathcal J)^{-1}\bigr]_{11}. \tag{4}
\]
The mean estimate \(\|A_\delta^{-1}v\|\lesssim\sqrt E\) gives \(\|\mathcal H\|\asymp E\). The R249 anticommutator bound \(\|\mathcal J\|\lesssim\eta_0^{-1}\) gives \(\gamma\|\mathcal J\|=O(1)\). Thus \(\mathcal J\) and \(\mathcal H\) are comparable as positive matrices, and \(\|\mathcal J\|\asymp\mathcal J_{11}\asymp E\). In particular, the right side of (4) lies between fixed positive multiples of \(\gamma E^2\). Indeed the entry of \(\mathcal J^2\) in that direction is \(\mathcal J_{11}^2+\mathcal J_{12}^2\), and \((I_2+\gamma\mathcal J)^{-1}\) is between fixed positive multiples of the identity and the identity. This gives the comparison through the full energy range. [R248 actual mean estimate](gpt-hard-root-schur-reduction-248.md#conditioning-and-a-positive-variational-formula) · [R249 anticommutator and update bounds](gpt-frozen-pair-boundary-identity-249.md#positive-update-at-the-genuine-hard-endpoint)

The factor from the known mass satisfies
\[
 \frac{\gamma}{\delta}\frac{E}{4\delta}-(1-g)
 =\frac{rE}{\rho^2}\left(\frac{\alpha}{2}-\frac1{1+g}\right)
 =\frac{r^2 E}{2\rho^2}-\frac{r^2E^2}{2\rho^4(1+g)^2}.
\]
Inserting (4) into (3) yields the exact scale expansion
\[
 \frac{g(1-C_{12})}{r^2}
 = \frac{4}{\kappa}\bigl[\mathcal J^2(I_2+\gamma\mathcal J)^{-1}\bigr]_{11}
   +\frac{E}{2\rho^2}-\frac{E^2}{2\rho^4(1+g)^2}.                     \tag{5}
\]
In particular \(1-C_{12}\lesssim r^2 E(1+E)\). For the lower estimate, (2) gives \(|C_{12}|\le1\) and
\[
 \eta_0^2\operatorname{tr}\bigl((I_2+\mathcal J)\mathcal J\bigr)
 =\operatorname{tr}(I_2-C^2)
 \le 2-2C_{12}^2
 \le 4(1-C_{12}).
\]
Since \(\eta_0\asymp r\) and \(\|\mathcal J\|\asymp E\), the left side is comparable to \(r^2 E(1+E)\). We conclude
\[
 \boxed{\quad 1-C_{12}\asymp r^2 E(1+E).\quad}                        \tag{6}
\]
Both constants are prime-uniform. The proof uses the trace and does not require any quantitative comparison of eigenbasis orientations.

For additional precision when \(rE=o(1)\), (4) and \(\delta=1+O(r)\) give \(\mathcal J_{11}=E/4+O(rE(1+E))\). Replacing \((I_2+\gamma\mathcal J)^{-1}\) by \(I_2\) in (5) costs \(O(rE^3)\) inside its bracket. Expanding the bounded coefficients with \(g=1+O(rE)\) then gives
\[
 1-C_{12}
 =r^2\left[\frac{E}{2}+\frac{E^2}{8}+4\mathcal J_{12}^2
             +O\bigl(rE(1+E)^2\bigr)\right].                         \tag{7}
\]
The first nontrivial orders from both canonical terms in (5) have thus been retained.

## Critical scalar conditions

Equation (3) rewrites the signed deficit as
\[
 \frac{\gamma}{\delta}
     \left(\mathcal J_{11}-\frac{\delta(1-g)}{\gamma}\right)
       =g(1-C_{12}).
\]
Consequently this first scalar remainder is nonnegative and comparable to \(r E(1+E)\). The positive update remainder \(\mathcal J_{11}-E/(4\delta)\) in (4) is nonnegative and comparable to \(rE^2\). Since \(r\asymp T^{-1}\), all the following conditions through eligible primes are equivalent:
\[
 \begin{aligned}
 E&=o(\sqrt T),\\
 1-\left[\frac{\sqrt\varepsilon}{\sqrt n}+
      \sqrt\varepsilon\langle q,L(L^2+\eta_0^2 I)^{-1}v\rangle\right]
       &=o(r),\\
 \mathcal J_{11}-\frac{\delta(1-g)}{\gamma}&=o(1),\\
 \mathcal J_{11}-\frac{E}{4\delta}&=o(1).
 \end{aligned}
\]
The second line is the actual signed comparison in the shared candidate. The other two lines isolate the precise positive-root differences that an arithmetic estimate could control. Positivity alone gives the nonnegative lower bounds for those differences.

Any of these bounds gives the original fixed-threshold credited squared tail \(o(n^{7/6})\) by the R248 transfer through R227 and R220 D2. This uses the actual window \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), the original orbit floor \(1/T\), and every fixed positive threshold. The prime-uniform comparison remains open. The proof uses no numerical evidence or ordered nonzero-frequency Jacobi pairing. [First-tail transfer](gpt-hard-root-schur-reduction-248.md#positive-base-and-exact-correction)
