# R298 · Square-field prefix energy from the near-maximal first-step column

Pending scoped review. This candidate was supplied after R304 by peer 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5, following the finite endpoint calculation in round-304-square-finite-mark-angle.md. All claims concern genuine R298 square orders \(q=r^2\) with \(r\) an odd prime power, \(n=(q-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(b=4T\), real zero start, one unit soft mark, counting norm and zero bulk floor. Use the ordinary side for the calculation. Exact reflection transfers energies and signed marked budgets to the other side. Set \(E_b=\|x_b\|^2\) and \(M_b=\max_{0\le t\le b}\|x_t\|^2\).

## Two finite witnesses

In the original uniform finite time window, write \(F=\operatorname{Av}\phi_t\), \(X=\operatorname{Av}x_t\), \(U^\pm=(F\pm X)/2\), \(\bar\mu=\langle j,F\rangle/2\). Let \(C\) be the physical annihilator of \(\mathbb F_r^\times\) in the square-frequency group and let \(\beta=(r-1)/\sqrt n\), \(A=\beta\mathbf 1_C\), \(B=j+\beta P_-e_0\), \(P_-=(I-jj^*-K)/2\). The earlier finite candidate supplies \(A_0=\beta\), \(B_0=1/\beta\) and
\[
 \langle A,U^-\rangle=\bar\mu+\langle A,x_b\rangle/b,\qquad
 \langle B,U^+\rangle=\bar\mu-\langle B,x_b\rangle/b .
\]
The nonnegative rows and \(U^+_0U^-_0\ge1\) give
\[
 \langle B,U^+\rangle_{\ne0}
 \le\bar\mu+\delta_B-(\bar\mu+\delta_A)^{-1},\qquad
 \delta_A=\frac{|\langle A,x_b\rangle|}{b},\quad
 \delta_B=\frac{|\langle B,x_b\rangle|}{b}.
\]
In the low terminal branch \(E_b<c\sqrt T\) where \(c\) is sufficiently small, \(\bar\mu\le1\), \(\delta_A\lesssim \sqrt{rE_b}/b\), \(\delta_B\lesssim\sqrt{E_b}/b\), and \(\bar\mu\ge1-(\delta_A+\delta_B)/2\). Thus the off-root weighted mass is \(O(\delta_A+\delta_B)\). The total first norm of \(U^+\) is \(\bar\mu\sqrt n\), and its marked coordinate is \(O(1)\).

For \(i\ne0\) write \(\lambda_i=n(Ke_0)_i/r\), so \(B_i=\frac{r}{r+1}(1-\lambda_i)/\sqrt n\) and \(\lambda_i\in[-1,1]\). With \(\varepsilon=C_0\sqrt{1+E_b}\,T^{-1/4}\) for a sufficiently large absolute \(C_0\), the near-maximal set \(D=\{i\ne0:\lambda_i\ge1-\varepsilon\}\) carries \(\gg\sqrt n\) mass of \(U^+\). If \(\varepsilon\) exceeds a fixed small constant at large \(T\), \(E_b\gtrsim\sqrt T\) is enough for the product bound below. Verify the order of the small/large constants, signs and the excluded root.

## Uniform variable-degree arithmetic and energy scaling

For nonexceptional quotient sites, the two lifts give the same real part after normalization. Using \(J(\eta,\chi)=G(\eta)G(\chi)/G(\eta\chi)\), the real part is \(\lambda_i\), up to a global sign in the unit complex ratio (the normalization of the quadratic Gauss factor). The trivial quotient site is the excluded root. Katz, Gauss Sums, Kloosterman Sums, and Monodromy Groups, Theorem 9.6 and Proposition 9.7, with the fixed distinct twists \(1,\chi\), give \(O(|m|/\sqrt q+1/q)\) for the nonzero unit-ratio moment of integer order \(m\). Check why the coefficient is uniform as the degree grows through \(m=O(T^{1/4})\), also for \(r\) itself a non-prime prime power. Theorem 9.6 is at printed p. 161 (https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84). R199 transcribes its estimate; R226 used the same type of variable-degree bound for a different prime logarithmic problem.

The Laurent coefficients of \(((1+\lambda_i)/2)^d\) have absolute sum one and degrees at most \(d\). The Haar mean is \(\binom{2d}{d}/4^d\). For \(d\asymp1/\varepsilon\), this gives
\[
 |D|/n\lesssim\sqrt\varepsilon+1/(\varepsilon\sqrt q)\lesssim\sqrt\varepsilon .
\]
Because \(\|U^+\|^2\le M_b+2\) by Jensen and the original counting norm, Cauchy on the measured \(\gg\sqrt n\) mass gives \(1+M_b\gtrsim\varepsilon^{-1/2}\). Conclude
\[
 (1+M_b)^4(1+E_b)\gtrsim\sqrt T,\qquad M_b\gtrsim T^{1/10}
\]
for sufficiently large admissible squares, including the high terminal branch \(E_b\gtrsim\sqrt T\). Verify that the branch gives the product without a lost constant. The second inequality uses \(E_b\le M_b\). The candidate does not claim an unconditional terminal lower bound or critical maximum-energy lower bound. The direction is square-only and the original R298 upper bound remains open.

The preceding finite endpoint attachment reports four binary64 trajectories and a 160-bit \(31^2\) control. Its separate, conditional \(E_b=o(\sqrt T)\) locking and \(S_b/b\to3/\sqrt2-2\) have no premise about the near-maximal column. Both portions belong to the same limited review because they use the same two finite witness contacts. Keep the original R304 and all frozen hashes.

## Same argument at a variable finite horizon

Before requesting a session, the peer supplied the variable-length version. Keep the original update and replace the uniform finite window by \(0\le t<h\) for any integer \(2\le h\le4T\). Replace \(b\) by \(h\) in the endpoint contacts, and take \(\varepsilon\asymp\sqrt{r(1+E_h)}/h\) in the small branch. The proposed bound is \((1+M_h)^4(1+E_h)\gtrsim h^2/r\), with constants uniform in \(h\). Check both \(\varepsilon\) branches and the threshold \(\varepsilon\gtrsim\sqrt r/(4T)\asymp q^{-1/12}\), which keeps the arithmetic remainder below the density bound. If \(h^2/r\) stays bounded, the displayed claim is immediate. At the exact R303 width \(h=\lceil T^{3/4}L\rceil\), \(L=\frac12\log(2+T)\), this would imply the unconditional square \(M_h\gtrsim L^{2/5}\). The R303 reviewed structural comparison \(\|v\|^2\asymp M_h\) transfers the same bound to the true Abel cone with its actual support on either side. This is weaker than a critical \(L^2\) lower bound and does not rely on the older slow-window input.
