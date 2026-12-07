# One-sided cold energy at the delayed endpoint

Round 311 research report. Part (a) is supported by the original D2 transfer.
Part (b) is false for the stated circulant class, even at the square-field
comb size. On genuine square fields one can nevertheless prove the sign of
the sum on the comb, even after removing the mark. Part (c) gives an exact
signed balance and a sufficient estimate whose prime asymptotic is open.

All norms are counting norms. Write \(j=\mathbf1/\sqrt n\), \(J=jj^*\),
\(I_*=(\mathbb Z/n)\setminus\{0\}\), \(u_-=\max(-u,0)\),
\(u_+=\max(u,0)\). Use \(T=\lceil n^{1/3}\rceil\),
\(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and \(\ell=b-a\).
For the cold orbit, \(x_0=0\), \(\phi_t(0)=\sqrt{4+x_t(0)^2}\),
\(\phi_t(i)=|x_t(i)|\) on \(I_*\), and
\(2x_{t+1}=x_t+K\phi_t\). Define \(P_t,N_t\) by summing
\((x_t)_+^2,(x_t)_-^2\), respectively, over \(I_*\).

## (a) The original credited tail

**Mathematical proof.** Let \(p\to\infty\) through all primes
\(p\equiv1\bmod4\), \(n=(p-1)/2\), and use the ordinary Paley multiplier.
Let \(z^\tau\) be the zero-start warm orbit, with the same update and
\(\Phi_\tau(z)_i=\sqrt{z_i^2+4w_i}\), \(w_0=1\), \(w_i=1/(nT)\)
off the mark. Put \(A_{+,t}^\tau=(\Phi_\tau(z_t^\tau)+z_t^\tau)/2\).
The R218-R220 endpoint and credit in scaled units are
\[
 L_i=(-\sqrt n\,x_b(i))_+,\qquad
 C_i=|\sqrt n\,x_a(i)|+\sum_{a<t<b}\sqrt n\, A_{+,t}^\tau(i).
\]
For each fixed \(\eta>0\), coordinatewise domination gives
\[
 \sum_{I_*}(L_i-C_i-\eta\ell)_+^2
 \le \sum_{I_*}L_i^2=nN_b .
\]
Thus \(N_b=o(\sqrt T)\) implies the original credited numerator is
\(o(n^{7/6})\). At the same threshold, D2 gives on the bulk
\(E-U=(L-C)/\ell+e\), \(\|e\|=O(n^{1/6}\log(2+T))=o(n^{1/4})\).
Here \(E-U=-\sqrt n(J+\Pi_+)\overline{A_+^\tau}\) uses the mean on
\(a\le t<b\), with \(\Pi_+=(I-J+K)/2\). D2 controls the root separately:
its hinged contribution vanishes eventually at each fixed positive threshold.
The hinge is 1-Lipschitz and \(\ell^2\sqrt n\sim16n^{7/6}\), giving
\(\sum_i(E_i-U_i-\eta)_+^2=o(\sqrt n)\) for every fixed \(\eta>0\).
R220 Section E already records this one-sided implication. The hypothesis
concerns the true cold endpoint. R309's counterexample concerns a damped
point. R310's conditional comparisons retain their separate hypotheses.
[Original D2](gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)
and [R308 transfer](gpt-review-direct-optimizer-energy-308.md#transfer-to-the-original-first-credited-tail).

## (b) What a coherent subgroup forces

**Mathematical proof.** Let \(K\) be any real symmetric circulant on
\(\mathbb Z/n\), \(K\mathbf1=0\), \(K^2=I-J\). Changing \(K\) to \(-K\)
negates every \(x_t\), including \(x_t(0)\): induction applies since
the positive square root at the mark and the absolute values off it are
even. In particular \(N_t[-K]=P_t[K]\) and both total energies agree.

Let \(d\mid n\), \(m=n/d\), \(C=\{0,d,\ldots,(m-1)d\}\). Averaging the
translates by elements of \(C\) gives a projection \(D\) with Fourier
multiplier \(m^{-1}\sum_{k=0}^{m-1}\exp(2\pi i k h/m)=\mathbf1_{m\mid h}\).
Thus \(D\) commutes with \(K\). If the symbol is \(\epsilon\) at every
nonzero multiple of \(m\), then \(KD=\epsilon(D-J)\); in particular
\(K=\epsilon(I-J)\) on the period-\(d\) subspace.

Write \(y_t=m^{-1}\sum_C x_t\), \(\mu_t=\langle j,\phi_t\rangle/2\),
\(E_t=\|x_t\|^2\), \(V_h=\sum_{t<h}\|x_{t+1}-x_t\|^2\). For every \(h\),
\[
 E_h+V_h=2\sum_{t<h}(1-\mu_t^2),\qquad
 \sum_{t<h}\mu_t\le h,\qquad E_h\le2h.                         \tag{1}
\]
Indeed \(\|K\phi_t\|^2=E_t+4-4\mu_t^2\), and the midpoint identity
telescopes. Write \(u_t=\epsilon x_t\). The projected recursion gives
the exact comb balance
\[
 m\epsilon(y_{t+1}-y_t)
 =\frac{\sqrt{4+u_t(0)^2}-u_t(0)}2
   +\sum_{C\setminus\{0\}}(u_t(i))_- -m\mu_t/\sqrt n .        \tag{2}
\]
It retains the soft mark divided by two after subtracting its *signed*
value. A large mark of the coherent sign can make this injection small.

### Counterexample at the square-field scale

Take any sequence of odd prime powers \(r\to\infty\),
\(n=(r^2-1)/2,\ d=r-1,\ m=(r+1)/2\), and choose the *abstract*
\(K=I-J\). It meets all the stated operator hypotheses and has ordinary
sign \(+1\) throughout the indicated nonzero subgroup.
Here \(m/\sqrt n\to1/\sqrt2\), so for instance \(\kappa=1/4\)
works eventually. By permutation symmetry and zero sum, the cold vector
has root \(R_t\) and all bulk entries \(-R_t/(n-1)\). Starting at zero,
\(R_t\ge0\) by induction: the root of \(K\phi_t\) equals
\((1-1/n)(\sqrt{4+R_t^2}-R_t/(n-1))>0\) for \(n\ge2\).
Using (1) gives
\[
 0<m y_b=R_b(n-m)/(n-1)\le\sqrt{2b},\qquad P_b=0 .
\]
Hence \(m y_b/b\to0\) and no \(c(\kappa)>0\) works. In particular a
positive mean including the mark can coexist with zero positive bulk
energy. For \(K=-(I-J)\) the mean changes sign and \(N_b=0\).
These operators use the same \(n,d,m\) as the genuine squares.

The failure of the mean bound persists with both eigenspaces present and
the Paley ranks. Take \(r=3^{2j+1}\to\infty\), so \(m\) is even. Let \(S\)
translate by \(n/2\) and take \(K=S-J\). Its symbol off zero is
\((-1)^h\), positive on every multiple of \(m\); the two ranks are
\(n/2-1,n/2\). The \(n/2\) pairs \(\{i,i+n/2\}\) can be permuted and
flipped compatibly with \(S\). The symmetries fixing the mark act
transitively outside its pair, so all those entries of \(x_b\) agree.
The comb contains the entire marked pair. If \(s_b\) is the sum on that
pair, centering gives \(m y_b=s_b(n-m)/(n-2)\).
Cauchy-Schwarz and (1) give \(|s_b|\le2\sqrt b\). Thus the same failure
of \(m|y_b|\gg b\) occurs with \(K_{00}=-1/n\) and the exact sign counts.

### Genuine square orders

For \(q=r^2\), \(r\) any odd prime power, the subfield units form a
subgroup of the squares of order \(d=r-1\). Every nonzero subfield
element is a square in the extension, so the ordinary symbol is \(+1\)
on its nonidentity elements. Reversal gives \(-1\). In both cases
\(m=(r+1)/2\). The following two conclusions distinguish sign from size.

**Unconditional sign (mathematical proof).** On the ordinary square
operator, for every \(h\ge1\) both \(\sum_C x_h\) and
\(\sum_{C\setminus\{0\}}x_h\) are strictly positive. Use the R308 square
witnesses \(\beta=(r-1)/\sqrt n\), \(A=\beta\mathbf1_C\),
\(B=j+\beta\Pi_- e_0\), \(\Pi_\pm=(I-J\pm K)/2\).
Both witnesses are nonnegative, \(KA=A-j,\ KB=j-B\),
\(A_0=\beta,\ B_0=1/\beta\). To recall the normalization, the
Paley column \(k=Ke_0\) has \(k_0=-1/n,\ k_i\le r/n\); the latter
follows by lifting a bulk character to the two Jacobi sums of modulus
\(r\). Then \(B_i=r(1-nk_i/r)/[(r+1)\sqrt n]\) on the bulk.
In particular \((\Pi_-)_{00}=1/2\) and \((\Pi_+)_{00}=1/2-1/n\).
[Square witnesses and column calculation](gpt-review-direct-optimizer-energy-308.md#the-square-witnesses-and-their-two-contacts).

Write \(z_t=\operatorname{arsinh}(x_t(0)/2)\), so the marked
activations \((\phi_t(0)\pm x_t(0))/2=e^{\pm z_t}\). Pairing the
update with \(A-B\) gives the sum of
\(\langle A,(\phi_t-x_t)/2\rangle\) and
\(\langle B,(\phi_t+x_t)/2\rangle\), minus \(2\mu_t\), for its increment.
Both bulk pairings are nonnegative. Consequently
\[
 \langle A-B,x_h\rangle
 \ge 2\sum_{t<h}(\cosh(z_t-\log\beta)-1)
       +(E_h+V_h)/2+\sum_{t<h}(1-\mu_t)^2 .                  \tag{3}
\]
Here (1) gives the last two terms from \(2\sum(1-\mu_t)\).
To recover \(\beta\sum_C x_h\), add \(\langle B,x_h\rangle\).
To recover \(\beta\sum_{C\setminus\{0\}}x_h\), add
\(\langle B-\beta e_0,x_h\rangle\). Since \(x_h\perp j\), the
two test vectors have relevant norms \(\beta\|\Pi_-e_0\|\) and
\(\beta\|\Pi_+e_0\|\), respectively, both at most \(\beta/\sqrt2\).
Thus \(E_h/2\) pays either possible negative pairing up to
\(\beta^2/4\) by completing the square. Already
\(V_h\ge\|x_1\|^2=1-1/n\), and
\((1-1/n)/2-\beta^2/4=(r-2)/(r^2-1)>0\).
This proves both strict signs. It also bounds each of the two sums,
after multiplication by \(\beta\), below by
\(2\sum_{t<h}(\cosh(z_t-\log\beta)-1)+(r-2)/(r^2-1)\).
On genuine reversed squares, both sums are strictly negative by reflection.

**Conditional size (mathematical proof).** For either orientation (2) and
\((\sqrt{4+s^2}-s)/2\ge1-|s|/2\) give, with \(m>1\),
\[
 \sum_{C\setminus\{0\}}u_b \ \ge\ b\,D_b,\qquad
 D_b=1-\frac{\sum_{t<b}|x_t(0)|}{2b}
        -\frac{m}{\sqrt n}\frac{\sum_{t<b}\mu_t}{b}
        -\frac{|x_b(0)|}{b}.                                 \tag{4}
\]
Hence the relevant signed bulk energy is at least
\(b^2(D_b)_+^2/(m-1)\) by Cauchy-Schwarz on the positive part of \(u_b\).
The terminal subtraction is \(O(b^{-1/2})\) by (1). On squares,
\(\limsup b^{-1}\sum_{t<b}|x_t(0)|<2(1-1/\sqrt2)\) suffices for a fixed
positive margin. Independently, (3) would give one if the time-averaged
\(\cosh(z_t-\log\beta)-1\) on ordinary squares had positive liminf.
Either resulting lower bound would be for ordinary \(P_b\) and reversed
\(N_b\), since \(b^2/m\asymp\sqrt T\). Neither mark estimate is proved
here. A lower bound on one part alone gives no upper bound on the other.

## (c) Negative energy gained in one step

**Mathematical proof.** For any of the cold orbits above put \(H_t=K\phi_t\).
In this section all pairings and masks exclude the mark. Set
\(v_t=(x_t)_-\), \(p_t=(x_t)_+\) on the bulk. Define
\[
 D_t^-=\{i\in I_*:H_t(i)<-x_t(i)\},\qquad
 W_t=\frac12\sum_{D_t^-}(H_t(i)^2-x_t(i)^2).
\]
In particular \(D_t^-\) is available from the incoming field before
clipping, with either convention on ties. Since
\(v_{t+1}=(-x_t-H_t)_+/2\), one has
\(W_t=\langle v_{t+1},x_t-H_t\rangle\). Polarizing and using
\(x_t=p_t-v_t\) gives the exact balance
\[
 N_{t+1}-N_t
 =W_t-\|v_{t+1}-v_t\|^2-2\langle v_{t+1},p_t\rangle .        \tag{5}
\]
The last term accounts for old positive sites arriving negative. The root
enters \(H_t\) with its full soft value, even though the balance is on the
bulk. At \(t=0\) the work is twice \(N_1\) and the squared movement is
\(N_1\), checking the factor two.

The first sufficient input on this route is
\[
 \boxed{\displaystyle
 \sum_{t=0}^{4T-1}
 \left[\frac12\sum_{\substack{i\ne0\\(K\phi_t)(i)<-x_t(i)}}
       \big((K\phi_t)(i)^2-x_t(i)^2\big)\right]_+
         = o(\sqrt T).}                                       \tag{6}
\]
It concerns every genuine \(p\equiv1\bmod4\) as \(p\to\infty\), the
ordinary \(K\), the unit soft mark, zero bulk floor, and the true orbit
from zero. Cancellation across sites within each time is retained.
Summing (5) from zero proves \(N_b\le\sum_{t<b}(W_t)_+\), without a
kinetic-energy hypothesis. The first missing estimate is (6), an upper
bound on the incoming squared field on the actual selected sites relative
to their old squared mass. Omitting the mask loses orientation: reversal
fixes \(H_t^2,x_t^2\) and switches the selection to \(H_t>-x_t\).
An orientation-invariant test that passes both ways cannot provide the
required square discrimination. The losses in (5) also explain why (6)
is sufficient and its necessity is unknown.

One can express the unpaid quantity in (6) directly in terms of Paley
kernel entries. Let \(D\) be the diagonal indicator of \(D_t^-\), extended
by zero at the mark. As \(D\phi_t^2=Dx_t^2\) coordinatewise, self-adjointness
and \(K^2=I-J\) give
\[
 2W_t
 =\langle H_t,[D,K]\phi_t\rangle-\langle J\phi_t,D\phi_t\rangle
 =\sum_{i\in D_t^-,\,j'\notin D_t^-} K_{ij'}
  \big(H_t(i)\phi_t(j')-H_t(j')\phi_t(i)\big)
       -\langle J\phi_t,D\phi_t\rangle .
\]
The complement includes the mark. The last price is nonnegative and
can be kept exactly. This is the same test (6) with one signed sum across
the chosen boundary at each time. The reflection identity determines the
sum over *all* sites, \(\|H_t\|^2-\|x_t\|^2=4(1-\mu_t^2)\).
It gives the same number in the two controls and leaves this boundary
sum undetermined.

### An unconditional obstruction on reversed squares at a smaller scale

**Mathematical proof.** For genuine ordinary squares let
\(M^P=\max_{0\le t\le b}P_t\). For all sufficiently large odd prime
powers \(r\), with absolute implied constants,
\[
 (1+M^P)^4(1+P_b)\ \gtrsim\ b^2/m,\qquad
 \sum_{t<b}(W_t[-K])_+\ \ge M^P\ \gtrsim T^{1/10}.           \tag{7}
\]
This localizes the positive-mass cap argument of R305 to positive bulk
norms at both occurrences of energy. The maximum includes \(b\).

Indeed let \(U^\pm=b^{-1}\sum_{t<b}(\phi_t\pm x_t)/2\) and
\(\bar\mu=b^{-1}\sum_{t<b}\mu_t\le1\). The two separate pairings in
(3) before adding them give
\[
 \langle A,U^-\rangle=\bar\mu+\langle A,x_b\rangle/b,\qquad
 \langle B,U^+\rangle=\bar\mu-\langle B,x_b\rangle/b .
\]
Only an upper bound on the first endpoint pairing is needed:
\(\langle A,x_b\rangle\le\beta(\sqrt{2b}+\sqrt{(m-1)P_b})\).
For the second use \(\|B\|=O(1)\) and \(E_b\le2b\).
Both upper errors are therefore at most
\(s=C(b^{-1/2}+\sqrt{mP_b}/b)\) for an absolute \(C\ge1\).
Set \(u=\beta U^-_0,\ v=U^+_0/\beta\), and
\(w=\sum_{i\ne0} B_i U^+_i\ge0\).
The reciprocal marked activations give \(uv\ge1\) by Cauchy-Schwarz.
Consequently \(u\le\bar\mu+s,\ v+w\le\bar\mu+s\) imply
\(\bar\mu\ge1-s\), \(v\le1+s\), and \(w\le 1+s-1/(1+s)\le2s\).

If \(s>1/128\), then \(P_b\gtrsim b^2/m\) for all sufficiently
large \(r\). Otherwise put \(\varepsilon=32s\le1/4\). Outside
\(\mathcal D=\{i\ne0:nk_i/r\ge1-\varepsilon\}\),
the bulk witness satisfies \(B_i\ge3\varepsilon/(4\sqrt n)\).
The bulk mass lost there is at most \(\sqrt n/12\).
The total mass of \(U^+\) is \(\bar\mu\sqrt n\), since
\(\langle j,x_t\rangle=0\); its root is at most \(\beta(1+s)\).
At least \(\sqrt n/2\) mass therefore lies in \(\mathcal D\).
The R308 Fejer bound for this same column gives
\[
 |\mathcal D|/n\ll\sqrt\varepsilon+(r\sqrt\varepsilon)^{-1}+r^{-2}
             \ll\sqrt\varepsilon ,
\]
since \(\varepsilon\ge32b^{-1/2}\) and \(b\asymp r^{2/3}\).
The bound follows there by applying the two-lift moments through degree
\(\lfloor\varepsilon^{-1/2}\rfloor\) to a nonnegative majorant of the
cap. Its constants apply also in fixed characteristic.
[R308 cap count](gpt-review-direct-optimizer-energy-308.md#the-moving-cap-and-the-quantitative-degree-estimate).

On the bulk \(U^+\) is exactly the time mean of \(p_t\).
Cauchy-Schwarz on the cap and Jensen in time now give
\[
 M^P\ge\|U^+_{I_*}\|^2\ge n/(4|\mathcal D|)\gg s^{-1/2}.
\]
Since \(m\ge b\) eventually, \(s^2\ll m(1+P_b)/b^2\), proving
the product bound. Using \(P_b\le M^P\) gives the exponent in (7).
Applying (5) to each reversed prefix and using orientation symmetry
proves the work bound, with no assumption on the marked component.
This proof concerns the prefix maximum; it gives no critical lower
bound for the endpoint \(P_b\).

Thus a stronger version of input (6), with right hand scale
\(o(T^{1/10})\), has an *unconditional* failed reversed-square test.
It too suffices on the primes. It is a separate, more demanding
benchmark. Equation (7) alone does not rule out \(o(\sqrt T)\) work
on reversed squares.

## Control tests and evidence

**Binary64 diagnostic.** The table reports (6)'s left side and \(N_b\),
each divided by \(\sqrt T\), on the ordinary and reversed square
operators. The last column is the lower margin (4), identical under
reversal. The same square orders are used for both tests.

| \(r\) | ordinary work | reversed work | ordinary \(N_b\) | reversed \(N_b\) | \(D_b\) |
|---:|---:|---:|---:|---:|---:|
| 31 | 1.104 | 2.695 | 0.699 | 2.348 | 0.2924 |
| 103 | 0.831 | 2.653 | 0.574 | 2.422 | 0.2982 |
| 317 | 0.594 | 2.458 | 0.424 | 2.301 | 0.2978 |
| 1009 | 0.410 | 2.279 | 0.299 | 2.174 | 0.2927 |

* Does (6) hold on ordinary squares? The finite screen supports decay.
  The square-order little-oh is unproved.
* Does (6) fail on reversed squares? The finite screen supports failure.
  Analytically, along any cofinal square subsequence with
  \(\liminf D_b>0\), (4) and (5) force failure there. Existence of such
  a subsequence and unconditional asymptotic failure are unproved.
* For the stronger \(o(T^{1/10})\) benchmark, does it hold on ordinary
  squares? Unknown. The four normalized works are \(2.536,2.641,2.520,2.365\).
  The variation at these sizes does not establish decay.
  Does it fail on reversed squares? Yes, by (7) on all sufficiently
  large squares. The corresponding finite readings are
  \(6.191,8.430,10.419,13.149\).

For ordinary primes \(10009,100049,1032193\), the respective scaled
works were \(0.855,0.608,0.412\) and the scaled negative energies were
\(0.645,0.463,0.314\). The largest absolute one-step residual in (5)
over both sides and all seven fields was below \(2.0\cdot10^{-14}\).
The square construction uses the existing R296 finite-field symbol
routine. The reversed measurements use the proved orbit reflection,
with reversed incoming fields and their own negative sites.
[Diagnostic script](paley-311-one-sided-reduction-balance.py)
and [full rows](paley-311-one-sided-reduction-balance.jsonl).

Replay from the repository root:

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-311-one-sided-reduction-balance.py \
  square=31 square=103 square=317 square=1009 \
  prime=10009 prime=100049 prime=1032193
~~~

**Exact or outward-interval computation.** A separate Arb replay enclosed
the exact cold orbit starting from zero at \(r=31,103\), including the soft
square root at every step. The symbol uses integer field arithmetic.
Forward and inverse Acb DFTs enclose each application of \(K\). The
continuous formula \(\langle(-x_{t+1})_+,x_t-H_t\rangle\) avoids
undecided branch tests on interval endpoints. For (6)'s left side divided
by \(\sqrt T\), the outward enclosures are:

| \(r\) | ordinary | reversed |
|---:|---:|---:|
| 31 | \([1.103771,1.103772]\) | \([2.694736,2.694737]\) |
| 103 | \([0.831220,0.831221]\) | \([2.652787,2.652788]\) |

The machine-readable output also encloses \(N_b/\sqrt T\) on both sides.
Integer endpoints are in millionths. These are finite checks only.
[Interval script](paley-311-one-sided-reduction-interval.py)
and [outward enclosures](paley-311-one-sided-reduction-interval.jsonl).

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-311-one-sided-reduction-interval.py 31 103
~~~

## Verdict

* **(a) Supported.** \(nN_b\) dominates the original bulk credited
  numerator at every fixed threshold. D2 transfers the same threshold
  to the delayed warm hinge.
* **(b) Refuted at the stated generality.** \(K=\pm(I-J)\) gives
  \(m|y_b|/b\to0\) with \(m/\sqrt n\to1/\sqrt2\), and zero energy on
  the claimed bulk side. Genuine squares have the indicated sign both
  including and excluding the mark. Equation (4) gives the critical
  signed lower bound under a positive margin; its asymptotic size on
  genuine squares remains open here.
* **(c) Inconclusive for the prime bound.** The exact one-step identity
  (5) is proved. Estimate (6) on the true ordinary prime orbit is the
  first unproved input on this route. On reversed squares the cumulative
  positive work is provably \(\gtrsim T^{1/10}\), below the decision
  scale \(\sqrt T\). The prime \(N_b=o(\sqrt T)\), the first
  credited tail, the R308 two-dual estimate, R287 (7), ordered Jacobi
  and the ordinary theta limit remain open.
