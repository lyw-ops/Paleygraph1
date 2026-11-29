# R241 Signed mixed cubic for the genuine energetic top

At a genuine R240 width with a fixed energetic top share of one physical sign, the transformed top squared has a positive pairing of order \(E^2/\sqrt n\) with the transformed complement of that sign factor. The same lower bound holds with the complement replaced by the actual same-sign activation on a band entirely below the top. The corresponding weighted column-moment sum has order \(E^2\) with positive sign after excluding repeated centers and all balanced relations of height at most \(E^{2/3}\). [R241 mission](../coordination/missions/round-241/true-top-mixed-cubic.md)

## Stationary setting and positive pairing

Use the R240 actual stationary family through primes \(p\equiv1\pmod4\), with \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_*=(\log(4T+1))/2\), and \(t\in[t_*-1/8,t_*]\). The transferable positive floor \(0<\tau=o(T^{-1/2})\) is fixed on each prime's interval. Put \(w=\delta Ku\), \(u_i=(w_i^2+4\omega_i)^{1/2}\), \(\omega_0=1\), \(\omega_i=\tau/n\) off the root \(0\), \(\delta=\tanh t\), \(r=e^{-2t}\), \(E=\|w\|_2^2\), \(j=\mathbf1/\sqrt n\), \(g=\langle j,u\rangle/2\), and \(A_s=(u+sw)/2\) for \(s=\pm1\). All vector norms are counting norms. The matrix \(K\) is real symmetric, \(K^2=I-jj^{\mathsf T}\), and \(\|K\|_{2\to2}\le1\). On the critical-or-larger branch, \(E\asymp E_*\gtrsim\sqrt T\) and \(E=O(T)\) uniformly in width. We use \(g,u_0=O(1)\), \(\|u\|_1=O(\sqrt n)\), and \(\|u\|_2^2=E+O(1)\). [R240 setting and cuts](gpt-bottom-scale-top-compensation-240.md#the-actual-cuts-and-their-operator-bounds)

Fix \(0<\lambda<C_1\) and \(c_0>0\), where \(C_1\) is the upper-trim coefficient. Set \(a=\lambda((1+E)/\sqrt p)^{1/4}\), \(\eta=C_1((1+E)/\sqrt p)^{1/4}\), and \(\mathcal H_s=\{i\ne0:a\le |w_i|<\eta,\ sw_i>0\}\). At any width and sign under consideration, suppose \(f=u\mathbf1_{\mathcal H_s}\) has \(A=\|f\|_2^2\ge c_0E\). Define \(h=\mathbf1_{\mathcal H_s}A_s\), \(v=A_s-h\), \(F=sKf\), and \(V=sKv\). By R240 there is an actual donor \(d=u\mathbf1_{\{i\ne0,\,sw_i>0,\,\epsilon_0 E/\sqrt n\le |w_i|<L E/\sqrt n\}}\), with fixed \(L\) large and \(\epsilon_0\) small in terms of \(\lambda,c_0\), such that \(\langle F,d\rangle\ge A/2\). The same result gives \(\|F^2\|_2=O_\lambda(E^{3/2}/\sqrt n)\), where \(F^2\) is the coordinatewise square. Since \(A_s\ge d/2\) pointwise and \(\|d\|_1\lesssim\sqrt n\), weighted Cauchy–Schwarz gives

\[
 \langle F^2,A_s\rangle\ge\tfrac12\sum_i d_i F_i^2
 \ge \frac{\langle F,d\rangle^2}{2\|d\|_1}
 \gtrsim_{c_0}\frac{E^2}{\sqrt n} .                                      \tag{1}
\]

Let \(P_{-s}=(I-jj^{\mathsf T}-sK)/2\). The exact stationary identity is

\[
 V=A_s-F-gj-2P_{-s}A_s+sK(f-h),\qquad
 \|P_{-s}A_s\|_2=O(r\sqrt E),\qquad \|f-h\|_2\le\sqrt\tau .              \tag{2}
\]

For the self term, write \(Y=\sqrt n F/\sqrt A\) and \(R_f=\|f\|_1^2/A\). The R239 odd comparison gives \(|\mathbb E Y^3|\lesssim p^{-1/2}R_f^{3/2}\) for the normalized counting average. Here \(R_f\le |\mathcal H_s|\lesssim_\lambda \sqrt{1+E}\,p^{1/4}\), so \(|\mathbb E Y^3|=O_\lambda((1+E)^{3/4}p^{-1/8})=o(\sqrt E)\). Hence \(\sum_i F_i^3=A^{3/2}\mathbb E Y^3/\sqrt n=o(E^2/\sqrt n)\). In (2), the constant term paired with \(F^2\) is \(g\|F\|_2^2/\sqrt n=O(E/\sqrt n)\). The two remaining errors in the pairing total \(O_\lambda((r+\sqrt{\tau/E})E^2/\sqrt n)\). Thus (1) gives

