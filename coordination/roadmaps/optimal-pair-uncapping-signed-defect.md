# Signed spectral defect at the actual theta endpoint

This note continues the first delayed-window estimate after [R220](../checkpoints/round-220.md). It gives an equivalent form of the sufficient static condition (S⁻) and outward finite checks of the capped LP used in (U). The argument is a Codex agent derivation awaiting independent mathematical review.

## A squared negative-spectrum test for (S⁻)

Let \(p\equiv1\pmod4\) be prime, \(n=(p-1)/2\) and \(T=\lceil n^{1/3}\rceil\). Use real even spectra and counting norms. Let \(U_\sigma=\ker P_{-\sigma}\) be the constant-plus-sign subspace, and let \(\mathcal C_\sigma\) be its nonnegative slice of mass \(\sqrt n\). The root is frequency zero, \(\vartheta_+=\vartheta(\overline H)\), \(\vartheta_-=\vartheta(H)\), and

\[
r_\sigma=\vartheta_\sigma/\sqrt n=\max_{u\in\mathcal C_\sigma}u_0,
\qquad r_+r_-=1,\qquad r_\sigma\asymp1.
\]

For a signed opposite vector \(v\) with root one put \(a(v)=\sqrt n\,\mathrm{mean}(v)\). Define the following fixed-mean defect at distance \(d/\sqrt T\) below the true endpoint:

\[
F_{p,\sigma}(d)=\sqrt n\inf\left\{
\|(v_{\rm bulk})_-\|_2^2:
v\in U_{-\sigma},\ v_0=1,\ a(v)=r_\sigma-d/\sqrt T
\right\}.
\]

Here \(x_-=\max(-x,0)\) coordinatewise. For sufficiently large primes both sign subspaces contain a nonconstant even positional direction, so the affine constraints are consistent for every real \(d\). In the notation of the [R24 fixed-mark defect](../../research/pinned-penalty-24.md), this is the ordinary norm \(D_p(1,r_\sigma-d/\sqrt T)^2\) wherever the mean there is positive. The change of variables is \(Y=\sqrt n\,v\). Each \(F_{p,\sigma}\) is convex by infimizing a convex cost on affine slices, and \(F_{p,\sigma}(0)=0\), using an optimal opposite spectrum rescaled to root one.

**Claim.** (S⁻), namely \(\mathcal E_p(8T)=o(n^{1/6})\), holds if and only if

\[
\forall d>0\text{ fixed},\qquad
F_{p,+}(d)\longrightarrow\infty
\quad\text{and}\quad
F_{p,-}(d)\longrightarrow\infty
\qquad(p\equiv1\bmod4).
\tag{1}
\]

This moves the static estimate to one signed affine slice at a time. In counting units, the required norm on that slice exceeds \(n^{-1/4}\) by a factor tending to infinity. The mean must use the actual endpoint \(r_\sigma\).

### Proof

For \(t>0\) introduce the two independent one-sided values

\[
R_{p,\sigma}(t)=\max_{u\in\mathcal C_\sigma}
\left[u_0-\frac{\|u_{\rm bulk}\|^2}{t}\right].
\]

At \(t=T\) the maximum is positive for all sufficiently large \(p\). The basic Jacobi feasible row from R220 has root bounded below by a positive constant and bounded squared norm. For all \(t\) with positive maximum, the exact dual is

\[
R_{p,\sigma}(t)=\inf_{v\in U_{-\sigma},\ v_0=1}
\left[a(v)+\frac{t}{4}\|(v_{\rm bulk})_-\|^2\right].
\tag{2}
\]

Indeed \(\langle u,v\rangle=a(v)\) on the affine subspace of the primal. The mass and subspace multiplier ranges over \(U_{-\sigma}\). Maximizing the Lagrangian on the nonnegative orthant requires \(v_0\ge1\) and gives the bulk term \(t\|(v_{\rm bulk})_-\|^2/4\) by optimizing each coordinate. The uniform spectrum is strictly positive in the primal affine slice, giving strong duality. If \(v_0>1\), scaling by \(\alpha=1/v_0\) reduces the objective to at most \(\alpha\) times its previous value, since the mean term is linear and the bulk term has degree two. The previous value is positive by weak duality. Thus the infimum admits the constraint \(v_0=1\).

