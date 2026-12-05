# The centered positive-sector gap on a general receiver

R299 local research worker assessment by Codex, using the assigned filename. The full-receiver test separates the three ordinary primes from the three reversed squares. At the smallest prime a verified matrix inequality covers **every subset of the true receiver**. The dependence on that finite receiver is the obstacle to an eventual bound.

## Question and physical probe

For fixed \(\eta,\varepsilon,c_*,C_*,c_1>0\), the question is whether there is a \(p_0\) such that for every qualifying ordinary prime \(p\equiv1\pmod4\) above \(p_0\), and every \(D\subseteq S\) with \(\|\mathbf1_D U\|\ge c_1N\),
\[
                  2\|Q_+(\mathbf1_D U)\|^2\ge\tfrac14\|\mathbf1_D U\|^2.
\]
Use counting norms, \(n=(q-1)/2,\ T=\lceil n^{1/3}\rceil,\ N=T^{1/4},\ a=\lfloor\sqrt T\rfloor,\ b=4T\). In each cell the actual convolution \(K\) has multiplier \(\tau\chi_q(1-z)\) on the squares, with side \(\tau\in\{+1,-1\}\). Write \(J\) for the constant projection, \(P=I-J\) and \(Q_+=(P+K)/2\).

Both midpoint trajectories start at zero with unit marked floor. Off the mark the cold floor is zero and the warm floor is \(1/(nT)\). With cold state \(x_t\), cold negative factor \(A_t^0\) and warm positive factor \(c_s\), use
\[
 \Omega=\sum_{a<s<b}c_s,\quad \theta=\eta(b-a)/\sqrt n,\quad
 g=[-x_b-|x_a|-\Omega-\theta]_+,\quad g(0)=0,\quad S=\{g>0\},\quad U=A_b^0-A_a^0 .
\]
Qualification requires \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\), \(H=\|g\|\ge\varepsilon N\), and no strictly interior positive cold visit on \(S\). On \(S\), \(U=g+\theta+\Omega+[x_a]_+\). In particular restrictions retain the actual nonnegative, unequal depths. For \(f=\mathbf1_D U\ne0\) the statistic and the link to the R297 defect are
\[
 z(f)=\frac{2\sum_{\tau s(\xi)=+1}|\widehat f(\xi)|^2}{\|f\|^2}
     =\frac{\Delta(f)}{\|f\|^2}-j(f),\qquad
 \Delta(f)=\langle f,(I+K)f\rangle,\qquad
 j(f)=\frac{(\sum f)^2}{n\|f\|^2},
\]
using the unitary Fourier transform. The denominator retains the full counting mass. [R297 audit](gpt-independent-audit-297.md) · [Generation 39 checkpoint](../coordination/checkpoints/round-298-general-receiver-reassessment.md)

## Necessary full-set comparison

These twelve binary64 endpoint replays use \(D=S\), \(\eta=1/200\) and the frozen four-way endpoint routine. Each matches the archived receiver count, energy, hinge norm and visit flag. A separate FFT computes the positive-frequency mass and cross-checks it against \(\Delta/\|f\|^2-j\). The last column uses one explicit common finite test, \((c_*,C_*,\varepsilon,c_1)=(1/2,3,1/100,1/100)\). On the controls “pass” means the analogous finite inequalities for that side and order. All twelve probes meet the chosen depth floor and have zero positive-visit sites on \(S\).