\[
 \langle F^2,V\rangle\gtrsim_{\lambda,c_0}\frac{E^2}{\sqrt n}           \tag{3}
\]

for all sufficiently large primes, uniformly on the stated widths with the energetic top premise. The upper bound of the same order follows from \(\|F^2\|_2\) and \(\|V\|_2\le\|v\|_2=O(\sqrt E)\). [R239 odd moment](gpt-signed-odd-donor-surplus-239.md#opposite-sign-energy-and-its-amplitude-band) · [R240 donor and exact compensation](gpt-bottom-scale-top-compensation-240.md#negative-response-and-exact-compensation)

## Cutting the actual complementary input

Fix \(\epsilon>0\) small and \(M>0\) large. Write \(\ell=\epsilon E/\sqrt n\), \(U=M\sqrt{1+E}\,p^{-1/4}\), and

\[
 z=u\mathbf1_{\{i\ne0,\,sw_i>0,\,\ell\le |w_i|\le U\}} .              \tag{4}
\]

The thresholds satisfy \(\ell/U=O_{\epsilon,M}(p^{-1/12})\) and \(U/a=O_{\lambda,M}(p^{-1/24})\), uniformly since \(E=O(T)\). In particular the supports of \(f\) and \(z\) are disjoint. We can take \(\epsilon\le\epsilon_0\), so the fixed-factor donor \(d\) lies in the band (4) for all sufficiently large primes. On the bulk, \(A_+ A_-=\tau/n\), so replacing \(v\) there by \(u\mathbf1_{\{sw>0\}\setminus\mathcal H_s}\) costs at most \(\sqrt\tau\) in counting norm, including at \(w_i=0\). The root costs \(O(1)\). The omitted actual same-sign bulk below \(\ell\) has squared norm \(O(\epsilon E+\tau)\), because \(\sum_{|w_i|<\ell}w_i^2\le \ell\|u\|_1\) and the bulk floor adds at most \(4\tau\). Paired with \(F^2\) after applying \(sK\), these errors total \(O_\lambda((\sqrt\epsilon+E^{-1/2}+\sqrt{\tau/E})E^2/\sqrt n)\).

For the omitted actual high input \(z_{>U}=u\mathbf1_{\{i\ne0,\,sw_i>0,\,|w_i|>U\}\setminus\mathcal H_s}\), one has \(u_i\le 2|w_i|\) there for sufficiently large primes, and

\[
 \|z_{>U}\|_1\le 2E/U\lesssim \sqrt E\,p^{1/4}/M .
\]

The cubic pairing prices this omission by mass. Set \(\phi_i(x)=nK_{xi}/\sqrt p\) and \(C(i,j,k)=n^{-1}\sum_x\phi_i(x)\phi_j(x)\phi_k(x)\). Every independent-cosine moment of total degree three vanishes, so R226 gives \(|C(i,j,k)|\lesssim p^{-1/2}\) for every ordered triple, including repetitions. In counting units, for any real row \(q\) one has

\[
 \langle F^2,sKq\rangle
   = \frac{s p^{3/2}}{n^2}\sum_{i,j,k} f_i f_j q_k C(i,j,k),\qquad
 |\langle F^2,sKq\rangle|\lesssim\frac{\|f\|_1^2\|q\|_1}{p}.         \tag{5}
\]

The bound \(\|f\|_1^2\le A|\mathcal H_s|\lesssim_\lambda E\sqrt{1+E}\,p^{1/4}\) makes the high-input error \(O_\lambda(E^2/(M\sqrt n))\). Taking \(\epsilon\) small and \(M\) large in terms of \(\lambda,c_0\) then gives

\[
 \boxed{\displaystyle \langle F^2,sKz\rangle\asymp_{\lambda,c_0} E^2/\sqrt n,\quad
 \langle F^2,sKz\rangle>0.}                                             \tag{6}
\]

The upper bound uses \(\|z\|_2\le\|u\|_2\) and the same fourth moment as (3). Formula (5) bounds the deleted pieces in absolute value and retains the signed sum on (4). [R226 cubic column comparison](gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns)

## Omitting repeated centers and short balanced relations

The center group is cyclic of order \(n\), written additively. As \(f\) and \(z\) have disjoint support, the only repeated centers in (5) have \(i=j\). Their counting contribution is \(O(p^{-1}A\|z\|_1)=O(E/\sqrt n)\). A balanced relation of height at most \(D\), for an integer \(D\ge1\), means \(a_1i+a_2j+a_3k=0\) in this group for some nonzero integer triple with \(a_1+a_2+a_3=0\) and \(\max_j|a_j|\le D\).

For any integer \(a\ne0\), let \(g_a=\gcd(|a|,n)\). The pushforward of a row \(q\) under multiplication by \(a\) is \((a_*q)(y)=\sum_{ax=y}q_x\), of norm at most \(\sqrt{g_a}\|q\|_2\) by Cauchy–Schwarz in fibers. Fix the center in one slot of a relation, and push forward the two other rows by their coefficients \(a,b\), both nonzero. Their weighted mass on this relation is at most \(\sqrt{g_a g_b}\) times the product of their counting norms, by pairing the two pushforwards across the prescribed sum. Summing the fixed slot with its row weight gives the additional factor of its \(\ell^1\) norm. Since \(g_a,g_b\le D\), each relation has weight \(O(DE\sqrt n)\). There are \(O(D^2)\) coefficient triples. With the uniform moment bound in (5), the contribution in counting units is \(O(D^3 E/\sqrt n)\), which is negligible for \(D=o(E^{1/3})\).

A stronger bound uses the distinction between relations with \(a_3=0\) and those with \(a_3\ne0\). Let \(\nu(n)\) be the number of positive divisors of \(n\) and \(S(n)=\sum_{d\mid n}d^{-1/2}\). Directly by counting multiples of divisors,

\[
 \sum_{1\le |a|\le D}g_a\le 2D\nu(n),\qquad
 \sum_{1\le |a|\le D}\sqrt{g_a}\le 2D S(n).                            \tag{7}
\]

For \(a_3=0\) one has \(a_2=-a_1\ne0\). Pairing the top slots gives total omitted weight \(O(D\nu(n) E\|z\|_1)\) by (7). For \(a_3\ne0\), pair the complementary slot with a top slot whose coefficient is nonzero, and hold the other top slot fixed. The two nonzero coefficients determine the third, and the two choices of top slot cover all such relations. Summing with (7) gives omitted weight \(O(D^2 S(n)^2 E\|f\|_1)\), with \(\|f\|_1\lesssim_\lambda E^{3/4}p^{1/8}\). These weighted bounds also upper-bound a union of relations because all row weights are nonnegative. Dividing their counting contributions in (5) by \(E^2/\sqrt n\) yields together

\[
 O_\lambda\left(\frac{D\nu(n)}{E}
             +\frac{D^2 S(n)^2}{E^{1/4}p^{3/8}}\right).                \tag{8}
\]

Both \(\nu(n)\) and \(S(n)\) are \(O_\gamma(n^\gamma)\) for every fixed \(\gamma>0\) by the elementary divisor bound. Thus (8) is \(o(1)\) for \(D\le E^{11/16-\rho}\) for every fixed \(0<\rho<11/16\), since \(E\gtrsim p^{1/6}\) and \(E=O(p^{1/3})\). In particular \(D=\lfloor E^{2/3}\rfloor\) works uniformly.

Let \(\mathcal G_D\) denote the ordered triples with distinct centers and no balanced relation of height at most \(D\). In the range just proved, (5), (6) and (8) give the signed weighted prime average

\[
 \boxed{\displaystyle
    s\sum_{(i,j,k)\in\mathcal G_D} f_i f_j z_k C(i,j,k)
       \asymp_{\lambda,c_0} E^2,\quad
    s\sum_{(i,j,k)\in\mathcal G_D} f_i f_j z_k C(i,j,k)>0.}            \tag{9}
\]

Here \(C(i,j,k)\) is already a normalized average over the \(n\) indices at the given prime. The factor from (5) is of order \(n^{-1/2}\), accounting for the change between (6) and (9).

## Remaining estimates

Equation (9) is necessary at every actual width and sign that has the fixed energetic top share. A uniform \(o(E^2)\) signed estimate on this same clipped, actual-weight sum would therefore exclude that case. The uniform pointwise cubic comparison supplies the deletion costs and leaves this signed estimate open. The lower-only branch still requires control of the signed width drift with the genuine lower amplitudes. The full ridge residual and the first credited tail remain unresolved. The subsequent ordered nonzero-frequency Jacobi pairing remains pending. This report uses analytic estimates and no numerical evidence.
