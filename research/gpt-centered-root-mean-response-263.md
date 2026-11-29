# R263 · Centered propagation of the signed root and mean responses

Investigator draft for `cand:delayed-window-negative-tail`. The R262 coordinator record, seven research inputs and both supplemental notes match the assigned bytes. The latest acceptance is R262. All estimates below concern the original counted-site norm.

The full centered marked activity is subcritical if the late marked-height excursion is $o(T^{-3/8}\log(2+T)^{-1/4})$. The proof uses the time coefficients of the centered tangent and the exact loss at the smooth mark. It also pays one marked coefficient on every genuine prime. The homogeneous prime response against the full signed debit remains open.

## Original score

Fix $\eta>0$ through primes $p\equiv1\pmod4$. Put $n=(p-1)/2$, $T=\lceil n^{1/3}\rceil$, $a=\lfloor\sqrt T\rfloor$, $l=a+1$, $b=4T$, $d=b-a$, $m=d-1$, $I=\{l,\ldots,b-1\}$. The real symmetric Legendre convolution $K$ has even Fourier symbol $\chi(1-h^{2j})$ for a primitive root $h$. Its symbol vanishes only at zero, so $K^2=P=I_n-J$, with $J=\mathbf1\mathbf1^*/n$, and $KJ=JK=0$. Write $e_0$ for the marked unit vector and $k=Ke_0$.

Use cold $x_0=0$ and warm $z_0=0$, each updated by $(y+K\phi(y))/2$, $\phi_i(y)=\sqrt{y_i^2+4w_i}$. Both have $w_0=1$; off the mark $w_i=0$ on the cold orbit and $w_i=1/(nT)$ on the warm orbit. Write $\phi_t=\phi^0(x_t)$, $c_t=(z_t+\phi^w(z_t))/2$, $\theta=\eta d/\sqrt n$. Take $g_0=0$ and $g_i=[-x_b(i)-|x_a(i)|-\sum_{t\in I}c_t(i)-\theta]_+$ off the mark. Use $H=\|g\|$ and $v=g/H$ when $H>0$, else $v=0$.
$$
 D=\theta\|v\|_1,\quad C_v=\sum_I\langle c_t,v\rangle,\quad
 Z=D+C_v+\langle x_l+|x_a|,v\rangle.
$$
With $\delta_t=x_{t+1}-x_t$, $V=-m\langle\delta_b,v\rangle$ and $E_v=\sum_I\langle\delta_t-\delta_b,v\rangle$, the support identity and the telescoping displacement give $H=V-Z-E_v$. Every term vanishes if $H=0$. Here $\delta_b$ needs the outgoing update at $b+1$. The R220 same-threshold first tail is $H=o(T^{1/4})$.

## The two freezes and the endpoints

Take minus on exact terminal bulk zeros in even atoms and use strict positivity for honest visits. The smooth mark is $M(0)=x_b(0)/\gamma_b$ with $\gamma_t=\sqrt{4+x_t(0)^2}$ and $\varepsilon_b=2/\gamma_b$. The diagonal $M$ uses the honest terminal bulk signs. The binary $D_b$ agrees there and has positive root. Put
$$
 A=(I_n+KM)/2,\qquad B=(I_n+(K+J)D_b)/2,\qquad
 F=A-B=\big((M(0)-1)ke_0^*-JD_b\big)/2 .
$$
The centered space $P\mathbb R^n$ is invariant for $A$, which contracts on it. On the full space $B$ is a normal contraction since $(K+J)D_b$ is orthogonal. Define $r_t=(\phi_t-\phi_b-M(x_t-x_b))/2$. Its bulk coordinate is the earlier absolute height on a terminal-sign mismatch and zero otherwise. At $b$ the entire vector is zero, even at a tie. A different even bulk tie changes the components, with the restored identity intact.