| Order, side | \(T\) | \(E_b/\sqrt T\) | \(H/N\) | Sites | \(\|f\|/N\) | \(j(f)\) | \(z(f)\) | \(z(f)-1/4\) | Finite test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 10009, ordinary | 18 | 1.28754 | .065351 | 186 | .181777 | .035237 | .701293 | +.451293 | pass |
| 103², reverse | 18 | 2.99866 | 1.257367 | 57 | 1.288198 | .009804 | .021172 | −.228828 | pass |
| 10009, reverse | 18 | 1.28754 | .067690 | 185 | .184419 | .035060 | .674479 | +.424479 | pass |
| 103², ordinary | 18 | 2.99866 | .047050 | 124 | .136027 | .022312 | .798418 | +.548418 | pass |
| 100049, ordinary | 37 | .92883 | .025972 | 654 | .096755 | .012660 | .837529 | +.587529 | pass |
| 317², reverse | 37 | 2.72582 | 1.295066 | 190 | 1.315284 | .003188 | .006944 | −.243056 | pass |
| 100049, reverse | 37 | .92883 | .026912 | 602 | .094242 | .011629 | .836968 | +.586968 | pass |
| 317², ordinary | 37 | 2.72582 | .020382 | 384 | .073655 | .007402 | .864839 | +.614839 | pass |
| 1032193, ordinary | 81 | .62732 | .001705 | 150 | .014784 | .000288 | .990237 | +.740237 | fails hinge floor |
| 1009², reverse | 80 | 2.47323 | 1.318108 | 504 | 1.335537 | .000990 | .002042 | −.247958 | pass |
| 1032193, reverse | 81 | .62732 | .001991 | 146 | .014741 | .000280 | .996382 | +.746382 | fails hinge floor |
| 1009², ordinary | 80 | 2.47323 | .001987 | 158 | .015260 | .000306 | .988863 | +.738863 | fails hinge floor |

For the narrower energy window \([1/2,1]\) and hinge threshold \(1/1000\) used in the frozen 1032193 ordinary-prime replay, the two larger prime pairs pass, 10009 on both sides fails the energy ceiling, and every square row fails that ceiling. The numerical gap and the qualification decision are separate readings.

