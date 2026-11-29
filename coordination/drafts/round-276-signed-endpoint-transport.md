# Cold occupation transport in the jointly clipped endpoint difference

Post-dispatch addendum pending independent review. Use the same actual endpoint difference \(U=A_b-A_a\), cap \(W=\operatorname{clip}_{[-h_\star,h_\star]} U\), original receiver and exact \(\Theta_\star\) from the [jointly clipped comparison](round-276-signed-endpoint-difference.md). The warm occupation \(V\) retains its original site-times and test. The receiver blocks and the masks \(h_0<|W|\le h_R\) come from its equation (2), with fixed \(M\) and \(h_0=M^{-3}/T\).

Let \(C_t^+=(\phi^0(x_t)+x_t)/2\) be the cold positive factor, \(Q_-=(P-K)/2\), and set \(C_I^0=\sum_{t=a+1}^{b-1}C_t^+\). This nonnegative row vanishes on the genuine receiver, including zero as a possible visit height. From \(x_t=C_t^+-A_t\) and \(Q_-\delta_t=-Q_-C_t^+\), one gets
\[
 Q_-(A_{t+1}-A_t)=Q_-C_{t+1}^+ .
\]
Summing and using the midpoint once at \(b\) gives
\[
 U=Q_-C_I^0+(\mu_b-\mu_a)j+
             Q_c(\delta_b-\delta_a)-Q_-\delta_b.                  \tag{1}
\]
The \(j\) component of \(C_I^0\) stays inside the projection. Compare the [R276 transport of the terminal-middle donor](../../research/gpt-signed-depth-band-comparison-276.md#a-signed-test-using-transport-of-the-actual-cold-occupation), which forms its signed difference after removing the shallow and deep terminal heights. Formula (1) applies before that separation.

Put \(W^{\rm tr}=\operatorname{clip}_{[-h_\star,h_\star]}(Q_-C_I^0)\). Replace the amplitudes \(W\) by \(W^{\rm tr}\) on the original masks. Their union has size \(O(M^6T^{5/2})\), since it lies in \(|W|>h_0\) with \(\|W\|^2=O(\sqrt T)\). The restricted \(j\) norm is \(O(M^3T^{-1/4})\). The [cold speed](../roadmaps/delayed-window-terminal-occupation.md#末端速度) gives \(\|\delta_a\|=O(T^{-1/8})\), \(\|\delta_b\|=O(T^{-1/4})\); squaring \(K\phi^0(x_a)=x_a+2\delta_a\) gives \(\mu_a=O(T^{1/16})\). Thus (1) and the 1-Lipschitz clip give a restricted amplitude error \(O(T^{-1/8}+M^3T^{-3/16})\). There are \(O_\eta(G)\) nonempty net-depth blocks. Since their receiver rows are disjoint, contraction of \(K\) gives the unscaled pairing error
\[
 O_\eta\!\left(\sqrt G\,[T^{-1/8}+M^3T^{-3/16}]\right)=o(1)
\]
for each fixed \(M\). The same proof applies separately to the positive and negative clips with their own signs. The two exact peeled fields stay in \(\Theta_\star\) and the original masks keep the off-block support property.

This yields a depth-dependent signed test of a single projected nonnegative occupation with both actual endpoint signs still represented. The raw joint cap removes the need for two separate terminal height subtractions from the transported amplitude. Its exact threshold correction continues to pay both peeled signs. The remaining sign estimate with \(V\) remains open.

The sharper speed also improves the physical-displacement replacement in the first note. The opposite-endpoint product sum there is \(O(T^{1/8})\), using \(\|A_b\|\|\delta_a\|+\|A_a\|\|\delta_b\|+\mu_a\mu_b\). Taking the relative tolerance \(T^{-1/8}\) gives \(O(T^{1/8})\) rather than \(O(T^{1/6})\) in counting norm. In the depth cuts the same fourth-moment summation gives \(O_M(T^{1/8})\), keeping the original masks.

On the same three outward-rounded finite inputs as the first note, the stored R271 trajectories give (1), \(\langle C_I^0,v\rangle=0\), and the coordinatewise bound of the clipped difference by the explicit correction in (1). On the selected off-block donor masks, the midpoints of the pairing difference \(\langle K\mathbf1_{\rm mask}(W^{\rm tr}-W),v\rangle\) were \(-0.20032493,-0.04556235,-0.03354343\) at \(p=53,97,181\), respectively. These are fixed-parameter checks of the signed identities.