Put $s=b-L$, $1\le L\le b$, and $h=b-1-t$. Subtract consecutive true updates to obtain $\delta_{t+1}=A\delta_t+K\Delta r_t$, where $\Delta r_t=r_{t+1}-r_t$. Iterating it first with $A$, then with $B$ and source $F\delta_t+K\Delta r_t$, and subtracting gives the **signed joint response**
$$
 \sum_{t=s}^{b-1} B^h F\delta_t=(A^L-B^L)\delta_s+
            \sum_{t=s}^{b-1}(A^h-B^h)K\Delta r_t.                 \tag{1}
$$
In particular the exponent-zero difference vanishes. The left side contains both the true input $\delta_t(0)$ times $(M(0)-1)k/2$ and the input $-JD_b\delta_t/2$. All signed score contributions use $-m$ times pairing with $v$. If $U$ is $A$ or $B$, its separate activity equals
$$
 \sum_{t=s}^{b-1} U^h K\Delta r_t=-U^{L-1}Kr_s+
       (U-I_n)\sum_{t=s+1}^{b-1} U^h Kr_t .
$$
At $L=1$ only $-Kr_s$ survives. Splitting by marked and bulk input commutes with these sums. The difference in (1) costs at most $2\sum\|\Delta r_t\|$ in norm. Adding the $B$ activity to (1) gives the $A$ activity exactly. A price for the resulting $A$ stream need not price either $B$ term separately.

The affine intercept follows directly from $\phi_b-Mx_b=2\varepsilon_b e_0$. Thus $x_{t+1}=Ax_t+\varepsilon_b k+Kr_t$. For $\xi_t=\delta_t-Kr_t=(A-I_n)x_t+\varepsilon_b k$, subtracting $Kr_{t+1}$ from the difference update gives $\xi_{t+1}=A\xi_t+(A-I_n)Kr_t$. Set $S_L=\sum_{j=0}^{L-1}A^j$ and $W_s=\sum_{t=s}^{b-1} A^hKr_t$. Iterating the state and this last recurrence gives, with $r_b=0$,
$$
 x_b=A^Lx_s+\varepsilon_b S_L k+W_s,\qquad
 x_b-x_s=S_L\xi_s+W_s,\qquad
 \delta_b=A^L\xi_s+(A-I_n)W_s.                                   \tag{2}
$$
Here $S_L(A-I_n)=A^L-I_n$. The late drift vector is $(S_L-LA^L)\xi_s+[I_n-L(A-I_n)]W_s$. For $s\ge l$, add $x_s-x_l-(m-L)\delta_b$ before pairing it with $v$ to recover the original $E_v$. At $s=l,L=m$ the full primal ledger is
$$
 H+D+C_v+\langle A^m x_l+|x_a|+\varepsilon_b S_m k+W_l,v\rangle=0. \tag{3}
$$
In particular a price at $s=3T$ does not dispose of the earlier displacement or $W_l$.

## Pricing the marked activity

Write $C=KM$ restricted to $P\mathbb R^n$ and $j=\mathbf1/\sqrt n$. Its adjoint is $C^*=PMK$ there. Since $I_n-M^2=\varepsilon_b^2 e_0 e_0^*$, for centered $w$ one has the exact defect
$$
 \|w\|^2-\|C^*w\|^2=\varepsilon_b^2|\langle k,w\rangle|^2+
                     |\langle KMj,w\rangle|^2 .
$$
For $A^*=(I_n+C^*)/2$ the energy drop is half this defect plus $\|(I_n-A^*)w\|^2$. Telescoping along $(A^*)^h Pv$ yields $\sum_h\varepsilon_b^2|\langle A^hk,v\rangle|^2\le2\|Pv\|^2$. Therefore the marked part $Y_0=\sum_{t=s}^{b-1} A^hk\Delta r_t(0)$ has tested price at most $\sqrt2\|Pv\|\,\|\Delta r(0)\|_{\ell^2}/\varepsilon_b$ before multiplication by $m$.

