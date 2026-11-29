# R255 pre-dispatch calculation for blockwise credit absorption

This is a coordinator derivation for independent checking. Keep the actual D2 receiver, the unscaled counting units, the positive-floor forward and backward rows, and all the time indices from R254. In particular \(I=\{a+1,\ldots,b-1\}\), \(d=b-a\), \(w_{i\ne0}=1/(nT)\), \(H=\|(-z_b^0-|z_a^0|-\sum_{t\in I} A_{+,t}-\eta d/\sqrt n)_{+,{\rm bulk}}\|\), and \(v\) is that hinge divided by \(H\) or zero. Write \(S=\operatorname{supp}v\), \(F_o=S^c\setminus\{0\}\), \(D=\eta d\|v\|_1/\sqrt n\), \(C_v=\sum_{t\in I}\langle A_{+,t},v\rangle\), and \(B=\langle z_a^0,u_{a+1}\rangle+\langle |z_a^0|,v\rangle\). The target is \(H=o(T^{1/4})\) for every fixed \(\eta>0\) through \(p\equiv1\bmod4\).

Let \(h_{t+1}=Ku_{t+1}\), \(k=Ke_0\), \(r_t=\langle k,u_t\rangle\), \(s_t=u_t(0)\), \(\epsilon_t=2\sqrt{w}/\phi_t\), and \(\theta_{\sigma,t}=A_{-\sigma,t}(0)\). Use \(\sigma\in\{+1,-1\}\). The two R254 marked formulas represent the same late source using
\[
 Z_{\sigma,J,i}=
 2\sigma k_i\sum_{t\in J}\theta_{\sigma,t}
                 (A_{\sigma,t}(i)/\phi_t(i))h_{t+1}(i)
\]
on each time block \(J\). The auxiliary summation terms use \(2\theta_{\sigma,t}\Delta(r-\sigma s)\) and \(\sigma\theta_{\sigma,t}\mu_t\).

## An observation-weighted choice of time boundaries

Fix \(1\le L\le |I|\). Select a residue mod \(L\) using the actual observation weights \(e_t=\epsilon_{t-1}(0)^2(r_t^2+s_t^2)\) for \(a+2\le t\le b-1\). Cut before times in the selected residue, keeping the first and last partial blocks. The total of \(e_t\) on the interior boundaries is \(O(1/L)\), by averaging and the original backward loss. This choice is made before choosing the sign of each block.

The R254 Abel estimate is uniform over all choices of these block signs, with error
\[
 O\left(\log^2(2+T)\left(1+\sqrt T/L\right)\right).
\]
To check it, concatenate the chosen pointwise marked formulas and use Abel summation once on the full interval for the coefficients of \(\Delta r\) and \(\Delta s\). At a nonswitch, the squared coefficient difference divided by \(\epsilon_{t-1}(0)^2\) has sum \(O(\log^4(2+T))\), from the R254 marked lag loss for both roots. At a switch, the coefficient difference divided by \(\epsilon_{t-1}(0)\) is \(O(\log^2(2+T))\) pointwise. There are \(O(T/L)\) interior cuts. Cauchy–Schwarz over cuts with the bound \(O(1/L)\) on the observed weights pays \(O(\log^2(2+T)\sqrt T/L)\) for all sign switches. The two outer boundaries cost \(O(\log(2+T))\). The true mean term remains \(O(b/\sqrt n)\) by the time-square bound on both marked activations. The marked portion of the pairing itself costs \(O(|k_0|\sqrt b)\), by the root observation. In particular \(L=\lceil T^{1/3}\rceil\) is admissible and gives a subcritical error. The chosen sign never changes the actual forward or backward sequence.

## Paying the inside contribution with the actual credit

