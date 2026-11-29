# R264 · The real pencil in the signed endpoint test

Investigator report for `cand:delayed-window-negative-tail`. The coordinator record, seven research inputs and supplemental real-pencil calculation matched the assigned SHA-256 digests. The assessment below uses the counting inner product on real vectors.

## Original charged comparison

Fix $\eta>0$ through primes $p\equiv1\pmod4$. Use $n=(p-1)/2$, $T=\lceil n^{1/3}\rceil$, $a=\lfloor\sqrt T\rfloor$, $l=a+1$, $b=4T$, $d=b-a$, $m=d-1$, $I=\{l,\ldots,b-1\}$, $s=3T$, $L=T$. Let $J$ project orthogonally onto constants and $P=I_n-J$. For a primitive root $h$, the Fourier symbol of $K$ is $\chi(1-h^{2j})$. Its evenness, unique zero at frequency zero and binary values elsewhere give a real symmetric $K$ with $K^2=P$.

The cold $x$ and warm $z$ start at zero and update by $(y+K\phi(y))/2$ with $\phi_i(y)=\sqrt{y_i^2+4w_i}$. Both marked weights equal one. The cold bulk floor is zero and the warm bulk floor is $1/(nT)$. Write $c_t=(z_t+\phi^w(z_t))/2$ and $\theta=\eta d/\sqrt n$. Set $g_0=0$ and $g_i=[-x_b(i)-|x_a(i)|-\sum_{t\in I}c_t(i)-\theta]_+$ off the mark. Put $H=\|g\|$, $v=g/H$ for $H>0$ and $v=0$ otherwise. With $\delta_t=x_{t+1}-x_t$, the support identity and telescoping give
$$
 H=-m\langle\delta_b,v\rangle-Z-E_v,\qquad
 Z=D+C_v+\langle x_l+|x_a|,v\rangle,
$$
where $D=\theta\|v\|_1$, $C_v=\sum_{t\in I}\langle c_t,v\rangle$, and $E_v=\sum_{t\in I}\langle\delta_t-\delta_b,v\rangle$. This uses the outgoing step $x_{b+1}$, all $d$ threshold units and all $m$ warm activations. The first tail requires $H=o(T^{1/4})$.

Take minus on terminal bulk ties in inverse pairs. Honest visits use strict positivity. Let $M_b$ have these terminal bulk signs and marked entry $x_b(0)/\gamma_b$, $\gamma_b=\sqrt{4+x_b(0)^2}$. Write $S=PM_bP$, $C=KS$, $A=(I+C)/2$ on the centered space. With $r_t=(\phi^0(x_t)-\phi^0(x_b)-M_b(x_t-x_b))/2$ and $h_t=b-1-t$, subtracting successive updates gives
$$
 \delta_b=A^T u+Y,\qquad u=\delta_s,\qquad
 Y=\sum_{t=s}^{b-1} A^{h_t}K(r_{t+1}-r_t)=Y_0+Y_{\rm bulk}.
$$
The two streams split the marked and remaining coordinates before applying $K$. Empty visits require no positive cold height on the hinge support at charged times. Other donors can still switch. The starting class has empty visits, $E_b=\|x_b\|^2\asymp\sqrt T$, and a proved subcritical multiplied activity price. The original variation $\sum\|r_{t+1}-r_t\|=o(T^{-3/4})$ implies $m\|Y\|=o(T^{1/4})$. Separate signed prices against $v$ suffice for the original scalar comparison.

## Two-sided cut of the centered power

Use $N=I-C$ to reserve $D$ for the threshold debit. Since $K^2=I$ on the centered space,
$$
 \Lambda=(K-S)K(K-S)=K-2S+SKS=KN^2,\qquad
 N^2=K\Lambda,\qquad (N^*)^2=\Lambda K .
