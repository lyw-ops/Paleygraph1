# Independent audit of the R312 square critical comb margin

Author: Codex independent audit subagent. The opening outline was written using only the mission, before opening the frozen candidate or its cited research sources.

## Independent outline

Write (m_t=x_t(0)), (u_t=operatorname{arsinh}(m_t/2)), and let (eta=(r-1)/sqrt n). The summand in the proposed sufficient condition is (cosh(u_t-logeta)-1), with unique zero at (m_*=eta-eta^{-1}). Since (eta	osqrt2), (m_*	o1/sqrt2). A uniform positive fraction of times with (m_tle m_*-delta), or with (m_tge m_*+delta), would suffice for any fixed (delta>0). Conversely, vanishing average defect would concentrate (m_t) at (m_*) in time density. The cold initial value gives a fixed positive defect at time zero, but alone yields only an average of order (1/b).

A route to a lower bound is to rule out concentration near (m_*) using another identity of the genuine cold orbit. The subfield cosets and their signed witnesses are candidates for deriving a second constraint on the mark over a positive fraction of the time interval. The exact comb drift must be summed up to the specified endpoint. Once it yields signed bulk comb mass of order (b), Cauchy-Schwarz on the positive part over (O(r)) coordinates can give squared positive energy of order (b^2/rasympsqrt T). This requires checking the endpoint boundary term, the sign used to retain the one-sided mass, and the normalization of the genuine square witnesses. The reversal swaps the one-sided energies when the orbit is negated.

Every uniform estimate must apply to all sufficiently large odd prime powers (r). A field model for a particular characteristic, a running maximum, or a fixed-time departure from (m_*) would leave the mission's stated conclusion open. This outline identifies a sufficient condition and the scaling checks. It does not independently establish the quantitative departure from (m_*).

The original opening bytes are retained as required. Some mathematical
delimiters and commands in the opening were interpreted by the shell
wrapper during the first write. In standard notation, the proposed defect
is \(\cosh(u_t-\log\beta)-1\), with \(u_t=\operatorname{arsinh}(m_t/2)\),
\(m_t=x_t(0)\) and \(\beta=(r-1)/\sqrt n\). Its zero is
\(m_*=\beta-\beta^{-1}\to1/\sqrt2\). A fixed positive time fraction at
fixed positive distance from \(m_*\) would give the required defect
margin. The endpoint energy scale from comb mass of order \(b\) is
\(b^2/r\asymp\sqrt T\).

## Verdict on the frozen candidate

