# A joint cold–warm receiver Gram and its physical least-squares bound

Use the genuine R294 decision class, with both actual zero-start orbits, the original receiver \(v=g/H\), \(H\ge\varepsilon N\), both original lag windows and complete price. Write \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(q=\lfloor a/G\rfloor\), and \(\ell=b-a\). Take the qualifying-prime limsup at each sufficiently large fixed \(M\) before the outer limit. This calculation strengthens the necessary receiver test using the two physical floors. It awaits independent review. [Original joint comparison](../../research/gpt-independent-audit-294.md) · [Cold base-scale receiver mass](round-295-joint-cold-receiver-base-gram-mass.md)

Write \(z^0=x\), \(z^1=y\) for the genuine cold and warm trajectories. Their unit mark is the same and their respective bulk activation weights are \(0,1/(nT)\). Use the original negative Fourier projection \(Q=Q_-^0\) and the persistent negative set \(Z=\{i\ne0:x_t(i)\le0\text{ for every } a<t<b\}\), which contains the original receiver support. As before \(\mathcal U_Z\) is the subspace of negative Fourier vectors supported in \(Z\), with projector \(P_Z^-\).

## The four physical lag secants give one larger positive mask

For \(r,t\in\{0,1\}\) and aligned start \(s\), put \(u_s^{rt}=z^t_{s+\ell}-z^r_s\), \(v_s^{rt}=u_{s+1}^{rt}-u_s^{rt}\). Write \(D_s^{rt}\) for the physical chord with diagonal \((z^t_{s+\ell}+z^r_s)/(\phi^t(z^t_{s+\ell})+\phi^r(z^r_s))\), assigning minus when both activations vanish. The exact numerator identity gives
\[
 2 v_s^{rt}=K(D_s^{rt}u_s^{rt}+\rho_s^{rt})-u_s^{rt},\qquad
 \rho_s^{rt}(i)=\frac{4(w_i^t-w_i^r)}{\phi^t_i(z^t_{s+\ell})+\phi^r_i(z^r_s)},                 \tag{1}
\]
with zero residual at a double zero. Here \(w_i^r\) is the weight at site \(i\) in floor \(r\). Then \(\|D_s^{rt}\|\le1\), \(\rho_s^{rt}(0)=0\), and \(\|\rho_s^{rt}\|\le2/\sqrt T\) since a changed bulk floor has an activation of at least \(2/\sqrt{nT}\). This is exactly the original physical chord, including its separate floor forcing. [Physical chord identity](../../research/gpt-signed-receiver-defect-289.md)

For any of the actual start windows below, \(\|u_s^{rt}\|=O(N)\) and \(\|u_s^{rt}-u_s^{00}\|=O(1)\). The latter follows from the genuine same-start floor comparison through \(b\). The endpoint bound follows from the cold terminal norm, early zero-start growth and the zero-start lag inequality. Let \(d_s^{rt}=\|u_s^{rt}\|^2-\|u_{s+1}^{rt}\|^2\). The midpoint identity for (1) gives \(d_s^{rt}\ge\|v_s^{rt}\|^2-O(N^{-1})\), since the added floor residual has norm \(O(T^{-1/2})\) and the lag state has norm \(O(N)\). Thus \(-\langle u_s^{rt},v_s^{rt}\rangle\le d_s^{rt}+O(N^{-1})\).

On the centered space, the same symmetrization as the cold sign Gram gives the sum of the two **soft sign** energies as
\[
 -\langle u_s^{rt},v_s^{rt}\rangle+\tfrac12\langle Ku_s^{rt},\rho_s^{rt}\rangle .                \tag{2}
\]
Indeed \((K-P_0D_s^{rt}P_0)u_s^{rt}=-2Kv_s^{rt}+P_0\rho_s^{rt}\), where \(P_0\) centers the field, and the two soft sign Grams are \(Q_+^0(I-D_s^{rt})Q_+^0/2\) and \(Q(I+D_s^{rt})Q/2\). If \(R_s^{rt}\) indicates the positive entries of \(D_s^{rt}\), (2) gives \(\|R_s^{rt}Q u_s^{rt}\|^2\le2d_s^{rt}+O(N^{-1})\). For any contiguous start window of length comparable to \(L\) within \([a-L,a-1]\), the total squared norm drop is at most \(O(N\sqrt L)\). This uses endpoint closeness to their cold states and the cold zero-start lag inequality. Therefore each averaged hard positive energy is \(O(N/\sqrt L+N^{-1})\).

