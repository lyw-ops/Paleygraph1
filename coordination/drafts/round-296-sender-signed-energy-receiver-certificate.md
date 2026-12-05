# A signed sender energy certificate for missed receiver mass

Use the R296 physical comparison, with original receiver \(v=g/H\), \(H\ge\varepsilon N\), original prices \(\pi_i\), and \(D=a_{\rm keep}U\) on the genuine common sender, so \(Y=-KD\). One can also use the stricter cumulative-occupation sender cut with its error in the receiver margin. Fix \(0<\delta<1\), set \(h_i=\pi_i+(1-\delta)g_i\) on \(S=\operatorname{supp}v\), and write \(b_\delta(Y)=\sum_{S:Y_i\le h_i}v_i^2\). This note gives a sufficient upper-bound test, conditional on an independent estimate of a signed kernel norm. It awaits independent review. [Original receiver question](../missions/round-296/physical-sender-squared-receiver-mass.md) · [Cumulative occupation cut and margin transfer](round-295-sender-full-window-positive-occupation.md)

## A fixed nonnegative weight that counts original squared mass

Use \(w_i=H v_i^2/h_i\) on \(S\), zero elsewhere. This is defined since \(h_i\ge(1-\delta)Hv_i>0\) there, so also \(0\le w_i\le v_i/(1-\delta)\). It depends on the original prices and receiver. Every row with \(Y_i>h_i\) contributes more than \(Hv_i^2\) to \(\langle w,[Y]_+\rangle\). Thus
\[
 H(1-b_\delta(Y))\le \langle w,[Y]_+\rangle
     =\max_{B\subseteq S}\langle w\mathbf1_B,Y\rangle.                   \tag{1}
\]
The maximum on the right uses the entire signed field, with no change to any price when varying the subset. An independent upper bound for the right side can therefore give a quantitative lower bound on the very same squared mass as the R296 question.

## Upper bound from the signs of the actual sender

Let \(E_+=\{i:D_i>0\}\), \(E_-=\{i:D_i<0\}\), and \(R_\sigma=\|\mathbf1_{E_\sigma}D\|\) for \(\sigma=+1,-1\), with zero budget on an empty set. These signs are the signs of the real endpoint displacement \(U\) where the actual mask admits it. For a nonnegative probe \(f\) supported on \(S\), self-adjointness gives
\[
 \langle f,Y\rangle
 =\sum_{\sigma=\pm1}\sum_{j\in E_\sigma}|D_j|(-\sigma Kf)_j
 \le \mathcal B(f):=\sum_{\sigma=\pm1}R_\sigma
             \big\|\mathbf1_{E_\sigma}[-\sigma Kf]_+\big\|.                \tag{2}
\]
If an amplitude is allowed to vary subject to the same support, sign, and the two upper bounds \(R_\sigma\), the right side is the exact maximum over those amplitudes. For each sign take the magnitude proportional to the favorable part of \(-\sigma Kf\), or zero if there is none. Combining (1) and (2), with \(\mathcal B_\delta=\max_{B\subseteq S}\mathcal B(w\mathbf1_B)\), gives
\[
 \boxed{\ b_\delta(Y)\ge[1-\mathcal B_\delta/H]_+.\ }                    \tag{3}
\]
In particular \(\mathcal B_\delta\) is the exact maximum of \(\langle w,[-KD']_+\rangle\) over the stated support, sign and energy constraints on \(D'\), by interchanging the two maxima. The original price, receiver, kernel, signed sender sites and their two energy budgets determine the test independently of the qualifying upper bound for \(b_\delta\).

One may decompose either sign into disjoint depth bands and retain a separate energy radius in (2) for each band. Cauchy–Schwarz across the bands shows that the upper bound decreases under this refinement. If \(L_\sigma=\|\mathbf1_{E_\sigma}D\|_1\) is also retained, any \(t\ge0\) gives the valid replacement
\[
 R_\sigma\|\mathbf1_{E_\sigma}[-\sigma Kf]_+\|
 \quad\longrightarrow\quad
 t L_\sigma+R_\sigma\|\mathbf1_{E_\sigma}[-\sigma Kf-t]_+\|.               \tag{4}
\]
This follows by splitting each favorable coefficient at height \(t\), and minimizing over \(t\) can only improve it. Both variants retain the signs of the true sender in all bands.

The original amplitude constraint \(|D_j|\le|U_j|\) also gives a sharper norm certificate. For \(c_j=[-\sigma(Kf)_j]_+\) on \(E_\sigma\) and any \(\lambda>0\) set \(x_j=\min(|U_j|,c_j/\lambda)\). Then the corresponding upper bound on that sign's contribution is
\[
 \frac{\lambda R_\sigma^2}{2}+\sum_{j\in E_\sigma}
                      (c_j x_j-\lambda x_j^2/2).                         \tag{5}
\]
Indeed \(x_j\) maximizes \(c_j x-\lambda x^2/2\) for \(0\le x\le|U_j|\). Evaluating the same function at \(|D_j|\) and summing gives (5). One may use the smallest among (2), (4) and (5) for each probe and sign, still before taking the maximum in (1).

For a bound without an explicit subset maximum, set \(G_\sigma=I_S^*K\mathbf1_{E_\sigma}KI_S\) on the receiver, where \(I_S\) extends a row by zero. For \(0\le f\le w\), \(\|\mathbf1_{E_\sigma}[-\sigma Kf]_+\|^2\le f^*G_\sigma f\le w^*(G_\sigma)_+ w\), with entrywise positive part in the last expression. Hence \(\mathcal B_\delta\le \sum_\sigma R_\sigma\sqrt{w^*(G_\sigma)_+w}\). This bound uses complete sums over the corresponding sender sets before deleting negative Gram entries. The subset maximum (2) can give a sharper test.

## Consequence for the original first gate

An independent estimate \(\mathcal B_\delta\le(1-c)H\) with fixed \(c>0\), uniformly at sufficiently large fixed \(M\) over the proposed qualifying prime class, would give \(b_\delta\ge c\) there. The accepted R295 upper bound \(\limsup_p b_\delta=O_\eta((\delta\varepsilon M)^{-1})\), with the prime limit taken first, then excludes a cofinal qualifying family in that class. When starting with the stricter occupation sender, apply (3) at \(\delta+\sigma\), then transfer to \(\delta\) on the original sender by the squared-norm margin estimate. The full original price is used in \(h_i\). If the estimate covers only a subclass, the remaining primes still require the original bank and signed correction comparison. The uniform gap in (3) remains open. [Accepted upper bound and signs](../../research/gpt-independent-audit-295.md)

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=181\) trajectories, archived illustrative width two, the original sender mask and both original price rows. At \(\delta=1/4\) it enumerates the three nonempty receiver subsets and checks the extremal amplitudes in (2) by direct Paley transport. The unsigned energy estimate gives a lower bound of about \(0.11310165\) for the missed squared mass. This increases to \(0.24436064\) in (3), and to \(0.39297776\) with the pointwise caps in (5). The sampled first-norm bounds in (4) give the same result as (3) on this fixture. The actual missed squared mass is one to interval precision. These are finite tests of the certificate. [Replay script](round-296-sender-signed-energy-receiver-certificate-check.py)
