# R336: is the fixed-depth energy of the cold orbit bounded in the depth? (test K1)

**Role.** R336 worker, Claude Fable 5.2, fresh context, call `k1-limit-energy-336`. This is an agent proof attempt with controls. It is not an audit, not an acceptance record, not human acceptance and not mathematical certification. It dispatches nothing, commits nothing and edits no existing file. Inputs read as claims to check: `research/claude-fable-route-selection-2026-12-08.md` (SHA-256 `1baf96155abc3453ca0c7e4a4683d21494b2fbbca0f7702c3b03a6e1f8c1b6bb`), `research/claude-fable-k1-deficit-reading-2026-12-08.md` (SHA-256 `037c8175161a64d55ab50e7d39c2691b615da9033bd9a0038e86fb6ba506d25c`) and the R335 report `research/claude-conjecture-26-reduction-335.md` (SHA-256 `be905196a43dc136bd5643941b2501b450e3a835fa4120a1f6a07109de6a5134`) with its audit; the hashes matched at the time of reading.

**Labels.** [P] proved here by ordinary mathematics from the inputs named. [R] taken from the record with the status of that record; not rederived here. [N] binary64 finite check from `research/paley-336-k1-limit-energy-check.py`; no asymptotic content. A statement marked "[P given Theorem A]" is proved here from R335 Theorem A, whose transfer step is an agent proof and whose inputs are the R197-reviewed package [R].

**The sentence.** With the cold orbit at zero floor of R335 Section 1,

    E_N(q) := ||z_N||^2 + sum_{t<N} ||delta_t||^2 = 2 sum_{t<N} (1 - g_t^2),
    (K1)   sup_N limsup_q E_N(q) < infinity,

the limsup at fixed `N` over all prime powers `q = 1 mod 4`. For an infinite set `S` of such prime powers, K1(S) is the same sentence with the limsup over `q in S`. K1 is K1(all). `E_N` does not depend on the orientation (R335 Remark 1.1).

## 0. Answer in brief

1. **K1 is neither proved nor refuted here.** The result is a partial one with an exact missing step (item 4).

2. **Controls [N].** Ordinary and reversed orbits agree bitwise in `E_N`, `||z_N||^2`, `g_N` and the bulk sup norm. Primes (to `4 * 10^7`), prime squares (to `3163^2`) and odd prime powers (`5^7`, `13^5`, `101^3`, `5^9`) agree at fixed depth within the finite-size scatter. Primes never leave the fixed-depth regime at any computed depth (to 1024 below `1.1 * 10^6`, to 512 at `10^7`): `E_N` is flat from `N` about 128 on, at 7.41 to 7.42. Ordinary squares `q = r^2` leave it through the subfield frequencies only, by an exact identity (Lemma 1.1 [P]): the mean of `sqrt n z_N` over the `(r-1)/2` nonzero subfield frequencies is a field-free sequence growing like `(sqrt 2 - 1) N`, and the l2 excess is that mean squared over `r + 1`. In l2 the departure is visible from `N` about `2.4 sqrt r`; in the bulk sup norm it is visible from `N` about 16 to 24 for every `r` computed. At primes the bulk sup norm at fixed depth at least 4 is not bounded on the range computed: it grows by about 0.5 to 0.9 per decade of `q` up to `4 * 10^7`, which does not separate `sqrt(log q)` from `log q`.

3. **Frame [P].** All of Section 2 holds for every real symmetric `K` with `K1 = 0` and `K^2 = I - J`; where Theorem A enters it holds for all prime powers `q = 1 mod 4`. Nothing is specific to primes.
   - (a) The identity for `E_N` is R335 (2.1).
   - (b) A fixed point of norm `D` gives `E_N <= 2 <z_N, z*> <= 4 D^2` for every `N` (the record has `5 D^2`). So bounded two-sided spread along `S` gives K1(S) with constant `4 limsup D_q^2`, without Theorem A. Bounded spread on the larger-theta side alone, `D_sigma^2 <= C`, gives K1(S) with constant `16 C` [P given Theorem A] (Proposition F3). Bounded spread is the statement `limsup_q sup_N E_N(q) < infinity`; K1 is the same with the two limits exchanged. Hence a failure of K1(S) forces `limsup_{q in S} D_q = infinity`, two-sided and on the larger side. The brief's sentence "a failure of K1 forces `D_q` to infinity along every infinite family, primes included" does **not** follow as stated: it needs the limsup at fixed depth to be the same along every family (hypothesis (F) of 2.6), which the package does not give (Section 3) and which the controls support to depth 64 [N].
   - (c) Yes. With `B = sup_N limsup_q ||z_N||^2`: `B <= sup_N limsup_q E_N <= 2 B` (Proposition F2).
   - Theorem F4 [P given Theorem A]: K1(S) holds if and only if there are bounded asymptotic fixed points along `S`, if and only if there are bounded asymptotic cone rows with root value tending to one on the minus side, if and only if the same on the plus side. One side suffices.

4. **The exact missing step.** K1 is equivalent [P given Theorem A] to statement (M) of 2.6: for all large prime powers `q = 1 mod 4` there are vectors `h_q` with bounded normalized l2 norm, `||K h_q + h_q||_{2,n} -> 0`, `liminf h_q(0)/sqrt n >= 0` and `||(1 - x + h_q)_-||_{2,n} -> 0` off the root. In words: the minus cone contains, asymptotically, a row of root value one and bounded norm. Neither a construction nor an obstruction was found.

5. **Limits.** The existence of `lim_q` of `||z_N||^2`, `g_N`, `E_N` at fixed `N >= 3` does not follow from the package as recorded: it controls odd statistics only. The extra input is named in Section 3 as (E). Depths 1 and 2 need only the arcsine law of `x` [R]: `E_2 -> 4 - 4/pi^2 = 3.59472`, `||z_2||^2 -> (10 - 8/pi^2)/4 = 2.29736`. Everything here is stated with limsup and liminf.

6. **K1 does not follow from the frame (Proposition T [P]).** There is a Hilbert space model with the same reflection structure, `K x = e`, the arcsine law of `x`, exact parity and root pairing identically zero, in which the map has no fixed point and the cold orbit is unbounded; numerically its energy grows linearly [N]. It agrees with the fields at depths 1 and 2, which use only the arcsine law, and differs at depth 4 [N] (depth 3 is the first that depends on the joint law of `x` and `K|x|`). So routes (i) and (ii) of the brief cannot succeed without information on even statistics, and the selector's remark that the test "contains no arithmetic" is not correct in this sense.

7. **The `4 sqrt 2` coincidence survives at the resolution reached and is not explained.** A weighted fit in `q^(-1/2)` through group means of 3 to 24 primes per size gives `||z_64||^2 -> 5.65697 +- 0.00060` against `4 sqrt 2 = 5.656854`; the drift in depth beyond 64 is about `+0.001`. The Gaussian closure value 5.648795 of the R219 mean-field ansatz is disfavored (0.0066 below the raw mean at `4 * 10^7`, about 13 standard errors below the fitted intercept). No derivation of `4 sqrt 2` is offered and none is asserted. The lower bound `D^2 >= 4 - o(1)` of the record is improved to `8/(1 + mean|x|) -> 4.2098` (2.7).

8. **Novelty.** K1 as stated (field limit first, then boundedness in depth) was not found in the record outside the selector note and its unaudited reading. Section 5 lists what is new and what restates the record.

## 1. Setting and controls

Notation is that of R335 Section 1: `q = 1 mod 4` a prime power, `n = (q-1)/2`, `K = F diag(s) F^(-1)` real symmetric on even vectors, `K1 = 0`, `K^2 = I - J`, `P_sigma = (I - J + sigma K)/2`, `x = lambda/sqrt n = sqrt n K e_0`, cold orbit `z_0 = 0`, `z_{t+1} = (z_t + K phi_t)/2 =: T z_t`, `phi_t(0) = sqrt(z_t(0)^2 + 4)`, `phi_t(k) = |z_t(k)|` off the root, `delta_t = z_{t+1} - z_t`, `A_{sigma,t} = (phi_t + sigma z_t)/2`, `g_t = ||phi_t||_1/(2 sqrt n)`, `a_t = z_t(0)`, `gamma_t = arsinh(a_t/2)`, `rho_N` and `rhobar_N` the means of `exp(gamma_t)` and `exp(-gamma_t)` over `t < N`. Norms are counting norms unless marked `||.||_{2,n} = n^(-1/2) ||.||_2`. `Y_t = sqrt n z_t`. For a general vector `z` write `m(z) = ||phi(z)||_1/(2 sqrt n)`.

All tables in this section are [N], from the saved output. Fields: primes 10141, 100801, 1008001, 4042501, 10001881; squares of 127, 337, 1249, 1999, 3163; `5^7`, `13^5`, `101^3`, `5^9`; and groups of primes near `10^4`, `10^5`, `10^6`, `4 * 10^6`, `10^7`, `4 * 10^7` with `(p-1)/2` 13-smooth (for fast transforms), plus two primes without that property.

### 1.1 The four combinations

The reversed orbit is the negative of the ordinary one (R335 Remark 1.1 [P]). The script runs both orientations at `p = 1008001` and at `q = 1249^2` to depth 1024; `E_N`, `||z_N||^2`, `g_N` and the bulk sup norm are bitwise identical at all checkpoints and the root is exactly negated. So the four combinations reduce to two columns, primes and squares.

`E_N`:

| field | N=1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10141 | 1.9996 | 3.5687 | 5.3105 | 6.5313 | 7.1003 | 7.3241 | 7.4067 | 7.4081 | 7.4016 | 7.4055 | 7.4110 |
| 100801 | 2.0000 | 3.5865 | 5.3626 | 6.6259 | 7.1814 | 7.3193 | 7.3603 | 7.3588 | 7.3640 | 7.3666 | 7.3692 |
| 1008001 | 2.0000 | 3.5923 | 5.3831 | 6.6673 | 7.2398 | 7.3727 | 7.4017 | 7.4121 | 7.4147 | 7.4155 | 7.4157 |
| 4042501 | 2.0000 | 3.5935 | 5.3877 | 6.6793 | 7.2504 | 7.3709 | 7.4042 | 7.4139 | 7.4166 | 7.4171 | |
| 10001881 | 2.0000 | 3.5940 | 5.3893 | 6.6812 | 7.2545 | 7.3761 | 7.4074 | 7.4169 | 7.4204 | 7.4208 | |
| 127^2 | 1.9998 | 3.5741 | 5.3404 | 6.6638 | 7.3956 | 8.4297 | 11.9348 | 25.6247 | 76.6100 | 127.6758 | 128.6446 |
| 337^2 | 2.0000 | 3.5875 | 5.3739 | 6.6799 | 7.3468 | 7.8181 | 9.2400 | 14.9139 | 37.1000 | 120.6453 | 319.2573 |
| 1249^2 | 2.0000 | 3.5926 | 5.3844 | 6.6735 | 7.2620 | 7.4845 | 7.9077 | 9.5400 | 16.0830 | 41.9145 | 141.6079 |
| 1999^2 | 2.0000 | 3.5935 | 5.3875 | 6.6799 | 7.2677 | 7.4513 | 7.7299 | 8.7542 | 12.8421 | 29.1012 | |
| 3163^2 | 2.0000 | 3.5940 | 5.3894 | 6.6839 | 7.2684 | 7.4303 | 7.6162 | 8.2672 | 10.8664 | 21.2463 | |
| 5^7 | 1.9999 | 3.5850 | 5.3618 | 6.6382 | 7.2422 | 7.3516 | 7.3433 | 7.3956 | 7.3952 | 7.4021 | 7.3979 |
| 13^5 | 2.0000 | 3.5906 | 5.3787 | 6.6586 | 7.2333 | 7.3565 | 7.3721 | 7.3785 | 7.3839 | | |
| 101^3 | 2.0000 | 3.5921 | 5.3852 | 6.6723 | 7.2403 | 7.3605 | 7.3903 | 7.4029 | 7.4034 | | |
| 5^9 | 2.0000 | 3.5930 | 5.3894 | 6.6806 | 7.2435 | 7.3749 | 7.4216 | 7.4264 | | | |

`||z_N||^2`:

| field | N=1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10141 | 0.9998 | 2.2779 | 3.8440 | 4.9514 | 5.4366 | 5.6072 | 5.6650 | 5.6576 | 5.6484 | 5.6516 | 5.6569 |
| 100801 | 1.0000 | 2.2912 | 3.8888 | 5.0376 | 5.5094 | 5.5966 | 5.6141 | 5.6035 | 5.6058 | 5.6076 | 5.6100 |
| 1008001 | 1.0000 | 2.2955 | 3.9060 | 5.0741 | 5.5612 | 5.6428 | 5.6480 | 5.6494 | 5.6491 | 5.6492 | 5.6491 |
| 4042501 | 1.0000 | 2.2964 | 3.9099 | 5.0846 | 5.5699 | 5.6393 | 5.6488 | 5.6496 | 5.6495 | 5.6492 | |
| 10001881 | 1.0000 | 2.2968 | 3.9113 | 5.0863 | 5.5738 | 5.6441 | 5.6516 | 5.6522 | 5.6529 | 5.6525 | |
| 127^2 | 0.9999 | 2.2820 | 3.8683 | 5.0694 | 5.7083 | 6.6763 | 10.1237 | 23.7346 | 74.5898 | 125.6010 | 126.5698 |
| 337^2 | 1.0000 | 2.2918 | 3.8974 | 5.0840 | 5.6609 | 6.0732 | 7.4565 | 13.0918 | 35.2179 | 118.6572 | 317.1539 |
| 1249^2 | 1.0000 | 2.2958 | 3.9072 | 5.0796 | 5.5818 | 5.7510 | 6.1460 | 7.7609 | 14.2839 | 40.0812 | 139.7108 |
| 1999^2 | 1.0000 | 2.2964 | 3.9097 | 5.0852 | 5.5865 | 5.7173 | 5.9693 | 6.9793 | 11.0536 | 27.2907 | |
| 3163^2 | 1.0000 | 2.2968 | 3.9113 | 5.0888 | 5.5870 | 5.6967 | 5.8572 | 6.4959 | 9.0855 | 19.4510 | |
| 5^7 | 1.0000 | 2.2902 | 3.8879 | 5.0482 | 5.5668 | 5.6229 | 5.5893 | 5.6319 | 5.6283 | 5.6342 | 5.6296 |
| 13^5 | 1.0000 | 2.2943 | 3.9021 | 5.0661 | 5.5555 | 5.6276 | 5.6194 | 5.6170 | 5.6198 | | |
| 101^3 | 1.0000 | 2.2954 | 3.9076 | 5.0780 | 5.5605 | 5.6300 | 5.6363 | 5.6400 | 5.6375 | | |
| 5^9 | 1.0000 | 2.2961 | 3.9110 | 5.0851 | 5.5629 | 5.6432 | 5.6660 | 5.6620 | | | |

`1 - g_N^2` (the step deficit at step `N`; it gives `g_N`):

| field | N=1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 100801 | 7.93e-01 | 5.34e-01 | 2.42e-01 | 7.08e-02 | 1.05e-02 | 1.23e-03 | 3.17e-04 | 1.50e-04 | 2.28e-05 | 3.27e-05 |
| 1008001 | 7.96e-01 | 5.38e-01 | 2.45e-01 | 7.35e-02 | 1.05e-02 | 1.05e-03 | 2.51e-04 | 5.29e-05 | 9.94e-06 | -2.29e-06 |
| 10001881 | 7.97e-01 | 5.39e-01 | 2.46e-01 | 7.39e-02 | 1.05e-02 | 1.04e-03 | 1.96e-04 | 2.70e-05 | 4.49e-06 | -1.65e-06 |
| 1249^2 | 7.96e-01 | 5.38e-01 | 2.45e-01 | 7.41e-02 | 1.26e-02 | 5.23e-03 | 8.57e-03 | 1.71e-02 | 3.41e-02 | 6.67e-02 |
| 3163^2 | 7.97e-01 | 5.39e-01 | 2.46e-01 | 7.44e-02 | 1.16e-02 | 2.71e-03 | 3.49e-03 | 6.79e-03 | 1.36e-02 | 2.70e-02 |
| 101^3 | 7.96e-01 | 5.38e-01 | 2.45e-01 | 7.37e-02 | 9.96e-03 | 1.51e-03 | 1.75e-04 | 1.77e-05 | 1.77e-05 | |

The deficit is not always positive (`g_t` can exceed one slightly), so `E_N` is not monotone in `N`; nothing below uses monotonicity of `E_N`.

Reading. At fixed depth the columns converge to common values as `q` grows, for primes, squares and odd prime powers alike; the squares then leave, later for larger `r`. At primes the energy added per dyadic block of depths at `q = 10001881` is 0.573 on `[8,16)`, 0.122 on `[16,32)`, 0.031 on `[32,64)`, 0.0095 on `[64,128)`, 0.0035 on `[128,256)`, 0.0004 on `[256,512)`.

### 1.2 Group statistics and extrapolation at depth 64

Mean (standard deviation over the group) of `E_N` and `||z_N||^2`:

| size | primes | E_8 | E_16 | E_32 | E_64 | z2_8 | z2_16 | z2_32 | z2_64 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1e4 | 16 | 6.5588 (0.0257) | 7.1269 (0.0542) | 7.2568 (0.0684) | 7.3003 (0.0682) | 4.9775 (0.0224) | 5.4613 (0.0507) | 5.5407 (0.0661) | 5.5611 (0.0650) |
| 1e5 | 24 | 6.6414 (0.0116) | 7.2136 (0.0215) | 7.3407 (0.0195) | 7.3723 (0.0202) | 5.0509 (0.0101) | 5.5376 (0.0194) | 5.6133 (0.0177) | 5.6209 (0.0183) |
| 1e6 | 24 | 6.6723 (0.0035) | 7.2466 (0.0059) | 7.3707 (0.0060) | 7.4018 (0.0064) | 5.0784 (0.0030) | 5.5669 (0.0054) | 5.6396 (0.0058) | 5.6470 (0.0062) |
| 4e6 | 12 | 6.6799 (0.0012) | 7.2533 (0.0022) | 7.3762 (0.0029) | 7.4067 (0.0033) | 5.0851 (0.0010) | 5.5726 (0.0020) | 5.6443 (0.0026) | 5.6509 (0.0031) |
| 1e7 | 8 | 6.6814 (0.0006) | 7.2552 (0.0013) | 7.3778 (0.0021) | 7.4090 (0.0019) | 5.0865 (0.0005) | 5.5745 (0.0012) | 5.6458 (0.0020) | 5.6532 (0.0018) |
| 4e7 | 3 | 6.6836 (0.0007) | 7.2577 (0.0010) | 7.3807 (0.0016) | 7.4115 (0.0014) | 5.0885 (0.0007) | 5.5768 (0.0009) | 5.6485 (0.0015) | 5.6554 (0.0013) |

The scatter over primes of one size shrinks about like `q^(-1/2)` and the means move monotonically. Weighted least squares `a + b q^(-1/2)` through the five group means from `10^5` on:

