# A bounded parallel-coset profile needs low-order phase differences

Use the ordinary prime multiplier \(s(x)=\chi_p(1-x)\) on \(Q=(\mathbb F_p^\times)^2\), with \(\chi_p(0)=0\), \(p\equiv1\pmod4\), \(n=(p-1)/2\), and physical grid \(\widehat Q\). Let \(L\le\widehat Q\) have order \(m\) with \(c_m m_{\rm cr}\le m\le(1+\gamma)m_{\rm cr}\), where \(m_{\rm cr}=n/\sqrt p\), \(c_m>0\) is fixed and \(\gamma>0\) is sufficiently small. Set \(H=L^\perp\), \(d=|H|=n/m\), and let \(P_L\) average on the physical \(L\)-cosets. This draft constrains the aligned exterior branch and the possible early prefix profiles using the ordinary sign. The original sender comparison takes the prime limit at fixed sufficiently large \(M\), before \(M\to\infty\). It awaits independent review. [Aligned exterior branch](round-296-coset-aligned-exterior-return.md)

## Compression on the full set of parallel cosets

For a physical coset \(C\), take \(e_C=\mathbf1_C/\sqrt m\). For distinct parallel cosets \(C_j\) and a real combination \(f=\sum_j \alpha_j e_{C_j}\), take the restricted physical characters \(\xi_j=(C_j-C_1)|_H\). Their phases on \(H\) are well defined and \(\xi_1=1\). Unitary Fourier transformation gives
\[
 \|f\|^2=\sum_j\alpha_j^2,\qquad
 \langle f,(I+K)f\rangle
    =\frac1d\sum_{x\in H}(1+s(x))\left|\sum_j\alpha_j\xi_j(x)\right|^2.  \tag{1}
\]
For one coset the previous prime-field gap gives \(\mathbb E_H(1+s)\ge c_*>0\) throughout the stated size range. In the vicinity of \(m_{\rm cr}\) use R20's within-set deficit. For smaller \(m\), the entry bound gives \(|\langle e_C,Ke_C\rangle|\le m/m_{\rm cr}\). In particular \(\{s=1\}\) has fixed positive density in \(H\). [Within-set prime gap](../../research/parallel-rectangle-20.md#3-consequence-for-within-set-rectangles) · [Single-coset size range](round-296-coset-aligned-exterior-return.md#an-exact-probe-and-a-bound-for-exterior-sets)

Fix a bound \(r_0\) on the number of cosets and a fixed \(\rho>0\). There are \(R<\infty\) and \(c>0\) such that for all sufficiently large primes, whenever
\[
  |\alpha_1|\ge \rho\|f\|,\qquad
  \operatorname{ord}((C_j-C_1)|_H)>R\quad(j>1),
\]
one has \(\langle f,(I+K)f\rangle\ge c\|f\|^2\). The coefficients may have either sign. The size bound is on each coset, so the union can have a fixed multiple of the critical size.

Suppose otherwise along a sequence with \(\|f\|=1\), \(\langle f,(I+K)f\rangle\to0\), and every indicated order tending to infinity. Pass to a subsequence with fixed \(r\le r_0\) and convergent coefficients. Map \(H\) into the torus \(\mathbb T^{r-1}\) by \((\xi_2,\ldots,\xi_r)\). Let \(\nu_p\) be Haar probability on the resulting finite subgroup and \(\nu_{+,p}\) be the pushforward of \(\mathbf1_{\{s=1\}}/d\). Take weak limits \(\nu,\nu_+\). The Fourier coefficients of \(\nu_p\) are zero or one, so \(\nu\) is Haar probability on a closed subgroup \(\mathcal V\) of this torus. Also \(0\le\nu_+\le\nu\) and \(\nu_+\) has mass bounded below. Equation (1) and convergence of the coefficients give \(\int|F|^2d\nu_+=0\) for \(F=\sum_j\alpha_j\xi_j\) in the limiting coordinates.

