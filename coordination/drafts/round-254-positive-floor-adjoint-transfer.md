# R254 pre-dispatch calculation: the actual positive-floor adjoint

This is a coordinator calculation for independent checking. It pairs the terminal response with the same positive activations used as D2 credit. Use unscaled counting units, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(d=b-a\). The positive-floor orbit \(z_t\) starts at zero with weights \(w_0=1,\ w_{i\ne0}=1/(nT)\). Write \(z_t^0\) for the zero-floor orbit, \(\phi_t=\sqrt{z_t^2+4w}\), and \(A_{\pm,t}=(\phi_t\pm z_t)/2\). The symmetric Paley operator satisfies \(K^2=P=I-J\), \(J=\mathbf1\mathbf1^{\mathsf T}/n\). Let \(k=Ke_0\). Write
\[
H_\eta=\left\|\left(-z_b^0-|z_a^0|-\sum_{a<t<b}A_{+,t}-\eta d/\sqrt n\right)_{{+},{\rm bulk}}\right\|_2 .
\]
The D2 target is \(H_\eta=o(T^{1/4})\) for each fixed \(\eta>0\). Use its normalized nonnegative witness \(v\), with zero mark, or zero if the hinge vanishes. Put \(S=\operatorname{supp}v\); \(S\) is contained in \(\{-z_b^0>\eta d/\sqrt n\}\), so the energy estimate gives \(|S|=O_\eta(n/T)\).

Set \(m_t=z_t/\phi_t\), \(M_t=\operatorname{diag}(m_t)\), and \(\epsilon_t=2\sqrt w/\phi_t\). From \(u_b=Pv\), propagate the true centered positive-floor adjoint
\[
u_t=(u_{t+1}+P M_t K u_{t+1})/2,\quad
h_{t+1}=Ku_{t+1},\quad
r_t=\langle k,u_t\rangle,\quad s_t=u_t(0),\quad
\mu_t=n^{-1}\sum_i m_t(i)h_{t+1}(i).
\]
The norm-loss identity gives
\[
\sum_{t<b}\|u_{t+1}-u_t\|^2+
\tfrac12\sum_{t<b}\|\epsilon_t h_{t+1}\|^2\le\|Pv\|^2 .
\]
The same identity includes the nonnegative constant-projection loss. The exact affine forward update has source \(K(\sqrt w\,\epsilon_t)\), since \(\phi_t-M_tz_t=4w/\phi_t\). The contribution of all bulk sources to a paired terminal value on any time interval is \(O(1)\): use Cauchy–Schwarz, the preceding loss, and \(\sum_{t<b}\sum_{i\ne0}w_i\le4\). The exact root source in the pairing is \(\epsilon_t(0)r_{t+1}\).

## Matching the input to the positive occupation

The two components of the adjoint recurrence imply the pointwise-in-time identity
\[
(1+m_t(0))r_{t+1}=
2\langle (A_{+,t}/\phi_t)k,h_{t+1}\rangle
+2\big[(r_{t+1}-r_t)-(s_{t+1}-s_t)\big]+\mu_t.
\tag{1}
\]
Indeed \(r_t=(r_{t+1}+\langle M_t k,h_{t+1}\rangle)/2\), \(\langle k,h_{t+1}\rangle=s_{t+1}\), and \(2s_t=s_{t+1}+m_t(0)r_{t+1}-\mu_t\). Multiply (1) by \(\theta_t=A_{-,t}(0)\). The coefficient \(\theta_t(1+m_t(0))\) equals \(\epsilon_t(0)\) exactly because \(A_{+,t}(0)A_{-,t}(0)=1\).