For two cone witnesses, \(\|u_+-u_-\|^2=(\|u_+\|^2-1)+(\|u_-\|^2-1)\) and each summand is nonnegative. Since \(r_\sigma\asymp1\) and \(r_+r_-=1\), a product loss \(o(T^{-1/2})\) is equivalent to the two individual root shortfalls being \(o(T^{-1/2})\). The root squares are bounded and \(\sqrt T\asymp n^{1/6}\). It follows that (S⁻) is equivalent to \(r_\sigma-R_{p,\sigma}(T)=o(T^{-1/2})\) on both signs. In one direction use the witnesses for (S⁻) in the two maxima. In the other, both nonnegative costs \(r_\sigma-u_0\) and \(\|u_{\rm bulk}\|^2/T\) are bounded by the regularized gap for its maximizer.

If (S⁻) holds, take those near-optimal cone witnesses. For any signed row at the prescribed mean and any fixed \(d>0\), complementary pairing gives

\[
\frac{d-o(1)}{\sqrt T}
\le u_0-a(v)
\le \|u_{\rm bulk}\|\,\|(v_{\rm bulk})_-\|.
\]

Consequently \(F_{p,\sigma}(d)\ge (d-o(1))^2\sqrt n/(T\|u_{\rm bulk}\|^2)\to\infty\), since \(\|u_{\rm bulk}\|^2=o(\sqrt T)\) and \(T^{3/2}/\sqrt n\to1\).

Conversely, (2) gives

\[
\sqrt T\bigl(r_\sigma-R_{p,\sigma}(T)\bigr)=
\sup_{d\ge0}\left[d-\frac{T^{3/2}}{4\sqrt n}F_{p,\sigma}(d)\right].
\tag{3}
\]

The endpoint \(d=0\) gives zero and the negative \(d\)'s contribute at most zero. Fix \(d_0>0\). By (1) the bracket at \(d_0\) is eventually negative. Convexity and \(F(0)=0\) make \(F(d)/d\) nondecreasing on positive \(d\), so for every \(d\ge d_0\) the bracket is nonpositive. On \([0,d_0]\) it is at most \(d_0\). Sending \(d_0\downarrow0\) proves the two required little-oh estimates.

The unscaled gap \(r_\sigma-R_{p,\sigma}(T)\) is at most \(r_\sigma-\vartheta_\sigma(c)/\sqrt n+c/T\), because a capped feasible row has \(\|u_{\rm bulk}\|^2\le c\). This is the connection with `cand:optimal-pair-uncapping`. Finding bounded \(F_{p,\sigma}(d)\) at a fixed positive \(d\) on a cofinal prime subsequence would refute (S⁻) on that subsequence. The original credited tail would still require its own test.

In a finite floating-point normalization check at \(p=13,29,97\), the two quadratic values in (2) agreed within \(2.2\times10^{-15}\) on both signs at \(t=T\). The equality and the implication (1) are algebraic and do not depend on this check.

### What a bounded signed defect would force

Suppose that along a cofinal prime subsequence the fixed \(d>0\) test in (1) has signed rows \(v\) with \(\|(v_{\rm bulk})_-\|\le M n^{-1/4}\) for a constant \(M>0\). Let \(u\in\mathcal C_\sigma\) be any witness satisfying \(u_0\ge r_\sigma-d/(2\sqrt T)\). For any \(L_p\ge1\) with \(L_p=o(n^{1/6})\), split the bulk of \(u\) into \(h=\min(u,L_p/\sqrt n)\) and \(w=(u-L_p/\sqrt n)_+\), both extended by zero at the root. Since \(\|h\|^2\le L_p\), the opposite pairing forces

\[
\left\langle w,(v_{\rm bulk})_-\right\rangle
\ge\frac{d}{2\sqrt T}-M\sqrt{L_p}\,n^{-1/4}
=\frac{d/2-o(1)}{\sqrt T}.
\]

