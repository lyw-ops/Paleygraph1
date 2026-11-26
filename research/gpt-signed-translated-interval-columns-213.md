# R213. Signed columns in affine intervals over prime fields

Research worker assessment for `signed-translated-interval-columns`. The R212 coordinator record (SHA-256 `84aef86a1688c29de38ad9e4824a27049db699dc5c2f74b2440e398fc8771904`) and all seven inputs match the exported digests. The primary source is Fouvry–Kowalski–Michel–Sawin, *Bilinear forms with trace functions*, arXiv:2511.09459v4. The local PDF has SHA-256 `c27acc820915d0fe8de7e8b814b7940f4160adcd72a256a3217943d54abed3be`, as recorded in R211.

## Where the translation enters

Theorem 1.3(2), pp. 4–5, states a Type II bound on a dyadic interval anchored at scale N. Section 7.2, pp. 34–37, first removes the arbitrary second weight by Cauchy–Schwarz. The shift by a product of two small integers then takes place inside an unweighted interval sum. Lemma 7.3 bounds a weighted second moment using collisions of ratios of an interval integer and a small denominator. The divisor proof as printed uses the size of the integer representative. The conclusion below uses a separate uniform count for a translated interval. Proposition 7.4(2) and Proposition 9.2(2) concern complete sums, hence have no interval center parameter. [Fixed primary paper](https://arxiv.org/pdf/2511.09459v4#page=32)

Let $p\equiv1\pmod4$ be prime, $Q=(\mathbb F_p^\times)^2$, and $K\subset Q$ with $x-y\in Q$ for all distinct $x,y\in K$. Write $k=|K|$, $k\ge c\sqrt p$, $k(k+1)\le(p-1)/2$. Set $\chi(0)=0$ and $\tau(z)=\sum_s\chi(s(s-1)(s-z))$. Use $T_{xy}=\tau(y/x)$ for $x\ne y$, with $T_{xx}=0$. Fix $C,c>0$. For $N=\lfloor C\sqrt p\rfloor$, every $a\in\mathbb F_p$, $d\in\mathbb F_p^\times$, and $U\subset K\cap d(a+[1,N])$, the translated Type II argument gives
$$
             \|T_{K,U}\|_{2\to2}\ll_{C,c}p^{1-1/288}.                 \tag{1}
$$
The cancellation argument also works for arbitrary row labels of the same size and arbitrary column weights on the ambient interval. For actual clique columns a separate difference-character estimate below gives $|U|\ll_{C,\epsilon}p^{11/24+\epsilon}$. This limits what the enlarged support class can accomplish on the residual clique problem.

## The collision estimate at the amplification scale

Use $H$ for the small denominator scale (FKMS use $U$), reserving $U$ for physical columns. Let $1\le H\le L$, $2H<p$, and $J=A+[1,L]$ in integer lifts. Define
$$
 E(J,H)=\#\{H\le u_1,u_2<2H,\ n_1,n_2\in J:
                           u_2 n_1\equiv u_1 n_2\pmod p\}.
$$
Uniformly in the integer $A$,
$$
 E(J,H)\ll (1+HL/p)HL\log(2H).                                      \tag{2}
$$
For each fixed pair of denominators put $n_i=A+t_i$, $g=\gcd(u_1,u_2)$. The integer $z=u_2t_1-u_1t_2$ has $|z|\le 2HL$ and belongs to one residue class $A(u_1-u_2)\bmod p$. There are at most $1+4HL/p$ possible integers. For each, the solutions to the linear equation, if any, form a line of step $(u_1/g,u_2/g)$, so there are at most $1+Lg/\max(u_1,u_2)$. Finally
$$
 \sum_{u_1,u_2\sim H}\gcd(u_1,u_2)
 \le\sum_{h<2H}h\lfloor 2H/h\rfloor^2\ll H^2\log(2H).
$$
The sum of the unit terms is $O(H^2)\le O(HL)$. This proves (2), including pairs with $n_i\equiv0$. The diagonal pairs already cost order $HL$. If $HL\gg p$, Cauchy–Schwarz on the $p$ ratio buckets also gives $E\ge (HL)^2/p$ for integral $H$. The small-product range matters.

