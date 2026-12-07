# Round 311 screen: one-sided cold energy on ordinary and reversed controls

Status: INTERIM, NOT COMPLETE. The session reached its usage limit on 2026-12-05 at about 20:16 CST while runs were still in progress. Everything below is what was finished by then. The verdict at the end is provisional and says which rows are missing.

Author: a Claude Fable 5.2 research session (numerical screen of round 311). Agent report of binary64 diagnostics. Not an acceptance, not a coordinator record, not a proof. Every modified symbol is an artificial reflection, not the Paley operator of any field.

## Setup and checks

- q = 1 mod 4 an odd prime power, n = (q-1)/2, s(j) = chi_q(1 - g^(2j)), s(0) = 0, K the Fourier multiplier with symbol s. Cold orbit x_0 = 0, x_(t+1) = (x_t + K phi_t)/2, phi_t(0) = sqrt(4 + x_t(0)^2), phi_t(i) = |x_t(i)| otherwise, T = ceil(n^(1/3)), b = 4T. E_b = ||x_b||^2; N_b and P_b are the squared counting norms over i != 0 of the negative and positive parts of x_b.
- Script: `research/paley-311-one-sided-controls-screen.py`. Its own symbol constructions were checked by `selfcheck`: zero mismatches against Euler's criterion at p = 13, 29, 101, 173, 10009; equality with the repository square-field construction at r = 7, 11, 103; symbol sum -1; flatness sqrt(n) max|K e_0| = sqrt(q/n) to 1e-9; dense-matrix K symmetric, K1 = 0, K^2 = I - J and dense orbit equal to the FFT orbit to 5e-16.
- The reversed orbit is exactly the negative of the ordinary orbit, because phi is even: if x follows -K then -x follows +K. So N_b of a reversed operator equals P_b of the ordinary one, bit for bit in the rows below. Reversed rows carry no independent information.
- Cost of a modified symbol = number of symmetric frequency pairs whose sign differs from the genuine symbol.
- While reading the coordinator record `coordination/round-310.json` for the scope, the question text of the other round-311 call was visible in the same record. The other mission file was not opened and nothing was coordinated.

## Part 1: table

Genuine primes and squares. Genuine primes at n about 5e6 are the genuine rows of the planted table (ordinary side only; the reversed side is the exact mirror).

| Operator | n | T | E_b | N_b | P_b | N_b/sqrt(T) | P_b/sqrt(T) | d | m | d/sqrt(n) | comb mean x m |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 103^2 ordinary | 5304 | 18 | 12.722 | 2.434 | 10.274 | 0.574 | 2.422 | 102 | 52 | 1.401 | 21.63 |
| 103^2 reversed | 5304 | 18 | 12.722 | 10.274 | 2.434 | 2.422 | 0.574 | 102 | 52 | 1.401 | -21.63 |
| 317^2 ordinary | 50244 | 37 | 16.580 | 2.581 | 13.994 | 0.424 | 2.301 | 316 | 159 | 1.410 | 44.21 |
| 317^2 reversed | 50244 | 37 | 16.580 | 13.994 | 2.581 | 2.301 | 0.424 | 316 | 159 | 1.410 | -44.21 |
| 1009^2 ordinary | 509040 | 80 | 22.121 | 2.674 | 19.444 | 0.299 | 2.174 | 1008 | 505 | 1.413 | 93.76 |
| 1009^2 reversed | 509040 | 80 | 22.121 | 19.444 | 2.674 | 2.174 | 0.299 | 1008 | 505 | 1.413 | -93.76 |
| p=10009 ordinary | 5004 | 18 | 5.463 | 2.736 | 2.727 | 0.645 | 0.643 |  |  |  |  |
| p=10009 reversed | 5004 | 18 | 5.463 | 2.727 | 2.736 | 0.643 | 0.645 |  |  |  |  |
| p=10037 ordinary | 5018 | 18 | 5.722 | 2.866 | 2.855 | 0.676 | 0.673 |  |  |  |  |
| p=10037 reversed | 5018 | 18 | 5.722 | 2.855 | 2.866 | 0.673 | 0.676 |  |  |  |  |
| p=10061 ordinary | 5030 | 18 | 5.476 | 2.735 | 2.742 | 0.645 | 0.646 |  |  |  |  |
| p=10061 reversed | 5030 | 18 | 5.476 | 2.742 | 2.735 | 0.646 | 0.645 |  |  |  |  |
| p=30013 ordinary | 15006 | 25 | 5.576 | 2.793 | 2.784 | 0.559 | 0.557 |  |  |  |  |
| p=30013 reversed | 15006 | 25 | 5.576 | 2.784 | 2.793 | 0.557 | 0.559 |  |  |  |  |
| p=30029 ordinary | 15014 | 25 | 5.538 | 2.790 | 2.747 | 0.558 | 0.549 |  |  |  |  |
| p=30029 reversed | 15014 | 25 | 5.538 | 2.747 | 2.790 | 0.549 | 0.558 |  |  |  |  |
| p=30089 ordinary | 15044 | 25 | 5.597 | 2.802 | 2.795 | 0.560 | 0.559 |  |  |  |  |
| p=30089 reversed | 15044 | 25 | 5.597 | 2.795 | 2.802 | 0.559 | 0.560 |  |  |  |  |
| p=100049 ordinary | 50024 | 37 | 5.650 | 2.814 | 2.836 | 0.463 | 0.466 |  |  |  |  |
| p=100049 reversed | 50024 | 37 | 5.650 | 2.836 | 2.814 | 0.466 | 0.463 |  |  |  |  |
| p=100057 ordinary | 50028 | 37 | 5.612 | 2.793 | 2.819 | 0.459 | 0.463 |  |  |  |  |
| p=100057 reversed | 50028 | 37 | 5.612 | 2.819 | 2.793 | 0.463 | 0.459 |  |  |  |  |
| p=100069 ordinary | 50034 | 37 | 5.601 | 2.803 | 2.798 | 0.461 | 0.460 |  |  |  |  |
| p=100069 reversed | 50034 | 37 | 5.601 | 2.798 | 2.803 | 0.460 | 0.461 |  |  |  |  |
| p=300017 ordinary | 150008 | 54 | 5.627 | 2.812 | 2.815 | 0.383 | 0.383 |  |  |  |  |
| p=300017 reversed | 150008 | 54 | 5.627 | 2.815 | 2.812 | 0.383 | 0.383 |  |  |  |  |
| p=300073 ordinary | 150036 | 54 | 5.641 | 2.816 | 2.826 | 0.383 | 0.385 |  |  |  |  |
| p=300073 reversed | 150036 | 54 | 5.641 | 2.826 | 2.816 | 0.385 | 0.383 |  |  |  |  |
| p=300089 ordinary | 150044 | 54 | 5.628 | 2.816 | 2.812 | 0.383 | 0.383 |  |  |  |  |
| p=300089 reversed | 150044 | 54 | 5.628 | 2.812 | 2.816 | 0.383 | 0.383 |  |  |  |  |
| p=1000033 ordinary | 500016 | 80 | 5.645 | 2.821 | 2.824 | 0.315 | 0.316 |  |  |  |  |
| p=1000033 reversed | 500016 | 80 | 5.645 | 2.824 | 2.821 | 0.316 | 0.315 |  |  |  |  |
| p=1000037 ordinary | 500018 | 80 | 5.665 | 2.831 | 2.834 | 0.317 | 0.317 |  |  |  |  |
| p=1000037 reversed | 500018 | 80 | 5.665 | 2.834 | 2.831 | 0.317 | 0.317 |  |  |  |  |
| p=1000081 ordinary | 500040 | 80 | 5.642 | 2.823 | 2.819 | 0.316 | 0.315 |  |  |  |  |
| p=1000081 reversed | 500040 | 80 | 5.642 | 2.819 | 2.823 | 0.315 | 0.316 |  |  |  |  |
| p=3000017 ordinary | 1500008 | 115 | 5.655 | 2.830 | 2.825 | 0.264 | 0.263 |  |  |  |  |
| p=3000017 reversed | 1500008 | 115 | 5.655 | 2.825 | 2.830 | 0.263 | 0.264 |  |  |  |  |
| p=3000029 ordinary | 1500014 | 115 | 5.648 | 2.823 | 2.825 | 0.263 | 0.263 |  |  |  |  |
| p=3000029 reversed | 1500014 | 115 | 5.648 | 2.825 | 2.823 | 0.263 | 0.263 |  |  |  |  |
| p=3000061 ordinary | 1500030 | 115 | 5.656 | 2.827 | 2.829 | 0.264 | 0.264 |  |  |  |  |
| p=3000061 reversed | 1500030 | 115 | 5.656 | 2.829 | 2.827 | 0.264 | 0.264 |  |  |  |  |