Here is the uniform cost of summing the differences in (1). Write \(f(x)=\sqrt{4+x^2}\) and \(L_t=(z_t(0)-z_{t-1}(0))^2-(\phi_t(0)-\phi_{t-1}(0))^2\). The one-step lag telescope on the same forward orbit gives \(L_t\ge0\) and \(\sum_{t=1}^{b}L_t\le 2\|z_1\|^2\). The scalar identity
\[
1-\left(\frac{x+y}{f(x)+f(y)}\right)^2\ge
\frac{16}{(f(x)+f(y))^2}
\]
follows from \(f(x)f(y)-xy\ge4\), and also handles repeated roots by continuity. Both root activations are 1-Lipschitz in the root value. The lag estimate applied to the mean \(g_t=\sum_i\phi_t(i)/(2\sqrt n)\) gives \(\sum_{s\ge0}(g_{s+j}-g_s)^2\le\|z_j\|^2/2\le (1+1/T)j\). Successively doubling the length of a forward time average from \(t\), and using \(\sum_{s<N}g_s^2\le(1+1/T)N\), gives \(g_t=O(\log(2+T))\) for \(t\le b\). The root recursion and \(\max_{ij}|K_{ij}|\le\sqrt p/n\) then give \(\phi_t(0)=O(\log(2+T))\). Consequently
\[
\sum_{t=1}^{b-1}\frac{|\theta_t-\theta_{t-1}|^2}{\epsilon_{t-1}(0)^2}
=O(\log^4(2+T)).
\]
The backward loss gives \(\sum_{t=1}^b\epsilon_{t-1}(0)^2r_t^2\le2\). From the recurrence for \(s_t\), \(|\mu_{t-1}|\le n^{-1/2}\), and the squared increment budget, it also gives \(\sum_{t=1}^b\epsilon_{t-1}(0)^2s_t^2=O(1)\). Abel summation therefore pays \(O(\log^2(2+T))\) on any contiguous subinterval for the signed difference in (1). The mean term costs \(O(b\log(2+T)/\sqrt n)\).

It follows that the charged time interval has
\[
\sum_{a<t<b}\epsilon_t(0)r_{t+1}
=2\sum_{a<t<b}\theta_t\langle (A_{+,t}/\phi_t)k,h_{t+1}\rangle+O(\log^2(2+T)).
\tag{2}
\]
There is also an opposite form with \(A_{+,t}(0)\) in place of \(\theta_t\) and \(-A_{-,t}\) in place of \(A_{+,t}\). In (1) use \((1-m_t(0))r_{t+1}\), \(2[(r_{t+1}-r_t)+(s_{t+1}-s_t)]\) and \(-\mu_t\). The same Abel bound applies. This gives a second equality for the same signed quantity on each contiguous time interval.

The prefix through \(a+1\) equals \(\langle z_{a+1},u_{a+1}\rangle\) with all its sources. Nonexpansiveness and the cross-floor endpoint bound allow replacement by \(\langle z_a^0,u_{a+1}\rangle\) at cost \(O(1)\). The endpoint at \(b\) changes by \(O(1)\) as well. Put \(\mathcal P=\langle z_a^0,u_{a+1}\rangle+\langle |z_a^0|,v\rangle\). Then
\[
H_\eta=-\mathcal P-\eta d\,\|v\|_1/\sqrt n
-\sum_{a<t<b}\left[\langle A_{+,t},v\rangle+
2\theta_t\langle (A_{+,t}/\phi_t)k,h_{t+1}\rangle\right]
+O(\log^2(2+T)).
\tag{3}
\]
Keep the prefix and the actual credit in this expression. The \(O(\log^2 T)\) error is \(o(T^{1/4})\).

## A removable set and a specific remaining test

The marked coordinate in the new pairing costs \(O(|k_0|\sqrt b)\), because its coefficient is exactly \(\epsilon_t(0)k_0\) and the root observation loss applies. On
\[
\mathcal W_\lambda=\{(t,i): a<t<b,\ i\in S,\ A_{+,t}(i)\le \lambda/\sqrt{nT}\},
\]
the absolute sum of the new pairing is \(O_\eta(\lambda\log(2+T))\). In fact \(2\theta_t (A_{+,t}/\phi_t) k_i h_{t+1}(i)=(\epsilon_t(i)h_{t+1}(i))(\theta_t k_i A_{+,t}(i)/\sqrt{w_i})\). Apply the observation loss to the first factor, the entry bound \(|k_i|=O(n^{-1/2})\) to the second, and \(b|S|=O_\eta(n)\). In particular \(\lambda=T^{1/8}\) is subcritical. The original credit is kept on \(\mathcal W_\lambda\).

A prospective arithmetic test is whether the remaining exterior contribution, \(2\sum_{a<t<b}\theta_t\langle\mathbf1_{S^{\rm c}\setminus\{0\}}(A_{+,t}/\phi_t)k,h_{t+1}\rangle\), has a subcritical negative part, or whether its cancellation requires the inside term and the original credit. Both the warm slope profile and its backward vector are constrained here. Include the opposite representation and the genuine prefix in any transfer to D2. A generic model or a finite signed surplus has scope only as a test of a proposed mechanism.

An initial floating-point replay tested (1) and the terminal source expansion on eligible primes, the positive-adjoint loss, the forward marked lag loss, and the weak-activation cut at \(\lambda=T^{1/8}\). These replays motivate an independent check and an actual arithmetic attempt, with no asymptotic conclusion from the finite values.