At the fourth archived scale, **ordinary 10000121, reverse 10000121 and ordinary 3167² all have an empty hinge**. They fail every positive hinge threshold, and both the normalized probe and its margin are undefined. The audited reverse 3167² hinge is nonempty (1,583 rows, \(H/N=1.338116\)). The fourth scale is quoted from R297. The R299 weighted-gap replay covers the three scales in the table. [Four-way archive](../coordination/drafts/round-296-square-order-control.jsonl) · [R297 audit, including the fourth ordinary-prime row](gpt-independent-audit-297.md#replay-evidence)

## When the separation appears

For \(t=a+k\), \(1\le k\le b-a\), keep the original \(T,a,N\), floor, mark, and zero-start histories. Define a probe using only the data available by time \(t\),
\[
 g_t=\left[-x_t-|x_a|-\sum_{a<s<t}c_s-\eta k/\sqrt n\right]_+,\quad
 g_t(0)=0,\qquad f_t=\mathbf1_{\{g_t>0\}}(A_t^0-A_a^0).
\]
For a separate retrospective reading take \(f_{t\mid b}=\mathbf1_{S}(A_t^0-A_a^0)\), freezing the true terminal set. Both probes equal \(\mathbf1_SU\) at \(b\). At \(a\) both displacements vanish and their scores are undefined. Each first split below is measured from the first possible nonzero displacement, comparing the four cells at equal elapsed \(k\). Neither prefix imposes a new qualification test. Values at the first live split are in the order ordinary prime, reverse square, reverse prime, ordinary square.

| Prime / square base | First live \(k\) | Live scores there | Reverse-square score one step earlier | First frozen-set \(k\) | Reverse-square frozen score there |
|---|---:|---|---:|---:|---:|
| 10009 / 103 | 11 | .363406, **.238542**, .364868, .363176 | .252747 | 1 | .194141 |
| 100049 / 317 | 16 | .377967, **.244075**, .381030, .386436 | .253880 | 2 | .236576 |
| 1032193 / 1009 | 25 | .402487, **.246684**, .400752, .395178 | .253392 | 1 | .137845 |

The first live crossings occur at reverse-square clocks \(t=15,22,33\), respectively. In the last pair the prime clocks have \(a=9\) and the square clocks have \(a=8\). At 317² the frozen-set score is .251140 at \(k=1\), so the second step matters. The replay scans every integer time through each endpoint. In each live series the reverse square stays below the separator after its crossing and the other three cells stay above it. Only the small-scale live comparison through its first split has the interval enclosure described below.

### Arithmetic contribution on the same weighted vector

In \(\mathbb F_{r^2}\), every nonzero subfield element is a square. On the frequency subgroup \(L=\mathbb F_r^\times\), \(s(x)=+1\) for \(x\ne1\), with \(s(1)=0\). Thus the reverse positive projector annihilates the entire subfield component. Its ordinary counterpart counts every nonconstant mode there. This purity has a physical signature from the first cold step. For the annihilator comb \(C\) of size \(m=(r+1)/2\), the audited block is \((K_-)_{CC}=((r+1)I_m-r\mathbf1\mathbf1^*)/n\). Hence \(x_1=K_-e_0\) equals \(-r/n\) at every off-mark comb site, with the opposite sign on the ordinary side. This identifies a source of coherent depth before the prefix window begins. [Square-control transfer audit, equation (2)](../coordination/drafts/round-296-square-control-transfer-audit.md)

For a live reverse-square probe put \(w=\|\Pi_{L\setminus\{1\}}f_t\|^2/\|f_t\|^2\). Projecting onto \(L\) averages on the physical residue classes modulo \(r-1\); subtract \(j(f_t)\) to get \(w\). Removing only these nonconstant subfield modes from this same vector leaves its positive numerator unchanged and gives score \(z(f_t)/(1-w)\). This measures how much the known negative arithmetic sector accounts for, with the constant mode retained. At the live crossing the remaining vector is above the separator in all three cases. At the terminal time \(z\le2(1-w-j)\), since both parts have zero reverse positive projection. The observed terminal shares \(w+j=.979298,.993138,.997962\) already force failure on the three computed reverse squares.

| Reverse square at its first live crossing | Nonconstant subfield share \(w\) | Constant share \(j\) | Score after removing only the nonconstant subfield modes |
|---|---:|---:|---:|
| 103² | .503608 | .094213 | .480552 |
| 317² | .437532 | .090596 | .433935 |
| 1009² | .410942 | .085414 | .418777 |

This calculation holds the orbit and receiver fixed. It accounts for the crossing by the sign on a proper subfield together with the observed concentration of the weighted depth there. Reversing a prime leaves no proper subfield of this kind. Keeping the square and taking the ordinary sign puts the same nonconstant modes in the positive sector. The dynamical concentration at later times is measured here. Excluding other types of negative concentration on general prime receivers would require a further argument.

## Arbitrary receiver subsets

For an exact index set \(S\), let \(B_S=(P+K)_{S,S}\). Its entries are \(\delta_{ij}+K_{ij}-1/n\). For every \(D\subseteq S\), zero-padding \((U_i)_{i\in D}\) to \(S\) gives the exact Rayleigh quotient \(z(\mathbf1_DU)\). Thus \(\lambda_{\min}(B_S)\ge1/4\) suffices simultaneously for every subset, even after changing the heights or signs. A small eigenvalue alone need not have a witness among the allowed masks.

The following are binary64 minimum eigenvalues on the twelve replayed sets. Actual depth masks show how widely a subset score can differ from the full score. Retaining the deepest \(\lceil |S|/2\rceil\) sites, with ties resolved by physical index, gives the last two columns on reverse squares. All three of these proper subsets have decision-scale depth for \(c_1=1/100\).

| Prime / square base | Ordinary prime | Reverse square | Reverse prime | Ordinary square | Reverse square, deepest half \(z\) | Its \(\|f\|/N\) |
|---|---:|---:|---:|---:|---:|---:|
| 10009 / 103 | .609205 | .019592 | .597455 | .678756 | .451142 | .986281 |
| 100049 / 317 | .769224 | .006325 | .763877 | .791114 | .405165 | 1.031153 |
| 1032193 / 1009 | .968218 | .001984 | .967096 | .966130 | .501994 | .950197 |

At 103² the 51 deepest of the 57 reverse receivers give .020190, below even the full-set score .021172. At 317² the 158 deepest of 190 give .006649. Masking has no general monotonicity in these readings.

### Finite enclosures

The separate Arb checker takes the integer Paley symbols built by the frozen field constructors, exact zero initial states, rational floors and \(\eta=1/200\). It encloses the **exact mathematical orbits**. For a dyadic center it encloses one whole midpoint step at 192 bits by two complex ball DFTs and the true activation. A counting-norm error bound propagates by addition of at most \(\sqrt n\) times the largest new coordinate radius. Indeed the coordinate activation is 1-Lipschitz, \(\|K\|\le1\), and the midpoint map is nonexpansive. The positive warm factor also has scalar Lipschitz constant one, so each accumulated occupation interval includes its step's state error. Each hinge sign used in a test is resolved strictly off mark. The Fourier energy sum encloses the computed depth intervals and uses the exact side-specific positive signs.

* At 10009 ordinary and 103² reversed, the checker resolves the full endpoint sets (186 and 57 sites), the absence of interior positive visits there, and the example energy, hinge and depth tests. It encloses their respective scores in \((.7012932,.7012933)\) and \((.0211724,.0211725)\). The fresh frozen R297 2048-bit replay on 103² also returns uncentered defect .0309764310092 and affine return .991842814128 at shift 306.
* On **all four** small cells it encloses each live hinge and its score from \(t=5\) through \(t=15\). All forty scores through \(t=14\) exceed \(1/4\). At \(t=15\) only the reversed square is below. The first four-way live separation at this scale therefore holds on the exact orbits.
* On the exact ordinary 10009 terminal set it constructs \(B_S\) at 160 bits directly from the inverse transform of the integer signs. A numerical Cholesky factor supplies a candidate dyadic matrix \(L_0\). Arb bounds the maximum absolute row sum of \(B_S-I/2-L_0 L_0^*\) by \(1.36\cdot10^{-15}\) on this run (the replay asserts \(<10^{-10}\)). Symmetry bounds the spectral norm by the same row-sum bound. Consequently **every nonzero vector on these 186 sites** has \(z\ge1/2-10^{-10}>1/4\). This includes all actual restrictions without enumerating \(2^{186}\) masks. The other compression eigenvalues and the larger time sweeps in the tables are floating-point diagnostics.

### Where the uniform extension stalls

A bound available on any qualifying ordinary prime, without structured support, follows from the R297 entry estimate:
\[
 z(f)\ge1-\frac{\sqrt p+1}{n}\frac{\|f\|_1^2}{\|f\|^2}
      \ge1-\frac{\sqrt p+1}{n}|D|.
\]
For 1032193, even the count 150 in the replay is below \(3n/[4(\sqrt p+1)]\). At 10009 and 100049, the **actual** effective counts \(n j(f)\) for the full set are about 176 and 633; the sufficient cutoffs are about 37 and 118. The observed large gap at both orders uses signed cancellation lost by this bound.

Qualification gives \(|S|\theta^2\le\|x_b\|^2\le C_*\sqrt T\). Hence the preceding loss is at most
\[
 \frac{(\sqrt p+1) C_*\sqrt T}{\eta^2(4T-a)^2}
     \longrightarrow \frac{\sqrt2 C_*}{16\eta^2}
\]
for the displayed upper bound. In particular \(C_*<6\sqrt2\,\eta^2\) would suffice for the proposed inequality eventually for every subset. The assignment quantifies over arbitrary fixed qualifying parameters, including those outside this range. The finite compression proof needs a bound on its receiver-dependent matrix at each new prime. A sufficient unproved extension is \(B_S\succeq I/4\); the exact weaker requirement only tests the quadratic form of \(B_S-I/4\) on the weighted masks above the prescribed norm.

The R297 affine lower bound also stalls before the desired constant. On all three ordinary prime full receivers the recomputed right side of (5a) is zero. At 1032193 the maximum directed return is .026059498 and the minority squared mass is .496670488, although \(\Delta/\|f\|^2=.990524564\). More generally \(\|D_t\|\le\sqrt2\) bounds \((a_t-\sqrt{2b_*})_+^2/8\) by \(1/4\) even at the best shift. This bound is for the uncentered defect. Subtracting the strictly positive \(j(f)\) of any nonzero nonnegative depth leaves the certified lower estimate strictly below \(1/4\). The single-coset and progression bounds require their respective support hypotheses. None gives the missing cancellation for arbitrary weighted masks on qualifying primes. [Affine test](../coordination/drafts/round-296-affine-overlap-progression-gap.md) · [Single-coset bound](../coordination/drafts/round-296-ordinary-side-single-coset-gap.md)

## Signed consequence and its scale

Use the frozen R297 exterior identity with the same displacement and restriction:
\[
 -\langle Kf,\mathbf1_{D^c}U\rangle
 =\Delta(f)-\langle f,(I+K)U\rangle,\qquad f=\mathbf1_DU .
\]
Here \(D^c\) includes the other receivers. Qualification gives \(\|(I+K)U\|=o(N)\) and \(\|U\|=O(N)\). If the proposed bound held, the resulting **lower** bound on the left would be \(\|f\|^2/4+\|Jf\|^2-o(N^2)\). The identity alone provides no independent upper bound on that exterior work.

The unpaid original comparison is
\[
 \limsup_{M\to\infty}\limsup_{p\to\infty\ {\rm qualifying}}
 \frac{[\,U_{\mathcal R}-V_{\mathcal R}+\int_{\mathcal C} b_{d(y)}(y)\,dy-P_M^*\,]_+}{N}=0.
\]
The prime limit comes first at sufficiently large fixed \(M\). Both height-sorted crossing orientations include the zero-height partners. The quotient integral retains its sign. The full restored price \(P_M^*=\sum_S v_i\pi_i\) occurs once, including its timed warm debit, clipped prefix and signed deep rectangle. On exceptional primes the transferred leading expression retains \(+e_J[\tau]-\langle g_-,x_b-x_a\rangle+\langle v,K(a_{\rm mask}P_\Lambda U)\rangle\), where \(a_{\rm mask}\) denotes the original full mask. No independent term of this signed score has been paid by the exterior lower bound. Reverse-square (7) remains unverified. [R287 (7)](gpt-signed-high-component-crossings-287.md#exactly-which-part-of-the-original-high-levels-remains) · [Audited exterior and price accounting](gpt-independent-audit-297.md#what-reaches-the-original-receiver)

## Replay

From the repository root, run the two local companions. They set the numerical thread limits before loading NumPy/SciPy. The first checks the mission and frozen dependencies, calls the four-way endpoint routine, and scans the prefixes and masks. The second checks the outward enclosures. The final command reproduces the older independent uncentered control.

~~~sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
.venv/bin/python -B research/paley-299-general-receiver-gap.py
.venv/bin/python -B research/paley-299-receiver-interval.py
.venv/bin/python -B research/paley-297-independent-affine-coset-review-receiver.py
~~~

## Verdict

**Eventual prime proposition — open.** The quarter-gap distinguishes the full weighted receivers in the three four-way replays. The exact 10009 ordinary-prime receiver passes on every subset, and the exact 103² reverse receiver fails on its full set. The second statement refutes the corresponding field-and-side-uniform claim at that finite order. Neither result decides an eventual ordinary-prime quantifier.

**First obstacle — uniform signed cancellation on the actual weighted masks.** The small-prime matrix bound depends on the resolved receiver sites. Terminal energy bounds their number only up to a parameter-dependent constant at the critical scale, and R297's affine lower estimate cannot itself reach the centered quarter. The subfield calculation explains the observed reverse-square separation without supplying this missing prime estimate.

**First gate — unpaid.** Cofinal qualification remains unknown. R298's field-uniform linear envelope leaves the growing-energy branch open. Original R287 (7) and the ordinary prime theta limit remain open. This closes the diagnostic.
