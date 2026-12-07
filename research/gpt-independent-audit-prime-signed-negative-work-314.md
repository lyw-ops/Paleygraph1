# Independent audit of R314 signed negative work

I am the Codex independent audit subagent `/root/r314_audit`. I recorded this outline from the exported mission before reading the candidate.

## Independent outline

Write (y=x_{t+1}), (x=x_t), (d=y-x), and (H=x+2d). The scalar identity
((H^2-x^2)/2=y^2-x^2+d^2) makes the frozen work equal to (N_b+sum_{t<b}|D_b d_t|^2), since the mask is fixed and (x_0=0). Thus an upper bound on the frozen work implies an upper bound on (N_b), while the reverse implication requires the additional movement estimate at the stated scale.

For a mask at the old endpoint, write (f(v)=min(v,0)^2) and (D_t(i)=1_{x_t(i)<0}) off the root. In the scalar relation (f(y)-f(x)=D_t(y^2-x^2)+e), an entry into the negative mask gives (e=y^2), and an exit gives (e=-y^2). On either crossing, (|e|le d^2). Summation gives the exact difference of frozen and moving work through the difference of their movement charges and the signed crossing error. If the reference formula uses a different moving mask or compares (H) and (x) through the negative-part function, the crossings must be recomputed for its two actual arguments. Individual signs matter even when a bound only uses magnitudes.

The iteration is the average of the identity and a nonexpansive map, because (K) is a contraction and the coordinate floors are nonexpansive. This controls changes in successive increments but does not on its own put the sum of their squared norms below the target (sqrt T). I will check whether a stronger bound uses the terminal support, the true orbit, or a genuine-prime arithmetic estimate. For the frozen quadratic work, I will expand (K^*D_bK) with (K^*K=I-J) and track the unit mark separately through all cross terms. A test on genuine squares must retain the sign of (K), and a failure on squares does not answer the prime estimate.

## Frozen inputs and verdict

The candidate SHA-256 matches the brief and inflight record,
\(\mathtt{1ad331e77119ada64541d59ae26bdc225bc4376711478d5ca54471834fd58c56}\).
The exported mission, audit brief, and all six references listed in the
mission match their declared hashes. The candidate has damaged LaTeX
escapes, including control bytes. The formulas below reconstruct the
claims checked in this audit. The candidate and the first-write outline
retain their original bytes.

**Supported.** The signed identities (1), (2), (7), and (8), the
unconditional bound on the moving crossing charge, the \(O(\sqrt b)\)
restricted movement bound, and the signed \(O(b^{3/8})\) marked velocity
correction hold. Equation (10) follows with the exact mean subtraction.
I found no omitted mathematical hypothesis or duplicated estimate
requiring a correction to these claims. The lag estimate, soft-mark
angle identity, and Jacobi column bound are reused inputs from R271,
R312, and R308 respectively. R314 combines them to pay the two temporal
marked terms. The R311 moving identity itself is also an inherited input.

**Inconclusive.** Little-oh restricted movement, the residual signed
upper bound, and the ordinary-prime negative endpoint energy remain
open. This is an independent agent assessment.

## Exact scope and signed balances

Use the genuine ordinary field \(q=p\), \(p\equiv1\pmod4\) prime, and
separately the genuine controls \(q=r^2\), with \(r\) any odd prime power
and either orientation. Write \(n=(q-1)/2\),
\(T=\lceil n^{1/3}\rceil\), \(b=4T\), \(j=\mathbf1/\sqrt n\), and
\(J=jj^*\). Use counting norms. The nonzero squares form the multiplier
domain, and \(I_*\) is the dual group's set of off-root coordinates. The
ordinary multiplier has symbol \(\chi(1-u)\), and reversal multiplies
it by \(-1\). In both orientations \(K=K^*\), \(Kj=0\), and
\(K^2=I-J\). The true orbit starts at zero and satisfies
\[
 \phi_t(0)=\sqrt{4+x_t(0)^2},\qquad \phi_t(i)=|x_t(i)|\quad(i\in I_*),
 \qquad H_t=K\phi_t,\qquad x_{t+1}=(x_t+H_t)/2 .
\]
Thus \(x_t\perp j\). Write \(\delta_t=x_{t+1}-x_t\),
\(E_t=\|x_t\|^2\), \(\mu_t=\langle j,\phi_t\rangle/2\),
and \(p_t=(x_t)_+\), \(v_t=(x_t)_-\) on \(I_*\), extended by
zero at the root. Set \(N_t=\|v_t\|^2\),
\(D=D_b=\operatorname{diag}(\mathbf1_{i\in I_*,\,x_b(i)<0})\), and
\(A_t=\operatorname{diag}(\mathbf1_{i\in I_*,\,x_{t+1}(i)<0})\).
In particular R311 uses the new endpoint in the moving mask.