There is an actual failure of the *old lift bound*. Take $A=(p-1)/2$, distinct odd $u_i\sim H$, and $n_i=(p+u_i)/2\in J$ for $L\ge2H$. Both ratios equal $1/2$ modulo $p$, while $(u_2n_1-u_1n_2)/p=(u_2-u_1)/2$ can have order $H$ even when $HL/p=o(1)$. Thus the uncentered integer quotient in the printed divisor argument need not be $O(1+HL/p)$. This bucket's order-$H^2$ pairs fit inside (2). They obstruct that intermediate bound and supply no signed prime counterexample.

## Reassembling Type II with both weights arbitrary

Take a bounded trace function $F$ as in FKMS Definition 1.2 and Theorem 1.3(2), multiplicative exponents both one. Write $I=A+[1,N]$, $\mathcal M\subset\mathbb F_p^\times$, $M=|\mathcal M|$. For complex $\alpha,\beta$, Cauchy–Schwarz in $n$ bounds the squared bilinear form by $\|\beta\|_2^2\sum_{n\in I}|\sum_m\alpha_m F(mn)|^2$. In the expansion, ratios $m_1/m_2\in D$ cost $O(|D|\|F\|_\infty^2 N\|\alpha\|_2^2)$, by Cauchy–Schwarz on each multiplicative matching. Here $D$ is FKMS's bounded exceptional ratio set from §§8–9. Let $S$ be the sum on the other pairs.

Take $V=p^{3/(2\ell)}$, $H=\lfloor N/(10V)\rfloor$, with fixed integer $\ell\ge2$ in the range
$$
            10 V\le N\le p^{1/2+3/(4\ell)},\qquad M,N\le p.         \tag{3}
$$
In particular $N^2/V\le p$, $H\asymp N/V$, and $H\ge1$. Average the substitutions $n'=n+uv$ with $u\in[H,2H)$, $v\in[V,2V)$ integral. The new $n$ lies in $J=[A+1-\lceil4HV\rceil,A+N]$ of length $L\asymp N$. Then $HL\ll p$ and $H\le L$. Write $r=n/u$, $s_i=u m_i$ in the field. The arguments of the two functions are exactly $s_i(r+v)$, and the exceptional-ratio test is still $s_1/s_2\notin D$.

For precision about the endpoints, impose $n+uv\in I$ for each fixed $u,n$. It cuts the permitted $v$ down to an integer subinterval. Expand its indicator on a cyclic group of length $P=\lceil4V\rceil+1$. With frequencies $|j|\le P/2$ (one per residue) the normalized coefficients have modulus $\ll(1+|j|)^{-1}$ by the geometric series. Taking absolute values outside the inner $v$ sum costs $O(\log(2P))$ and a maximum over a *common* phase $e(jv/P)$, where $e(z)=\exp(2\pi i z)$. This gives the translated counterpart of the Fourier cutoff on FKMS p. 34. No regularity of $\beta$ is involved. Lifts may cross $p$ since the kernel is periodic. A physical zero column is omitted by setting its coefficient to zero. The completed sums allow $r=0$.

For all triples $(r,s_1,s_2)$ sum $|\alpha_{m_1}\alpha_{m_2}|$ over the indicated representations to obtain $\nu$. Its first moment is $\ll HNM\|\alpha\|_2^2$. Extend $\alpha$ by zero to the multiplicative group. In the second moment, fixing a colliding $(u_1,n_1,u_2,n_2)$ leaves the row matching $m_i'=(u_1/u_2)m_i$ independently for $i=1,2$. The sum over these rows is
$$
 \left(\sum_m |\alpha_m\alpha_{(u_1/u_2)m}|\right)^2\le\|\alpha\|_2^4 .
$$
Dropping the ratio exclusion here only increases the bound. Thus $\sum\nu^2\ll HN\log(2H)\|\alpha\|_2^4$ by (2). In particular there is no $\ell^\infty$ hypothesis and no loss of a factor $M$.

In Hölder's inequality use the first moment with exponent $1-1/\ell$, the second with $1/(2\ell)$, and the complete $2\ell$-moment of the inner $v$ sum with $1/(2\ell)$. Keep $s_1/s_2\notin D$ in the complete moment. On expansion each tuple $\mathbf v$ has a coefficient of modulus one. Its complete sum is precisely FKMS $\Sigma_{\rm II}^{(D)}(\mathbf v)$ from p. 33, with $r\in\mathbb F_p$, $s_i\ne0$. The cutoff and $\nu$ have already been removed. Putting $Z=\sum_{\mathbf v\in[V,2V]^{2\ell}}|\Sigma_{\rm II}^{(D)}(\mathbf v)|$, this gives
$$
 |S|\ll_\epsilon p^\epsilon\|\alpha\|_2^2
 \frac{(HNM)^{1-1/\ell}(HN)^{1/(2\ell)}}{HV}Z^{1/(2\ell)}
 \ll_\epsilon p^\epsilon\|\alpha\|_2^2 MN
 \left(\frac{Z}{M^2N^2V^{2\ell-1}}\right)^{1/(2\ell)}.