There is an exact forward version. Set $u_t=\operatorname{arsinh}(x_t(0)/2)$ and $q_t=(u_{t+1}+u_t)/2$. Direct substitution gives
$$
 r_t(0)/\varepsilon_b=\cosh(u_t-u_b)-1,\qquad
 \ell_t=\gamma_{t+1}\gamma_t-x_{t+1}(0)x_t(0)-4
       =8\sinh^2((u_{t+1}-u_t)/2).
$$
Consequently $2|\Delta r_t(0)/\varepsilon_b|^2=\sinh^2(q_t-u_b)\ell_t$. The consecutive-lag midpoint identity gives $\sum_{s\le t<b}\ell_t\le\|\delta_s\|^2-\|\delta_b\|^2$ since all other losses are nonnegative. Rationalizing also gives $\ell_t=4|\delta_t(0)|^2/(\gamma_{t+1}\gamma_t+x_{t+1}(0)x_t(0)+4)$. The prime height bound $O(G)$ for $G=\log(2+T)$ then gives $\sum|\delta_t(0)|^2\ll G^2\|\delta_s\|^2$. Since $|\phi_0''|\le1/2$ and $\varepsilon_b^{-1}=O(G)$, this verifies the draft's sufficient radius $R_s=o(T^{-1/2}/G^2)$, where $R_s=\max_{s\le t\le b}|x_t(0)-x_b(0)|$ and $s\asymp T$. In fact $|u_t-u_b|\le R_s/2$ and $\|\delta_s\|=O(T^{-1/4})$ by R260. The exact forward price pays $m|\langle Y_0,v\rangle|$ at $o(T^{1/4})$ already if $R_s=o(T^{-1/2})$, or if $\sum \sinh^2(q_t-u_b)\ell_t=o(T^{-3/2})$.

### A stronger price from the unsmoothed contraction

The primary discriminator is whether the **entire centered marked activity** can be paid using just its excursion, even when its total variation is too expensive. Apply the same defect directly to $(C^*)^j w$. By telescoping and duality, for any finite real sequence $f$,
$$
 \left\|\varepsilon_b\sum_{j=0}^{L-1} f_j C^j k\right\|\le\|f\|_{\ell^2}. \tag{4}
$$
This step uses the true marked slope of $A$. Let $p_h(j)=2^{-h}\binom hj$ for $0\le j\le h$ and zero otherwise. Expand $A^h$ by the binomial theorem. Write $a_h=r_{b-h}(0)/\varepsilon_b$ for $0\le h\le L$, so $a_0=0$. Then $Y_0=\varepsilon_b\sum_j f_j C^j k$ exactly, with
$$
 f_j=\sum_{h=0}^{L-1}p_h(j)(a_h-a_{h+1})
 =-p_{L-1}(j)a_L+\sum_{h=1}^{L-1}(p_h(j)-p_{h-1}(j))a_h .       \tag{5}
$$
For fixed $j$, the nonnegative sequence $p_h(j)$ is unimodal in $h$, since the ratio after its first nonzero term is $(h+1)/(2(h+1-j))$. Its peak is at $2j$ (also $2j-1$ for $j>0$) and $p_{2j}(j)\ll (j+1)^{-1/2}$ by the central binomial bound. The truncated total variation in (5), including the right endpoint falling to zero, costs at most twice that peak. Thus, with $U_s=\max_{s\le t\le b}|u_t-u_b|$,
$$
 \|Y_0\|\le\|f\|_2\ll \sqrt{\log(2+L)}\,[\cosh U_s-1].          \tag{6}
$$
In particular for $L=T$, **$U_s=o(T^{-3/8}G^{-1/4})$ suffices** for $m\|Y_0\|=o(T^{1/4})$. The same bound on $R_s$ suffices, since $U_s\le R_s/2$. This is a uniform implication for all genuine primes and every visit history, independent of the number of root oscillations, the speed estimate and the energy branch. It allows even $R_s=O(T^{-1/2})$. The actual coefficient condition $\|f\|_2=o(T^{-3/4})$ suffices without a maximum excursion hypothesis. None of these bounds estimates a free bulk input by (4).

