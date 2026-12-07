# The hard-negative gap stays positive at early dyadic scales

Author: Codex research worker `/root/r313_comparator`.

For the genuine square family, the exact R306 hard-to-soft gap at each
fixed width \(h\ge2\) tends to \(1+2/h\) as the field grows. A growing
dyadic diagonal therefore refutes the proposed sufficient bound
\(G_-(h)=O(h^{-\delta}+h/r)\) for every \(\delta>0\) in the R313 range.
The obstruction concerns the hard-to-soft objective gap. The actual
damped-point norm and the genuine undamped prefix-energy budget remain
open.

## Problems and square normalization

Let \(q=r^2\) with \(r\) any odd prime power, \(n=(r^2-1)/2\),
\(T=\lceil n^{1/3}\rceil\), \(b=4T\), and \(L\) the largest dyadic
integer at most \(b\). Work in counting norm on the character group of
the nonzero squares of \(\mathbb F_q\), with mark \(0\). Let \(K\) be
the genuine ordinary multiplier with symbol \(\chi(1-u)\), let
\(j=\mathbf1/\sqrt n\) and \(J=jj^*\), and put
\(\Pi_\pm=(I-J\pm K)/2\). The unit soft mark and the zero bulk floor
give \(\Phi(y)_0=\sqrt{4+y_0^2}\) and \(\Phi(y)_i=|y_i|\) for
\(i\ne0\).