| quantity | a | standard error | b | chi^2 (3 dof) |
|---|---:|---:|---:|---:|
| E_64 | 7.41327 | 0.00065 | -12.86 | 1.36 |
| z2_64 | 5.65697 | 0.00060 | -11.41 | 1.46 |

The model `q^(-1/2)` is an assumption; the fit is a description, not a limit theorem. The two primes without smooth `n` (1000033 and 4000037) give `E_64 = 7.39584, 7.40749` and `||z_64||^2 = 5.64227, 5.65180`, inside the spread of their size groups. The mean step deficits at `N = 8, 16, 32, 64` in the `4 * 10^7` group are `7.399e-2, 1.060e-2, 1.102e-3, 1.66e-4`. The largest `|a_N| sqrt q` over all group primes at `N = 8, 16, 32, 64` is 3.82, consistent with Theorem A and with a rate `q^(-1/2)` that Theorem A does not claim.

### 1.3 Up to which depth each field is in the fixed-depth regime

First checkpoint at which `|E_N(field) - E_N(10001881)|` exceeds a threshold (checkpoints are 1, 2, 3, 4, 6, 8, 12, 16, 24, ..., so the entries are coarse; "none" means never up to the last common checkpoint):

| field | above 0.02 | above 0.1 | above 1.0 | last common N |
|---|---:|---:|---:|---:|
| 10141 | 2 | 6 | none | 512 |
| 100801 | 4 | none | none | 512 |
| 1008001 | none | none | none | 512 |
| 4042501 | none | none | none | 512 |
| 127^2 | 3 | 16 | 32 | 512 |
| 337^2 | 12 | 24 | 48 | 512 |
| 1249^2 | 24 | 32 | 96 | 512 |
| 1999^2 | 24 | 48 | 128 | 512 |
| 3163^2 | 24 | 48 | 192 | 512 |
| 5^7 | 4 | none | none | 512 |
| 13^5 | 8 | none | none | 256 |
| 101^3 | 24 | none | none | 256 |
| 5^9 | none | none | none | 128 |

For primes and odd prime powers the early entries are the finite-size offset (about `-13 q^(-1/2)` on average, with scatter of the same order), not a departure: the differences do not grow with depth (`E_N - E_N(ref)` at `N = 64` and at the last common checkpoint: `-0.047, -0.054` at 100801; `-0.0057, -0.0053` at 1008001; `-0.064, -0.019` at `5^7`; `-0.017, -0.017` at `101^3`). Primes and odd prime powers therefore stay in the fixed-depth regime at every computed depth. The step norm `||delta_N||` at primes decays steadily (`1.8e-2, 7.3e-3, 2.8e-3, 1.0e-3` at `N = 64, 128, 256, 512` for `q = 10001881`). The squares leave at a depth growing like `sqrt r`: the excess over the reference passes 1.0 at `N/sqrt r` between 2.6 and 3.4, in line with 1.4 below.

### 1.4 Where squares depart: Lemma 1.1 [P] and its check

Let `q = r^2`, ordinary orientation. Every element of `F_r^*` is a square in `F_q`, so `H = F_r^*` is a subgroup of the cyclic group `Q`, of order `r - 1`. Let `S` be the set of frequencies trivial on `H`: the multiples of `r - 1` in `Z_n`, `|S| = (r+1)/2`, root included.

**Lemma 1.1 [P].** *(i) `K 1_S = 1_S - (|S|/n) 1`; hence `P_- 1_S = 0` and `1_S` lies in the plus cone. (ii) For every `t`,*

    sum_{k in S, k != 0} z_{t+1}(k) + a_{t+1} = sum_{k in S, k != 0} z_t(k)^+ + exp(gamma_t) - |S| g_t / sqrt n.

*(iii) With `m_N` the mean of `Y_N = sqrt n z_N` over `S \ {0}` and `c_r = sqrt(2 (r+1)/(r-1))`,*

    m_N >= sum_{t<N} [ c_r (exp(gamma_t) - a_{t+1}) - ((r+1)/(r-1)) g_t ],

*with equality if `z_t >= 0` on `S \ {0}` for all `t < N`. (iv) `sum_{k in S, k != 0} z_N(k)^2 >= m_N^2/(r+1)`. For the reversed orientation replace `z` by `-z`.*

*Proof.* `F(1_H) = (r-1) 1_S`, so `K 1_S = F(s 1_H)/(r-1)`. For `a in H`, `a != 1`, the element `1 - a` lies in `F_r^*`, a square, so `s(a) = 1`; and `s(1) = 0`. Thus `s 1_H = 1_H - delta_1` and `F(delta_1) = 1`, which is (i) since `|S|/n = 1/(r-1)`. For (ii) pair `z_{t+1} = (z_t + K phi_t)/2` with `1_S`: `<z_{t+1}, 1_S> = <A_{+,t}, 1_S> - (|S|/n) sum phi_t / 2`, and `A_{+,t}(0) = exp(gamma_t)`, `A_{+,t}(k) = z_t(k)^+` off the root, `sum phi_t = 2 sqrt n g_t`. (iii) follows from `z^+ >= z` by summation from `z_0 = 0`, with `sqrt n/(|S|-1) = c_r` and `|S|/(|S|-1) = (r+1)/(r-1)`. (iv) is Cauchy-Schwarz with `(|S|-1)/n = 1/(r+1)`. QED

**Consequence [P given Theorem A].** At fixed `N`, as `r -> infinity`: `liminf (m_N - sum_{t<N} (sqrt 2 - g_t)) >= 0`, and `sum_{t<N} (sqrt 2 - g_t) = (sqrt 2 - 1) N + sum_{t<N} (1 - g_t) >= (sqrt 2 - 1) N + E_N/4` (because `1 - g^2 <= 2(1 - g)`; `g_t` is bounded at fixed `t` by `sqrt(2t+4)/2`). So on ordinary squares the bulk sup norm at fixed depth `N` is at least `(sqrt 2 - 1) N - o(1)`: it grows linearly in the depth, carried by a fraction `1/(r+1)` of the frequencies whose l2 mass at fixed depth tends to zero.

Check [N]. The measured mean and the right side of (iii) agree to all nine printed digits at every checkpoint of every square run (equality case: the least value of `Y_t` on `S \ {0}` over the whole run is 0.945 or more). The sequence is the same for all `r` until saturation:

| field | N=1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 127^2 | 1.414 | 2.368 | 3.695 | 5.631 | 8.930 | 15.229 | 27.473 | 51.247 | 96.273 | 125.515 | 126.000 |
| 337^2 | 1.414 | 2.377 | 3.724 | 5.708 | 9.106 | 15.576 | 28.399 | 53.739 | 103.273 | 198.116 | 326.139 |
| 1249^2 | 1.414 | 2.378 | 3.725 | 5.720 | 9.182 | 15.836 | 29.061 | 55.406 | 107.753 | 211.099 | 412.618 |
| 1999^2 | 1.414 | 2.378 | 3.725 | 5.718 | 9.166 | 15.802 | 29.000 | 55.325 | 107.753 | 211.762 | |
| 3163^2 | 1.414 | 2.378 | 3.726 | 5.721 | 9.175 | 15.815 | 29.030 | 55.411 | 108.036 | 212.743 | |

(mean of `Y_N` over the nonzero subfield frequencies). The l2 mass on these frequencies:

| field | N=8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1249^2 | 0.0277 | 0.0696 | 0.2028 | 0.6777 | 2.4578 | 9.2903 | 35.6517 | 136.2038 |
| 1999^2 | 0.0172 | 0.0435 | 0.1264 | 0.4221 | 1.5319 | 5.8067 | 22.4228 | |
| 3163^2 | 0.0109 | 0.0274 | 0.0800 | 0.2673 | 0.9713 | 3.6898 | 14.3053 | |

It equals `m_N^2/(r+1)` to about four digits (the block is nearly flat), and `r` times it over `N^2` at `N = 512` is 0.1699, 0.1710, 0.1726 for `r = 1249, 1999, 3163`, against `(sqrt 2 - 1)^2 = 0.1716`. At `3163^2`, `N = 512`: `||z_N||^2 = 19.45`, of which 14.31 on the subfield frequencies and 5.15 elsewhere (prime value 5.65). The sup norm off the subfield frequencies stays at the prime level (at `3163^2`: 8.36, 9.03, 10.41, 9.84, 9.74, 9.45, 9.09 at `N = 8, ..., 512`), while the full bulk sup norm is 9.11, 13.85, 20.87, 34.05, 60.43, 112.83, 217.08. So:

- **frequencies:** the subfield frequencies and only those;
- **l2:** excess `m_N^2/(r+1)`, about `(sqrt 2 - 1)^2 N^2 / r`, of order one from `N` about `2.4 sqrt r = 2.4 q^(1/4)`, and negligible at fixed depth;
- **sup norm:** the subfield mean passes the prime-like sup (about 9) between `N = 16` and `N = 24` for every `r` computed, independently of `q`;
- **step norm:** on the plateau `||delta_N||` is about `(sqrt 2 - 1)/sqrt(r+1)` (measured `1.14e-2, 9.1e-3, 7.3e-3` at `r = 1249, 1999, 3163`), which tends to zero with `r`; see the remark after Theorem F4.

Two remarks on scope. First, R335 item 3 says that no field-general uniform statement can hold on squares beyond `N` of order `sqrt q`; for the energy the threshold is lower, `N` of order `q^(1/4)` [N, with Lemma 1.1 (iv) as the mechanism]. Second, uniformity in `q` at growing depth is outside this round and nothing here addresses it.

### 1.5 Bulk sup norm at primes

