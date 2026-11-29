# R245 width sublevels for the stationary mixed-root overlap

The relative mixed-root estimate reduces to a signed sum on the actual positive-floor small-amplitude coordinates. A hard width-sublevel bound gives a second sufficient test and controls the discarded contribution by the actual damping. A fixed-prime contact-order estimate proves convergence as the floor tends to zero, with constants depending on the prime. The required uniform estimate at a polynomial floor remains open. [R245 mission](../coordination/missions/round-245/weighted-root-overlap.md)

## Relative overlap and the soft amplitude cutoff

Use the genuine stationary family of R242 and R244 for eligible primes \(p\equiv1\pmod4\). Put \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_*=\frac12\log(4T+1)\), \(I=[t_*-1/16,t_*]\), \(r=e^{-2t}\), and \(r_*=e^{-2t_*}\). All norms count coordinates unless the measure \(dt\) on widths is specified. Use only the positive stationary floor \(\tau=T^{-B}\) for fixed \(B\ge8\), with bulk weight \(\omega=\tau/n\), and keep the original orbit's floor at \(1/T\). Here \(E(t)=\|w^\tau(t)\|^2\), \(E_*=E(t_*)\), and we restrict the relative statements to a subsequence with \(E_*\gtrsim\sqrt T\). The candidate \(\texttt{cand:stationary-mixed-root-relative-overlap}\) asks for
\[
 \|\Theta\|_{L^2(I,dt)}=o(r_*^2 E_*^2),\qquad
 \Theta=\sum_{i\ne0}G_i f_{+,i}f_{-,i},\qquad
 G_i=(C_+C_-)_i=\frac{\tau/n}{(w_i^\tau)^2+4\tau/n}.
\]
The rooted quantities \(f_s=N_s^{-1}q_s\), \(\mathcal Z_s=\langle q_s,f_s\rangle/4\), and \(\mathcal D_s=r^2\|f_s\|^2/4\) use the genuine paired soft masks. Let \(D_b=\sum_s b_s\mathcal D_s\), with the R244 \(b_s=a_s^2\asymp1\). By R233 the centered row \(q\) of norm \(k=\sqrt{rE}/\rho\) satisfies \(\|q'\|\le k\), so \(k(t)\asymp k(t_*)\) on \(I\) by the differential inequalities for its norm. Consequently \(E(t)\asymp E_*\) and \(r(t)\asymp r_*\). Pairing \(N_s f_s=q_s\) with \(f_s\) gives \(\mathcal D_s\le\mathcal Z_s\). R242 (4) and \(g,a_s\asymp1\) give \(\mathcal Z_s\lesssim 1+E\) on this floor schedule. The R244 scalar cancellation gives \(|\Theta|\lesssim r(1+E)+\sqrt\tau/r\). In particular, uniformly on \(I\),
\[
 \|f_+\|\|f_-\|\lesssim r_*^{-2}D_b,\qquad
 D_b\lesssim E_*,\qquad |\Theta|\lesssim r_* E_*.
 \tag{1}
\]
The last bound uses \(E_*\gtrsim\sqrt T\) and \(B\ge8\). [R233 speed](gpt-positive-floor-root-drift-233.md#the-weighted-log-and-the-width-difference-estimate) · [R242 rooted estimate](gpt-soft-damping-all-amplitudes-242.md) · [R244 scalar cancellation](gpt-soft-ridge-coercivity-244.md#size-of-the-remaining-mixed-root-term)

For \(L=L(T)\to\infty\) take
\[
 a_L=L\sqrt{\frac{\tau}{n r_*^4 E_*}},\qquad
 \Lambda_L(t)=\{i\ne0:|w_i^\tau(t)|\le a_L\},\qquad
 \Theta_L(t)=\sum_{i\in\Lambda_L(t)}G_i f_{+,i}f_{-,i}.
\]
Outside \(\Lambda_L(t)\), \(G_i\le \tau/(n a_L^2)\). Thus at each width
\[
 |\Theta(t)-\Theta_L(t)|
 \lesssim \frac{\tau}{n a_L^2 r_*^2}D_b(t)
 = L^{-2} r_*^2 E_* D_b(t)
 \lesssim L^{-2}r_*^2 E_*^2.
 \tag{2}
\]
The relative \(L^2\) candidate is equivalent to the same rate for the signed sum \(\Theta_L\). For instance \(L=E_*^{1/4}\) gives \(a_L=o(\sqrt{\tau/r_*})\) because \(n r_*^3\asymp1\). This soft cutoff does not require hard signs to be stable. It leaves the actual pairing of the two probes on \(\Lambda_L(t)\).

## A hard width-sublevel test

Let \(w^0(t)\) be the actual zero-floor row at the same width and
\[
 m(t)=\min_{i\ne0}|w_i^0(t)|,\qquad
 \mu_p(a)=|\{t\in I:m(t)\le a\}|.
\]
By R243 (2), \(\|w^\tau-w^0\|_\infty\lesssim\sqrt{\tau/r_*}\). Fix an absolute \(C_0\) at least twice the implied constant and put \(a=C_0\sqrt{\tau/r_*}\). At every width with \(m(t)>a\), each \(|w_i^\tau|\ge |w_i^0|/2\), hence \(\max_{i\ne0} G_i\lesssim r_*/n\). The first bound in (1) yields
\[
 |\Theta(t)|\lesssim \frac{D_b(t)}{n r_*}
 \lesssim \frac{E_*}{n r_*}\qquad(m(t)>a).
 \tag{3}
\]
In particular \(r^{-1}|\Theta|\lesssim r_* D_b\) there, so the R244 error contributed by \(\Theta\) is absorbed by a vanishing fraction of the damping on these widths.

On the other widths use the pointwise signed bound in (1). Since \(n r_*^3\asymp1\) and \(|I|=1/16\), this proves
\[
 \frac{\|\Theta\|_{L^2(I)}}{r_*^2E_*^2}
 \lesssim \frac{1}{E_*}+\frac{\sqrt{\mu_p(C_0\sqrt{\tau/r_*})}}{r_*E_*}.
 \tag{4}
\]
Thus \(\mu_p(C_0\sqrt{\tau/r_*})=o((r_* E_*)^2)\) suffices. A width-sublevel rate \(o(T^{-1})\) suffices uniformly on all the specified subsequences, and is the condition obtained from (4) at \(E_*\asymp\sqrt T\). One may instead retain the actual signed product on the exceptional widths. Inequality (1) gives
\[
 \int_{\{m\le a\}}|\Theta|^2\,dt
 \lesssim r_*E_*\int_{\{m\le a\}}|\Theta|\,dt .
\]
An \(o(r_*^3E_*^3)\) bound on the latter integral also suffices, by (3). These tests give sufficient conditions in terms of true hard widths and the actual soft product, respectively. [R243 floor comparison](gpt-thin-floor-hard-transport-243.md#actual-stationary-family-and-observations) · [R244 pointwise absorption](gpt-soft-ridge-coercivity-244.md#strict-absorption-with-the-defect-kept)

For example, if one proves \(\mu_p(a)\lesssim T^A a^\beta\) at the relevant cutoffs for fixed \(A\ge0,\beta>0\), then any fixed \(B\ge8\) with \(B>1+2(A+1)/\beta\) gives the required \(o(T^{-1})\). A sufficient way to obtain that sublevel estimate is a bound \(\sum_{i\ne0}\int_I |w_i^0(t)|^{-\beta}\,dt\lesssim T^A\), by the union and Markov inequalities. The existence of such a uniform negative-moment bound is not established here.

## Fixed-prime contact order and loss of uniformity

For fixed \(p\), R243 (5) writes the normalized hard row on each compatible spatial sign branch as a rational function of \(\delta=\tanh t\), with nonzero coordinate numerator polynomial \(P_i^D\) of degree at most \(n-1\). Define \(m_p\ge1\) to be the largest multiplicity of a real root on \(\tanh I\) among these polynomial numerators over all bulk coordinates and masks, taking \(m_p=1\) when there are no such roots. For fixed \(p\) there are finitely many of these polynomials. A neighborhood of each root contributes length \(O_p(a^{1/m_p})\) to the sublevel set for \(|w_i^0|\le a\), by factorization about the root, uniform boundedness of the finitely many determinants, and the smooth change from \(\delta\) to \(t\). On the compact complement the polynomial absolute values have a positive minimum. Therefore \(\mu_p(a)\lesssim_p a^{1/m_p}\) for small \(a\).

At fixed \(p\), the resolvent norm and all probe norms are bounded uniformly as \(\tau\downarrow0\), since \(r\) is bounded below on \(I\). If \(m(t)>C_p\sqrt\tau\), the state comparison gives \(|\Theta(t)|\lesssim_p \tau/m(t)^2\), and elsewhere \(|\Theta(t)|\lesssim_p1\). The contribution to \(\|\Theta\|_{L^2}^2\) from \(\{m\le C_p\sqrt\tau\}\) is \(O_p(\tau^{1/(2m_p)})\). On the dyadic band \(2^j C_p\sqrt\tau<m\le 2^{j+1}C_p\sqrt\tau\), use the squared pointwise bound \(O_p(2^{-4j})\) and measure \(O_p(2^{j/m_p}\tau^{1/(2m_p)})\). The sublevel bound extends to all \(a\) by enlarging the fixed-prime constant. Summing in \(j\ge0\) gives
\[
 \|\Theta\|_{L^2(I)}\lesssim_p\tau^{1/(4m_p)}.
 \tag{5}
\]
This rate concerns each fixed prime. The available bound \(m_p\le n-1\) and the possible prime dependence of the constants do not give the estimate at any fixed polynomial schedule. In particular the \(n\)-dependent interpolation and union in R243 only furnish a superthin schedule. Proving polynomial sublevels from that branch method requires uniform control on the rooted polynomials near their actual small values. [R243 branch polynomial and sublevel proof](gpt-thin-floor-hard-transport-243.md#a-width-sublevel-bound-for-the-true-hard-row)

## Two finite outward enclosures

For \(p=1597\), \(n=798\), \(T=10\), and bulk exponent index \(264\) in the R233 indexing, the following intervals enclose the actual hard row coordinate at widths \(t=t_*+(k-24)/384\).

| \(k\) | Enclosure |
|---:|:---|
| 0 | \([-0.000070856,-0.000070855]\) |
| 12 | \([0.000247189,0.000247190]\) |
| 24 | \([-0.000016380,-0.000016379]\) |

The row is continuous, so this coordinate has at least two sign changes inside \(I\). The finite enclosure excludes a general single-switch assertion on the exact interval \(I\). It gives no prime-uniform bound on the number of near-zero width intervals.

For \(p=17\), \(n=8\), \(T=2\), \(t=t_*\), and \(\tau=T^{-8}=1/256\), the actual soft overlap is enclosed by
\[
 -0.000037484\ \le\ \Theta\ \le\ -0.000037474 .
\]
This excludes unconditional pointwise nonnegativity across every eligible prime. Eventual nonnegativity and cancellation across widths remain open.

The replay below uses floating DCT contraction only to propose trial rows. R233's \(\texttt{enclose}\) evaluates the residual of the row rounded to denominator \(10^{15}\) in Arb and divides its counting-norm upper bound by \(1-\delta\). Consequently rounding or trial accuracy alone cannot establish either sign. For \(p=17\), the resulting true state coordinate boxes are used to enclose \(C_s\). The exact circulant \(K\) is evaluated in Arb from its integer multipliers. The real interval solve encloses the full-space system \(r^2 I+\kappa P_s C_sP_s\) with right side \(P_se_0\). The exact solution lies in \(\operatorname{ran}P_s\) because the complementary block is \(r^2 I\). Pairing the resulting intervals with the true \(G_i\) boxes encloses \(\Theta\).

~~~sh
PYTHONPATH=python:. OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  .venv/bin/python -B - <<'PY'
from flint import arb, arb_mat, ctx
import runpy

source = runpy.run_path("research/gpt-positive-floor-root-drift-233-check.py")
orbit = source["ORBIT"]
expand = source["SOURCE"]["expand"]
ctx.prec = 128

def state_box(p, T, delta, tau):
    n, signs = orbit["field"](p)
    trial = source["propose"](
        orbit["kernel"](n, signs), len(signs), n, float(delta), float(tau), 240*T
    )
    _, _, error = source["enclose"](signs, trial, n, delta, tau)
    half = [arb(round(float(v)*10**15))/10**15 + arb(0, error) for v in trial]
    return n, signs, half

for k in (0, 12, 24):
    ratio = 41*(arb(k-24)/192).exp()
    _, _, half = state_box(1597, 10, (ratio-1)/(ratio+1), arb(0))
    print(k, source["interval"](half[264]))

r = 1/arb(9)
tau = arb(2)**-8
n, signs, half = state_box(17, 2, (1-r)/(1+r), tau)
w = expand(half)
multipliers = expand([int(s) for s in signs])
K = arb_mat([
    [sum(multipliers[k]*(arb(2*k*(i-j))/n).cos_pi()
         for k in range(n))/n for j in range(n)]
    for i in range(n)
])
eye = arb_mat([[int(i == j) for j in range(n)] for i in range(n)])
mean = arb_mat([[1/arb(n) for _ in range(n)] for _ in range(n)])
root = arb_mat([[int(i == 0)] for i in range(n)])
u = [(w[i]**2 + 4*(arb(1) if i == 0 else tau/n)).sqrt() for i in range(n)]
f = {}
for s in (1, -1):
    P = (eye-mean+s*K)/2
    C = arb_mat([
        [(u[i]-s*w[i])/(2*u[i]) if i == j and i else 0 for j in range(n)]
        for i in range(n)
    ])
    N = r*r*eye + (1-r*r)*P*C*P
    f[s] = N.solve(P*root)
theta = sum((tau/n)/(u[i]**2)*f[1][i, 0]*f[-1][i, 0] for i in range(1, n))
print(source["interval"](theta))
PY
~~~

## Remaining estimate

The signed near-zone pairing in (2), or a width-sublevel estimate strong enough for (4), remains open at a fixed polynomial floor through eligible primes. The fixed-prime rate and finite enclosures do not supply either uniform bound. The separate prime-uniform upper bound for the soft paired proxy, the original first credited squared tail, and the ordered nonzero-frequency Jacobi pairing remain open.
