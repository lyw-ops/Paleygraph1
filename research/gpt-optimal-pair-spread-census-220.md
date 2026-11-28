# Round 220 · optimal-pair spread census

This research-worker report studies `cand:optimal-pair-spread` (S). The quantity is the least squared norm \(D_p^2=\min\sum_{a\ne1}(F_+(a)^2+F_-(a)^2)\) over even theta-optimal pairs at prime orders \(p\equiv1\pmod4\). The proposed estimate is \(D_p^2=o(n^{1/6})\) for \(n=(p-1)/2\). Round 219 gives its implication for the delayed negative tail, and a necessary root-product test for the zero-floor hinge. The ordinary target is \(\vartheta(\bar H)/\sqrt n\to1\). All optimizer values, gaps, orbit statistics and maxima here use floating point. Coverage of every eligible prime in a finite interval establishes no maximum beyond the interval.

## Complete census through 25,000

All **1,372 eligible primes** were solved on both sides, ending at 24,989. Of these, 675 are 1 mod 8 and 697 are 5 mod 8. The minimum came from a numerically unique face at 1,370 primes and from the general face minimization at 29 and 97. The [per-prime table](paley-220-pair-spread-census-rows.csv) gives both theta values, gaps, minima, both convolution deficits, root means and hinges. The [rankings and bins](paley-220-pair-spread-census-summary.txt) retain additional digits and the lower outliers.

| Quantity | Maximum through 25,000, with prime | Next four highest, value (prime) | Minimum, with prime |
|---|---:|---|---:|
| \(D_p^2\) | **6.02841823 (1,213)** | 5.78161721 (97), 5.76477520 (2,081), 5.75302141 (13,649), 5.75099964 (2,293) | 1.00000000 (5) |
| \(\kappa_p\) | **1.41421356 (5)** | 1.22474487 (13), 1.20710678 (17), 1.12839631 (37), 1.12779768 (29) | 0.97734320 (317) |
| \(\rho_b\) | **1.02018351 (317)** | 1.01934816 (457), 1.01815861 (4,493), 1.01753246 (733), 1.01742860 (353) | 0.75714095 (5) |
| \(\kappa_p\rho_b\) | **1.11136891 (13)** | 1.07870514 (53), 1.07075900 (5), 1.06698685 (29), 1.05218239 (17) | 0.98869842 (613) |

The largest minus deficit is **4.72712853 at 97** and the largest plus deficit **4.16573147 at 1,213**. The largest \(4T\) energy is **5.77147841 at 5,237**. The normalized hinges attain their maxima **1.73288356 at 137** for \(\eta=.005\) and **0.78898447 at 53** for \(\eta=.1\). In particular the prime maximizing energy at the finite window differs from the one maximizing the optimal-pair norm.

| Prime interval | Count | Largest \(D_p^2\) (prime) | Largest \(\kappa\) (prime) | Largest \(\rho_b\) (prime) | Observed product interval | Prime at upper end | RMS product error |
|---|---:|---:|---:|---:|---:|---:|---:|
| [5, 64) | 8 | 4.154674 (53) | 1.414214 (5) | 0.992957 (41) | 0.992957–1.111369 | 13 | 0.06447 |
| [64, 256) | 16 | 5.781617 (97) | 1.124130 (101) | 1.015561 (173) | 0.998707–1.045957 | 137 | 0.02126 |
| [256, 1,024) | 59 | 5.684005 (733) | 1.085294 (281) | 1.020184 (317) | 0.988698–1.019576 | 281 | 0.007081 |
| [1,024, 4,096) | 193 | 6.028418 (1,213) | 1.032337 (1,453) | 1.017048 (3,517) | 0.993956–1.007719 | 1,297 | 0.002150 |
| [4,096, 8,192) | 233 | 5.748447 (5,237) | 1.017282 (4,969) | 1.018159 (4,493) | 0.997637–1.002430 | 4,937 | 0.000809 |
| [8,192, 16,384) | 432 | 5.753021 (13,649) | 1.017176 (8,689) | 1.011074 (10,601) | 0.998413–1.001558 | 9,677 | 0.000445 |
| [16,384, 25,000] | 431 | 5.729412 (22,769) | 1.010907 (16,981) | 1.009932 (18,713) | 0.999186–1.000861 | 17,477 | 0.000271 |