Planted subgroups (the symbol is set to one sign on every nonzero frequency of the subgroup of order d). Rows at n about 5e6 for d/sqrt(n) = 0.7, 0.85, 1.41 were still running at the time of this save and may be missing.

| p | n | T | d | m | d/sqrt(n) | Symbol on subgroup | E_b | N_b | P_b | comb mean x m | N on comb | P on comb | changed freq. |
| ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 98597 | 49298 | 37 | 157 | 314 | 0.707 | genuine (mean +0.077) | 5.596 | 2.797 | 2.800 | 0.24 | 0.015 | 0.018 | 0 |
| 98597 | 49298 | 37 | 157 | 314 | 0.707 | planted +1 | 5.627 | 2.796 | 2.831 | 2.22 | 0.004 | 0.045 | 72 |
| 98597 | 49298 | 37 | 157 | 314 | 0.707 | planted -1 | 5.614 | 2.814 | 2.800 | -2.90 | 0.059 | 0.003 | 84 |
| 99181 | 49590 | 37 | 190 | 261 | 0.853 | genuine (mean -0.111) | 5.625 | 2.805 | 2.820 | -0.13 | 0.016 | 0.014 | 0 |
| 99181 | 49590 | 37 | 190 | 261 | 0.853 | planted +1 | 5.645 | 2.800 | 2.845 | 3.00 | 0.001 | 0.062 | 105 |
| 99181 | 49590 | 37 | 190 | 261 | 0.853 | planted -1 | 5.638 | 2.830 | 2.808 | -3.24 | 0.070 | 0.001 | 84 |
| 100801 | 50400 | 37 | 224 | 225 | 0.998 | genuine (mean -0.148) | 5.607 | 2.799 | 2.808 | -0.23 | 0.012 | 0.011 | 0 |
| 100801 | 50400 | 37 | 224 | 225 | 0.998 | planted +1 | 5.625 | 2.785 | 2.840 | 3.68 | 0.000 | 0.084 | 128 |
| 100801 | 50400 | 37 | 224 | 225 | 0.998 | planted -1 | 5.638 | 2.847 | 2.790 | -4.39 | 0.108 | 0.000 | 95 |
| 99877 | 49938 | 37 | 246 | 203 | 1.101 | genuine (mean +0.176) | 5.640 | 2.822 | 2.818 | 0.56 | 0.008 | 0.016 | 0 |
| 99877 | 49938 | 37 | 246 | 203 | 1.101 | planted +1 | 6.501 | 2.804 | 3.697 | 15.64 | 0.000 | 1.227 | 101 |
| 99877 | 49938 | 37 | 246 | 203 | 1.101 | planted -1 | 6.341 | 3.568 | 2.773 | -14.73 | 1.090 | 0.000 | 144 |
| 100769 | 50384 | 37 | 268 | 188 | 1.194 | genuine (mean +0.011) | 5.584 | 2.798 | 2.786 | 0.01 | 0.011 | 0.010 | 0 |
| 100769 | 50384 | 37 | 268 | 188 | 1.194 | planted +1 | 8.272 | 2.720 | 5.551 | 25.02 | 0.000 | 3.356 | 132 |
| 100769 | 50384 | 37 | 268 | 188 | 1.194 | planted -1 | 8.181 | 5.455 | 2.724 | -24.61 | 3.245 | 0.000 | 135 |
| 100801 | 50400 | 37 | 315 | 160 | 1.403 | genuine (mean -0.006) | 5.607 | 2.799 | 2.808 | -0.08 | 0.010 | 0.008 | 0 |
| 100801 | 50400 | 37 | 315 | 160 | 1.403 | planted +1 | 15.476 | 2.596 | 12.872 | 42.15 | 0.000 | 11.138 | 158 |
| 100801 | 50400 | 37 | 315 | 160 | 1.403 | planted -1 | 15.343 | 12.742 | 2.592 | -41.92 | 11.012 | 0.000 | 156 |
| 100129 | 50064 | 37 | 447 | 112 | 1.998 | genuine (mean +0.103) | 5.658 | 2.842 | 2.816 | 0.15 | 0.006 | 0.007 | 0 |
| 100129 | 50064 | 37 | 447 | 112 | 1.998 | planted +1 | 44.468 | 2.107 | 42.259 | 68.07 | 0.000 | 41.353 | 200 |
| 100129 | 50064 | 37 | 447 | 112 | 1.998 | planted -1 | 44.363 | 42.179 | 2.081 | -68.00 | 41.269 | 0.000 | 246 |
| 995941 | 497970 | 80 | 495 | 1006 | 0.701 | genuine (mean +0.061) | 5.645 | 2.822 | 2.823 | 0.01 | 0.006 | 0.006 | 0 |
| 995941 | 497970 | 80 | 495 | 1006 | 0.701 | planted +1 | 5.650 | 2.818 | 2.832 | 2.79 | 0.001 | 0.019 | 232 |
| 995941 | 497970 | 80 | 495 | 1006 | 0.701 | planted -1 | 5.652 | 2.831 | 2.821 | -2.88 | 0.019 | 0.001 | 262 |
| 1004873 | 502436 | 80 | 601 | 836 | 0.848 | genuine (mean -0.053) | 5.653 | 2.828 | 2.825 | -0.17 | 0.005 | 0.004 | 0 |
| 1004873 | 502436 | 80 | 601 | 836 | 0.848 | planted +1 | 5.658 | 2.823 | 2.835 | 3.11 | 0.000 | 0.020 | 316 |
| 1004873 | 502436 | 80 | 601 | 836 | 0.848 | planted -1 | 5.658 | 2.833 | 2.825 | -2.93 | 0.019 | 0.000 | 284 |
| 1006769 | 503384 | 80 | 707 | 712 | 0.996 | genuine (mean -0.020) | 5.652 | 2.830 | 2.821 | -0.01 | 0.004 | 0.004 | 0 |
| 1006769 | 503384 | 80 | 707 | 712 | 0.996 | planted +1 | 5.673 | 2.826 | 2.846 | 5.52 | 0.000 | 0.051 | 360 |
| 1006769 | 503384 | 80 | 707 | 712 | 0.996 | planted -1 | 5.663 | 2.844 | 2.819 | -4.61 | 0.038 | 0.000 | 346 |
| 1003621 | 501810 | 80 | 778 | 645 | 1.098 | genuine (mean -0.079) | 5.647 | 2.823 | 2.824 | -0.13 | 0.004 | 0.004 | 0 |
| 1003621 | 501810 | 80 | 778 | 645 | 1.098 | planted +1 | 6.845 | 2.812 | 4.033 | 30.38 | 0.000 | 1.439 | 419 |
| 1003621 | 501810 | 80 | 778 | 645 | 1.098 | planted -1 | 6.866 | 4.055 | 2.811 | -30.66 | 1.466 | 0.000 | 358 |
| 1001821 | 500910 | 80 | 849 | 590 | 1.200 | genuine (mean +0.000) | 5.636 | 2.821 | 2.816 | 0.08 | 0.004 | 0.004 | 0 |
| 1001821 | 500910 | 80 | 849 | 590 | 1.200 | planted +1 | 10.162 | 2.775 | 7.386 | 54.31 | 0.000 | 5.009 | 424 |
| 1001821 | 500910 | 80 | 849 | 590 | 1.200 | planted -1 | 10.170 | 7.396 | 2.773 | -54.34 | 5.015 | 0.000 | 424 |
| 997001 | 498500 | 80 | 997 | 500 | 1.412 | genuine (mean +0.016) | 5.647 | 2.827 | 2.821 | -0.09 | 0.003 | 0.003 | 0 |
| 997001 | 498500 | 80 | 997 | 500 | 1.412 | planted +1 | 22.001 | 2.677 | 19.320 | 92.98 | 0.000 | 17.306 | 490 |
| 997001 | 498500 | 80 | 997 | 500 | 1.412 | planted -1 | 21.950 | 19.274 | 2.672 | -92.84 | 17.255 | 0.000 | 506 |
| 1006769 | 503384 | 80 | 1414 | 356 | 1.993 | genuine (mean -0.025) | 5.652 | 2.830 | 2.821 | -0.06 | 0.002 | 0.002 | 0 |
| 1006769 | 503384 | 80 | 1414 | 356 | 1.993 | planted +1 | 68.026 | 2.291 | 65.688 | 151.35 | 0.000 | 64.342 | 724 |
| 1006769 | 503384 | 80 | 1414 | 356 | 1.993 | planted -1 | 67.901 | 65.565 | 2.289 | -151.20 | 64.217 | 0.000 | 689 |
| 9990961 | 4995480 | 171 | 1565 | 3192 | 0.700 | genuine (mean +0.015) | 5.655 | 2.826 | 2.829 | 0.03 | 0.002 | 0.002 | 0 |
| 9990961 | 4995480 | 171 | 1565 | 3192 | 0.700 | planted +1 | 5.657 | 2.826 | 2.831 | 2.69 | 0.000 | 0.006 | 770 |
| 9990961 | 4995480 | 171 | 1565 | 3192 | 0.700 | planted -1 | 5.657 | 2.829 | 2.828 | -2.68 | 0.006 | 0.000 | 794 |
| 10035169 | 5017584 | 172 | 2236 | 2244 | 0.998 | genuine (mean -0.029) | 5.654 | 2.827 | 2.827 | -0.07 | 0.001 | 0.001 | 0 |
| 10035169 | 5017584 | 172 | 2236 | 2244 | 0.998 | planted +1 | 5.660 | 2.827 | 2.833 | 4.94 | 0.000 | 0.013 | 1150 |
| 10035169 | 5017584 | 172 | 2236 | 2244 | 0.998 | planted -1 | 5.660 | 2.833 | 2.827 | -5.21 | 0.014 | 0.000 | 1085 |
| 9997441 | 4998720 | 171 | 2460 | 2032 | 1.100 | genuine (mean +0.008) | 5.656 | 2.829 | 2.827 | -0.02 | 0.001 | 0.001 | 0 |
| 9997441 | 4998720 | 171 | 2460 | 2032 | 1.100 | planted +1 | 7.533 | 2.820 | 4.713 | 64.50 | 0.000 | 2.050 | 1220 |
| 9997441 | 4998720 | 171 | 2460 | 2032 | 1.100 | planted -1 | 7.532 | 4.714 | 2.818 | -64.48 | 2.049 | 0.000 | 1239 |
| 9900421 | 4950210 | 171 | 3153 | 1570 | 1.417 | genuine (mean +0.025) | 5.655 | 2.826 | 2.828 | 0.07 | 0.001 | 0.001 | 0 |
| 10035169 | 5017584 | 172 | 4472 | 1122 | 1.996 | genuine (mean -0.013) | 5.654 | 2.827 | 2.827 | -0.06 | 0.001 | 0.001 | 0 |
| 10035169 | 5017584 | 172 | 4472 | 1122 | 1.996 | planted +1 | 102.060 | 2.441 | 99.597 | 331.37 | 0.000 | 97.866 | 2264 |
| 10035169 | 5017584 | 172 | 4472 | 1122 | 1.996 | planted -1 | 102.051 | 99.587 | 2.442 | -331.35 | 97.856 | 0.000 | 2207 |

