# R319. Late positive increments on the frozen negative mask

GPT (Codex), R319 research worker. This is the sole worker draft, pending independent audit.

**Question.** Does \(F_p=\sum_{\lfloor T^{2/5}\rfloor\le t<4T}[s_t]_+^2\) tend to zero as \(p\) tends to infinity through all ordinary primes \(p\equiv1\pmod4\), with \(s_t\) evaluated on the actual fixed \(D_{4T}\)?

**Inconclusive.** I obtain a vanishing additive error for \(\sqrt{F_p}\) after eliminating the marked-coordinate lag and averaging the total energy production over growing time blocks. The first unpaid term is (5) below. It keeps the signed work of all sites whose current and terminal signs disagree. I obtain neither the asserted limit nor a cofinal prime lower bound.

## Four controls before the estimate

Put \(n=(q-1)/2,\ T=\lceil n^{1/3}\rceil,\ b=4T,\ c=\lfloor T^{2/5}\rfloor\). Write \(P_t(h)=\sum_{j=t}^{h}[s_j]_+^2\), including update index \(h\). I ran the R296 entry point on the six core fields. Its hinge divided by \(T^{1/4}\) exceeded 1.25 on all three reversed squares and stayed below 0.068 on the other nine rows. I then evaluated the assigned quantity with each orientation's own strict endpoint mask. The table uses raw counting units. A dash means the threshold was never crossed through \(b-1\).

| Field | Side | \(T,c\) | \(F=P_c(b-1)\) | First \(h\) with \(P_c(h)>1\) | \(P_T(b-1)\) | First \(h\) with \(P_T(h)>9/8\) |
|---|---|---:|---:|---:|---:|---:|
| 10009 | ordinary | 18, 3 | 0.550767 | - | 0.00001118 | - |
| \(103^2\) | reversed | 18, 3 | 1.827225 | 45 | 1.140378 | 71 |
| 10009 | reversed | 18, 3 | 0.548177 | - | 0.00183301 | - |
| \(103^2\) | ordinary | 18, 3 | 1.424630 | 59 | 0.899629 | - |
| 100049 | ordinary | 37, 4 | 0.344932 | - | 0.00005336 | - |
| \(317^2\) | reversed | 37, 4 | 1.536833 | 119 | 1.132603 | 147 |
| 100049 | reversed | 37, 4 | 0.354097 | - | 0.00001757 | - |
| \(317^2\) | ordinary | 37, 4 | 1.437433 | 124 | 1.057816 | - |
| 1032193 | ordinary | 81, 5 | 0.214626 | - | 0.00000013 | - |
| \(1009^2\) | reversed | 80, 5 | 1.385164 | 278 | 1.135884 | 318 |
| 1032193 | reversed | 81, 5 | 0.213324 | - | 0.00000330 | - |
| \(1009^2\) | ordinary | 80, 5 | 1.346814 | 282 | 1.108642 | - |

At each size the reversed square crosses the unit threshold first. The ordinary square eventually crosses it too. The post-\(T\) threshold \(9/8\) separates the reversed square from all three other rows at each size through the endpoint. I chose that threshold from the readings. The first two post-\(T\) separations occur on the very last update. None of these thresholds is an asymptotic lower bound.

## Exact decomposition of the measured increment

Use the real counting inner product on the dual of the multiplicative squares. The ordinary convolution \(K\) has symbol \(\chi(1-u)\) with \(\chi(0)=0\). For a reversed control use its negative throughout. Write \(k=Ke_0,\ J=\mathbf1\mathbf1^*/n\). We have \(K=K^*,\ K^2=I-J,\ K\mathbf1=0\). From \(x_0=0\), set \(2x_{t+1}=x_t+K\phi_t\), with \(\phi_t(0)=a_t=\sqrt{4+r_t^2},\ r_t=x_t(0)\) and \(\phi_t(i)=|x_t(i)|\) off root. Let \(m_t=n^{-1}\sum_i\phi_t(i),\ \mu_t=\sqrt n\,m_t/2,\ E_t=\|x_t\|^2,\ \delta_t=x_{t+1}-x_t\). For any fixed off-root set \(R\) put
\[
 u_t(i)=k_i(a_t x_t(i)-r_t|x_t(i)|)-m_t|x_t(i)|,\qquad
 s_t(R)=\sum_{i\in R}u_t(i).
\]
The assigned \(s_t\) is \(s_t(D_b)\), where \(D_h=\{i\ne0:x_h(i)<0\}\). Here \(D_t\) uses the current state before update \(t\). Define
\[
 M_t(R)=\sum_{R\setminus D_t}u_t(i)-\sum_{D_t\setminus R}u_t(i),\qquad
 d_t=E_{t+1}-E_t+\|\delta_t\|^2=2(1-\mu_t^2).
\]
The last equality is the midpoint energy law. In particular \(d_t\) can be negative. Retaining this sign matters before the positive part. [R314 independent audit, (3)-(6)](gpt-independent-audit-prime-signed-negative-work-314.md)