A second way to dispense with an excursion hypothesis is available from the actual forward orbit alone. Write $Q_s=\sum_{t=s}^{b-1}\ell_t$. Since $\ell_t\ge 2|u_{t+1}-u_t|^2$, one has $U_s^2\le LQ_s/2$. If $LQ_s=o(1)$, the forward price gives $\|Y_0\|\ll\sqrt L\,Q_s$ (apply the tested inequality to every centered unit vector). Thus **$Q_s=o(T^{-5/4})$ at $L=T$ also pays the full centered marked stream**, with no extra condition on either the range or total variation of the root. The same rate on $\|\delta_s\|^2-\|\delta_b\|^2$ suffices. The inherited late speed alone gives only $Q_s=O(T^{-1/2})$.

There is one unconditional saving on primes inside (5). The $j=0$ term is exactly $k\sum_h 2^{-h}\Delta r_{b-1-h}(0)$, including the last step. For $s=3T$, monotonicity of the speed and the Lipschitz derivative give $|\Delta r_{b-1-h}(0)|\ll (h+1)\|\delta_s\|^2\ll(h+1)T^{-1/2}$. Indeed, every intervening height from that step to $b$ differs by at most $(h+1)\|\delta_s\|$ from the terminal height. The prime column bound $\|k\|_\infty\le\sqrt p/n$ from R260 gives $m|\langle k,v\rangle|\ll_\eta D$. The support identity implies $H+D+C_v+\langle |x_a|,v\rangle=-\langle x_b,v\rangle\le\sqrt{E_b}$, where $E_b=\|x_b\|^2$. Hence the **signed pairing of the $j=0$ coefficient, in absolute value after multiplication by $m$, is $O_\eta(T^{-1/2}\sqrt{E_b})$**. This is $O_\eta(T^{-1/4})$ at $E_b\asymp\sqrt T$ and $O_\eta(1)$ up to $8T$, on all visit histories. Every $j\ge1$ coefficient stays in the comparison unless a price such as (6) applies. This uses the inherited prime column estimate without further arithmetic input.

For cumulative displacement there is a different scale. For the marked part $W_s^0$ of $W_s$, the $A^*$ observation bound gives $\|W_s^0\|\le\sqrt{2L}(\cosh U_s-1)$. Thus $U_s=o(T^{-1/8})$ pays it at the **unmultiplied** displacement scale when $L\asymp T$. In (2) keep $\xi_s$ exactly, or use the intercept and $x_s$; in (3) this price would require the radius from $l$. It cannot be applied to $mY_0$ at the same radius. If one combines the endpoint and drift first, their late difference is exactly displacement as in (2), with the early part of $E_v$ still required.

## The signed debit after the payment

Define $V_A=-m\langle A^L\delta_s,v\rangle$ and $Y_{\rm bulk}=\sum_{t=s}^{b-1}A^hK(\Delta r_t-e_0\Delta r_t(0))$. For every history the exact remaining comparison is
$$
 [V_A-m\langle Y_0+Y_{\rm bulk},v\rangle-Z-E_v]_+=o(T^{1/4}).     \tag{7}
$$
The clipped expression equals $H$. Use $L=T,s=3T$ for the mission. The R262 phase hypothesis $\sum_{s\le t<b}\|\Delta r_t\|=o(T^{-3/4})$ leaves precisely $[V_A-Z-E_v]_+=o(T^{1/4})$. Alternatively it suffices to control **only the bulk** by this variation rate and use any of the marked prices above. Terminal-sign agreement throughout the block at all bulk sites gives $Y_{\rm bulk}=0$. Honest empty visits require only $x_t(i)\le0$ on the hinge support on charged rows; donors elsewhere can still switch. Without a bulk payment keep the signed $-m\langle Y_{\rm bulk},v\rangle$. Without a marked payment one can still remove its $j=0$ pairing at subcritical cost on primes. At fixed $\eta$, a positive decision-scale excess along infinitely many primes in any equivalently reduced test violates the first tail on that sequence. If $(E_v)_-=o(T^{1/4})$, omitting $E_v$ gives a sufficient upper target; a violation of that stronger target alone need not violate (7). With $|E_v|=o(T^{1/4})$ the two comparisons are equivalent.

