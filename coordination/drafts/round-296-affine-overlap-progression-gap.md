# Affine overlap tests for critical physical supports

Use the ordinary Paley multiplier \(s(x)=\chi_q(1-x)\) on \(Q=(\mathbb F_q^\times)^2\), with \(q\equiv1\pmod4\), \(n=|Q|\), and physical group \(G=\widehat Q\simeq\mathbb Z/n\mathbb Z\). Write \(m_{\rm cr}=n/\sqrt q\). The convolution \(K\) has multiplier \(s\), with \(\|K\|\le1\) and \(|K_{ij}|\le m_{\rm cr}^{-1}\). Norms use counting measure. This is an agent assessment awaiting independent review. [Ordinary sign and entry normalization](round-296-ordinary-side-single-coset-gap.md)

## A quantitative translation test

For \(B\subset G\) of size \(m>0\), put \(e_B=\mathbf1_B/\sqrt m\), \(\lambda=m/m_{\rm cr}\), and \(\delta_\sigma(B)=\langle e_B,(I-\sigma K)e_B\rangle\), where \(\sigma=\pm1\). For any translation \(t\), put \(r=|(B+t)\setminus B|/m\). Then
\[
       \delta_\sigma(B)\ \ge\ \frac r8(1-2\lambda r)_+^2.               \tag{1}
\]
Indeed, on \(E=(B+t)\setminus B\), \(e_{B+t}=m^{-1/2}\). The entry bound gives \(\|K(e_B-e_{B+t})\|_\infty\le 2\lambda r/\sqrt m\). The error in approximating \(\sigma K e_{B+t}\) by \(e_{B+t}\) has norm at most \(\sqrt{2\delta_\sigma(B)}\), since the spectrum of \(I-\sigma K\) lies in \([0,2]\). On \(E\) the vector \(K e_B\) also has norm at most \(\sqrt{2\delta_\sigma(B)}\). Comparing the two on \(E\) gives (1). This is a finite form of the existing within-set overlap restriction. The same inequality holds when the sign of the kernel is reversed. [Earlier overlap argument](../../research/critical-sets.md#translations-that-almost-preserve-a-critical-set)

## Ordinary-side gap for progressions of any period at critical length

Let \(A=\{a+je:0\le j<m\}\) be a progression with distinct points, step order \(L\ge m\), and \(m\le(9/8)m_{\rm cr}\). For sufficiently large \(q\), uniformly in the step and length,
\[
                 \delta_-(A)\ge 1/512.                                 \tag{2}
\]
If \(L\ge5m/4\) and \(m\ge8\), shift by \(\lfloor m/4\rfloor e\). The two coordinate intervals in \(\mathbb Z/L\mathbb Z\) have no wraparound and \(1/8\le r\le1/4\). Equation (1) gives at least \(49/16384\), for either sign. If \(m<8\), the entry bound gives \(\delta_\sigma(A)\ge1-m/m_{\rm cr}\).

For \(L<5m/4\), the containing coset \(C=a+\langle e\rangle\) has \(\lambda_C=L/m_{\rm cr}\le45/32\). Its ordinary single-coset gap applies to all nonnegative vectors on \(C\), including \(e_A\). In the notation there, \(1+\kappa_C\ge\min(1/2,(2-45/32)/3)=19/96\), and \(L/n\le 1/16\) for sufficiently large \(q\). The denominator of the cone lower bound is at most \(2+45/32\). This gives (2) in the short-period case. The long-period proof needs only an intermediate translation overlap. It applies, for instance, to consecutive steps of generator order when a prime has no subgroup at the critical scale. The earlier progression bound treats general signed compression on wider supports under a larger period hypothesis. [Single-coset cone inequality](round-296-ordinary-side-single-coset-gap.md#uneven-nonnegative-depth-on-a-single-coset) · [Earlier high-period compression](../../research/progression-gap.md)

There are constants \(c,\eta_0>0\) such that for large \(q\), if \(|A|\le(1+\eta_0)m_{\rm cr}\) and \(|B\triangle A|\le\eta_0 m_{\rm cr}\), then every nonnegative \(f\) supported on \(B\) has
\[
                    \langle f,(I+K)f\rangle\ge c\|f\|^2.              \tag{3}
\]
For otherwise take unit \(f\) with vanishing defect along a sequence with \(\eta_0\to0\). The entry bound makes \(\|f\|_1^2\ge(1-o(1))m_{\rm cr}\), and Cauchy–Schwarz then gives \(|B|\sim m_{\rm cr}\) and \(\langle f,e_B\rangle\to1\). Thus \(\|f-e_A\|\to0\), contradicting (2) and \(\|I+K\|\le2\). Equations (1) and the same flattening argument also give (3) for sets with a translation overlap bounded strictly between half and all of \(B\), in a sufficiently small fixed critical size window. This latter case is valid for either sign.

## Ordinary affine doubling test without a size hypothesis

Identify the two physical parities by \(j(-1)\in\{1,-1\}\) and denote their coordinate projections by \(P_\pm\). Let \(Q_\pm\) project to the frequencies with \(s=\pm1\), let \(J\) project to constants, and write \(\Delta(f)=\langle f,(I+K)f\rangle=2\|Q_+f\|^2+\|Jf\|^2\). For the physical pullback \(D_t f(j)=f(2j-t)\), the following holds for all \(f,h\) and every \(t\in G\):
\[
\begin{split}
 |\langle h,D_t f\rangle|
 &\le \|h\|\bigl(2\|Q_+f\|+\sqrt2\min\{\|P_+f\|,\|P_-f\|\}\bigr)\\
 &\quad +\sqrt2\|f\|\|(I-Q_-)h\|.                                   \tag{4}
\end{split}
\]
For the unitary Fourier transform with coefficients \(\widehat f(x)=n^{-1/2}\sum_j f(j)\overline{j(x)}\), the coefficient at \(y\) of the pullback is
\[
                  \widehat{D_t f}(y)=\sum_{x^2=y}\overline{t(x)}\widehat f(x).
\]
The roots are summed. In physical coordinates \(\|D_t\|\le\sqrt2\) by the two-point fibers. If \(s(y)=-1\) and there are roots, they are \(x,-x\), with exactly one positive sign and one negative sign by \(s(x)s(-x)=s(x^2)\). Neither root has zero sign. Call those roots \(x_+,x_-\), and put \(F=\widehat f\). For either \(\varepsilon=\pm1\),
\[
  |\widehat{D_t f}(y)| \le 2|F(x_+)|+|F(x_-)-\varepsilon F(x_+)|.
\]
The positive roots are distinct across \(y\). The squared differences over the mixed root pairs sum to at most \(\tfrac12\|F-\varepsilon F(-\cdot)\|^2=2\|P_{-\varepsilon} f\|^2\), since each unordered pair contributes twice to the full norm. Therefore the first line of (4) bounds the pairing through \(Q_-\). The other line uses the pullback norm. All steps use the physical vector itself and no quotient support or critical divisor.

For a unit flat probe \(f=h=e_B\), let \(b_*\) be the fraction of points of \(B\) in its smaller parity class. Then
\[
 \frac{|\{j\in B:2j-t\in B\}|}{|B|}
          \le \sqrt{2b_*}+2\sqrt{2\delta_-(B)}.                        \tag{5}
\]
The same bound holds for a nonzero weighted \(f\) upon replacing the fraction on the left by \(a_t(f)=|\langle f,D_t f\rangle|/\|f\|^2\), the minority fraction by \(b_*(f)=\min_\pm\|P_\pm f\|^2/\|f\|^2\), and the defect by \(\Delta(f)/\|f\|^2\). In particular
\[
        \frac{\Delta(f)}{\|f\|^2}
        \ \ge\ \frac18\left(a_t(f)-\sqrt{2b_*(f)}\right)_+^2 .          \tag{5a}
\]
For an almost single-parity support a fixed fraction of affine doubling returns is sufficient, even for a set with no intermediate translation overlap. The weighted two-vector form (4) also tests overlap of distinct factors. When the input factor to \(D_t\) has \(o(1)\) relative minority-parity norm and both have vanishing relative ordinary phase defect, their relative affine doubling pairing is \(o(1)\) uniformly in \(t\).

The reversed square comb of the subfield has \(m=(r+1)/2\), step \(r-1\) even, and \(D_0 e_B=e_B\) on \(B\). Its reversed defect is exactly \(1/(r-1)\), so (5) cannot hold with the reversed multiplier. On the same field and support in the ordinary side the defect is \(2-1/(r-1)\). This is a sign test on an explicit probe. The direct R296 trajectories are separate controls, and the reverse R287(7) score remains unverified. [Square controls and transfer scope](round-296-square-control-transfer-audit.md)

## Location in the actual sender comparison

On the original critical qualifying primes let \(N=T^{1/4}\) and \(U=A_b^0-A_a^0\). For \(D=B\cap S\) inside the original receiver set, \(f=\mathbf1_D U\) is nonnegative by the original receiver identity. If \(\|\mathbf1_B g\|\ge c_1N\) for a fixed \(c_1>0\) and (3) holds on \(B\), then \(\|f\|\ge c_1N\) and
\[
  -\langle Kf,\mathbf1_{D^c}U\rangle
     =\langle f,(I+K)f\rangle-\langle f,(I+K)U\rangle
     \ge c\|f\|^2-o(N^2).                                             \tag{6}
\]
This uses the true phase and mean for \(U\). The same identity with the cold terminal factor holds for its restrictions. For \(U\) the established exterior aperture and compensated-source transfer retain the exact restored price and cost \(O_\eta(N^2/M)+o_M(N^2)\), with the prime limit taken at fixed \(M\). A fixed margin in (5a) for the actual weighted \(f\) gives the same lower bound (6) without a support-size premise. The general receiver geometry and the quantitative bound on this exterior work in the full signed comparison remain open. [Receiver restriction and exact price transfer](round-296-mixed-coset-terminal-exterior-return.md#the-same-sign-is-forced-in-the-actual-common-sender)

## Finite replays

The 1024-bit Arb replay checks 8,600 Fourier coefficients in the pullback identity, 378 overlap inequalities, and 112 progression gaps on four prime fields and three square fields. The three explicit reverse subfield combs violate the putative reverse version of (5). The separate binary64 receiver replay uses the original \(a,b,\eta=1/200\) and exact definitions of the receiving set \(S\) and restricted depth \(f=\mathbf1_SU\). It computes the maximum affine return over all \(t\) by correlating the physical doubling pushforward with \(f\). The positive signs in the table name the ordinary side.

| Field and side | \(H/N\) | \(\max_t a_t(f)\) | \(b_*(f)\) | Defect with that side's kernel | Right side of (5a) |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(1032193,+\) | 0.001705 | 0.026059 | 0.496670 | 0.990525 | 0 |
| \(1032193,-\) | 0.001991 | 0.021454 | 0.493987 | 0.996662 | 0 |
| \(103^2,+\) | 0.047050 | 0.070236 | 0.474828 | 0.820730 | 0 |
| \(103^2,-\) | 1.257367 | 0.991843 | 0.000718 | 0.030976 | 0.113750 |
| \(317^2,-\) | 1.295066 | 1.000418 | 0.000128 | 0.010131 | 0.121129 |
| \(1009^2,+\) | 0.001987 | 0.036253 | 0.450371 | 0.989169 | 0 |
| \(1009^2,-\) | 1.318108 | 0.999940 | 0 | 0.003032 | 0.124985 |

On the three reverse square samples, the weighted physical receiver data violate the ordinary inequality. A return slightly above one is allowed because \(\|D_t\|\le\sqrt2\). The prime tests and ordinary square tests yield zero lower bound from this criterion on their sampled receivers. The table measures finite receiver geometry and the phase defect, separately from the exact R287(7) score and from any assertion about a qualifying sequence. Run the checker with \(\texttt{--receiver}\) for this table. [Replay script](round-296-affine-overlap-progression-gap-check.py)