$$
Let $E_t=\mathbf1_{[-t,t]}(\Lambda)$ for a positive **spectral threshold** $t$ (energy at time $b$ is written $E_b=\|x_b\|^2$ in the orbit notation). Put $F_t=KE_tK$. These are orthogonal Hilbert-space projections. For $p_r(j)=2^{-r}\binom rj$ extended by zero, $(I-C)A^r=\sum_j(p_r(j)-p_r(j-1))C^j$. Unimodality and contraction give $\|NA^r\|\le2\max_j p_r(j)\ll(r+1)^{-1/2}$. Multiplying the bounds for the floor and ceiling halves of $T$ gives $\|N^2A^T\|\ll T^{-1}$, also for the adjoints in reversed order. On the high spectral space let $R_t=\Lambda^{-1}(I-E_t)$, zero on the complementary space. Then
$$
 (I-F_t)u=N^2 R_t K u,\qquad
 (I-E_t)w=(N^*)^2 K R_t w,\qquad \|R_t\|\le t^{-1}.
$$
Split off the input complement first, then the output complement on the retained input. Commuting $N^2$ only with $A^T$ bounds the two errors by $O(\|u\|\|w\|/(Tt))$ in total. Thus with $w=Pv$, $G=\log(2+T)$ and $\tau=G/\sqrt T$,
$$
 -m\langle A^T u,w\rangle
 =-m\langle A^T F_\tau u,E_\tau w\rangle+O(T^{1/4}/G).
 \tag{1}
$$
Here $m\asymp T$, $\|u\|\ll T^{-1/4}$ is the genuine late speed, and $\|w\|\le1$. The operator between the two projections is the actual power. One may use exactly the R263 central binomial sum there: the two discarded tails have total probability at most $2T^{-2}$ by the exponential moment bound $\cosh(t/2)^T\le e^{Tt^2/8}$. This costs $O(T^{-5/4})$ after multiplication by $m$, also with either projected test below. No commutation of $E_\tau$ with $A$ enters.

For the binary comparison extend $K$ by zero on constants and use $Q=K+J$. Put $D_b=M_b$ off root and $D_b(0)=1$ as a diagonal entry. On the full space the extension by zero of the genuine pencil is $K-2S+SKS$. The full binary pencil $\Lambda_0=Q-2D_b+D_bQD_b$ has vanishing mixed sign blocks. The two diagonal blocks are $2(Q_{++}-I_{++})\preceq0$ and $2(Q_{--}+I_{--})\succeq0$. Centering a diagonal matrix changes it by rank at most two, and the mark by at most one. In $SKS-D_bQD_b$ replace the three factors singly, costing ranks at most $3,1,3$. Including the linear terms gives rank at most $1+3+7=11$. Half-line eigenvalue counts therefore differ by at most 11, bounded interval counts by at most 22, with the extra constant zero counted on the extended genuine side. Interlacing does not identify the weighted vectors in (1).

## Primary discriminator · the actual outgoing vector in the inner spectral interval

Write $j=\mathbf1/\sqrt n$, $q_b=PM_bj$, $f=\phi^0(x_b)$, and $g_b^{\rm mean}=\langle j,f\rangle/2$. The terminal tangent satisfies $M_b f=x_b$ **at every coordinate**, including a zero bulk tie and the smooth mark. This gives a second representation of the outgoing velocity:
$$
 \delta_b=N^*Kf/2-g_b^{\rm mean}q_b .                              \tag{2}
$$
Indeed $N^*Kf=Kf-PM_bPf=Kf-x_b+\langle j,f\rangle q_b$, and the last cold step gives $2\delta_b=Kf-x_b$. The sign of the mean term in the multiplied score is positive. This calculation uses the original mark with its smooth derivative. Also $\|f\|^2=E_b+4$. Squaring $Kf=x_b+2\delta_b$ and using $\|Kf\|^2=\|f\|^2-\langle j,f\rangle^2$ gives
$$
 (g_b^{\rm mean})^2=1-\langle x_b,\delta_b\rangle-\|\delta_b\|^2
 \le 1+O(\sqrt{E_b}\,T^{-1/4}).
 \tag{3}
