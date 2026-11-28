# Common source cuts and persistent paired receiver sites

The paired exterior comparison permits one spatial cut for both aligned source rows. The cut can use negative means near both endpoints and can be paid using the loss at the original lag. On the receiver, the common probe can require persistence of both negative activations. The two difference probes can require persistent high activation at one endpoint and persistent low activation at the other. The deductions await independent review.

## Charging auxiliary lags to the original lag

Use the original positive-floor orbit and the hypotheses of the [paired probe comparison](delayed-window-passage-receiver-paired-probes.md#a-common-probe-for-the-aligned-displacement), with lag \(H\), receiver \(f\), \(\|f\|_1=\beta T\), and \(R=T^{1/4}\). Write \(I\) for its actual interval of order \(H\) charged times, \(w_j\) for the triangular weights, and \(\mathcal D_H(I)\) for the squared lag-norm drop. Keep the receiver and full credit from the original window. The initial receiver can be restricted to \(f_i\ge c_1T^{-1/2}\) on its support, as in the receiver-growth test.

For an integer \(1\le P=o(\sqrt T)\), define \(B(s)\) as the mean of the actual \(V_{s+\ell}\) for \(|\ell|\le P\) within the charged window. There are at least \(P+1\) available times. Consider \(U_t\) paired with \(V_{t+H+\ell}\) for a fixed \(|\ell|\le P\). The valid \(t\) form a subinterval of \(I\). In its loss telescope replace the varying lag \(H+\ell\) by \(H\) at the two boundary pairs. Each replacement changes a squared norm by \(O(R A_P)\), where \(A_P=\max_{0\le h\le P}\|z_h\|\), using nonexpansiveness for the shifted state. The same-lag loss on the subinterval is at most \(\mathcal D_H(I)\). The same reasoning applies to \(U_{t+H}\) against \(V_{t+\ell}\), after shifting the earlier index to \(t+\ell\). For an own-endpoint pairing the lag has size at most \(P\), so its loss costs at most \(A_P^2\). Thus all four aligned and own-endpoint mean cuts use
\[
 \mathcal B=\mathcal D_H(I)+O(R A_P+A_P^2),\qquad A_P=O(\sqrt P).
 \tag{1}
\]
Here and below one can take the upper bound in (1) with a fixed positive constant. At a late comparison, all shifted boundary states used in this argument are after \(T\), so the speed bound instead gives the upper \(\mathcal D_H(I)+O(P+P^2/R^2)\).

For each fixed receiver piece \(G\), keep the same bulk exterior mask \(M_{t,G}\) for both inputs, with the conditions
\[
 i\notin G\cup\{0\},\qquad
 \max\{V_t(i),V_{t+H}(i),B(t)(i),B(t+H)(i)\}\le\lambda.
 \tag{2}
\]
For the four averaged input-source comparisons, sum the nonnegative two-time loss at each fixed \(\ell\), divide by the number of available lags at each source time, and retain the floor charge only on the set where the tested mean exceeds \(\lambda\). The mean has norm \(O(R)\), hence that set has size \(O(R^2/\lambda^2)\). The same-loss bound for the synchronized instantaneous cutoff is the \(\ell=0\) case. The own-endpoint instantaneous cutoff uses \(UV=\tau/n\). Together with the fixed full-credit cut, the first-mass transport cost over all the scales and pieces is at most
\[
 O(\epsilon R^2)+O\!\left(\frac{\beta}{\sqrt T}
           \left(\frac{\mathcal B}{\lambda}+\frac{H\tau R^2}{n\lambda^3}\right)\right),
 \tag{3}
\]
when the full-credit cap on each \(G\) is \(\epsilon T\). This uses flatness and the bounded overlap of the triangular weights. As before take \(\lambda=\max(T^{-3/4},C\beta\mathcal B/T)\) for sufficiently large fixed \(C\), and choose \(\epsilon\) small. Since \(P=o(R^2)\), a loss \(\mathcal D_H(I)=o(R^2)\) permits \(\lambda=o(T^{-1/2})\) in both endpoint neighborhoods.

For the common probe, the resulting source difference is exactly \(M_{t,G}(U_{t+H}-U_t)\). The shared nonnegative part \(M_{t,G}\min(U_t,U_{t+H})\) cancels. The two remaining nonnegative rows have disjoint supports and signs given by the actual lagged state displacement, since the scalar positive activation is increasing. For the matched probes write \(p_t^c=\min(p_t^+,p_t^-)\) and \(p_t^{\pm,d}=p_t^\pm-p_t^c\). Under (2), their common term has the same cancellation. A common positive source can still contribute to the difference-probe terms.

## Requiring persistent endpoint profiles

Let \(M\ge1\) be a receiver time radius, with \(M=o(\sqrt T)\). It may differ from \(P\) in (2). Use actual states through \(b\) for this condition. Let \(E_M\) be the sum of \(\|v_s\|^2\) over the two \(M\)-enlargements of \(I\) and \(I+H\), counting either enlargement at most once. For each pair of endpoints define
\[
 R_t(i)=\max_{|\ell|\le M}|V_{t+\ell}(i)-V_t(i)|
       +\max_{|\ell|\le M}|V_{t+H+\ell}(i)-V_{t+H}(i)|,
\]
using available actual times. Cauchy–Schwarz along each time interval and counting its appearances give \(\sum_{t\in I}\|R_t\|^2\ll M^2E_M\). Delete all receiver probe values on \(R_t(i)>\theta f_i/2\). The removed time-array squared norm is \(O_\theta(M^2E_M)\), since each probe is at most \(f_i\).

Apply this output deletion before cutting the inputs. On the support of \(p_t^c\), both \(V_t,V_{t+H}\ge\theta f\), so its local pairing with \(|\Delta_H U_t|\) is bounded by \(2\tau/(\theta n)\) per site. Likewise each difference probe is tied to its own negative activation and has the same-floor local bound. Use the identities
\[
 KU_s=U_s-J_0U_s+2P_-v_s,qquad
 K\Delta_H U_t=\Delta_H U_t-J_0\Delta_H U_t+2P_-\Delta_H v_t .
\]
The spatial constant contributions are subcritical by the mass estimates of the paired probe comparison. Cauchy–Schwarz bounds the aggregate error from the remaining common term by \(O_\theta(M\sqrt{E_M\mathcal D_H(I)})\). The two difference terms cost \(O_\theta(M E_M)\), using their individual velocities. Consequently all three deletions are subcritical whenever
\[
 M\sqrt{E_M\mathcal D_H(I)}+M E_M=o(R^2).
 \tag{4}
\]
Such growing \(M\) exist. Uniformly \(E_M=O(\sqrt H)\) from the speed bound and \(M=o(H)\), and \(H=o(T)\). For late comparisons \(E_M=O(H/\sqrt T)\). With only \(\mathcal D_H(I)=O(R^2)\), one may take \(M\to\infty\) with \(M=o((T/H)^{1/4})\) in general or \(M=o((T/H)^{1/2})\) late.

On the retained common probe, both negative activations are at least \(\theta f/2\) throughout their two actual \(M\)-neighborhoods. On either retained difference probe the active endpoint has this same lower bound and the other neighborhood has \(V<3\theta f\). The latter follows from the near-zero condition at the center and the deleted deviation. The synchronized input cuts (2) and receiver cuts (4) can be imposed together by applying their error bounds in this order. The matched contrast on some scale and fixed piece still exceeds a fixed multiple of \(R^2/J_*\), where \(J_*\) is the number of scales. Thus at least one of the common or difference terms survives with these simultaneous constraints.

## The common receiver recurrence over the persistent times

Refine the fixed pieces so \(|G|\le c\sqrt n\) for sufficiently small fixed \(c\). For a retained common probe at \(t\) let \(E\subseteq G\) be its support, held fixed for this calculation. Put \(Y_s=z_{s+H}-z_s\) and \(A_E=(I_E-K_{E,E})/2\), with \(I_E\) the identity on coordinates in \(E\). Flatness gives \(\|A_E\|\le5/8\). The actual evolution on \(E\) for \(t-M\le s<t\) is
\[
 (Y_{s+1})_E=A_E(Y_s)_E
       +\tfrac12 K_{E,E^c}(\Delta_H\phi_s)_{E^c}
       +K_{E,E}(\Delta_H U_s)_E,
\]
using \(\phi_s=2U_s-z_s\). The persistent negative floor and \(f_i\ge c_1T^{-1/2}\) give \(\|(\Delta_H U_s)_E\|=O(T^{-11/4})\) from \(U_sV_s=\tau/n\) and \(|E|=O(\sqrt n)\). Iterating gives
\[
 (Y_t)_E=\frac12\sum_{k=1}^M A_E^{k-1}K_{E,E^c}(\Delta_H\phi_{t-k})_{E^c}
          +O_{\ell^2}(R(5/8)^M+T^{-11/4}).
 \tag{5}
\]
Use \(M-1\) steps on the same \(E\) for both \(Y_t\) and \(Y_{t-1}\) and subtract. The resulting velocity difference uses only exterior first differences
\[
 (\nabla Y_t)_E=\frac12\sum_{k=1}^{M-1} A_E^{k-1}K_{E,E^c}
            (\Delta_H\nabla\phi_{t-k})_{E^c}
          +O_{\ell^2}(R(5/8)^{M-1}+T^{-11/4}).
 \tag{6}
\]
The persistent floor gives \((\nabla X_t)_E=-(\nabla Y_t)_E+O_{\ell^2}(T^{-11/4})\). Thus (6) can be used in the original common-probe pairing before input pruning, by the summably small sector errors in the paired probe comparison. The same entry bound gives \(\|A_E\|_{1\to1}\le5/8\), so moving its powers to the probe retains a geometric first-norm bound. When \(M\) is a sufficiently large multiple of \(\log T\) allowed by (4), the error after summing against the probes is subcritical. This holds, for example, at polynomially sublinear \(H\). The signed estimate on these actual exterior first differences, the persistent high-low difference terms, and the first credited tail remain open.

## Finite replay

The [checker](../../research/paley-delayed-passage-receiver-paired-persistence-check.py) uses the original positive-floor orbit. It checks the auxiliary lag losses and the mean-cut budget, compares the common-mask difference to subtraction after canceling the shared positive row, and verifies both the recurrence with the full local correction and the truncated memory error. Both settings passed at \(p=997,12553,100049\), with full recurrence residual below \(4\times10^{-17}\) and shifted-loss discrepancies below \(3.4\times10^{-15}\). In the second setting at \(p=100049\), the early comparison had 17 persistent sites in the tested common piece and nine time-coordinate pairs satisfying the high-low persistence test. Its derivative memory error was about \(1.15\times10^{-4}\), below the computed \(1.23\times10^{-4}\) bound. These finite floating-point checks exercise the identities and cutoffs. Their small radii do not test the prime-uniform decay claim.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-paired-persistence-check.py --primes 997 12553 100049
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-delayed-passage-receiver-paired-persistence-check.py --primes 997 12553 100049 \
  --source-radius 4 --receiver-radius 3 --theta 1 --height-factor .003 --block 2 --credit-cap 1
~~~
