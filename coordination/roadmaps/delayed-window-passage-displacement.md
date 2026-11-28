# Bulk displacement sources in the nested Jacobi transport

The true sector telescope allows replacing the cumulative positive source by signed displacements of the actual negative activation. The replacement keeps the two Jacobi passes and the nested masks. It removes the root and constant sources at subcritical cost and permits deleting arbitrary sparse relations between the two input positions. The deductions await independent review.

## Replacing the block sources

Use the critical energy regime of the [positive-floor passage test](delayed-window-passage-blocks.md#signed-exterior-transport-on-the-grid). Write \(R=T^{1/4}\), \(\ell=\log(2+T)\), \(Q=K+J\), \(P_-=(I-Q)/2\), and \(\Pi=I-P_-=P_++J\). The actual receiver \(F\le B_\eta\) gives \(Y=KF\). The increasing or decreasing masks \(E_I\) on one sign of \(Y\) are nested. Put \(E=\bigcup_I E_I\), \(S=|E|\), and let \(D_{E_I}\) denote the coordinate projection. We have
\[
S/n=O(T^{-1/2}),\qquad \|F\|=O(R),\qquad
\|\mathbf1_E Y\|_1\le\sqrt S\|Y\|=O(\sqrt n).
\]
All time intervals refer to actual charged steps \(\{a+1,\ldots,r\}\) with \(r=b-1\). If \(I=(s,t]\), write \(C_I=\sum_{s<u\le t}U_u\) and \(\Delta_I V=V_t-V_s\), on the same positive-floor orbit. Its sector identity is \(P_- C_I=P_-\Delta_I V\).

The critical signed flux studied in the [Jacobi column product](delayed-window-passage-gram.md#the-double-transport-with-the-actual-positive-credit) is
\(\mathcal S=\sum_I\langle D_{E_I}Y,Q(1-D_{E_I})C_I\rangle\).
The interior-source bound there gives
\[
\mathcal S=\sum_I\langle D_{E_I}Y,(Q-I)C_I\rangle+o(R^2).
\]
More precisely, the error in this line is \(O(R^2\ell/T)\). Substituting the exact sector identity and \(Q-I=2Q-2\Pi\) gives
\[
\mathcal S=2\sum_I\langle D_{E_I}Y,Q\Delta_I V\rangle
           -2\sum_I\langle D_{E_I}Y,\Pi\Delta_I V\rangle+O(R^2\ell/T).
                                                               \tag{1}
\]

For every \(i\in E\), its active blocks are a single prefix \((a,g_i]\) or suffix \((g_i,r]\). Write \(Z_i=V_{g_i}-V_a\) or \(V_r-V_{g_i}\) accordingly. Thus \(\sum_{I:i\in E_I}\Delta_I V=Z_i\), and \(\|Z_i\|\ll R\). In the second term of (1), telescope at that coordinate before taking absolute values. The row \(\Pi V_t=P_+v_t+g_t j\), with \(g_t=\langle V_t,j\rangle\), has coordinatewise time maximum of counting norm \(O(\ell)\) by the [dyadic velocity maximum](delayed-window-passage-blocks.md#maximal-velocity-on-the-delayed-window). The second term in (1) therefore costs \(O(R\ell)\).

The \(J\) term in the first sum of (1) is \(O(\ell)\), since its telescope pairs \(Y_i\) with \(\langle j,Z_i\rangle/\sqrt n\) and \(\sup_t g_t=O(\ell)\). The contribution of the marked source to the remaining \(K\) term is also \(O(\ell)\): \(\sup_t V_t(0)=O(\ell)\), \(|K_{i0}|\ll n^{-1/2}\), and \(\|\mathbf1_EY\|_1=O(\sqrt n)\). Both estimates concern displacements over a single contiguous interval at each output. In particular they contain no factor for the length of the original window.

With \(V^\circ=\mathbf1_{j\ne0}V\), this proves
\[
\boxed{\qquad
\mathcal S=2\mathcal T+O(R\ell),\qquad
\mathcal T=\sum_I\langle F,KD_{E_I}K\Delta_I V^\circ\rangle .
\qquad}                                                        \tag{2}
\]
The original receiver and its full positive debit still define \(F\) and the masks.

More generally define \(M(y)=\max_{a\le t\le r} V_t(y)\) off the mark. In the single-transport form of \(\mathcal T\), a set \(D\) of bulk source positions costs at most
\[
\sum_{i\in E}|Y_i|\sum_{y\in D}|K_{iy}|\,|Z_i(y)|
\ll \sum_{y\in D}M(y).                                         \tag{3}
\]
Thus any set with \(o(R^2)\) total maximal negative activation can be removed. For example the instantaneous \(O(\ell)\) bound permits arbitrary \(o(\sqrt T/\ell)\) source sites. This deletion uses no cancellation between source terms of opposite signs.

## Removing sparse spatial relations at the displacement scale

Write \(H_I(x,y)=(K D_{E_I}K)_{xy}\) and \(\rho_I=|E_I|/n\). Its common-translation mean is \(\rho_I(\mathbf1_{x=y}-1/n)\). The temporal sequence \(\rho_I\) is monotone, so summation by parts gives
\[
\Big\|\sum_I \rho_I\Delta_I V^\circ\Big\|\le 2(S/n)\sup_t\|V_t^\circ\|.
\]
The contribution of the mean to \(\mathcal T\) is therefore \(O((S/n)R^2)=O(1)\).

Let \(\Lambda\subseteq G^2\) be any static relation between receiver and source indices, and let \(A_\Lambda(x,y)=\mathbf1_{(x,y)\in\Lambda}\). Expanding the intermediate output and telescoping its active intervals gives the exact restricted sum
\[
\mathcal T_\Lambda
=\sum_{i\in E}\sum_{(x,y)\in\Lambda}
     F_x K_{xi}K_{iy} Z_i^\circ(y).
\]
Consequently
\[
\boxed{\qquad
|\mathcal T_\Lambda|\ll (S/n)\,R\|A_\Lambda^{\mathsf T}F\|
\le O\!\left((S/n)\,R\|F\|\|A_\Lambda\|_{2\to2}\right).
\qquad}                                                        \tag{4}
\]
Indeed the entry product is \(O(1/n)\), and Cauchy–Schwarz on the positive receiver pushed forward by the relation gives
\(\sum_{(x,y)\in\Lambda} F_x |Z_i^\circ(y)|\le\|A_\Lambda^{\mathsf T}F\|\|Z_i^\circ\|\).
Thus \(\Lambda\) is removable if \(\|A_\Lambda\|_{2\to2}=o(\sqrt T)\). In particular any \(o(\sqrt T)\) prescribed relative shifts can be removed, uniformly in their actual positive charge. Each such shift is a permutation relation. A relation of maximal row and column degrees \(d_1,d_2\) is removable if \(\sqrt{d_1d_2}=o(\sqrt T)\). The same statement holds for the centered coefficients \(H_I^\circ=H_I-\rho_I(I-J)\). For a restricted relation, the mean term is at most \(O(1)\): apply the telescoped displacement bound to the diagonal part and bound the constant entries by \(n^{-1}\|F\|_1\|\sum_I\rho_I\Delta_I V^\circ\|_1\).

## A low-height deletion on the large-coefficient pairs

The [maximal row bound for Jacobi column products](delayed-window-passage-gram.md#maximal-arithmetic-bound-for-fixed-relative-shift) holds with \(Q\) replaced by \(K\), since its row argument only uses contraction on \(K D_{E_I} K e_x\). It gives at most \(O(T\ell^2)\) source indices \(y\) per receiver index \(x\) with
\(\max_I|H_I^\circ(x,y)|>T^{-3/4}\). Keep this static relation and restrict it to \(y\) with \(M(y)\le T^{-1}\ell^{-3}\).

The same expanded telescope as in (4) gives
\[
|\mathcal T_\Lambda|\ll (S/n)\sum_x F_x\sum_{y:(x,y)\in\Lambda} M(y).
\]
Since \(\|F\|_1=O(T)\), this is \(O(R^2/\ell)\) on the specified large-coefficient, low-height slice. Subtracting the mean costs \(O(1)\) as above. Therefore any critical contribution on these large coefficients needs source positions whose actual negative activation reaches above \(T^{-1}\ell^{-3}\) somewhere on the original window. This test is independent of how much positive charge those positions have accumulated.

There is a separate necessary overlap test at the higher cutoff \(T^{-3/4}\ell^2\). For the corresponding relation \(\Lambda\), write \(\Gamma_x=\{y:(x,y)\in\Lambda\}\). Its maximal row degree is \(O(T/\ell^2)\) by the same row estimate. The squared norm in (4) is
\[
\|A_\Lambda^{\mathsf T}F\|^2
=\sum_xF_x^2|\Gamma_x|+
  \sum_{x\ne x'}F_xF_{x'}|\Gamma_x\cap\Gamma_{x'}|.
\]
The first sum is \(O(T^{3/2}/\ell^2)\). The prefactor \((S/n)R=O(T^{-1/4})\) in (4) shows that a critical contribution from these very large coefficients requires
\[
\sum_{x\ne x'}F_xF_{x'}|\Gamma_x\cap\Gamma_{x'}|
\gg T^{3/2}.
\]
This condition tests overlaps of exceptional source sets for different actual receiver sites. It applies as well to any static subrelation cut further by source height.

The earlier arithmetic translation bound also applies to the centered \(K D_{E_I}K\) coefficients, with the \(J\) column absent in the four-shift calculation. The signed estimate on the actual weights of the retained pairs, including the small-coefficient part, remains open. Equation (2) is a reduction at the original critical scale and leaves the first delayed-window target unchanged.

## Finite replay

The [checker](../../research/paley-delayed-passage-displacement-check.py) forms the exterior blocks and negative displacements on the original positive floor. It checks the sector identity in each block, the projected and bulk-only expressions, and the telescoped offset sums at zero, \(\pm1\), and the order-two shift. It also verifies the upper bound for a sample row on large coefficients with low source height. Six primes through \(1000033\) and both orientations of two square orders passed. The largest sector, pairing, or offset identity residual was below \(8\times10^{-14}\).

At \(p=1000033\) on the growth side, twice the bulk displacement pairing was about \(0.005127\). The marked source in the \(Q\)-displacement pairing was about \(-2.14\cdot10^{-7}\), and the constant source \(-9.79\cdot10^{-5}\). The exterior positive-source pairing was about \(-0.003405\) at the chosen finite cutoff. The difference is accounted for by the measured interior and endpoint terms, so the two uncorrected readings can have different signs at these sizes. A second replay used a narrower height band and three-step grids. These are floating-point diagnostics.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-displacement-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-displacement-check.py \
  --block 2 --credit-cap 1 --band-factor 64 --contact-fraction .05 --grid-stride 3 \
  --primes 997 12553 100049 --square-roots 31 313
~~~
