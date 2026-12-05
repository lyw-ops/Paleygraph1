# Twisted prime moments constrain the exterior pairing of fixed cold sites

Use the genuine prime \(p\equiv1\bmod4\), \(n=(p-1)/2\), and the actual cyclic Paley operator \(K\) with multiplier \(s(j)=\chi_p(1-g_*^{2j})\). Preserve the original R295 signed comparison and complete price, with qualifying primes taken at fixed sufficiently large \(M\). In the small-debit alternative, the positive cold occupation can lie on fixed sites of a few physical residue classes over each short block. The following estimate applies to arbitrary subsets of those classes. It measures the remaining spectral exception and the signed coupling to the actual exterior. [Fixed-site reduction](round-296-warm-bank-averaged-reciprocal-debit.md#the-small-debit-alternative-uses-spatially-fixed-sites-inside-each-block) · [Original full comparison](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Uniform moments for the twisted frequency packets

Let \(q\mid n\), \(k=n/q\), and \(H=\langle g_*^{2k}\rangle\subset\mathbb F_p^\times\) of order \(q\). For any multiplicative character \(\omega\) of \(H\), put
\[
 F_\omega(c)=\sum_{x\in H}\omega(x)\chi_p(1-cx).
\]
Its modulus is constant on multiplicative cosets \(cH\). For distinct \(x,y\in H\), the full sum over \(c\in\mathbb F_p\) of \(\chi_p((1-cx)(1-cy))\) is \(-1\), by the fractional-linear substitution and the fact that \(x/y\) is a square. For \(x=y\) it is \(p-1\). Hence the exact twisted second moment is
\[
 \sum_{cH\subset\mathbb F_p^\times}|F_\omega(c)|^2
 =p-\frac{2}{q}\left|\sum_{x\in H}\omega(x)\right|^2.                  \tag{1}
\]
One of the two subtractions removes the \(c=0\) term in the full sum before dividing by \(q\).

For any fixed integer \(r\ge1\), expansion of \(|F_\omega(c)|^{2r}\) and a complete character-sum bound give
\[
 \sum_{cH\subset\mathbb F_p^\times}|F_\omega(c)|^{2r}
 \ \le\ (2r-1)!!\,p q^{r-1}+4r\sqrt p\,q^{2r-1}.                     \tag{2}
\]
Indeed a tuple in which each root \(x^{-1}\) has even multiplicity is covered by one of the \((2r-1)!!\) pairings of its positions, with \(q^r\) choices per pairing. Its complete sum is at most \(p\) in absolute value. In any other tuple, retain the distinct roots of odd multiplicity. The polynomial from these roots is squarefree and has degree at most \(2r\). The complete quadratic-character sum is bounded by the Weil estimate, with at most \(2r\) additional terms for zeros at the discarded even roots. This gives the conservative \(4r\sqrt p\) bound per tuple. All twist coefficients have modulus one. Dropping the nonnegative contribution of \(c=0\) and dividing by \(q\) proves (2). [Weil's original character-sum bound](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/?page=0)

## Only a small fraction of packets can contribute a large compression

Let \(V\subset\mathbb Z_n\) be a union of \(m_0\) distinct residues modulo \(q\), with \(m_0\) fixed. Fourier transform separately in each residue's \(k\) points. The compression \(K_{VV}\) is block diagonal, with a block for each \(\nu\bmod k\). Its matrix entries are, up to unit phases,
\[
 \frac1q\sum_{t=0}^{q-1}s(\nu+tk)\exp\!\big(2\pi\mathrm i t(u-v)/q\big)
       =\frac1q F_{\omega_{u-v}}(g_*^{2\nu}),
\]
where \(u,v\) are two of the \(m_0\) residues and \(\omega_{u-v}(g_*^{2k})=\exp(2\pi\mathrm i(u-v)/q)\). This follows from the Fourier transform of a coset character, whose full Fourier support lies at \(\nu+tk\) with constant coefficient modulus \(q^{-1/2}\). The phase depending on \(\nu\) just changes the basis within that block. Changing the orientation of the Fourier transform conjugates the twist and has no effect on the bound.

For \(0<\epsilon<1\), let \(E(V,\epsilon)\) consist of the blocks for which some entry has modulus above \(\epsilon/m_0\). On the other blocks the operator norm of \(K_{VV}\) is at most \(\epsilon\) by the row sum bound. The values \(g_*^{2\nu}\) run through distinct cosets \(cH\) inside the squares. Applying (2) to each twist at that threshold gives
\[
 \frac{|E(V,\epsilon)|}{k}\ \le\
 C_{r,m_0,\epsilon}\bigl(q^{-r}+p^{-1/2}\bigr).                       \tag{3}
\]
This holds uniformly in the residue offsets. There is no need for differences of those offsets to have large additive order. In particular \(r=3\) suffices when \(q\asymp\sqrt T\asymp p^{1/6}\).

For a vector \(u\) supported anywhere in \(V\), write \(u_E\) for its projection onto those exceptional blocks in the restricted Fourier transform. By unitarity and \(\|K\|\le1\),
\[
 \langle u,K u\rangle\le \epsilon\|u\|^2+(1-\epsilon)\|u_E\|^2,\qquad
 \|u_E\|^2\le\frac{|E(V,\epsilon)|}{k}\sum_{v\bmod q}\|u|_v\|_1^2.     \tag{4}
\]
The second bound uses the modulus \(k^{-1/2}\) of a unit Fourier character on one residue. In the first inequality \(u_E\) can be computed from the actual profile. A bound on the number of exceptional packets alone does not put every profile into the other blocks.

## Signed physical consequence on the actual short blocks

Let \(d\) be the block average of \(C_t^x=[x_t]_+\) off the mark, retaining the true marked factor at zero. For the same block let \(v\) be the actual displacement divided by the block length, \(\mu=\langle\mathbf1/\sqrt n,d\rangle\), and \(Q_-^0=(I-J-K)/2\) with \(J=\mathbf1\mathbf1^*/n\). The true cold equation gives \(Q_-^0 d=-Q_-^0 v\). For any selected fixed sites \(F\subset V\) let \(u=\mathbf1_F d\) and \(z=d-u\). Then
\[
 \langle u,Kz\rangle
 =\|u\|^2-\langle u,Ku\rangle
    -\frac{\mu}{\sqrt n}\|u\|_1+2\langle u,Q_-^0 v\rangle.
\]
Here disjoint support gives \(\langle u,d\rangle=\|u\|^2\). Using (4), the signed exterior term obeys
\[
 \boxed{\quad
 \langle u,Kz\rangle\ge
 (1-\epsilon)(\|u\|^2-\|u_E\|^2)
       -\frac{\mu}{\sqrt n}\|u\|_1-2\|u\|\|v\| .\quad}               \tag{5}
\]
The physical short blocks from the fixed-site reduction have \(\|v\|=O(N^{-1})\) on the genuine late interval. When the ordinary-packet term exceeds the two displayed losses, the rest of the actual cold positive occupation supplies a positive signed coupling. The bound also holds for the moving selection of fixed site sets from block to block, using each real \(u,z\). The exterior includes every site outside \(F\), including any unselected site of \(V\).

Keeping the exact signed velocity correction in (5) permits cancellation across blocks. The negative-sector equation also gives \(\|Q_-^0 z\|\ge \|Q_-^0 u\|-\|v\|\), with \(2\|Q_-^0 u\|^2\ge (1-\epsilon)(\|u\|^2-\|u_E\|^2)-\|u\|_1^2/n\). These inequalities specify how much negative-sector cancellation the exterior must supply.

On the negative-band neighborhoods used in the preceding occupation argument, there is a useful first-mass bound on this error. For the genuine nonnegative Fejér filter \(B\) on the order-\(q\) quotient, assume \(k_B(0)\gtrsim1\) for its spatial kernel \(k_B\), and that the sum of its positive-sector multiplier weights is bounded. On each true late clock the filtered negative part of the centered positive activation is \(-B Q_-^0(x_{t+1}-x_t)\) in the quotient. The constant part is \(\mu_t/\sqrt q\) in orthonormal class coordinates. The possible positive-sector part is bounded at each class by the sum of its filter weights times \(\mu_t/\sqrt q\), using the first mass and nonnegativity. The filtered negative term is \(O(N^{-1})\) by the actual speed and the bounded \(\ell^2\) norm of the filter. Since \(k_B(0)\mathcal A_q C_t^x(c)\le (B\mathcal A_q C_t^x)(c)\), the true block first mass on any fixed number of classes satisfies
\[
 \|u\|_1 \ll (1+\mu)\sqrt n/q.
\]
At \(q\asymp\sqrt T\), (3)–(4) then give \(\|u_E\|^2\ll (1+\mu)^2N^2\). The cold zero-start energy identity bounds \(\sum_\nu |J_\nu|\mu_\nu^2\le b\) by Jensen in each block followed by the full energy telescope. In particular, on blocks with bounded mean and \(\|u\|/N\) tending to infinity the signed exterior coupling must be of order \(\|u\|^2\). At the decision scale \(\|u\|=O(N)\), using the actual exceptional energy in (5) can give more than the count in (3). [Original filtered positive occupation](round-296-warm-bank-fejer-occupation-transfer.md#a-genuinely-negative-band-forces-nearby-positive-occupation-off-the-receiver)

The small-debit alternative can also have concentrated first mass with norm below \(N\). The arithmetic count does not exclude that possibility. To use (5) uniformly there, one needs a weighted estimate for the actual exceptional projection, or a comparison paying the signed exterior term with the original price. No change of the original probe, prices or qualifying prime family is required by (5).

## Finite replay

The 1024-bit Arb replay checks the untwisted and twisted second moments, the sixth-moment bound, and the packet thresholds at \(p=97,1249\). On the genuine \(p=97\) orbit it reconstructs the full quadratic form from the packets at the two physical windows \([3,9)\) and \([9,15)\), with an auxiliary residue \(2\bmod8\) and its original receiver sites removed. The exceptional energies are about \(0.03675436\) and \(0.03162471\), against full energies about \(0.20242280\) and \(0.22668518\). The corresponding physical exterior pairings are about \(0.11572586\) and \(0.13585912\). At \(p=1249\), residues \(0,1,3\bmod104\) give both ordinary and exceptional blocks for the tested threshold. The finite fixtures test the displayed identities. [Replay script](round-296-warm-bank-twisted-coset-packet-bound-check.py)