For \(h\ge2\), let \(\eta=1/h\) and \(t=1/(2h)\). The hard value
\(H_-(\eta)\) minimizes \(\|Jv\|^2+\eta\|\Pi_-v\|^2\) over
\(v\ge0\), \(v_0=1\), \(\Pi_+v=0\). The soft value \(M_-(t)\)
minimizes the quadratic of \(Q=J+t\Pi_-+t^{-1}\Pi_+\) over
\(v\ge0\), \(v_0=1\). Set \(G_-(h)=H_-(\eta)-M_-(t)\).
[Definitions and transfer in R306](gpt-review-wide-gap-transfer-square-306.md#the-soft-optimum-its-sign-and-the-full-prefix)

On genuine squares put \(\beta=(r-1)/\sqrt n\). The subfield comb
\(C\) is the annihilator of \(\mathbb F_r^\times\). The R306 hard
minimizer is \(u=\beta j+\beta^2\Pi_-e_0\) and gives
\[
 H_-(1/h)=\beta^2+\frac{\beta^4}{2h}.
 \tag{1}
\]
Indeed, \(A=\beta\mathbf1_C\) has mean pairing one with \(j\) and
lies in the kernel of \(\Pi_-\). Any hard-feasible row of mass
\(a=\langle j,v\rangle\) satisfies \(a=\langle A,v\rangle\ge\beta\).
Since \((\Pi_-)_{00}=1/2\), its squared negative-sector norm is at
least \(2(1-a/\sqrt n)^2\). The resulting scalar objective is
increasing on \(a\ge\beta\). The indicated minimizer attains the two
lower bounds and is coordinatewise nonnegative by
\(n|(Ke_0)_i|\le r\) off the mark.
[Hard minimizer in R306](gpt-review-wide-gap-transfer-square-306.md#the-hard-negative-minimizer-on-genuine-squares)

## Fixed-width soft optimum

Let \(v\) attain \(M=M_-(t)\) and set \(d=Qv\). Optimality gives
\(d_0=M>0\), \(d_i\ge0\) and \(v_i d_i=0\) in the bulk. Consequently
\(V=(v-d)/\sqrt M\) satisfies \(\Phi(V)=(v+d)/\sqrt M\). The
three sector multipliers give the R306 fixed point identity
\[
 V=-\alpha K\Phi(V),\qquad
 V_0=M^{-1/2}-M^{1/2},\qquad
 \alpha=\frac{1-t}{1+t}=\frac{2h-1}{2h+1}.
 \tag{2}
\]
There is a unique such \(V\) because the raw map in (2) contracts by
\(\alpha\). Its negative is the ordinary \(+K\) damped midpoint
fixed point. In this section \(h\) and \(\alpha\) are fixed before
sending \(r\) to infinity.

Here is the fixed-depth parity transfer for the raw map in (2). Let
\(y_0=0\) and \(y_{s+1}=-\alpha K\Phi(y_s)\). Set \(Y_s=\sqrt n\,y_s\),
\(X=\sqrt n\,Ke_0\), and \(c_s=\sqrt{4+y_s(0)^2}-|y_s(0)|\).
Then \(0<c_s\le2\) and the scaled recursion is
\[
 Y_{s+1}=-\alpha\bigl(K|Y_s|+c_s X\bigr).
 \tag{3}
\]
Introduce the reference recursion \(W_0=0\),
\(W_{s+1}=-\alpha(K|W_s|+2X)\). In the normalized norm
\(\|w\|_{2,n}=\|w\|/\sqrt n\), the R197 induction approximates
\(W_s\) to arbitrary fixed accuracy in the field limit by uniformly
bounded linear combinations of negative-type trace fields. The initial
Jacobi field \(X\) is such a field up to a bounded scalar. At each step
one approximates \(|\cdot|\) by an even polynomial on the bounded
range of the preceding approximant. The R197 even-product rule sends
that polynomial through \(K\) to a negative-type combination, up to an
error tending to zero in normalized norm. The negative coefficient
\(-\alpha\) simply multiplies this combination and the source by a
fixed scalar. The normalized norm error is controlled since the
absolute value is 1-Lipschitz. Multiplying the polynomial by \(X\)
gives only odd products of negative-type fields, whose normalized
means tend to zero. Sending the approximation error to zero after the
field limit gives
\[
 \frac1n\sum_i X_i |W_s(i)|\longrightarrow0
 \quad\text{for each fixed }s.
 \tag{4}
\]
These are exactly steps 20--25 of the R197 review with the frozen
source coefficient and output scalar specified above. That review
allows the even 1-Lipschitz function \(|\cdot|\) at zero floor and all
prime powers \(q\equiv1\pmod4\). The norm bound
\(\|X\|_{2,n}\le1\) controls the approximation error in (4).
[R197 fixed-depth proof and scope](native-claude-review-iteration-parity-197.md#33-application-to-the-picard-iterates)

Starting with \(Y_0=W_0=0\), suppose \(y_s(0)\to0\) and
\(\|Y_s-W_s\|_{2,n}\to0\) at fixed depth. Then \(c_s\to2\) and (3)
implies \(\|Y_{s+1}-W_{s+1}\|_{2,n}\to0\). The marked update reads
\[
 y_{s+1}(0)=-\alpha\left(\frac1n\sum_i X_i |Y_s(i)|+c_s K_{00}\right).
\]
The first term tends to zero by (4) and Cauchy--Schwarz. The second
tends to zero since \(K_{00}=-1/n\). This proves fixed-depth marked
cancellation along the whole genuine-square family for (3).

The contraction also gives the counting-norm estimate
\[
 \|V-y_s\|\le \frac{2\alpha^{s+1}}{1-\alpha},
 \tag{5}
\]
because \(\|y_1\|=2\alpha\|Ke_0\|\le2\alpha\). At fixed \(h\),
first take the field limsup with \(s\) fixed and then send \(s\) to
infinity. Equations (4)--(5) give \(V_0\to0\), so (2) gives
\(M_-(1/(2h))\to1\). No rate in the depth or the damping parameter
is required. The same fixed-damping mechanism with a positive floor
and finitely many marks was described earlier in the sparse-damping
note. The argument above uses the exact zero-floor problem and the
single marked equation required by R306.
[Earlier fixed-damping argument](sparse-damping.md#taking-the-fixed-damping-limit)

## Growing dyadic obstruction and remaining estimate

Since \(\beta^2=2(r-1)/(r+1)\), (1)--(2) yield
\[
 \lim_{r\to\infty}G_-(h)=1+\frac2h
 \qquad\text{for every fixed integer }h\ge2.
 \tag{6}
\]
For a growing dyadic sequence take \(h_k=2^k\). Choose strictly
increasing \(m_k\) so that \(r_k=3^{m_k}\ge h_k^3\) and
\(\lvert G_-(h_k)-(1+2/h_k)\rvert\le1/k\) in this field. Such
choices exist by (6) even at this fixed characteristic. These widths
are at most the corresponding \(L\) for every sufficiently large
\(k\). Then \(G_-(h_k)\to1\), whereas \(h_k^{-\delta}+h_k/r_k\to0\)
for each \(\delta>0\). This refutes the uniform R313 proposal for the
specified gap on genuine squares. Equation (6) also shows that
substituting a constant times \(hG_-(h)\) in the dyadic budget gives
a nonvanishing contribution at each fixed dyadic width above any
fixed cutoff in the inner field limit. Taking arbitrarily many such
fixed widths shows that this upper-bound expression has divergent
late dyadic sum.

The proof gives no lower bound on the norm of \(V\) from the positive
gap. The reviewed R306 inequality \(\|V\|^2\ll h G_-(h)\) runs in
the other direction. An upper estimate for the direct normalized dual
norms in R308, for \(\|V\|^2\), or for the actual undamped \(E_h\)
could still pay the R312 threshold. The first unpaid premise here is
that dyadic upper budget on true energies. The ordinary-square
negative-energy upper control is a separate open estimate. There is
no new numerical evidence in this report.
[Direct norm comparison in R308](gpt-review-direct-optimizer-energy-308.md)
[R312 dyadic threshold](gpt-genuine-square-critical-comb-margin-312.md#fixed-depth-input-consequences-and-the-missing-estimate)
