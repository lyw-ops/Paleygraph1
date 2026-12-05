# A field-uniform ordinary-side gap for the single-coset comb

Use the ordinary multiplier \(s(x)=\chi_q(1-x)\) over a finite field of order \(q\equiv1\pmod4\), with \(\chi_q(0)=0\), \(Q=(\mathbb F_q^\times)^2\), \(n=(q-1)/2\), and physical Paley convolution \(K\) on \(\widehat Q\). The threshold size is \(m_{\rm cr}=n/\sqrt q\). For a physical coset \(C\) of order \(m\), write \(H\le Q\) for the annihilator of its subgroup, \(d=|H|=n/m\), \(e_C=\mathbf1_C/\sqrt m\), and \(\kappa_C=\langle e_C,Ke_C\rangle=d^{-1}\sum_{x\in H}s(x)\). This note develops the ordinary-side counting observation in Fable's supplement. It awaits independent review. [Fable's side comparison](round-296-square-order-control.md#补充侧别也是判别输入2026-12-04-晚)

The reversed square trajectory directly fails the credited first-gate conclusion in the reported controls. Its R296 physical row statistic and Fourier shares also have direct readings. The reverse symbol changes an R287 parity-conditioned hypothesis, and the exact (7) score on that side remains unverified. [Scope of the reverse transfer](round-296-square-control-transfer-audit.md#one-place-where-the-reverse-sign-changes-an-r287-hypothesis)

## Even and odd annihilators

Put \(P=\#\{x\in H:s(x)=1\}\) and \(\lambda=m/m_{\rm cr}=\sqrt q/d\). The ordinary identity is \(s(x)s(-x)=s(x^2)\). If \(d\) is even, group \(H\setminus\{1,-1\}\) into \(\{x,-x\}\) pairs. Each pair either contains a positive sign or has two negative signs, in which case \(s(x^2)=1\). The square image of each pair is distinct, so \(d/2-1\le 2P\). In particular \(1+\kappa_C=(1+2P)/d\ge1/2\).

If \(d\) is odd, \(H'=H\cup(-H)\le Q\), using \(-1\in Q\). The nontrivial quadratic character of \(H'\) is positive on \(H\) and negative on \(-H\). Write the negative of its twisted sum as
\[
 B=\sum_{x\in H}(s(-x)-s(x)).
\]
The elementary Jacobi entry bound gives \(|B|\le\sqrt q\). For any character \(\psi\) on \(H'\), extend it to \(Q\) and average its extensions there to obtain \(\sum_{x\in H'}s(x)\psi(x)\). Each extension has \(\left|\sum_{x\in Q}s(x)\psi'(x)\right|\le\sqrt q\), by resolving the square indicator into the two full-field Jacobi sums. This works over all the stated field orders.

Squaring permutes the odd subgroup. With \(P_2=\#\{x\in H\setminus\{1\}:s(x)=s(x^2)=1\}\), the number of negative values of \(s(-x)\) for \(x\ne1\) is exactly \(2P-2P_2\). It follows that
\[
 B=2d-2+s(-1)-6P+4P_2,
 \qquad
 \boxed{\quad 1+\kappa_C\ge \frac{2-\lambda}{3}
                     +\frac{1+s(-1)+4P_2}{3d}\quad(d\text{ odd}).}       \tag{1}
\]
Thus the ordinary-side negative gap holds even for odd annihilator order when the physical coset size is bounded by \((2-\varepsilon)m_{\rm cr}\). Both proofs use the ordinary multiplier. [Jacobi bound and normalization](round-296-square-control-transfer-audit.md#the-square-side-comb-and-an-existing-prime-only-gap-at-its-scale)

## Uneven nonnegative depth on a single coset

For \(f\ge0\) supported on \(C\), put \(u=\langle f,e_C\rangle\), \(J=\mathbf1\mathbf1^*/n\), and \(Q_+=(I-J+K)/2\). On \(C\) the field \(Ke_C\) is \(\kappa_Ce_C\). Consequently the positive-sector images of \(u e_C\) and \(f-u e_C\) are orthogonal, and
\[
 2\|Q_+ f\|^2\ge (1+\kappa_C-m/n)u^2.
\]
On the other hand, \(\|f\|_1=\sqrt m\,u\), so the entry bound gives \(2\|Q_+f\|^2\ge\|f\|^2-(\lambda+m/n)u^2\). Minimizing over \(u^2\) gives
\[
\boxed{\qquad 2\|Q_+f\|^2\ge
          \frac{1+\kappa_C-m/n}{1+\kappa_C+\lambda}\,\|f\|^2 .\qquad}    \tag{2}
\]
For every fixed \(\Lambda<2\) the ratio in (2) has a positive lower bound at large \(q\), uniformly in \(m/m_{\rm cr}\le\Lambda\). For even \(d\) any fixed finite upper bound on \(m/m_{\rm cr}\) suffices. The bound holds for uneven nonnegative depths on the coset.

The factor two in the ordinary all-field size range is sharp. In \(q=r^2\) with \(r\equiv1\pmod4\), take \(H\) to be the square subgroup of the norm-one torus, of odd order \((r+1)/2\). The norm-one identity gives \(s=-1\) on \(H\setminus\{1\}\). Here \(m=r-1\), \(m/m_{\rm cr}=2r/(r+1)\to2\), and the constant coset probe has \(Q_+e_C=0\). This is a genuine ordinary-side spectral profile. The actual ordinary-side trajectory need not occupy that profile. By contrast, the reversed subfield comb already has zero corresponding gap at \(m/m_{\rm cr}\to1\). [Norm-one identity](../../research/parallel-crossratio-21.md#4-uniform-individual-saving-and-the-square-order-check) · [Reversed subfield comb](round-296-square-control-transfer-audit.md#the-square-side-comb-and-an-existing-prime-only-gap-at-its-scale)

## Two different subgroups at critical total size

Write \(k(i-j)=m_{\rm cr}K_{ij}\). The nonnegative entries \(1+k(i-j)\) of the normalized negative-sign deficit satisfy, on a coset of ratio \(\lambda\),
\[
 m^{-2}\sum_{i,j\in C}(1+k(i-j))=1+\kappa_C/\lambda.
\]
The even and odd bounds above make this uniformly positive when \(\lambda\ge 1/2+\epsilon\) for fixed \(\epsilon>0\). Thus a critical-size set containing a coset of that size has a fixed negative rectangular gap. The same holds if the set misses only a sufficiently small fraction of the coset, since \(0\le1+k(i-j)\le2\).

For distinct subgroup orders, the union of **two** cosets of total size asymptotic to \(m_{\rm cr}\) always has a fixed ordinary-side gap. If the deficit tends to zero, neither coset can have limiting size ratio above \(1/2\), so both ratios tend to \(1/2\). For cosets \(C_i\) of subgroups \(L_i\) and orders \(m_i\), the constant probes have Fourier support on \(L_i^\perp\) and constant Fourier modulus there. Therefore
\[
 |\langle e_{C_1},K e_{C_2}\rangle|
     \le \frac{|L_1\cap L_2|}{\sqrt{m_1m_2}} .                         \tag{3}
\]
Since \(m_1/m_2\to1\) and the orders are distinct, the right side tends to zero. Otherwise each index over the intersection would be bounded and their ratio could approach one only by becoming equal. However a vanishing total deficit and the nonnegative terms \(1+k(i-j)\) force the cross pairing to tend to \(-1/2\), a contradiction. The conclusion has a uniform gap in a fixed sufficiently small window about the critical total size, by the same contradiction argument as the size tends to that scale.

More generally, for a bounded union of cosets with critical total size and vanishing deficit, keep the cosets whose normalized sizes have a positive limit after a subsequence. Every pair of these cosets has a constant fraction of the normalized rectangular mass. By (3) and its forced cross pairing, their subgroup intersection has order at least \((1-o(1))m_i m_j/m_{\rm cr}\). All their intersection indices are bounded on that subsequence. It follows that these large cosets are unions of a bounded number of cosets of their common intersection. The discarded small cosets contain \(o(m_{\rm cr})\) sites. This reduces that finite-union saturation mechanism to a bounded common-subgroup profile without a prime-field incidence estimate.

The ordinary-side lower bound for \(d^{-1}\sum_H(1+s)\) replaces the prime-only input in the earlier low-order phase argument. For a union of two parallel cosets of critical total size, each has \(m\sim m_{\rm cr}/2\), so the twisted Jacobi coefficient bound is \(\left|d^{-1}\sum_H s\xi\right|\le\lambda\sim1/2\). The order-two alignment would make this coefficient tend to \(-1\), and is excluded. The only remaining two-parallel-coset alignment at that total size is the order-four sign profile. [Low-order phase argument](round-296-critical-parallel-coset-phase-gap.md#the-two-coset-negative-profile-has-only-two-possible-alignments)

As in the earlier nonnegative cone argument, a fixed rectangular gap gives a fixed \(Q_+\) bound for **all** nonnegative fields on the near-critical union. Write \(e_B=\mathbf1_B/\sqrt{|B|}\). If the normalized probe nearly achieves the maximal first norm \(\sqrt{|B|}\), it is close in counting norm to \(e_B\) and inherits its leakage. Otherwise the entry bound yields a fixed Rayleigh deficit directly after shrinking the total size window. [Existing cone transfer](round-296-mixed-coset-terminal-exterior-return.md#a-nonnegative-terminal-row-has-signed-return-outside-the-cover)

## Consequence for the actual sender and the side controls

Suppose one of the supports above carries a nonnegative restriction \(f\) of decision-scale counting norm on the actual cold terminal factor, or on the cold difference restricted to the original receiving subset. In the latter case \(f=\mathbf1_D U\), \(D\subseteq S\), \(U=A_b^0-A_a^0\), and nonnegativity follows from the genuine receiver identity. In either case write \(V\) for the full factor or difference and \(E=\operatorname{supp}(f)\). The exact exterior return is
\[
 -\langle Kf,\mathbf1_{E^c}V\rangle
     =\langle f,(I+K)f\rangle-\langle f,(I+K)V\rangle .                 \tag{4}
\]
On the genuine prime qualifying class the last term is \(o(N\|f\|)\) by the true phase and mean. The first term is bounded below by a fixed multiple of \(\|f\|^2\) by the ordinary-side gap. The previous transfer to the compensated source incurs \(O_\eta(N^2/M)+o_M(N^2)\) at decision scale and retains the exact restored price. The prime limit precedes the outer \(M\) limit. The new arithmetic proof uses only the side and finite-field identities. The structural premise on the receiver, an upper bound on the remaining exterior response, and the original full R287(7) remain open. [Physical exterior return and full price](round-296-mixed-coset-terminal-exterior-return.md#the-same-sign-is-forced-in-the-actual-common-sender)

The side control and the prime control answer different questions. The reversed square controls show the hinge and R296 row behavior on a true trajectory. The ordinary forward square control tests the side gap while retaining the square field. The reversed prime control tests whether the obstacle persists when the sign is reversed but the field is prime. A prime need not have a subgroup in the critical window, and the coset theorem supplies no structural reduction for such a prime. [Three-way comparison and scope](round-296-square-order-control.md#补充侧别也是判别输入2026-12-04-晚)

## Replays

The companion checker uses exact field symbols, integer sign counts, and Arb checks of the normalized coset mean. It covers 30 prime and 43 square subgroups in its specified finite size band, with 7,648 exact doubling checks. It also checks two cross bounds and four uneven-depth cone bounds. At \(r=13,41,101\) it checks the reversed critical subfield and the ordinary doubled-size half-torus.

The optional binary64 replay propagates the original zero-start cold and warm paths and computes the original hinge using the even cyclic kernel. At \(1009^2\) forward it reproduces the saved \(H/N=0.00198702039527\) and 158 receiving rows. At \(3167^2\) forward it yields \(T=172\), \(\|x_b\|^2/\sqrt T=2.32243883294\), and \(H=0\) with no receiving rows. The pass at \(3167^2\) uses the original horizon and \(\eta=1/200\). The matching archived square reverse gives \(H/N=1.33811555357\), and the nearby archived prime reverse \(p=10000121\) has no receiving rows. These are finite binary64 comparisons of the hinge. [Checker](round-296-ordinary-side-single-coset-gap-check.py) · [Archived reverse rows](round-296-square-order-control.jsonl)