`max_{k != 0} sqrt n |z_N(k)|`, mean / maximum over the group:

| size | N=1 | 2 | 3 | 4 | 6 | 8 | 16 | 32 | 64 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1e4 | 1.41 / 1.41 | 2.64 / 2.70 | 3.61 / 3.85 | 4.37 / 4.87 | 5.47 / 6.46 | 6.15 / 7.19 | 7.03 / 7.82 | 7.13 / 8.28 | 6.94 / 8.04 |
| 1e5 | 1.41 / 1.41 | 2.73 / 2.77 | 3.79 / 3.94 | 4.70 / 4.90 | 6.01 / 6.47 | 6.76 / 7.50 | 7.66 / 9.24 | 7.69 / 9.48 | 7.75 / 9.24 |
| 1e6 | 1.41 / 1.41 | 2.77 / 2.82 | 3.90 / 4.03 | 4.93 / 5.15 | 6.40 / 6.89 | 7.25 / 7.95 | 8.23 / 9.09 | 8.34 / 9.09 | 8.27 / 9.00 |
| 4e6 | 1.41 / 1.41 | 2.80 / 2.84 | 3.99 / 4.07 | 5.09 / 5.25 | 6.66 / 7.03 | 7.51 / 7.91 | 8.60 / 9.37 | 8.72 / 9.39 | 8.71 / 9.32 |
| 1e7 | 1.41 / 1.41 | 2.81 / 2.86 | 4.04 / 4.16 | 5.16 / 5.36 | 6.86 / 7.20 | 7.90 / 8.24 | 8.83 / 9.40 | 9.05 / 9.56 | 9.03 / 9.35 |
| 4e7 | 1.41 / 1.41 | 2.83 / 2.86 | 4.06 / 4.15 | 5.14 / 5.19 | 6.92 / 7.02 | 8.01 / 8.22 | 9.24 / 9.35 | 9.45 / 9.54 | 9.57 / 10.01 |

Reading [N]. Depth 1 is `max |x_k|`, at most `sqrt(q/n)` [P]. Depth 2 is nearly stable (2.64 to 2.83). From depth 4 on the group mean rises with `q` without saturating: at `N = 64` it is 6.94, 7.75, 8.27, 8.71, 9.03, 9.57, that is 0.5 to 0.9 per decade of `q`. A Gaussian tail with the bulk variance (about 1.65) and `n` samples would give a slope between 0.7 and 0.5 per decade on this range, so the data are compatible with growth like `sqrt(log q)` and do not exclude `log q`; they do exclude a bound independent of `q` on this range. In the depth the sup norm is flat beyond `N` about 16 (deep run at 10001881: 8.94, 9.15, 9.02, 9.02, 8.93, 9.00 at `N = 16, ..., 512`). So the bulk sup norm is not a fixed-depth invariant: no argument for K1 should pass through a uniform sup bound on `Y_N`.

## 2. The elementary frame

Everything in 2.1 to 2.4 holds for every real symmetric `K` with `K1 = 0` and `K^2 = I - J` on a finite-dimensional space with a marked coordinate `0`; no field enters. Theorem A (all prime powers `q = 1 mod 4`, both orientations) enters where marked. No statement is restricted to primes.

### 2.1 Identities F0 [P]

- **(a) Energy** (R335 (2.1), on record): `||z_{t+1}||^2 + ||delta_t||^2 = ||z_t||^2 + 2 - 2 g_t^2`. Summed from `z_0 = 0` this is the identity for `E_N`. In particular `||z_N||^2 <= E_N` and `||z_t||^2 <= 2t`.
- **(b) Two-point identity** (R219, on record). For any `x, y`, with `Q(x,y) = (||x-y||^2 - ||phi(x)-phi(y)||^2)/2 >= 0`:

      ||Tx - Ty||^2 + ||(x - Tx) - (y - Ty)||^2 + Q(x,y) + 2 (m(x) - m(y))^2 = ||x - y||^2.

  *Proof.* The two vectors on the left are `((x-y) +- K(phi(x)-phi(y)))/2`; the sum of their squares is `(||x-y||^2 + ||K d||^2)/2` with `d = phi(x) - phi(y)`, and `||K d||^2 = ||d||^2 - ||J d||^2`, `||J d||^2 = 4 (m(x)-m(y))^2`. `Q >= 0` because `phi` is 1-Lipschitz in each coordinate. QED

  Hence **(N1)**: `||Tx - Ty||^2 + ||(x - Tx) - (y - Ty)||^2 <= ||x - y||^2` (`T` is firmly nonexpansive).
- **(c)** `||delta_t||` is nonincreasing (apply (N1) to `z_{t+1}, z_t`).
- **(d) Defect form of the step.** For any `z`, with `A_+- = (phi(z) +- z)/2`: `z - Tz = P_- A_+ - P_+ A_- + Jz/2` (from `z = A_+ - A_-`, `phi = A_+ + A_-`, `(I +- K)/2 = P_+- + J/2`). The three terms are mutually orthogonal. On the orbit `J z_t = 0`, so

      ||delta_t||^2 = ||P_- A_{+,t}||^2 + ||P_+ A_{-,t}||^2,        z_{t+1} = P_+ A_{+,t} - P_- A_{-,t}.

  The step norm is exactly the distance of the pair `(A_+, A_-)` from the pair of cones' linear spans.
- **(e) Product inequality** (new). `A_+ A_- = e_0` pointwise, so `<A_+, A_-> = 1`. Splitting both vectors along `J`, `P_+`, `P_-` on the orbit (`J A_+- = (g_t/sqrt n) 1`): `1 - g_t^2 = <P_+ A_+, P_+ A_-> + <P_- A_+, P_- A_->`, hence by Cauchy-Schwarz and (d)

      |1 - g_t^2| <= ||z_{t+1}|| ||delta_t|| <= sqrt(||z_t||^2 + 2) ||delta_t||.

  For a general `z` with `||z - Tz|| = eps`: `|1 - m(z)^2| <= sqrt(||z||^2 + 2) eps + eps^2` (now `||Jz|| <= 2 eps` and `<J A_+, J A_-> = m^2 - ||Jz||^2/4`).

Check [N]: over four fields to depth 512 the residual of (a) is at most `7.8e-12`, of (d) at most `3.3e-16`; the excess of (e) in its second form is never positive (largest value `-4.1e-16`); the largest increase of `||delta_t||` is `1.5e-16`.

### 2.2 F1: two-sided Fejer bound [P]

*Let `z*` be a fixed point of `T`, `D = ||z*||`. Then for every `N`: `E_N <= 2 <z_N, z*> <= 4 D^2`. Conversely, at a fixed field, `sup_N E_N < infinity` implies a fixed point with `||z*||^2 <= sup_N E_N`.*

*Proof.* (N1) for `(z_t, z*)`: `||z_{t+1} - z*||^2 + ||delta_t||^2 <= ||z_t - z*||^2`. Sum: `||z_N - z*||^2 + sum_{t<N} ||delta_t||^2 <= D^2`, that is `E_N <= 2 <z_N, z*>`; and `||z_N - z*|| <= D` gives `||z_N|| <= 2D`. Conversely a bounded orbit with `sum ||delta_t||^2 < infinity` has a cluster point `w` with `Tw = w` and `||w||^2 <= sup ||z_N||^2`. QED

With `D_q^2` the least squared norm of a fixed point (equal to `D_+^2 + D_-^2` [R]): `D_q^2 <= sup_N E_N(q) <= 4 D_q^2`. So

    bounded two-sided spread along S   iff   limsup_{q in S} sup_N E_N(q) < infinity,
    K1(S)                              iff   sup_N limsup_{q in S} E_N(q) < infinity.

K1 is bounded spread with the two limits exchanged, and **bounded two-sided spread along `S` implies K1(S) with constant `4 limsup D_q^2`**; no Theorem A is needed. The record (R219 Theorem 5.1) has `sum_{t<N} (1 - g_t^2) <= 5 D^2/2`, that is `E_N <= 5 D^2`; the constant here is 4.

### 2.3 Proposition F2: the endpoint norm alone decides [P]

*For `1 <= N <= M` put `B_M = max_{s <= M} ||z_s||^2`. Then*

    sum_{t<N} ||delta_t - z_M/M||^2 <= B_M (1 + N/M),     sum_{t<N} ||delta_t||^2 <= B_M ( sqrt(1 + N/M) + sqrt(N)/M )^2.

*Consequently, with `B(S) = sup_N limsup_{q in S} ||z_N||^2`:  `B(S) <= sup_N limsup_{q in S} E_N <= 2 B(S)`. K1(S) is equivalent to `B(S) < infinity`.*

*Proof.* Put `psi_t = (1/M) sum_{s<M} ||z_t - z_s||^2`. (N1) for `(z_t, z_s)` gives `||z_{t+1} - z_{s+1}||^2 + ||delta_t - delta_s||^2 <= ||z_t - z_s||^2`. Average over `s < M`. The first term averages to `psi_{t+1} + (||z_{t+1} - z_M||^2 - ||z_{t+1}||^2)/M` because `z_0 = 0`; by Jensen the second averages to at least `||delta_t - z_M/M||^2`. So `||delta_t - z_M/M||^2 <= psi_t - psi_{t+1} + ||z_{t+1}||^2/M`. Sum over `t < N` and use `psi_0 <= B_M`, `psi_N >= 0`. The second inequality is the triangle inequality in `l2` over `t` with `||z_M||/M <= sqrt(B_M)/M`. For the consequence take `limsup_q` at fixed `N <= M` (the limsup of the maximum of finitely many sequences is the maximum of their limsups, at most `B(S)`), then let `M -> infinity`: `limsup_q sum_{t<N} ||delta_t||^2 <= B(S)`. QED