$$
In particular the coefficient is bounded at critical energy. This uses the actual speed and energy, independently of the late phase history.

Here is a useful elementary interpolation with no normality hypothesis. For $z\in\operatorname{ran}E_\rho$, $0<\rho\le1$, one has $\|N^2z\|\le\rho\|z\|$. For any integer $k\ge1$, expand $I-C^k=\sum_{i<k}C^iN$. Comparing this with $kN$ costs at most $k(k-1)\|N^2z\|/2$ on $z$. Taking $k=\lceil\rho^{-1/2}\rceil$ gives $\|Nz\|\le3\sqrt\rho\|z\|$. Moreover centering and the single smooth slope give exactly
$$
 \|z\|^2-\|Cz\|^2=(1-M_b(0)^2)|z(0)|^2+|\langle q_b,z\rangle|^2 .
$$
Since the same loss equals $2\langle Nz,z\rangle-\|Nz\|^2$, it follows that $\|E_\rho q_b\|\le\sqrt6\,\rho^{1/4}$. Equation (2) now yields the dimension-free **signed** estimate
$$
 -m\langle\delta_b,E_\rho w\rangle
 = m g_b^{\rm mean}\langle q_b,E_\rho w\rangle
    + O(m\sqrt{E_b+4}\sqrt\rho\,\|E_\rho w\|).                    \tag{4}
$$
At critical energy take $\rho=T^{-2}G^{-2}$. All of the inner outgoing pairing except this one scalar costs $O(T^{1/4}/G)$. On the smaller interval $\rho_0=T^{-3}G^{-4}$ the scalar itself costs $O(T^{1/4}/G)$ by (3) and the forward defect estimate. More generally any $\rho_0=o(T^{-3})$ pays the whole such interval at critical energy. At zero, $Nz=0$ by the same interpolation limit and $\langle q_b,z\rangle=0$, so the entire exact nullspace cancels in the true outgoing velocity. These payments use the true terminal state beyond the operator cut (1).

### What remains in the charged comparison

Let $B_{\rho,\tau}=E_\tau-E_\rho$ with $0<\rho\le\tau$. Apply the proof of (1) to $(I-E_\rho)w$ and (4) to $E_\rho w$ in the **true** outgoing step. This gives
$$
\begin{aligned}
 H={}&-m\langle A^T F_\tau u,B_{\rho,\tau}w\rangle
       +m g_b^{\rm mean}\langle q_b,E_\rho w\rangle
       -m\langle Y,(I-E_\rho)w\rangle-Z-E_v\\
    &+O(T^{1/4}/G+m\sqrt{E_b+4}\sqrt\rho).
\end{aligned}                                                        \tag{5}
$$
At the critical choice $\rho=T^{-2}G^{-2}$ the scalar can even be tested on $(E_\rho-E_{\rho_0})w$ at the same cost. For the phase-variation premise, or separate marked and bulk **norm** prices, the remaining activity in (5) is subcritical. In particular (4) then evaluates the corresponding inner part of the genuine homogeneous binomial response at the same precision: replace $\delta_b$ there by $A^Tu$, even by $A^TF_\tau u$ after the input error in (1). If the only known price is the signed scalar on $v$, redistribution across projections requires care: equation (1) with the original whole-test price remains valid, and (5) retains its displayed complementary activity until that pairing is priced. An alternative sufficient premise for (5) is a price only for $m\langle Y,(I-E_\rho)w\rangle$, allowing arbitrary activity on $E_\rho w$. This removes the need for a separate inner activity hypothesis, with (4) still charging its mean. There is no general implication between small whole-test and small complementary scalar prices.