In the binary representation let $V_{\rm slow}=-m\langle B^L\delta_s,P_\omega v\rangle$ for the R262 symmetric arc of $(K+J)D_b$, $\omega=\sqrt{8\log T/L}$. Normality, the mode modulus $|\cos(\alpha/2)|$ and the late speed pay the complementary homogeneous pairing at $O(T^{-1/4})$. On the original phase-controlled subcase (1) gives the joint rank-one score $V_A-V_{\rm slow}+o(T^{1/4})$, tested against $Z+E_v-V_{\rm slow}$. On the larger marked-price class it is the **sum with the binary activity** that simplifies. There is no separate bound on the two binary activity-difference channels from (6). The R262 fixed-space cancellation for the true outgoing velocity and its inner-arc price do not yield an orthogonal truncation for the centered power.

On honest empty visits the R260–R262 first-rectangle interpretation uses the actual signed adjoint prefix, zero honest affine defect and $O(1+G^2)$ static Abel costs. The primal score (7) holds on visiting primes as well. This extension leaves the visiting adjoint's second rectangle, time-dependent costs and signed affine correction subject to their original payment hypotheses.

The older spatial pencil uses $2K(I_n-zA)=(2-z)K-zPMP$ on the centered space. At real $z=1-1/b$ its static rooted resolvent estimates a chosen frozen input-to-delayed-mean map from a scalar root history. It acts on $k$ for that estimate. The endpoint here propagates the actual vector $\delta_{3T}$ and the signed activity of both types, and its comparator uses the genuine hinge and full debit. The pencil identity supplies no implication from that single resolvent measurement to (7). Equations (4)–(6) use the binomial powers of the centered contraction directly.

## Finite obstructions on genuine primes

The exact-input Arb replay uses the least generator, integer square membership and an interval DFT. It propagates both zero starts, including the cold outgoing step, decides the original hinge and strict visits, and runs the common endpoint and displacement recurrences at $L=1,T,m$ (also $b$ at the two smallest primes). It checks each individual $(A^h-B^h)K\Delta r_t$ for the marked and bulk sources by direct powers against the accumulated streams at $L=T$. It verifies both Abel endpoints, the full-window ledger, the adjoint losses, the hyperbolic identity and coefficient formula (5). The saved rows enclose the exact-input scores, with $-m$ included in every score in the following table. The two rightmost columns use the same signed replacement error. All four receivers have zero strict visits.

| $p$ | $\eta$ | $T$ | $-m\langle (A^T-B^T)\delta_s,v\rangle$ | joint binary root and mean | marked activity difference | bulk activity difference | $V_A-Z-E_v$ | $H$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 1/200 | 2 | .0866901 | .0859802 | −.0007099 | 0 | .1208144 | .1179857 |
| 53 | 21/100 | 3 | .1933073 | .1893753 | −.0004979 | −.0034340 | −.0056853 | .0088083 |
| 389 | 1/200 | 6 | −.0126812 | .0144607 | −.0000329 | .0271748 | .3204749 | .2902272 |

At $389$, substituting the signed difference of powers for the joint forcing gives the wrong sign. At $53$, discarding all the centered activity gives the wrong sign even against the full drift-restored debit. In that row the actual centered marked and bulk scores are $-.00175369$ and $+.01624721$. At $13$ every late bulk sign agrees, yet the marked difference between the propagators is nonzero. The nontrivial examples were selected using a floating screen. The reported material uses the fixed rational threshold listed in each row. The displayed strict signs are separated by outward enclosures. A finite prime cannot test the little-oh premises.