This answers (c): **yes**, and without constructing a limit space. If limits in `q` exist, K1 is equivalent to boundedness in `N` of `lim_q ||z_N||^2`. Check [N]: the first inequality holds in all 16 cases tried (four fields, four pairs `(N, M)`).

### 2.4 Proposition F3: one row on one side [P]

*Let `v >= 0` with `sum v = sqrt n`, and put `eps = ||P_+ v||`, `b = ||v - Jv||`. Then for every `N >= 1`*

    E_N <= 4 N (1 - v(0) rho_N) + 4 b ||z_N|| + 4 eps sum_{t<N} sqrt(||z_t||^2 + 4).

*Hence, with `c_N = 4 N (1 - v(0) rho_N)^+ + 4 eps N sqrt(2N + 4)`: `sqrt(E_N) <= 2b + sqrt(4 b^2 + c_N)`. The mirror statement holds for `u >= 0` with `eps = ||P_- u||` and `rhobar_N` in the place of `rho_N`. Also (the prefix inequality B1 of R335 for approximate rows): `N v(0) rho_N <= N + b^2 + eps N sqrt(2N+4)`.*

*Proof.* From 2.1 (d), `<z_{t+1}, v> = <A_{+,t}, P_+ v> - <A_{-,t}, P_- v>` and `P_- v = v - Jv - P_+ v`, `<A_{-,t}, Jv> = g_t`. So `<z_{t+1}, v> = <phi_t, P_+ v> - <A_{-,t}, v> + g_t`, and with `<z_t, v> = <A_{+,t}, v> - <A_{-,t}, v>`:

    <delta_t, v> = g_t - <A_{+,t}, v> + <phi_t, P_+ v>.

This is the drift identity R335 (2.2) with a defect term. Sum over `t < N`, use `<A_{+,t}, v> >= exp(gamma_t) v(0)`, `<z_N, v> = <z_N, v - Jv>` and `||phi_t||^2 = ||z_t||^2 + 4`:

    sum_{t<N} (1 - g_t) <= N (1 - v(0) rho_N) + b ||z_N|| + eps sum_{t<N} sqrt(||z_t||^2 + 4).

Finally `1 - g^2 <= 2 (1 - g)`, so `E_N <= 4 sum_{t<N} (1 - g_t)`; and `||z_N||^2 <= E_N`, `||z_t||^2 <= 2t`. For the last claim use instead `sum g_t <= N - ||z_N||^2/4` as in R335 B1. QED

**Corollary F3' [P given Theorem A].** *Let `S` be infinite and let `v_q` (`q in S`) be nonnegative of mass `sqrt n` with `||P_+ v_q|| -> 0`, `||v_q - J v_q|| <= b` and `liminf v_q(0) >= 1`. Then `sup_N limsup_{q in S} E_N <= 16 b^2`. The same holds with plus-side rows.* (By Theorem A, `rho_N -> 1` and `rhobar_N -> 1` at fixed `N`, so `c_N -> 0`.)

**Which D.** If along `S` the spread on a side `sigma(q)` with `theta_{sigma(q)} >= sqrt n` satisfies `D_{sigma(q)}^2 <= C`, the minimizing optimal row is exact (`eps = 0`), has root value at least one and `b^2 <= C`: **bounded larger-side spread implies K1(S) with constant `16 C`** [P given Theorem A]. The two-sided statement (2.2) has the better constant `4 C` and needs no Theorem A. The smaller side alone is not enough for the bound uniform in `N` at fixed `q`: on ordinary squares the basic minus row is optimal with squared bulk norm below one (0.9375 and 0.984375 at `r = 31, 127`; its root times the root of the subfield row is one to ten digits there [N], so both are optimal by the product identity [R]), while `sup_N E_N(q) >= D_q^2`, which is of order `r` [R, pass 10; `E_1024 = 128.6` at `r = 127`, N]. Whether bounded smaller-side spread along a family implies K1 along it is not decided here.

Check [N]: with the basic rows on both sides and, at squares, the subfield row, the drift identity has residual at most `4.8e-12` and the bound of F3 holds with least slack 2.95 to 3.12 (basic rows) and 6.26, 11.62 (subfield row at `31^2`, `127^2`).

### 2.5 Theorem F4: equivalent forms of K1 [P given Theorem A]

**Theorem F4.** *Let `S` be an infinite set of prime powers `q = 1 mod 4`. The following are equivalent.*

- *(i) K1(S): `C := sup_N limsup_{q in S} E_N(q) < infinity`.*
- *(ii) `sup_N limsup_{q in S} ||z_N||^2 < infinity`.*
- *(iii) Bounded asymptotic fixed points: vectors `w_q` (`q in S`) with `sup ||w_q|| < infinity` and `||T w_q - w_q|| -> 0`.*
- *(iv) Bounded asymptotic minus-rows of root one: `v_q >= 0`, `sum v_q = sqrt n`, `||P_+ v_q|| -> 0`, `sup ||v_q - J v_q|| < infinity`, `liminf v_q(0) >= 1`.*
- *(v) The same on the plus side: `u_q >= 0`, `sum u_q = sqrt n`, `||P_- u_q|| -> 0`, bounded `||u_q - J u_q||`, `liminf u_q(0) >= 1`.*

*Constants: (iii) with `||w_q|| <= c` gives `C <= 4 c^2`; (iv) or (v) with bulk norm at most `b` gives `C <= 16 b^2`; (i) gives (iii) with `limsup ||w_q||^2 <= C` and (iv), (v) with `limsup ||v_q - J v_q||^2 <= C`. Moreover every family as in (iii) has `w_q(0) -> 0` and `m(w_q) -> 1`, and every family as in (iv) or (v) has root value tending to one.*

(i) iff (ii) iff (iii) is [P] without Theorem A. The row forms use Theorem A.

*Proof.* (i) iff (ii) is Proposition F2.

(iii) implies (i). Put `e = T w - w`, `eps = ||e||`, `r_t = ||z_t - w||`. (N1) for `(z_t, w)`: `||z_{t+1} - w - e||^2 + ||delta_t - e||^2 <= r_t^2`. Since `r_{t+1} <= ||z_{t+1} - w - e|| + eps` and `||delta_t|| <= ||delta_t - e|| + eps`, and both norms are at most `r_t`,

    r_{t+1}^2 + ||delta_t||^2 <= r_t^2 + 4 eps r_t + 2 eps^2,        r_t <= ||w|| + t eps.

Sum from `r_0 = ||w||`: `r_N^2 + sum_{t<N} ||delta_t||^2 <= ||w||^2 + 4 eps N (c + N eps) + 2 N eps^2`, that is `E_N <= 2 <z_N, w> + O_N(eps) <= 2 c (2c + N eps) + O_N(eps)`. At fixed `N`, `eps_q -> 0`. So `limsup E_N <= 4 c^2`. (This is the field-limit form of the R219 approximate fixed point variant.)

(i) implies (iii). For each `N` choose `q_N` in `S`, increasing to infinity, such that for `q in S`, `q >= q_N`: `E_N(q) <= C + 1/N` and `|a_N(q)| <= 1/N` (the second by Theorem A; it is needed only for the rows). Put `N(q) = max{N : q_N <= q}`, which tends to infinity, and `w_q = z_{N(q)}`. Then `||w_q||^2 <= E_N <= C + 1/N`, and by 2.1 (c), `N ||delta_N||^2 <= N ||delta_{N-1}||^2 <= sum_{t<N} ||delta_t||^2 <= E_N`, so `||T w_q - w_q|| = ||delta_N|| <= sqrt((C+1)/N(q)) -> 0`.

(i) implies (iv) and (v). With the same `N = N(q)` put `v_q = A_{-,N}/g_N`, `u_q = A_{+,N}/g_N`. They are nonnegative of mass `sqrt n`. By 2.1 (d), `||P_+ A_{-,N}||` and `||P_- A_{+,N}||` are at most `||delta_N|| -> 0`; by 2.1 (e), `|1 - g_N^2| <= sqrt(C + 3) ||delta_N|| -> 0`. The roots are `exp(-+ gamma_N)/g_N -> 1` since `a_N -> 0`. The bulk norms: `||A_-||^2 = exp(-2 gamma_N) + sum_{k != 0} (z_N(k)^-)^2 <= 1 + o(1) + ||z_N||^2`, so `||v_q - J v_q||^2 = ||A_-||^2/g_N^2 - 1 <= C + o(1)`; the same for `u_q`.

(iv) implies (i), and (v) implies (i): Corollary F3'.

The addendum. For rows, the last line of Proposition F3 and Theorem A give `limsup v_q(0) <= 1 + b^2/N` for every `N`. For asymptotic fixed points `w_q`: by 2.1 (d) the three components of `w - Tw` are each at most `eps`, so `||J w|| <= 2 eps`, the vectors `A_-(w)` and `A_+(w)`, normalized to mass `sqrt n`, are bounded asymptotic rows on the two sides, and `m(w_q) -> 1` by 2.1 (e). Their roots are `exp(-+ gamma(w_q))(1 + o(1))`, and both have limsup at most one. Hence `gamma(w_q) -> 0`. QED

