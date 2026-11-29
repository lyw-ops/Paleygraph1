# Comparing earlier cold positive visits with a terminal negative slice

Unreviewed coordinator calculation for the next delayed-window test. Keep the prime, window, honest cold orbit, warm occupation and charged hinge \(g\) of [R260](../checkpoints/round-260.md). Use counting norms, set \(\theta=\eta d/\sqrt n\), and let \(1\le L=o(\sqrt T)\). Write \(J_L=[b-L,b]\cap\mathbb Z\). Retain
\[
 S_L=\{i\in S:\ (x_s(i))_-\ge(g_i+\theta)/2\text{ for all }s\in J_L\}.
\]
An omitted site satisfies \(\max_{s\in J_L}|x_b(i)-x_s(i)|\ge(g_i+\theta)/2\), since \((x_b(i))_-\ge g_i+\theta\). The old speed bound gives \(\|1_{S\setminus S_L}g\|\ll L T^{-1/4}\). Its entire charged cost on the fixed adjoint is \(\|1_{S\setminus S_L}g\|^2/H\) for \(H>0\), and zero otherwise. The true prefix and original warm occupation on \(S_L\) stay in the comparison.

For a fixed positive lag \(j\), put \(E_j(t)=\|x_{t+j}-x_t\|^2\). The midpoint lag law and off-root identity
\[
(x_{t+j}(i)-x_t(i))^2-(|x_{t+j}(i)|-|x_t(i)|)^2
=4[(x_t(i))_+(x_{t+j}(i))_-+(x_t(i))_-(x_{t+j}(i))_+]
\]
give, for any consecutive integer interval \(B=[m,M]\subset I\) with \(B+j\subset J_L\),
\[
\sum_{t\in B}\sum_{i\in S_L}(g_i+\theta)(x_t(i))_+
\le E_j(m)-E_j(M+1).
\tag{1}
\]
The midpoint norm identity uses half the scalar secant deficit and adds two nonnegative losses, the squared difference of consecutive increments and half the squared mean of the activation difference. The true smooth root term is nonnegative by its scalar Lipschitz bound. A window ending at \(t+j=b\) uses the actual outgoing step \(x_{b+1}\). Formula (1) tests strictly positive heights. Assign minus at an exact cold zero for any use that identifies these heights with the positive mask.

For a time block \(B\) of at most \(L+1\) rows, minimize the right side over positive lags with \(B+j\subset J_L\) if one exists. For a partition of the earlier times, sum the block estimates, each with its own lag. For the all-negative receiver use \(e_t=1_{S_L}(x_t)_+\). Its part with \(0<e_t(i)\le\rho(g_i+\theta)\) costs at most \(\rho\) times the selected sum of lag losses in \(\sum_{t,i}e_t(i)^2\). The full propagated term \(-\Lambda\) from R260 stays signed. At stronger visits one may keep the phase or test a time and column cover. The sum of \((g_i+\theta)^2\) over incidences with \(e_t(i)>\rho(g_i+\theta)\) is bounded by the selected sum of lag losses divided by \(\rho\).

The exact law gives a forward budget for strong visits. The existing \(E_j(m)\le 2j\) does not yield decision-scale savings after summing over the full window. A new estimate for the actual prime lag drops or their incidences is needed. The first opposite-phase donor pairing and its signed relation to the complete original charge remain open even if all visits can be paid. Independently verify the moment and time and column cover drafts before combining their costs with (1).
