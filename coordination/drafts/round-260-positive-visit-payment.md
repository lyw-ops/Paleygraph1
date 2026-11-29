# Paying cold positive terminal visits in the signed comparison

Post-dispatch supplement to the binary cold marking candidate, pending independent review. Use the same actual cold affine slopes, original normalized hinge terminal \(v\), same marked weights, signed prefix and full warm occupation. The lemma also permits a binary sign deformation on the receiver if its separate exact affine-source term \(E_c=\sum_t\langle e_t,L_tv\rangle\) stays in the comparison. Write \(P_t,N_t\) for the assigned positive and negative bulk phases, and \(f_{-,t}=1_{P_t}v\).

## A nuclear price for both the second rectangle and the temporal terms

Form the real matrix \(\mathcal P\) of time rows \(f_{-,t}^{\mathsf T}\). Its trace norm \(\|\mathcal P\|_*\) is the sum of its singular values. For a fixed terminal \(f\), the maps with time rows
\[
 f\mapsto \epsilon_{t0}\langle k,u_{t+1}(f)\rangle,\quad
 f\mapsto \Delta r_t(f),\quad f\mapsto \Delta s_t(f)
\]
have operator norms \(O(1)\), by the cold backward midpoint loss. Multiplication by the time coefficients \(q_{\pm,t}\) costs at most \(O(G)\), \(G=\log(2+T)\). A space-time signed pairing of any of these rows with the moving \(f_{-,t}\) therefore costs \(O(G\|\mathcal P\|_*)\) by the duality of operator and trace norms. This bounds the full signed sum, with no per-site absolute-value bound asserted.

The second, negative-sign rectangle is
\[
 X_{-,c}=-2\sum_t q_{-,t}\langle 1_{N_t}k,L_t f_{-,t}\rangle.
\]
Apply the minus marked identity to each \(f_{-,t}\). It expresses this rectangle using the marked observation, \(2q_{-,t}\Delta R_{-,t}\), and the mean and bulk-mark corrections. Consequently its absolute signed value is \(O(G\|\mathcal P\|_*+T/\sqrt n+T/n)\).

For the whole mixed half-increment, use \(f_{+,t}=v-f_{-,t}\). Its difference from the static plus half-increment on \(v\) is the pairing of \(f_{-,t}\) with \(q_{-,t}\Delta R_{-,t}-q_{+,t}\Delta R_{+,t}\); the same trace price controls it. Ordinary marked Abel pays the static plus half-increment in \(O(G^2)\). Hence, writing
\[
 X_{+,c}=2\sum_t q_{+,t}\langle 1_{P_t}k,L_t(1_{N_t}v)\rangle ,
\]
one has
\[
 \big|H+B^c+D+C_v+E_c+X_{+,c}\big|
 \ll 1+G^2+G\|\mathcal P\|_* .
\]
In particular, if \(\|\mathcal P\|_*=o(T^{1/4}/G)\) this is an equivalent test at the original threshold and debit, retaining only positive-donor to negative-terminal transport. The negative-donor rectangle and the full temporal correction have both been paid. This condition concerns the actual positive terminal visits, including their multiplicity and their receiver amplitudes. It does not assume an independent adjoint across times. The condition and the bound on the remaining rectangle are open for general prime sequences.

## Discarding a sparse set of whole observation times

There is an alternative when positive visits occur at few times, with no requirement on the trace norm. Let \(E=\{t:1_{P_t}v\ne0\}\). The total genuine marked observation at times \(E\) costs \(O(\sqrt{|E|})\) by the single fixed-terminal loss. On \(I\setminus E\) use only the static plus identity. Its increment sum on this set equals the whole static plus increment minus its increment on \(E\). For the latter, fixed-terminal Cauchy–Schwarz with increment loss gives \(O(G\sqrt{|E|})\), without paying an endpoint term for each removed time. This proves
\[
 \left|H+B^c+D+C_v+E_c+
       2\sum_{t\notin E}q_{+,t}\langle 1_{P_t} k,L_tv\rangle\right|
 \ll 1+G^2+G\sqrt{|E|}.
\]
If \(E\) is contained in one initial interval of length \(L\), one may instead omit that entire interval at cost \(O(\sqrt L+G^2)\): bound its marked observation directly, and use a single static-plus Abel interval on the remainder. The exact affine defect remains separately present even on omitted times. The full debit and prefix are kept throughout.

In the reproducible floating-point screen through \(p=12000\), with the two exact-input thresholds \(1/200\) and \(1/10000\) represented in double precision, every observed positive terminal visit is in the first three charged times, and every affected receiver has only one positive inversion pair. The stricter forward interval script confirms these finite patterns at \(5077,6257,8669\) for \(1/200\). These are examples of the criteria's time support and low rank. They give no prime-uniform bound on either.

## Keeping the static negative receiver's deformation signed

If all receiver slopes are assigned \(-1\) at all times, then \(E\) and \(\mathcal P\) vanish and \(e_t=1_S(x_t)_+\). On its support the centered backward update gives
\[
 (L_tv)(i)=-u_{t+1}(v)(i)+2\Delta u_t(v)(i)-\mu_t(v).
\]
Thus \(E_c=-\sum_t\langle e_t,u_{t+1}(v)\rangle+
O((\sum_t\|e_t\|^2)^{1/2})\). Indeed the increment loss is at most one and the centered mean loss satisfies \(\sum_t n\mu_t(v)^2\le2\). This replaces the earlier \(\sum_t\|e_t\|\) absolute sufficient price by a square price **only for the increment and mean**, with the remaining signed term kept with \(C_v\). The warm occupation still uses the true \(v\) and all charged times. A comparison of that pair, or an independent bound on the first opposite rectangle with the resulting signed debit, remains necessary.