For the last five bins, a descriptive unweighted log–log fit against each bin's geometric mean prime gives slope **−0.923** for the RMS of \(\kappa\rho_b-1\) and **−0.885** for its largest absolute value. The empirical radius falls from 0.0195764 to 0.00086083. The median \(D_p^2\) **increases** from 5.060 to 5.577 across these bins while the maximum of \(D_p^2/n^{1/6}\) falls from 2.309 to 1.261. This distinguishes small upward drift towards the observed band from sustained growth at the critical scale. The slopes describe these bins only.

On the full census the largest relative complementary gap in magnitude is \(3.475\times10^{-14}\), at 24,317 (absolute product discrepancy \(4.225\times10^{-10}\)). The largest fixed-point residual is \(3.049\times10^{-13}\) at 24,809. The two direct Schur deficits agree with the squared-norm formulas within \(2.465\times10^{-13}\), and the smallest retained multiplier in a strict basis is \(5.61\times10^{-9}\). Exact coverage here refers to prime enumeration. No LP certificate is claimed.

## Measurement

On \(Q=\langle g^2\rangle\), \(s_j=\chi(1-g^{2j})\). In each sign's LP the inverse-pair variable \(x_j\) is the total position mass on \(\{j,-j\}\), with one copy at the self-inverse index. The LP maximizes \(1+\sum x_j\) subject to \(1+\sum_j\cos(2\pi kj/n)x_j\ge0\) for \(1\le k\le n/2\), with free variables only where \(s_j=\sigma\). The root inequality is automatic at an optimum because the delta row attains one. The positive LP gives \(\vartheta_+=\vartheta(\bar H)\), the negative LP gives \(\vartheta_-=\vartheta(H)\), and \(\kappa=\vartheta_-/\sqrt n\).

The solver uses the order of the zero-floor coordinates to guess a basis. A parametric simplex path, with perturbations of both the right hand side and the cost, repairs it. It then assembles and solves **both** sign-specific Fourier systems on the complementary active sets with fresh LU factorizations. For each sign it computes the multipliers by a transpose solve and checks their signs, the least spectral slack, the equations on the active rows and the difference between the primal and dual objectives. If the square active matrix is invertible and all its multipliers are strictly positive, every optimizer must satisfy those same active equations. This gives a singleton face in exact arithmetic and determines the minimum without a QP. The CSV reports the numerical test as `LP-unique`, together with the smallest computed multiplier, the basis error and both product gaps \(\vartheta_+\vartheta_- - n\) and \(\vartheta_+\vartheta_-/n-1\). Neither factorization nor strict positivity has been certified in interval arithmetic.

On a singular, non-strict or inaccurate basis the program instead runs both LPs with HiGHS. It whitens the pair masses so that the squared norm is Euclidean, imposes the optimal objective and the equalities identified by positive dual multipliers, and projects zero onto this affine space. If the projection violates a remaining spectral inequality, it minimizes the residual squared norm in the nullspace with those inequalities enforced. The `LP-face-QP` label covers both forms of this face minimization. At \(p=29\) a HiGHS vertex gives 3.584802909 for the squared pair norm while the minimum is 3.129767567. A second LP minimizing the QP gradient on that same face checks the variational inequality.

The spectra \(u=\widehat F_+/\sqrt n\) and \(v=\widehat F_-/\sqrt n\) each have total mass \(\sqrt n\). Parseval gives the squared bulk position norm as \(\|u\|^2+\|v\|^2-2\). The minus deficit is computed directly as \(\sqrt n-\sum_{k\ne0}u(k)(v*v)(k)\) using an unnormalized cyclic convolution. The plus deficit interchanges \(u,v\). Proposition 5.3 independently predicts \(\|v\|^2/\kappa\) and \(\kappa\|u\|^2\). The fixed-point residual is the counting norm of \((K\Phi(z)-z)/2\).