In particular \(\|w\|^2\ge (d^2/(4M^2)-o(1))n^{1/6}\), and its support has size at most \(n/L_p\). R220 Proposition 4.1 gives

\[
\frac{2\|P_{-\sigma}w\|^2+\|Jw\|^2}{\|w\|^2}
\le\frac{\sqrt{L_p}+u_0}{\|w\|}=o(1).
\]

The defect in this pairing can also be restricted to its own large coordinates. For any fixed \(0<\beta<d/2\), deleting the coordinates with \((v_i)_-<\beta n^{-2/3}\) costs at most \(\beta n^{-2/3}\|w\|_1\le\beta n^{-1/6}\). At most \(M^2\beta^{-2}n^{5/6}\) coordinates survive by the squared negative-norm bound. The pairing on the surviving coordinates remains at least \((d/2-\beta-o(1))/\sqrt T\). An arithmetic approach can target this overlap between the large coordinates of an actual near-optimal cone witness and the defect of the same signed row whose mark and mean are prescribed.

## Certified fixed-cap losses

Let \(\vartheta_\sigma(c)\) denote the ordinary support LP with a bound \(0\le\widehat F(k)\le c\) at each nonzero frequency. The verifier reads exact even integer rows on both supports. For a primal row of identity coefficient \(S\), it uses Arb Fourier enclosures to choose a nonnegative integer \(h\) such that

\[
0\le \widehat F(k)+h\le c(S+h)\quad(k\ne0).
\]

The normalized row \((F+h\delta_1)/(S+h)\) supplies a lower bound. For each rounded signed opposite row \(V\) with \(\widehat V(0)>0\), complementary support gives the upper bound

\[
\vartheta_\sigma(c)\le
\frac{nV(1)+c\sum_{k\ne0}(-\widehat V(k))_+}{\widehat V(0)}.
\]

The same signed row majorizes the entire cap curve by an affine line. Intersecting this line with a certified lower bound on \(\vartheta_\sigma\) gives a lower bound on the smallest real cap admitting the full uncapped value. Primal witnesses at the other sign also bound \(\vartheta_\sigma\) from above by the complementary product identity.

| \(p\) | Cap | Relative product loss, outward interval | Absolute minus-theta loss, outward interval |
| ---: | ---: | --- | --- |
| 997 | 7 | \([0.0005194025366,\ 0.0005194025401]\) | \([0.0114928335395,\ 0.0114928335876]\) |
| 997 | 8 | \([0.0000495446764,\ 0.0000495446803]\) | \([0.0010962763816,\ 0.0010962764366]\) |
| 997 | 9 | \([0,\ 5\cdot10^{-13}]\) | \([0,\ 9.9\cdot10^{-12}]\) |
| 22769 | 8 | \([0.0002682537556,\ 0.0002682537586]\) | \([0.0284556609135,\ 0.0284556612523]\) |
| 22769 | 11 | \([0,\ 1.6\cdot10^{-12}]\) | \([0,\ 1.697\cdot10^{-10}]\) |

At cap 8 the certified plus-side losses are at most \(1.01\cdot10^{-11}\) and \(1.717\cdot10^{-10}\), respectively. The cap-8 dual lines give lower bounds \(8.1297033255174\) and \(9.1797903937533\) for the least cap attaining the full minus-theta value. These are finite comparisons. (U) allows a cap depending on \(p\) and asks for a cofinal asymptotic rate.

The proposals used dense HiGHS at 997 and the R220 column-generation basis at 22769. The saved integer rows suffice to replay the certificate without either optimization. The verifier checks the support, root and outward inequalities at 192-bit Arb precision. Replaying at 256 bits returned identical displayed intervals. An independent rational cosine enclosure using `theta.cosine_intervals` also confirmed the cap-8 product loss at 997.

```sh
.venv/bin/python -B research/paley-uncapping-cap-loss.py \
  --verify research/paley-uncapping-cap-loss-witnesses.json
```

[Verifier](../../research/paley-uncapping-cap-loss.py) · [Saved integer rows](../../research/paley-uncapping-cap-loss-witnesses.json) · [R220 capped dual and audit](../../research/gpt-isolated-audit-220.md#b-proof-report)