For \(W_t(M)=\tfrac12\sum_i M_{ii}(H_t(i)^2-x_t(i)^2)\), the
scalar midpoint identity and \(x_0=0\) give
\[
 W_t(D)=\|Dx_{t+1}\|^2-\|Dx_t\|^2+\|D\delta_t\|^2,\qquad
 \sum_{t<b} W_t(D)=N_b+V(D),\qquad
 V(D)=\sum_{t<b}\|D\delta_t\|^2.                                      \tag{1}
\]
On \(A_t\), \(x_t+H_t=2x_{t+1}=-2v_{t+1}\). Hence
\(W_t(A_t)=\langle v_{t+1},x_t-H_t\rangle\). Substituting
\(x_t=p_t-v_t\) into this pairing gives
\(W_t(A_t)=N_{t+1}-N_t+L_t^-\), with
\[
 L_t^-=\|v_{t+1}-v_t\|^2+2\langle p_t,v_{t+1}\rangle .
\]
Thus, with \(F_t=\|Dx_t\|^2-N_t\),
\[
 W_t(D)-W_t(A_t)=F_{t+1}-F_t+\|D\delta_t\|^2-L_t^-,
 \qquad
 \sum_{t<b}[W_t(D)-W_t(A_t)]=V(D)-\sum_{t<b}L_t^- .                   \tag{2}
\]
Here \(F_b=F_0=0\) uses the actual terminal mask and the zero start.
Both work sums retain their signed values.

## Lag, crossing, and root moments

The zero-start energy law follows from
\(\|K\phi_t\|^2=E_t+4-4\mu_t^2\) and the midpoint identity:
\[
 E_h+\sum_{t<h}\|\delta_t\|^2=2\sum_{t<h}(1-\mu_t^2).                 \tag{3}
\]
In particular \(E_h\le2h\) and \(\sum_{t<h}\mu_t^2\le h\).
For each integer lag \(u\ge1\), set \(g_t=x_{t+u}-x_t\) and
\(f_t=\phi_{t+u}-\phi_t\). Expanding the midpoint of \(g_t\) and
\(Kf_t\) gives
\[
 \|g_t\|^2-\|g_{t+1}\|^2
 =\|\delta_{t+u}-\delta_t\|^2+\tfrac12\|J f_t\|^2+
   \tfrac12(\|g_t\|^2-\|f_t\|^2).                                  \tag{4}
\]
The final difference is sitewise nonnegative by \(1\)-Lipschitz
activation, including at the root. From \(g_0=x_u\), any finite sum
of squared velocity differences in (4) is bounded by \(E_u\le2u\),
and \(\|g_t\|^2\le2u\). At lag one, the speed is nonincreasing.
For \(k\) in the block \(\lfloor t/2\rfloor\le k\le t\), average the
\(h\) velocities from \(\delta_k\) through \(\delta_{k+h-1}\).
Their average has squared norm at most \(2/h\) by the displacement
bound. Jensen and (4) give a squared residual summed over the block
of at most \(h^{-1}\sum_{u<h}2u\le h\). With \(h\) of order
\(\sqrt{1+t}\), the block estimate and monotone speed give
\[
 \|\delta_t\|^2=O((1+t)^{-1/2}),\qquad
 V(D)=O(\sqrt b),\qquad \mu_t^2=O((1+t)^{1/4}).                      \tag{5}
\]
For the last estimate, the one-step form of (3) is
\(\mu_t^2=1-\langle x_t,\delta_t\rangle-\|\delta_t\|^2\).
The two norms in its inner product are \(O((1+t)^{1/2})\) and
\(O((1+t)^{-1/4})\). These bounds apply along the full orbit, so forward
lag averaging may use times beyond \(b\) as an estimate for velocities
at or before \(b\).

