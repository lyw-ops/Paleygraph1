# Soft cold–warm rows pay shallow warm endpoints in the receiver test

Use the genuine R294 decision class, original cold and warm zero starts, receiver \(v=g/H\) with \(H\ge\varepsilon N\), both original lag windows and complete price. Write \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(N=T^{1/4}\), \(G=\log(2+T)\), and \(\ell=b-a\). Take qualifying primes at each sufficiently large fixed \(M\) before the outer limit. This calculation strengthens the necessary receiver condition and constructs a weighted trial on actual rows. It awaits independent review. [Original joint decision](../../research/gpt-independent-audit-294.md) · [Hard union and positive-row minimization](round-295-joint-cold-warm-receiver-gram-dual.md)

Write \(z^0=x,z^1=y\), with bulk weights \(0\) and \(f_w=1/(nT)\), the same unit mark, and genuine aligned lags \(u_s^{rt}=z^t_{s+\ell}-z^r_s\). Use the original negative Fourier projector \(Q=Q_-^0\), persistent negative set \(Z=\{i\ne0:x_t(i)\le0\text{ for every }a<t<b\}\), and projector \(P_Z^-\) onto negative-sector vectors supported in \(Z\). The actual receiver lies in \(Z\). Set \(f_0=(I-P_Z^-)Qv\).

## Use the full soft sign information from the same four secants

For \(r,t\in\{0,1\}\), keep the actual physical chord \(D_s^{rt}\) with its four endpoint pairs and the separate floor residual \(\rho_s^{rt}\). As before \(\|\rho_s^{rt}\|\le2/\sqrt T\). Put \(\omega_s^{rt}(i)=(1+D_s^{rt}(i,i))/2\), and define a diagonal weight \(W_s\) by
\[
 W_s(i)=\begin{cases}\min(1,2\max_{r,t}\omega_s^{rt}(i)),&i\notin Z,\\0,&i\in Z.\end{cases}
\]
The weight is in \([0,1]\) and dominates the indicator of the earlier hard positive union on each coordinate. On the actual centered negative Fourier space let \(G_s^W=QW_sQ\). The previous soft sign energy identity gives
\[
 \|\sqrt{\omega_s^{rt}}Q u_s^{rt}\|^2\le
 \|u_s^{rt}\|^2-\|u_{s+1}^{rt}\|^2+O(N^{-1}).                         \tag{1}
\]
Indeed the sum of the two soft sign energies is \(-\langle u_s^{rt},u_{s+1}^{rt}-u_s^{rt}\rangle+\tfrac12\langle K u_s^{rt},\rho_s^{rt}\rangle\), and the midpoint loss bounds this by the squared norm drop plus the stated floor cost. This uses the actual cold–warm floor size and genuine physical lag states of norm \(O(N)\). Since \(\|u_s^{rt}-u_s^{00}\|=O(1)\), the row weight maximum and the squared triangle inequality give
\[
 \mathbb E_s\langle Q u_s^{00},G_s^W Q u_s^{00}\rangle\ll N/\sqrt L+1              \tag{2}
\]
on each original window with \(L=q=\lfloor a/G\rfloor\) and on any fixed-fraction auxiliary interval \([a-L,a-1]\), \(L=\lfloor c a\rfloor\). In (2) use \(W_s\preceq2\sum_{rt}\omega_s^{rt}\) and telescope (1). It is the same bound as for the hard union, now with positive weights even at some negative-endpoint rows. [Four exact mixed-floor identities and telescope](round-295-joint-cold-warm-receiver-gram-dual.md)