**Remark (illustration on the orbit) [N].** The rows `A_{-,N}/g_N` of the orbit itself: at `q = 10001881`, `N = 512` the root is 1.00011, the squared bulk norm 2.8272 and the step norm `1.04e-3`; at `q = 4042501`: 1.00006, 2.8260, `1.05e-3`. On the square `3163^2` at `N = 64` to `512` the root is 0.9995 to 0.9996 and the squared bulk norm 2.823; the step norm reaches the plateau `7.3e-3`, about `(sqrt 2 - 1)/sqrt(r+1)`, by `N = 512`. So squares, whose exact optimal rows are entirely different (`kappa` near `1/sqrt 2`, plus-side spread of order `r` [R]), show the same bounded asymptotic rows of root one as primes. **K1 is blind to the difference between primes and squares.** It is a necessary condition for bounded spread; it cannot by itself be the lever that proves bounded spread at primes. The passage from an asymptotic row with defect `eps_q` to an exact cone element of comparable norm is the prime-specific, depth-uniform step, and it is outside this round.

### 2.6 The missing step in closed form, quantifiers, and growth

**Proposition F5 (the missing step) [P].** *Condition (iv) of Theorem F4 along `S` is equivalent to:*

*(M) there are real even vectors `h_q` (`q in S`) with `sup ||h_q||_{2,n} < infinity`, `||K h_q + h_q||_{2,n} -> 0`, `liminf h_q(0)/sqrt n >= 0`, and `||(1 - x + h_q)_- 1_{k != 0}||_{2,n} -> 0`.*

*Condition (v) is equivalent to the mirror (M+): `||K h_q - h_q||_{2,n} -> 0` and `||(1 + x + h_q)_- 1_{k != 0}||_{2,n} -> 0`, the rest unchanged. If (M) holds with `||h_q||_{2,n} <= b`, then `C <= 16 (sqrt 2 + b)^2`.*

*Proof.* `e_0 - 1/n - x/sqrt n = 2 P_- e_0`, of squared norm 2. Given `h`, put `v = 1/sqrt n + 2 P_- e_0 + h/sqrt n = e_0 + (1 - x + h)/sqrt n - 1/n`. Then `P_+ v = P_+ h/sqrt n`, of norm at most `||K h + h||_{2,n}`; the mass is `sqrt n (1 + mean h)` and `|mean h| <= ||K h + h||_{2,n}`; `v(0) = 1 + h(0)/sqrt n + O(n^(-1/2))`; off the root `sqrt n v = 1 - x + h - n^(-1/2)`; and `||v - Jv|| <= sqrt 2 + ||h||_{2,n}`. Replace `v` by its positive part rescaled to mass `sqrt n`: every quantity changes by `o(1)`. Conversely, given rows `v_q`, put `h = sqrt n (v - Jv - 2 P_- e_0)`. Then `K h + h = 2 sqrt n P_+ v`, `||h||_{2,n} <= b + sqrt 2`, `h(0)/sqrt n = v(0) - 1 + o(1)`, and off the root `1 - x + h = sqrt n v + n^(-1/2) >= 0`. QED

So, given Theorem A, **K1 holds if and only if (M) holds along all prime powers, if and only if (M+) does.** In the bulk scale a minus row is `1 - c x + h` with `h` in the `(-1)`-eigenspace of `K`, orthogonal to `1` and (asymptotically) to `x`, and `c` its root value. With `h = 0` the best root is `1/max x`, about `1/sqrt 2` (the basic row). K1 says that an L2-bounded `h` from the `(-1)`-eigenspace can repair `1 - x`, which is negative where `x > 1`, that is on a positive proportion (one quarter, by the arcsine law) of the frequencies. This is the exact missing step.

**Quantifiers for (b).** Let (F) be the hypothesis that for each `N` the number `limsup_{q in S} E_N(q)` is the same for every infinite `S` (it follows from the existence of the limits, (E) in Section 3).

- Without (F) [P]: if K1(S) fails then `limsup_{q in S} D_q = infinity`, and [P given Theorem A] the larger-side spread is unbounded along `S` as well. If K1 (all prime powers) fails, the spread is unbounded over all prime powers; this says nothing about primes.
- With (F) [P given Theorem A]: if K1 fails then K1(S) fails for every `S`, and `D_q -> infinity`, two-sided and on the larger side, along **every** infinite family, primes included. (If the spread were bounded along an infinite subfamily, K1 would hold along it, hence everywhere.)
- The converse direction is false in general: K1(S) does not imply bounded spread along `S` (squares, given K1 there; 2.5 Remark).

**Remark K0 (growth; one direction only).** If for some `eta > 0` there are bounded asymptotic minus-rows with `liminf v_q(0) >= 1 - eta` and bulk norm at most `b_eta`, then by Proposition F3 `limsup_q E_N <= 16 b_eta^2 + 8 N eta` for every `N`. So if such rows exist for every `eta > 0`, the fixed-depth energy grows sublinearly in `N`; K1 is the case where the supremum of the root value over bounded asymptotic rows, which is at most one by Proposition F3, is attained. The converse (sublinear growth gives rows of root near one) is not proved: the rows read off the orbit have defect of order `sqrt(E_N/N)`, which is small in `N` but not in `q`.

### 2.7 The dispatcher's remarks on the form of a fixed point [P]

Let `w_q` be bounded asymptotic fixed points along `S`, `Y = sqrt n w_q`, `e = T w - w`. From `w = K phi(w) - 2e` and `K e_0 = x/sqrt n`:

    Y = sqrt(w(0)^2 + 4) x + h - 2 sqrt n e,        h := K( |Y| 1_{k != 0} ).

Then, as `q -> infinity` in `S`: `<h, 1> = 0` exactly; `<h, x>_n = -n^(-1/2) mean|Y| -> 0` (because `K x = sqrt n e_0 - n^(-1/2) 1`); `mean |Y| -> 2` (because `m(w) -> 1`); `mean(x |Y|) -> 0` and `sqrt(w(0)^2+4) -> 2` (because `w(0) -> 0`, Theorem F4, and the root coordinate of the fixed point equation reads `w(0) = mean(x |Y|) + O(1/n) - 2 e(0)`); so

    ||Y - (2x + h)||_{2,n} -> 0,        ||Y||_{2,n}^2 - 4 - ||h||_{2,n}^2 -> 0.

**The remarks are verified in this asymptotic form** [P given Theorem A for `w(0) -> 0`]: `W = 2x + h` with `h` orthogonal to `1` and asymptotically to `x`, `E|W| = 2`, `E[x|W|] = 0`, squared norm `4 + ||h||^2`. They restate the exact-optimizer identities of R219 Section 7 (`y* = (kappa + 1/kappa) y_1 + G`) with `kappa + 1/kappa` replaced by its limit 2. The sign `sigma` of the remark is the orientation.

**A better lower bound [P].** For bounded asymptotic fixed points, without Theorem A: `mean|Y| -> 2` and `<Y, x>_n = sqrt(w(0)^2+4) + o(1) >= 2 - o(1)`. Since `|Y| + Y x <= |Y| (1 + |x|)`, Cauchy-Schwarz gives `4 - o(1) <= ||Y||_{2,n} ||1 + |x| ||_{2,n}` and `||1 + |x| ||_{2,n}^2 = 2 + 2 m_q - 1/n` with `m_q = mean |x_k|`. Hence

    liminf ||w_q||^2 >= liminf 8/(1 + m_q),        in particular  liminf_q D_q^2 >= liminf_q 8/(1 + m_q)

over all prime powers (exact fixed points of bounded norm are asymptotic fixed points; if `D_q` is unbounded there is nothing to prove). With the arcsine law [R], `m_q -> 2 sqrt 2/pi = 0.90032` and the bound is `4.2098`; with `m_q <= 1` alone it is the recorded `4 - o(1)`. The same bound holds for `B(S)` and for `sup_N limsup E_N` (apply it to `w_q = z_{N(q)}` from the proof of Theorem F4 when K1(S) holds; otherwise both are infinite). Measured: 5.657.

## 3. Existence of the limits

**What the package gives.** R335 Theorem A approximates `Y_t = sqrt n z_t` in normalized l2 by a real negative expression `B_t` of complexity bounded in `q`. So `||z_N||^2` is, up to `o(1)`, the normalized mean of `B_N^2`, and `g_N` is, up to `o(1)`, half the normalized mean of `|B_N|`, which by (I1) and Weierstrass is a limit of means of fixed even polynomials in `B_N`. Both are **even** statistics. The package controls: (I0) the identity for `x`; (I1) pointwise bounds; (I2) means of **odd** polynomials, which are `O(q^(-1/2))`; (I3) closure under `K` applied to even polynomials. None of the four statements says that the mean of an even polynomial converges.

**Decision.** From the package as recorded in `research/parallel-fixed-width-13.md` Section 2 and R335 3.1, the existence of `lim_q ||z_N||^2`, `lim_q g_N`, `lim_q E_N` for `N >= 3` is **not derivable**. What is available is boundedness (I1), hence compactness: every infinite family has a subfamily along which all these limits exist for all `N` (diagonal argument over countably many statistics). All statements of this note are therefore given with limsup and liminf, and Theorem F4 does not need the limits.

**The extra input (E).** *For every fixed even real polynomial `P` and every real negative expression `B` of fixed shape (fixed words and coefficients), the normalized mean of `P(B)` converges as `q -> infinity` through all prime powers `q = 1 mod 4`, to a limit independent of the characteristic.* By (I1) the means are Lipschitz in the coefficients, so coefficients converging with `q` (such as `sqrt(a_t^2+4) -> 2`) are covered. (E) implies (F).

