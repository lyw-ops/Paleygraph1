# A dyadic energy test for the genuine square comb margin

R312 research draft by the Codex research worker. The critical terminal
lower bound remains open. An exact soft-mark lag estimate gives a new
sufficient condition in terms of the ordinary cold energies at dyadic
prefix lengths. Conversely, any failure of the critical terminal bound
forces a quantitative energy cost across late dyadic scales. The signed
comb sum also diverges unconditionally, which gives a growing multiple
of the (1/r) lower bound for the positive endpoint energy.

## Scope and genuine square arithmetic

Let (r) be an odd prime power, (q=r^2), (n=(q-1)/2), and
(H=(\mathbb F_q^\times)^2). Work on the cyclic group \(\widehat H\)
with its counting inner product and mark (0). The ordinary (K) is the
real symmetric multiplier with symbol (\chi(1-u)) on (H), where
\(\chi\) is the quadratic character, extended by zero. Its symbol is zero
at (1) and belongs to \(\{-1,1\}\) elsewhere. Write
(j=\mathbf 1/\sqrt n), (J=jj^*), and
\(\Pi_\pm=(I-J\pm K)/2\). Then (Kj=0) and (K^2=I-J).

Use (x_0=0), \(2x_{t+1}=x_t+K\phi_t\),
\(\phi_t(0)=\sqrt{4+x_t(0)^2}\) and \(\phi_t(i)=|x_t(i)|\) for (i\ne0).
Let (E_t=\|x_t\|^2), (V_h=\sum_{t<h}\|x_{t+1}-x_t\|^2),
\(\mu_t=\langle j,\phi_t\rangle/2\), and
\(z_t=\operatorname{arsinh}(x_t(0)/2)\). Let (P_t\) and (N_t\) be the sums
of the squared positive and negative parts of (x_t\) over (i\ne0\).
The map (x\mapsto\phi(x)\) is even, so iterating from zero with \(-K\)
negates the entire orbit. In particular (N_t[-K]=P_t[K]\).