The actual cold lag witness \((I-P_Z^-)Q u_s^{00}\) still has negative pairing of size at least \(\varepsilon N/2\) with \(v\) on \([a-\lfloor c(\varepsilon)a\rfloor,a-1]\), with \(c(\varepsilon)>0\) fixed sufficiently small. Its norm is \(O(N)\), and removing \(P_Z^-\) changes neither Gram energy nor the row restriction because \(W_s\) vanishes on \(Z\). Thus with \(\lambda=N^{-2}=T^{-1/2}\) the shifted mass
\[
 \Psi_s^W(\lambda)=\lambda\langle f_0,(G_s^W+\lambda I)^{-1}f_0\rangle
 \quad\text{satisfies}\quad \mathbb E_s\Psi_s^W(\lambda)\ge c_\varepsilon>0             \tag{3}
\]
on this auxiliary interval by the same Cauchy–Schwarz and Jensen argument. Via inverse monotonicity it is at most the previous hard-union mass at each start. On the original two windows the same proof yields a fixed lower bound at \(\lambda=\sqrt G/N^2\), without changing the probes or warm price. [Original receiver witness](round-295-joint-cold-receiver-base-gram-mass.md)

## An explicit coefficient on the usable soft rows

For every \(\lambda>0\), the weighted version of the physical least-squares formula is
\[
 \Psi_s^W(\lambda)
   =\min_{\alpha_i=0\text{ if }W_s(i)=0}
         \left(\|f_0-Q\alpha\|^2+\lambda\sum_{i:W_s(i)>0}\frac{|\alpha_i|^2}{W_s(i)}\right).       \tag{4}
\]
Use the row map \(W_s^{1/2}Q\) and substitute \(\alpha=W_s^{1/2}\beta\) in its unweighted normal equations. At the base shift let \(E_s=\{i:W_s(i)\ge\lambda G^2\}\), which contains all hard-union rows eventually. The concrete trial \(\alpha=-\mathbf1_{E_s}Kv\) has penalty at most \(G^{-2}\), by \(\|Kv\|\le1\). As \(QK=-Q\) and \(E_s\cap Z=\varnothing\), its first term is bounded by the complementary physical mass after the paid zero-space removal. Thus
\[
 \Psi_s^W(\lambda)\le \|(I-P_Z^-)\mathbf1_{E_s^c}Kv\|^2+G^{-2}.        \tag{5}
\]

In particular \(E_s\) contains every off-mark site outside \(Z\) at which both actual warm endpoints satisfy
\[
 \max(|y_s(i)|,|y_{s+\ell}(i)|)\le r_T=\sqrt{f_w/(\lambda G^2)}=\frac{1}{\sqrt n\,T^{1/4}G}.           \tag{6}
\]
To see this, the warm–warm secant weight is an activation-weighted average of \((1+y/\sqrt{y^2+4f_w})/2\) over those two endpoints. Each value is at least \(f_w/(r_T^2+4f_w)\) when \(|y|\le r_T\), by rationalization. Hence twice the weight is at least \(2\lambda G^2/(1+4\lambda G^2)\ge\lambda G^2\) for large \(T\). This works even when both endpoints are strictly negative, where the original hard mask can fail to use the row.

Combining (3) and (5) shows that a qualifying family must have nonvanishing averaged \(Kv\) mass outside the usable soft rows after removing \(P_Z^-\). All rows with two warm endpoint depths as in (6) are paid by the explicit coefficient rather than by the original budget. A uniform bound tending to zero on the remaining mass in (5) would exclude the same qualifying class. Neither that bound nor the original signed first-gate inequality is established here.

## Finite replay

On the enlarged \(p=181\), \(T=5\) control, use shift \(1/\sqrt5\) and an illustrative usable weight threshold \(1/4\) in place of the asymptotic \(\lambda G^2\). At the actual pair \((2,20)\), the 45 hard-union rows enlarge to 50 usable rows. Two added rows have shallow warm heights that are strictly negative at both endpoints. The hard and soft receiver masses are \(0.4624244914169\) and \(0.4191342968037\), respectively, and the explicit weighted trial costs \(0.5326947724969\). On the earlier illustrative aligned pairs \((1,19)\) and \((0,18)\), the corresponding soft masses are \(0.4183129222257\) and \(0.4183047093416\). The 1024-bit Arb replay uses the inherited certificate that the paid zero space is empty on this fixture. It verifies the weighted normal equations, the mass identity and the upper bounds for the explicit trial. [Replay script](round-295-joint-cold-warm-receiver-soft-row-trial-check.py)
