# Mixed dissipation at the boundary of the full marked comparison

Use the genuine decision class and full marked reassembly on the original cross-floor chord \(L_s=(I+KD_s)/2\). Let \(a=a_0\), \(m=b-q\), \(F\) be the original marked response driven before \(m\), and \(r_s=\phi^0(x_s)-D_s x_s\) the exact cold affine residual. Keep the two original lag blocks and the full price. This draft identifies loss information across the prefix–interior boundary using the full signed sum. It awaits independent review. [Full marked reassembly](round-296-full-marked-adjoint-reassembly.md) · [Audited affine intercept and backward loss](../../research/gpt-independent-audit-289.md)

## The omitted bulk drive has bounded forward dissipation

Put \(H_s=I-D_s^2\), \(J=j_*j_*^*\), and define the three forward loss observations of a vector \(u\) by
\[
 \mathcal D_s u=\left((I-L_s)u,\ 2^{-1/2}\sqrt{H_s}\,u,\
                                      2^{-1/2}JD_su\right).
\]
The midpoint identity and \(K^2=I-J\) give \(\|\mathcal D_su\|^2=\|u\|^2-\|L_su\|^2\). The corresponding bilinear identity follows by polarization.

For a drive \(K r/2\), with \(r=H_s^{1/2}v\), use the exact equality
\[
 \langle L_su,Kr\rangle
  =\langle (I-L_s)u,Kr\rangle+\langle D_su,r\rangle-\langle JD_su,r\rangle .
\]
The three terms are bounded by \(O(\|\mathcal D_su\|\|v\|)\). Expanding \(\|L_su+Kr/2\|^2\) and completing the square gives, with a numerical constant,
\[
 \|L_su+Kr/2\|^2+\tfrac12\|\mathcal D_su\|^2\le\|u\|^2+O(\|v\|^2).
\]
The true error \(E_s=x_s-F_s\) starts at zero and has exactly this recurrence before \(m\), with \(r=r_s\mathbf1_{i\ne0}\). At a zero loss the residual is zero and the quotient is taken as zero. The audited weighted bound is \(\sum_{s<m,i\ne0}r_s(i)^2/H_s(i)=O(1)\). Thus
\[
 \sup_{s\le m}\|E_s\|^2+\sum_{s<m}\|\mathcal D_s E_s\|^2
              +\sum_{s<m}\|E_{s+1}-E_s\|^2=O(1).                       \tag{1}
\]
For the last term use \(E_{s+1}-E_s=-(I-L_s)E_s+K r_s\mathbf1_{i\ne0}/2\) and the same squared input bound. This improves the pointwise state estimate for pairings against a dissipative trajectory. It also applies separately to any subcollection of the three observation coordinates.

For the actual warm–cold difference the input is \(K\rho_s/2\) instead, where \(\rho_s\) is the audited floor residual with \(\sum_{s,i}\rho_s(i)^2/H_s(i)=O(1)\). The same argument gives \(\sum_s\|\mathcal D_s(y_s-x_s)\|^2=O(1)\). One can therefore use either true orbit, at each chosen observation coordinate of a mixed loss against a bounded homogeneous probe, with total absolute error \(O_M(1)\). This assertion concerns the loss observations of the states on the original fixed chord.

## A single boundary term keeps the cancellation

