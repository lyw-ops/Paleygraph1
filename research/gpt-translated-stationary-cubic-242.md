# R242 Translations of the genuine mixed cubic

At an actual R241 stationary width with a fixed energetic top share, the translated mixed cubic has normalized root mean square \(O(E^2p^{-3/4})\). Its untranslated value is positive of order \(E^2/\sqrt n\), and only \(O(\sqrt p)\) translations can have comparable magnitude. The pointwise complementary factor identity pairs that value with a physical centered product and a same-sector correction. The correction is negligible on \(E=o(T)\). On \(E\asymp T\), it can be restricted to relatively large actual amplitudes and to the translations with appreciable cubic values. [R242 mission](../coordination/missions/round-242/translated-stationary-cubic.md)

## Actual rows and unitary Fourier coefficients

Take the actual positive-floor family of R240–R241 through eligible primes \(p\equiv1\pmod4\), with \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_*=\frac12\log(4T+1)\) and \(t\in[t_*-1/8,t_*]\). Write \(w=\delta Ku\), \(\delta=\tanh t\), \(r=e^{-2t}\asymp T^{-1}\), \(u_h=(w_h^2+4\omega_h)^{1/2}\), \(\omega_0=1\), and \(\omega_h=\tau/n\) on the bulk, with \(0<\tau=o(T^{-1/2})\). Write \(E=\|w\|_2^2\) and use the energy range \(E\asymp E_*\gtrsim\sqrt T\), \(E=O(T)\). All unmarked \(\ell^2\) norms and pairings use counting measure.

Fix the R241 cutoffs \(0<\lambda<C_1\), \(c_0>0\), sufficiently small \(\epsilon>0\), and sufficiently large \(M_0>0\). At a sign \(s\) with the energetic top premise, take \(f=u\mathbf1_{\mathcal H_s}\), where \(\mathcal H_s\) is the same-sign bulk top between \(\lambda((1+E)/\sqrt p)^{1/4}\) and \(C_1((1+E)/\sqrt p)^{1/4}\), and assume \(\|f\|_2^2\ge c_0E\). Let \(z\) be the genuine same-sign bulk activation \(u\) clipped to \(\epsilon E/\sqrt n\le |w|\le M_0\sqrt{1+E}\,p^{-1/4}\). Put \(F=sKf\), \(M=sK(F^2)\), and \(q(h)=\sum_i M_i z_{i-h}\). The R240 fourth moment and the R241 positive cubic give

\[
 \|M\|_2\le \|F^2\|_2\lesssim E^{3/2}/\sqrt n,\qquad
 q(0)=\langle F^2,sKz\rangle\asymp E^2/\sqrt n,\quad q(0)>0 .
\tag{1}
\]