Every identity above holds on visiting primes. On those primes keep both unpriced activity streams in (5) on the displayed complement, or in the original uncut ledger on the whole test. The inner **combined** activity and homogeneous term are accounted for by (4). This gives no automatic payment of the visiting adjoint's second rectangle, temporal costs, signed affine correction or actual prefix. On honest empty visits the inherited first-rectangle interpretation uses the actual signed prefix, zero honest affine defect and $O(1+G^2)$ static Abel costs. The primal $Z$ and signed $E_v$ stay intact throughout.

For $\sqrt T\ll E_b\le8T$, one uniform choice in (5) is $\rho=T^{-5/2}G^{-2}$; (3) gives $g_b^{\rm mean}=O(T^{1/8})$. Thus $\rho_0=T^{-7/2}G^{-4}$ pays the complete smaller inner interval at $O(T^{1/4}/G)$ even on this branch. These conservative rates use only energy and late speed. They leave the wider signed terms open. For $E_b=o(\sqrt T)$ the original support identity directly gives $H\le\sqrt{E_b}=o(T^{1/4})$.

## Why the surviving scalar matters in the Walsh comparison

Consider the audited five-cell Walsh example in the two R262 reports and the R263 audit. Here $q=2^k$, $n=2q^2$, $0<\eta<\gamma=\sqrt2-1$, and $c_y=4\,2^{-1/4}y$. The following are inherited trajectory estimates: the unit receiver is eventually the normalized $A'$ indicator $v$, visits are empty, $E_b\asymp\sqrt T$, $m\|Y\|=o(T^{1/4})$, $\|u\|=O(q^{-1/2})$, $-m\langle\delta_b,v\rangle/T^{1/4}\to c_\gamma$, $Z/T^{1/4}\to c_\eta$, and $E_v=o(T^{1/4})$. Both starts and floors and all signed charges in this statement are the model versions of the originals. In particular $\|\delta_b\|\le\|u\|$ by the true nonexpansive update, and $m/T^{1/4}\asymp\sqrt q$. The following calculation locates the score within the **genuine smooth-slope pencil of the model**.

Work on the centered four-dimensional subspace of its five orthonormal cell indicators for $0,A',A_1,E_+,E_-$. Its complement in the centered ambient space reduces the frozen matrices, and the endpoints have zero component there. In these coordinates $j$ is the vector of square roots of cell sizes divided by $\sqrt n$. Put $W=(e_{E_+}-e_{E_-})/\sqrt2$. The two orthonormal negative directions of $Q$ are the normalized centered $A_0=\{0\}\cup A'$ indicator $V_0$, and $(U_0-W)/\sqrt2$, with $U_0$ the normalized $e_0-1_{A_0}/q$ in site coordinates. In cell coordinates $V_0=v+O(q^{-1/2})$, $U_0\to e_0$, $j\to(e_{E_+}+e_{E_-})/\sqrt2$. The bulk signs are $-,-,+,-$ and the smooth root entry tends to zero by the inherited $|x_b(0)|=O(T/q)$. In the limiting centered basis $e_0,v,e_{A_1},W$, the reflection $K$ interchanges $e_0,W$ and has eigenvalues $-1,+1$ on $v,e_{A_1}$ respectively. The limit of $S$ is $\operatorname{diag}(0,-1,-1,0)$. Hence $N$ tends to $\operatorname{diag}(1,0,2,1)$ in converging orthonormal bases. The limiting $KN^2$ has a simple zero along $v$ and three singular values bounded away from zero.

Here is the rate for the unique small genuine pencil eigenvalue $\lambda_*$. Let $y=Pv/\|Pv\|$ so $y-v=O(q^{-1/2})$. Since $KV_0=-V_0$, the positive operator $I+K$ on the centered space satisfies $\langle(I+K)y,y\rangle=O(q^{-1})$ and $\|(I+K)y\|=O(q^{-1/2})$. Similarly $I+M_b$ is positive, annihilates $v$, and has norm at most two, giving the same bounds for $I+S$ on $y$. Use
$$
 N=(I+K)+(I+S)-(I+K)(I+S).