The annihilator (C\) of (\mathbb F_r^\times\) in (\widehat H\) has
(m=(r+1)/2\) sites and includes the mark. Each nonzero element of
\(\mathbb F_r\) is a square in \(\mathbb F_q\), hence (K\) acts as
(I-J\) on the range of averaging all translates by (C\). Put
\(\beta=(r-1)/\sqrt n=\sqrt n/m\) and (k=Ke_0\).
The two-lift Jacobi formula for each (i\ne0\) gives \(|k_i|\le r/n\).
Indeed, the lifts of (i\) to (\mathbb F_q^\times\) are \(\nu,\nu\chi\),
and (nk_i=(\mathcal J(\nu,\chi)+\mathcal J(\nu\chi,\chi))/2\), up to
conjugating both lifts depending on the Fourier convention. Both sums have
modulus (r\) by the Gauss product formula. At the mark the two sums
are \(-1\), giving (k_0=-1/n\). Coset averaging gives
\(\sum_C k_i=1-m/n\). Since \((m-1)r/n=1-(m-1)/n\), this forces
(k_i=r/n\) on every nonmarked site of (C\).
[Square witness normalization in R308](gpt-review-direct-optimizer-energy-308.md#the-square-witnesses-and-their-two-contacts)

The genuine nonnegative witnesses are (A=\beta\mathbf1_C\) and
(B=j+\beta\Pi_-e_0\). They satisfy (KA=A-j\), (KB=j-B\),
(A_0=\beta\), and (B_0=1/\beta\) because \((\Pi_-)_{00}=1/2\).
Off the mark, \(B_i=\frac{r}{r+1}\frac{1-nk_i/r}{\sqrt n}\ge0\).
In particular (B_i=0\) on (C\setminus\{0\}\).

## Exact signed comb identity and terminal charge

Write (S_h=\sum_{i\in C\setminus\{0\}}x_h(i)\). All (x_t\) are centered.
Pairing the recursion with \(\mathbf 1_C\) gives the signed injection
\[
 \sum_C(x_{t+1}-x_t)= e^{-z_t}+
     \sum_{i\in C\setminus\{0\}}(x_t(i))_- -\mu_t/\beta .       \tag{1}
\]
Here (e^{-z_t}=(\phi_t(0)-x_t(0))/2\). Pairing instead with (A-B\)
adds the reciprocal marked activation and two nonnegative bulk charges.
More precisely, if (a_t^\pm=(\phi_t\pm x_t)/2\), then
\[
 \langle A-B,x_{t+1}-x_t\rangle
 =\langle A,a_t^-\rangle+\langle B,a_t^+\rangle-2\mu_t.
\]
The marked part of the two pairings is
\(\beta e^{-z_t}+e^{z_t}/\beta=2\cosh(z_t-\log\beta)\).
The midpoint squared-norm identity and \(\|\phi_t\|^2=E_t+4\) give
\(E_h+V_h=2\sum_{t<h}(1-\mu_t^2)\). Thus
\[
 \beta S_h\ge 2\sum_{t<h}\bigl(\cosh(z_t-\log\beta)-1\bigr)
       +(E_h+V_h)/2+\sum_{t<h}(1-\mu_t)^2
       +\langle B-\beta e_0,x_h\rangle .                     \tag{2}
\]
The relevant centered component of (B-\beta e_0\) equals
\(-\beta\Pi_+e_0\), whose squared norm is at most \(\beta^2/2\).
Completing the square against (E_h/2\) costs at most \(\beta^2/4\).
For (h\ge1\), (V_h\ge\|x_1\|^2=1-1/n\). Therefore
\[
 \beta S_h\ge 2\sum_{t<h}\bigl(\cosh(z_t-\log\beta)-1\bigr)
             +\frac{r-2}{r^2-1}
 \ge \sum_{t<h}(z_t-\log\beta)^2+\frac{r-2}{r^2-1}.          \tag{3}
\]
In particular (S_h>0\) and (P_h\ge S_h^2/(m-1)\). This is the
R311 witness calculation at the actual endpoint.
[R311 derivation](gpt-one-sided-cold-energy-reduction-311.md#genuine-square-orders)

## Soft-mark lag estimate

For an integer lag (u\ge1\) set (D_t=x_{t+u}-x_t\) and
(G_t=\phi_{t+u}-\phi_t\). The exact midpoint identity gives
\[
 \|D_t\|^2-\|D_{t+1}\|^2
  =\|D_{t+1}-D_t\|^2+\tfrac12\|JG_t\|^2
     +\tfrac12(\|D_t\|^2-\|G_t\|^2).
\]
The last parenthesis is nonnegative sitewise by the Lipschitz property
of the activation. At the mark it is exactly
\[
 (2\sinh z_{t+u}-2\sinh z_t)^2-(2\cosh z_{t+u}-2\cosh z_t)^2
   = 8\bigl(\cosh(z_{t+u}-z_t)-1\bigr).
\]
Consequently, for every integer (N\ge1\), telescoping from (D_0=x_u\)
proves
\[
 2\sum_{t<N}(z_{t+u}-z_t)^2
 \le 4\sum_{t<N}(\cosh(z_{t+u}-z_t)-1)\le E_u.             \tag{4}
\]
The angle form needs no upper bound on the mark and holds for every lag,
even when the interval compared is longer than the lag.

Let (a_u=u^{-1}\sum_{t<u}z_t\). Taking (N=u\) in (4) gives
\[
 |a_{2u}-a_u|\le\frac{1}{2\sqrt2}\sqrt{E_u/u} .             \tag{5}
\]
Let (T=\lceil n^{1/3}\rceil\), (b=4T\), and (L\) the largest power of
two at most (b\). For a power of two (d\le L\), put
\[
 \mathcal E(d,L)=\sum_{\substack{d\le u<L\\u\text{ a power of }2}}
                           \sqrt{E_u/u}.
\]
Jensen in (3) restricted to the first (L\) times gives
\(\beta S_b\ge L|a_L-\log\beta|^2\). Iterating (5) and applying the
endpoint Cauchy inequality proves
\[
 \boxed{\displaystyle
  P_b\ \ge\ \frac{L^2}{\beta^2(m-1)}
    \left[|\log\beta-a_d|-\frac{1}{2\sqrt2}\mathcal E(d,L)\right]_+^4 .}
                                                                    \tag{6}
\]
The prefactor is comparable to \(\sqrt T\) uniformly for all sufficiently
large (r\), since (b/2<L\le b\), (m\asymp r\) and (T\asymp r^{2/3}\).
The left side is the genuine terminal (P_b\), even though the test uses
energies of earlier cold states. The same proof gives (6) for any (b\ge1\)
with its corresponding (L\).

## Fixed-depth input, consequences, and the missing estimate

For the following limits use the fixed-depth averaged mark conclusion
of R197 for all prime powers (q\equiv1\pmod4\). Its order of limits is
important. For each fixed positive bulk floor parameter \(\tau\), the
marked value at each fixed time tends to zero as (q\to\infty\), with
weight (\tau/n\) off the mark and weight one at the mark. To pass to the
zero floor at fixed time, two maps at the same input differ in norm by
at most \(\sqrt\tau\), since the bulk activation changes by at most
(2\sqrt{\tau/n}\) per coordinate and the map is a midpoint. Both maps
are nonexpansive. Their time-(t\) states from zero differ by at most
(t\sqrt\tau\). Take the field limit at fixed (t,\tau\) and then
\(\tau\downarrow0\). It follows that (a_d\to0\) for each fixed (d\),
uniformly in the sense of a limit over all odd prime powers (r\to\infty\).
This use requires no growing-depth version of R197.
[R197 fixed-depth review](native-claude-review-iteration-parity-197.md#5-field-orders)
· [Earlier fixed-depth zero-floor transfer](gpt-review-abel-sign-cone-303.md)

**Unconditional endpoint strengthening.** As (r\to\infty\), (S_b\to\infty\)
and (rP_b\to\infty\). In fact, for each fixed positive integer (d\),
(3) and fixed-depth cancellation give
\[
 \liminf_{r\to\infty}S_b\ge
 \frac{2d}{\sqrt2}\bigl(\cosh(\log\sqrt2)-1\bigr)>0.
\]
Since (d\) is arbitrary, (S_b\to\infty\), and (rP_b\to\infty\) follows
from (m-1=(r-1)/2\). This argument proves no rate of divergence. Reflection
also gives (rN_b[-K]\to\infty\).

**Sufficient energy estimate.** It would suffice to prove
\[
 \lim_{d\to\infty,\ d\text{ dyadic}}\ \limsup_{r\to\infty}
        \mathcal E(d,L) < 2\sqrt2\log\sqrt2 .                 \tag{7}
\]
For example, absolute constants (C,\delta>0\) with
(E_u\le C(u^{1-\delta}+u^2/r)\) through (u=L\) would prove (7).
Indeed, summing on the dyadic scales gives
\(\mathcal E(d,L)\ll_{C,\delta}d^{-\delta/2}+\sqrt{b/r}\).
One can first choose a sufficiently large fixed (d\) and then apply
fixed-depth cancellation. No upper bound on (E_u\) of this form has been
proved here.

**Necessary energy cost of terminal failure.** If (P_b=o(\sqrt T)\)
along a cofinal genuine-square subsequence, then (S_b/b\to0\) there by
Cauchy. By (3) and (L>b/2\), (a_L-\log\beta\to0\). Thus for every fixed
power of two (d\), (5) and (a_d\to0\) force on that subsequence
\[
 \liminf_{r\to\infty}\mathcal E(d,L)\ \ge\ 2\sqrt2\log\sqrt2 . \tag{8}
\]
By a diagonal choice of dyadic (d=d(r)\to\infty\), the same lower bound
up to (o(1)\) holds for a growing initial cutoff. As there are at most
\(\log_2 b\) summands, some dyadic (u\ge d(r)\) must obey
(E_u/u\gg (\log b)^{-2}\). This is a condition on the total prefix
energy at an actual scale along the zero-start orbit. The elementary
bound (E_u\le2u\) cannot exclude it, and the R311 cap argument supplies a
lower bound on a prefix maximum. A prefix lower bound gives no upper
estimate of (7).

The first missing input on this route is the upper estimate (7) or a
stronger horizon-uniform energy bound implying it. Neither (P_b\gg\sqrt T\)
nor a cofinal genuine-square counterexample has been established. The
ordinary-square (N_b=o(\sqrt T)\) upper control and the genuine-prime
estimate remain open. There is no new finite replay in this draft.