Readings, finite and binary64 only:

- Genuine primes, 18 primes with n from 5004 to 1500030 and the genuine rows near 5e6: N_b between 2.73 and 2.87, between 2.82 and 2.83 from n = 5e5 on. N_b/sqrt(T) falls from 0.65 to 0.22.
- Ordinary squares: N_b = 2.434, 2.581, 2.674, below the genuine-prime level; the excess is in P_b (10.27, 13.99, 19.44). Reversed squares are the mirror.
- Planted +1 never raised N_b in any finished row; above d/sqrt(n) = 1 it lowers N_b (2.107 at n = 50064, 2.291 at 503384, 2.441 at 5017584 for d/sqrt(n) = 2). Planted -1 raises N_b once d/sqrt(n) exceeds 1, and the excess sits on the comb.
- Stopped at n about 5e6. One run there took 6 to 13 minutes of wall time on a loaded machine (one took 25 minutes because it was paused). Larger sizes were not run.

## Part 2: threshold study (planted -1 subgroup with random defect pairs)

Defects: after planting -1, `count` random symmetric pairs of the subgroup (rng seed given) are set back to +1. Model: the saturation model of the unreviewed round-309 note. Rows at n about 5e5 and 5e6 were still running; whatever finished is below.

n = 50064, p = 100129, T = 37, d = 447, m = 112, d/sqrt(n) = 1.998; genuine N_b = 2.842; fully coherent N_b = 42.179 (excess 39.336, model comb energy 48.784).