$$
Then $\|Ny\|+\|N^*y\|=O(q^{-1/2})$ and $|\langle Ny,y\rangle|=O(q^{-1})$ by pairing the product on both sides. In a basis starting with $y$, the complementary three-by-three block of $N$ has bounded norm and inverse by its limit. Its scalar Schur complement costs $O(q^{-1})$, including the product of the off-diagonal blocks. Thus $|\det N|=O(q^{-1})$. Since $|\det\Lambda|=|\det N|^2$ and the other three eigenvalues stay separated from zero, $|\lambda_*|=O(q^{-2})$. Its one-dimensional spectral projector converges to $vv^*$ by the isolated simple eigenvalue of the limiting real symmetric matrix.

Now $q^{-2}\asymp T^{-3}$, so this eigenline lies inside $\rho=T^{-2}G^{-2}$ for all sufficiently large $q$. Its projected receiver differs from $v$ by $o(1)$. The velocity bound above therefore gives
$$
 -m\langle\delta_b,E_\rho Pv\rangle/T^{1/4}\longrightarrow c_\gamma,
 \qquad
 m g_b^{\rm mean}\langle q_b,E_\rho Pv\rangle/T^{1/4}
       \longrightarrow c_\gamma.                                    \tag{6}
$$
The second limit follows from (4). In fact $|\lambda_*|\asymp T^{-3}$: if along a subsequence it were $o(T^{-3})$, the single eigenline contribution there would be $o(T^{1/4})$ by the complete inner bound following (4) and the model's bounded mean from (3). This contradicts the first limit. The homogeneous inner contribution has the same limit by the model's norm activity price. Applying $F_\tau$ on its input costs $o(T^{1/4})$ as well.

On the same invariant cells the full binary $U=QD_b$ has smallest absolute eigenangle $2\beta$, with $\sin\beta=(1-1/\sqrt2)/\sqrt{3q}+O(q^{-1})$ by R262. Since $\Lambda_0=Q(I-U)^2$ and $U$ is orthogonal, the smallest singular value of $\Lambda_0$ on the cells is $4\sin^2\beta\asymp q^{-1}$. The binary projector for $[-\rho,\rho]$ therefore annihilates the receiver, both before and after centering it. Replacing the genuine **inner output projector alone** by this binary one gives zero, even with the true middle power and the true outer input projection. The missed term divided by $T^{1/4}$ tends to $c_\gamma$. Keeping the genuine annular term and dropping this inner term would turn the normalized excess from $c_\gamma-c_\eta>0$ to $-c_\eta<0$. This refutes that weighted shortcut at decision scale on the model. It neither tests binary substitution at the coarser outer threshold $\tau$ nor produces a prime counterexample.

## Finite genuine-prime evidence

At the same fixed $\eta=1/200$ the inner mean score takes both signs. The entries below include the factor $m$, with no division by $T^{1/4}$. All columns are rounded from outward intervals. The penultimate column keeps the original signed activity against the whole receiver.

| $p$ | $T$ | $m g_b^{\rm mean}\langle q_b,E_\rho Pv\rangle$ | $-m\langle\delta_b,E_\rho Pv\rangle$ | $Z$ | $E_v$ | $-m\langle Y,v\rangle$ | $H$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 97 | 4 | 0.074302 | 0.068316 | 0.190778 | −0.307432 | −0.078056 | 0.160824 |
| 389 | 6 | −0.025086 | −0.025064 | 0.090607 | −0.511388 | −0.030248 | 0.290227 |

