# Prefix records for the charged negative activation

The cumulative positive activation of the actual orbit is determined, up to a small counting-norm error, by the running coordinatewise maximum of its cumulative Jacobi transport. This gives an equivalent test for the original first tail at the same threshold. On the fixed low-credit outputs it separates the net displacement into whole-window forcing and forcing from a near-zero state. The deductions await independent review.

## A discrete reflection formula with the actual floor

Keep \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(\tau=1/T\) and \(q=(b-a)/\sqrt n\). Use the original orbit with \(U_t=(\phi_t+z_t)/2\), \(V_t=(\phi_t-z_t)/2\), \(U_t(i)V_t(i)=w_i\), \(w_0=1\) and \(w_i=\tau/n\) off the mark. Write \(\mathcal M=1+\max_{t\le b}\|z_t\|^2\). Put \(r=b-1\), \(m=r-a\), and for \(a\le t\le r\) let

\[
C_t=\sum_{a<s\le t}U_s,\qquad
A_t=\tfrac12(K+J)C_t,\qquad L_t=C_t/2,\qquad C=C_r .
\]

The [sector telescope](delayed-window-output-interior-occupation.md#high-relative-credit-and-endpoint-intervals) gives the exact vector identity

\[
V_t=V_a-A_t+L_t+e_t,\qquad
e_t=P_+(v_t-v_a)+J(V_t-V_a).                                    \tag{1}
\]

On each coordinate let \(H_t^e=\max_{a\le s\le t}(A_s-e_s-V_a)_+\). Then

\[
0\le L_t-H_t^e\le \sqrt{(t-a)w_i}.                             \tag{2}
\]

Indeed \(L_t\) is nondecreasing, and each \(V_s\ge0\) gives \(L_s\ge A_s-e_s-V_a\), proving the lower bound. For the upper bound fix \(t\) and use \(H=H_t^e\) in all steps through \(t\). For \(L_s>H\) we have \(V_s\ge L_s-H\), and the increment of \((L_s-H)_+^2\) is at most \(2(L_s-H)_+(L_s-L_{s-1})\le 2V_s U_s/2=w_i\). The increment vanishes when \(L_s\le H\). Summing from \(L_a=0\) proves (2).

The error in (1) is small even after maximizing over the whole window. In fact for any row sequence \(u_t\), telescoping the squares coordinatewise and applying Cauchy–Schwarz gives
\[
\left\|\max_{a\le t\le r}|u_t|\right\|^2
\le \|u_a\|^2+2\left(\sum_{t=a}^{r-1}\|u_t\|^2\right)^{1/2}
                  \left(\sum_{t=a}^{r-1}\|\Delta u_t\|^2\right)^{1/2}
                  +\sum_{t=a}^{r-1}\|\Delta u_t\|^2 .
\]
Apply this to \(u_t=P_+v_t\), using the [full velocity budget](delayed-window-zero-floor-curvature.md#the-early-energy-controls-the-whole-velocity-charge) \(O(\sqrt T)\) and the [one-lag loss](delayed-window-exterior-velocity.md#a-second-difference-budget-for-the-actual-activation) \(O(T^{-1/4})\) for the velocity differences. This bounds the squared maximum by \(O(T^{1/8})\). The same estimate holds with \(u_t=v_t\). The spatially constant part of \(e_t\) has coordinatewise maximum of counting norm \(O(\log(2+T))\) by the instantaneous mass bound. Thus
\[
\left\|\max_{a\le t\le r}|e_t|\right\|
 = O(T^{1/16}+\log(2+T)) .
\]

Use \(H_t=\max_{a\le s\le t} A_s\) and \(\Lambda_t=(H_t-V_a)_+\), with the maxima taken coordinatewise. The floor error in (2) has maximum off-mark counting norm \(O(\sqrt{m\tau})=O(1)\). The maximum is 1-Lipschitz in the coordinatewise supremum norm of its input. Equations (1)–(2) therefore imply

\[
\boxed{\quad
\left\|\mathbf1_{i\ne0}\max_{a\le t\le r}|L_t-\Lambda_t|\right\|
+\left\|\mathbf1_{i\ne0}\max_{a\le t\le r}|V_t-\widehat V_t|\right\|
=O(T^{1/16}+\log(2+T)),
\qquad
\widehat V_t=\max\{V_a-A_t,H_t-A_t\}.
\quad}                                                         \tag{3}
\]

This formula uses the actual positive-floor trajectory throughout the full energy range. The hard reflection \(\widehat V_t\) recovers its accumulated debit from the actual cumulative transport.

## The original credited tail as a terminal and record test

Off the mark write \(B_\eta=[(-z_b)_+-|z_a|-C-\eta q]_+\). In (1) at \(t=r\), the original debit \(C=2L_r\) cancels one copy of the regulator and leaves \(-L_r\) in the score. The off-mark difference between \(V_r\) and \((-z_b)_+\) has norm \(O(\|v_{b-1}\|+\sqrt\tau)\), and \(V_a-|z_a|=-(z_a)_++O_{\ell^2}(\sqrt\tau)\) there. Hence

\[
\boxed{\quad
\left\|B_\eta-\mathbf1_{i\ne0}
   [-A_r-(H_r-V_a)_+-(z_a)_+-\eta q]_+\right\|
=O(T^{1/16}+\log(2+T)).
\quad}                                                         \tag{4}
\]

In particular the first tail at every fixed \(\eta>0\) is equivalent to a bound on this same-threshold hinge in the full energy range. Its positive part requires a negative terminal \(A_r\) that pays for the earlier positive record above \(V_a\).

There is also a sharper one-sided approximation with the exact correction \(e_t\) in the record. Extend the auxiliary prefixes in (1)–(2) to \(t=b\), so \(C_b=C+U_b\), while the original receiver is still defined with \(C\). Since \(V_b-U_b=-z_b\), on every unmarked site
\[
B_\eta=[V_b-|z_a|-C_b-\eta q]_+.
\]
Consequently
\[
B_\eta\le B_\eta^{\mathrm e}
 \le B_\eta+\sqrt{(b-a)\tau/n},
\qquad
B_\eta^{\mathrm e}=
 [V_a-|z_a|-A_b+e_b-H_b^e-\eta q]_+                       \tag{4a}
\]
off the mark, with both marked values zero. In fact \(L_b\) enters the actual argument with a minus sign and \(L_b-H_b^e\) is exactly the one-sided error bounded in (2). The score bound also places the support of \(B_\eta^{\mathrm e}\) within the original support of \(B_{\eta/2}\) for every fixed \(\eta>0\) and large \(T\). This gives counting-norm error \(O_\eta(\sqrt{\mathcal M}/T)\), since \(\sqrt{(b-a)\tau/n}/q=O(1/T)\) and \(|\operatorname{supp}B_{\eta/2}|\ll_\eta \mathcal M/q^2\). The correction \(e_b\) uses the outgoing velocity evaluated at \(z_b\), whose state is already fixed by the original orbit.

In the critical energy regime \(\mathcal M=O(\sqrt T)\), the marked source and constant part of \(A_t\) can use linear time weights. Put
\[
 A_t^{\mathrm f}
 =\tfrac12 K(\mathbf1_{i\ne0}C_t)
     +\frac{t-a}{2m}\big(C(0)Ke_0+JC\big).
\]
The [block contact bounds](delayed-window-block-contact.md#the-mixed-contact-identity) give absolute deviations \(O(\mathcal M+(t-a)\tau)=O(\sqrt T)\) for the prefix sums of \(U_s(0)\) and of \(\langle j,U_s\rangle\) from their full-window means times \(t-a\). The entry bound \(|K_{i0}|\ll n^{-1/2}\) and the constant vector \(j\) then give \(\sup_{i\ne0,t}|A_t(i)-A_t^{\mathrm f}(i)|=O(T^{-1})\).

In (4), replacing \(A_t\) and its record by the frozen version keeps the same error order at the same threshold. To see this, the unthresholded score in (4) differs from the true score by a row with counting norm \(O(T^{1/16}+\log(2+T))\). Outside its exceptional set at height \(\eta q/4\) and the actual support of \(B_{\eta/2}\), both records give zero hinge for large \(T\). The exceptional set has \(o(\sqrt n)\) sites by Chebyshev and \(|\operatorname{supp}B_{\eta/2}|=O_\eta(\sqrt n)\) by the terminal energy. Thus the uniform frozen error costs \(O_\eta(T^{-1/4})\) in norm. The root source has been retained in the formula with its exact total \(C(0)\).

One can also take \(H_r\) on a grid of actual times containing \(a,r\), with gaps at most \(h\). Round any maximizing time \(s\) forward to the next grid point \(t\). Since \(L_s\le L_t\), (1) gives \(A_s-A_t\le |V_t-V_s|+|e_t-e_s|\) pointwise. The first term is at most \(h\max_{a\le u\le r}|v_u|\) by the scalar Lipschitz property. Thus rounding costs \(O(hT^{1/16}+T^{1/16}+\log(2+T))\) in counting norm. Taking \(h=\lfloor T^{3/16}/\log(2+T)\rfloor\) for large \(T\) preserves (4) at \(o(T^{1/4})\) cost using \(O(T^{13/16}\log(2+T))\) times.

## Net displacement on the fixed low-credit outputs

Use a nonnegative fixed weight \(W\) from one sign of the [retained outputs](delayed-window-low-height-transfer.md#relative-changes-and-the-full-positive-occupation-on-the-output), possibly restricted to the low relative-credit part. It has \(\|W\|=O(R)\) for \(R=T^{1/4}\). Pair (3) at \(r\) with \(W\). The error is \(o(R^2)\), and the endpoint change is given by the row

\[
D^{\mathrm h}=\max\{-A_r,\ H_r-A_r-V_a\}.                        \tag{5}
\]

For decline, a negative critical \(\langle W,D^{\mathrm h}\rangle\) requires a corresponding positive whole-window forcing \(\langle W,A_r\rangle\), before subtracting the nonnegative record debit. More precisely it requires \(\langle W,A_r\rangle\ge\langle W,\Lambda_r\rangle+cR^2\) for a fixed \(c>0\).

For growth, split the fixed output weight according to \(H_r\le V_a\) and \(H_r>V_a\) sitewise. In the first part \(D^{\mathrm h}=-A_r\). In the second take a maximizing time \(s_i\) of \(A_t(i)\). The hard state \(\widehat V_{s_i}(i)\) is zero, so the actual \(V_{s_i}(i)\) is small in counting norm by the uniform estimate (3). The signed growth term there is

\[
 D^{\mathrm h}(i)=-\tfrac12[(K+J)(C_r-C_{s_i})]_i-V_a(i).
                                                               \tag{6}
\]

These coordinate-dependent suffixes admit a sum with nested spatial masks. With \(W\) restricted to the second part, put \(W^{(t)}(i)=W_i\mathbf1_{s_i<t}\). Then
\[
\langle W,D^{\mathrm h}\rangle
=-\tfrac12\sum_{t\in I_c}\langle (K+J)W^{(t)},U_t\rangle-\langle W,V_a\rangle,
\qquad I_c=\{a+1,\ldots,r\}.                                    \tag{7}
\]
The \(W^{(t)}\) grow coordinatewise, and their disjoint increments have summed squared norms at most \(\|W\|^2\). Either the whole-window term or this nested suffix term with its initial debit is critical if the original growth is critical.

Equivalently, define the positive centered prefix record \(H_r^{\mathrm c}=\max_t(A_t-(t-a)A_r/m)\). Since \(H_r\le(A_r)_++H_r^{\mathrm c}\), (5) implies
\[
 (D^{\mathrm h})_+\le(-A_r)_++(H_r^{\mathrm c}-V_a)_+,
\qquad
 (-D^{\mathrm h})_+\le(A_r)_+ .                                 \tag{8}
\]
Thus growth with subcritical negative whole-window forcing requires a positive centered prefix record above the original negative activation at the start. The centered velocity comparison alone gives no bound on that record. The prime-uniform bounds for the signed whole-window and nested suffix terms remain open.

## Finite replay

The [checker](../../research/paley-delayed-prefix-record-check.py) integrates the Jacobi forcing using the state and its Paley image. It checks (1)–(3) at each time, the pointwise one-sided bounds in (4a), right-rounded records, and the nested sum (7). Six primes through \(1000033\) and both orientations of three square orders passed. The largest projection identity residual was below \(1.7\cdot10^{-13}\), and the largest nested sum residual was below \(10^{-19}\). At \(p=1000033\) the nested test used 90 actual sites with positive hard drift and negative Jacobi output of \(B_\eta\). The measured norm of \(B_\eta\) there was about \(0.00464\), and the soft upper approximation differed by about \(0.00968\). At this finite size the record approximation error exceeded the tail itself. A second replay used a nine-step grid and a lower receiver threshold. All arithmetic in these runs is floating point.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-prefix-record-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-prefix-record-check.py --eta .001 --grid-stride 9 \
  --primes 997 12553 100049 --square-roots 31 313
~~~