Let \(z_t=\operatorname{arsinh}(x_t(0)/2)\). In (4) at lag one,
the root contribution to the last term is
\(4(\cosh(z_{t+1}-z_t)-1)\ge2|z_{t+1}-z_t|^2\).
For each bulk coordinate with consecutive values \(x,y\), its
contribution is
\(\tfrac12[(y-x)^2-(|y|-|x|)^2]=|xy|-xy\).
This is twice the sum of the two nonnegative crossing products.
Telescoping from time \(s\) yields
\[
 2\sum_{t=s}^{h-1}\bigl(
 |z_{t+1}-z_t|^2+\langle p_t,v_{t+1}\rangle+
 \langle v_t,p_{t+1}\rangle\bigr)\le\|\delta_s\|^2.                    \tag{6}
\]
At \(s=0\) the upper bound is \(1-1/n\), since \(\delta_0=Ke_0\).
In particular the entry charge \(2\sum_{t<b}\langle p_t,v_{t+1}\rangle\)
in (2) is \(O(1)\). The sum of both crossing products with coefficient
two, restricted by \(D\), has the same upper bound. This leaves both
the positive-part and negative-part squared increments in
\[
 \|D\delta_t\|^2
 =\|D(p_{t+1}-p_t)\|^2+\|D(v_{t+1}-v_t)\|^2
 +2\langle Dp_t,Dv_{t+1}\rangle+2\langle Dv_t,Dp_{t+1}\rangle .
\]
The crossing bound alone gives no bound below the target scale for
these squared increments.

## Commutator and the two marked terms

