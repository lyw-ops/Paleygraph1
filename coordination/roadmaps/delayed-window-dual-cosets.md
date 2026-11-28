# Coset constraints on the delayed-window dual

This draft continues the [activation-trial dual](delayed-window-activation-majorant.md#an-exact-dual-at-mass-one) at \(T=\lceil n^{1/3}\rceil\) and \(r=1/(4T+1)\), where \(n=(p-1)/2\). It excludes some concentration patterns for the paired dual witnesses. The all-prime estimate remains open and these deductions await independent review.

## From the paired residual to individual forbidden coefficients

Let \(Q\) denote the nonzero squares, \(G=\widehat Q\), and \(s(a)=\chi(1-a)\). In the notation of (4a), write \(f_+,f_-\ge0\), \(f_{+,0}f_{-,0}=1\), \(\mu_\pm=\langle j,f_\pm\rangle\), \(g=(\mu_++\mu_-)/2<1\), \(\Delta=1-g\), and \(W=(H+\delta K)f_++(H-\delta K)f_-\). Here \(j=\mathbf1/\sqrt n\), \(H=I-jj^{\mathsf T}\), and \(\delta=(1-r)/(1+r)\). Let \(\widehat f(a)=n^{-1/2}\sum_{i\in G}f_i i(a)\). Thus \(P_+\) selects positions of sign \(+1\), \(P_-\) selects positions of sign \(-1\), and the nominal signs of \(f_+,f_-\) are respectively \(-,+\).

Put \(A^2=\|P_-f_+\|^2+\|P_+f_-\|^2\). Inequality (4b) gives \(r A\le\|W\|/(1+\delta)\). Subtracting the two \(r\)-terms in the sector formulas for \(W\) gives

\[
\left(\|P_+ f_+\|^2+\|P_- f_-\|^2\right)^{1/2}
\le \frac{\|W\|}{1+\delta}+rA
\le \frac{2\|W\|}{1+\delta}=:\varepsilon .
\tag{1}
\]

Every forbidden positional coefficient of either witness is consequently at most \(\varepsilon\) in modulus. If the dual ratio is \(\gg T^{1/4}\), then \(\varepsilon=O(\Delta T^{-1/4})\) and \(\mu_+,\mu_-\) are bounded below uniformly. Indeed \(\mu_\pm\le2\), and the entry bound for \(K\) and \(f=Jf+\sigma Kf+2P_{-\sigma}f\) give \(f_0\le (1/\sqrt n+\sqrt{p/n})\mu_f+2\varepsilon\) for either nominal sign \(\sigma\). The reciprocal root constraint and the upper bound on each root give a positive lower bound on each root and then on each \(\mu_f\).

## Single cosets and prime odd-order subgroups

Take a subgroup \(B\le Q\) of order \(b\), and a frequency coset \(C\) of \(B^\perp\). For a nonnegative \(f\) of nominal sign \(\sigma\) put \(\mu=\langle j,f\rangle\) and \(m(C)=n^{-1/2}\sum_{i\in C}f_i\). At every \(a\in B\) the characters in \(C\) have a common phase. The reverse triangle inequality gives \(|\widehat f(a)|\ge (2m(C)-\mu)_+\). If \(k=|\{a\in B:s(a)=-\sigma\}|\), then

\[
\sqrt{k}\,(2m(C)-\mu)_+\le\|P_{-\sigma}f\|.
\tag{2}
\]

This puts an absolute, rather than relative squared-norm, restriction on coset concentration. In a family with the above dual ratio, a coset holding \(1/2+\eta\) of its witness mass for any fixed \(\eta>0\) must eventually have \(s(a)=\sigma\) for **every** \(a\in B\setminus\{1\}\). The inference uses the small absolute residual in (1) and holds for varying \(B,C\).

For an even \(b\) on the negative side, \(k\ge (b-2)/4\) in every eligible field. Pair \(a\) with \(-a\) on \(B\setminus\{1,-1\}\). Each pair either contains a positive sign or has \(s(a^2)=s(a)s(-a)=+1\). The square is nonidentity and different pairs yield different squares. Each positive point is counted at most twice. Thus (2) gives \(m(C)/\mu\le 1/2+O(\Delta T^{-1/4}/\sqrt b)\) for \(b\ge4\) on a purported failing prime family, even when its frequency cosets are much larger than \(\sqrt n\).

Assume now that \(p\) is prime, \(b>1\) is odd, and \(B\) has exact sign \(\sigma\) off the identity. Let \(U=B\cup(-B)\) and \(\eta_U(x)=1\) on \(B\), \(-1\) on \(-B\). Squaring permutes \(B\), so \(s(-a)=+1\) for \(a\in B\setminus\{1\}\). Apart from diagonal and antipodal pairs, this gives the following signed differences on \(U\):

\[
\begin{cases}
\chi(x-y)=1 &(\sigma=+1),\\
\chi(x-y)=-\eta_U(x)\eta_U(y) &(\sigma=-1).
\end{cases}
\tag{3}
\]

At antipodal pairs \(\chi(x-y)=\chi(2)\), since \(U\subset Q\). In both signs the unit vector on \(U\) with entries constant for \(\sigma=+1\), and with relative signs \(\eta_U\) for \(\sigma=-1\), has a signed Rayleigh quotient \(2b-2+\chi(2)\) for the additive Paley sign matrix. The normalization is before dividing that matrix by \(\sqrt p\). The square identity of the additive matrix gives \(2b-2+\chi(2)\le\sqrt p\).

When \(p\equiv1\pmod8\), \(\chi(2)=+1\). On the positive side \(U\) itself is a Paley clique. On the negative side choose \(a\in B\setminus\{1\}\) and let \(\phi(x)=(x-a)/(x-1)\) on \(U\setminus\{1\}\). For \(x\ne y\) in this domain,

\[
\chi\big(\phi(x)-\phi(y)\big)=\chi(a-1)\chi(x-y)\chi(x-1)\chi(y-1)=1.
\]

Indeed \(\chi(a-1)=-1\), \(\chi(x-1)=-\eta_U(x)\), and the second line of (3) holds even for antipodal pairs when \(\chi(2)=+1\). So the transformed set is a genuine prime-field clique of size \(2b-1\). Hanson–Petridis gives the following necessary conditions for majority concentration on a single coset with odd \(b>1\) in a failing family:

\[
\begin{array}{ll}
(2b)(2b-1)\le n & (p\equiv1\bmod8,\ \sigma=+1),\\
(2b-1)(2b-2)\le n & (p\equiv1\bmod8,\ \sigma=-1),\\
2b-3\le\sqrt p & (p\equiv5\bmod8,\ \sigma=\pm1).
\end{array}
\tag{4}
\]

For \(p\equiv1\bmod8\) this rules out odd-annihilator majority concentration when the frequency coset has size at most \((2-\epsilon)\sqrt n\), for any fixed \(0<\epsilon<2\). The prime improvement on the negative side comes from changing variables on the signed antipodal union and then using the ordinary clique theorem. For even \(b\) on the positive side the old necessary condition \(b(b-1)\le n\) still follows directly from the clique bound on \(B\). [Hanson–Petridis, Corollary 1.5](https://arxiv.org/pdf/1905.09134) · [Earlier subgroup sign identities](../../research/subgroup-modes.md#compression-to-frequency-cosets)

## Several same-parity cosets on the negative side

Let \(B\) have even order \(b\to\infty\), and let \(E\) be a union of at most \(L\) cosets of \(B^\perp\) whose representatives have the same value at \(-1\). This value is independent of the representatives. Write \(M=n^{-1/2}\sum_{i\in E}f_i\) for the mass of a nonnegative \(f\) of nominal sign \(-1\) on \(E\). Then, for every integer \(N\ge8\),

\[
\|P_+ f\|^2\ \ge\
\tfrac14 (b/N^{L-1}-2)_+\big((1+\cos(4\pi/N))M-\mu\big)_+^2 .
\tag{5}
\]

To prove this, fix one representative and consider the relative phases of the others on \(B\). Partition each phase circle into \(N\) equal intervals. At least \(b^2/N^{L-1}\) ordered pairs of points of \(B\) lie in the same phase box, by Cauchy–Schwarz. Each ratio occurs \(b\) times among all ordered pairs. Hence at least \(b/N^{L-1}\) points have every relative phase within \(2\pi/N\) of zero. For such \(x\notin\{1,-1\}\), all three of \(x,-x,x^2\) have relative phases within \(4\pi/N\). At least one of the three has positive sign. At that position the real part of the normalized coefficient after removing the common reference phase is at least \((1+\cos(4\pi/N))M-\mu\). Each tested position is one of the three outputs for at most four choices of \(x\). Summing the squared lower bounds on distinct positive positions proves (5).

Take \(p\to\infty\) at fixed \(N\), then \(N\to\infty\). In a failing family \(M/\mu\le1/2+o(1)\) uniformly on these covers. This constraint allows high mass spread across both parities or across a growing number of cosets.

## The pair on translated sumsets

Define \(R(d)=\sum_i f_{+,i}f_{-,i+d}\). Its mean is \(\mu_+\mu_-\), and its unitary positional coefficients have modulus \(\sqrt n\,|\widehat f_+(a)\widehat f_-(a)|\). At every nonidentity position one factor is forbidden and the other is at most its total normalized mass. Parseval and (1) therefore give

\[
\|R-\mu_+\mu_-\mathbf1\|\le\sqrt n\,\max(\mu_+,\mu_-)\,\varepsilon .
\]

For any \(I,J_0\subset G\) put \(d=|J_0-I|/n\), and normalize the two counting masses to probability measures \(\pi_\pm=f_\pm/(\sqrt n\mu_\pm)\). Nonnegativity, retaining all the terms with \(i\in I\) and \(i+d'\in J_0\), gives

\[
\pi_+(I)\pi_-(J_0)
\le d+\frac{\varepsilon}{\min(\mu_+,\mu_-)}\sqrt{d(1-d)} .
\tag{6}
\]

The square root uses the centered indicator of \(J_0-I\). In particular no two sets with difference set \(o(n)\) can both carry fixed positive fractions of the two respective spectra in a failing family. Also \(R(0)\ge1\), and at most \(O(n/\sqrt T)\) shifts can have \(R(d')\ge1\), since \(1-\mu_+\mu_-\ge\Delta\) and \(\varepsilon=O(\Delta T^{-1/4})\). This restriction measures joint concentration and retains the mass-deficit scale.

For two bounded coset covers with frequency subgroups \(A_+,A_-\), the difference set has size at most the product of the numbers of cosets times \(|A_++A_-|\). Thus (6) applies even to distinct covers whenever the positional annihilators have an intersection of growing order. If two single cosets each carry strictly more than half of their respective spectra by a fixed amount, (2) further forces their positional annihilators to intersect only at the identity for large \(p\), since the exact signs required on that intersection are opposite.

## Exact finite replay

The [checker](../../research/paley-damped-coset-check.py) used integer field arithmetic for 16,309 nontrivial subgroups at all 1,125 eligible primes through 20,000. It verified the lower bound on the number of positive signs for 11,253 even subgroups. It checked the signed difference matrices on 790 odd-subgroup antipodal unions and the clique condition when \(p\equiv1\bmod8\). On the negative side it constructed 191 fractional-linear images, including a clique of size 21 from the order-11 negative subgroup at \(p=19009\).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  .venv/bin/python -B research/paley-damped-coset-check.py --bound 20000
~~~

A separate floating-point check at \(997,22769,151^2\) used the two factors of the damped iterate as \(f_-,f_+\). It evaluated (1), the centered correlation norm and (6) using FFTs and every common frequency subgroup, bounding the largest product of the two coset masses separately for each subgroup. It also checked 20 sampled set pairs per order. These diagnostics check the normalization of the inequalities.

The exclusions above cover one-sided coset concentration in (2)–(5) and common pair concentration in (6). The dual criterion still permits high energy with more dispersed mass and distinct supports. Its uniform \(o(T^{1/4})\) ratio bound and the first credited tail remain open.