Also \(\|z\|_2\lesssim \sqrt E\), \(\|f\|_1^2\lesssim E\sqrt{1+E}\,p^{1/4}\), and \(\|q\|_\infty\lesssim E^2/\sqrt n\). Constants may depend on the fixed cutoffs and the constants in the stated energy range. [R240 inputs](gpt-bottom-scale-top-compensation-240.md) · [R241 clipped pairing](gpt-true-top-mixed-cubic-241.md#cutting-the-actual-complementary-input)

Let \(Q=(\mathbb F_p^\times)^2\) and write the coordinate group \(G=\widehat Q\) additively. Use \(\widehat v(\xi)=n^{-1/2}\sum_{i\in G}v_i i(\xi)\) and the Paley multiplier \(\kappa(a)=\chi(1-a)\), with \(\chi\) the quadratic character extended by zero. The product rule and \(a\in Q\) give

\[
 \begin{aligned}
 \widehat{F^2}(\xi)&=\frac1{\sqrt n}\sum_{a\in Q}
              \kappa(a)\kappa(\xi/a)\widehat f(a)\widehat f(\xi/a),\\
 \kappa(a)\kappa(\xi/a)&=\chi((a-1)(a-\xi)).
 \end{aligned}
\]

Expanding the two Fourier coefficients and indexing their coordinate pair by \((i+\ell,i)\) proves

\[
 \widehat{F^2}(\xi)=n^{-1/2}\sum_{\ell\in G}L_\ell(\xi)V_\ell(\xi),
 \qquad
 L_\ell(\xi)=n^{-1}\sum_{a\in Q}\ell(a)\chi((a-1)(a-\xi)),\qquad
 V_\ell(\xi)=\sum_i f_{i+\ell}f_i\,i(\xi).
\tag{2}
\]

In particular \(\sum_\ell |V_\ell(\xi)|\le\sum_{\ell,i}|f_{i+\ell}f_i|=\|f\|_1^2\). For \(\xi\ne1\), lift \(\ell\) to \(\mathbb F_p^\times\) and use \((1+\chi(a))/2\) on nonzero \(a\) to express \(n L_\ell\) as the average of the sums for its two lifts. Each lift is a power of a character of order \(p-1\). Its summand is that primitive character applied to \(a^k(a-1)^{(p-1)/2}(a-\xi)^{(p-1)/2}\), where \(0\le k<p-1\). This polynomial has at most three distinct roots, with the distinct roots \(1,\xi\) of multiplicity \((p-1)/2\); these multiplicities prevent it from being a constant times a \((p-1)\)-st power. The classical multiplicative Weil bound gives at most \(2\sqrt p\) in absolute value, plus at most \(1\) when deleting \(a=0\). Consequently \(|L_\ell(\xi)|\lesssim p^{-1/2}\) uniformly in \(\ell,\xi\ne1\). The argument uses the distinct roots at the nonidentity frequency. At \(\xi=1\), \(\widehat M(1)=0\) because \(\kappa(1)=0\). [Previous quadratic grouping](../coordination/roadmaps/delayed-window-negative-square-pairing.md#a-product-grouping-of-the-quadratic-term) · [Weil’s character-sum theorem](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

Since \(\widehat M=s\kappa\,\widehat{F^2}\) and \(n\asymp p\), (2) yields the unitarily normalized bound

\[
 \|\widehat M\|_\infty\lesssim \|f\|_1^2/n
              \lesssim E^{3/2}p^{-3/4}.
\tag{3}
\]

## Translation concentration

With \(\tau_h z(i)=z_{i-h}\), \(q=M*z^\vee\) in counting convolution on \(G\), where \(z^\vee(i)=z(-i)\). As \(z\) is real, \(\widehat q(\xi)=\sqrt n\,\widehat M(\xi)\overline{\widehat z(\xi)}\). Thus \(\sum_h q(h)=0\), and normalizing only the spatial counting norm gives

\[
 \|q\|_{2,n}:=n^{-1/2}\|q\|_2
  =\|\widehat M\,\overline{\widehat z}\|_2
  \le\|\widehat M\|_\infty\|z\|_2
  \lesssim E^2p^{-3/4}.
\tag{4}
\]

Set \(B(h)=q(h)/q(0)\). Then \(B(0)=1\), \(\|B\|_\infty=O(1)\) and \(\|B\|_2=O(p^{1/4})\) in counting units. For any \(\beta>0\),

\[
 \#\{h: |q(h)|\ge \beta q(0)\}\lesssim \beta^{-2}\sqrt p .
\tag{5}
\]

There is also a restriction on the actual translated source. By (1) and Cauchy–Schwarz, \(|q(h)-q(0)|\le \|M\|_2\|\tau_h z-z\|_2\). Therefore every translation within \(c\sqrt E\) of \(z\) in counting norm has \(q(h)\ge q(0)/2\) for a sufficiently small fixed \(c>0\), and there are only \(O(\sqrt p)\) such shifts. If \(z\) lies within \(c\sqrt E/2\) of a row invariant under a subgroup \(H\), then \(\|\tau_h z-z\|_2\le c\sqrt E\) for every \(h\in H\) and \(|H|=O(\sqrt p)\). The estimates concern the full translated cubic. The R241 deletions of balanced relations controlled the untranslated value.

## Complementary factors in physical coordinates

Let \(j=\mathbf1/\sqrt n\), \(g=\langle j,u\rangle/2=O(1)\), \(\mu=g/\sqrt n\), \(P_\sigma=(I-jj^{\mathsf T}+\sigma K)/2\), \(A_\sigma=(u+\sigma w)/2\), and \(x_\sigma=P_\sigma A_\sigma\) for \(\sigma=\pm1\). The relation \(w=\delta Ku\) gives \(A_\sigma=\mu+x_\sigma+r x_{-\sigma}\): \(P_\sigma A_\sigma=(1+\delta)P_\sigma u/2\) and \(P_\sigma A_{-\sigma}=(1-\delta)P_\sigma u/2\). The common constant is \(\mu\) since \(Kj=0\). In the formulas that follow, tests of \(x_\sigma\) are coordinatewise physical products.

The exact floor must be accounted for even though its effect on the normalization is small. From \(A_+A_-=\omega\) and mean zero of \(B\),

\[
 \begin{aligned}
 1-\tau/n=\sum_h B(h)A_+(h)A_-(h)
   &=\mu(1+r)\sum_h B(h)(x_+(h)+x_-(h))\\
   &\quad+(1+r^2)\sum_h B(h)x_+(h)x_-(h)
          +r\sum_h B(h)(x_+(h)^2+x_-(h)^2).
 \end{aligned}
\tag{6}
\]

Each linear term is \(O(p^{-1/4}\sqrt E)=O(p^{-1/12})\), since \(\|x_\sigma\|_2\lesssim\sqrt E\) and (4) gives the counting bound for \(B\). The same-sector term is \(O(rE)\), by \(\|B\|_\infty=O(1)\). Hence for \(E=o(T)\) the full centered product, after pairing with \(B\) and multiplying by \(1+r^2\), equals \(1+o(1)\).

The same-sector term can be replaced by a physical height test. In counting norm \(\|x_\sigma-A_\sigma\|_2\le |g|+r\|x_{-\sigma}\|_2=O(1)\), so the sum of the \(\ell^1\) errors for the two squares is \(O(\sqrt E)\). Also \(A_+^2+A_-^2=w^2+2\omega\) exactly, and \(2r\sum_h B(h)\omega_h=2r(1-\tau/n)\). With \(Y=r\sum_{h\ne0} B(h) w_h^2\), removal of the bounded physical root gives

\[
 r\sum_h B(h)(x_+(h)^2+x_-(h)^2)=Y+O(r\sqrt E).
\tag{7}
\]

The product itself has an exact physical formula. Invert \(A_\sigma-\mu=x_\sigma+r x_{-\sigma}\) and multiply the two results to obtain

\[
 x_+x_-=\frac{\omega-\mu u+\mu^2}{(1+r)^2}
             -\frac{r w^2}{(1-r^2)^2}.
\tag{8}
\]

At the root (8) gives \(x_+(0)x_-(0)=1+O(r+n^{-1/2})\). Away from the root, \(\sum_{h\ne0}B(h)=-1\) and \(|\mu\sum_{h\ne0} B(h)u_h|\lesssim\sqrt E\,p^{-1/4}\). Hence the bulk centered product paired with \(B\) equals \(-Y/(1-r^2)^2+o(1)\). This identifies the balance of the two bulk terms. The full centered product includes a leading root contribution, and the signed bulk value depends on \(Y\).

## Restriction to actual larger amplitudes

For \(a>0\), the row \(w^2\mathbf1_{\{|w|\le a\sqrt E\,p^{-1/4}\}}\) has counting norm at most \(a E p^{-1/4}\). By (4), the cost to \(Y\) of deleting such heights is \(O(a rE)\). The bound uses \(|w|\) directly, so it requires no comparison between the cutoff and the floor or centering level. Small correlation values \(|B(h)|<\beta\) cost at most \(\beta rE\). Finally, the R236 upper trim says that the bulk energy on \(|w|\ge\eta=C_1((1+E)/\sqrt p)^{1/4}\) is \(O(\sqrt{1+E})\), and thus its cost here is \(O(r\sqrt{1+E})\). In particular, with

\[
 \mathcal S(a,\beta)=\{h\ne0:
        a\sqrt E\,p^{-1/4}<|w_h|<\eta,\quad |B(h)|\ge\beta\},
\]

one has

\[
 Y=r\sum_{h\in\mathcal S(a,\beta)} B(h)w_h^2+
          O((a+\beta)rE+r\sqrt{1+E}),
 \qquad |\mathcal S(a,\beta)|\lesssim \beta^{-2}\sqrt p .
\tag{9}
\]

Taking \(a=\beta=1/\log p\) gives \(o(1)\) error even at \(E\asymp T\), on \(O(\sqrt p\log^2 p)\) actual bulk locations. If \(|Y|\) has a fixed positive lower bound along a subsequence with \(E\asymp T\), sufficiently small fixed \(a,\beta>0\) in (9) force \(\sum_{h\in\mathcal S(a,\beta)} w_h^2\gtrsim E\) along that subsequence. This uses \(r\asymp T^{-1}\) and \(\|B\|_\infty=O(1)\). The signed value of \(Y\) on those locations remains open. [R236 upper trim](gpt-smoothed-high-sign-drift-236.md#a-prime-specific-upper-trim)

The translation count alone allows the known positive cubic at \(h=0\). The first credited tail still requires a signed estimate for the actual weighted cubic or another argument that eliminates the energetic top case, and separate control of the lower-only case. The ordered nonzero-frequency Jacobi pairing remains pending. This report uses analytic estimates.
