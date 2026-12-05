# Independent audit of the R305 genuine-prime diagnostic

## Blind comparison of the mission briefs

Recorded before opening either R303 or the submitted prime report. I find no shared unpaid estimate. The square brief asks for lower control of a prefix maximum through a finite dual witness and square Gauss-ratio moments, with a transfer to a logarithmic width. The prime brief asks for upper control of the marked source projected onto left singular subspaces of the actual VI-selected compression at the exact R303 logarithmic horizon. The Abel construction and the appearance of a logarithm are common context. Neither brief makes its missing estimate an input to the other. I treat the square argument as a separate mission.

## Genuine Abel masks and the selected face

I read the R303 cone review and record, then checked the prime report against the definitions and both checker implementations. Work on the ordinary side with counting norm. For a prime \(p\equiv1\pmod4\), put \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(L=\tfrac12\log(2+T)\), \(h=\lceil T^{3/4}L\rceil\), \(\rho=1-1/h\), and \(\kappa=(h+1)/(h-1)\). The real symmetric multiplier \(K\) has symbol \(\chi_p(1-g^{2j})\) for a primitive root \(g\), kills constants, and squares to the centering projection.

The mask uses \(X=(1-\rho)\sum_{t\ge0}\rho^t x_t\) with \(x_0=0\) and update \(x_{t+1}=(x_t+K\Phi(x_t))/2\). The marked activation is \(\sqrt{4+x_t(0)^2}\), and every bulk activation is absolute value. Take \(D_i=\operatorname{sgn}X_i\) off the mark with either choice at a tie, and \(D_0=s=\pm1\). Both computations exclude all bulk ties in this sample. R303 selects \(v\) by the affine cone fixed point, with a free marked coordinate and global zero sum. Set \(I=\{0\}\cup\operatorname{supp}v\) and \(H_I=\{z:z_{I^c}=0,\ \sum_{i\in I}z_i=0\}\). The projector is
\[
 (Q_I y)_i=\mathbf1_I(i)\left(y_i-|I|^{-1}\sum_{j\in I}y_j\right).
\]
On \(H_I\) write \(A=\kappa\mathrm{Id}-Q_I KD\), \(f=Q_IKe_0\). The equation \(Av=f\) makes the gradient \(g=(\kappa\mathrm{Id}-KD)v-Ke_0\) constant on \(I\). Selection further requires \(D_i v_i>0\) on the active bulk and \(D_i(g_i-g_0)\ge0\) at every excluded site. These conditions suffice by testing the VI against an arbitrary feasible displacement. They retain the mean constraint even on a proper face.

## Two finite certificates

I ran the submitted checker unmodified and a separate audit checker from the isolate. Both exited 0 using Python 3.12.11, python-flint 0.9.0, NumPy 2.3.5 and SciPy 1.16.3.

```sh
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-305-prime-selected-source-diagnostic-check.py
/Users/lyuyuwei/Paley/.venv/bin/python -B research/paley-305-prime-selected-source-audit-check.py
```

The submitted prime report has SHA-256 `585194b8db5a70d2984bba252df26839e3363e347a9d3e27bb76863aad556315` and its submitted checker has SHA-256 `dc10b85d6a90e47d1a9dbe9e1c9fed3fe444c260fffc7e6d5287a0f13ed92ae5`. The R303 helper digest matches its frozen record, and the R303 and R304 records match the digests in the prime brief.

The submission propagates 160-bit Acb enclosures of the midpoint updates over \(N=40h\) steps. Nonexpansiveness bounds the accumulated counting-norm error, and the weighted partial mean includes the errors at the times being averaged. From \(\|x_t\|^2\le2t\), the omitted Abel mass contributes at most \(\rho^N\sqrt{2(N+h-1)}\) by the conditional geometric mean time and Jensen's inequality. The reported margins include the tail and summation rounding. Its dyadic trial is exactly centered. It checks every clipping inequality at the trial, bounds its distance to the fixed point by the projection residual divided by \(1-1/\kappa\), and debits twice that distance divided by \(\kappa\) from the clipping gaps. This debit covers movement of both the input and the centering threshold, which is monotone and translation equivariant.

My checker constructs the prime symbol by Euler's criterion. It tests a binary64 cold orbit as a sequence of dyadic trial points, bounding each one-step defect with a separate 192-bit Acb calculation. It uses \(42h\) steps and the infinite-tail estimate above. For face selection, it reuses only R303's floating-point face proposal. For an exactly centered trial \(x\) supported on the proposal, it bounds \(r=\|Q_I[(\kappa\mathrm{Id}-KD)x-Ke_0]\|\). The exact solution on that face is within \(d=r/(\kappa-1)\) since \(\|Q_I KD\|\le1\). Each active coordinate can change by at most \(d\), each gradient difference \(g_i-g_0\) by at most \(2(\kappa+1)d\). Strict signs after these debits establish that this face solve is the unique VI solution. This also bounds its norm directly, without spectral decomposition.