Why it is a genuine extra input, in the language of pass 13 [R, my reading; the sources were not reread]: the mean of a monomial in the fields `A(M)` is, up to `O(q^(-1/2))`, the Frobenius trace on the stalk at 1 of a convolution word, that is the sum of the Frobenius eigenvalues on its punctual (geometric unit) summands. For an odd word there are none; this is (I2). For an even word there may be some, each of absolute value one, so the mean is bounded but need not converge. Sufficient for (E): **(E1)** the multiplicity of the geometric unit in each fixed even word is independent of `q` and of the characteristic for `q` large (monodromy groups can be smaller in small characteristic relative to the complexity; this is where a dependence on the characteristic could enter); **(E2)** Frobenius acts trivially, or at least with eigenvalues converging in `q`, on that multiplicity space (a sign or root of unity depending on a residue class of `q` would give different limits along different families and would break (F) without breaking boundedness).

On record toward (E) [R, not rechecked]: the arcsine law of `x` (pass 13 Section 5), which is (E) for polynomials in `x` alone; the symplectic sign and Lie-irreducibility of the level-one fields `K T_m(x)` (`research/mellin.md`); the "field-first law of the first two activations" (`research/terminal-step-66.md`, via the ledger). No statement giving the joint law of `x` and the fields `K T_{2j}(x)` over all prime powers was found.

**Depths 1 and 2 [P given the arcsine law R].** `Y_1 = x` and `Y_2 = (3x + K|x|)/2 + o(1)`, so `||z_1||^2 -> 1`, `g_1 -> mean|x|/2 = sqrt 2/pi = 0.45016`, `E_2 -> 4 - 4/pi^2 = 3.59472`, `||z_2||^2 -> (10 - 8/pi^2)/4 = 2.29736` (using `||K|x| ||^2 = 1 - (mean|x|)^2` and `<x, K|x|>_n -> 0`). The data agree: 3.5940 and 2.2968 at `q` near `10^7`. Depth 3 already needs the joint law of `x` and `K|x|`, that is of `x` and the fields `K T_{2j}(x)`: level-one even statistics.

**Characteristic [N].** Primes, `p^2` (before the subfield departure), `101^3`, `13^5`, `5^7`, `5^9` agree at fixed depth within the scatter of primes of the same size (1.1). No dependence on the characteristic is visible to depth 64. This is a finite reading; it is not evidence for (E1) at fixed complexity as `q` grows in a fixed small characteristic beyond what was computed.

## 4. The decision

### 4.1 Status

K1 is not proved and not refuted. By Theorem F4 and Proposition F5 it is equivalent [P given Theorem A] to (M), which is a statement about the `(-1)`-eigenspace of `K` and the single vector `x`. I found no construction of `h_q` and no obstruction.

### 4.2 Proposition T: the frame alone does not give K1 [P]

**Model.** Let `H_b = L^2([0, pi], d theta/pi)` with the orthonormal basis `c_0 = 1`, `c_m = sqrt 2 cos(m theta)`, and `H = H_b + R e` with `e` a unit vector orthogonal to `H_b` (the root). Put `x = c_1`, `J` the projection on `c_0`, and define `K` by

    K c_0 = 0,    K c_1 = e,    K e = c_1,    K c_{2j} = c_{2j+1},    K c_{2j+1} = c_{2j}    (j >= 1).

`T(a e + Y) = (a e + Y + K( sqrt(a^2+4) e + |Y| ))/2`, `m = E|Y|/2`, cold orbit from 0.

**Proposition T.** *(i) `K` is symmetric, `K 1 = 0`, `K^2 = I - J`, `K e = x`, and `x` has the arcsine law of `sqrt 2 cos theta`. All of 2.1 to 2.4 hold for `T`. (ii) The reflection `R f(theta) = f(pi - theta)`, `R e = e`, anticommutes with `K`; along the cold orbit the bulk part is `R`-odd and the root is identically zero. So the conclusion of Theorem A holds exactly, and all odd statistics vanish exactly. (iii) `T` has no fixed point in `H`. (iv) The cold orbit is unbounded: `sup_N ||z_N|| = infinity`, hence `sup_N E_N = infinity`. (v) Every exact minus-cone or plus-cone element of `H` with mean one has root coefficient at most `1/sqrt 2`, attained by the basic rows `1 -+ cos theta`.*

*Proof.* (i) is immediate; the proofs of Section 2 use only the inner product, the three algebraic relations and the coordinatewise Lipschitz property of `phi`. (ii) `R c_m = (-1)^m c_m`, so `R K = -K R` on every basis vector. If the bulk part of `z_t` is odd and the root zero, then `phi_t` is `R`-invariant, `K phi_t` is `R`-odd, so its `e`-component vanishes and its bulk part is odd. (v) An element `A` with `P_- A = 0` and mean one is `1 + f` with `K f = f`, so `f = alpha (e + c_1) + sum_{j>=1} beta_j (c_{2j} + c_{2j+1})` with `sum beta_j^2 < infinity`, root coefficient `alpha`, and bulk part

    1 + alpha sqrt 2 cos theta + cos(theta/2) G(theta),        G = 2 sqrt 2 sum_j beta_j cos((2j + 1/2) theta).

The functions `cos((2j + 1/2) theta)`, `j >= 1`, are orthogonal on `[0, pi]`, so `G` is in `L^2`. If `alpha > 1/sqrt 2`, then `1 + alpha sqrt 2 cos theta <= -c < 0` near `theta = pi`, and nonnegativity forces `G >= c/cos(theta/2)` there, which is not square integrable. So `alpha <= 1/sqrt 2`. On the minus side the bulk part is `1 - alpha sqrt 2 cos theta + sin(theta/2) G'(theta)` with `G'` in `L^2`, and the same argument at `theta = 0` gives `alpha <= 1/sqrt 2`. (iii) At a fixed point `P_- A_+ = 0 = P_+ A_-` by 2.1 (d), `m = 1` by 2.1 (e), and the root coefficients are `exp(gamma)` and `exp(-gamma)`. By (v) both are at most `1/sqrt 2`; their product is one. Contradiction. (iv) A nonexpansive map of a Hilbert space with a bounded orbit has a fixed point (the asymptotic center of the orbit is unique and is fixed). QED

**Numerics [N].** On midpoint grids of 4096 and 65536 points (cosine transform) the toy energy is `E_N = 2.0000, 3.5947, 5.7787, 9.1605, 15.216, 26.823, 49.482, 94.163, 182.84, 359.47, 712.00, 1416.3, 2824.2` at `N = 1, 2, 4, ..., 4096` (the two grids agree to four digits up to `N = 512`); `g_N -> 0.810`, the slope of `E_N` is about 0.69 per step, and the sup norm grows like `0.6 N`. The first two values are those of the fields (3.59472 at depth 2); at `N = 4` the toy has 5.779 against 5.389. The growth is linear [N]; unboundedness is [P].

**What this eliminates.** The toy has: the reflection structure, `K x = e`, the arcsine law, exact parity (root identically zero, all odd means zero), firm nonexpansiveness, the energy and drift identities, and both propositions F2 and F3. Its L2 theta value is `1/sqrt 2` on both sides (the product identity fails in `L^2`), there is no row of root one, and K1 fails. Therefore:

- no proof of K1 can use only these properties; in particular route (i) (a fixed point of the limit map from general principles) and route (ii) (a Lyapunov or monotonicity argument on the recurrence) cannot succeed without quantitative information on even statistics;
- the distinguishing input is the joint behaviour of `x` and the fields `K T_{2j}(x)`: in the toy `K T_{2j}(x)` is the function `T_{2j+1}(x)` of `x` (up to normalization), while in the fields these are new (symplectic, Lie-irreducible [R]) fields outside the algebra of `x`;
- the selector's sentence that K1 "contains no arithmetic" and is "decidable in the limit model" presupposes a limit model; the package provides none for even statistics (Section 3).

Scope of the elimination: the toy is a limit-space model, not a sequence of fields. It does not show that K1 is false, and it does not exclude a proof that uses the fields beyond the listed properties.

### 4.3 The routes

- **(i)** Theorem F4 (iii) is the route's criterion in finite form: K1(S) iff bounded asymptotic fixed points exist; no ultraproduct or limit space is needed. Existence is exactly (M). Not decided. General principles do not decide it (4.2).
- **(ii)** Not available (4.2). The monotone quantities at hand (`||delta_t||`, the Fejer distance to a fixed point) are the ones of the record; in the toy they are present and the energy still grows.
- **(iii)** No family with an optimal pair of bounded norm is on record. On squares every plus optimum has squared norm of order `sqrt q` [R, pass 10]; at primes the record has `D_p^2 <= 6.03` for the 1372 eligible primes to 25000 and approximate fixed points of squared norm 5.56 to 5.65 up to `10^6` [R, N]. By Theorem F4 less would suffice: bounded asymptotic rows of root one on one side along one family, plus (F) to pass to all prime powers.

### 4.4 What the numbers say, and the `4 sqrt 2` coincidence [N]

The controls are consistent with K1: at primes `E_N` is flat from `N` about 128 with value 7.41 to 7.42 (`E_512 - E_64` is 0.0134, 0.0129, 0.0138 at `q = 10001881, 4042501, 1008001`), the extrapolated `E_64` is `7.4133 +- 0.0007`, and squares and odd prime powers approach the same fixed-depth values. If the trend continues, `sup_N lim_q E_N` is about 7.43 and the limiting cumulative deficit `sum_t (1 - g_t^2)` about 3.71. This is a finite reading and proves nothing about the limit.

