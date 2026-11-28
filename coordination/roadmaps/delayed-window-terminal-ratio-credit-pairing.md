# The signed ratio sum against the original credit and a negative time mean

The signed fourth moment has a small mean square under a common physical translation of two of its centers, with both previous relation cuts in place. The exact switching loss then represents its value at the original alignment by a pairing against the positive sector of the complete credit mean and the negative sector of any sufficiently long actual time mean. The deductions await independent review.

## Mean square of the translated signed sum

Keep \(n=(p-1)/2\asymp T^3\), \(R=T^{1/4}\), and four disjoint supports \(S_1,\ldots,S_4\) of size \(O(s)\), with \(s\asymp\sqrt T\). Let \(c_{\mathbf i}\) be fixed real coefficients of modulus at most one on \(S_1\times\cdots\times S_4\), supported on the retained physical quartets \(\mathcal A_J\) of the [relative frequency calculation](delayed-window-terminal-fourth-ratios.md#the-two-factors-in-a-relative-frequency-class). In the application these are the actual four flat samples and their short-relation mask. Write

\[
 \mathcal C(r)=\sum_{\mathbf i}c_{\mathbf i} A_{i_1i_3}(r)\overline{A_{i_4i_2}(r)},\qquad
 \mathcal C^\circ(r)=\sum_{\mathbf i}c_{\mathbf i} B^\circ_{\mathbf i}(r).
\]

Here \(B^\circ\) uses four distinct inversion orbits. On the physical group put

\[
 q(x)=\frac{\sqrt p}{n^2s^4}\sum_{r^2\ne1}\mathcal C^\circ(r)\overline{x(r)} .
 \tag{1}
\]

The corresponding excluded self-inverse class at \(-1\) costs \(O(p^{-1/2})\), and the class at \(1\) vanishes. Thus \(q(0)\gg1\) for the actual samples under the high-credit-band obstruction. Inverting every positional frequency conjugates \(\mathcal C^\circ(r)\) and replaces \(r\) by \(r^{-1}\), so \(q\) is real. The [uniform Mellin twist bound](delayed-window-terminal-fourth-ratios.md#completing-the-frequency-coincidences-in-each-class) gives \(\|q\|_\infty=O(1)\), and (1) has spatial mean zero.

In the nonunitary convention \(\mathcal F f(r)=\sum_x f(x)\overline{x(r)}\), the raw factor satisfies

\[
 A_{ij}(r)=n\,\mathcal F(K_{\cdot,i}K_{\cdot,j})(r).
\]

For any array \(d_{ij}\) on \(S_1\times S_3\), the [four-shift moment bound](delayed-window-receiver-fourth-moment.md#four-shift-upper-bound) and Parseval therefore give

\[
 \sum_r\left|\sum_{i,j}d_{ij}A_{ij}(r)\right|^2
 \ll n^2\big(\|d\|_2^2+p^{-1/2}\|d\|_1^2\big).                  \tag{2}
\]

The independent-angle term pairs equal unordered pairs. Use Cauchy–Schwarz in \((i_4,i_2)\) in \(\mathcal C(r)\). For \(r^2\ne1\) the two-column bound gives \(\sum_{i_4,i_2}|A_{i_4i_2}(r)|^2=O(p s^2)\). Apply (2) to each resulting array with \(i_4,i_2\) fixed and sum over those indices. This gives

\[
 \sum_{r^2\ne1}|\mathcal C(r)|^2
 \ll n^3(s^6+p^{-1/2}s^8).
\]

By the [per-class coincidence completion](delayed-window-terminal-fourth-ratios.md#completing-the-frequency-coincidences-in-each-class), \(\mathcal C^\circ(r)-\mathcal C(r)=O(\sqrt p\,s^4)\) for \(r^2\ne1\). Its squared sum is \(O(n^2s^8)\). Hence Parseval in (1) yields

\[
 \boxed{\quad \frac1n\sum_x |q(x)|^2
        \ll s^{-2}+p^{-1/2}+n^{-1}=O(T^{-1}).\quad}                \tag{3}
\]

In particular every translate of \(q\) has absolute mean \(O(R/s)=O(T^{-1/4})\) against any nonnegative row \(f/\sqrt n\) with \(\|f\|\ll R\), by Cauchy–Schwarz. This includes the actual terminal negative row and its capped band after division by \(\sqrt n\), even though the undilated signed value can be critical.

## The original credit mean and an actual negative time mean

Use the original positive floor \(\tau=1/T\), charged interval \(I=\{a+1,\ldots,b-1\}\) of length \(D\asymp T\), and write \(U_t=A_{+,t}\), \(V_t=A_{-,t}\). Let \(R^2=\sqrt T\) be the critical energy scale and assume the state norms through \(b\) are \(O(R)\) as in the high-credit-band test. For any actual interval \(J\subseteq\{0,\ldots,b-1\}\) of length \(L\gtrsim R^2\), define

\[
 U=\frac{C}{D}=\frac1D\sum_{t\in I}U_t,\qquad N_J=\frac1L\sum_{t\in J}V_t .
\]

The energy telescope and Jensen give \(\|U\|_1,\|N_J\|_1=O(\sqrt n)\), and each counting second norm is \(O(R)\). Summing \(P_-U_t=-P_-v_t\) and \(P_+V_t=P_+v_t\) shows

\[
 \|P_-U\|=O(R/T),\qquad \|P_+N_J\|=O(R/L).
 \tag{4}
\]

Let \(\ell_{s,t}(i)\) be the nonnegative same-floor switching loss at coordinate \(i\) from the [two-time energy identity](delayed-window-persistent-affine-output.md#a-signed-overlap-bound-for-two-actual-time-windows). For any fixed lag the sum of this loss over the admissible time pairs, also summed over coordinates, is \(O(R^2)\) by telescoping. Therefore the mean total loss over \(I\times J\) is \(O(R^2/L)\). Off the mark, \(2U_s(i)V_t(i)\le\ell_{s,t}(i)+4\tau/n\), so

\[
 \sum_{i\ne0} U(i)N_J(i)=O(\tau+R^2/L).
 \tag{5}
\]

At the mark put \(y=U_s(0)V_t(0)>0\). The root products \(U_s(0)V_s(0)=U_t(0)V_t(0)=1\) give \(\ell_{s,t}(0)=2(y+y^{-1}-2)=2(y-1)^2/y\). The mean of \(y\) is \(U(0)N_J(0)\), which is \(O(1)\) since \(y\le 2+\ell_{s,t}(0)/2\). Cauchy–Schwarz on \(|y-1|\) then gives \(|U(0)N_J(0)-1|=O(R/\sqrt L)\). Combining with (5),

\[
 \|U N_J-e_0\|_1=O(\tau+R^2/L+R/\sqrt L).                        \tag{6}
\]

For \(J=I\), the root product of the two means is at least one by Cauchy–Schwarz. In that case the full mean switching loss gives \(\|U N_I-e_0\|_1=\tau(1-1/n)+\tfrac14\operatorname{avg}_{s,t\in I}\sum_i\ell_{s,t}(i)=O(T^{-1/2})\).

## A signed ratio test with opposite sectors

By (6) and the uniform cap on \(q\), \(q(0)\) can be evaluated against the pointwise product \(U N_J\) up to \(O(\tau+R^2/L+R/\sqrt L)\). Replacing the wrong sectors costs \(O(R^2/T+R^2/L)\) by (4) and Cauchy–Schwarz. The constant–constant product vanishes against \(q\). Each remaining constant times a centered row costs \(O(R/s)\) by (3) and \(\|J U\|_\infty,\|J N_J\|_\infty=O(n^{-1/2})\). Thus the exact credit produces the signed comparison

\[
 \boxed{\quad
 q(0)=\sum_x q(x)(P_+ U)(x)(P_- N_J)(x)
      +O\!\left(\frac{R}{s}+\tau+\frac{R^2}{L}+\frac{R}{\sqrt L}\right).
 \quad}                                                         \tag{7}
\]

The error is \(o(1)\) for every \(L/R^2\to\infty\). This permits an early interval of length \(L=o(T)\) even though all four supports were selected using terminal credit. For \(J=I\), (6) gives the same result with \(O(R/s+T^{-1/2})\) error.

Writing hats for the unitary transform, the retained pairing in (7) is exactly

\[
 \frac{\sqrt p}{n^2s^4}
 \sum_{r^2\ne1} \mathcal C^\circ(r)
 \sum_{\substack{uv=r\\\kappa(u)=+1,\ \kappa(v)=-1}}
       \widehat U(u)\widehat{N_J}(v).
 \tag{8}
\]

The product of the projected rows has first norm \(O(1)\): use (6) for \(U N_J\), (4) for wrong-sector products, and the mass bounds for constant products. Its nonunitary Fourier transform is therefore bounded in (8). Any \(o(\sqrt p)\) entire ratio classes remain removable. A signed upper \(o(1)\) for (8) on one admissible long interval would rule out the sampled high-band obstruction on that subsequence. This upper bound and the original first credited tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-terminal-ratio-credit-pairing-check.py) uses the actual original orbit for the full-credit, early and late interval means at \(p=97,997,12553\). It checks the telescoped sector identities, the marked product identity, the same-window first-norm identity in (6), and the spectral reconstruction of (8). The largest projection residual was below \(6.6\times10^{-16}\), and the largest spectral reconstruction residual was below \(4.3\times10^{-15}\). The replay uses one prescribed quartet and also applies the full positional cut at \(p=97\). The uniform estimate (3) and the hypothesized high-band lower bound enter the proof separately.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-terminal-ratio-credit-pairing-check.py
~~~