| Prime | \(n,T,h\) | Positive bulk | Certified \(\min_{i\ne0}\lvert X_i\rvert\) exceeds | Selected / inactive sites, both marks | Submitted Abel error below | Audit Abel error below |
|---:|:---|---:|---:|:---|---:|---:|
| 149 | 74, 5, 4 | 36 | .0360268 | 74 / 0 | 1.85e−19 | 2.22e−15 |
| 1009 | 504, 8, 6 | 269 | .00117144 | 494 / 10 | 2.20e−18 | 5.11e−15 |
| 10193 | 5096, 18, 14 | 2544 | .0000569610 | 5028 / 68 | 3.21e−17 | 2.00e−14 |

Both signs select the same set site by site at each prime. In the next table the first two columns of bounds after the sign come from the submitted replay. The independent certificate reproduced both strict margin columns. The inactive margin is in projection units, \(D_i(g_i-g_0)/\kappa\). Energies are rounded from the enclosures.

| Prime | \(s\) | VI residual below | Distance below | Active margin above | Inactive margin above | \(\|v\|^2\) |
|---:|:---:|---:|---:|---:|---:|---:|
| 149 | + | 4.06e−19 | 1.02e−18 | .0177372 | empty | .328480519 |
| 149 | − | 4.78e−19 | 1.20e−18 | .0181733 | empty | .344830487 |
| 1009 | + | 5.06e−18 | 1.77e−17 | .00047544 | .00033904 | .534310621 |
| 1009 | − | 7.65e−18 | 2.68e−17 | .00048397 | .00034512 | .553647080 |
| 10193 | + | 1.97e−16 | 1.48e−15 | .000016802 | .000006814 | .933604710 |
| 10193 | − | 1.88e−16 | 1.41e−15 | .000016690 | .000006769 | .921178563 |

The largest submitted energy enclosure was \([0.93360470952985\mathbin{\pm}5.43\cdot10^{-15}]\) at \(10193,+\). The independent checker compared the unrounded Arb balls directly and proved \(.934-\|v\|^2>.00039529\) on every row. At 10193 the submitted replay also recovered R303's 68 inactive sites and its normalized \(4\|v\|^2/[(1+2s v_0)\sqrt T]\) within \(10^{-8}\) of .87433360 for either sign. Physical reflection sends \((K,D,f,v)\) to \((-K,-D,-f,-v)\) with the same face and matrix \(A\).

## Source orientation, endpoints and logarithmic cost

Put \(a=\kappa-1=2/(h-1)\) and \(b=\kappa+1=ha\). Contraction puts the singular values in \([a,b]\). On \(H_I\), \(A^*=\kappa\mathrm{Id}-Q_I DK\). If \(A=U\Sigma V^*\), then \(A^{-1}f=V\Sigma^{-1}U^*f\). Thus the masses are \(w_j=|(U^*f)_j|^2\), aggregated over any repeated value, and \(W(u)=\sum_{\sigma_j\le u}w_j\) uses the spectral projector of \(AA^*\) at \(u^2\). Using \(V^*f\) would measure \(\|(A^*)^{-1}f\|^2\).

Summing \(\sigma^{-2}=b^{-2}+2\int_\sigma^b u^{-3}\,du\) over the atoms gives
\[
 \|v\|^2=\int_{[a,b]}u^{-2}\,dW(u)
 =b^{-2}W(b)+2\int_a^b W(u)u^{-3}\,du .
\]
This pays an atom at \(a\) in full and includes the atom at \(b\) in the boundary term. With a strict cumulative convention the ordinary integral is identical and the boundary term uses \(W_{<}(b)+\sum_{\sigma_j=b}w_j\). Consequently \(W(u)\le C_pu^2\) gives \(\|v\|^2\le C_p(1+2\log h)\). Each dyadic band of lower edge \(d\) costs at most \(W(\min(2d,b))/d^2\le4C_p\). Count shared endpoints once and close the last band at \(b\). As \(\log h\sim(3/2)L\), even \(C_p=o(L)\) suffices for \(\|v\|^2=o(L^2)\). R303's uniform marked normalization and comparison to the inclusive \(M_h\) transfer this conditional conclusion.

In the other direction positivity gives, for every threshold, \(W(u)/u^2\le\sum_{\sigma_j\le u}w_j/\sigma_j^2\le\|v\|^2\). This proves the **common finite envelope .934** on all six rows with the Arb margin above. It uses no numerical singular values.