The restriction of every \(\xi_j\) with \(j>1\) to the identity component \(\mathcal V^0\) is nontrivial. Otherwise some fixed positive power of that coordinate would be trivial on \(\mathcal V\), because \(\mathcal V/\mathcal V^0\) is finite. Its Fourier coefficient of \(\nu_p\) would then eventually be one, contradicting the diverging order. Thus on each component the constant coefficient of \(F\) in the \(\mathcal V^0\) variable is \(\alpha_1\ne0\). The restriction of \(F\) is a nonzero real-analytic trigonometric polynomial and has a zero set of Haar measure zero. This contradicts \(0<\nu_+\le\nu\) supported on the zero set. The argument adapts the earlier finite-phase compactness step. The singled-out coefficient removes the need to assume near-critical size for the whole union. [Earlier compression compactness](../../research/critical-coset-phases.md#compression-gaps-for-growing-quotient-orders)

## The two-coset negative profile has only two possible alignments

For two distinct parallel cosets assume \(\alpha_1,\alpha_2\ge0\), \(\|f\|=1\). Suppose along a sequence the form (1) tends to zero. Write \(\xi=\xi_2\) and let \(k=\operatorname{ord}\xi\). The fixed positive mass of \(s=1\) gives \(|\alpha_1-\alpha_2|\to0\), since \(|\alpha_1+\alpha_2\xi|\ge|\alpha_1-\alpha_2|\). Hence both coefficients tend to \(1/\sqrt2\). Positive sign mass must occur where the phases concentrate near \(-1\). The order \(k\) is bounded by the preceding argument. Pass to a fixed \(k\). It must be even, since the only zero phase of \(1+\xi\) is \(\xi=-1\). Moreover
\[
         s(x)=-1 \quad\text{at all but }o(d)\text{ points outside }
                                     \{x\in H:\xi(x)=-1\}.             \tag{2}
\]
In particular \(-1\in H\). The ordinary symbol satisfies the exact identity
\[
                       s(x)s(-x)=s(x^2).                              \tag{3}
\]
If \(\xi(-1)=1\), take \(x\) in phase 1. Then \(x,-x,x^2\) are all outside phase \(-1\). Each has sign \(-1\) by (2) for all but \(o(d)\) choices of \(x\) in that phase, since squaring has fibers of size at most two. This contradicts (3). Hence \(\xi(-1)=-1\). For even \(k\ge6\), take \(x\) with phase a primitive \(k\)-th root. Its phase, its negative and its square all avoid \(-1\). This gives the same contradiction. Thus \(k=2\) or \(k=4\).

Now take \(x\) again in phase 1. Its own sign and its squared sign equal \(-1\) outside \(o(d)\) exceptions. By (3), \(-x\) has sign \(+1\) except at \(o(d)\) exceptions. The map \(x\mapsto-x\) sends the phase 1 coset onto the phase \(-1\) coset. Thus, up to \(o(d)\) signs, the two alternatives are precisely

| Quotient order \(d\) | Difference order \(k\) | Required sign profile on \(H\) |
| --- | ---: | --- |
| \(d\equiv2\pmod4\) | 2 | \(s=+1\) on phase \(-1\), \(-1\) elsewhere |
| \(d\equiv4\pmod8\) | 4 | \(s=+1\) on phase \(-1\), \(-1\) elsewhere |

The congruences are exactly \(\xi(-1)=-1\) for a character of the indicated order. These are necessary conditions. If either pattern stays a fixed positive Hamming distance away on the stated subgroup, or the order or congruence is wrong, (1) has a fixed positive lower bound. In particular all two-coset negative profiles have a gap if \(d\) is odd or divisible by eight. The identity (3) uses the ordinary sign, so this inference cannot silently be applied to the reverse kernel.

For a signed two-coset profile with opposite coefficients in an even quotient, a vanishing (1) instead forces \(|\alpha_1|,|\alpha_2|\to1/\sqrt2\) and \(s=-1\) off phase \(+1\) except at \(o(d)\) points. Again the order is bounded. If \(k\ge3\), the phase of a primitive \(k\)-th root, its image under multiplication by \(\xi(-1)\) and its square all avoid phase 1. Equation (3) gives a contradiction outside \(o(d)\) exceptions. Therefore this opposite-sign case at even \(d\) requires order two. It gives a further gap for the signed difference up to this remaining case.

## Return to the genuine cold orbits

Use the original critical qualifying class, \(a=a_0\), \(b=4T\), \(N=T^{1/4}\), original receiver \(S\), and full price. For the endpoint negative factor \(w=P_L A_t^0\) at \(t=a,b\), the true phase and mean imply \(\|(I+K)^{1/2}w\|=o(N)\). Indeed \(Q_+ A_t^0=Q_+\delta_t^0\) and the constant projection has norm \(O(N^{1/4}+1)\), with \(P_L\) commuting with both. Let \(F\) be a union of a bounded number of parallel cosets containing \(C\), and write \(f=\mathbf1_F w\). If \(\langle e_C,w\rangle\ge c_1 N\), every coset has coefficient at most \(O(N)\) by the critical terminal and early energy bounds. If the other included cosets are all of sufficiently large difference order from \(C\), or the two-coset phase exclusions apply, then (1) gives
\[
 \|\mathbf1_{F^c}P_L A_t^0\|\gtrsim N .                              \tag{4}
\]
To see this, use \(\|(I+K)^{1/2}f\|\ge\sqrt c\|f\|\), the \(o(N)\) phase norm of \(w\), and \(\|I+K\|\le2\). Thus a full companion coset is insufficient in the stated cases, even before a height cut. The same proof applies to the signed \(P_L U\) whenever the corresponding real-coefficient phase gap applies and the tested coset has a mean of absolute size \(\gg N\). It uses \((I+K)U=o(N)\). [Genuine endpoint phases](../../research/gpt-independent-audit-276.md#cold-transport-and-the-warm-allocation)

If \(|S\cap C|\ge\tau m\) with \(\tau>0\) fixed, the hypothesis on the mean holds for \(A_b^0\) from the original threshold. It holds for \(A_a^0\) in the earlier prefix-cancellation branch, since the displaced negative increments on \(C\) require a first mass comparable to \(m\theta\) at \(a\). In that branch (4) bounds **concentration of the genuine early projected factor**, leaving its total early energy open. The individual endpoint factors and the paired differences inherit their respective nonconcentration on the same cosets at the actual lags on both floors by the \(o(N)\) lag and floor errors. For \(U\), transfer to \(\widetilde\psi\) costs \(O_\eta(N/M)+o_M(N)\) with the exact restored price \(\pi+KC_\pi-Ku_H\). The original full signed score, unrestricted support geometry, and growing-energy branch remain open. [Prefix condition](round-296-critical-coset-prefix-occupation.md#read-the-prefix-branch-before-the-original-lag-windows) · [Full price transfer](round-296-common-sender-price-contrast.md#the-source-left-after-subtracting-the-common-correction)

In particular, if the early projected negative factor has tail norm \(o(N)\) off a bounded union containing \(C\), and all its listed differences from \(C\) have order tending to infinity, then \(\langle e_C,A_a^0\rangle=o(N)\). By (1) of the prefix draft this excludes cancellation on that receiving coset. The same tail premise at \(b\) excludes the dense receiving coset itself. The remaining concentrated possibility has a bounded-order difference to a contributing coset. Diffuse profiles can still carry a main-scale tail.

## Replay and square-order control

The replay checks 1,107 compression identities with 1024-bit Arb arithmetic and the ordinary doubling relation using integer signs. Six additional compressions use the genuine \(p=181\) early and late cold factors and compare (1) against the full physical kernel. The five prime subgroups at \(p=181,433,401,601,2161\) cover odd quotient order and all three even congruence cases. The illustrative minimum normalized defects over nonnegative pairs are approximately \(0.23519,0.59469,0.50000,0.63991,0.67153\), respectively.

The genuine square-field norm-one subgroup with \(r\equiv1\pmod4\) has \(d=r+1\), with \(s=-\xi\) at every \(x\ne1\) for the quadratic character \(\xi\) on the subgroup. With equal nonnegative coefficients on the two cosets the normalized defect is exactly \(2/d\), including the identity point. This realizes the permitted quadratic alignment at growing square orders. An abstract sign table with the indicated quartic profile also satisfies (3) and has defect \(2/d\) on the quartic pair. The replay checks this purely algebraic control separately from the field symbols. [Square norm-one formula](../../research/parallel-crossratio-21.md#4-uniform-individual-saving-and-the-square-order-check) · [Replay](round-296-critical-parallel-coset-phase-gap-check.py)