**Identity.** Put \(g_t=\langle k,x_t\rangle,\ e_t=g_t-(a_t-m_t)\). Then for every \(R\),
\[
 s_t(R)=M_t(R)+d_t+\rho_t,\qquad
 \rho_t=(a_t+r_t)(e_t/2-\Delta r_t)+2k_0-r_tm_t.                 \tag{1}
\]
To see this, off root the current negative mass is \((|x_t|-x_t)/2\). Since \(\sum_i x_t(i)=0\), its total is \((nm_t-a_t+r_t)/2\). Its pairing with \(k\) is \(((K\phi_t)(0)-g_t-k_0(a_t-r_t))/2\). On \(D_t\) the marked work equals \(-(a_t+r_t)\) times this pairing. Subtract the mean charge, insert \((K\phi_t)(0)=r_t+2\Delta r_t\), and use \(a_t^2-r_t^2=4\). Adding \(M_t(R)\) to the resulting identity \(s_t(D_t)=d_t+\rho_t\) gives (1). In particular an endpoint zero is excluded from \(D_b\), even if its earlier work was nonzero.

## A vanishing late error

Write \(\ell^2[c,b)\) for the counting norm in time and \(L_b=1+\log(2+b)\). Uniformly for the genuine fields in either orientation,
\[
 \|\rho\|_{\ell^2[c,b)}
 \ll L_b^2\big(c^{-1/4}+\sqrt{b/n}\big)=o(1).                    \tag{2}
\]
The argument needs a pointwise mean bound stronger than the power bound in R314. For any lag \(u\ge1\), its midpoint loss (4) and \(\|x_u\|^2\le2u\) give, for integers \(0\le v<w\),
\[
 2\sum_{t=v}^{w-1}|\mu_{t+u}-\mu_t|^2
 \le \|x_{v+u}-x_v\|^2\le 2u .                                  \tag{3}
\]
At any \(t\), compare the averages of \(\mu\) on the adjacent length-\(u\) intervals starting at \(t,t+u\). Their difference is at most one by (3) and Cauchy-Schwarz. Thus doubling the interval starting at \(t\) changes its average by at most \(1/2\). Starting with length one, double to the first power of two \(U\ge\max(1,t)\). The average there is at most \(\sqrt{(t+U)/U}\) by \(\sum_{j<t+U}\mu_j^2\le t+U\). It follows that \(\mu_t\ll1+\log(2+t)\), uniformly in the field. The orbit is defined for all times in this argument.

The genuine Jacobi column bound \(\|k\|_\infty\le\sqrt q/n\), \(\|\delta_t\|\le1\), and \(r_t=(K\phi_t)(0)-2\Delta r_t\) give \(a_t+|r_t|\ll1+\mu_t\). They also give \(|g_t|\ll\mu_t\) using \(\|x_t\|_1\le\|\phi_t\|_1\). Write \(z_t=\operatorname{arsinh}(r_t/2)\). R314 (5)-(6) give \(\|\delta_v\|^2\ll(1+v)^{-1/2}\) and \(2\sum_{t=v}^{b-1}|\Delta z_t|^2\le\|\delta_v\|^2\). Since \(r_t=2\sinh z_t,\ a_t=2\cosh z_t\), the derivatives on each interval between successive \(z\)'s are bounded by \(\max(a_t,a_{t+1})\). Hence
\[
 \|\Delta r\|_{\ell^2[v,b)}+\|\Delta a\|_{\ell^2[v,b)}
 \ll L_b(1+v)^{-1/4}.
\]
Equation (3) with \(u=1\), retaining \(\|\delta_v\|^2\) on its right, gives \(\|\Delta m\|_{\ell^2[v,b)}\ll n^{-1/2}(1+v)^{-1/4}\).

By symmetry and \(K^2=I-J\), \(2g_{t+1}=g_t+a_t-m_t\). Thus \(e_{t+1}=e_t/2-\Delta(a_t-m_t)\). Start at \(v=\lfloor c/2\rfloor\). The homogeneous term costs \(O(2^{v-c}L_b)\) in the late norm. The driven term costs at most \(2\|\Delta(a-m)\|_{\ell^2[v,b)}\) by the summable geometric kernel. Multiplying by the bounded-on-this-window factor \(a_t+r_t=O(L_b)\) pays the first term in (1) at cost \(O(L_b^2c^{-1/4})\). Finally \(|k_0|=1/n\) and \(|r_tm_t|\ll L_b^2/\sqrt n\). This proves (2).

## First unpaid term on the actual mask