| defect pairs | seeds | realized mean lambda | (1-abs(lambda)) T | N_b (min to max over seeds) | excess / coherent excess | model ratio | comb mean x m | model comb mean x m |
| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 0 | none | -1.0000 | 0.00 | 42.179 | 1.000 | 1.000 | -68.00 | -73.92 |
| 1 | 311, 312, 313 | -0.9910 | 0.33 | 18.048 to 18.490 | 0.392 | 0.526 | -42.93 | -53.62 |
| 2 | 311, 312, 313 | -0.9821 | 0.66 | 11.419 to 11.511 | 0.219 | 0.297 | -32.35 | -40.27 |
| 3 | 311, 312, 313 | -0.9731 | 1.00 | 8.010 to 8.315 | 0.135 | 0.179 | -25.57 | -31.26 |
| 4 | 311, 312, 313 | -0.9641 | 1.33 | 6.060 to 6.536 | 0.089 | 0.114 | -20.94 | -25.00 |
| 6 | 311, 312, 313 | -0.9462 | 1.99 | 4.265 to 4.624 | 0.041 | 0.054 | -14.54 | -17.25 |
| 8 | 311, 312, 313 | -0.9283 | 2.65 | 3.597 to 3.757 | 0.022 | 0.030 | -10.90 | -12.87 |
| 12 | 311, 312, 313 | -0.8924 | 3.98 | 3.185 to 3.258 | 0.010 | 0.013 | -7.40 | -8.28 |
| 16 | 311, 312, 313 | -0.8565 | 5.31 | 3.027 to 3.086 | 0.005 | 0.007 | -5.62 | -5.96 |
| 24 | 311, 312, 313 | -0.7848 | 7.96 | 2.894 to 2.946 | 0.002 | 0.002 | -3.45 | -3.64 |
| 32 | 311, 312, 313 | -0.7130 | 10.62 | 2.869 to 2.895 | 0.001 | 0.001 | -2.40 | -2.48 |
| 48 | 311, 312, 313 | -0.5695 | 15.93 | 2.861 to 2.873 | 0.001 | 0.000 | -1.40 | -1.32 |
| 64 | 311, 312, 313 | -0.4260 | 21.24 | 2.858 to 2.871 | 0.001 | 0.000 | -0.88 | -0.74 |
| 96 | 311, 312, 313 | -0.1390 | 31.86 | 2.846 to 2.850 | 0.000 | 0.000 | -0.33 | -0.16 |