Let \(R_s^\cup\) indicate the union of the four \(R_s^{rt}\) outside \(Z\), and put \(G_s^\cup=Q R_s^\cup Q\) on the negative Fourier space. There is an equivalent direct rule: outside \(Z\), the coordinate is in the union exactly when \(\max(x_s,y_s)+\max(x_{s+\ell},y_{s+\ell})>0\) there. Both maxima are coordinatewise and the four chords have positive denominators at any positive numerator. Using \(\|u_s^{rt}-u_s^{00}\|=O(1)\) and adding the four mask energies gives
\[
 \mathbb E_s\langle Q u_s^{00},G_s^\cup Q u_s^{00}\rangle
    \ll N/\sqrt L+1 .                                                  \tag{3}
\]
This holds on each original aligned window with \(L=q\), and on the auxiliary interval \([a-L,a-1]\) with \(L=\lfloor c(\varepsilon)a\rfloor\) as in the cold base-scale test. The positive mask is larger than the previous cold mask and is formed only from the two genuine orbits. Its zero space still contains \(\mathcal U_Z\).

## Necessary mass and an exact upper certificate on the physical rows

Put \(f_0=(I-P_Z^-)Qv\) and \(\Psi_s^\cup(\lambda)=\lambda\langle f_0,(G_s^\cup+\lambda I)^{-1} f_0\rangle\). The actual cold witness \((I-P_Z^-)Q u_s^{00}\) has negative pairing with \(v\) of magnitude at least \(\varepsilon N/2\) on the auxiliary interval, exactly as in the cold-only calculation. Its norm is \(O(N)\) and its Gram energy is the same as before the \(P_Z^-\) removal. Cauchy–Schwarz in the shifted Gram and Jensen's inequality using (3) therefore give
\[
 \boxed{\displaystyle\mathbb E_{s\in[a-\lfloor c(\varepsilon)a\rfloor,a-1]}\Psi_s^\cup(T^{-1/2})\ge c_\varepsilon>0.}                 \tag{4}
\]
On each original lag block one similarly gets a nonvanishing average at \(\lambda=\sqrt G/N^2\). These are necessary mass estimates. The use of an auxiliary interval in (4) leaves both original signed windows and the complete warm price in the decision test. By inverse monotonicity \(\Psi_s^\cup\) is at most the cold-only mass, since \(G_s^\cup\) is larger.

The exact dual expression for (4) is
\[
 \Psi_s^\cup(\lambda)=\min_{\operatorname{supp}\alpha\subset R_s^\cup}
      \bigl(\|f_0-Q\alpha\|^2+\lambda\|\alpha\|^2\bigr).              \tag{5}
\]
In fact on the physical positive row space the minimizing coefficient solves \((R_s^\cup Q R_s^\cup+\lambda I)\alpha=R_s^\cup f_0\). Substitution gives (5) by \(I-B^*(BB^*+\lambda I)^{-1}B=\lambda(B^*B+\lambda I)^{-1}\) for \(B=R_s^\cup Q\). The right side of the solve is exactly \(-\tfrac12 R_s^\cup(Kv+\overline v\mathbf1)\), \(\overline v=n^{-1}\sum_i v_i\), since the union rows are disjoint from \(Z\) and the actual receiver. This specifies a real upper certificate without locating a spectral subspace. At the base scale, a family of row coefficients with averaged squared approximation error \(o(1)\) and averaged squared norm \(o(N^2)\) would contradict (4). Conversely a vanishing scalar in (4) would provide such coefficients by taking the minimizers.

For example the explicit admissible trial \(\alpha=-R_s^\cup Kv\) bounds (5) by
\[
 \|(I-P_Z^-)(I-R_s^\cup)Kv\|^2+\lambda\|R_s^\cup Kv\|^2,
\]
because \(QK=-Q\) and \(R_s^\cup\) annihilates \(\mathcal U_Z\). No estimate making this trial or the minimum vanish on the qualifying class is proved here. The signed first gate against the original price remains open.

## Finite replay

On the two aligned \(p=181\), \(T=5\) control pairs \((1,19)\) and \((0,18)\), the union agrees with the original cold positive mask. The mean shifted mass is \(0.4261189183389\). The explicit trial costs \(0.5306741724528\) and \(0.5307869480128\), respectively. A separate illustrative earlier pair \((0,6)\) on the same genuine trajectories has four added warm rows after the \(Z\) exclusion. Its receiver mass at the same shift decreases from \(0.4592658968859\) in the cold mask to \(0.4546295797905\) in the union. This pair exercises a strict mask enlargement. The 1024-bit Arb replay checks all four physical mixed-floor secants, the exact soft Gram energy including the floor-forcing term, the union rule, and equality of the shifted Gram mass and the physical least-squares minimum. Equality residuals enclose zero with absolute bounds below \(10^{-50}\). [Replay script](round-295-joint-cold-warm-receiver-gram-dual-check.py)