The interval replay starts from integer residue symbols and both zero starts, propagates the exact-input DFT with 512-bit Arb balls, decides every required strict sign and hinge site, and checks the original signed ledger. Both prime receivers have empty visits. It computes $E_\rho Pv$ on the full space with the genuine zero extension and centered input; the added constant zero mode contributes nothing. As in the R262 sharp-arc replay, dyadic Ritz pairs $(d_i,y_i)$ are trial inputs only. With $c_i=\langle y_i,Pv\rangle$, the error in $\sum_{|d_i|<\rho} c_i y_i$ is at most
$$
 \left\|Pv-\sum_i c_i y_i\right\|+
 \sum_i |c_i|\,\frac{\|\Lambda y_i-d_i y_i\|}{\big||d_i|-\rho\big|}.
$$
The spectral theorem bounds the part of each vector on the opposite side of the boundary, and the reconstruction error covers imperfect trial orthogonality. Every denominator is certified positive. Multiplying the norm error by the norm of the exact tested vector yields the archived scalar enclosure. These two primes exclude a universal one-sided finite sign for the inner mean, with no assertion that either finite row satisfies an asymptotic activity premise.

A separate binary64 replay checks the adjoint identities, both Hilbert-space projections with the actual middle power, the threshold remainder, the componentwise ledger, and the complete activity recurrence for four primes and three Walsh cell sizes. It also checks the binomial expansion on each prime. Its output divides the scores by $T^{1/4}$. At Walsh $q=65536$, $T=2048$, the normalized genuine inner homogeneous score is $1.37802250$, the binary-inner substitute is zero, and the scalar in (4) is $1.37065257$. The model lower bound and the scale in (6) come from the analytic argument.

## Ranked next comparison · no dispatch

On genuine primes with honest empty visits and critical energy, take $\rho=T^{-2}G^{-2}$, $\rho_0=T^{-3}G^{-4}$ and $\tau=G/\sqrt T$. Start with the exported norm-paid case. With $J_T=\{0\le i\le T:|i-T/2|\le\sqrt{T\log T}\}$, test the **one signed annular comparison**
$$
 -m\sum_{i\in J_T}2^{-T}\binom Ti
    \langle C^i F_\tau\delta_{3T},(E_\tau-E_\rho)Pv\rangle
 \ \le\ Z+E_v
      -m g_b^{\rm mean}\langle q_b,(E_\rho-E_{\rho_0})Pv\rangle
      +o(T^{1/4}).
$$
Equation (5) also gives this test under a subcritical signed complementary activity price alone. A uniform upper bound for each fixed $\eta$ settles the corresponding first tail on that subclass. A positive $T^{1/4}$-normalized limsup of left minus priced right along qualifying primes violates it there. With unpriced complementary activity, add its signed score to the left. The Walsh limit makes a termwise sign assumption on the mean an inadequate substitute for this comparison.

## Replay and provenance

From the repository root the following command checks all nine bound input digests, repeats both numerical jobs, checks the saved output bytes, verifies UTF-8 and mathematical delimiters against Pandoc's parsed math nodes, and prints the complete artifact digests. The replay environment used Python 3.12.11, NumPy 2.3.5, python-flint 0.9.0 and Pandoc 3.10.

~~~sh
.venv/bin/python -B - <<'PY'
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json, os, re, subprocess, sys