One can also remove the within-block variation of \(d_t\) at vanishing cost. Partition \([c,b)\) into consecutive blocks of length \(H=\max(1,\lfloor c^{1/8}\rfloor)\) with a possibly shorter last block. For \(I=[v,w)\) put
\[
 d_I=\frac{E_w-E_v+\sum_{j=v}^{w-1}\|\delta_j\|^2}{w-v}.
\]
This is the exact block average of \(d_t\). For lag \(u<H\), (3) starting at \(c\) costs at most \(\|x_{c+u}-x_c\|^2\ll u^2 c^{-1/2}\) by the speed bound. Consequently \(\sum_{c\le t<b-u}|d_{t+u}-d_t|^2\ll L_b^2 u^2c^{-1/2}\), by the difference of the two squares of \(\mu\). Within each length-\(h\) block the variance sum is \(h^{-1}\sum_{i<j\in I}|d_i-d_j|^2\). Sum first over the full blocks, then apply the same bound separately with the actual final length. This proves
\[
 \|(d_t-d_{I(t)})_{c\le t<b}\|_2\ll L_b H c^{-1/4}=o(1).        \tag{4}
\]
Here \(I(t)\) is the block containing \(t\). Positive part and the norm are both 1-Lipschitz in the required comparisons. Combining (1)-(4) gives the unconditional partial estimate
\[
 \left|\sqrt{F_p}-
   \left(\sum_{I}\sum_{t\in I}[\,d_I+M_t(D_b)\,]_+^2\right)^{1/2}\right|
 \ll L_b^2(c^{-1/4}+\sqrt{b/n})+L_b H c^{-1/4}=o(1).           \tag{5}
\]
The same estimate holds with any fixed off-root receiver in both expressions. It allows the receiver to be chosen from the full orbit. No assumption on its additive or multiplicative structure enters the proof.

**Where the argument stops.** The norm inside (5) is unpaid. Even with zero mismatch, a positive production of \(\lambda/\sqrt T\) throughout \(T\le t<4T\), for fixed \(\lambda>0\), would contribute \(3\lambda^2\) to the unsmoothed sum of squares. It would require total energy increase plus movement of only \(3\lambda\sqrt T\) over those times. The R314 energy and speed bounds allow that scale. Realization of this profile on a prime orbit is unknown. The R318 multiplicity bound controls sites at a fixed Jacobi value. It gives no upper bound on this production across all values or on its signed sum with \(M_t(D_b)\). Conversely, on any interval \(J'\subset[c,b)\), (1)-(2) and Cauchy-Schwarz give
\[
 \sqrt{F_p}\ \ge\
 \frac{[\sum_{t\in J'}(d_t+M_t(D_b))]_+}{\sqrt{|J'|}}-o(1)
\]
for nonempty \(J'\). No such uniformly positive lower witness on a cofinal prime sequence was obtained. [R318 independent audit, items 6-7](gpt-independent-audit-mark-minus-mean-318.md)

## Evidence and disposition

At the three core sizes \(H=1\). The squared comparison norm in (5) reads \(0.96768,0.51452,0.27693\) on ordinary primes, \(2.16257,1.67024,1.43280\) on reversed squares, \(0.99735,0.51831,0.27803\) on reversed primes and \(1.95677,1.64309,1.42865\) on ordinary squares. The common production \(d_t\) alone gives post-\(T\) positive squared sums \(1.01789,1.09603,1.12264\) on the squares. It is exactly orientation invariant. Root corrections at \(c=3,4,5\) are still visible in the difference between the comparison readings and the full \(F\) in the table.

The checker takes two orbit passes, freezes the strict endpoint masks in the first, and forms site work, the signed mask difference and the root correction independently in the second. Reversal negates \(K,x_t,r_t\) and preserves the off-root site work. The three extra ordinary primes \(12289,65537,786433\) give \(F_p=0.516069,0.344518,0.216912\). Across all 18 rows the largest absolute residual in (1) is below \(1.6\cdot10^{-15}\), and the largest difference from an R318 signed prefix is below \(2.2\cdot10^{-14}\). All readings use binary64 endpoint signs. They establish no field-size limit. [Checker](paley-319-late-positive-increments-check.py) and [saved traces](paley-319-late-positive-increments-check.jsonl)

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  coordination/drafts/round-296-square-order-control-check.py \
  --square 103 317 1009 --prime 10009 100049 1032193
set -o pipefail
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-319-late-positive-increments-check.py \
  | cmp - research/paley-319-late-positive-increments-check.jsonl
~~~

If the unpaid norm tends to zero, the signed sum on \(D_b\) is bounded above by \(O(c)+\sqrt{b-c}\sqrt{F_p}=o(\sqrt T)\), using the R318 early-time bound. The high-degree bulk flux would still require a separate estimate. This draft proves neither payment. It pays no fixed positive fraction of R287 (7) and closes no registered branch. Under the exported decision rule I recommend parking R314 (10). [R319 mission](../coordination/missions/round-319/late-positive-increments-319.md) and [R287 signed target](gpt-signed-high-component-crossings-287.md)

Proved. Equation (5) bounds the combined error from the root correction and within-block variation by a quantity tending to zero. The limit of \(F_p\) remains open. Unaudited diagnostic.  
Retired. Positive mismatch work alone fails the orientation screen. Its late squared sums on the reversed squares are \(0.00438,0.000498,0.0000299\), while the full sums all exceed one.  
Next question ranked first. Does the actual ordinary-prime terminal negative energy \(N_{4T}=\sum_{i\in D_{4T}}x_{4T}(i)^2\) satisfy \(N_{4T}=o(\sqrt T)\) directly?