In the audited five-cell centered Walsh reflection, $n=2q^2$ for dyadic $q$, $\gamma=\sqrt2-1$, $0<\eta<\gamma$ and $c_u=4\,2^{-1/4}u$. R261–R262 give constant late bulk signs, $\sum\|\Delta r_t\|=O(T^2/q^2)=o(T^{-3/4})$, $E_b/\sqrt T\to8\sqrt2\gamma^2$, $E_v=o(T^{1/4})$, $V/T^{1/4}\to c_\gamma$ and $Z/T^{1/4}\to c_\eta$. Hence on this **whole model sequence** $(V_A-Z-E_v)/T^{1/4}\to c_\gamma-c_\eta>0$. On the audited oscillating subsequence the power-difference score is at least $(c_\gamma-o(1))T^{1/4}$ by (1) and the binary slow-plane formula. Centering absorbs the joint forcing into the homogeneous response on this model; it cannot make that response fit the debit by contraction and small activity alone. The Walsh inputs have different arithmetic and give no sequence of genuine primes or square-Paley fields.

## One ranked discriminator

On genuine primes with honest empty visits, $L=T$, start with the original phase premise in the mission. The same discriminator applies if the bulk variation and one of the marked prices separately pay the activity. With $C=KM$ on the centered space, define $J_T=\{0\le j\le T:|j-T/2|\le\sqrt{T\log T}\}$. Test the single signed comparison
$$
 -m\sum_{j\in J_T}2^{-T}\binom Tj\langle C^j\delta_{3T},v\rangle
 \ \le\ Z+E_v+o(T^{1/4}).                                          \tag{8}
$$
Indeed the full binomial sum is exactly $V_A$. For $X\sim{\rm Bin}(T,1/2)$, its centered moment-generating function is $\cosh(t/2)^T\le\exp(Tt^2/8)$. Exponential Markov in the two directions gives $\mathbb P(|X-T/2|>u)\le2\exp(-2u^2/T)$. Contraction and the late speed bound the discarded multiplied pairing by $O(m T^{-1/4}T^{-2})=O(T^{-5/4})$. Thus (8) is an equivalent growing-power test on the stated class. The signed average, including oscillations within $J_T$, is what needs prime control. First examine $E_b\asymp\sqrt T$, where the Walsh obstruction fixes the needed precision. A uniform bound there settles that subcase. A positive normalized limsup along qualifying primes violates the first charged tail there. The larger-energy branch needs its own comparison. This discriminator is recorded without dispatch.

## Replay and provenance

Run from the repository root. The checker uses python-flint 0.9.0 and NumPy 2.3.5 in the repository environment. Sign decisions reject any unresolved ball. Identity checks test inclusion of zero and radius below $10^{-60}$; their general validity follows from the derivations above. The stored strings are outward intervals. The replay regenerates the four JSONL records and checks the Markdown math parse.

~~~sh
set -eu
dir=$(mktemp -d)
stem=research/paley-263-centered-root-mean-response
report=research/gpt-centered-root-mean-response-263.md
.venv/bin/python -B "$stem-check.py" > "$dir/enclosures.jsonl"
cmp "$dir/enclosures.jsonl" "$stem-enclosures.jsonl"
pandoc --from=markdown+tex_math_dollars --to=json "$report" > "$dir/report.json"
python3 -B - "$report" "$dir/report.json" <<'PY'
import json, re, sys
from pathlib import Path
body = Path(sys.argv[1]).read_bytes().decode("utf-8", "strict")
assert body.endswith("\n") and all(ord(c) >= 32 or c == "\n" for c in body)
parts = re.split(r"(?m)^~~~[^\n]*\n", body)
assert len(parts) % 2 == 1
stack = None
counts = {"InlineMath": 0, "DisplayMath": 0}
for token in re.findall(r"\$\$|\$", "".join(parts[::2])):
    if stack is None:
        stack = token
    else:
        assert token == stack
        counts["DisplayMath" if token == "$$" else "InlineMath"] += 1
        stack = None
