# R307 post-dispatch candidate · fifth moment at the original terminal width

The source is session `01a23680-e24b-7361-b9dd-4c7e8dcfc1e5`. The candidate is filed under `cand:delayed-window-negative-tail`. The derivation of the translated trial at the new width and the extrapolation of the square truncation await independent review. The original limited acceptances of R306 and R307 keep their respective scopes. [R306 acceptance](../../research/round-306-acceptance.json) · [R307 acceptance](../../research/round-307-acceptance.json)

## Sufficient input for genuine primes

For a genuine prime \(p\equiv1\bmod4\), fix the ordinary negative sign, let \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(b=4T\), and here take \(h=b\), \(t=1/(2b)\). Put \(s_b=b/T^{3/2}\), \(L_b=s_b/t=2b^2/T^{3/2}\asymp n^{1/6}\). \(d_\sigma\) is the KKT dual of the true root-one soft optimizer at this \(t\). Using the counting norm, define
\[
 M_{5,\sigma}=n^{3/2}\sum_{i\ne0}d_{\sigma,i}^5,\qquad k=\lceil\sqrt n\rceil .
\]
The reviewed formula (4) of R306 covers every integer \(2\le h\le b\). At \(h=b\) it gives \(M_b\lesssim b G_-(b)\), where \(M_b\) includes the squared prefix maximum from the original zero start up to time \(b\). Hence it suffices to prove \(G_-(b)=o(s_b)=o(T^{-1/2})\). The credited tail term at the original fixed threshold still goes through the reviewed interface of R227/R220. [Full prefix comparison](../../research/gpt-review-wide-gap-transfer-square-306.md#the-soft-optimum-its-sign-and-the-full-prefix)

Apply the same mean and projection costs of the R307 translated trial at \(h=b\). By Hölder,
\[
 S_k(d_-)\le k^{4/5}\left(\sum_{i\ne0}d_{-,i}^5\right)^{1/5}
 \lesssim n^{1/10}M_{5,-}^{1/5}.
\]
So the ordinary \(M_{5,-}=O(1)\) already gives \(S_k=o(L_b)\). More generally, \(M_{5,-}=O(n^\delta)\) with fixed \(\delta<1/3\) is also enough to pay this budget. The second budget is still \(\|(d_+)_{\rm bulk}\|_2^2=o(L_b)\).

If \(M_{5,\sigma}\) is \(O(1)\) for both signs, Hölder gives \(\|(d_+)_{\rm bulk}\|_2^2=O(1)\) and the reciprocal KKT gives \(\|P_-x_-\|_2^2=O(1)\). For the trial row specified in R307, the root factor is still \(1+O(t)\), the mean increment is \(O(t(1+S_k))\), and the negative projection norm is \(O(1+tS_k)\). Substituting into the hard objective gives
\[
 G_-(b)\lesssim t n^{1/10}=O(n^{-7/30}),\qquad
 M_b=O(n^{1/10})=o(\sqrt T).
\]
This is a conditional estimate. At the old width \(h=\lceil2T^{9/10}\rceil\) one has \(L\asymp n^{1/10}\), and the ordinary bounded fifth moment only gives a top sum of \(O(L)\). At that old width a further small quantity is needed, for example the vanishing of the fifth-moment tail above the moving threshold in the previous supplementary note. The static counterexample and whether a fifth-moment bound can be proved for the true soft optimizer are two separate matters. [Translated trial](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-translated-trial-and-its-two-budgets) · [Static endpoint at the old width](round-307-static-fifth-moment-obstruction.md)

## Genuine-square discriminator for the same moment input

Let \(q=r^2\), where \(r\) is an arbitrary odd prime power, and \(n=(q-1)/2\). The original formula for the square hard value \(H_-(1/h)=\beta^2+t\beta^4\) covers \(2\le h\le b\). The square truncation conclusion of R306 was originally accepted only up to \(h=\lceil2T^{9/10}\rceil\). Here we substitute \(h=b\) anew, fix a sufficiently small absolute constant \(c_0>0\), and set \(\Delta=c_0b^{-2/3}\) and the original column-cap threshold \(\varepsilon=\Delta/C_r\). The error ratio in formula (5) is controlled by \(r\varepsilon^{3/2}\asymp r/b\to\infty\) and \(q^{-1}=o(\sqrt\varepsilon)\). The root cost of the truncation relative to \(\Delta\) is \(O(b\Delta/n)=o(1)\), and the bulk cost relative to \(\Delta\) is controlled by \(b\Delta^{3/2}=c_0^{3/2}\). Hence the candidate extension is
\[
 G_-(b)\gtrsim b^{-2/3}.
\]
By the original square comb identity for the hard value, the root and the mean at the same width, \(a=\langle j,x_-\rangle\le\sqrt{M_-}\le\beta-\Omega(b^{-2/3})\) gives a non-root sum on the comb \(D_C\gtrsim b^{1/3}\). Applying Hölder to the \(|C|-1\asymp\sqrt n\) comb points gives
\[
 M_{5,-}\ \ge\ \frac{n^{3/2}D_C^5}{(|C|-1)^4}\ \gtrsim\ n^{1/18}.
\]
This discriminator targets the bounded fifth-moment input, and it also excludes, on the square side, \(M_{5,-}=O(n^\delta)\) for fixed \(\delta<1/18\). On the prime end this range is still enough to pay the positive part. The lower bound \(b^{-2/3}\) on the square price gap is smaller than the scale \(s_b\asymp T^{-1/2}\) required by the original prefix comparison. By itself it does not decide the full prefix estimate on the square side. [R306 truncation proof](../../research/gpt-review-wide-gap-transfer-square-306.md#moving-cap-root-correction-and-net-improvement) · [R307 square comb identity](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-genuine-square-comb-and-the-critical-sixth-moment)

## Finite diagnostics and remaining obligations

| Actual optimizer | At \(b=32\): \(M_5\) | At \(b=72\): \(M_5\) | At \(b=148\): \(M_5\) |
|---|---:|---:|---:|
| Genuine prime, negative | 76.4 | 120.2 | 149.4 |
| Genuine prime, positive | 77.7 | 151.8 | 140.6 |
| Genuine square, negative | \(3.57\cdot10^5\) | \(7.81\cdot10^6\) | \(9.51\cdot10^7\) |
| Genuine square, positive | 12.6 | 40.9 | 67.7 |

The table above keeps the submission's binary64 readings for ease of reading. Separately, the eight rows of 160-bit Arb outward intervals for \(b=32,72\) have been replayed byte for byte. The two pairs of fields are \(1009/31^2\) and \(10193/103^2\), and for each field both the positive and the negative side were checked. First the true fixed point is enclosed in the counting norm using the contraction residual, then the actual root-normalized dual \(d_\sigma\) is recovered, and the normalized fifth moment is computed over the non-root coordinates only. In both pairs the lower end on the square negative side exceeds \(300000\), and the upper ends of the other six rows are all below \(160\). The upper bound on the largest fixed-point counting-norm radius is less than \(1.011\times10^{-12}\). The earlier R306 four-field intervals at \(h=b\) are a finite price-gap comparison. [Fifth-moment intervals](../drafts/round-307-terminal-fifth-replay/interval.jsonl) · [Replay receipt](../drafts/round-307-terminal-fifth-replay/replay.json) · [R306 finite price gap](round-306.md)

What follows is still binary64 diagnostics from the submission. In the samples at the three widths, a non-root \(Z_i=\sqrt n\,d_{\sigma,i}>0.1L_b\) was observed only on the square negative side. In addition, at \(b=172\), for \(p=151337\) the fifth moments on the positive and negative sides are \(146.2,143.7\) respectively, and for the genuine square \(389^2\) the positive and negative sides are \(69.6,1.615\times10^8\) respectively. At the old width \(h=\lceil 2T^{9/10}\rceil\), the truncated fifth-moment tail readings for \(Z>0.25L\) at \(p=1032193\) on the two sides are \(0.297,0.106\); the submission does not state the sign order of these two numbers. For the genuine square, the negative and positive sides are \(5.293\times10^6,0.103\) respectively.

This candidate uses the original terminal width to lighten the hypothesis of the positive budget, and proposes an asymptotic square control for the same moment input. The new scale of the translated trial, the square truncation error and the \(1/18\) exponent on the comb can be reviewed by comparison. The estimate of the actual \(M_{5,-}\) for genuine primes and the opposite-side squared energy remain to be proved; both belong to the same sufficient route for the original first tail term.
