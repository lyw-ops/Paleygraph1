# Parity convolution for the negative activation on the credited window

This draft uses the actual Paley sign to constrain the terminal negative activation and its late time means. The constraint concerns a parity difference of threefold convolutions on the frequency group. It applies directly to nonnegative rows and does not require clipping or bounding the support of an arbitrary compression. The deductions await independent review.

## The sign identity and the threefold convolution

Let \(Q\) be the nonzero squares of \(\mathbb F_p\), \(G=\widehat Q\), \(n=(p-1)/2\), and \(s(x)=\chi(1-x)\) on \(Q\). Use the unitary transform \(\widehat f(x)=n^{-1/2}\sum_{i\in G}f_i i(x)\), and let \(P_+\) select \(s(x)=+1\). Write \(H=\{i:i(-1)=1\}\) for the even subgroup of \(G\). For any nonnegative, nonzero counting row \(f\) define

\[
\mu=\frac{\sum_i f_i}{\sqrt n},\quad \epsilon=\|P_+f\|,\quad
\nu=\frac{f}{\sqrt n\mu},\quad \nu_e=\nu\mathbf1_H,\quad \nu_o=\nu\mathbf1_{G\setminus H}.
\]

Use counting convolution of measures, \(D_2\nu\) for the pushforward under \(i\mapsto2i\), and \(m_e=\nu(H)\), \(m_o=1-m_e\). The signed measure

\[
R=(\nu_e*\nu_e-\nu_o*\nu_o)*D_2\nu
\]

is supported on \(H\). If \(F(x)=\sum_i\nu_i i(x)=\widehat f(x)/\mu\), its nonunitary transform is \(F(x)F(-x)F(x^2)\). In fact \(F(x)F(-x)\) cancels the two cross-parity terms, and doubling supplies the third factor. Its values at \(x=\pm1\) both equal \(m_e-m_o\).

For \(x\in Q\setminus\{1,-1\}\), the identity

\[
s(x^2)=s(x)s(-x)
\tag{1}
\]

ensures at least one positive sign among \(x,-x,x^2\). Split the nonexceptional product sum into those with \(s(x)=+1\), those remaining with \(s(-x)=+1\), and the remaining pairs whose square has positive sign. On the first two sets use Cauchy–Schwarz, \(\|F\|_\infty\le1\), and \(\|F\mathbf1_{s=+1}\|=\epsilon/\mu\). On the third set the same bound costs an additional \(\sqrt2\), since squaring on \(Q\) has fibers of size two. Fourier inversion therefore gives

\[
\boxed{\qquad
\left\|R-\frac{m_e-m_o}{|H|}\mathbf1_H\right\|_\infty
\le \frac{2+\sqrt2}{n}\frac{\epsilon\|f\|}{\mu^2} .
\qquad}
\tag{2}
\]

This uses the exact sign (1) of the Paley multiplier. It also holds at square orders for the same sign convention.

## Two opposite-parity cosets

Let \(A\le G\) have index \(k\), and let \(u,v\in G\) have \(4(u-v)\notin A\). Set

\[
e=\nu_e(u+A),\qquad o=\nu_o(v+A),\qquad \delta=1-e-o .
\]

The three cosets \(4u+A,2u+2v+A,4v+A\) are distinct. In the even term of \(R\), three samples from \(\nu_e\) in \(u+A\) contribute at least \(e^3\) to \(4u+A\). The odd term can contribute there only if one of its first two samples is outside \(v+A\), or the doubled sample is outside \((u+A)\cup(v+A)\) before doubling. Its contribution is at most \(2m_o(m_o-o)+m_o^2\delta\). The reversed argument gives at least \(o^3\) in the odd term at \(4v+A\), and at most \(2m_e(m_e-e)+m_e^2\delta\) in the even term there. Subtract the two values of \(R\) on these cosets. The leading measure in (2) cancels because translation by \(4(v-u)\) preserves \(H\). As \(m_e+m_o=1\), the sum of the two contamination bounds is at most \(3\delta\). Hence

\[
\frac{(1-\delta)^3}{4}\le e^3+o^3
\le 3\delta+\frac{2(2+\sqrt2)}{k}\frac{\epsilon\|f\|}{\mu^2} .
\tag{3}
\]

In particular, whenever the last term tends to zero, at least \(1/16\) of the mass eventually lies outside the two designated parity pieces. No limit for the total parity imbalance is needed.

For the actual positive-floor or zero-bulk-floor terminal row \(f=A_{-,b}\), write \(M=1+\max_{t\le b}\|z_t\|^2\) on that trajectory. The projection formula gives \(\epsilon\le\|v_b\|=O(T^{-1/4})\), and \(\|f\|=O(\sqrt M)\). Also \(\mu\gg1\) uniformly for sufficiently large orders. Indeed both terminal activations have mass \(\sqrt n\mu\), their opposite projections have norm at most \(\|v_b\|\), and their root product is one. For either activation \(h\) of nominal sign \(\sigma\), the identity \(h=Jh+\sigma Kh+2P_{-\sigma}h\) and the entry bound give \(h(0)\le (n^{-1/2}+\sqrt{p/n})\mu+2\|v_b\|\). At least one root is at least one. Thus the last term in (3) is \(O(T^{-1/4}\sqrt M/k)\). In particular, (3) excludes this two-coset concentration for the actual terminal mass when \(k/T^{1/4}\to\infty\), using the unconditional \(M=O(T)\), or when \(k\to\infty\) at \(M=O(\sqrt T)\).

