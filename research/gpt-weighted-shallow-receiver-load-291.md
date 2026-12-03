# R291 · Weighted rotations of the shallow receiver

Independent investigator report for `weighted-shallow-receiver-load`, under `cand:delayed-window-negative-tail`. Fixed-\(M\) vanishing is reduced to one signed correlation of distinct receivers at high-order rotations in (4). The two-window alternative in (7) keeps at most \(O_M(k^2G^2)\) order/class pairs. Both estimates use the R290 independent audit and coordinator snapshot.

## Analytic setting

Use the genuine prime, zero-start midpoint trajectories of R290, with common unit mark, cold bulk floor zero and warm bulk floor \(1/(nT)\). Fix \(\eta,\varepsilon,c_*,C_*>0\), \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N_T=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\) and \(\theta=\eta(b-a_0)/\sqrt n\). Require \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\) and the actual hinge \(H\ge\varepsilon N_T\). All norms are counting norms. Each estimate is on qualifying primes at fixed sufficiently large \(M\) before the outer limit in \(M\).

Let \(\mathcal D=\mathscr D_\sharp\) be precisely the surviving exact orders of R289 and \(k=|\mathcal D|\le T^{o(1)}\). A sum over the empty bank is zero. Use \(U=A_b-A_{a_0}\), the actual \(a=\mathbf1_E m_0\), original positive-row Schur selector \(\nu\), inclusive early lag mean \(f\), and the original \(J'\). Only in the bank set \(\tau=(\nu Kf)\mathbf1_{\theta<r\le G\sqrt{k}\,\theta}\), with \(r=-x_b\) on the receiver support. We have \(\|\tau\|=O(1)\), \(\|\tau\|_1^2\le |S|\|\tau\|^2=O(\sqrt n)\), and \(\epsilon_E=\sqrt T\,|E|/n=O_M(1)\). All complementary probes retain the full receiver and original bank. [R290 audit](gpt-independent-audit-290.md)

The requested quantity is \(\Lambda_{\rm load}=\sum_{e\in\mathcal D,c\bmod e}V_{e,c}\|\mathbf1_{c+e\mathbb Z}K\tau\|^2\). For each order \(e\), let \(V_{e,c}\) be the actual variance of \(a\) on the class \(c\pmod e\), normalized by \(e/n\), and \(v_e(\ell)=e^{-1}\sum_c V_{e,c}\exp(-2\pi i\ell c/e)\). Thus \(v_e(0)\le |E|/n\), \(|v_e(\ell)|\le v_e(0)\), and \(0\le V_{e,c}\le1/4\). With \(e_m(z)=\exp(2\pi iz/m)\), define
\[
 H_e(h,u)=\sum_{\ell=1}^{e-1}v_e(\ell)e_e(\ell u)J_h(\ell n/e),\qquad
 J_h(\kappa)=n^{-1}\sum_\xi s(\xi)s(\xi+\kappa)e_n(-\xi h).
\]
Here \(s(\xi)=\chi_p(1-g_*^{2\xi})\). The complex exponential is on the cyclic index group. The two-shift identity of R290 (5) gives exactly
\[
 \Lambda_{\rm load}=\sum_e v_e(0)\|P\tau\|^2+
 \sum_{e,h,q}\tau_{q+h}\tau_q H_e(h,q),\qquad P=I-jj^*,\quad j=\mathbf1/\sqrt n .
 \tag{1}
\]
Conjugate frequencies make the kernel real. The first term is \(O_M(k/\sqrt T)\). The \(h=0\) part of the second is \(O_M(k/\sqrt n)\), since \(|J_h(\kappa)|\le 2\sqrt p/n\) at every nonzero rotation and \(\sum_{\ell\ne0}|v_e(\ell)|\le e\epsilon_E/\sqrt T\). Both vanish over the entire bank. Thus any fixed-\(M\) nonvanishing must be carried by **distinct receivers at nonzero rotations**. Taking the absolute value of each summand here costs up to \(O_M(k\|\tau\|_1^2/\sqrt n)\). The available support count permits decision size even for one order. [R290 covariance report, Lemma 4](native-claude-bad-order-signed-covariance-290.md)

## Analytic localization of the off-diagonal sum

Lift the variances to a *single* weight on the cyclic group,
\[
 W_V(i)=\sum_e V_{e,i\bmod e},\quad \bar W_V=n^{-1}\sum_iW_V(i),\quad m_V=W_V-\bar W_V.
\]
Write \(b_\kappa=\sum_{e:\,\kappa=\ell n/e}v_e(\ell)\) for \(0<\kappa<n\), with \(1\le\ell<e\). A rotation present in several grids has its coefficients added before taking its modulus. Define
\[
 H(h,q)=\sum_{\kappa\ne0} b_\kappa e_n(\kappa q)J_h(\kappa)
       =(K\operatorname{diag}(m_V)K)_{q+h,q}.
 \tag{2}
\]
The second equality follows by expanding two kernel columns. In particular \(H(h,q)=H(-h,q+h)\) is real. Put \(B=\sum_{\kappa\ne0}|b_\kappa|\) and \(D_2=n^{-1}\sum_i m_V(i)^2\). We have
\[
 B\le\sum_e(e-1)v_e(0)\le k\epsilon_E,\qquad
 D_2\le (k/4)\bar W_V\le k^2\epsilon_E/(4\sqrt T).
\]
The following two estimates cost the same small variance but use different sums.
\[
 \begin{aligned}
 \frac1n\sum_q |H(h,q)|^2
   &=\sum_{\kappa\ne0}|b_\kappa|^2 |J_h(\kappa)|^2
     \le (4p/n^2)D_2 &&\text{for every }h,\\
 \sum_h |H(h,q)|^2
   &\le\|m_V K\delta_q\|^2\le L_K^2 D_2 &&\text{for every }q.
 \end{aligned}                                                     \tag{3}
\]
The first line uses Parseval on the coalesced rotations. The second uses the counting-norm contraction of \(K\) and the genuine flat column bound \(\sqrt n\,|K_{iq}|\le L_K=O(1)\). No averaging over or independence of physical orbits occurs.

Low-order rotations also have a uniform payment. Let \(d(n)\) be the divisor count and, for \(k>0\), let
\[
 R_0=\left\lfloor\sqrt T/(k\,d(n)\,G)\right\rfloor .
\]
Every \(|b_\kappa|\le k|E|/n\) and \(|\rho_\tau(\kappa)|=|\sum_i e_n(\kappa i)(K\tau)_i^2|\le\|K\tau\|^2\). There are at most \(d(n) R_0\) nonzero frequencies of order at most \(R_0\), by counting \(\varphi(d)\le d\) for each divisor. Deleting their **whole** contributions costs at most \(\epsilon_E\|K\tau\|^2/G\). This eliminates every rotation of exact order below a cutoff \(T^{1/2-o(1)}\), including rotations shared by different retained grids. It changes no bank projection. The case \(k=0\) is settled directly.

Use \(H_>(h,q)\) for (2) with just \(\mathrm{ord}(\kappa)>R_0\), still excluding zero. Its lifted real weight has Fourier coefficients \(b_\kappa\) on these rotations and zero elsewhere. Both (3) bounds still hold, since this Fourier restriction only decreases \(D_2\) by Parseval. Define \(\mathcal X=\{(q+h,q):h\ne0,\ |H_>(h,q)|>1/(G\sqrt n)\}\), before restricting to receiver sites. On any *fixed displacement* there are at most \(4pG^2D_2\) exceptional base points. At any *fixed site* there are at most \(nL_K^2G^2D_2\) exceptional partners, in either orientation. Both bounds are \(O_M(nk^2G^2/\sqrt T)=o(n)\). On all discarded distinct pairs together the absolute contribution of \(H_>\) is at most \(\|\tau\|_1^2/(G\sqrt n)=O(1/G)\). Thus for
\[
 \mathcal C_{\rm rot}=\sum_{(r,q)\in\mathcal X}\tau_r\tau_q\,
   \operatorname{Re}\sum_{\substack{\kappa\ne0\\\mathrm{ord}(\kappa)>R_0}}
          b_\kappa e_n(\kappa q)J_{r-q}(\kappa)
\]
we obtain the **two-sided additive comparison**
\[
 |\Lambda_{\rm load}-\mathcal C_{\rm rot}|
 \le \bar W_V\|P\tau\|^2+\epsilon_E\|K\tau\|^2/G
 +(2\sqrt p/n)B\|\tau\|^2+\|\tau\|_1^2/(G\sqrt n)=o_M(1).              \tag{4}
\]
This covers a completely uniform variance weight or an empty receiver. There is no division by receiver mass. Even for growing \(k\), fixed-\(M\) vanishing of the full unsigned load is equivalent to vanishing of this one *signed*, off-diagonal scalar.

A quantitative distinction from support counting follows. If \(\Lambda_{\rm load}\ge\delta>0\) along a subsequence, then, eventually,
\[
 \delta/2\le (2\sqrt p/n)B\|\tau\|^2
 \sqrt{\#\big(\mathcal X\cap(\operatorname{supp}\tau)^2\big)} .
 \tag{5}
\]
Indeed apply Cauchy–Schwarz to the ordered exceptional pairs, using \(\sum_{r,q}\tau_r^2\tau_q^2=\|\tau\|^4\). Thus at least \(\gg_{M,\delta} n/k^2\) **actual ordered pairs** must lie on this graph. A support of size comparable to \(\sqrt n\) can pass the load test if it has \(o(n/k^2)\) such incidences. Conversely even that many incidences give no lower sign bound. The step that prevents unconditional payment from (3) is restriction of its uniform counting measure to \((q+h,q)\in(\operatorname{supp}\tau)^2\). Its site-degree bound can exceed the *whole* receiver support. A uniform translate of \(\tau\) against frozen \(W_V\) would have mean load \(\bar W_V\|P\tau\|^2\). Translating a physical marked orbit translates its mask too and leaves its load unchanged.

## Analytic signed test on the two genuine windows

Set \(D=aK\tau\), \(P_\sharp=P^-_{\mathcal D}\), and \(F_b=A'_{b,m_b},\ F_a=A'_{a_0,m_a}\), where each backward mean includes the times \(t-m_t,\ldots,t-1\). Let \(\Delta F=F_b-F_a\), \(\Pi_e\) project onto all frequencies of exact order \(e\), and \(\sigma_e(x)=\sum_{\xi:\,\mathrm{ord}(\xi)=e}s(\xi)e_n(\xi x)\). Calculate from the very same classes
\[
 \begin{split}
 F^t_{e,d}&=\sum_{j\equiv d\;(e)}F_t(j),\qquad
 L^t_{e,c}=\frac1n\sum_{d\bmod e}\sigma_e(c-d) F^t_{e,d},\\
 \omega_{e,c}&=\sum_{i\equiv c\;(e)}(a_i-\bar a_{e,c})(K\tau)_i,\quad
 d_{e,c}=\sum_{i\equiv c\;(e)}D_i,\quad
 \lambda_{e,c}^2=\|\mathbf1_{c+e\mathbb Z}K\tau\|^2 .
 \end{split}
\]
Thus \(L^t_{e,c}\) is the class value of \(K\Pi_e F_t\). With \(S_\sharp[\tau]=\langle R_{J'}D,P_\sharp U\rangle\), the finite equality is
\[
 S_\sharp[\tau]= e_J[\tau]+\langle P_\sharp D,U-\Delta F\rangle
 +\langle P^+_{\mathcal D}D,Q_+\Delta F\rangle
 +\sum_{e,c} d_{e,c}(L^a_{e,c}-L^b_{e,c}).                       \tag{6}
\]
Indeed \(P^-_e-P^+_e=-K\Pi_e\) on each exact-order block. The spatial correction is \(e_J[\tau]=-\langle I_{J'}\beta_J[\tau],P_\sharp U\rangle\), where \(\beta_J[\tau]=(I_{J'}^*Q_-I_{J'})^{-1} I_{J'}^*Q_-D\) uses the frozen sites and the new *bank input*. It is \(O(N_T T^{-1/2+o(1)})\). The formula retains a minus on the terminal convolution and a plus on the prefix convolution. Every projection is on the specified union or on a single exact order. [R289 windows and spatial correction](gpt-independent-audit-289.md)

Take \(m_a=m_b=\lceil\sqrt T/G^2\rceil\) for sufficiently large \(T\). The two middle terms in (6) cost \(O(N_T/G)\) together by the lag and positive-sector window estimates. Also \(\|\Delta F\|\le\|U\|+2\sqrt{2m_b}=O(N_T)\). Put \(B_e=K\Pi_e(F_a-F_b)\). Disjoint exact orders give \(\sum_e\|B_e\|^2\le\|\Delta F\|^2\). The error on replacing \(d\) by \(\omega\) in (6) is \(\sum_e\langle\tau,K((\mathcal A_ea)B_e)\rangle\), where \(\mathcal A_e\) averages on residue classes. The second vector in each pairing is \(e\)-periodic, with norm at most \(\|B_e\|\). Its infinity norm is at most \(\sqrt{e/n}\|B_e\|\). The total error is therefore bounded by \(\|\tau\|_1(\sum_e e/n)^{1/2}\|\Delta F\|=O(\sqrt k\,T^{-1/4})\).

There is a direct signed reduction even if the load persists. For \(k>0\) keep just the class pairs
\[
 \mathcal H=\{(e,c):V_{e,c}>1/(kG^2),\ \lambda_{e,c}^2>1/(kG^2)\}.
\]
For the discarded classes with small variance, \(\sum V_{e,c}\lambda_{e,c}^2\le\|K\tau\|^2/G^2\). For those with small load the sum is at most \(\epsilon_E/G^2\), since \(\sum_{e,c}V_{e,c}\le k\epsilon_E\). On any family \(\mathcal I\) of classes, the Cauchy–Schwarz cost is
\[
 \left|\sum_{\mathcal I}\omega_{e,c}(L^a_{e,c}-L^b_{e,c})\right|
 \le \|\Delta F\|\left(\sum_{\mathcal I}V_{e,c}\lambda_{e,c}^2\right)^{1/2}.
\]
This uses \(|\omega_{e,c}|^2\le (n/e)V_{e,c}\lambda_{e,c}^2\) and block orthogonality for the factor \(\sum (n/e)|B_e(c)|^2\). Consequently
\[
 S_\sharp[\tau]= e_J[\tau]
    +\sum_{(e,c)\in\mathcal H}\omega_{e,c}(L^a_{e,c}-L^b_{e,c})
    +O_M(N_T/G+\sqrt k\,T^{-1/4}).                                  \tag{7}
\]
There are at most \(\epsilon_E k^2G^2\) such order/class pairs over the full bank. Equation (7) permits payment by cancellation between the two real endpoint windows, between classes or across orders. A nonpositive sum on the retained list up to \(o_M(N_T)\) suffices for a one-sided bank payment. Its sign for the qualifying trajectories is open. Replacing the class mass differences by their two separate absolute bounds loses precisely this possible cancellation. The divisor-closure identity \(\mathcal A_d-jj^*\) was never applied to the residual union.

## Charged comparison

R290's depth error for the bank is \(O_M(N_T/G)\). Its unshortened complement, prefix and mark response still give the outstanding comparison
\[
 \limsup_{M\to\infty}\limsup_{p\to\infty,\ p\ \mathrm{qualifying}}
 N_T^{-1}[S_\sharp[\tau]+W_{\rm pre}-\Theta+\langle Z_m,w\rangle-V_{\rm rem}]_+=0 .
\]
A vanishing load pays the bank in absolute value by R290 (3) after dividing by \(N_T\) and using \(\|P_\sharp U\|=O(N_T)\) and \(\|\tau\|_1(\sum_e e/n)^{1/2}=o(1)\). Equation (7) can instead be substituted with its sign in the joint test. The marked identity \(W_{\rm int}-V=\langle Z_m,w\rangle-V_{\rm rem}\) keeps the true signed prefix boundary. Either separate bank payment leaves the comparison with \(W_{\rm pre}-\Theta+\langle Z_m,w\rangle-V_{\rm rem}\).

The original score is \(Z_{287}-P_M^*=+U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C}b_{d(y)}(y)\,dy-P_M^*\), with the complete price \(P_M^*=\Theta+V-\langle A_{a_0},l_B\rangle+\langle A_b,l_D\rangle\) charged once. The bank uses zero of it. In \(X_\Xi-P_M^*-\mathcal V-2(Z_{287}-P_M^*)\), the transfers retain \(+2E_{\rm few}+2E_{287}\), and the original slack is \(\mathcal V=\sum_{i\in S}v_i(([z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+)\). Every receiver row, including \(z_i\le0\), keeps its price and slack. The original norm activity or signed substitute, pre-\(3T\) drift, first-rectangle and Schur hypotheses still govern downstream implications. [R287 signed transfer](gpt-signed-high-component-crossings-287.md) · [R290 audit](gpt-independent-audit-290.md)

## Finite interval evidence

The [1024-bit Arb checker](paley-291-weighted-shallow-receiver-load-verify.py) rebuilds the R290 main controls at \((p,\eta,M)=(53,119/1000,4),(97,1/200,2),(181,119/1000,2)\). It derives \(J'\) from the full receiver before applying the depth cut. In all three controls the only tested order is 2. The R288 good test fails even with \(\Gamma_2=0\), and \(M^-_2=1\) exceeds the R289 cutoff. Thus \(k=1\) even at \(97\), where the negative sector of order 2 is empty. These small controls use illustrative early lags. The prescribed asymptotic early block is empty at these sizes.

For all three primes the **prescribed shallow hinge is empty for every positive threshold** at these fixed orbit times. Indeed a nonzero shallow hinge row with \(k=1\) requires
\[
 |x_{a_0}(i)|+\Omega_i < r_i-\theta \le (1-1/G)r_i,
 \qquad \Omega_i=\sum_{a_0<s<b}c_s(i).
\]
Over every off-mark site the checker certifies a positive lower bound for \(|x_{a_0}(i)|+\Omega_i-(1-1/G)r_i\), extending \(r_i=-x_b(i)\) to all sites for this test. The respective minima exceed \(0.13452,0.16962,0.06465\). These quantities use just the trajectories and are independent of \(\eta\) and \(M\). In particular the three prescribed load and signed-window rows are exactly zero. This is a finite orbit constraint with its own proof, and gives no decay rate on qualifying growing primes.

To exercise the phases and signs at nonzero load, a separate **widened finite control** uses orders \(\{2,6,10\}\) at \(181\), hence also the corresponding wider depth cutoff with \(k=3\). It has two shallow receivers and shared rotations, and the union omits divisors 3 and 5. Both real backward means use length two. The following are rounded from the archived interval enclosures.

| Weighted square or signed pairing | Contribution |
|---|---:|
| Zero rotation | 0.04418441251 |
| Nonzero rotations, coincident receivers | +0.00022176490 |
| Nonzero rotations, distinct receivers | −0.00041512492 |
| Actual weighted load for the widened control | 0.04399105249 |
| Terminal convolution with its minus sign | +0.00932771235 |
| Prefix convolution with its plus sign | −0.00160058611 |
| Lag error | −0.00415780039 |
| Positive-sector window term | −0.00661826598 |
| Spatial correction | −0.00004781981 |
| Compressed signed pairing | −0.00309675994 |

The checker compares the phase expansion with physical kernel columns, verifies both slice estimates (3) on every displacement and site, and compares (6) with an independent evaluation using the frozen compressed projection. It also checks the bound on the omitted class covariance preceding (7). Every asserted equality residual encloses zero with absolute upper bound below \(10^{-50}\). At these sizes \(R_0=0\). The nontrivial high-order cutoff and the growing-\(k\) conclusion are analytic. In the widened control both the exceptional receiver-pair count and the retained heavy-class count are zero at the stated cutoffs. Its finite errors and mean contribution are visible in the table. [Seven interval records](paley-291-weighted-shallow-receiver-load-interval.jsonl)

**Floating point.** The table displays rounded interval results. No float-based inference enters the tests.

**Model results.** The widened control changes only the specified order list and resulting depth width on a finite physical orbit. R290's separate static product-symbol construction has no second genuine endpoint or orbit-generated receiver at decision scaling. It supplies no asymptotic sign or lower bound here. [R290 independent audit](gpt-independent-audit-290.md)

## Replay

From the repository root, these commands verify the assignment's source bytes, rerun the interval checks and parse the report. The checker also verifies the two acceptance records' proof-and-code hash maps. The byte comparison includes the outward decimal radii.

~~~sh
set -o pipefail
python3 -B - <<'PY'
from hashlib import sha256
from pathlib import Path
import re
base = Path("coordination/missions/round-291/weighted-shallow-receiver-load")
mission = base.with_suffix(".md").read_text()
brief = base.with_suffix(".brief.md").read_text()
refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission, re.M)
refs += re.findall(r"(coordination/checkpoints/round-290\.md) \(SHA-256 ([0-9a-f]{64})\)", brief)
refs += [re.search(r"Coordinator record: (\S+)\nRecord SHA-256: ([0-9a-f]{64})", mission).groups()]
assert len(dict(refs)) == 8
for name, digest in refs:
    assert sha256(Path(name).read_bytes()).hexdigest() == digest, name
PY
.venv/bin/python -B research/paley-291-weighted-shallow-receiver-load-verify.py |
  cmp - research/paley-291-weighted-shallow-receiver-load-interval.jsonl
pandoc -f markdown+tex_math_single_backslash -t json \
  research/gpt-weighted-shallow-receiver-load-291.md > /dev/null
~~~

## Verdict

**Fixed-\(M\) vanishing of the actual aggregate and the signed joint payment remain open.** Equation (4) pays the zero rotation, low-order rotations, coincident receivers and all small off-diagonal coefficients over the entire retained bank. Equation (5) gives a necessary incidence count for any failure. Equation (7) keeps the signed endpoint difference on at most \(O_M(k^2G^2)\) order/class pairs and retains the spatial correction. The finite checks establish neither persistent load nor a signed debit on a qualifying prime family.

**One ranked next estimate.** Bound \(\mathcal C_{\rm rot}=o_M(1)\) on the actual shallow receiver at each sufficiently large fixed \(M\), with the coalesced coefficients, rotation cutoff and physical exceptional pairs of (4). This is equivalent to the requested unsigned load estimate. The available pointwise Weil and support bounds stop at (5). The outstanding input is cancellation or insufficient incidence of the orbit's own weighted receiver pairs on that graph. Even payment of this bank leaves the signed marked-plus-prefix comparison under the complete original price.