$$
FKMS Proposition 9.2(2) and Proposition 7.4(2), eq. (7.10), give $Z\ll p^{9/2+2/\ell}$ for this $V$. Consequently the bound for $|\sum_{m,n}\alpha_m\beta_n F(mn)|$ is
$$
 \ll_\epsilon p^\epsilon\|\alpha\|_2\|\beta\|_2 (MN)^{1/2}
 \left[M^{-1}+\left(\frac{p^{3/4+7/(4\ell)}}{MN}\right)^{1/\ell}\right]^{1/2}.       \tag{4}
$$
The implied constants also depend on $\ell$ and the sheaf complexity. This is a deduction for translated intervals from the proof and (2). The printed theorem alone gives (4) on its stated support. Bounds become power-saving against the trivial weight bound when $M$ grows polynomially and $MN$ exceeds $p^{3/4+7/(4\ell)}$ by a fixed power, within (3). [FKMS, §§7–9](https://arxiv.org/pdf/2511.09459v4#page=34)

For (1) take the ordinary Legendre middle extension with coefficient prime 2, normalized by the unramified constant $p^{-1/2}$. The smooth trace is $F(z)=-\tau(z)/\sqrt p$. The rank is two, the three singularities are tame, and the geometric group $\mathrm{SL}_2$ acts irreducibly and is non-solvable. Smooth weight zero and weights at most zero on the middle extension give FKMS's weight condition. Complexity is bounded independently of $p$. At 1 the normalized nodal trace is $1/\sqrt p$ for the eligible primes. Restricting $-\sqrt p F$ to physical rows and columns and setting coincident labels to zero therefore changes the unnormalized operator norm by at most one. [R212 audit of normalization](gpt-isolated-audit-212.md#signed-type-ii-deletion-and-the-next-test)

Take $\mathcal M=d/K$, $M=k$ and transport the conjugated test vector on $K$ to these distinct row labels. Transport the column vector to $n=a+t$ with $y=dn$, zero-padding to the full interval. For large $p$ its residues are distinct, and $mn=y/x$. This transport is an equivalent reformulation of the original bilinear form up to the stated sign, normalization and diagonal. It does not turn $m(a+t)$ into a fixed sheaf translate of $mt$, since the additive shift in the argument is $ma$.

With $\ell=12$, $V=p^{1/8}$, $H\asymp_C p^{3/8}$ and $HL\asymp_C p^{7/8}$. For fixed $C>0$, (3) holds eventually since $10p^{1/8}\le N\le p^{9/16}$. Pad even a one-column input to this $N$. Then $MN\asymp_{C,c}p$, and $p^{3/4+7/48}/(MN)\ll_{C,c}p^{-5/48}$. The outer square root in (4) gives a saving $p^{-5/1152}$ before $p^\epsilon$; the $M^{-1}$ term is smaller. Taking $\epsilon=1/1152$ proves (1). Neither dyadic decomposition nor a lower bound on $|U|$ is needed.

## A geometric separation of the ambient supports

One can separate the translated intervals even from bounded unions of anchored *powers*, without making an existence assumption on large prime cliques. Fix an irrational $0<\theta<1$ and set $a_p=\lfloor\theta p\rfloor$, $I_p=a_p+[1,\lfloor\sqrt p\rfloor]$. For any fixed positive rational $b/h\ne1$, in lowest terms, $I_p\cap (b/h)I_p$ is empty for all sufficiently large primes. An intersection would give $(h-b)a_p\equiv bt_2-ht_1\pmod p$. The right side has an integer lift of size $O_{b,h}(\sqrt p)$, whereas the distance of the left side to $p\mathbb Z$, divided by $p$, tends to the positive distance of $(h-b)\theta$ to $\mathbb Z$.

For every fixed $C_0>0$ and integer $D_0\ge1$ this implies
$$
 \max_{d\ne0,\ 1\le |e|\le D_0}
       |I_p\cap d\{t^e:1\le t\le C_0\sqrt p\}|=o(\sqrt p).         \tag{5}
$$
Here is the uniformity argument. Let $X=\lfloor C_0\sqrt p\rfloor$. Choose a large integer $L_0$, then a *fixed* finite set $\mathcal P$ of primes at least $L_0$ with $\prod_{s\in\mathcal P}(1-1/s)<1/L_0$. Such a set exists by divergence of the reciprocal prime sum. The number of $t\le X$ divisible by none of them is at most $X/L_0+O_{\mathcal P}(1)$ by periodicity. For each other represented $t$ with $dt^e\in I_p$, divide by a chosen $s\in\mathcal P$ that divides $t$. The resulting integers are at most $X/L_0$ and are distinct for distinct such $t$. Indeed a coincidence would give a ratio $(s_1/s_2)^e$ of two elements of $I_p$ with $s_1\ne s_2$. All these nonunit positive rationals, for the fixed range of exponents, were excluded simultaneously above. Negative powers cause no problem. Thus even the number of representing integers is at most $2X/L_0+O_{\mathcal P}(1)$, uniformly in $d,e$. Send $p$ to infinity first, then $L_0$ to infinity. A bounded union still meets $I_p$ in $o(\sqrt p)$ points. Equation (5) demonstrates a strict enlargement for ambient column supports when affine pieces are added to R212. The example $I_p$ itself is not asserted to be a clique.

## What affine intervals can contain on an actual prime clique

In fact a bounded affine cover at this length always contains $o(\sqrt p)$ clique vertices. This places a substantive limit on using (1) to find large captured mass. To see it, pull the clique intersection back to $S\subset[1,N]$ by $y=d(a+t)$ and put $u=|S|$. On distinct $t,s\in S$, $\chi(t-s)=\chi(d)$, since their physical difference is square. Thus
$$
 u(u-1)=\left|\sum_{t,s\in S}\chi(t-s)\right|.
$$
Use $w(h)=\chi(h)$ on the integers $0<|h|<N$ and zero elsewhere. For $b_S(\xi)=\sum_{s\in S}e(s\xi)$, Fourier inversion bounds this double sum by $\|\widehat w\|_\infty\int_0^1|b_S(\xi)|^2d\xi=u\|\widehat w\|_\infty$. Each half of $\widehat w$ is a length-$(N-1)$ character sum with an arbitrary real linear additive phase. Heath-Brown–Pierce Theorem 1.4, with moment parameter $r=3$, bounds each by $O_\epsilon((N-1)^{2/3}p^{1/8+\epsilon})$ for $N-1<p^{5/8}$. Constant phase is included by taking a linear phase with an integral slope. The length range holds eventually for every fixed $C$. Therefore
$$
       |U|\le u\ll_{C,\epsilon}p^{11/24+\epsilon},\qquad
       \|T_{K,U}\|_{2\to2}\le 2\sqrt{p k |U|}
                   \ll_{C,\epsilon}p^{47/48+\epsilon}.               \tag{6}
$$
The last bound uses Hasse on distinct pairs and the numerical HP upper size. It is an independent proof for actual clique columns, valid for arbitrary normalized weights by the Frobenius bound. The translated Type II proof covers arbitrary column supports of the full interval without requiring the pairwise difference constraint. The stronger exponent in (6) uses that constraint. [Heath-Brown and Pierce, *Burgess bounds for short mixed character sums*, Theorem 1.4, p. 5](https://arxiv.org/pdf/1404.1677#page=5)

## Signed deletion, mass and the remaining obligation

Partition a union of at most $B$ pieces into disjoint column sets and extend each input by zero. The triangle inequality gives (1) with a constant depending also on fixed $B$. One may combine these with the original bounded anchored-power pieces using the weaker common exponent $1/2000$ from R212. Let $R=K\setminus U$, $n=(p-1)/2$, $b=3/4+1/n$. On the clique the exact centered matrix is $C_{KK}=T_{KK}/8+bI-bJ$. Inversion of the cubic ratio multiplies its trace by $\chi(y/x)=1$, so $T_{KK}$ is real symmetric. For coordinate projections, $T-P_RTP_R=TP_U+P_UTP_R$ has norm at most $2\|T_{K,U}\|$. The change in $b(I-J)$ costs $O(k)$. Hence
$$
 0\le\lambda_{\max}(C_{KK})-\lambda_{\max}(C_{RR})=o(p).
$$
Use zero padding, interlacing, and the nonnegative top of a nonempty zero-diagonal block; the empty block is assigned top zero. If $|R|\le(1/2-\kappa)\sqrt p$ for fixed $0<\kappa<1/2$, Hasse and $-bJ\preceq0$ give $\lambda_{\max}(C_{KK})/p\le1/8-\kappa/4+o(1)$.

Let $M_{z,x}=\chi(z-x)$ for nonsquares $z$, $h_*=(p+7)/8+1/n$. For a real unit vector $v$ the exact R208 identity is
$$
 h_*-v^\top C_{KK}v=(1+1/n)\big|\textstyle\sum_x v_x\big|^2
                              +\|M_{:,K}v\|_2^2/4 .
$$
The first term costs $O(k)=o(p)$. On the residual coordinates $C_{RR}\preceq h_* I$ by the same identity. The block comparison thus bounds the score by $h_*(1-\|v_U\|_2^2)+o(p)$, uniformly over fixed cover parameters. Every near-null sequence has $\sup_U\|v_U\|_2^2=o(1)$ for these covers. Conversely on a given clique sequence, signed top divided by $p$ tending to $1/8$ gives a near-null sequence of real top eigenvectors. This is the existing equivalent witness formulation. [R208 signed deficit](gpt-clique-supported-completion-dual-208.md#2-an-exact-non-square-restriction-and-the-size-test)

Equation (6) implies that deleting boundedly many affine pieces leaves $k-o(\sqrt p)$ vertices on every actual clique. In particular, if these pieces alone achieve the residual-size hypothesis with margin $\kappa$, then eventually $k\le(1/2-\kappa/2)\sqrt p$ already. Even when appended to R212's anchored-power cover, they can change the residual size by only $o(\sqrt p)$. The enlarged ambient estimate does not yield a new fixed-proportion exclusion for square-root-size cliques at the critical leading constant. For a putative top eigenvector with eigenvalue $\asymp p$, the row bound also gives $\|v\|_\infty\le(\sqrt p/4+b)\sqrt k/\lambda=O(p^{-1/4})$. Together with (6) this rules out positive squared-mass capture by bounded affine intervals for such an eigenvector purely from the clique geometry. General high multiplicative energy supplies no replacement cover.

## Exact finite controls and replay

The [R213 checker](paley-213-translated-check.py) uses standard-library integer and rational arithmetic. At $p=457$ take the R212 clique $K=(1,2,8,9,58,65,116,152,262,408)$, $N=21$. The program verifies primality, all vertex and difference characters, the size bound and the exact intersection. Each signed entry is counted from the cubic. At coincident labels the raw singular sum is $-1$ and the prescribed entry is zero. Off diagonal an independent common-neighbor count recovers $T_{xy}/8-b$. For a singular tick $t$ the exact enclosure is $t/10^8\le\|T_{K,U}\|/p<(t+1)/10^8$. It is obtained from rational positive-definiteness tests on the shifted column Gram matrix.

| $a$ | $d$ | $U$ | $\|T_{K,U}\|_F^2$ | Singular tick |
|---:|---:|---|---:|---:|
| 43 | 50 | $1,8,58,65,408$ | 32340 | 24056796 |
| 450 | 196 | $1,2,65,262$ | 25232 | 22679505 |

The second interval lifts to $451,\ldots,471$ and includes $457\equiv0$, which contributes no column. Exhaustion over all 456 multipliers shows neither displayed column set fits in one anchored exponent-one interval of length 21. Equation (5) is the separate asymptotic separation for ambient supports. These isolated positive block norms are finite measurements.

At $p=257$, $H=5$, $L=41$, the exact energies for all 257 centers range from 307 to 369 and satisfy the integer-line bound for each center. The wrapping weighted example gives $\sum\nu^2=397468\le695024=E\|\alpha\|_2^4$. At $p=65537$, $N=256$, $\ell=12$, the integer denominators are $6,\ldots,11$ and the amplifying shifts are $5,\ldots,8$. The exact expanded interval of length 344 gives collision energies $3524,2402,3522$ for original starts $0,32768,65409$ respectively. The lifting failure on p. 36 occurs concretely with denominators 7 and 11 and numerators 32772 and 32774. The unbounded version is proved after (2).

The [R212 independent checker](paley-212-audit-independent.py) was replayed for extension-field normalization. The small-block ticks below enclose $\lambda_{\max}(C_{KK})/q$ with the same tick convention, a different observable from the rectangular singular tick above. All entries here are exact integers.

| Field and inherited support | $W=\|T_{KK}\|_F^2$ | Centered top tick |
|---|---:|---:|
| $25$, subfield $1,2,3$ | 216 | 333333 |
| $49$, subfield $1,2,3,4$ | 1584 | 4534050 |
| $125$, $1,41,20,115,36,24$ | 3960 | 2012903 |
| $125$, $1,41,20,115,36,110$ | 3704 | 3184184 |

The $125=5^3$ labels are base-five coefficients in the basis for $z^3+z+1$. They are a nonsquare extension control only. For $q=r^2$ the R212 family of initial subfield segments at the numerical HP cutoff has $k/r\to1/\sqrt2$, $W/q^2\to1$, and $\lambda_{\max}(C_{KK})/q\to1/(8\sqrt2)$. In particular, taking $U=K$ gives a true order-$q$ signed rectangle in this **square-field** analogue, since $\|b(I-J)\|=O(r)$. The full subfield reaches normalized centered top $1/8$ outside that cutoff. At roots $1009,1019$ the inherited independent integer certificates round the shrunk centered tops to $0.087571281,0.087651830$ respectively, within $0.5\cdot10^{-9}$; the original worker's eigensolver values were floating diagnostics. Neither prime-field estimate was used for these controls. [R212 square controls](gpt-clique-trace-tail-counts-212.md#all-dense-subsets-of-the-square-subfield) · [R212 evidence labels](gpt-isolated-audit-212.md#independent-exact-replay) · [Square-order theta comparison](square-order-control.md)

From the checkout root:

~~~sh
shasum -a 256 /tmp/paley-r211-references/fkms-2511.09459v4.pdf
gs -q -dBATCH -dNOPAUSE -sDEVICE=txtwrite -dFirstPage=32 -dLastPage=38 -sOutputFile=- /tmp/paley-r211-references/fkms-2511.09459v4.pdf
python3 -B research/paley-213-translated-check.py
.venv/bin/python -B research/paley-212-audit-independent.py
shasum -a 256 research/paley-213-translated-check.py research/paley-212-audit-independent.py
~~~

Both programs finished with their assertions passing. R213 used Python 3.14.5, checker SHA-256 `cd3400e2a62bf63a0bb77a3ecab5fd3b741f79027cfa2a50823091e685e11b42`. The inherited replay used Python 3.12.11 and python-flint, checker SHA-256 `5748dcc1baced5b2c558e52103ddd393f18875a765c3697c3684e517050cf12f`.

## Verdict

**Yes.** The weighted rectangular deletion estimate extends uniformly to every prime affine interval in the mission. The determinant count (2) repairs the failed uncentered lift in FKMS's shift-and-average argument. The resulting column support class is genuinely larger in the ambient field. On actual local cliques (6) gives a stronger restriction: every such interval contains $o(\sqrt p)$ vertices. Thus a bounded affine cover cannot change the leading residual-size threshold for a putative saturating prime clique. A prime counterexample to deletion would require a cofinal sequence with $\limsup\|T_{K,U}\|/p>0$, which the proof rules out. A signed top witness has the separate near-null requirement above. Arbitrary high-energy prime cliques, the unrestricted PSD optimum, and ordinary theta remain open.

**Next decision.** Move the mass-capture test to the first nonlinear anchored image $d[1,N]^2=\{dt^2:1\le t\le N\}$, $N=\lfloor C\sqrt p\rfloor$. Test whether an actual clique can occupy $\gg\sqrt p$ of its vertices, a prerequisite for positive mass of a near-top eigenvector there. Nonempty square columns force $d$ square, and distinct representatives then satisfy $\chi(t-s)\chi(t+s)=1$. A sufficient next estimate is $o(\sqrt p)$ for the operator norm on $[1,N]$ of the zero-diagonal kernel $\chi(t-s)\chi(t+s)$. The one-variable Fourier argument for (6) applies to a function of the difference alone and gives no such bound for this product. This decision addresses a necessary test for that specific capture proposal, while the all-clique signed obstruction remains unresolved.