assert stack is None
def walk(x):
    if isinstance(x, dict):
        yield x
        for value in x.values():
            yield from walk(value)
    if isinstance(x, list):
        for value in x:
            yield from walk(value)
nodes = list(walk(json.loads(Path(sys.argv[2]).read_text())["blocks"]))
assert all(sum(n.get("t") == "Math" and n["c"][0]["t"] == kind for n in nodes) == total
           for kind, total in counts.items())
print(counts)
PY
shasum -a 256 "$report" "$stem-check.py" "$stem-enclosures.jsonl"
~~~

The SHA-256 values for the two replay artifacts are below. The final command computes the digest of the complete report, supplied in the delivery receipt.

~~~text
bcef038e816b8677738d610926124c32c45ce694801410d82e44a27e6b4d475f  research/paley-263-centered-root-mean-response-check.py
d9712547be88da12fb092a977a12adf6c605ad1a20fe8aa839716bbc4c68b4f8  research/paley-263-centered-root-mean-response-enclosures.jsonl
~~~

The R262 record and frozen inputs can be checked directly.

~~~sh
shasum -a 256 -c <<'HASHES'
c8c46fb532d07e4248dcfd56917be13fefe49a234f0412263ebeda8150a0d494  coordination/round-262.json
9d69b73c9265df5928a5beef0ce882eb2a4ce40af89c71f200606d147732aff5  research/round-261-acceptance.json
4b6cd116185198a7d8ecd1b79d97a831c042a6af80e3f9a829ed00c1a91bc61c  research/round-262-acceptance.json
eff04f2cb3d5af5645222da6341ec850696614c58935be922da518ccbc28046e  research/gpt-outgoing-velocity-freeze-262.md
d02b657af079927cfc37e793164a81310113233c177233fa40885df0b8bbaf9c  research/gpt-independent-audit-262.md
0843d79da693726e22dd38c3ec3926db239d2709eabb00033a74d0c6b5b47950  research/gpt-independent-audit-261.md
fc56d9831e4001b1056a26b2065a80348f6299b24af7c780b4b8b87144dbd47b  research/gpt-independent-audit-260.md
467288ad2864cb4c2e1dfe5763890b53417d63aea6e79da0d6a4875d697b9e58  research/gpt-isolated-audit-220.md
1edf78359b9e3d2a7fbf3684f009a81b482b0d578410939177c26733624b3c14  coordination/drafts/round-263-centered-root-mean-response.md
6adb8f90a9203051400ebbcfed3ae516d7ecf951542321595da00ffd288e6c57  coordination/roadmaps/delayed-window-frozen-root.md
HASHES
~~~

## Verdict

**The centered freeze is exact. The full marked activity has a weaker sufficient price. Hold the prime debit comparison.** The binomial estimate (6) allows $R_{3T}=o(T^{-3/8}\log(2+T)^{-1/4})$ without root total-variation control. The forward-loss condition $Q_{3T}=o(T^{-5/4})$ dispenses with a separate radius bound. Neither rate has been established on all primes. The $j=0$ marked contribution is subcritical on all primes, at both energy scales, by the prime column bound. At $p=389$ the joint response and the signed power difference have opposite signs, and at $p=53$ deleting the centered activity reverses the full-debit sign. These are finite obstructions. On the phase-controlled subsequence the remaining estimate is (8) with the genuine $E_v$; outside a paid subcase use (7) with the signed activity. The elementary $H\le\sqrt{E_b}$ covers $E_b=o(\sqrt T)$. Both $E_b\asymp\sqrt T$ and the branch $E_b/\sqrt T\to\infty$ through $E_b\le8T$ remain open on primes, as does the ordinary Lovász theta limit. This is the sole investigator's assessment.
