# The marked criterion as a positive spectral band of the negative-mask compression

Prospective continuation pending independent review. The signed total-tail comparison and its original debit are unchanged. This note combines the [R267 marked-mean calculation](../../research/gpt-signed-schur-annulus-267.md) with the positive form in [the marked root draft](round-267-marked-root-observability.md). It gives an equivalent form of the proposed sufficient marked-mean condition; it supplies no uniform prime bound.

Work in the critical branch with \(G=\log(2+T)\), \(\rho=T^{-2}G^{-2}\), \(t=\rho/4\), and assume \(s=|\alpha_\rho|\ge cT^{-1/6}\) as in R267. Retain the actual negative terminal coordinate projection \(P_N\), the full plus projection \(\mathcal Q_+=(I+Q)/2\), and the positive semidefinite operator \(F=\mathcal Q_+P_N\mathcal Q_+\) on the plus space. Set
\[
 w_0=\mathcal Q_+e_0,\quad V=-it(F-itI)^{-1},\quad
 \alpha_\rho=j^{\mathsf T}Vj,\quad \omega=j^{\mathsf T}Vw_0,\quad
 z=w_0-\frac{\omega}{\alpha_\rho}j .
\]
Use \(r=q^{\mathsf T}R_cq\) and \(X=\sqrt\rho|r|\) as in R267, and write \(\psi(X)=X/(1+X^2)\). All object definitions refer to the genuine terminal mask. In particular \(z\) is a complex vector, and its positive spectral measure \(\sigma_z\) for \(F\) uses the Hermitian pairing.

The previous draft gives \(\rho r=i\overline{z^*Vz}+O(\rho/s^2)\). Writing \(H_0=t^2(F^2+t^2I)^{-1}\) and \(J_0=tF(F^2+t^2I)^{-1}\) yields
\[
 -\operatorname{Re}r=\frac14\int\frac{\lambda}{\lambda^2+t^2}\,d\sigma_z(\lambda)
             +O(s^{-2}),\qquad
 z^*H_0z\le \rho |r|+C\rho/s^2,\qquad \|z\|^2\ll s^{-1}.
 \tag{1}
\]
For the last bound use \(|\omega|^2\ll s\), which follows from \(V^*V=H_0\). This identifies the same signed real resolvent observable with a nonnegative moment up to a priced term.

Choose
\[
 \ell_-=sT^{-5/2}G^{-2},\qquad
 \ell_+=T^{-1/2}/(s^2G),\qquad
 \mathcal P_{\rm mid}
    =\int_{\ell_-<\lambda<\ell_+}
         \frac{\lambda}{\lambda^2+t^2}\,d\sigma_z(\lambda).
\]
The interval lies in \((0,1)\) for large \(T\). The upper tail of the moment, after multiplication by \(\psi(X)^2\le1\), is \(O(1/(s\ell_+))=O(s\sqrt T\,G)\) by the last part of (1). The low tail, including any exact zero atom, obeys
\[
 \begin{split}
  \psi(X)^2\int_{\lambda\le\ell_-}
             \frac{\lambda}{\lambda^2+t^2}\,d\sigma_z(\lambda)
   &\le \psi(X)^2\frac{\ell_-}{t^2}\,z^*H_0z\\
   &\ll \frac{\ell_-}{\rho^{3/2}}\frac{X^3}{(1+X^2)^2}
             +\frac{\ell_-}{\rho s^2}
     \ll s\sqrt T\,G .
 \end{split}
\]
For the last step \(\ell_-/(\rho s^2)=T^{-1/2}/s\), while \(s\ge cT^{-1/6}\). The assumed bound also gives \(s^{-2}\ll_c s\sqrt T\). Thus the errors in (1), and replacing its complete moment by the displayed middle band, are \(O_c(s\sqrt T\,G)\) after multiplying by \(\psi(X)^2\). The positive part is 1-Lipschitz, so
\[
 \psi(X)^2[-\operatorname{Re}r]_+
       =\frac14\psi(X)^2\mathcal P_{\rm mid}
                   +O_c(s\sqrt T\,G).
 \tag{2}
\]
The R267 prices of the two complementary signed spectral bands in \(L_cQL_c\) apply to the same left side in (2). Consequently the marked moment requirement in its (15) is equivalent to
\[
 \psi(X)^2\mathcal P_{\rm mid}=o(s\sqrt T\,G^2).
\]
The full \(r\) remains in \(X\), and \(z\) uses the uncut \(V\). This form places the remaining requirement on a positive compression of the actual negative coordinate mask to the plus Fourier subspace. A uniform proof of this moment, or the same mean payment via a different form, only removes \(\mathcal M\). The joint comparison still needs the genuine central annulus and matching signed activity at the original \(Z+E_v\).

The same band can be evaluated directly on the negative coordinates. Let \(C_N=P_N\mathcal Q_+P_N\) on \(N\) and let \(E_{\rm mid}\) be its spectral projector on \((\ell_-,\ell_+)\). The nonzero singular values of \(P_N\mathcal Q_+\) identify the spectral measures of \(C_N\) and \(F\) under this map, with the weight \(\lambda\) on the \(C_N\) side. Equivalently, \(P_Nh(F)=h(C_N)P_N\) on the plus space. It follows that
\[
 \mathcal P_{\rm mid}
     =\big\|E_{\rm mid}(C_N-itI_N)^{-1}P_N z\big\|^2,
 \qquad
 P_N z=\tfrac12 P_NKe_0+
               \left(\frac1{2\sqrt n}-\frac{\omega}{\alpha_\rho}\right)P_Nj .
\]
The last identity expands \(\mathcal Q_+e_0\) and uses the positive binary mark. This leaves two explicit right-hand vectors in a positive coordinate compression of the Paley convolution. Their difference must use the actual complex \(\omega/\alpha_\rho\), including its phase.
