# Projecting the terminal test away from high full-prefix credit

On a critical subsequence, the persistent clipped pairing can be tested by a vector in the negative sector which vanishes on the mark and on every coordinate with large cumulative positive activation. Its positive contact comes from the actual remainder of the prefix, with a fixed cap on its averaged positive source. The deductions await independent review.

## A bulk overlap estimate for every terminal time

Use the original positive floor \(\tau=1/T\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(d=b-a\). The credited receiver \(F\le B_\eta\) uses only \(C=\sum_{a<s<b}U_s\), as before. Let \(U_t,V_t\) be the actual positive and negative activations, \(v_t=z_{t+1}-z_t\), and set
\[
 G=\frac1b\sum_{s=1}^{b}U_s,\qquad
 C_t^{\rm pre}=\sum_{s=1}^{t}U_s.
\]
The full prefix is an auxiliary source. Work in the [critical regime](delayed-window-persistent-affine-output.md#a-single-negative-output-set-for-the-entire-terminal-block) with \(R=\|F\|\asymp T^{1/4}\) and \(M=O(\sqrt T)\). On the persistent block \([r,b]\), \(r=b-\lfloor\delta\sqrt T\rfloor\), the norms of all states and activations through time \(b\) are \(O(R)\), the outgoing speeds are \(O(T^{-1/4})\), and the normalized masses \(g_t=\langle V_t,j\rangle\) are \(O(1)\), where \(j=\mathbf1/\sqrt n\). The marked \(V_t(0)\) is \(O(1)\) there. In fact the update and the entry bound give \(|z_{s+1}(0)|\le |z_s(0)|/2+O(g_s)\), and the preceding late times have bounded \(g_s\) by the [single-step mass formula](delayed-window-receiver-fourth-moment.md#bounded-terminal-mass-at-critical-energy).

Uniformly on the block,
\[
 \boxed{\qquad \langle G,V_t\rangle_{\rm bulk}=O(1). \qquad}        \tag{1}
\]
To see this, use the [same-floor two-time loss](delayed-window-persistent-affine-output.md#a-signed-overlap-bound-for-two-actual-time-windows) with \(t\) fixed and sum over \(0\le s<b\). The sum of the switching losses is at most
\[
 \sum_{s=0}^{b-1}\big(\|z_s-z_t\|^2-\|z_s-z_{t+1}\|^2\big)
   +\|z_0-z_{t+1}\|^2-\|z_b-z_{t+1}\|^2
   \ll bR\|v_t\|+R^2.
\]
Each switching loss bounds \(2\langle U_s,V_t\rangle_{\rm bulk}-4\tau\). Divide by \(b\) and replace \(U_0\) by \(U_b\) in the sum at cost \(O(R^2/b)\). This proves (1), with each \(t\) including \(b\) using its outgoing velocity.

## Projection away from the large-credit coordinates

Write \(P=P_-=(I-J-K)/2\). Let \(h\) be either the fixed clipped test \(\mathbf1_{S_{\rm out}}H_\Lambda(Y)\) from the persistent block, or its [retained version](delayed-window-persistent-affine-output.md#the-time-evolution-of-the-retained-coefficient) after a positive dilation average with weighted pair mass \(o(T)\). In either case
\[
 \frac{\langle V_t,h\rangle}{\sqrt n}\gg R^2 \quad (r\le t\le b),
 \qquad \mathbb E_n|h|=O(1),\quad
 \|h\|_{2,n}=O(R),\quad \frac{\|h\|_\infty}{\sqrt n}=O(1).          \tag{2}
\]
The norm estimate on the dilation average uses the [four-shift cutoff](delayed-window-four-shift-dilation.md#a-weighted-bound-for-an-input-pair-deletion). For the supremum bound, \(|X_z|\ll \|u\|_1=O(T^{3/4})\) for every phase \(z\); \(H_\Lambda(Y)\le 2\Lambda Y\) and the signed subtraction has magnitude at most \(\mathbb E_\mu |X_z|^2\) pointwise. The constant and positive components of \(V_t\) cost \(O(1)\) in (2), using \(P_+V_t=P_+v_t\). Thus \(f=P h/\sqrt n\) has norm \(O(R)\) and retains (2)'s lower bound. It also has \(\|f\|_\infty=O(1)\), since \(\|(J+K)h\|_\infty/\sqrt n\ll\mathbb E_n|h|\).

Fix a sufficiently large constant \(A\), and delete the coordinates
\[
 E=\{0\}\cup\{i\ne0:G_i>A/\sqrt T\}.
\]
Because \(\|G\|=O(R)\), \(|E|\le 1+O(T^{3/2}/A^2)\). Let \(I_E\) be restriction to \(E\), and let \(P_{EE}=I_E P I_E^*\). Its difference from \(I/2\) has maximum absolute row sum at most \(\frac12 |E|(1/n+\sqrt p/n)\), which is at most \(1/4\) for large enough fixed \(A\) and \(T\). Hence \(\|P_{EE}^{-1}\|_{\infty\leftarrow\infty}\le4\). Set
\[
 \xi=P_{EE}^{-1}I_E f,\qquad
 f^\perp=f-P I_E^*\xi.
\]
The correction is the orthogonal projection of \(f\) onto the span of \(\{P e_i:i\in E\}\), as its inner products with all these vectors match those of \(f\). In particular
\[
 P f^\perp=f^\perp,\qquad I_E f^\perp=0,\qquad
 \|f^\perp\|\le\|f\|=O(R),\qquad \|f^\perp\|_\infty=O(1).
\]
For the supremum bound off \(E\), use \(\|\xi\|_\infty=O(1)\) and the entry bound on \(P_{E^c,E}\).

The cost of the correction when tested against \(V_t\) is \(O(1+\sqrt T/A)\), uniformly throughout the terminal block. Indeed, (1) gives \(\sum_{i\in E\setminus\{0\}} V_t(i)=O(\sqrt T/A)\), so
\[
 \begin{aligned}
 |\langle V_t,P I_E^*\xi\rangle|
 &\le \|\xi\|_\infty\|I_E P V_t\|_1\\
 &\ll 1+\sqrt T/A+|E|g_t/\sqrt n+\sqrt{|E|}\,\|v_t\|
 \ll 1+\sqrt T/A .
 \end{aligned}
\]
This preserves \(\langle V_t,f^\perp\rangle\gg R^2\) when \(A\) is chosen large enough relative to the critical lower bound in (2). Choosing \(A\) to grow slowly instead gives an \(o(R^2)\) correction. The same construction accepts additional source coordinates of cardinality \(o(\sqrt n)\) whose total negative mass is \(o(R^2)\) uniformly over that block.

One can also test smaller caps using the actual prefix. For an arbitrary \(\lambda>0\), take \(E=\{0\}\cup\{i:G_i>\lambda\}\) and \(\rho_E=\max_{i\in E}\sum_{j\in E}|K_{ij}+1/n|\). Put \(v_*=\max_{r\le t\le b}\|v_t\|\). If \(\rho_E<1\), the same construction has \(\|\xi\|_\infty=O((1-\rho_E)^{-1})\), and the uniform correction cost is
\[
 O\!\left(
 \frac{1+ (R v_*+R^2/b+\tau)/\lambda+ |E|/\sqrt n+\sqrt{|E|}\,v_*}
      {1-\rho_E}\right).
\]
This follows from the unscaled overlap bound in the proof of (1). It gives a sufficient comparison for a cap below the one furnished by the cardinality bound, whenever the actual row sums and overlap give a cost \(o(R^2)\).

## The remaining contact with the capped positive source

The exact sector update is \(P(V_t-V_0)=P C_t^{\rm pre}\). At time zero the activations are constant off the mark, so \(\langle V_0,f^\perp\rangle=0\) by the mean zero and the deletion of the mark. Consequently the same \(f^\perp\) satisfies
\[
 \boxed{\quad
 \langle V_t,f^\perp\rangle
 =\langle \mathbf1_{E^c} C_t^{\rm pre}, f^\perp\rangle
 \gg \sqrt T,\qquad
 0\le \mathbf1_{E^c} C_t^{\rm pre}\le \frac{bA}{\sqrt T}
 \quad (r\le t\le b).
 \quad}                                                         \tag{3}
\]
Here the last bound is coordinatewise and follows from \(0\le C_t^{\rm pre}\le bG\). The same projection gives the corresponding difference identity on any two times in the terminal block. In particular the original charged source satisfies the exact relation
\[
 \langle\mathbf1_{E^c}C,f^\perp\rangle
 =\langle V_b,f^\perp\rangle-\langle V_a,f^\perp\rangle
   -\langle U_b,f^\perp\rangle.                                  \tag{4}
\]
The last term is \(O(1)\), since \(P U_b=-P v_b\). If the original charged contact is \(o(\sqrt T)\), (4) requires the same projected test to have positive contact \(\gg\sqrt T\) already at time \(a\). This entails \(\|z_{a+1}\|\gg R\), using \(P V_a=-Pz_{a+1}\). Conversely, under the open early-energy premise \(\|z_{a+1}\|=o(R)\), (4) keeps a critical contact with the capped **original** charged source.

A prime-uniform \(o(\sqrt T)\) bound on (3) would exclude the critical branch using the actual capped prefix and the fixed projected phase test. This estimate, control outside the critical energy regime, and the ordered nonzero-frequency Jacobi step remain open.

## The short-arc bound for the capped transport

The projection also carries the dilation profile itself to the capped prefix. Use the same fixed output mask, and let \(h_z=\mathbf1_{S_{\rm out}}H_\Lambda(Y)|X_z|^2/Y^2\), so \(h_1=h\) for the unaveraged clipped test. Write \(P^{(E)}\) for the orthogonal projection onto the vectors in the negative sector that vanish on \(E\), and set
\[
 Q_t(z)=\frac1{\sqrt n}\langle \mathbf1_{E^c}C_t^{\rm pre},P^{(E)}h_z\rangle
       =\frac1{\sqrt n}\langle V_t,P^{(E)}h_z\rangle.
\]
The equality is exact for all \(z\) by the sector update. Choose \(A=A_T\to\infty\) slowly in the definition of \(E\), and take any good direction \(g\) from the [four-shift cutoff](delayed-window-four-shift-dilation.md#a-long-band-and-a-short-arc-of-dilations). Uniformly on every translate \(\mathcal A\) of its short arc,
\[
 \frac1{|\mathcal A|}\sum_{z\in\mathcal A}\max_{r\le t\le b}|Q_t(z)|
 = o(R^2), \qquad \min_{r\le t\le b} Q_t(1)\gg R^2 .              \tag{5}
\]
Indeed \(\|P h_z\|_\infty/\sqrt n=O(1)\) for every \(z\), by the entry bound and \(\mathbb E_n h_z\le1\). The coordinate projection correction in (5) is therefore \(O(1+\sqrt T/A_T)=o(R^2)\) uniformly in both \(z\) and \(t\). The mean \(h_{\mathcal A}=|\mathcal A|^{-1}\sum_{z\in\mathcal A} h_z\) has normalized \(L^2\) norm \(o(R)\), by its nonnegativity and pointwise domination by a constant times the translated Fejér average. The unprojected pairing has small short-arc mean of its maximum over \(t\) by the earlier dilation bound. For the remaining positive-sector leakage, the pointwise envelope \(D(i)=\max_{r\le t\le b}|(P_+V_t)(i)|\) satisfies \(\|D\|^2\le\sum_{t=r}^b\|v_t\|^2=O(1)\). Averaging its absolute pairing against \(h_z/\sqrt n\) costs at most \(\|D\|\|h_{\mathcal A}\|_{2,n}=o(R)\), and the constant-sector leakage is \(O(1)\). This proves (5) for the signed transport, with an absolute value and the same cap on all times.

## Finite replay

The [checker](../../research/paley-delayed-capped-credit-projection-check.py) solves the restricted Gram system, checks that the projected vector vanishes on \(E\), and compares the capped-prefix and charged-source identities on the same positive-floor orbit. It also checks the capped-prefix identity on three nonidentity phases. At \(A=1\), six primes through \(1000033\) and both orientations of three squares gave maximum absolute identity residual below \(1.3\cdot10^{-13}\). At \(12553\) and \(A=0.3\), three coordinates were removed, with a row-sum bound of about \(0.0360\) and a minimum corrected terminal value of about \(0.00479\). At the reverse \(997^2\) with \(A=1\), the minimum corrected terminal value was about \(5.205\), and its capped original charged contact was about \(5.122\). A tighter \(A=0.3\) on the forward \(997^2\) fails the sufficient row-sum check. These are floating-point diagnostics.

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-capped-credit-projection-check.py \
  --cap 1 --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-capped-credit-projection-check.py \
  --cap 0.3 --primes 12553
~~~
