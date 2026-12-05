# Time-averaged warm factors paired with the actual damped factors

Use the R308 canonical h=b=4T and t=1/(2b). Either sign of the
field symbol is allowed. Let X,D be the actual negative and
positive damped factors so w=D-X, X D=0 off root, X_0 D_0=1,
mean coordinates equal g, and
`P_- D=t P_- X`, `P_+ X=t P_+ D`.
Let W=||w||. In the actual warm trajectory y_s with tau=1/T,
write X_s,D_s for the corresponding factors at time s, including
the mark, and g_s for their common mean coordinate. Let
`[a,b)` be the true delayed window or the entire prefix (a=0);
let bars denote that average and `v=(y_b-y_a)/(b-a)`.

The exact update gives
`P_+ X_s=P_+(y_{s+1}-y_s)` and
`P_- D_s=-P_-(y_{s+1}-y_s)`. Since the sector projections are
Fourier multipliers, they commute with any translation tau_l.
The two mixed overlaps satisfy, separately, for all l,
[
 G_1(l):=\langle\bar X,\tau_l D\rangle
 =g\bar g+t\langle\bar X,\tau_l P_-X\rangle
     +\langle v,\tau_l P_+D\rangle,
]
[
 G_2(l):=\langle\bar D,\tau_l X\rangle
 =g\bar g+t\langle\bar D,\tau_l P_+D\rangle
     -\langle v,\tau_l P_-X\rangle.
]
In particular the mean of each function of l is g times gbar.
With the unitary Fourier transform, nonnegativity of X,D gives
`|hat X(k)|, |hat D(k)| <= g <= 1` in every frequency.
Parseval across the translated correlations therefore gives
[
 \|G_i-g\bar g\|_{\mathrm{RMS}(l)}
 \lesssim (W+1)/b,\quad i=1,2.
]
Here R227 cross-floor comparison gives
`max_{s<=b} ||y_s|| <= O(W+1)`, so the factor norms are O(W+1)
and the endpoint difference divided by b-a is O((W+1)/b).
The same formula with Cauchy in the physical norm bounds the
supremum of the fluctuation by O((W+1)^2/b).
Since the exact damped mass identity bounds W^2 by O(b), the
centered RMS is O(b^(-1/2)) through both sides and field types.
For relative RMS, the mean stays bounded below on every eligible
field as b grows: the root identities
`Kw = alpha (u-2g j)`, `K(bar y+2v) = bar phi-2gbar j`,
the Jacobi entry bound, `||w||_1<=2g sqrt(n)`,
`||bar y||_1<=2gbar sqrt(n)`, and the root activation at least 2
give g,gbar>>1.

## What the mean must pay

At zero shift, `G_1(0)+G_2(0)>=2`: each time, the root
pairing is at least two by reciprocal marks, with nonnegative
bulk pairing. Thus `1-g gbar <= O((W+1)^2/b)` on either window.
For the full prefix a=0 the exact warm energy identity gives
`gbar <= sqrt(1+tau(1-1/n)) <= 1+O(1/b)`.
Since `1-g\asymp W^2/b` by the R227 mass identity at canonical
width, this yields
[
 c_0 W^2/b-O(1/b)\le 1-g\bar g\le C_0(W+1)^2/b.
]
Consequently, for the full-prefix average, either individual
unit-centered test `||G_i-1||_RMS=o(T^(-1/2))` is equivalent
to W^2=o(sqrt(T)), hence to the R308 sufficient full-prefix
bound. The full-prefix test is a sufficient proxy for the
original delayed credit only through R308. The lower mean
estimate above uses a=0, while the exact identities and mixing
estimates retain the true delayed window.

Thus testing only whether the overlaps become flat about their
own mean cannot establish the original first gate. The exact
shift zero frequency is the missing rate for this test.

## Finite replay

The replay uses the actual warm and cold orbits and h=b actual
cold damped point. It checks both formulas for all shifts on
each of the eight fields and both windows, excluding neither
root contribution. The residual and all readings are binary64.
The sum G_1+G_2 display compares the zero-shift contrast divided
by its centered RMS and by T^(1/4). On true primes from p=173
to p=100049 it rises from 4.58 to 64.35 in the full prefix;
the matched squares rise from 2.70 to 8.59. These finite values
alone give no asymptotic lower bound and are not a refutation
of the R227 ratio test on its restricted qualifying pairs.