The first shrinking band is exactly \(B_0=[2/(h-1),4/(h-1))\) for \(h>2\) (include the right endpoint when \(h=2\)). If its total mass is \(m_0\), its payment lies between \(m_0/(4a^2)\) and \(m_0/a^2\). An absolute payment there is equivalent to \(m_0=O(h^{-2})\), including the endpoint atom and every near-endpoint mode in the band.

The exact endpoint can be characterized without an SVD. For \(z\in H_I\), equality in \(\|A^*z\|\ge\kappa\|z\|-\|Q_I DKz\|\ge a\|z\|\) forces \(Q_I DKz=z\). Since \(DK\) is isometric on centered inputs, the discarded component vanishes. Conversely \(DKz=z\) attains equality. Hence \(Kz=Dz\) and \(KDz=z\). Splitting into \((z\pm Dz)/2\) gives the orthogonal sum of the \(K\)-eigenspaces of sign \(t\) supported on \(I\cap\{D=t\}\), for \(t=\pm1\). Each is centered. For its total projection \(P_a\), \(\langle f,z\rangle=(Kz)_0=s z_0\) on the endpoint space, so \(W(a)=\|P_a e_0\|^2\). This is the root diagonal of the nullspace projector obtained by restricting the marked-sign sites to Fourier frequencies with symbol different from \(s\), including frequency zero. Opposite-sign endpoint vectors vanish at the mark. At a general cutoff the needed quantity is the squared norm of \(z\mapsto(Kz)_0\) on the entire selected left spectral subspace below that cutoff. The endpoint diagonal alone cannot bound the rest of the first band.

## Numerical spectral check

Inversion preserves the tie-free masks, the selected support and the source. Both \(A\) and \(A^*\) preserve parity, so every odd-space source weight vanishes exactly. The submitted code normalizes each even orbit indicator by the square root of its multiplicity, rotates the within-face constant to the first axis, and drops that axis on both sides. Its even dimensions are 37, 247 and 2514. As a separate binary64 cross-check at 149 and 1009, I used all 73 and 493 centered physical coordinates, a Helmert basis, and diagonalization of \(AA^*\). Both signs reproduced the displayed peak ratios, bottom masses and bottom payments.

| Prime | \(s\) | Bottom-band mass | Bottom-band payment | Peak \(W(u)/u^2\) | \(u\) at peak | Right-source energy |
|---:|:---:|---:|---:|---:|---:|---:|
| 149 | + | .035136 | .039321 | .167341 | 1.434746 | .406815 |
| 149 | − | .267916 | .187559 | .175787 | 1.234542 | .428297 |
| 1009 | + | .027824 | .069602 | .264767 | 1.056310 | .731379 |
| 1009 | − | .029772 | .073248 | .278661 | 1.053728 | .755352 |
| 10193 | + | .002416 | .047001 | .383131 | .735980 | 1.441793 |
| 10193 | − | .002743 | .053596 | .367684 | .785078 | 1.413348 |

The replayed left inverse-weighted sums match the six direct energies to the precision displayed in the energy table. At 10193 the lowest band \([2/13,4/13)\) had 208 even modes for each sign. The largest payments, .448765 and .442096, occurred in \([8/13,16/13)\), with 501 even modes and masses .246377 and .253148. From 1009 to 10193 the cumulative mass at the peak fell for both signs while the maximizing threshold fell enough to increase the ratio. At 1009 the reported bottom clusters of sizes 4 and 3 had computed masses .00123160 and about \(2.5\times10^{-30}\). The checker clips singular values to the theoretical interval and groups that cluster within \(10^{-10}\) of the computed minimum. Cluster membership, exact endpoint multiplicity, near-zero weights, band counts and the sharper extrema receive no interval certificate from this procedure.

## Remaining prime estimate

The frozen R302 calculation tests the occupation row \(E^*F\) on a bulk sign block with \(B=2E^*P_{-t}E\). Its rectangular 149 witness has kernel overlap exceeding .0209988 in absolute value while its marked column is orthogonal to that kernel. The Abel variant uses a shifted positive compression and includes switching and constant terms. R267 uses a delayed terminal mask, a Schur pivot and the weight \(\lambda/(\lambda^2+t^2)\), which vanishes at zero. Neither calculation supplies the marked left-source estimate on the selected R303 face.

**Audit judgment.** The finite diagnostic and conditional logarithmic implication hold. The first unpaid bound is on the total marked left-source mass in \([2/(h-1),4/(h-1))\) along genuine primes. The uniform criterion also needs cumulative control at the higher shrinking cutoffs. The six certified energies give no prime-uniform constant or growth rate. R287 (7) retains both directed crossings, its signed quotient, the full receiver price once, exceptional-prime corrections and the qualifying-prime limit first at fixed \(M\). The prime prefix estimate and the ordinary prime Lovász theta limit remain open.

## Verdict