## Late averaging keeps the credited receiver

Keep the original positive-floor orbit with \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), \(\tau=1/T\), and \(C=\sum_{a<s<b}A_{+,s}\). Put \(q=d/\sqrt n\). For \(1\le L\le d\) set

\[
f_L=L^{-1}\sum_{t=b-L}^{b-1}A_{-,t},\qquad
\Delta_L=\max_{0\le h\le L}\|z_b-z_{b-h}\|.
\]

The identities for the actual update give \(\|P_+ f_L\|\le\Delta_L/L\) and \(\|f_L\|=O(\sqrt M)\). The [mass estimate for each block](delayed-window-block-contact.md#the-mixed-contact-identity) gives \(\mu_L=1+O(\tau+M/L)\). Thus when \(L/M\to\infty\), (2) with \(f_L\) gives \(o(1/n)\) uniform error, using \(\Delta_L\le2\sqrt M\).

The hinge using the late row and the **actual full credit** is \(B_{\eta,L}=(f_L-|z_a|-C-\eta q)_+\) off the root, with the root set to zero. The scalar activation \(z\mapsto A_-(z)\) is 1-Lipschitz, and off the root \(A_{-,b}-(-z_b)_+\le\sqrt{\tau/n}\). Therefore

\[
\|B_{\eta,L}-B_\eta\|\le\Delta_L+\sqrt\tau .
\tag{4}
\]

In the critical regime \(M=O(\sqrt T)\), suppose also \(E(a)=\max_{h\le a}\|z_h\|^2=o(\sqrt T)\). The [early velocity bound](delayed-window-zero-floor-curvature.md#the-early-energy-controls-the-whole-velocity-charge) and nonincreasing speed imply \(\sup_{t\ge2T}\|v_t\|=o(T^{-1/4})\). Indeed \((2T-a)\|v_{2T}\|^2\le\sum_{t=a}^{2T-1}\|v_t\|^2\ll E(a)\). Choose \(L/\sqrt T\to\infty\) sufficiently slowly with \(L=o(T)\) and \(L\sup_{t\ge2T}\|v_t\|=o(T^{1/4})\). For this choice \(L/M\to\infty\) and \(\Delta_L=o(T^{1/4})\). Consequently the parity comparison has \(o(1/n)\) error, and (4) transfers a critical squared hinge of order \(\sqrt T\) to \(B_{\eta,L}\) at the same threshold.

For primes \(p\equiv1\bmod8\), \(s(-1)=\chi(2)=+1\). It follows that \(|m_e-m_o|\le\epsilon/\mu\) for \(f_L\), so the entire signed measure in (2) is \(o(1/n)\). In particular, writing \(T_e=\nu_e*\nu_e*D_2\nu\) and \(T_o=\nu_o*\nu_o*D_2\nu\), any even subset \(I\) of the actual credited receiver satisfies

\[
T_o(I+I+2I)\ge \nu(I)^3-o\big(|I+I+2I|/n\big),
\tag{5}
\]

with the parity-reversed version for odd subsets. This is positivity of the three draws from \(I\) followed by (2). For example, if \(|I|\gtrsim\sqrt n\) and \(|I+I+2I|=O(\sqrt n)\), then the condition \(f_L(i)\ge c q\) on \(I\) implies that the opposite parity law contributes \(\gg n^{-1/2}\) there. This follows from \(\nu(I)\gtrsim T^{-1/2}\) and \(T^{3/2}\asymp\sqrt n\). Equation (5) is a constraint at the actual receiver scale. An upper bound on the opposite parity contributions on these sets, or a restriction on diffuse and unstructured mass, is still needed. Neither the early-energy premise nor the first tail is established here.

## Finite replay

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-negative-parity-check.py \
  --primes 5 13 53 997 12553 22769 100049 1000033 \
  --square-roots 31 151 313 --sign-through 25000
```

The integer sign test checked (1) at 8,083,338 positions across all 1,372 target primes through 25,000. The separate floating-point replay uses the actual terminal row and the late row of length \(\operatorname{round}(T^{3/4})\) at eight primes and three square orders. It checks the two representations of \(R\), the finite coset inequalities for every eligible pair with subgroup index at most 64, the projection residuals, and the hinge comparison (4) at \(\eta=0.005\). The largest absolute discrepancy of the two convolution representations was below \(4.2\cdot10^{-17}\). It also forms the sumsets in (5) using integer residues for the two parity subsets of each actual receiver. At \(p=1000033\), the 64 even and 76 odd receiver sites give sumsets of sizes 99,192 and 143,939, respectively, within the even subgroup of size 250,008. These sets are much larger than the number of receiver sites, so the small-sumset implication in (5) is an additional structural condition. [Replay](../../research/paley-delayed-negative-parity-check.py)
