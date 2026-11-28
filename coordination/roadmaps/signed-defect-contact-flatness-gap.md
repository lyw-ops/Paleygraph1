# A prime restriction on nearly flat signed-defect contacts

An R221 contact whose norm is very close to its pointwise cap forces an exactly monochromatic multiplicative subgroup of a prescribed size. The derivative of its true endpoint path makes the resulting flatness bound uniform even at shrinking offsets. This restricts the most concentrated contacts in the vanishing-defect branch. The deductions await independent review.

## A bound at the original offset scale

Fix the sign \(\sigma\) and use the [actual contact](signed-defect-contact-transport.md#an-identity-between-two-actual-minimizing-rows) \(u=u_d\) of mass \(\sqrt n\), with \(r=r_\sigma\), \(x=u_0\), \(E=\|u_{\rm bulk}\|^2\), \(a=r-d/\sqrt T\), and \(g=x-a=mE\). Write \(\delta=d/\sqrt T\), \(\tau=mx\), and

\[
 \varepsilon=1-\frac{\|u\|^2}{x\sqrt n},\qquad
 \kappa_{p,\sigma}=\frac{1}{\sqrt n}
 \max\bigl\{|B|: B\le Q,\ s(b)=\sigma\ \text{for all }b\in B\setminus\{1\}\bigr\}.
\]

The maximum includes \(B=\{1\}\). There are absolute \(c,\delta_0>0\) such that for all sufficiently large target primes and \(0<\delta\le\delta_0\),

\[
 \boxed{\qquad
 \varepsilon\ \ge\ c\,\delta\,(r-\kappa_{p,\sigma})_+^2 .
 \qquad}                                                           \tag{1}
\]

To see how the scale \(\delta\) enters, let \(E_*\) be the least bulk energy of an endpoint optimizer. The [initial interval](signed-defect-rooted-prefix-average.md#the-first-support-interval-and-its-rooted-energy) gives \(x(0^+)=r\) and \(E(0^+)=E_*\). The identity \(x'_d=m_dE'_d/2\), with \(E'_d\le0\) and \(m_d\) increasing, gives

\[
 r-x\ \le\ \tfrac12 m(E_*-E).
\]

Every endpoint coordinate is at most \(r\), by translating that coordinate to the mark and averaging with reflection to keep evenness. Thus \(E_*\le r\sqrt n-r^2\). Since \(E=x\sqrt n(1-\varepsilon)-x^2\), we get

\[
 r-x\ \le\ \frac{m\sqrt n}{2}\bigl(r-x+x\varepsilon\bigr).           \tag{2}
\]

If \(\varepsilon\le1/4\), then \(E\asymp\sqrt n\) because \(x\ge r-\delta\) and \(r\) is bounded above and below. Hence \(m\sqrt n\ll g\le\delta\). Taking \(\delta_0\) small and absorbing the \(r-x\) term in (2) gives

\[
 r-x\ll g\varepsilon,\qquad
 g\asymp\delta,\qquad
 \alpha:=\frac{m\sqrt n}{2(1+\tau)}\asymp\delta .                     \tag{3}
\]

The second assertion uses \(\delta=g+(r-x)\). This gives a multiplier at the offset scale on every sufficiently flat contact, including arbitrarily short initial intervals.

## Rounding by translations

The [translated contact identity](../../research/codex-static-signed-defect-221.md#a-necessary-constraint-on-the-actual-contact) gives, for every frequency shift \(h\),

\[
 x-u_h\ \ge\ \frac{\alpha}{\sqrt n}\,\|u-u^{(h)}\|^2.               \tag{4}
\]

In particular \(u_h\le x\). Apply the [marked translation rounding argument](../../research/parallel-endpoint-10.md#a-translation-test-with-the-mark-retained) with \(0<\eta\le1/2\), \(L=\sqrt n/x\), and \(S=\{h:u_h\ge(1-\eta)x\}\). For completeness, the mass outside \(S\) is at most \((\varepsilon/\eta)\sqrt n\), and

\[
 (1-\varepsilon/\eta)L\le |S|\le L/(1-\eta),\qquad
 \|u-x\mathbf1_S\|^2\le 2x\sqrt n\,\varepsilon/\eta.
\]

The norm bound uses \(u_i^2\le xu_i\) outside \(S\) and \(x-u_i\le \eta u_i/(1-\eta)\) on \(S\). By (4) and the triangle inequality, for \(h\in S\) one has \(|S\triangle(S+h)|\le L\omega\), where

\[
 \omega=\left(2\sqrt{2\varepsilon/\eta}+\sqrt{\eta/\alpha}\right)^2.
\]

Put \(b=1-\varepsilon/\eta\). If \(2\omega<b\), then \(H=S-S\) is a subgroup. For \(h\in S-S\) the symmetric difference is at most \(2L\omega\), so for \(h,k\in S-S\) the set and its translate by \(h-k\) still overlap. Also \(0\in S\), so \(S\subset H\). Summing the overlaps for \(h\in H\) gives \(|H|(|S|-L\omega)\le |S|^2\). If \(b>1/2\), the contact puts more than half its normalized mass on \(H\). At each \(z\in B=H^\perp\) those terms have phase one and the other terms cannot cancel them. The exact sector therefore forces \(s(z)=\sigma\) on \(B\setminus\{1\}\). The size bound becomes

\[
 \kappa_{p,\sigma}\ \ge\ x(1-\eta)(1-\omega/b).
\]

For \(\varepsilon>0\) choose \(\eta=\sqrt{\alpha\varepsilon}\) when \(\varepsilon/\alpha\) is smaller than a sufficiently small absolute constant. Then \(\varepsilon/\eta=\eta/\alpha=\sqrt{\varepsilon/\alpha}\), so the subgroup hypotheses hold. The mass fraction on \(H\) is at least \(1-O(\sqrt{\varepsilon/\alpha})\), and \(x-\kappa_{p,\sigma}\ll\sqrt{\varepsilon/\alpha}\). Equation (3) yields \(r-\kappa_{p,\sigma}\ll\sqrt{\varepsilon/\delta}\). If \(\varepsilon/\alpha\) is larger, then (3) already gives \(\varepsilon\gg\delta\), which suffices since \(r=O(1)\). The case \(\varepsilon>1/4\) follows from the same bound on \(r\). When \(\varepsilon=0\), \(u\) is exactly flat on its support. By (4) every point of this support is a period, so its annihilator has order \(x\sqrt n\) and is monochromatic. Equation (2) gives \(x=r\) for this case. This proves (1).

## Arithmetic consequences for the two signs

The [Jacobi entry bound](../../research/fourier.md) gives \(r_\sigma\ge1/\sqrt2-o(1)\) uniformly on both signs. In fact \(j+c P_\sigma e_0\), with \(c=2\sqrt n/(1+\sqrt p)\), is nonnegative by the off-diagonal entry bound and has the stated marked limit. The following bounds hold for the subgroup maximum.

| Prime class | Sign | Upper bound for \(\kappa_{p,\sigma}\) |
| --- | --- | --- |
| \(p\equiv1\bmod8\) | Plus | \(1+o(1)\) |
| \(p\equiv1\bmod8\) | Minus | \(1/2+o(1)\) |
| \(p\equiv5\bmod8\) | Plus | \(\sqrt{7/15}+o(1)\) |
| \(p\equiv5\bmod8\) | Minus | \(1/\sqrt2+o(1)\) |

For the first row, \(B\cup\{0\}\) is a clique and the prime bound gives \(|B|(|B|+1)\le n\). On the minus side an even subgroup of order at least four is impossible, since for \(b\ne\pm1\) in it the identity \(s(b^2)=s(b)s(-b)\) produces a positive point. For odd \(B\) at \(p\equiv1\bmod8\), the [fractional-linear map on the antipodal union](delayed-window-dual-cosets.md#single-cosets-and-prime-odd-order-subgroups) gives a clique of size \(2|B|-1\) on the minus side. For the third row, \(-1\) excludes even subgroups because \(s(-1)=-1\), and the [R209 odd positive subgroup bound](../../research/gpt-odd-subgroup-indicator-deficit-209.md) gives \(|B|\le(\tfrac12\sqrt{14/15}+o(1))\sqrt p\). For the fourth row, the signed Paley Rayleigh quotient on the odd antipodal union gives \(2|B|-3\le\sqrt p\). The clique bounds use the prime-field theorem of [Hanson–Petridis](https://arxiv.org/abs/1905.09134).

Thus \(\varepsilon\gg d/\sqrt T\) without a further mark hypothesis for the minus sign at \(p\equiv1\bmod8\) and the plus sign at \(p\equiv5\bmod8\). The same conclusion holds whenever the endpoint stays a fixed distance above its row in the table. It also holds for both signs on the [relative-density-one prime set with no balanced shifted-prime divisors](../../research/coset-progression-gap.md#removing-the-exception-on-density-one-primes). Indeed \(|B|\mid p-1\) and the arithmetic bounds above give \(|B|=O(\sqrt p)\), so on that set \(\kappa_{p,\sigma}=o(1)\).

At a fixed positive offset this forces a gap of order at least \(n^{1/3}\) from the counting squared-energy cap \(x\sqrt n\) in the stated regimes. Contacts with much smaller energy than that cap, including the scale \(\sqrt T\) in the static criterion, are still possible under this bound. The prime-uniform rooted-prefix estimate and the original first credited delayed tail remain open.

## Finite checks

The [integer subgroup replay](../../research/paley-damped-coset-check.py) checked the even-order sign counts, the signed Rayleigh quotient and the fractional-linear clique construction through \(p=20000\), covering 16,309 nontrivial subgroups at 1,125 primes.

At \(p=997,d=1/2\), the [endpoint prefix certificate](../../research/paley-signed-defect-endpoint-prefix-certificate.py) and [contact support certificate](../../research/paley-signed-defect-support-exit-certificate.py) give exact enclosures of \(r,E_*,b_d\). The contact scalars follow from \(m=(\tau+\|b_d\|_1)/\sqrt n\) and \(\tau-\|b_d\|^2=a m\). The slack \(m(E_*-E)/2-(r-x)\) exceeded \(0.00367\) and \(0.01553\) for the two signs, respectively. The flatness deficits there exceed \(0.84\). These interval computations check the mark and energy comparison at these two contacts.
