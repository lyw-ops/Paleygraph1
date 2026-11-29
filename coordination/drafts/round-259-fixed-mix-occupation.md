# Fixed mixtures and a forward variation test

Unreviewed supplement to the R259 mixed-mark calculation. Use its same genuine receiver, original threshold and full occupation, and mirror atoms. The soft weights do not need to follow the instantaneous optimum if the forward variation below is small.

Put \(R_{ti}=q_{+,t}A_{+,t}(i)/\sqrt{w_i}>0\). The minus factor is \(R_{ti}^{-1}\). For an arbitrary mixture \(\lambda_{ti}\), the matching inside on an atom is the observed row \(\epsilon_t KU_t v^B\) paired with the coefficient \(k_i(\lambda_{ti}R_{ti}-(1-\lambda_{ti})R_{ti}^{-1})\). The sum of its absolute contributions over pieces and times satisfies
\[
 |X_{\rm in}|_{\mathrm{abs}}\le
 \sqrt{2}\left(\sum_{t\in I,i\in S} k_i^2
 (\lambda_{ti}R_{ti}-(1-\lambda_{ti})R_{ti}^{-1})^2\right)^{1/2}.
\]
This uses the one common piece loss budget. In particular an inside-squared price \(o(\sqrt T)\) is sufficient. The literal exterior still excludes its own mirror atom only.

Take a fixed sign mixture independently on each atom, constant over \(I\). Write \(A_i=\sum_t R_{ti}^{2}\), \(B_i=\sum_t R_{ti}^{-2}\), \(N=|I|\). Minimizing the squared coefficient in that direction gives
\[
 \lambda_i^*=\frac{B_i+N}{A_i+B_i+2N},\qquad
 \mathfrak W_i=\frac{A_i B_i-N^2}{A_i+B_i+2N},\qquad
 \mathfrak W=\sum_{i\in S} k_i^2\mathfrak W_i.
\]
These weights are even and lie in \([0,1]\). The original marked conversion now uses two fixed aggregate terminal inputs, so its total Abel error is \(O_\eta(1+\log^2(2+T))\), and its input-switch term is zero. Thus the charged comparison with exactly \(B_0,D,C_v\) is equivalent to the mixed exterior alone, up to \(O_\eta(1+\log^2(2+T)+\sqrt{\mathfrak W})\). In particular this is an equivalent first-tail test on any branch where \(\mathfrak W=o(\sqrt T)\). It does not establish that \(\mathfrak W\) is small without a prime estimate.

The numerator has the forward-only identity
\[
 A_iB_i-N^2
  =\sum_{t<s}(R_{ti}/R_{si}-R_{si}/R_{ti})^2.
\]
Thus the optimal price is controlled by variation of the actual ratio relative to the marked activation, not by the number of times the ratio crosses one. It is always bounded above by the smaller pure-sign price. Constant or nearly constant ratios can yield a small inside price even when neither pure-sign price is small. The same minimization is valid within blocks, with the Abel input-change terms of the general mixed comparison retained.

The instantaneous exact zero-matching weights in the main draft also give a useful genuine kernel formula. With \(\lambda^0_{ti}=1/(1+R_{ti}^2)\), the two exterior coefficients combine at every target \(x\) into
\[
 \beta_{ti} k_x (m_{t,x}-m_{t,i}),\qquad
 \beta_{ti}= \frac{2}{\phi_t(0)-z_t(0)m_{t,i}} .
\]
This follows by writing the mixture as \((a_{ti}+b_{ti}m_{t,x})k_x\), using its zero at \(x=i\), and using \(q_{+,t}q_{-,t}=1\). The exact unmarked exterior is \(\langle 1_{\mathrm{bulk}}k,[M_t,K U_t](\beta_t v)\rangle\) at time \(t\). In this formula \(U_t\) acts on full terminal inputs with the stipulated centering, and the commutator has the order \(M_t K U_t-KU_t M_t\). The kernel is zero also at the other site of a mirror pair. The mixed signed input-change term still belongs to this instantaneous version. This formulation does not give a sign for the exterior.