`4 sqrt 2 = 5.656854`. Runs of this note: `||z_64||^2` extrapolates to `5.65697 +- 0.00060`; the drift from depth 64 to depth 512 within one prime is `+0.0009` (10001881), `+0.0004` (4042501), `+0.0012` (1008001). So the fixed-depth limit of `||z_N||^2` at large `N` is read as `5.6578`, with an uncertainty of about `0.002` from the depth drift, the fit model and the group scatter. `4 sqrt 2` lies inside. **The coincidence survives at a resolution of about `2 * 10^-3` (3.5 parts in `10^4`)**, and equivalently the asymptotic rows have squared bulk norm near `2 sqrt 2 = 2.8284` (measured 2.8272, 2.8260, 2.8251 at `q = 10001881, 4042501, 1008001`, `N = 512`). It is **not explained**: the limit model gives `||Y||^2 = 4 + ||h||^2` (2.7) and nothing here determines `||h||^2`; the value `4 sqrt 2` would mean `||h||^2 = 4 (sqrt 2 - 1)`. I do not assert it.

The competing value on record, the Gaussian closure `5.648795` of R219 Section 7 (`h` Gaussian of variance 1.648795 independent of `x`, fixed by `E|2x + h| = 2`; recomputed here), is **disfavored**: it lies 0.0066 below the raw group mean at `4 * 10^7` (standard error 0.0008), with the finite-size trend still upward, and 0.008 below the fitted intercept. R219 could not separate the two values; these runs do.

## 5. Novelty

Searched: `research/ledger.md` by the keywords K1, summab, limit model, limit recursion, cumulative deficit, mass deficit, bounded orbit, asymptotic fixed, approximate fixed, Fejer, nonexpansive, endpoint energy, Browder, state evolution; passes 9 to 15; the R219 and R220 proof notes, census and audits; `research/uniform-fixed-depth.md`; row C5 and the filters of `research/claude-route-status-audit-332.md`. A keyword search is not a proof of absence.

**K1 itself.** The statement "field limit first, then boundedness in the depth" was not found outside `research/claude-fable-route-selection-2026-12-08.md` (section 4) and its unaudited reading. The ledger has no hit for K1; "limit model" and "limit recursion" occur only in the selector notes and in `research/scalar-seed-25.md` in another sense.

**Restatements of the record.**
- The identity for `E_N`: R335 (2.1).
- The two-point identity, Fejer monotonicity and "bounded spread bounds the orbit energy": R219 Theorem 5.1 (`||z_t|| <= 2D`, `sum ||delta_t||^2 <= D^2`, `sum (1 - g_t^2) <= 5 D^2/2`) and its remark `D_p <= sup_t ||z_t|| <= 2 D_p` at fixed `p`. Here the constant is improved to `E_N <= 4 D^2`, and the statement is read as an exchange of limits.
- "An approximate fixed point bounds the orbit": the R219 variant `||z_t|| <= 2 ||z'|| + t ||F(z') - z'||`; (iii) implies (i) of Theorem F4 is its field-limit form.
- The form `2x + h` of a fixed point, the value 5.6488 and the remark on `4 sqrt 2`: R219 Section 7 and `research/gpt-isolated-audit-219.md`.
- The one-sided criterion (bounded endpoint energy on the larger side suffices): pass 9, in the quadratic-path language, and R335 B4. The analog of K1 on that path (`sup_r limsup_q` of the path energy) was not found stated.
- Unboundedness on squares: R219 Section 6 and pass 10 [R]; the R335 remark on depth `sqrt q`.

**Checked claims of the selector and of the first reading.** "(BS) gives `sum (1 - g_t^2) <= 5 D^2/2`": correct, improvable to `2 D^2`. "`D_p^2 <= sup_N 2 sum (1 - g_t^2)`": correct (2.2). "The deficit has a field-general limit `m_t` by the same fixed-depth machinery": **not available** from the package (Section 3); it needs (E). "A failure of K1 makes `D_p^2` grow": needs (F) (2.6). "The test contains no arithmetic": not correct in the sense of 4.2. The numbers of the first reading reproduce: cumulative deficit about 3.71 at primes, and the growth rate `(sqrt 2 - 1)^2 t/r` on squares, which is now an exact identity (Lemma 1.1).

**New here, to my knowledge.** Theorem F4 (K1 iff bounded asymptotic fixed points iff bounded asymptotic rows of root one on one side); Proposition F2 (the endpoint norm alone, constant 2, by a Cesaro argument); Proposition F3 (one-sided energy bound from one approximate row, hence the larger side suffices with `16 C`); the product inequality 2.1 (e); Proposition F5, the closed form (M) of the missing step; Lemma 1.1 with the exact location and size of the departure on squares; Proposition T; the lower bound `8/(1 + mean|x|)`; the multi-prime extrapolation that separates the Gaussian closure value from the data; the observation that K1 does not distinguish squares from primes.

## 6. Scope and what was not checked

- **Field-general.** Every proved statement holds for all prime powers `q = 1 mod 4` and both orientations, or for an arbitrary infinite set `S` of them; 2.1 to 2.4 hold for every reflection frame. No statement about primes alone is attacked. Lemma 1.1 is about squares by nature. Nothing is claimed uniformly in `q` at growing depth.
- **Inputs.** Theorem A is used with the status it has in R335 (agent proof of the transfer, R197-reviewed inputs, audited once at agent level). Katz and Rojas-Leon were not reread. The product identity, `D^2 = D_+^2 + D_-^2`, the arcsine law and the statements quoted from passes 9, 10, 13, R219, R220 and `research/mellin.md` are [R] and were not rederived. The description of even means in Section 3 is my reading of pass 13, not a checked statement about the sheaves.
- **Numerics.** Binary64, no interval arithmetic. Group primes were chosen with 13-smooth `(p-1)/2`; only two primes without that property were run as a control. The fit model `q^(-1/2)` is assumed. The `4 * 10^7` group has three primes. Deep runs stop at 512 above `1.1 * 10^6`. The toy numerics are a discretization of the model of Proposition T; its linear growth is a reading.
- **Not done.** No construction or obstruction for (M). No proof of (E) or (F). No statement on whether bounded smaller-side spread implies K1. No converse in Remark K0. The ledger was searched by keyword only.

## 7. Replay

    .venv/bin/python -B research/paley-336-k1-limit-energy-check.py | cmp - research/paley-336-k1-limit-energy-check.jsonl

About seven minutes on the authoring machine (6 min 48 s for the saved run; a second run took 6 min 56 s and was byte-identical), peak memory about 2 GB; Python 3.12.11, numpy 2.3.5, scipy 1.16.3 from the repository `.venv`. The script writes to stdout only, 48 JSON lines. Byte-identical replay depends on the FFT build; on another machine compare the printed nine significant digits rather than bytes.

- `research/paley-336-k1-limit-energy-check.py`: SHA-256 `3cac00647dbcbbf6f7d5ec02332f288a92ab473c67dec7730cfe7ebf553017ea`
- `research/paley-336-k1-limit-energy-check.jsonl`: SHA-256 `a54bbb3bbb5d662d5fbb1e2ff32b52a3be8619fae613cf872a2edbd3aa5abe96`

Record kinds: `constants`, `frame` (2.1 to 2.4), `toy` (4.2), `orbit` and `mirror` (1.1, 1.4, 2.5 Remark), `regime` (1.3), `group` and `fit` (1.2, 1.5).

## Verdict

**Partial result with an exact missing step. K1 is neither proved nor refuted.**

Proved [P; the row statements given Theorem A]: K1 along a family is equivalent to boundedness in the depth of `limsup_q ||z_N||^2` alone (constant 2), to the existence of bounded asymptotic fixed points, and to the existence of bounded asymptotic cone rows of root value one on one side, either side. Bounded two-sided spread implies K1 along the same family with constant `4 D^2`, bounded larger-side spread with constant `16 C`. K1 is bounded spread with the limits in `q` and in `N` exchanged.

The missing step: (M) of 2.6, for all large prime powers `q = 1 mod 4`: vectors `h_q`, bounded in normalized l2, with `||K h_q + h_q||_{2,n} -> 0`, `liminf h_q(0)/sqrt n >= 0` and `||(1 - x + h_q)_-||_{2,n} -> 0` off the root; or a proof that none exist. A secondary missing input is (E) of Section 3 (convergence of even statistics), needed for the limits to exist and for conclusions to pass from one family to another.

Not a consequence of the frame: in the toy model of 4.2 every structural property used in the record holds and the energy is unbounded. Finite controls are consistent with K1 at the level 7.41 to 7.43 and do not prove it.

A caution for route selection: K1, if true, holds on squares as well, where bounded spread fails. Proving K1 would remove one way the bounded-spread route could die; it would not by itself advance the prime-specific step.

## Report in three lines

1. **Proved or refuted.** Neither for K1 itself. Proved: K1 iff `sup_N limsup_q ||z_N||^2 < infinity` iff bounded asymptotic fixed points iff a bounded asymptotic cone row of root one on one side (Theorem F4, given Theorem A); bounded spread implies K1 with constant `4 D^2` (two-sided) or `16 C` (larger side); exact subfield identity on squares (Lemma 1.1); `liminf D_q^2 >= 4.2098`.
2. **Eliminated.** Any proof of K1 from the frame alone (toy model, Proposition T: same structure, arcsine law and parity, unbounded energy); existence of the fixed-depth limits from the R197 package (even statistics are not controlled); the inference "K1 fails, so `D_p` grows at primes" without family independence; a uniform sup-norm bound at fixed depth; the Gaussian closure value 5.6488 (the data sit at `5.657 +- 0.002`, compatible with `4 sqrt 2`, unexplained).
3. **Next single question.** Does the joint law over frequencies of `(x, K T_2(x), ..., K T_{2d}(x))` converge as `q -> infinity` through all prime powers `q = 1 mod 4`, to a limit independent of the family, and what is it? This is the first case of (E), the first place where the fields differ from the toy model, and the input any construction of the rows in (M) must start from (first target: a bounded asymptotic row of root value above `1/sqrt 2`).