For each prime we start at zero, use the root weight one and zero bulk weights, and apply the even Fourier multiplier \(K=\mathcal F\operatorname{diag}(s)\mathcal F^{-1}\). The DCT-I represents reflection pairs, with weight one at both endpoints and two inside. At awkward large transform lengths we use the padded Toeplitz and Hankel implementation from the round-219 trajectory method. Every JSONL row stores the signed root \(z_t(0)\) for **every** integer \(0\le t<b\), where \(T=\lceil n^{1/3}\rceil\), \(b=4T\). Their activations \((\sqrt{4+z_t(0)^2}+z_t(0))/2\) give the full computed mean \(\rho_b\). We evaluate the energy at \(b\) and the off-root hinges \(n^{-7/6}\sum_{k\ne0}(-\sqrt n z_b(k)-\eta(b-\lfloor\sqrt T\rfloor))_+^2\).

For larger orders we carry that orbit to \(8T\). Its norm, reciprocal pair of root activations, and direct convolutions of the two activations rescaled to common mass give **proxies** for the minimum, theta values and deficits. These finite iterates can approach a fixed point from either side in energy. A residual alone supplies no error bound for the minimum. As a separate check, projecting each activation by \(J+P_\sigma\), lifting by a constant to clear its negative minimum, and normalizing gives a feasible objective for each sign in exact arithmetic. The rounded one-sided objectives and complementary duality give the displayed \(\kappa\) brackets. The proxy values themselves impose reciprocal theta by construction, so their LP gap columns are blank.

On selected primes above 100,000, the extended LP solver uses the orbit at \(32T\) to choose a small set of uncertain frequency indices around the predicted boundary. It performs parametric pivots on that restricted tableau and refactors **full-size** primal and dual systems afterward. Acceptance requires full spectral feasibility, positive multipliers, stationarity across all free variables and agreement of the complementary objectives. Restricting the pivot search reduces memory use and cannot on its own pass the final numerical checks. A full dense basis at the next selected order, 278,689, would require about 9.71 GB for just one double-precision matrix before workspace, indices and orbit arrays. This is where the large-order output switches to proxies.

## What the structured selections test

The group is cyclic. For each divisor \(m\mid n\), the program checks \(s_{jn/m}\) for \(1\le j\le\lfloor m/2\rfloor\); inversion symmetry supplies the other half. Every measured prime carries the **largest** monochromatic subgroup order of each sign, with order one for the trivial subgroup. The targeted scan tests subgroup orders through 64 in three disjoint prime intervals, taking the largest witnessed order for each sign and the first prime on ties. These are the witnesses.

| Prime interval | Positive support, order at prime | Negative support, order at prime |
|---|---:|---:|
| (25,000, 200,000] | 34 at 130,969 | 21 at 51,913 |
| (200,000, 2,000,000] | 48 at 278,689 | 33 at 1,526,449 |
| (2,000,000, 10,000,000] | 60 at 2,510,041 | 33 at 6,126,649 |

Two further filters are complete inside the census: \(n\) has no prime factors outside \(\{2,3,5\}\), and \(1\le p-\lfloor\sqrt p\rfloor^2\le5\). Above the census we take the first matching prime at or above each of \(10^5,10^6,10^7\) separately for each filter. The distinct empirical choice \(p=12q+1\) with \(q\) prime comes from the large norms at 1,213 and 2,293. Applying the same thresholds gives 100,237, 1,000,669 and 10,000,357. This last grouping is exploratory and was chosen after looking at the small data.

| Family inside the complete census | Count | Largest \(D_p^2\) (prime) | Product range | Product range restricted to \(p\ge4096\) |
|---|---:|---:|---:|---:|
| Plus subgroup order ≥9 | 108 | 5.712801 (6,073) | 0.997199–1.005663 | 0.997637–1.001185 |
| Minus subgroup order ≥9 | 30 | 5.695716 (24,733) | 0.998425–1.004906 | 0.999220–1.001145 |
| 5-smooth \(n\) | 55 | 5.781617 (97) | 0.992957–1.111369 | 0.998834–1.000441 |
| Square gap ≤5 | 65 | 5.692527 (13,001) | 0.992957–1.111369 | 0.998562–1.001698 |
| \(p=12q+1\), \(q\) prime | 94 | 6.028418 (1,213) | 0.996252–1.038213 | 0.998429–1.001557 |