Frozen SHA-256 verified as
\`9648be5d8615d3a8d3ee49ab605c98902d527317a07e47b9fba0369f64d22bbb\`.
The mission's five prescribed source hashes also match. This is an
agent proof audit of that snapshot.

### Genuine arithmetic and endpoint calculation

**Supported.** All claims use the actual ordinary multiplier on
\(H=(\mathbb F_{r^2}^{\times})^2\), for every odd prime power \(r\).
The order-\((r-1)\) subfield unit group lies in \(H\). Both a unit
\(u\ne1\) of that subgroup and \(1-u\) are squares in the extension.
The annihilator \(C\) therefore has size \(m=(r+1)/2\), and
\(K\mathbf1_C=\mathbf1_C-(m/n)\mathbf1\). More generally
\(K D=D-J\) for the projection \(D\) averaging translations by \(C\).
On all of \(H\) the symbol is symmetric under inversion because
\(\chi(-1)=\chi(u)=1\), and its square is the indicator of the
nonidentity frequencies. This gives the real symmetric \(K\), \(Kj=0\),
\(K^2=I-J\) and the stated sector projections.

For a bulk character both lifts and their products with \(\chi\)
are nontrivial, so the two Jacobi sums have modulus \(r\). With zero
extension of the trivial character the two sums at the mark are both
\(-1\). Pairing \(k=Ke_0\) with \(\mathbf1_C\) then yields
\(\sum_{C\setminus\{0\}}k_i=1-(m-1)/n=(m-1)r/n\).
Every summand is at most \(r/n\), proving individual equality.
The identities for \(A,B\) and the bulk expression for \(B_i\) follow
from \(\beta m=\sqrt n\), \((\Pi_-)_{00}=1/2\) and
\((\Pi_+)_{00}=1/2-1/n\). In particular \(B\) vanishes on the nonmarked
comb sites. This is genuine square arithmetic in all odd characteristics.
Reflection \(x_t[-K]=-x_t[K]\) follows by induction from the even activation,
giving \(N_t[-K]=P_t[K]\).
[R308 witness normalization](gpt-review-direct-optimizer-energy-308.md#the-square-witnesses-and-their-two-contacts)

**Supported, inherited from R311.** The two pairings use
\(2(x_{t+1}-x_t)=K\phi_t-x_t\) with
\(K\mathbf1_C=\mathbf1_C-(m/n)\mathbf1\),
\(KA=A-j\) and \(KB=j-B\). They give (1) and the exact two-witness
increment. The midpoint identity yields
\(E_h+V_h=2\sum_{t<h}(1-\mu_t^2)\). Then
\(2(1-\mu_t)=(1-\mu_t^2)+(1-\mu_t)^2\) accounts for the two final
bulk-independent charges in (2). Centering replaces \(B-\beta e_0\)
by \(-\beta\Pi_+e_0\), so completing the square against \(E_h/2\)
costs at most \(\beta^2/4\). For every \(h\ge1\),
\(V_h\ge1-1/n\), giving the stated remainder
\((r-2)/(r^2-1)>0\) in (3). The second inequality in (3) follows from
\(2(\cosh s-1)\ge s^2\). Finally, since \(S_h>0\), Cauchy-Schwarz on the
nonmarked comb yields \(S_h\le\sqrt{(m-1)P_h}\) at that very endpoint.
[R311 calculation](gpt-one-sided-cold-energy-reduction-311.md#genuine-square-orders)

### Lag and dyadic endpoint test

**Supported with an attribution correction.** At a time lag \(u\),
\(D_{t+1}=(D_t+KG_t)/2\) and
\(D_{t+1}-D_t=(KG_t-D_t)/2\). The parallelogram identity and
\(\|KG_t\|^2=\|G_t\|^2-\|JG_t\|^2\) give the stated identity.
The sitewise activation loss is nonnegative, and its marked term in
\(\|D_t\|^2-\|G_t\|^2\) is \(8(\cosh(z_{t+u}-z_t)-1)\).
Telescoping with \(D_0=x_u\) gives (4) for any integers \(u,N\ge1\),
without a mark bound and also if \(N>u\).

The exact lag loss (4) is a direct specialization of Round 8's
(4), (5) and (7), retaining the exact initial energy in the latter
telescope. This is a duplicated estimate. Round 8 also used dyadic
averaging for the instantaneous constant-mode mass, a different
quantity. The R312 combination uses the marked angle, the actual
lag-dependent energy and R311's terminal witness.
[Round 8 exact two-time identity and telescoping](astra-iterate-8.md#2-every-lag-has-a-finite-loss-budget)

**Supported.** At \(N=u\), the difference \(a_{2u}-a_u\) is
\((2u)^{-1}\sum_{t<u}(z_{t+u}-z_t)\).
Cauchy-Schwarz in (4) therefore gives the constant \(1/(2\sqrt2)\)
in (5). For each power of two \(d\le L\), its telescoping sum bounds
\(|a_L-a_d|\) by \(\mathcal E(d,L)/(2\sqrt2)\).
Keeping the first \(L\) nonnegative squared terms of (3) at the endpoint
\(b\) gives \(\beta S_b\ge L|a_L-\log\beta|^2\) by Jensen.
Combining with the triangle inequality and the one-sided comb estimate
proves (6), including the empty sum if \(d=L\). It holds for every
integer horizon \(b\ge1\). At \(b=4\lceil n^{1/3}\rceil\) its prefactor
is \(\asymp\sqrt T\), since \(b/2<L\le b\),
\(\beta\to\sqrt2\), \(m-1\asymp r\), and \(r\asymp T^{3/2}\).

### Fixed-depth input and asymptotic deductions

**Supported, inherited input and transfer.** R197's accepted marked
statement is the convergence of the unscaled marked coordinate of the
zero-start averaged iteration at each fixed integer time \(t\), for
fixed \(\tau>0\), \(w_0=1\), \(w_i=\tau/n\) off the mark, over all
prime powers \(q\equiv1\bmod4\). The \(\sqrt n\) scaling in R197 belongs
to its bulk-model comparison. The marked statement has no such factor.
The accepted extension to all eligible prime powers includes the
fixed-characteristic sequences needed here. R197's arithmetic
semisimplicity requirement is included in its review correction and
holds for its objects as reviewed. The R197 theorem inputs are inherited
at their recorded review scope.

For the zero-floor transfer,
\[
 \|F_\tau(x)-F_0(x)\|
 \le\frac12\|\Phi_\tau(x)-\Phi_0(x)\|
 \le\sqrt{\tau(n-1)/n}\le\sqrt\tau .
\]
The mark is identical in both activation maps. Their 1-Lipschitz
property in counting norm gives an orbit distance of at most
\(t\sqrt\tau\). First send \(r\to\infty\) with fixed \(t,\tau\), then
\(\tau\downarrow0\). This proves \(z_t\to0\) for each fixed \(t\) and thus
\(a_d\to0\) for each fixed \(d\). R303 already records this transfer.
[R197 accepted scope](round-197-acceptance.json) and
[R303 zero-floor transfer](gpt-review-abel-sign-cone-303.md#6-square-controls--slow-window-transfer-proved-with-its-inherited-input)

**Supported.** For each fixed positive integer \(d\), the first \(d\)
summands in (3) tend to \(\cosh(\log\sqrt2)-1>0\) apiece, and
\(b\ge d\) eventually. Dividing their lower bound by \(\beta\) gives the
stated liminf with coefficient \(2d/\sqrt2\). The arbitrariness of \(d\)
proves \(S_b\to\infty\), and Cauchy-Schwarz gives
\(rP_b\ge r S_b^2/(m-1)\to\infty\), hence also \(rN_b[-K]\to\infty\).
This is rate-free and uses the inherited R197 fixed-depth result.
It applies to every sequence of odd prime powers \(r\to\infty\).

**Supported as a conditional criterion.** Set
\(c_*=2\sqrt2\log\sqrt2\). In (7), the inner limsup is nonincreasing in
fixed dyadic \(d\); it is defined using sufficiently large \(r\) that
\(d\le L\). If the outer limit is strictly smaller than \(c_*\), choose
one fixed \(d\) for which the inner limsup has a strict deficit. Then
\(a_d\to0\), \(\log\beta\to\log\sqrt2\), and the bracket in (6) is
uniformly positive for all sufficiently large eligible \(r\).
Thus \(P_b\gg\sqrt T\) and the same holds for reversed \(N_b\).
The proposed upper estimate \(E_u\le C(u^{1-\delta}+u^2/r)\),
with absolute \(C,\delta>0\), would suffice even just at the listed
dyadic scales: the two geometric sums are
\(O_{C,\delta}(d^{-\delta/2})\) and \(O_C(\sqrt{b/r})\).

**Supported as a necessary condition for failure.** If
\(P_b/\sqrt T\to0\) along a cofinal genuine-square subsequence,
then \(0<S_b/b\le\sqrt{(m-1)P_b}/b\to0\) because
\(b^2/(m-1)\asymp\sqrt T\). Jensen in (3) gives
\(|a_L-\log\beta|\to0\). For each fixed dyadic \(d\), use (5) and
\(a_d\to0\) to get \(\liminf\mathcal E(d,L)\ge c_*\) along the same
subsequence. To diagonalize, choose increasing dyadic \(d_k\) and
subsequence thresholds beyond which \(d_k<L\) and
\(\mathcal E(d_k,L)\ge c_*-1/k\). Holding \(d(r)=d_k\) between
successive thresholds gives the growing cutoff. The number of summands
is at most \(\log_2 b\), so one actual dyadic prefix \(u\in[d(r),L)\)
satisfies \(E_u/u\gg(\log b)^{-2}\). This costs total energy, including
the mark, and is neither a lower bound on \(P_u\) at that scale nor a
sufficient condition for failure. The bound \(E_u\le2u\) follows from the
midpoint balance. The R311 reversed-work bound controls a prefix
maximum from below and provides no estimate of (7).

**Inconclusive for the mission's critical bound.** This audit establishes
the endpoint divergence below the requested scale and the two dyadic
implications, with no additional hypothesis in their stated scope.
The critical lower bound or a cofinal counterexample, the ordinary
square upper control, the genuine-prime estimate and the ordinary theta
limit remain open. No new numerical evidence is supplied by the frozen
candidate. Its substantive claims follow by proof and inherited results,
so there is no candidate computation to replay.
