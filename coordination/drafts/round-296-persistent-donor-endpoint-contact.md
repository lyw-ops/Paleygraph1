# Paired endpoint contact on the persistent priced donors

The physical donors needed by an over-price receiver must have nearly nonpositive values at **both** endpoints for almost all lags in each actual window, simultaneously on the two floors. This follows from a paired-clock contact identity whose mean is \(O(\sqrt G)\) on the full counting space. On the retained depth band, the same-floor activation secant on those lags differs from \(-1\) by \(O(G^{7/8}/\sqrt T)\). The prefix-energy hypothesis that would independently exclude the negative-sign branch remains open. This is a local derivation awaiting review. [Persistent priced donor work](round-296-persistent-priced-donor-moment.md) · [Amplitude and endpoint-depth band](round-296-persistent-donor-depth-band.md)

## Exact contact at the actual paired clocks

Use the genuine cold and warm zero starts \(x^0,x^1\), with the common unit mark and bulk floors \(0,1/(nT)\). Use counting norms, \(N=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(q=\lfloor a_0/G\rfloor\). For floor \(r\) define the real activation \(\phi^r_s=\sqrt{(x_s^r)^2+4w^r}\) coordinatewise and \(C_s^r=(\phi_s^r+x_s^r)/2,\ A_s^r=(\phi_s^r-x_s^r)/2,\ \delta_s^r=x_{s+1}^r-x_s^r,\ \mu_s^r=\langle\mathbf1/\sqrt n,\phi_s^r\rangle/2\). For any two clocks and floors set
\[
 L(s,t;r,r')=\langle A_s^r,C_t^{r'}\rangle+\langle C_s^r,A_t^{r'}\rangle .
\]
It is nonnegative. Centering, the true step and \(K^2=I-\mathbf1\mathbf1^*/n\) give \(\phi_s^r=K(x_s^r+2\delta_s^r)+2\mu_s^r\mathbf1/\sqrt n\). Hence the exact contact identity is
\[
 L(s,t;r,r')=
 \langle x_{s+1}^r,x_{t+1}^{r'}\rangle-\langle x_s^r,x_t^{r'}\rangle
 +\langle\delta_s^r,\delta_t^{r'}\rangle+2\mu_s^r\mu_t^{r'}.              \tag{1}
\]
The two floors can differ. In particular all terms at the mark and the constant mode are included.

Let \(J\subseteq[1,q]\) be any contiguous nonempty lag interval of length \(l\). Take \(s=a_0-k,\ t=b-k\) in (1) and average over \(k\in J\). The first difference telescopes on these physically paired clocks. Early norms and late norms are \(O(N)\), the early displacement over \(l\) steps is \(O(\sqrt l)\) by same-map contraction, and the late displacement is \(O(l/N)\) by the true late speed for either floor. Thus the telescoping contribution divided by \(l\) is \(O(1+N/\sqrt l)\). The velocity product is \(O(1)\) in average. The late \(\mu_t^{r'}\) is bounded by the instantaneous energy identity and the late state and speed bounds. The early energy identity gives
\[
 \frac1l\sum_{k\in J}(\mu_{a_0-k}^{r})^2
      \ll 1+N/\sqrt l .
\]
Indeed the energy variation at the endpoints of this early interval is at most \(O(N\sqrt l)\) and the omitted squared speeds are nonnegative. Cauchy–Schwarz pays the mean product in (1). Consequently
\[
 0\le\frac1{|J|}\sum_{k\in J}L(a_0-k,b-k;r,r')
       \ll 1+\frac{N}{\sqrt{|J|}} .                                     \tag{2}
\]
For either original window \(J_1=[1,\lfloor q/4\rfloor]\), \(J_2=[\lceil3q/4\rceil,q]\), this is \(O(\sqrt G)\). This estimate is for synchronous pairings in each original window. [Cold and warm energy and speed](../../research/gpt-independent-audit-276.md)

## Restrict the persistent donors by the contact budget

Keep \(U=A_b^0-A_{a_0}^0,\ \psi=a_{\rm keep}U,\ Y=-K\psi\), \(H=\|g\|\ge\varepsilon N\), and the original prices \(\pi_i\). Fix \(\delta\in(0,1)\) and suppose rows exceeding \(\pi_i+(1-\delta)g_i\) carry a fixed squared weight \(\beta_0>0\). Use the positive full-price probe \(f\) from the persistent donor argument, with \(\|f\|=O_\delta(1)\) and the same required work of order \(N\).

In that argument one may impose the stronger relative condition \(e_1(j)\le G^{-1/8}|D_*(j)|\). The additional removal costs \(O(G^{1/8}\|e_1\|\|f\|)=O_M(NG^{-3/8})\) by its true lag comparison \(\|e_1\|=O_M(N/\sqrt G)\). Keep its condition \(e_0(j)\le |D_*(j)|/8\), the lower amplitude \(c_0/T\), the cap on both endpoint depths, and all the other signed work conditions. On each retained site, outside \(O(G^{-1/4})\) of either window's lags, the two error envelopes \(E_k^r(j)\) are each at most \(|D_*(j)|/4\) simultaneously. This is Markov's inequality applied to the squared relative errors on the same site. At these lags the active endpoint selected by \(\operatorname{sign} U_j\) has cold and warm negative depth at least \(|U_j|/4\), and every cold or warm pairing of the two endpoints has signed displacement of magnitude at least \(|U_j|/4\). The latter uses \(|\psi_j|\ge7|D_*(j)|/8\), \(a_j>0\) and the two envelope bounds on the individual endpoint errors. The signs are those of \(U_j\) in early-minus-late orientation.

Define \(\tau=G^{7/8}/N^2\), \(\alpha=G^{-1/4}\). For each sign, let \(s_{\rm act}\) be \(b\) for \(U_j>0\) and \(a_0\) for \(U_j<0\), and let \(s_{\rm opp}\) be the other endpoint. At any lag for which the cold active depth is at least \(|U_j|/4\) and \(C^r_{s_{\rm opp}-k}(j)>\tau|U_j|\), the corresponding summand in (2) for the cold active floor and opposite floor \(r\) is at least \(\tau |U_j|^2/4\). If such lags make up more than \(\alpha\) of either original window for either opposite floor, discard the site. Equation (2) and \(|\psi|\le|U|\) bound the squared source norm discarded by
\[
 O\!\left(\frac{\sqrt G}{\alpha\tau}\right)=O(N^2 G^{-1/8}).
\]
Its signed work is \(O(NG^{-1/16})\) by contraction. The criterion is applied after the original adaptive deletion, so the order-\(N\) signed margin and donor count \(c n/\|f\|_1^2\) survive. For comparison with the earlier cumulative positive occupation bound, using \(\|P\|\ll_M NG^{-1/4}\) alone to remove sites with at least fraction \(\alpha\) above \(\tau|U|\) yields a norm bound \(O_M(NG^{-1/4}/(\alpha\tau q))\). The paired contact uses the already certified active depth and requires only \(\alpha\tau\gg \sqrt G/N^2\) with vanishing relative cost. [Earlier full-window occupation estimate](round-295-sender-full-window-positive-occupation.md)

The surviving donors now have a common fraction \(1-O(G^{-1/4})\) of lags in **each** window on which the opposite \(C^0,C^1\) are both bounded by \(\tau|U|\). The cold active positive factor is zero, and the warm active factor is at most \(4/(nT|U|)\) by the exact reciprocal product off the mark. The depth-band condition \(|U|\ge|\psi|\ge c_0/T\) bounds the latter by \(O_{\beta_0,\varepsilon,\eta,\delta}(T^{-2}|U|)\), which is smaller than \(\tau|U|\) for sufficiently large \(p\). Thus on the same good lags both real endpoint values on both floors are at most \(\tau|U|\). Their matched difference has the prescribed sign and magnitude at least \(|U|/4\).

On either floor separately, denote by \(\mathfrak d_k^r(j)\) its actual secant
\[
 \frac{\phi^r_{b-k}(j)-\phi^r_{a_0-k}(j)}
      {x^r_{b-k}(j)-x^r_{a_0-k}(j)}
\]
on these good lags. The midpoint activation is 1-Lipschitz. Since \(\phi=2C-x\), the end conditions give
\[
 0\le \mathfrak d_k^r(j)+1\le 8\tau,\qquad
 0\le 1-(\mathfrak d_k^r(j))^2\le16\tau .                               \tag{3}
\]
In the first bound use \(|C^r_{b-k}-C^r_{a_0-k}|\le\tau|U|\) because both positive factors belong to \([0,\tau|U|]\). In particular the squared response threshold and donor work can be tested on a band of physical chords with this stronger condition at almost all original lags. The quotient bank uses its own class coefficients. The full price, signed warm contribution, Gram term and original full-mask projection on exceptional primes still enter the first gate.

The bad lags can be paid in the *whole* means, because the same donor set has the relative bound on \(e_1\). Let \(D_{\rm sel}\) denote those donors, and for each floor set \(\Delta_k x^r=x^r_{b-k}-x^r_{a_0-k}\) and \(\Delta_k\phi^r=\phi^r_{b-k}-\phi^r_{a_0-k}\). For either original window \(J_\ell\),
\[
\begin{split}
 \left\|\mathbf1_{D_{\rm sel}}a
       \mathbb E_{k\in J_\ell}(\Delta_k\phi^r+\Delta_k x^r)\right\|
       &\ll NG^{-1/4},\\
 \mathbb E_{k\in J_\ell}\sum_{j\in D_{\rm sel}} a_j^2
       \big((\Delta_k x^r(j))^2-(\Delta_k\phi^r(j))^2\big)
       &\ll N^2G^{-1/4}.                                                \tag{4}
\end{split}
\]
For the first line, the good lag cost at a site is \(O(\tau|\psi_j|)\). On bad lags the weighted positive-factor sum at the two endpoints is bounded by \(E_k^r(j)+O((nT)^{-1/2})\) using the cold endpoint positive parts, same-coordinate Lipschitz bounds and the bulk floors. Its bad-lag mean is at most \(O(G^{-1/8}e_1(j)+(nT)^{-1/2})=O(G^{-1/4}|\psi_j|+(nT)^{-1/2})\). For the second line, the good lag loss is \(O(\tau|\psi_j|^2)\) from (3) and the displacement envelope. On bad lags it is bounded by \(a_j^2|\Delta_k x^r(j)|^2\le2|\psi_j|^2+2|E_k^r(j)|^2\). Its mean is \(O(G^{-1/4}|\psi_j|^2)\). Summing uses \(\|\psi\|=O(N)\). The squared activation loss in (4), with factor \(1/2\), is precisely the physical scalar activation term in the same-floor midpoint lag energy identity, restricted and weighted by the original mask. Thus the necessary order-\(N\) donor work must coexist with subcritical weighted activation loss in both windows.

## Finite replay

The \(p=389\) interval replay uses the preceding finite depth-band certificate, the original price in that fixture, and its illustrative lags \(1,2\). It checks (1) for all four floor pairings and its telescoping form over the two-lag block. The ten finite donors have maximum \(C/|U|\) about \(0.3992611\) and maximum same-floor secant defect \(|\mathfrak d+1|\) about \(0.5802981\). Their mean masked scalar loss, with the midpoint factor \(1/2\), is about \(0.001112815\) on the cold floor and \(0.02947501\) on the warm floor. These values illustrate the contact calculation. The small scale in (3) is the genuine large-prime conclusion. [Arb replay](round-296-persistent-donor-endpoint-contact-check.py)
