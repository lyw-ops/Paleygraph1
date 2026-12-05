# Averaged cold occupation forces a reciprocal warm debit on the same sites

Use the genuine R295 cold and warm zero starts \(x,y\), original receiver \(S\), original retained negative exact-order probe \(g\), and complete signed first-gate comparison. Take the qualifying-prime limit at sufficiently large fixed \(M\). On \(I=[a_0+1,m)\), the original bank already uses \(\sum_{s\in I,i\notin S\cup\{0\}}g_i C_s^y(i)\) to \(O_M(1+N/G)\). Here \(N=T^{1/4}\) and \(G=\log(2+T)\). This note gives a bound for a negative part of that same occupation using literal cold heights averaged **at each fixed physical site**. [Original signed occupation and price](round-296-warm-bank-block-contact-budget.md) · [Previous short-window concentration](round-296-warm-bank-reciprocal-window-concentration.md)

## The actual lag loss bounds contact after averaging within blocks

Take \(J=[l,r)\subset I\) with \(l\ge c_0T\), \(h=r-l\asymp T\), and a set \(V\subset S^c\setminus\{0\}\) on which \(g_i<0\). Use consecutive disjoint blocks \(J_\nu\) of length \(\ell\) which partition \(J\), after restricting \(J\) at its end by fewer than \(\ell\) clocks if needed. For each \((\nu,i)\) write
\[
 d_\nu(i)=\frac1\ell\sum_{t\in J_\nu}C_t^x(i),\qquad
 b_\nu(i)=\frac1\ell\sum_{t\in J_\nu}A_t^x(i),\qquad
 c_\nu(i)=\frac1\ell\sum_{s\in J_\nu}C_s^y(i),\qquad f=\frac1{nT}.
\]
For fixed \(|j|<\ell\), sum the original cold--warm lag loss over all pairs \(s,s+j\in J\). Its total off-mark contact \(A_{s+j}^x C_s^y+C_{s+j}^x A_s^y\) is \(O_{c_0}(1+j^2/N^2+h/T)\). The first lag gap is at most the true \(O(1)\) same-clock cold--warm gap plus \(|j|\) times the actual late speed \(O_{c_0}(N^{-1})\). The same-floor cold contact between these clocks is \(O_{c_0}(j^2/N^2)\) because there is no floor injection and the first gap uses only the actual cold speed. In both bounds, the raw sum of the two marked products is at least two and is removed by the contact identity. [Exact cross-floor and same-floor identities](round-296-full-marked-near-time-warm-debit.md#sum-the-genuine-cross-floor-loss-at-every-small-lag)

For each fixed lag, the pairs lying inside the same block are a subset of the pairs in the preceding telescope, and all off-mark products are nonnegative. Sum those pairs with factor \(1/\ell\) and then sum the lags. The resulting bounds for \(V\) are
\[
\begin{aligned}
 \sum_{\nu,i\in V}\ell\left[b_\nu(i)c_\nu(i)
         + f d_\nu(i)\,\overline{1/C_s^y(i)}_{\nu}\right]
       &\le B_{xy}, & B_{xy}&=O_{c_0}(1+\ell^2/N^2),\\
 \sum_{\nu,i\in V}\ell\,d_\nu(i)b_\nu(i)
       &\le B_{xx}, & B_{xx}&=O_{c_0}(\ell^2/N^2).                     \tag{1}
\end{aligned}
\]
The bar averages over \(s\in J_\nu\). The two terms of the first line use one common upper allowance. The measured telescope allowances can also deduct the marked excess or the already priced receiver contacts before restricting to \(V\). The reciprocal factor is exact since \(A_s^y(i)C_s^y(i)=f\) off the mark. There is no factor for the number of blocks in (1).

## A square-root certificate with the exact warm variation cost

Set \(w_i=-g_i>0\) on \(V\) and \(D_V=\sum_{\nu,i\in V}\ell w_i c_\nu(i)\), the magnitude of the original negative work on \(J\times V\). At each block and site the positive warm factors satisfy
\[
 \overline{1/C_s^y(i)}_\nu
 =\frac1{c_\nu(i)}+
   \frac{\overline{(C_s^y(i)-c_\nu(i))^2/C_s^y(i)}_\nu}{c_\nu(i)^2}.
\]
This is an exact identity by expansion using \(\overline{C_s^y(i)}_\nu=c_\nu(i)\). Write \(R\) for its last term summed with weights \(\ell f d_\nu(i)\), and \(U=\sum_{\nu,i\in V}\ell b_\nu(i)c_\nu(i)\). Then (1) and Cauchy--Schwarz give
\[
 \boxed{\qquad
 D_V\,(B_{xy}-U-R)\ \ge\
 f\left(\sum_{\nu,i\in V}\ell\sqrt{w_i d_\nu(i)}\right)^2 .\qquad}       \tag{2}
\]
One may replace \(U,R\) in (2) by any verified nonnegative lower bounds. If \(B_{xy}-U-R=0\), all \(d_\nu\) on \(V\) vanish. The lower certificate uses literal cold first occupation over the block compared to the same warm factors in the original bank. Averaging the cold heights before taking square roots increases the numerator relative to taking roots at each clock, by concavity. For example separate equal bursts visiting \(\ell\) distinct sites in \(\ell\) consecutive clocks increase the squared root sum by the factor \(\ell\) on that block. Taking \(\ell\lesssim N\) makes (1) bounded on the whole late interval, even when the number of blocks grows.

Suppose now that \(q\mid n\), \(q\asymp\sqrt T\), and \(w_i\ge\sigma\sqrt{q/n}\) on \(V\). A sufficient condition stated entirely on the cold trajectory is
\[
 \sum_{\nu,i\in V}\ell\min(d_\nu(i),A/\sqrt n)
       \ \ge\ \kappa h\sqrt n/q                                        \tag{3}
\]
for fixed \(A,\kappa>0\). From \(\sqrt d\ge \min(d,u)/\sqrt u\) at \(u=A/\sqrt n\), (2) gives
\[
 D_V\ \ge\ \frac{\sigma\kappa^2 h^2}{B_{xy} A T q^{3/2}}
       \ \gg N
\]
at \(\ell\lesssim N\). The criterion can hold even if each individual cold clock puts essentially all positive weight above every fixed height cap. It tests how far the real orbit redistributes that weight within the observed short blocks.

## The small-debit alternative uses spatially fixed sites inside each block

Write
\[
 \delta=\frac{D_V}{\sigma h/\sqrt{qT}},\qquad
 F_\nu(a,\rho)=\{i\in V:c_\nu(i)\ge a\sqrt f,\ b_\nu(i)\le\rho/\sqrt n\}.
\]
The same observed \(F_\nu\) applies throughout the block. Counting using \(D_V\), and then using each bound of (1) once, gives
\[
\begin{aligned}
 \sum_\nu\ell|F_\nu(a,\rho)|&\le \frac{\delta}{a}\,hn/q,\\
 \sum_{\nu,i\in V\setminus F_\nu(a,\rho)}\ell d_\nu(i)
       &\le \frac{a B_{xy}}{\sqrt f}
            +\frac{\sqrt n B_{xx}}{\rho}.                              \tag{4}
\end{aligned}
\]
On \(c_\nu<a\sqrt f\) use \(f d_\nu/c_\nu\) from the first bound. On \(b_\nu>\rho/\sqrt n\) use the second bound. Since the first bound on \(F_\nu\) is a count of spatial sites times the full block length, it rules out movement to fresh sites within a block as the sole source of the cold occupation when \(\delta\) is small.

For example let \(\ell\asymp N\), \(a=\sqrt\delta\) and \(\rho=N^{-1}\). If \(D_V=o(N)\), (4) says that, apart from \(o(h\sqrt n/q)\), all positive cold first mass on \(V\) must be accounted for on fixed site sets with weighted total size \(o(hn/q)\). At those sites the mean negative cold depth on the same block is at most \(1/(N\sqrt n)\). If mesoscopic windows of length of order \(q\) have the lower mass from the negative-band occupation estimate, group the short blocks into such mesoscopic windows. Markov on the two global bounds in (4) then gives the same conclusion on a fraction \(1-o(1)\) of the mesoscopic windows, with a vanishing relative loss. One may arrange the lengths as integer multiples of \(\ell\), retaining the stated scales. [Genuine occupation lower bound on negative-band neighborhoods](round-296-warm-bank-fejer-occupation-transfer.md#a-genuinely-negative-band-forces-nearby-positive-occupation-off-the-receiver)

Either a bound of the form (3), or a signed estimate on the remaining concentrated block profiles, advances the original comparison by the resulting debit \(D_V\). This subtracts the same negative work from the signed warm bank. The whole original row price, both marked windows, and the other site-times still enter their original terms. The argument gives no qualifying-prime bound on the mass regularity in (3) and does not settle the first gate.

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=97\) cold and warm orbits at clocks \([3,15)\), with the auxiliary order-eight negative cosine used in the short-window test. It checks both exact lag telescopes, the arithmetic and harmonic mean identity, both charges in (1), the signed debit in (2), and the fixed-site accounting in (4) for block lengths \(1,3,6\). At length six the cold square-root sum increases by a factor about \(1.01609\), the explicitly charged warm variation is about \(0.00725743\), and (2) certifies a debit of about \(1.69622\) against the observed \(11.24286\). The length-one certificate is about \(2.48332\) on this fixture, with its own smaller lag allowance. The three block lengths illustrate the numerator and contact-budget tradeoff on a finite auxiliary probe. [Replay script](round-296-warm-bank-averaged-reciprocal-debit-check.py)
