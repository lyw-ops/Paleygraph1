# Positive spectral bands bound warm depth and negative bands force local occupation

Use the genuine Paley quotient and the actual cold and warm zero starts of R294–R295. Keep the original early and late bank probes, both signs, and the complete receiver price. The prime limit is taken at fixed sufficiently large \(M\). This draft gives a direct payment for orders with a suitable positive-band filter and an occupation constraint for the genuine negative-band examples. It awaits independent review. [Original signed endpoint reduction](round-296-warm-bank-sparse-negative-endpoints.md) · [Genuine negative-band examples](round-296-warm-bank-central-positive-frequencies.md#the-wider-negative-band-is-realized-by-genuine-primes-at-each-fixed-even-order-coprime-to-three)

## A nonnegative spatial kernel bounds the warm negative endpoint

All grid vectors are in orthonormal class coordinates on a genuine order-\(q\) quotient. Write \(z_s=\mathcal A_q y_s=c_s-a_s\), where \(a_s,c_s\) are the negative and positive warm activation averages and \(j_q=\mathbf1/\sqrt q\). Both activations are nonnegative and have constant component \(\mu_s j_q\). The genuine sector identities are
\[
 P_+a_s=P_+(z_{s+1}-z_s),\qquad P_-c_s=-P_-(z_{s+1}-z_s).             \tag{1}
\]
The same identities hold on the cold orbit. They follow by applying the two sector projectors to the midpoint equation with activation \(a_s+c_s\).

Take a nonnegative spatial convolution kernel \(k\) on \(\mathbb Z/q\), of total one and marked value \(k(0)>0\). Let \(B f=k*f\), let \(\widehat k(u)=\sum_c k(c)e^{2\pi iuc/q}\) be its multiplier, and put \(\nu_- = \sum_{u:s(u)=-1}|\widehat k(u)|\), where \(s\) is the genuine sign on the quotient. For any nonnegative grid vector \(a\) of first mass \(\mu\sqrt q\) put \(D=\|P_+a\|\). Then
\[
 \boxed{\quad
 \|a\|^2\le \frac{(1+\nu_-)\mu^2+\sqrt q\,\mu\,\|k\|_2 D}{k(0)} .\quad}     \tag{2}
\]
Indeed \(k(0)a(c)\le (Ba)(c)\). Its constant part is \(\mu/\sqrt q\); its positive part is at most \(\|k\|_2 D\) pointwise. In the negative component bound each unnormalized Fourier coefficient of \(a\) by its first mass, giving \(\mu\nu_-/\sqrt q\). Multiply the resulting bound on \(\|a\|_\infty\) by its first mass. It suffices to use the truly observed positive defect \(D\), either at a true endpoint via (1) or on a genuine window average.

For example use the Fejér kernel of width \(L<q/2\),
\[
 k(c)=\frac1{qL}\left|\sum_{u=0}^{L-1}e^{2\pi iuc/q}\right|^2,\qquad
 k(0)=L/q,\qquad \widehat k(u)=[1-|u|_q/L]_+.
\]
For a band of positive signs of width proportional to \(q\), \(k(0)\) is bounded below and \(\nu_-=0\). A few negative exceptions cost only their displayed triangular weights. On the original warm endpoint window means the early squared mean is \(O(G)\) and the positive-sector defect is \(O(G/N)\); the corresponding late bounds are \(O(1)\) and \(O(1/N)\). At \(q\le\sqrt T\), (2) gives early energy \(O(((1+\nu_-)G+G^{3/2})/k(0))\) and late energy \(O((1+\nu_-)/k(0))\). [Audited estimates on the warm endpoint means](round-295-warm-bank-coarser-divisor-payment.md#pay-sets-of-orders-using-a-coarser-divisor-at-each-order)

For an original bank order \(e\), use any coarser divisor \(q\mid e\). Nonnegative aggregation bounds the fine energy by \(e/q\) times the coarser energy. In particular bounded-below \(k(0)\), subpower \(e/q\), and subpower \(\nu_-\) pay both original endpoint contributions on all such orders by \(o_M(N)\), since the order count is subpower and the probes have bounded aggregate squared norm. More generally it suffices that the sum of the available fine squared bounds be \(o(N^2)\). This estimate uses the whole profile and imposes no bound on the number of occupied classes. [Fine-to-coarse comparison before projection](round-295-warm-bank-coarser-divisor-payment.md#compare-fine-and-coarse-class-masses-before-spectral-projection)

## A genuinely negative band forces nearby positive occupation off the receiver

Now suppose a genuine order-\(q\) grid has only negative signs on \(0<|u|_q<L\), with \(L/q\ge\lambda>0\), and take the same Fejér kernel. Let bars average over actual clocks \([l,r)\), \(h=r-l\). By (1), the whole smoothed positive time mean is
\[
 B\bar c=\bar\mu j_q-B(z_r-z_l)/h.                                      \tag{3}
\]
The contraction of the actual same-floor orbit gives \(\|z_r-z_l\|\le\|y_h\|\ll\sqrt h\). The true warm mean has an absolute positive lower bound \(\mu_*\) for \(1\le s\le b\) and large primes. In fact \(r_s=(Ky_s)(0)\) satisfies \(r_{s+1}=r_s/2+\phi^w(y_s)(0)/2-\mu_s/\sqrt n\), with \(\phi^w(y_s)(0)\ge2\) and \(\mu_s/\sqrt n=O(T^{-1})\) by zero-start growth. Hence \(r_s\ge1-O(T^{-1})\) for \(s\ge1\); flatness of the genuine column gives \(r_s\ll\|y_s\|_1/\sqrt n\le2\mu_s\) up to its absolute flatness constant. The same argument applies to the cold orbit. [Cold marked-column lower bound](round-296-full-marked-mean-energy-boundary.md#the-genuine-cold-mean-is-uniformly-bounded-away-from-zero)

For \(l\ge1\), \(r\le b\), and \(h\ge Cq\) with a sufficiently large fixed absolute \(C\), (3) bounds every coordinate of \(B\bar c\) between \(\bar\mu/(2\sqrt q)\) and \(3\bar\mu/(2\sqrt q)\). Nonnegativity then gives \(\bar c(c)\le3\bar\mu/(2k(0)\sqrt q)\). The Fejér bound \(k(d)\le q/(4L|d|_q^2)\) for \(d\ne0\) allows a fixed radius \(R_\lambda\) with tail mass at most \(k(0)/6\). The tail contributes at most \(\bar\mu/(4\sqrt q)\) at any center. Since \(k\le1\), every center therefore satisfies
\[
 \sum_{|c-j|_q\le R_\lambda}\bar c(c)\ge \bar\mu/(4\sqrt q).              \tag{4}
\]
This bound holds for a time interval of length of order \(q\) or longer. It uses the positive warm activity in neighboring physical residue classes.

In physical counting units (4) requires a mean positive activation of at least \(\bar\mu\sqrt n/(4q)\) on those classes. The difference between this warm activation and the literal positive height \([y_s]_+\) is at most \(\sqrt{1/(nT)}\) per bulk site and one at the mark. Over the fixed number of classes this costs \(O_\lambda(\sqrt n/(q\sqrt T)+1)\) in mean physical mass. Moreover, during the original interior clocks \(a_0<s<b\) the genuine cold orbit is nonpositive on the original receiver \(S\). Thus \(\sum_{i\in S}[y_s(i)]_+\le\sqrt{|S|}\,\|y_s-x_s\|=O_\eta(n^{1/4})\), using the actual same-start comparison and critical receiver size bound. This is \(o(\sqrt n/q)\) for \(q\le\sqrt T\). Therefore, on intervals within these interior clocks, every such neighborhood must carry \(\gg_\lambda\sqrt n/q\) mean **literal positive warm height outside the original receiver**. The cold positive occupation obeys the analogous lower bound and already vanishes on \(S\). [Original receiver and same-start loss](../../research/gpt-independent-audit-289.md)

The occupation lower bound also permits positive exceptions of total multiplier weight \(\nu_+=\sum_{s(u)=1}\widehat k(u)\le1/4\). In (3) use \(-BP_-(z_r-z_l)/h\) for the drift and add \(BP_+\bar c\). The exceptional term costs pointwise at most \(\nu_+\bar\mu/\sqrt q\) by the first mass of \(\bar c\). Increasing the fixed window constant to make the drift at most \(\bar\mu/(4\sqrt q)\) gives the same interval and the same proof of (4).

The smoothed warm and cold time means themselves agree to subscale on each class. Subtract (3) for the two orbits. The genuine \(O(1)\) sum of squared mean gaps and uniform \(O(1)\) state difference give a uniform classwise bound \(O(1/\sqrt{hq}+1/h)\). For growing \(q\) and \(h\ge Cq\) this is \(o(1/\sqrt q)\).

## The signed low-band bank work uses the same positive occupation

Equation (1) also gives \(P_-(a_{s+1}-a_s)=P_-c_{s+1}\). Let \(g\) be any retained part of the original exact-order negative probe supported at \(0<|u|_q\le(1-\epsilon)L\) on a genuine negative-band grid. Take the centered \(w\) with multipliers \(\widehat w=\widehat g/\widehat k\) on that part and zero elsewhere. Then \(\|w\|\le\epsilon^{-1}\|g\|\) and the original signed endpoint difference on it is exactly
\[
 \langle g,a_r-a_l\rangle\;=\;\sum_{s=l+1}^{r}\langle w,Bc_s\rangle .     \tag{5}
\]
The right side can also be read as two nonnegative spatial weights on the same smoothed occupation by splitting \(w\) into its positive and negative parts. The equal constant backgrounds cancel since \(w\) is centered. For the cold and warm versions the difference of (5) is \(O(\|g\|)\) directly by the true endpoint state differences and the negative-sector identity \(P_-a_s=-P_-z_{s+1}\), without a time factor. For disjoint original exact orders with common endpoint clocks this bound uses the norm of the combined probe by orthogonality. The original bank complement and the signed comparison of this occupation with the complete receiver price still require estimates. Equation (4) identifies positive activity outside the paid receiver footprint even on genuine strongly negative bands.

## Finite replay

The 1024-bit Arb replay checks the positive depth bound on the genuine \(p=181\), order-18 quotient. A width-four filter has no negative contamination. It bounds the late checked negative-depth energy by about \(5.427\), with actual energy about \(1.432\). Widening the filter to seven tests the weighted negative exceptions. On the genuine \(p=97\), order-eight negative band, the true window \([3,15)\) has radius-one minima of about \(0.520\) warm and \(0.513\) cold in literal positive height outside the original receiver, measured in orthonormal class units. The replay also verifies both exact flux readouts, which have opposite signs on this illustrative fixture, and the smoothed warm–cold difference identity. The two grids in these tests are finite auxiliary quotients. [Replay script](round-296-warm-bank-fejer-occupation-transfer-check.py)