The two subgroup families overlap at two primes. Across the complete census the largest positive subgroup has order 30 (first at 19,441), the largest negative subgroup order 15 (first at 4,861). Beyond the census the order-34 and order-21 witnesses have LP minima 5.612093 and 5.559722. On the four higher targeted witnesses the norm proxies range from 5.626472 to 5.655754 and the products from 0.9999869 to 1.0000046. The empirical \(12q+1\) family's three additional norms are 5.664280 (LP), 5.648034 and 5.653959 (proxies). None of the families exhibits continued growth on the \(n^{1/6}\) scale or a persistent positive product gap across the measured sizes.

## Larger orders and the accuracy of root proxies

The 27 distinct additional primes give **nine further two-LP minima** and **18 orbit-only rows**. The [combined table](paley-220-pair-spread-census-rows.csv) uses LPs wherever computed. For the nine overlaps it also retains the \(8T\) proxy energy, product and residual, and the separate feasible-row bracket. The nine additional LP solves gave the following results.

| \(p\) | \(D_p^2\) | \(\kappa_p\) | \(\rho_b\) | \(\kappa_p\rho_b\) | Minus / plus deficit |
|---:|---:|---:|---:|---:|---:|
| 51,913 | 5.559722 | 1.005161 | 0.995052 | 1.00018767 | 3.783294 / 3.776292 |
| 100,049 | 5.649883 | 0.997539 | 1.002386 | 0.99991916 | 3.823583 / 3.826270 |
| 100,057 | 5.613071 | 0.999711 | 1.000145 | 0.99985534 | 3.793281 / 3.819782 |
| 100,069 | 5.603757 | 1.003191 | 0.996842 | 1.00002323 | 3.797576 / 3.806171 |
| 100,109 | 5.616577 | 1.001057 | 0.998962 | 1.00001835 | 3.811777 / 3.804788 |
| 100,237 | 5.664280 | 1.001464 | 0.998667 | 1.00012969 | 3.842834 / 3.821406 |
| 100,493 | 5.643075 | 0.998077 | 1.001832 | 0.99990477 | 3.816969 / 3.826074 |
| 103,681 | 5.649632 | 0.999051 | 1.000924 | 0.99997395 | 3.822667 / 3.826958 |
| 130,969 | 5.612093 | 1.001884 | 0.998088 | 0.99996840 | 3.796631 / 3.815484 |

The largest relative LP gap in this table is \(6.973\times10^{-14}\). The maximum absolute LP-versus-\(8T\) discrepancy in squared norm is 0.0057780 and in product 0.000027516, both at 51,913. All nine LP values of \(\kappa\) fall inside their computed cone brackets. This provides a direct calibration only at these orders.

| Sample above the LP range | Count | \(8T\) squared norm range | Proxy product range | Largest \(|\kappa_{\rm proxy}\rho_b-1|\) (prime) |
|---|---:|---:|---:|---:|
| 278,689–1,526,449 | 9 | 5.626472–5.665440 | 0.99998222–1.00001213 | 0.00001778 (1,000,669) |
| 2,510,041 and 6,126,649 | 2 | 5.647171–5.655754 | 1.00000010–1.00000094 | 0.00000094 (6,126,649) |
| 10,000,121–10,125,001 | 7 | 5.652753–5.658254 | 0.99999841–1.00000285 | 0.00000285 (10,000,357) |

At the seven top orders, the \(4T\) energies span 5.652753–5.658351, the signed-root means span 0.99965578 (10,000,189) to 1.00031070 (10,004,573), and the \(8T\) fixed-point residuals are 0.00024236–0.00024606. The minus deficit proxies range from 3.826919 to 3.829669 and the plus proxies from 3.825411 to 3.828585. The normalized \(.005\) hinge is 0.005983–0.006198, and the \(.1\) hinge is zero in all seven computed orbits. The largest \(\kappa\) proxy is 1.00034525 at 10,000,189, the largest norm proxy 5.65825409 at 10,004,573, and the largest product proxy 1.000002851 at 10,000,357. The last two small samples show the sensitivity of empirical maxima to which primes enter a rung.

