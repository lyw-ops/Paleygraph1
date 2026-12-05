# Spatial correlations control the exceptional packets in a signed occupation test

Use the genuine Paley prime, original R295 cold orbit and retained physical bank probe \(g\), with the full original price and qualifying-prime limit at fixed sufficiently large \(M\). The fixed-site reduction selects sites on the negative part of \(g\). The following estimate weights those sites by the actual probe and measures a **linear** exterior pairing. The arithmetic part uses the exceptional packet set already bounded for a fixed number of residue classes. [Fixed-site reduction](round-296-warm-bank-averaged-reciprocal-debit.md#the-small-debit-alternative-uses-spatially-fixed-sites-inside-each-block) · [Genuine packet bound](round-296-warm-bank-twisted-coset-packet-bound.md#only-a-small-fraction-of-packets-can-contribute-a-large-compression)

## Estimate the exceptional projection by centered spatial correlations

Let \(q\mid n\), \(k=n/q\), and \(V\) be a union of \(m_0\) residues modulo \(q\), with \(m_0\) fixed. Write \(E=E(V,\epsilon)\subset\mathbb Z_k\) for the exceptional packet set of the compression \(K_{VV}\), whose ordinary blocks have norm at most \(\epsilon\). Put \(E'=E\setminus\{0\}\) and \(\tau=|E'|/k\). The previous genuine character-moment bound gives \(\tau=O_{m_0,\epsilon}(p^{-1/2})\) for \(q\asymp p^{1/6}\).

For a real vector \(z\) supported in \(V\), denote its row in one residue \(a\) by \(z_a(x)=z(a+qx)\), \(x\in\mathbb Z_k\). Let
\[
 M_z=k^{-1}\sum_a\left(\sum_x z_a(x)\right)^2,\qquad
 C_z(d)=\sum_a\sum_{x\in\mathbb Z_k}z_a(x)z_a(x+d).
\]
Here \(M_z\) is the energy in packet zero. In the unitary Fourier transform within each residue, the exact energy on \(E\) is
\[
 \begin{aligned}
 \|z_E\|^2
 &=\mathbf1_{0\in E}M_z+\tau(\|z\|^2-M_z)
   +\sum_{d\ne0} B_E(d)(C_z(d)-M_z),\\
 B_E(d)&=k^{-1}\sum_{\nu\in E'}e^{2\pi\mathrm i\nu d/k}.
 \end{aligned}                                                        \tag{1}
\]
In fact \(\sum_a|\widehat z_a(\nu)|^2=k^{-1}\sum_d C_z(d)e^{2\pi\mathrm i\nu d/k}\). The kernel \(B_E\) has zero sum, value \(\tau\) at zero, and \(\sum_{d\ne0}|B_E(d)|^2=\tau(1-\tau)\) by Parseval. Thus
\[
 \|z_E\|^2\le
 \mathbf1_{0\in E}M_z+\tau(\|z\|^2-M_z)
   +\sqrt{\tau(1-\tau)}
       \left(\sum_{d\ne0}|C_z(d)-M_z|^2\right)^{1/2}.                  \tag{2}
\]
This uses the deviations of the nonzero-displacement correlations from their constant background. The bound also holds if the last norm is replaced by \(\|C_z|_{d\ne0}\|_2\) and the middle term by \(\tau\|z\|^2\), by expanding without subtracting \(M_z\).

In particular, suppose \(z\) is supported in an arbitrary \(F\subset V\), with \(\rho_F=\max_a |F\cap(a+q\mathbb Z_n)|/k\). For \(d\ne0\), let \(R_F(d)\) count the directed pairs in \(F\) with displacement \(qd\), summing over the residues in \(V\). Then
\[
 \|z_E\|^2\ \le\
   \left(\rho_F+\tau+\sqrt{\tau\max_{d\ne0}R_F(d)}\right)\|z\|^2.       \tag{3}
\]
Indeed \(M_z\le\rho_F\|z\|^2\), and Cauchy--Schwarz at each shift gives
\[
 \sum_{d\ne0}|C_z(d)|^2\le
   \max_{d\ne0}R_F(d)\sum_a\sum_{x\ne y}|z_a(x)z_a(y)|^2
   \le\max_{d\ne0}R_F(d)\,\|z\|^4 .
\]
Thus either the centered criterion in (2) or the sufficient difference-count criterion in (3) can bound the exceptional energy at the actual profile's norm scale. For example (3) gives a vanishing relative bound if \(\rho_F=o(1)\) and \(\max_{d\ne0}R_F(d)=o(\sqrt p)\). The centered criterion allows a large uniform background in the pair counts.

## Pair the exterior with the actual negative probe

Consider the short late blocks \(J_\nu\) of the fixed-site reduction, of total length \(h\asymp T\). Let \(d_\nu\) be the mean of the genuine cold positive factor on \(J_\nu\), including its actual mark, \(v_\nu=(x_{\max J_\nu+1}-x_{\min J_\nu})/|J_\nu|\), and \(\mu_\nu=\langle\mathbf1/\sqrt n,d_\nu\rangle\). Take \(F_\nu\subset V\setminus(S\cup\{0\})\) where \(g_i<0\), and put
\[
 u_\nu=d_\nu\mathbf1_{F_\nu},\quad z_\nu=d_\nu-u_\nu,\quad
 w_\nu=[-g]_+\mathbf1_{F_\nu}.
\]
The two profiles fed to the packet estimate are \(u_\nu,w_\nu\), with the original, possibly nonconstant, weight \(w_\nu\) on the actual sites. The exact identity \(Q_-^0 d_\nu=-Q_-^0 v_\nu\) gives
\[
 \langle w_\nu,K z_\nu\rangle
 =\langle w_\nu,u_\nu\rangle-\langle w_\nu,K u_\nu\rangle
    -\frac{\mu_\nu}{\sqrt n}\|w_\nu\|_1
    +2\langle w_\nu,Q_-^0 v_\nu\rangle.                              \tag{4}
\]
Apply the separate Fourier decompositions in the spatial residues to these two supported profiles before using the ordinary and exceptional block norms. Thus
\[
 \langle w_\nu,K u_\nu\rangle
 \le \epsilon\|w_\nu\|\|u_\nu\|
           +\|(w_\nu)_E\|\|(u_\nu)_E\| .                             \tag{5}
\]
Only the projections of the two genuine profiles appear. The weight is never commuted with \(K\) or replaced by a spatially constant surrogate.

There is a useful consequence with the scales of the original negative bank region. Suppose \(q\asymp\sqrt T\), \(|g_i|\le C/\sqrt{k}\) on the selected sites, and
\[
 \mathcal W=\sum_\nu |J_\nu|\langle w_\nu,u_\nu\rangle
     \ \ge c\,h/\sqrt q,\qquad
 D=\sum_\nu |J_\nu|\|w_\nu\|\|u_\nu\|\le C_0\mathcal W .               \tag{6}
\]
The second inequality holds, for example, on profiles selected in fixed ratio bands for both the positive block heights and the magnitudes of the original weights. It can also be tested on the aggregate exactly as stated. Let \(\bar\rho=(hk)^{-1}\sum_\nu |J_\nu||F_\nu|\). On the genuine late interval \(\|v_\nu\|=O(N^{-1})\), \(\sum_\nu |J_\nu|\mu_\nu^2=O(T)\), and \(|F_\nu|/k\le m_0\). Consequently the total absolute errors from the last two terms of (4) are
\[
 O(hN^{-1}\sqrt{\bar\rho})+O(hq^{-1/2}\sqrt{\bar\rho}).
\]
For the first bound use \(\|w_\nu\|\le C\sqrt{|F_\nu|/k}\). For the second use \(\|w_\nu\|_1/\sqrt n\le C|F_\nu|/(k\sqrt q)\) and Cauchy--Schwarz over the blocks. If \(\bar\rho=o(1)\), both errors are \(o(\mathcal W)\). Choose \(\epsilon\le1/(4C_0)\). It suffices to prove vanishing relative exceptional energy for **one** of the two profiles, uniformly on the selected blocks, using the contraction bound on the other profile. Thus (2) or (3) can be applied to the original weight \(w_\nu\) alone. Under that condition, (4)–(6) imply
\[
 \sum_\nu |J_\nu|\langle w_\nu,K z_\nu\rangle
             \ \ge\ (3/4-o(1))\mathcal W .                            \tag{7}
\]
The same conclusion applies with just the summed exceptional product in (5) equal to \(o(\mathcal W)\). This is a signed constraint at the scale of the original weighted cold first occupation, including when each \(\|u_\nu\|\) is below \(N\). Both endpoints of every block are actual clocks.

The exterior pairing in (7) is its own physical quantity. Its comparison against the original marked and warm prices still needs a signed estimate. For a full negative-band neighborhood the direct warm occupation lower bound is already stronger than a decision-size reciprocal debit. The weighted estimate here is aimed at irregular negative sets and at retaining the sign of their required exterior coupling. [Scope of the direct warm lower bound](round-296-warm-bank-probe-square-cancellation.md#scope-of-the-cold-tail-criterion) · [Full signed marked score](round-296-full-marked-adjoint-reassembly.md)

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=97\) cold orbit on windows \([3,9)\) and \([9,15)\) and one auxiliary residue of period eight. Its weights are the restriction of a period-eight negative Fourier character and a smaller negative character of a different order, so they vary within the residue. The replay tests both actual profiles, the exact centered formula, the difference-count bound, and the signed exterior identity. In the first window the actual cold exceptional energy is about \(0.08212943\) and the centered upper bound about \(0.16658708\), with weighted cold mass \(0.45229338\) and physical exterior pairing \(0.18214593\). In the second the corresponding weighted values are about \(0.51572541\) and \(0.23049880\). This finite test verifies (1)–(5); the asymptotic implication (7) retains its stated hypotheses. [Replay script](round-296-warm-bank-weighted-packet-autocorrelation-check.py)