n = 50400, p = 100801, T = 37, d = 315, m = 160, d/sqrt(n) = 1.403; genuine N_b = 2.799; fully coherent N_b = 12.742 (excess 9.943, model comb energy 11.300).

| defect pairs | seeds | realized mean lambda | (1-abs(lambda)) T | N_b (min to max over seeds) | excess / coherent excess | model ratio | comb mean x m | model comb mean x m |
| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 0 | none | -1.0000 | 0.00 | 12.742 | 1.000 | 1.000 | -41.92 | -42.52 |
| 1 | 311, 312, 313 | -0.9873 | 0.47 | 5.681 to 6.234 | 0.311 | 0.410 | -24.05 | -27.24 |
| 2 | 311, 312, 313 | -0.9745 | 0.94 | 3.838 to 4.325 | 0.130 | 0.193 | -16.04 | -18.68 |
| 3 | 311, 312, 313 | -0.9618 | 1.41 | 3.386 to 3.587 | 0.067 | 0.103 | -11.91 | -13.63 |
| 4 | 311, 312, 313 | -0.9490 | 1.89 | 3.154 to 3.223 | 0.038 | 0.061 | -9.22 | -10.47 |
| 6 | 311, 312, 313 | -0.9236 | 2.83 | 2.952 to 2.986 | 0.017 | 0.026 | -6.52 | -6.92 |
| 8 | 311, 312, 313 | -0.8981 | 3.77 | 2.899 to 2.909 | 0.011 | 0.014 | -5.16 | -5.06 |
| 12 | 311, 312, 313 | -0.8471 | 5.66 | 2.836 to 2.841 | 0.004 | 0.006 | -3.10 | -3.18 |
| 16 | 311, 312, 313 | -0.7962 | 7.54 | 2.823 to 2.853 | 0.004 | 0.003 | -2.65 | -2.24 |
| 24 | 311, 312, 313 | -0.6943 | 11.31 | 2.816 to 2.838 | 0.003 | 0.001 | -1.82 | -1.30 |
| 32 | 311, 312, 313 | -0.5924 | 15.08 | 2.812 to 2.831 | 0.002 | 0.000 | -1.45 | -0.83 |
| 48 | 311, 312, 313 | -0.3885 | 22.62 | 2.814 to 2.832 | 0.002 | 0.000 | -0.90 | -0.37 |
| 64 | 311, 312, 313 | -0.1847 | 30.17 | 2.812 to 2.826 | 0.002 | 0.000 | -0.30 | -0.13 |
| 96 | 311, 312, 313 | +0.2229 | 28.75 | 2.807 to 2.815 | 0.001 | 0.000 | 0.43 | -0.16 |

n = 498500, p = 997001, T = 80, d = 997, m = 500, d/sqrt(n) = 1.412; genuine N_b = 2.827; fully coherent N_b = 19.274 (excess 16.447, model comb energy 17.442).

| defect pairs | seeds | realized mean lambda | (1-abs(lambda)) T | N_b (min to max over seeds) | excess / coherent excess | model ratio | comb mean x m | model comb mean x m |
| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 0 | none | -1.0000 | 0.00 | 19.274 | 1.000 | 1.000 | -92.84 | -93.39 |
| 1 | 311, 312, 313 | -0.9960 | 0.32 | 10.594 to 10.714 | 0.475 | 0.541 | -64.44 | -68.67 |
| 2 | 311, 312, 313 | -0.9920 | 0.64 | 7.051 to 7.095 | 0.258 | 0.312 | -47.90 | -52.19 |
| 3 | 311, 312, 313 | -0.9880 | 0.96 | 5.386 to 5.417 | 0.156 | 0.192 | -37.63 | -40.94 |
| 4 | 311, 312, 313 | -0.9839 | 1.29 | 4.395 to 4.501 | 0.099 | 0.125 | -30.31 | -33.04 |
| 6 | 311, 312, 313 | -0.9759 | 1.93 | 3.571 to 3.636 | 0.047 | 0.061 | -21.33 | -23.15 |
| 8 | 311, 312, 313 | -0.9679 | 2.57 | 3.226 to 3.279 | 0.026 | 0.035 | -16.15 | -17.48 |
| 12 | 311, 312, 313 | -0.9518 | 3.86 | 2.979 to 3.030 | 0.011 | 0.015 | -11.02 | -11.52 |
| 16 | 311, 312 | -0.9357 | 5.14 | 2.912 to 2.927 | 0.006 | 0.008 | -8.11 | -8.50 |

n = 503384, p = 1006769, T = 80, d = 1414, m = 356, d/sqrt(n) = 1.993; genuine N_b = 2.830; fully coherent N_b = 65.565 (excess 62.734, model comb energy 71.403).