The four historical neighbours just above \(10^5,10^6,10^7\) give maximum absolute product deviations of \(1.45\times10^{-4}\) (LP), \(1.29\times10^{-5}\) and \(1.97\times10^{-6}\) (proxies). Across **all seven** highest-order rows the envelope of the separate cone-based product brackets is **[0.9987172, 1.0013161]**. Thus the proxy band is at a few parts per million while the feasible-objective test at the same orders resolves about a part per thousand. Even that wider band is floating-point evidence. A shrinking product can reflect tracking of \(1/\kappa\) by \(\rho_b\); the separate values and the two theta bounds matter for the ordinary target.

## Numerical cross-checks

All 12 prime rows in the round-219 fixed table share the same \(4T\) energy definition. The largest absolute difference is \(4.944\times10^{-10}\) at 4,861. All eight rows with a saved LP pair also agree in squared norm within \(4.860\times10^{-10}\) (largest at 5,021) and in \(\kappa\) within \(4.919\times10^{-10}\) (largest at 1,009). Those older LP rows were printed to ten significant digits. The fixed table's finite iteration counts differ from the present LP calculation. For example at 4,861 its 300,000-step energy is 5.584276818, while both LP calculations give 5.584424783.

All 20 prime rows in the round-219 endpoint table were recomputed, including all four orders just above ten million. Across the compared columns the **largest absolute difference** is \(3.609\times10^{-9}\), in the unnormalized \(Z_{.005}\) at 10,000,169. The largest difference for this hinge **after** division by \(n^{7/6}\) is \(8.89\times10^{-16}\); for \(Z_{.1}/n^{7/6}\) it is \(3.06\times10^{-16}\). The maximal discrepancy in the scaled root \(\sqrt n z_b(0)\) is \(5.51\times10^{-12}\). The new root histories supply the time means missing from the old endpoints.

A separate nine-prime check ran the repository's HiGHS LPs, recomputed a QP candidate, minimized its gradient on the optimal face with HiGHS, and evolved the full spectrum with a real FFT. The largest absolute theta difference was \(5.03\times10^{-11}\), the largest absolute gradient test discrepancy \(4.05\times10^{-9}\), and the largest difference between squared minima \(6.30\times10^{-12}\), all at 2,293. The full-orbit energies agreed within \(1.78\times10^{-15}\) and the root means within \(2.23\times10^{-16}\).

## Replay and integrity