prefix = Path("research")
inputs = {
    "coordination/round-263.json": "7b3dd8a22e54753902bb2bb053ef026829f5f0805fc97494619c3a086d11c5b1",
    "research/round-262-acceptance.json": "4b6cd116185198a7d8ecd1b79d97a831c042a6af80e3f9a829ed00c1a91bc61c",
    "research/round-263-acceptance.json": "85f2ae9f23ea9ff849fc376bc4ed1d36d5501e97c4dc3afc41b467efe3a2da83",
    "research/gpt-centered-root-mean-response-263.md": "a1ab7e84cff11a0a7ae61894f739082404dc56347c5fb9983eb16bea1682097f",
    "research/gpt-independent-audit-263.md": "37e9dc04979e06f4bcd3b92853f4aa5180acc35b353d4922ef1b06532eec19eb",
    "research/gpt-outgoing-velocity-freeze-262.md": "eff04f2cb3d5af5645222da6341ec850696614c58935be922da518ccbc28046e",
    "research/gpt-independent-audit-262.md": "d02b657af079927cfc37e793164a81310113233c177233fa40885df0b8bbaf9c",
    "research/gpt-isolated-audit-220.md": "467288ad2864cb4c2e1dfe5763890b53417d63aea6e79da0d6a4875d697b9e58",
    "coordination/drafts/round-264-real-pencil-binomial-cut.md": "f3d8d3a16fd6d3d87e7a6f02046dbad97fafee86efc8847ab9ec17bfc3730e00",
}
for name, expected in inputs.items():
    assert sha256(Path(name).read_bytes()).hexdigest() == expected, name
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
report = prefix/"gpt-real-pencil-binomial-cut-264.md"
outputs = [report]
for label in ("check", "prime"):
    stem = prefix/f"paley-264-real-pencil-binomial-cut-{label}"
    program, data = stem.with_suffix(".py"), stem.with_suffix(".jsonl")
    assert subprocess.check_output([sys.executable, "-B", program], env=env) == data.read_bytes()
    outputs.extend([program, data])
source = report.read_bytes().decode("utf-8", "strict")
parts = re.split(r"(?m)^~~~(?:sh)?\n", source)
assert len(parts) == 3
visible = parts[0] + parts[2]
tokens = re.findall(r"(?<!\\)\$\$|(?<!\\)\$", visible)
assert len(tokens) % 2 == 0 and tokens[::2] == tokens[1::2]
expected = Counter("InlineMath" if op == "$" else "DisplayMath" for op in tokens[::2])
parsed = json.loads(subprocess.check_output(
    ["pandoc", "-f", "markdown+tex_math_dollars", "-t", "json", report]))
actual = Counter()
def walk(node):
    if isinstance(node, list):
        for item in node:
            walk(item)
    elif isinstance(node, dict):
        if node.get("t") == "Math":
            tag, tex = node["c"]
            actual[tag["t"]] += 1
            depth = 0
            for char in re.findall(r"(?<!\\)[{}]", tex):
                depth += 1 if char == "{" else -1
                assert depth >= 0, tex
            assert depth == 0, tex
        for value in node.values():
            walk(value)
walk(parsed["blocks"])
assert expected == actual, (expected, actual)
print("Bound inputs, both byte replays, UTF-8 and math checks passed", dict(actual))
for path in outputs:
    raw = path.read_bytes()
    raw.decode("utf-8", "strict")
    print(sha256(raw).hexdigest(), path)
PY
~~~

The saved binary64 program and seven rows have SHA-256 `8c91957662f81c5663b7c5c82022544bf09ffd55ff23f5f0651a32ff2e6eb5bb` and `4f9f0adfdab423526dcc5132fbbcce281598030b6a6bf25be0c8074deb0de4c4`, respectively. The 512-bit prime program and two enclosure rows have SHA-256 `f8e4a8c5435ad49a026bdbafe866c14ffc4d3ac66a2adc718bed64c415befd34` and `86c416a7750a6e7747cbfbf610f6258b052a580a76d8840ae660cb30239cff6a`. The command also hashes this complete report; its digest is supplied in the handback.

## Verdict

At critical energy the genuine terminal identity pays the complete outgoing contribution on $|\lambda|=o(T^{-3})$ at decision scale. On $|\lambda|\le T^{-2}/\log^2(2+T)$ it leaves just the signed mean coefficient in (4), with $O(T^{1/4}/\log(2+T))$ error. Norm-paid activity transfers these conclusions to the actual homogeneous power. Without that price, (5) keeps the entire unpriced complementary activity. The inherited Walsh orbit attains the $T^{-3}$ scale and loses a positive decision-scale term under binary inner-projector substitution. The finite prime mean term has both signs. The annular prime comparison against the full debit and signed drift, the higher-energy branch and the ordinary prime theta limit remain open.