| defect pairs | seeds | realized mean lambda | (1-abs(lambda)) T | N_b (min to max over seeds) | excess / coherent excess | model ratio | comb mean x m | model comb mean x m |
| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 0 | none | -1.0000 | 0.00 | 65.565 | 1.000 | 1.000 | -151.20 | -159.44 |
| 1 | 311, 312, 313 | -0.9972 | 0.23 | 37.378 to 37.606 | 0.552 | 0.644 | -112.55 | -127.92 |
| 2 | 311, 312, 313 | -0.9943 | 0.45 | 24.982 to 25.081 | 0.354 | 0.428 | -90.24 | -104.36 |
| 3 | 311, 312, 313 | -0.9915 | 0.68 | 17.895 to 18.092 | 0.242 | 0.295 | -74.74 | -86.53 |
| 4 | 311, 312, 313 | -0.9887 | 0.91 | 13.343 to 13.694 | 0.171 | 0.209 | -63.08 | -72.86 |
| 6 | 311, 312, 313 | -0.9830 | 1.36 | 8.326 to 8.882 | 0.093 | 0.114 | -46.83 | -53.91 |
| 8 | 311, 312, 313 | -0.9774 | 1.81 | 6.326 to 6.471 | 0.057 | 0.069 | -36.76 | -41.88 |
| 12 | 311, 312, 313 | -0.9660 | 2.72 | 4.423 to 4.593 | 0.027 | 0.031 | -25.64 | -28.22 |
| 16 | 311, 312, 313 | -0.9561 | 3.51 | 3.810 to 3.897 | 0.016 | 0.019 | -20.12 | -21.70 |
| 24 | 311, 312, 313 | -0.9321 | 5.44 | 3.239 to 3.256 | 0.007 | 0.007 | -13.21 | -13.67 |
| 32 | 311, 312, 313 | -0.9094 | 7.25 | 3.040 to 3.046 | 0.003 | 0.004 | -9.67 | -10.00 |
| 48 | 311 | -0.8641 | 10.87 | 2.911 | 0.001 | 0.002 | -6.23 | -6.34 |

Reading at n about 5e4: one defect pair, (1-|lambda|)T = 0.33 to 0.47, already removes 60 to 70 percent of the excess; the excess is below 0.05 once (1-|lambda|)T exceeds about 6. The model has the right shape and overestimates the comb energy by 25 to 50 percent in the first rows. Whether the threshold is the same in units of (1-|lambda|)T at the larger sizes is NOT yet established.

## Part 3: search

Rule (mode exhaustive / screened): state = genuine symbol with a set F of flipped pairs. One step evaluates N_b by a full cold orbit for each candidate (current symbol with one more pair flipped) and adds the candidate with the largest N_b, also when N_b decreases; ties to the smallest h. Candidates are all pairs not in F (exhaustive) or the `top` pairs with the largest first-order gain -2 s(h) dN_b/ds(h) from the adjoint orbit (screened). The adjoint gradient was checked against central differences (agreement to 7 digits). Mode batch: each round flips at once the `batch` pairs with the largest first-order gain and evaluates one orbit.

(table not generated: KeyError: 1)

Equal-cost comparison. "Greedy" is the screened path at the same number of flipped pairs.