From the repository root on arm64 with Python 3.12.11, NumPy 2.3.5 and SciPy 1.16.3, the following commands reproduce the datasets. Each JSONL is a per-prime checkpoint, flushed on completion of each row and sorted by prime at the end of a successful invocation. Existing rows are reused. For a full recomputation start in a fresh copy containing the programs, the dependencies and the two round-219 inputs, without the generated round-220 outputs. The final summary checks the complete prime list and rebuilds every mean directly from the saved signed roots.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
.venv/bin/python -B research/paley-220-pair-spread-census-lp.py --bound 25000 --workers 3
.venv/bin/python -B research/paley-220-pair-spread-census-orbit.py --workers 2
.venv/bin/python -B research/paley-220-pair-spread-census-structure.py --workers 1
.venv/bin/python -B research/paley-220-pair-spread-census-structure.py --outlier-family --workers 1
.venv/bin/python -B research/paley-220-pair-spread-census-lp.py --workers 1 --selected 51913
.venv/bin/python -B research/paley-220-pair-spread-census-extended.py --primes 100049 100057 100069 100109 100237 100493 103681 130969
.venv/bin/python -B research/paley-220-pair-spread-census-audit.py
.venv/bin/python -B research/paley-220-pair-spread-census-summary.py
shasum -a 256 research/paley-220-pair-spread-census-*
```

The combined CSV has one row per prime. Its `kind` distinguishes numerical LP minima from terminal-orbit proxies. `gap_abs` is signed in unnormalized product units and `gap_rel` divides it by \(n\). `hinge005` and `hinge1` use \(\eta=.005\) and \(.1\). In a proxy row `steps` is the terminal time for the proxy, while `energy_b`, the root mean and both hinges always refer to the original window. The JSONL files contain the full root arrays. The cross-check CSV records both values in every compared column.

Program and output SHA-256 digests follow, with paths relative to the repository root.

```text
896d7bbbfc50f9bb1cea30af262ad6254545c1ff8f395d7fa9195e51329d601b  research/paley-220-pair-spread-census-audit.csv
b6a73ef6e2ba258a63b6479bb35e91063a88e5d7a4871567c4061cdc54f4c309  research/paley-220-pair-spread-census-audit.py
c68ec3f4c0ba64ba3d7ca3076e7c2e1f65e17bf1b219b243df0b7d4a442b003d  research/paley-220-pair-spread-census-crosscheck.csv
eff6b033a661bcbd7a8fc4794c2d965bfca7175b7c4b05ee7f3a229584171e61  research/paley-220-pair-spread-census-extended.jsonl
41ebe49c234b56309ee488dd9c51d1b28185c00ce5ed57a5a987e0fd4e41954d  research/paley-220-pair-spread-census-extended.py
c37ea13fc3e5bc8dbd68593e6dd32abf7e2b0e1c9813b3b92562207fb1037341  research/paley-220-pair-spread-census-ladder.jsonl
d55b916dd6f4c0e756284ae5c21312630439b9afcb9bba625ab3eda8fa0d724c  research/paley-220-pair-spread-census-lp.py
eb5664024b069c258c9fd10b2587e5eb6415b0ac57b9e66ff1f2aad660204747  research/paley-220-pair-spread-census-orbit.py
4faf63c6ca459e50d0ac822094713e237005f4091fe4a0d16f19fc0e2e3f3d28  research/paley-220-pair-spread-census-outlier.jsonl
9c75f3f85dd1ea2103bd9a5121ff1d7183354d1563c4bef35cb47cb49b153fda  research/paley-220-pair-spread-census-rows.csv
32b3da7cb0982d78bdfc2eee6513658a65c8899d1cfada7a995e4865823d181b  research/paley-220-pair-spread-census-selected.jsonl
35847071f725123f262fefa24140bfd615dfc5fe73ac824bf96873f8a7451849  research/paley-220-pair-spread-census-small.jsonl
d638a3d61f9039b0929526fc8835e2e2334764291e9cac2ec3f5fa3a471ce9f2  research/paley-220-pair-spread-census-structure.jsonl
48cc8d2b50611f21325e00eb799f744d992c48dd33964a3e1277600916e83411  research/paley-220-pair-spread-census-structure.py
edcfb7c6d3c482441117ab782b0c0c8ba57eed12c37ef7c094aba36a2c49e5e6  research/paley-220-pair-spread-census-summary.py
fe7a26597c73cf27c3b659036279ab9181fedc3ef973f8f386e876b4c5dc836c  research/paley-220-pair-spread-census-summary.txt
```

The existing computational input digests are as follows.

```text
95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2  theta.py
85f6fece4c683fadee7911f4d70add5b2dac67d6f70eaa3fb2d38037efbd6be2  research/paley-219-zero-floor-proof-fixed.csv
f0a6ded89d9ae77409757502543a9257ff7245ed8ed07a6a0fadc08f7a943e4b  research/paley-219-mass-trajectory-endpoints.csv
```

## Verdict

**Supported in the mission’s finite-evidence sense.** Every eligible prime through **25,000** has both Fourier LP values and an optimal-face minimum computed numerically. Within this census, the largest squared minimum is **6.02841823 at 1,213**, the largest \(\kappa_p\) is **1.41421356 at 5**, the largest \(\rho_b\) is **1.02018351 at 317**, and the largest product is **1.11136891 at 13**. Over the last 431 census primes the product lies within **0.000861** of one. Nine selected additional LP pairs through 130,969 and 18 orbit-only rows through 10,125,001 supply no family showing critical-scale norm growth or a positive product excess persisting across the measured sizes. The seven top proxy products lie within **0.00000286** of one, with the wider numerical cone brackets given above. The data support retaining (S) as a proof target. The all-prime estimate, the product limsup and the ordinary theta limit remain open.
