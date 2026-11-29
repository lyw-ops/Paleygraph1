# Deep donor switches in the cold opposite-phase rectangles

Post-dispatch coordinator calculation pending independent review. Keep the exact R260 prime inputs, cold trajectory \(x_t\), original warm occupation and terminal \(v=g/\|g\|\) (zero if \(g=0\)). Use \(l=a+1,\ h=b-1,\ I=[l,h]\), honest cold masks (minus at exact zero if desired), and the fixed cold adjoint. Write \(\delta_b=x_{b+1}-x_b\). For all \(t\in I\) compare the current bulk height to the actual cold terminal bulk height. Set
\[
 {\cal D}_{t,b}=\|x_b-x_t\|^2-\|x_{b+1}-x_{t+1}\|^2,\qquad
 {\cal D}=\sum_{t\in I}{\cal D}_{t,b}.
\]
Each summand is nonnegative by the midpoint loss. The off-root sign loss implies
\[
 {\cal D}_{t,b}\ge
 2\sum_{\substack{i\ne0\\x_t(i)x_b(i)<0}} |x_t(i)x_b(i)|.
 \tag{1}
\]

Unlike summing independent \(O(b-t)\) lag bounds, these particular pairs have a simple shared drift. Directly expanding the second norm gives
\[
 {\cal D}=\|x_b-x_l\|^2
  -2\left\langle\delta_b,\sum_{t=l+1}^b(x_b-x_t)\right\rangle
  -|I|\|\delta_b\|^2.
 \tag{2}
\]
The outgoing step here is actual. The universal late-speed bound is \(\|\delta_b\|=O(T^{-1/4})\) and the same-floor displacement bound is \(\|x_b-x_t\|\le\sqrt{2(b-t)}\). Thus \({\cal D}=O(T^{5/4})\) uniformly in the whole energy range. One may also keep the actual nonnegative number in (2).

For \(\lambda>0\) let
\[
 D_{+,t}(\lambda)=\{i\ne0:x_t(i)>0>x_b(i),\ |x_t(i)x_b(i)|\ge\lambda\}.
\]
These are genuine plus donors at time \(t\). For any even fixed terminal \(f\) of norm at most one, let \(f_t=1_{N_t}f\) for the original plus rectangle. Its portion involving only these donors is
\[
 X_{+,{\rm deep}}(f)=2\sum_Iq_{+,t}\langle1_{D_{+,t}(\lambda)}k,L_t f_t\rangle .
\]
The estimate uses no temporal increment or orthogonality assumption on these moving inputs. Indeed (1) gives \(\sum_t|D_{+,t}(\lambda)|\le{\cal D}/(2\lambda)\). The true prime flatness \(\|k\|_\infty\ll n^{-1/2}\), rowwise contraction \(\|L_tf_t\|\le1\), and inherited \(\sum_Iq_{+,t}^2=O(T)\) therefore give
\[
 |X_{+,{\rm deep}}(f)|
 \ll \left(\frac{T{\cal D}}{n\lambda}\right)^{1/2}
 \ll T^{-3/8}\lambda^{-1/2}.
 \tag{3}
\]
The proof is Cauchy in time on \(q_{+,t}\sqrt{|D_{+,t}(\lambda)|/n}\). The corresponding minus rectangle bound holds with \(x_t(i)<0<x_b(i)\), \(q_{-,t}\) and \(1_{P_t}f\). One can also use (3) for a static plus terminal \(f_t=f\) wherever the studied comparison has that row. The estimates use the true signs on the tested donor sites and require contraction for the adjoint actually being used.

For example both donors of the relevant respective sign with \(|x_t(i)|,|x_b(i)|\ge\eta d/\sqrt n\) lie in the cut at \(\lambda=(\eta d/\sqrt n)^2\). Bound (3) is then \(O_\eta(T^{1/8})=o(T^{1/4})\) on both unresolved energy branches. More generally \(\lambda T^{5/4}\to\infty\) suffices. The rest of each rectangle still includes donors with the same sign as at the terminal or with weak opposite sign products. Formula (3) removes the stated portions by absolute cost, leaving the actual prefix, threshold, whole warm occupation, temporal corrections and any separately required affine defect in the charged test. It gives no sign bound for the remaining first rectangle.