Fold the bare late tests back homogeneously to \(m\) with
\[
 w^0=P_{b,m}^*N_bl_D-\mathbb E_{j\in B_h}P_{b-j,m}^*\xi,\qquad
 u=\xi-N_a l_B,\qquad \xi=Q_-^0(a_{\rm mask}Kt).
\]
Here \(a_{\rm mask}\) is the original donor mask, distinct from the time \(a\). There is no forced step after \(m\). Moving the early bare lag tests at \(a-j\) to \(a\) costs \(O(1+\sqrt q)\), using (1) and the original zero-start lag bound for \(x\). Add the original bounded price comparison \(j^m_i=v_i\min(1,(\theta+\beta_i)/[-F_m(i)])\) where \(F_m(i)<0\), zero where \(F_m(i)>0\), and \(v_i\) at zero on \(S\). Write \(w=w^0+j^m\), and let \(L_m=\Theta+V+\langle F_m,j^m\rangle\) be the actual shortage. Then
\[
D_{\rm full}=\langle u,F_a\rangle+\langle w,F_m\rangle-L_m
                  +O_M(1+N/\sqrt G).
\]
The intercept and both endpoint prices remain the originals. In this formula \(L_m=O_\varepsilon(N/G^2+N^{-1})\), and \(\|u\|+\|w\|=O_M(1)\). [Original price comparison at \(m\)](../../research/gpt-independent-audit-294.md#what-moves-to-m-and-what-pays-for-the-suffix)

Let \(P=P_{m,a}\), \(p_s=P_{s,a}F_a\), and \(Z_s=F_s-p_s\) on \([a,m]\). Put \(u_s=P_{s,a}u\), and \(\mathsf E(v,z)=\langle v,(I-P^*P)z\rangle\). By telescoping the bilinear loss,
\[
 \mathsf E(F_a,u)=\sum_{s=a}^{m-1}\langle\mathcal D_s p_s,\mathcal D_s u_s\rangle .
\]
Consequently the combined comparison has the representation
\[
 \boxed{\displaystyle
 D_{\rm full}=
   \langle Z_m,w\rangle+\langle p_m,w+Pu\rangle+
   \mathsf E(F_a,u)-L_m+O_M(1+N/\sqrt G).}                               \tag{2}
\]
In particular the propagated early probe appears with the **plus** sign in the terminal mismatch \(w+Pu\). The mixed term is signed, and is bounded in magnitude by \(\sqrt{\mathsf E(F_a,F_a)\mathsf E(u,u)}\). If both this bound and the terminal mismatch are too large, the signs in (2) remain available for the comparison. One can also discard the part of \(\mathsf E(F_a,u)\) from the spectral subspace of \(I-P^*P\) in \([0,\gamma)\) at cost \(O_M(\gamma N)\), since the restriction of the operator to that subspace has norm at most \(\gamma\).

## The cold contribution has no decision-size bulk diagonal loss

Use \(p_s=x_s-Z_s-E_s\) in the mixed term. Equation (1) and the homogeneous squared loss of \(u_s\) bound the total \(E_s\) term by \(O_M(1)\), even after taking absolute work on arbitrary selected observation coordinates. The remaining decomposition is
\[
 \mathsf E(F_a,u)
 =\sum_{s=a}^{m-1}\langle \mathcal D_s x_s,\mathcal D_s u_s\rangle
  -\sum_{s=a}^{m-1}\langle \mathcal D_s Z_s,\mathcal D_s u_s\rangle
  +O_M(1).
\]
On the bulk, with \(\phi_s^0=\phi^0(x_s)\), \(\phi_s^w=\phi^w(y_s)\), and the audited cross-floor deficit \(\delta^{\rm cw}_{si}\ge0\), one has
\[
 H_s(i)(\phi_s^0(i)+\phi_s^w(i))^2=4/(nT)+\delta^{\rm cw}_{si}.
\]
Since \(|x_s(i)|\le\phi_s^0(i)+\phi_s^w(i)\) and the deficit has bounded full sum, \(\sum_{s,i\ne0} H_s(i)|x_s(i)|^2=O(1)\). Thus the bulk part of the **cold** diagonal-loss pairing costs \(O_M(1)\). This does not discard the interior response's diagonal loss.

In the other two cold observations use
\((I-L_s)x_s=\alpha_s q_0+K(r_s\mathbf1_{i\ne0})/2-(x_{s+1}-x_s)\)
and \(J D_s x_s=J\phi_s^0-Jr_s\). The bulk \(r_s\) has squared norm \(O(1)\) over time. The projected mark term in \(Jr_s\) has squared norm \(O(T/n)\) because \(\alpha_s\) is bounded. Thus, writing \(\mu_s=j_*^*\phi_s^0/2\), the cold mixed loss reduces, up to \(O_M(1)\), to
\[
\sum_{s=a}^{m-1}
\left[
\langle \alpha_s q_0-(x_{s+1}-x_s),(I-L_s)u_s\rangle
+\tfrac12 H_s(0)x_s(0)u_s(0)
+\mu_s\langle j_*,D_su_s\rangle
\right].                                                             \tag{3}
\]
This uses the actual signed increment, mark and mean. It leaves the full interior response loss and the terminal mismatch in (2). The new forward bound removes bulk-affine errors at the loss level, instead of summing pointwise errors over a growing horizon. The first gate still needs a signed upper bound for the remaining combined terms.

## Finite replay

On the genuine \(p=181\) full marked fixture with illustrative lag two, the 1024-bit Arb replay checks the weighted forward inequality at each actual step through \(m\) and the exact bilinear telescope. The bulk affine input has weighted squared norm about \(1.43823054\) and the induced error has summed forward loss about \(0.02046534\). The signed mixed prefix loss is about \(0.03512789\). The bulk-error term removed from it is nonzero, about \(-0.00127810\) in the mixed loss of \(E_s\) itself, and the signed cold terms paid in (3) total about \(-0.00426593\). The exact identities retain these finite terms and the original early lag restoration. Their error enclosures have absolute size below \(10^{-50}\). [Replay script](round-296-full-marked-mixed-boundary-loss-check.py)