Fix \(J\) and \(i\in S\). Reserve half of the genuine occupation and half of the threshold portion at this coordinate and block:
\[
 b_{J,i}=\tfrac12 v_i\left(\sum_{t\in J} A_{+,t}(i)+\eta |J|/\sqrt n\right)>0.
\]
Use this same charge for both signs. Define
\[
 Q_{\sigma,J,i}=\frac{k_i^2}{w_i}\sum_{t\in J}
                 \theta_{\sigma,t}^2 A_{\sigma,t}(i)^2,\qquad
 \ell_{J,i}=\sum_{t\in J}(\epsilon_t(i)h_{t+1}(i))^2,\qquad
 R_{\sigma,J,i}=Q_{\sigma,J,i}/(4b_{J,i}).
\]
The exact pointwise coefficient of \(\epsilon_t(i)h_{t+1}(i)\) is \(\sigma\theta_{\sigma,t}k_i A_{\sigma,t}(i)/\sqrt{w_i}\). Thus
\[
 b_{J,i}+Z_{\sigma,J,i}
 \ \ge\ b_{J,i}-\sqrt{Q_{\sigma,J,i}\ell_{J,i}}
 \ \ge\ -R_{\sigma,J,i}\ell_{J,i}.
\]
For either sign, a coordinate with \(R_{\sigma,J,i}\le M\) is paid at cost \(M\ell_{J,i}\), even if the separate signed paired term is sizeable. This is a one-sided, credit-dependent cut and uses the complete charge inside that block. The sum of \(\ell_{J,i}\) over all disjoint blocks and coordinates is at most two, so the total cost is \(2M\), even after optimizing the sign separately on each block. Keep the true \(b_{J,i}+Z_{\sigma,J,i}\) on the complementary inside coordinates.

Let \(D_I=\eta|I|\|v\|_1/\sqrt n\) and take \(M=T^{1/5}\). Define the retained block quantity
\[
 F_{\sigma,J}=\sum_{i\in F_o} Z_{\sigma,J,i}
 +\sum_{\substack{i\in S\\R_{\sigma,J,i}>M}}
           (Z_{\sigma,J,i}+b_{J,i}).
\]
Then the exact D2 receiver and an arbitrary selection of block signs give the sufficient lower-bound reduction
\[
 H\ \le\
 -B-(D-D_I/2)-C_v/2-\sum_J\max_{\sigma\in\{+1,-1\}} F_{\sigma,J}
 +O_\eta\left(M+\log^2(2+T)(1+\sqrt T/L)\right).
\]
This spends at most half the occupation and the specified half of the interior threshold. The other halves remain in the signed comparison. This is only a sufficient estimate because positive terms on covered coordinates can be lost. The criterion concerns the true outside response together with the unpaid inside and prefix. In particular a gain for the outside of one representation alone has no transfer if it is offset by that representation's unpaid inside.

For the arithmetic test put \(P_\sigma=(P+\sigma K)/2\) and \(V_{\sigma,J}=\sum_{t\in J}\theta_{\sigma,t} u_{t+1}\). The actual exterior may be replaced by \(2\langle1_{F_o}k,P_\sigma V_{\sigma,J}\rangle\), with summed absolute error \(O_\eta(1+\log^2(2+T)(1+\sqrt T/L))\) over the blocks, uniformly in their selected signs. Indeed (3) of R254 gives an error consisting of the pairing against \(\Delta u\) and the mean term. Split \(1_{F_o}k=k-1_Sk-k_0e_0\). The complete \(k\)-term has the same Abel estimate for \(r\), even after multiplying each block by an arbitrary sign to take the sum of absolute errors. The \(S\)-term uses \(\|1_Sk\|=O_\eta(T^{-1/2})\), the global time-square bounds of both root factors and the total squared increment loss. The mean term uses \(\|1_Sk\|_1\le O(|S|/\sqrt n)\). The mark is bounded the same way. The cutoff in this calculation may therefore be chosen after seeing the rows. In the Mellin form keep the correction from \(1_Sk\) and all high-ratio terms. The remaining quantitative question is whether the prime sector contribution admits a uniform signed lower bound with the remaining credit, or whether the blockwise reduction leaves the same obstruction as a single sign.

The same Abel argument permits arbitrary signs in front of whole blocks in both marked-source identities. Thus the blockwise differences of the two full signed source representations have an absolute sum at most the same subcritical error. A successful adaptive comparison must therefore use the credit allocation and the two distinct retained inside terms.

## Initial finite checks

Floating-point checks at \(p=53,997,9413,65537,100049\), \(\eta=0.005\), reproduced both pointwise marked rows, the summed mixed-sign row including its Abel and mean terms, and the coordinate inequality. On these five samples the tighter lower envelope that uses \(-R_{\sigma,J,i}\ell_{J,i}\) on covered coordinates always selected the plus expression. The two exterior expressions by themselves can favor a different sign. For example at \(p=997\), the maximum over the block exteriors divided by \(T^{1/4}\) was about \(0.8430\), while the combined envelope was about \(-0.2517\). At \(p=65537\) the corresponding numbers were \(-0.0114\) and \(-0.0978\). The finite data do not show a benefit from switching signs for the coupled condition.

