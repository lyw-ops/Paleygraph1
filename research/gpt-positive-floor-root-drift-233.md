# R233 transport of the width drift to positive bulk floors

Both the ordinary root log and the weighted total log can replace the zero-floor root log in the critical two-width test. For a fixed width difference the transport error is \(O(\sqrt\tau\,k_0+\tau)\), with \(k_0\) evaluated at the later width. The unweighted transport uses a width-difference estimate on the bulk logs, with no logarithmic loss. On critical subsequences any \(\tau=o(T^{-1/2})\) suffices. The positive floor leaves the local counting-norm contraction gap asymptotically unchanged on those subsequences.

## Cross pairings at arbitrary widths and floors

Use the fixed-point setting of [R232](gpt-moving-width-mass-growth-232.md#canonical-family-and-the-two-width-identities), with \(K=K^{\mathsf T}\), \(K^2=H=I-jj^{\mathsf T}\), \(j=\mathbf1/\sqrt n\), and counting norms. For \(\tau\ge0\), put \(\omega_0=1\) and \(\omega_i=\tau/n\) off root. Write \(\Phi_{\tau,i}(w)=\sqrt{w_i^2+4\omega_i}\). At \(t\ge0\), let
\[
 w_{t,\tau}=\tanh(t)K\Phi_\tau(w_{t,\tau}),\qquad
 u_{t,\tau}=\Phi_\tau(w_{t,\tau}),\qquad
 X=(u+w)/2,\quad Y=(u-w)/2.
\]
The fixed point exists uniquely at each finite width by contraction, and \(X_iY_i=\omega_i\). Set \(g=\langle j,u\rangle/2\), \(q=\operatorname{sech}(t)Hu/2\), \(k=\|q\|\), and \(x=gj+q=e^{-tK}X=e^{tK}Y\). Write \(\gamma=1-1/n\) and \(A_\tau=1+\gamma\tau\). These satisfy \(\|x\|^2=g^2+k^2=A_\tau\). At both floors the root log is \(\xi_0(t,\tau)=\log X_0=\operatorname{arsinh}(w_0/2)\). For \(\tau>0\) define all logs by \(\xi_i(t,\tau)=\operatorname{arsinh}(w_i/(2\sqrt{\omega_i}))\), so \(X_i=\sqrt{\omega_i}e^{\xi_i}\) and \(Y_i=\sqrt{\omega_i}e^{-\xi_i}\).

For \(a=(t,\tau)\) and \(b=(s,\upsilon)\), the complete cross pairing is
\[
 \langle X_a,Y_b\rangle
 =g_ag_b+\cosh(t-s)\langle q_a,q_b\rangle
           +\sinh(t-s)\langle q_a,Kq_b\rangle.                 \tag{1}
\]
This follows from the exponentials and \(K^2=I\) on centered rows. Let \(C_{a b}\) be the average of the two crossed bulk products \(\sum_{i\ne0}X_{a,i}Y_{b,i}\) and \(\sum_{i\ne0}X_{b,i}Y_{a,i}\). Nonnegativity and the fixed within-site products give \(C_{a b}\ge\gamma\sqrt{\tau\upsilon}\), including if one floor is zero. The symmetric part of (1) becomes
\[
 \frac12\|x_a-x_b\|^2+\cosh(\xi_{0,a}-\xi_{0,b})-1
       +C_{a b}-\gamma\sqrt{\tau\upsilon}
 =\frac\gamma2(\sqrt\tau-\sqrt\upsilon)^2
        +(\cosh(t-s)-1)\langle q_a,q_b\rangle.                 \tag{2}
\]
In particular, at the same width,
\[
 \|q_{t,\tau}-q_{t,\upsilon}\|^2
       + |\xi_0(t,\tau)-\xi_0(t,\upsilon)|^2
 \ \le\ \|x_{t,\tau}-x_{t,\upsilon}\|^2
       + |\xi_0(t,\tau)-\xi_0(t,\upsilon)|^2
 \ \le\ \gamma(\sqrt\tau-\sqrt\upsilon)^2.                 \tag{3}
\]
The bound for the marked log at each width follows together with the centered-row bound. No sign stability at a small floor is used.

## The weighted log and the width-difference estimate

For \(\tau>0\) the family is smooth in \((t,\tau)\) at finite widths, by the implicit function theorem. The derivative of the fixed-point map in \(w\) has norm at most \(\tanh(t)<1\). The half difference between the two cross pairings at this same floor gives
\[
 \sum_i \omega_i\sinh(\xi_i(t,\tau)-\xi_i(s,\tau))
   =\sinh(t-s)\langle q_{t,\tau},Kq_{s,\tau}\rangle .          \tag{4}
\]
Define \(\Psi_\tau(t)=\xi_0(t,\tau)+(\tau/n)\sum_{i\ne0}\xi_i(t,\tau)\) for \(\tau>0\), and \(\Psi_0(t)=\xi_0(t,0)\). At positive floor, (4) gives \(\partial_t\Psi_\tau=\langle q_{t,\tau},Kq_{t,\tau}\rangle\). The same equality for \(\Psi_0\) is the zero-floor root derivative of [R232](gpt-moving-width-mass-growth-232.md#local-derivative-on-the-actual-moving-family).

The symmetric identity at the same positive floor is
\[
 \frac12\|x_{t,\tau}-x_{s,\tau}\|^2
 +\sum_i\omega_i\big[\cosh(\xi_i(t,\tau)-\xi_i(s,\tau))-1\big]
   =(\cosh(t-s)-1)\langle q_{t,\tau},q_{s,\tau}\rangle .        \tag{5}
\]
In the limit after multiplying by \(2/(t-s)^2\),
\[
 \|\partial_t x_{t,\tau}\|^2+\sum_i\omega_i |\partial_t\xi_i(t,\tau)|^2
   =k_{t,\tau}^2.                                             \tag{6}
\]
Thus the signed bulk-log derivative satisfies
\[
 \left| \partial_t(\Psi_\tau-\xi_0(\cdot,\tau))(t)\right|
   \le \sqrt{\gamma\tau}\, k_{t,\tau}.                         \tag{7}
\]
This controls the difference of bulk logs across widths. For comparison, at a single width concavity of \(\log\), \(|\operatorname{arsinh} z|\le\log(1+2|z|)\), and \(\|w\|_1\le\|u\|_1=2g\sqrt n\) give
\[
 |\Psi_\tau(t)-\xi_0(t,\tau)|
 \le\gamma\tau\log\big(1+2g/(\gamma\sqrt\tau)\big)
    =O(\tau\log(2+1/\tau))\quad(0<\tau\le1).                  \tag{8}
\]
Here \(g\le\sqrt{A_\tau}\) and \(\gamma\ge1/2\). The logarithm in this pointwise bound does not enter the difference estimate (7).

At a single width, using the skew part of (1) at positive floors \(\tau,\upsilon\) gives \(\sum_i\sqrt{\omega_i(\tau)\omega_i(\upsilon)}\sinh(\xi_i(t,\tau)-\xi_i(t,\upsilon))=0\). Differentiating at equal floors yields \(\sum_i\omega_i\partial_\tau\xi_i=0\) and hence
\[
 \partial_\tau\Psi_\tau(t)=\frac1n\sum_{i\ne0}\xi_i(t,\tau),
 \qquad \Psi_\tau(t)-\xi_0(t,0)=\int_0^\tau \frac1n\sum_{i\ne0}\xi_i(t,v)\,dv. \tag{9}
\]
The endpoint follows from (3), (8), and the resulting integrable bound \(O(\log(2+1/v))\) for the mean absolute log. In particular the one-time weighted log differs from the zero-floor mark by \(O(\tau\log(2+1/\tau))\) for small \(\tau\), uniformly in the width. Equation (9) distinguishes this weighted one-time estimate from the unweighted width estimate.

## Absolute and relative transport near the prescribed width

For any statistic \(f\) write \(\Delta_\ell f(t)=f(t)-f(t-\ell)\), where \(t\ge\ell>0\). Let \(r=\sqrt{\gamma\tau}\) and \(k=k_{t,0}\). The R232 zero-floor speed bound implies \(k_{v,0}\le e^{\ell}k\) for \(v\in[t-\ell,t]\). From (3), \(k_{v,\tau}\le k_{v,0}+r\), and the difference of the two signed energies is at most \(r(2k_{v,0}+r)\). Integration using (4) and (7) gives the explicit inequalities
\[
 \begin{aligned}
 |\Delta_\ell\Psi_\tau(t)-\Delta_\ell\xi_0(t,0)|
 &\le \ell(2e^\ell r k+r^2),\\
 |\Delta_\ell\xi_0(t,\tau)-\Delta_\ell\xi_0(t,0)|
 &\le \ell(3e^\ell r k+2r^2).
 \end{aligned}                                                \tag{10}
\]
Here each appearance of \(\Delta_\ell\xi_0(t,\tau)\) fixes its displayed floor at both widths. These comparisons hold for every finite eligible system and require no arithmetic cancellation. They imply the following tests at \(t_*=(\log(4T+1))/2\), with \(T=\lceil n^{1/3}\rceil\) and \(E_{t_*}=\|Hu_{t_*,0}\|^2\).

- Since \(k^2=(4T+1)E_{t_*}/(4T+2)^2\), if \(E_{t_*}=O(\sqrt T)\), then either width difference has transport error \(o(T^{-1/2})\) for \(\tau=o(T^{-1/2})\). This range includes \(1/T\) and the wider \(T^{-3/4}\).
- More generally, \(\tau=o(k^2)\) gives error \(o(k^2)\) throughout a critical or supercritical subsequence. If a sector imbalance of fixed size makes the zero-floor drift at least a constant times \(k^2\) by [R232](gpt-moving-width-mass-growth-232.md#root-drift-detects-a-persistent-sector-imbalance-at-the-prescribed-width), each positive-floor drift has the same sign and a lower bound of that order for the same permitted \(\ell\).
- Under both archived bounds \(\mathcal D_\sigma=O(T^{-1})\) on the true zero-floor stationary observations and the archived one-sector implication, a uniform \(o(T^{-1/2})\) bound for either positive-floor width difference at \(\ell=1/8\) suffices for the first credited tail. This also permits the fixed-multiple test \(\tau=\epsilon/\sqrt T\). On a putative failing subsequence with \(E_{t_*}\asymp\sqrt T\), (10) gives transport error \(O((\sqrt\epsilon+\epsilon)T^{-1/2})\) with the subsequence constants fixed. Thus \(\lim_{\epsilon\downarrow0}\limsup_p\sqrt T\,|\Delta_{1/8}\xi_0(t_*,\epsilon/\sqrt T)|=0\), or the same bound with \(\Psi\), suffices under the two damping assumptions.

The sufficiency uses the [R232 drift test](gpt-moving-width-mass-growth-232.md#root-drift-detects-a-persistent-sector-imbalance-at-the-prescribed-width), [archived one-sector implication](../coordination/roadmaps/delayed-window-intermediate-root.md#a-two-sign-obstruction-to-a-balanced-failure), and [R227](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail) with [R220 D2](gpt-isolated-audit-220.md). The uniform drift and both damping bounds remain open.

## Counting-norm contraction at a transferable positive floor

Consider a prime subsequence with \(E_{t_*}\gtrsim\sqrt T\) and \(\tau=o(T^{-1/2})\). From (3), \(k_{t_*,\tau}\ge k_{t_*,0}-r\), so \(\|w_{t_*,\tau}\|^2\gtrsim\sqrt T\). The Paley entry bound \(\max_i|K_{0i}|=O(n^{-1/2})\) and the mass bound used in (8) give \(|w_{t_*,\tau}(0)|=O(1)\). Thus some bulk coordinate has \(w_i^2\gtrsim \sqrt T/n\). With \(D=\operatorname{diag}(w_i/u_i)\), its derivative satisfies \(|D_{ii}|\ge 1-O(\tau/\sqrt T)\). Testing the local Jacobian \(\delta_* K D\) on that coordinate and using \(\|Ke_i\|^2=1-1/n\) gives
\[
 \delta_*\sqrt{1-1/n}(1-O(\tau/\sqrt T))
 \ \le\ \|\delta_* K D\|\ \le\ \delta_* .                   \tag{11}
\]
Since \(\delta_*=4T/(4T+2)\), its counting-norm contraction gap is \(1-\delta_*+o(T^{-1})\). If restricting the iteration to centered rows, use \(He_i/\|He_i\|\) instead, which changes the lower bound by at most \(O(n^{-1/2})=o(T^{-1})\). In the real inversion-even subspace, the same test uses the normalized sum on the inversion orbit of the coordinate and then centers it. The orbit has size at most two, its \(|D_{ii}|\) is constant, and the centering changes the test by \(O(n^{-1/2})\) again.

There is also a direction whose norm is nearly retained over short blocks. Write \(J=\delta_*KD\) and let \(w,u\) be the fixed point and activation at this width and floor. Coordinatewise, \(Dw=u-4\omega/u\). Therefore \(Jw-w=-\delta_*K(4\omega/u)\), whose norm is at most \(2\delta_*\sqrt{A_\tau}\) since \(u_i\ge2\sqrt{\omega_i}\). Telescoping with \(\|J\|\le1\) gives
\[
 \|J^m\|\ge1-\frac{2m\delta_*\sqrt{A_\tau}}{\|w\|}.
\]
In particular \(m=o(T^{1/4})\) retains norm \(1-o(1)\). The test uses the exact centered even \(w\) and applies on the invariant centered even subspace. Since the state is fixed, \(J^m\) is the derivative there of an \(m\)-step iterate. Thus even a short-block counting-norm contraction cannot yield a fixed gain in this regime. Fixed-depth arithmetic and fixed uniformly damped estimates need a separate argument before they apply at these widths. A faster argument specific to the signed observable remains possible.

## Finite outward comparisons of both drifts

The checker uses floating-point Picard iterates only to propose the two endpoint states. It rounds every proposed coordinate to a rational with denominator \(10^{15}\), then evaluates the exact damped residual of that rounded row using 128-bit Arb DFTs. The multipliers are the integer Paley signs. Parseval and the contraction theorem give counting distance at most the outward residual norm divided by \(1-\tanh t\) to the true fixed point. The root log has counting Lipschitz constant \(1/2\), and the weighted log has constant \(\sqrt{A_\tau}/2\) by the coordinate derivative bounds \(\omega_i/\sqrt{4\omega_i+w_i^2}\le\sqrt{\omega_i}/2\). Applying these constants to the two separate state-error bounds gives outward intervals for the actual scaled drifts. The endpoints use exact Arb values of \(e^{2t_*}=4T+1\) and \(e^{2(t_*-1/8)}=(4T+1)e^{-1/4}\).

The 18 records cover \(\tau=0,1/T,T^{-3/4}\), four primes \(997,4093,22769,100049\), and two square controls \(31^2,97^2\). Every endpoint-state distance is bounded by \(10^{-9}\). At \(p=100049\) the scaled zero-floor drift is in \([0.000191975,0.000191977]\). For the wider floor the scaled ordinary and weighted drifts lie respectively in \([0.000206735,0.000206737]\) and \([0.000219391,0.000219393]\). Across these finite prime runs both drifts have scaled magnitudes below \(0.0017\). At \(97^2\) the wider-floor scaled ordinary drift lies in \([0.046813976,0.046813977]\) and the weighted drift in \([0.034057216,0.034057218]\). The controls concern square fields. These comparisons give exact finite enclosures and leave prime-uniform decay open. [Checker](gpt-positive-floor-root-drift-233-check.py) · [Outward records](gpt-positive-floor-root-drift-233-checks.jsonl)

```sh
PYTHONPATH=python:. OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  .venv/bin/python -B research/gpt-positive-floor-root-drift-233-check.py
```

The first credited tail remains conditional on a uniform signed drift estimate and the two archived stationary damping bounds. The ordered Jacobi pairing remains outside the argument.