| n | T | d | d/sqrt(n) | cost (pairs) | planted -1 N_b | interval -1 N_b (L) | random flips N_b (3 seeds) | greedy N_b at this budget |
| ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: |
| 6300 | 19 | 75 | 0.94 | 18 | 2.858 | 2.819 (29) | 2.773 to 2.849 | 3.176 |
| 6300 | 19 | 84 | 1.06 | 24 | 2.971 | 2.856 (43) | 2.750 to 2.827 | 3.200 |
| 6300 | 19 | 90 | 1.13 | 23 | 3.642 | 2.860 (42) | 2.758 to 2.843 | 3.195 |
| 6300 | 19 | 100 | 1.26 | 30 | 5.477 | 2.968 (60) | 2.798 to 2.833 | 3.252 |
| 6300 | 19 | 105 | 1.32 | 30 | 7.068 | 2.968 (60) | 2.798 to 2.833 | 3.252 |
| 6300 | 19 | 126 | 1.59 | 26 | 15.064 | 2.862 (54) | 2.783 to 2.833 | 3.212 |
| 6300 | 19 | 140 | 1.76 | 37 | 20.567 | 3.900 (72) | 2.795 to 2.806 | 3.289 |
| 6300 | 19 | 150 | 1.89 | 32 | 25.038 | 3.014 (62) | 2.785 to 2.838 | 3.264 |
| 6300 | 19 | 175 | 2.20 | 52 | 33.755 | 15.504 (105) | 2.807 to 2.909 | 3.352 |
| 6300 | 19 | 180 | 2.27 | 46 | 36.093 | 9.099 (85) | 2.827 to 2.852 | 3.329 |
| 15120 | 25 | 112 | 0.91 | 29 | 2.811 | 2.866 (62) | 2.809 to 2.820 | 3.011 |
| 15120 | 25 | 120 | 0.98 | 29 | 2.827 | 2.866 (62) | 2.809 to 2.820 | 3.011 |
| 15120 | 25 | 126 | 1.02 | 36 | 2.871 | 2.897 (71) | 2.791 to 2.840 | 3.039 |
| 15120 | 25 | 135 | 1.10 | 40 | 3.363 | 2.917 (80) | 2.791 to 2.856 | 3.048 |
| 15120 | 25 | 140 | 1.14 | 36 | 3.911 | 2.897 (71) | 2.791 to 2.840 | 3.039 |
| 15120 | 25 | 144 | 1.17 | 32 | 4.523 | 2.853 (67) | 2.817 to 2.830 | 3.027 |
| 15120 | 25 | 168 | 1.37 | 39 | 9.558 | 2.886 (77) | 2.793 to 2.844 | 3.046 |
| 15120 | 25 | 180 | 1.46 | 41 | 13.033 | 2.937 (81) | 2.793 to 2.804 | 3.053 |
| 15120 | 25 | 189 | 1.54 | 49 | 15.355 | 3.673 (101) | 2.805 to 2.865 | 3.065 |
| 15120 | 25 | 210 | 1.71 | 53 | 21.965 | 4.149 (108) | 2.823 to 2.838 | 3.075 |
| 15120 | 25 | 216 | 1.76 | 50 | 23.771 | 3.720 (103) | 2.797 to 2.826 | 3.065 |
| 15120 | 25 | 240 | 1.95 | 65 | 31.695 | 6.559 (124) | 2.833 to 2.850 | 3.110 |
| 15120 | 25 | 252 | 2.05 | 59 | 35.913 | 5.012 (117) | 2.810 to 2.847 | 3.101 |
| 15120 | 25 | 270 | 2.20 | 72 | 41.056 | 9.331 (136) | 2.806 to 2.880 | 3.117 |
| 15120 | 25 | 280 | 2.28 | 72 | 44.174 | 9.331 (136) | 2.806 to 2.880 | 3.117 |
| 50400 | 37 | 210 | 0.94 | 47 | 2.834 | 2.831 (98) | 2.801 to 2.811 | not run |
| 50400 | 37 | 224 | 1.00 | 48 | 2.847 | 2.829 (102) | 2.797 to 2.813 | not run |
| 50400 | 37 | 225 | 1.00 | 60 | 2.853 | 2.829 (127) | 2.804 to 2.821 | not run |
| 50400 | 37 | 240 | 1.07 | 62 | 3.213 | 2.826 (130) | 2.799 to 2.814 | not run |
| 50400 | 37 | 252 | 1.12 | 60 | 3.960 | 2.829 (127) | 2.804 to 2.821 | not run |
| 50400 | 37 | 280 | 1.25 | 81 | 6.853 | 2.907 (165) | 2.799 to 2.807 | not run |
| 50400 | 37 | 288 | 1.28 | 78 | 8.082 | 2.865 (161) | 2.808 to 2.824 | not run |
| 50400 | 37 | 300 | 1.34 | 89 | 9.958 | 3.221 (179) | 2.796 to 2.828 | not run |
| 50400 | 37 | 315 | 1.40 | 78 | 12.742 | 2.865 (161) | 2.808 to 2.824 | not run |
| 50400 | 37 | 336 | 1.50 | 87 | 16.729 | 3.118 (176) | 2.799 to 2.813 | not run |
| 50400 | 37 | 350 | 1.56 | 109 | 19.422 | 7.093 (223) | 2.821 to 2.833 | not run |
| 50400 | 37 | 360 | 1.60 | 89 | 21.791 | 3.221 (179) | 2.796 to 2.828 | not run |
| 50400 | 37 | 400 | 1.78 | 102 | 30.723 | 5.285 (212) | 2.822 to 2.832 | not run |
| 50400 | 37 | 420 | 1.87 | 100 | 35.312 | 4.806 (209) | 2.808 to 2.814 | not run |
| 50400 | 37 | 450 | 2.00 | 121 | 42.201 | 11.923 (248) | 2.812 to 2.826 | not run |
| 50400 | 37 | 480 | 2.14 | 118 | 49.158 | 10.237 (240) | 2.813 to 2.831 | not run |
| 50400 | 37 | 504 | 2.24 | 140 | 53.924 | 20.681 (293) | 2.812 to 2.819 | not run |

Structure of the greedy flipped set (only n = 6300 analysed so far): divisor overlaps, the largest Fourier coefficient of the indicator and the additive energy are all at the level of random sets of the same size; the only visible bias is toward + to - flips.

| n | search | k | N_b | + to - | - to + | max Fourier coeff. / size (null mean, null max) | additive energy / null mean (null max) | largest divisor overlap z (d, overlap, expected) | most negative divisor z (d, overlap, expected) |
| ---: | --- | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| 6300 | 12601-screened | 16 | 3.162 | 28 | 4 | 0.619 (0.626, 0.780) | 1.003 (1.138) | 2.32 (90, 2, 0.5) | -1.71 (525, 0, 2.7) |
| 6300 | 12601-screened | 32 | 3.264 | 50 | 14 | 0.476 (0.454, 0.627) | 0.981 (1.085) | 1.64 (1260, 18, 12.8) | -2.42 (525, 0, 5.3) |
| 6300 | 12601-screened | 64 | 3.364 | 88 | 40 | 0.323 (0.325, 0.406) | 0.986 (1.045) | 1.46 (900, 24, 18.3) | -2.77 (350, 0, 7.1) |

Sets that are not subgroups, forced to one sign. Frequency intervals 0 < |h| <= L:

| p | n | T | L | 2L/sqrt(n) | sign | changed freq. | E_b | N_b | P_b | window sum | N on window | P on window |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |

Subgroup of order d thickened by |c| <= j (difference set of U + [0, j]), forced to -1, at n = 50400:

| n | d | j | set size / sqrt(n) | forced freq. | cost (pairs) | E_b | N_b | P_b | comb mean x m |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 50400 | 112 | 1 | 1.00 | 335 | 80 | 6.378 | 3.588 | 2.788 | -15.92 |
| 50400 | 126 | 1 | 1.12 | 377 | 85 | 8.472 | 5.726 | 2.742 | -28.81 |
| 50400 | 140 | 1 | 1.25 | 419 | 87 | 13.034 | 10.351 | 2.675 | -42.97 |
| 50400 | 150 | 1 | 1.34 | 449 | 122 | 16.581 | 13.961 | 2.605 | -50.16 |
| 50400 | 168 | 1 | 1.50 | 503 | 132 | 25.427 | 22.950 | 2.439 | -63.68 |
| 50400 | 180 | 1 | 1.60 | 539 | 132 | 31.082 | 28.674 | 2.351 | -69.54 |
| 50400 | 200 | 1 | 1.78 | 599 | 164 | 41.688 | 39.432 | 2.150 | -78.65 |
| 50400 | 210 | 1 | 1.87 | 629 | 160 | 47.432 | 45.250 | 2.044 | -82.68 |
| 50400 | 224 | 1 | 2.00 | 671 | 155 | 55.225 | 53.086 | 1.947 | -87.00 |
| 50400 | 56 | 2 | 0.75 | 279 | 74 | 5.643 | 2.850 | 2.793 | -4.47 |
| 50400 | 72 | 2 | 0.96 | 359 | 99 | 6.275 | 3.480 | 2.793 | -15.36 |
| 50400 | 84 | 2 | 1.12 | 419 | 98 | 9.571 | 6.843 | 2.724 | -33.34 |
| 50400 | 100 | 2 | 1.34 | 499 | 133 | 18.646 | 16.042 | 2.583 | -55.35 |
| 50400 | 112 | 2 | 1.50 | 559 | 132 | 27.227 | 24.757 | 2.426 | -67.67 |
| 50400 | 126 | 2 | 1.68 | 629 | 149 | 38.602 | 36.296 | 2.212 | -79.16 |
| 50400 | 56 | 3 | 1.00 | 391 | 106 | 7.896 | 5.108 | 2.784 | -25.17 |
| 50400 | 72 | 3 | 1.28 | 503 | 138 | 16.428 | 13.762 | 2.647 | -50.67 |
| 50400 | 84 | 3 | 1.50 | 587 | 142 | 28.966 | 26.502 | 2.408 | -69.34 |
| 50400 | 100 | 3 | 1.78 | 699 | 187 | 45.790 | 43.548 | 2.102 | -86.06 |
| 50400 | 112 | 3 | 2.00 | 783 | 194 | 59.434 | 57.278 | 1.902 | -93.24 |
| 50400 | 126 | 3 | 2.24 | 881 | 222 | 73.796 | 71.703 | 1.684 | -99.97 |

Readings:

- Greedy: N_b rises from 2.775 to 3.364 at 64 flips (n = 6300) and from 2.786 to 3.130 at 80 flips (n = 15120), with gains per step falling below 0.005. Exhaustive and screened greedy agree at n = 6300 (3.074 and 3.162 at 16 flips). The batch variant gains in proportion to the flipped fraction of all pairs: +1.26 at 256 of 3150 pairs, +1.38 at 512 of 7560, +0.86 at 1024 of 25200.
- At equal cost the planted -1 subgroup is far above greedy, interval and random flips whenever d/sqrt(n) >= 1.1. Only for d/sqrt(n) <= 1.06, where the subgroup itself does nothing, is greedy slightly higher (by at most 0.35).
- Not subgroups, but they do run away: -1 intervals from about 2L/sqrt(n) = 2 and thickened subgroups from set size about sqrt(n). At equal cost they stay below a subgroup in every finished row (interval about twice the cost, thickened subgroup 1.2 to 1.5 times). No explicit operator beat the planted subgroup at equal cost.

## Not run or not finished

- Greedy at n = 50400 (screened, budget 128), exhaustive check at n = 15120, structure analysis for n = 15120 and 50400: running or not started at the time of this save.
- Threshold study at n about 5e5 (partly) and 5e6; intervals at n about 5e5 and 5e6; planted rows at 5e6 for d/sqrt(n) = 0.7, 0.85, 1.41 (d/sqrt(n) = 1.2 was dropped at 5e6).
- The `replay` check of the saved rows was NOT run. The saved rows carry their specs, and repeated genuine rows agree bit for bit, but no replay receipt exists.
- Only one horizon b = 4T. Square orders only up to 1009^2. Greedy is myopic; no annealing or relaxation was tried.

## Replay

    export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
    S=research/paley-311-one-sided-controls-screen.py
    .venv/bin/python -B $S selfcheck
    .venv/bin/python -B $S replay research/paley-311-one-sided-controls-table.jsonl research/paley-311-one-sided-controls-planted.jsonl --max-n 600000
    .venv/bin/python -B $S replay research/paley-311-one-sided-controls-threshold.jsonl research/paley-311-one-sided-controls-shapes.jsonl --max-n 600000
    .venv/bin/python -B $S replay research/paley-311-one-sided-controls-search.jsonl

`replay` recomputes E_b, N_b, P_b of every row from its `spec` field and reports the largest deviation; drop `--max-n` to include the rows near 5e6 (several minutes each). Generating commands: `table --square 103 317 1009 --target-n 5000 15000 50000 150000 500000 1500000 --count 3`; `planted --target-n 50000 500000`; `planted --target-n 5000000 --ratios R` for each R; `threshold --target-n N --ratio R --defects ...` (seeds 311 312 313); `shapes --target-n 50000 --random`; `budget --p P` for P = 12601, 30241, 100801; `bands --p 100801 --d ... --j ...`; `search --p P --mode M --top K --budget B`; `structure FILE --budget 16 32 64`.

## Verdict

PROVISIONAL: supported on the rows finished so far; the screen is incomplete and must not be used as final support until the missing rows and the replay are done.

- N_b bounded on ordinary controls and growing on reversed ones: deciding rows are 1009^2 ordinary N_b = 2.674 against reversed 19.444, and at n = 5017584 planted +1 with d/sqrt(n) = 2 N_b = 2.441 against planted -1 99.587.
- Nothing cheaper than a negative subgroup found: at n = 15120 and cost 72 pairs the planted subgroup gives N_b = 44.17, greedy 3.12, the interval 9.33, random flips at most 2.86.
- Caveat for the proof side: negative intervals and thickened subgroups are not subgroups and also make N_b run away, at 1.2 to 2 times the cost. The obstruction to exclude is wider than exact subgroups.