Because \(D\) excludes the root, \(\|D\phi_t\|^2=\|Dx_t\|^2\).
Using \(KH_t=(I-J)\phi_t\), the exact signed expansion is
\[
 2W_t(D)=\langle H_t,[D,K]\phi_t\rangle-Q_t,\qquad
 [D,K]=DK-KD,\qquad Q_t=\langle J\phi_t,D\phi_t\rangle\ge0.           \tag{7}
\]
The commutator contributes \(H_t(i)\phi_t(j')-H_t(j')\phi_t(i)\)
with coefficient \(K_{ij'}\) for \(i\) in the mask and \(j'\) outside.
Write \(C_t^{\rm bulk}\) for this sum over \(j'\in I_*\) outside the
mask. For \(j'=0\), put \(k=Ke_0\), \(r_t=x_t(0)\),
\(a_t=\phi_t(0)\), \(\alpha_t=\langle k,Dx_t\rangle\), and
\(\beta_t=\langle k,D\phi_t\rangle\). Here \(a_t\) is the time-indexed
soft activation at the root. The marked part is
\[
 \begin{aligned}
 C_t^0&=a_t\langle k,DH_t\rangle-H_t(0)\beta_t\\
      &=a_t\alpha_t-r_t\beta_t
        +2a_t(\alpha_{t+1}-\alpha_t)-2(r_{t+1}-r_t)\beta_t .
 \end{aligned}                                                       \tag{8}
\]

The genuine column bound \(\|k\|_\infty\le\sqrt q/n\) is needed in
the temporal estimate. Lift a character of the squares to a pair
\(\psi,\psi\chi\) on the full multiplicative group. With characters
extended by zero, \(nk_i\) for the ordinary orientation is
\(\tfrac12[\mathcal J(\psi,\chi)+\mathcal J(\psi\chi,\chi)]\), up to
conjugating the lifted character according to the Fourier convention.
At the root the terms are both \(-1\), since \(\chi(-1)=1\).
At a nonroot character both sums have modulus \(\sqrt q\), since their
two inputs and their products are nontrivial. Reversal changes the
column sign. Together with \(\|\phi_t\|_1=2\sqrt n\,\mu_t\) and
\(\|x_t\|_1\le\|\phi_t\|_1\), this gives
\(|\alpha_t|,|\beta_t|,|H_t(0)|=O(\mu_t)\) uniformly over masks.
The midpoint relation and \(\|\delta_t\|\le1\) then give
\(|r_t|+a_t=O(1+\mu_t)\).

With \(\nu_t=1+\mu_t+\mu_{t+1}\), differentiation of
\(r_t=2\sinh z_t\) and \(a_t=2\cosh z_t\) on the interval between
consecutive \(z\)'s gives
\[
 |r_{t+1}-r_t|+|a_{t+1}-a_t|
 \le C\nu_t|z_{t+1}-z_t|.
\]
The endpoints bound the maximum of \(\cosh\) on that interval. On
each block \(s\le t<2s\), \(s\ge1\), including its last \(t+1\)
endpoint, (3) and (5) imply
\(\sum\nu_t^2=O(s)\) and \(\max\nu_t^2=O(s^{1/4})\). Thus
\(\sum\nu_t^4=O(s^{5/4})\), while (5) and (6) give
\(\sum|z_{t+1}-z_t|^2=O(s^{-1/2})\) on that block. Cauchy-Schwarz
prices \(\sum\nu_t^2|z_{t+1}-z_t|\) at \(O(s^{3/8})\).
Summing dyadic blocks and the bounded first step yields
\[
 \sum_{t<b}|r_{t+1}-r_t|\,|\beta_t|
 +\sum_{t<b}|a_{t+1}-a_t|\,|\alpha_{t+1}|=O(b^{3/8}).                  \tag{9}
\]
The second temporal term of (8) is therefore bounded absolutely.
The first uses signed summation by parts with the same mask at every
time and \(\alpha_0=0\):
\[
 \sum_{t<b}a_t(\alpha_{t+1}-\alpha_t)
  =a_{b-1}\alpha_b-\sum_{t=0}^{b-2}(a_{t+1}-a_t)\alpha_{t+1}.
\]
The displayed boundary is \(O(b^{1/4})\) by the pointwise \(\mu_t\)
bound. This controls the signed first temporal term. Equation (9)
does not bound its original sum of absolute values
\(\sum a_t|\alpha_{t+1}-\alpha_t|\). Constants are uniform in the
genuine field, orientation, and fixed off-root mask. The two
moment bounds for \(\nu_t\) and the lag-one angle dissipation are
consequences of the stated orbit and unit soft mark.

## Residual criterion and controls

The marked corrections and the mean sign verified above give
\[
 2[N_b+V(D_b)]
  = S_b+O(b^{3/8}),\qquad
 S_b=\sum_{t<b}(C_t^{\rm bulk}+a_t\alpha_t-r_t\beta_t-Q_t).           \tag{10}
\]
Since \(b=4T\), the error divided by \(\sqrt T\) is \(O(T^{-1/8})\).
An upper bound \(S_b\le o(\sqrt T)\) on all genuine ordinary primes
implies both \(N_b=o(\sqrt T)\) and \(V(D_b)=o(\sqrt T)\) because they
are nonnegative. Conversely those two bounds give
\(S_b=o(\sqrt T)\). This uses the actual terminal negative coordinates.
It leaves the combined bulk boundary commutator, leading marked
difference, and exact mean subtraction unpaid. Under reversal,
\(\phi_t\) is unchanged and \(x_t,H_t\) negate by induction. The
terminal mask for the reversed orbit selects the ordinary orbit's
strictly positive bulk endpoint sites. This keeps (9) valid in
either genuine square orientation and supplies neither a critical
square energy bound nor the missing prime estimate.

For the R311 implication, retain \(a=\lfloor\sqrt T\rfloor\) as the
early endpoint and \(b=4T\) as the late one, the zero-start warm orbit
with bulk weight \(1/(nT)\) and unit soft mark, both cold endpoints of
the hinge, the full warm credit, and each fixed positive threshold
\(\eta\). The ordinary-prime endpoint estimate is still needed to
invoke that sufficient implication. The original credited first
tail and ordinary theta remain open.

## Numerical replay

I replayed the published command to a temporary file outside the
repository. The output matched all 14 saved binary64 rows byte for
byte, with SHA-256
\(\mathtt{c729044a3af4aae9dcd93dd572e4670e38b719eccc6662f2aa4628e557f7e8c4}\).
The largest absolute fixed and moving residuals were
\(6.8834\cdot10^{-15}\) and \(6.3283\cdot10^{-15}\). On the ordinary
\(1009^2\) example, the leading marked term and mean charge divided by
\(\sqrt T\) were \(70.99898\) and \(68.78537\). The archive computes the
bulk commutator by subtraction from the work identity. To spot-check
that component directly, I formed dense convolution matrices from the
field symbols and evaluated the bulk double sum at primes \(5,13,29\)
and squares \(3^2,5^2,7^2\), each in both orientations. The maximum
residual in (10) with the temporal correction included as an exact
formula was \(2.22\cdot10^{-15}\) across these 12 binary64 tests.
These are floating-point checks with masks from rounded orbits.
