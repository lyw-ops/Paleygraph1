# R307 派后候选 · 原终端宽度的五阶矩

来源为会话 `01a23680-e24b-7361-b9dd-4c7e8dcfc1e5`。候选归入 `cand:delayed-window-negative-tail`。新宽度的平移试验推导与平方截断外推待独立审查。原 R306、R307 的限定验收沿用各自范围。[R306 验收](../../research/round-306-acceptance.json) · [R307 验收](../../research/round-307-acceptance.json)

## 真素数的充分输入

对真素数 \(p\equiv1\bmod4\)，固定普通负号，设 \(n=(p-1)/2\)、\(T=\lceil n^{1/3}\rceil\)、\(b=4T\)，此处取 \(h=b\)、\(t=1/(2b)\)。令 \(s_b=b/T^{3/2}\)、\(L_b=s_b/t=2b^2/T^{3/2}\asymp n^{1/6}\)。\(d_\sigma\) 是在该 \(t\) 下真实根一软优化器的 KKT 对偶。用计数范数，定义
\[
 M_{5,\sigma}=n^{3/2}\sum_{i\ne0}d_{\sigma,i}^5,\qquad k=\lceil\sqrt n\rceil .
\]
R306 已审式 (4) 覆盖每个整数 \(2\le h\le b\)。在 \(h=b\) 给 \(M_b\lesssim b G_-(b)\)，其中 \(M_b\) 包含原零起点至时刻 \(b\) 的平方前缀最大值。故足够证明 \(G_-(b)=o(s_b)=o(T^{-1/2})\)。原固定阈值的带信用尾项仍经 R227／R220 的已审接口。[完整前缀比较](../../research/gpt-review-wide-gap-transfer-square-306.md#the-soft-optimum-its-sign-and-the-full-prefix)

把 R307 平移试验的同一均值和投影成本用在 \(h=b\)。由 Hölder，
\[
 S_k(d_-)\le k^{4/5}\left(\sum_{i\ne0}d_{-,i}^5\right)^{1/5}
 \lesssim n^{1/10}M_{5,-}^{1/5}.
\]
所以普通 \(M_{5,-}=O(1)\) 已给 \(S_k=o(L_b)\)。更一般地，\(M_{5,-}=O(n^\delta)\) 且固定 \(\delta<1/3\) 也足以支付此预算。第二预算仍为 \(\|(d_+)_{\rm bulk}\|_2^2=o(L_b)\)。

若两符号的 \(M_{5,\sigma}\) 都是 \(O(1)\)，Hölder 给 \(\|(d_+)_{\rm bulk}\|_2^2=O(1)\)，互易 KKT 给 \(\|P_-x_-\|_2^2=O(1)\)。对 R307 指定试验行，根因子仍为 \(1+O(t)\)，均值增量为 \(O(t(1+S_k))\)，负投影范数为 \(O(1+tS_k)\)。代入硬目标得到
\[
 G_-(b)\lesssim t n^{1/10}=O(n^{-7/30}),\qquad
 M_b=O(n^{1/10})=o(\sqrt T).
\]
这是条件估计。旧宽 \(h=\lceil2T^{9/10}\rceil\) 的 \(L\asymp n^{1/10}\)，普通有界五阶只给顶和 \(O(L)\)。在该旧宽，需要另有小量，例如前一补记中移动阈值以上的五阶尾消失。静态反例与是否能对真实软优化器证明五阶界是两件事。[平移试验](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-translated-trial-and-its-two-budgets) · [旧宽静态端点](round-307-static-fifth-moment-obstruction.md)

## 同一矩输入的真平方判别

令 \(q=r^2\)，其中 \(r\) 是任意奇素数幂，\(n=(q-1)/2\)。平方硬值 \(H_-(1/h)=\beta^2+t\beta^4\) 的原公式覆盖 \(2\le h\le b\)。R306 的平方截断结论原先只验收到 \(h=\lceil2T^{9/10}\rceil\)。这里重新代入 \(h=b\)，固定足够小的绝对常数 \(c_0>0\)，置 \(\Delta=c_0b^{-2/3}\) 及原列帽阈值 \(\varepsilon=\Delta/C_r\)。式 (5) 的误差比由 \(r\varepsilon^{3/2}\asymp r/b\to\infty\) 和 \(q^{-1}=o(\sqrt\varepsilon)\) 控制。截断的根代价相对 \(\Delta\) 为 \(O(b\Delta/n)=o(1)\)，体部代价相对 \(\Delta\) 由 \(b\Delta^{3/2}=c_0^{3/2}\) 控制。因而候选延伸为
\[
 G_-(b)\gtrsim b^{-2/3}.
\]
由同宽硬值、根和均值的原平方梳恒等式，\(a=\langle j,x_-\rangle\le\sqrt{M_-}\le\beta-\Omega(b^{-2/3})\) 给梳上非根和 \(D_C\gtrsim b^{1/3}\)。对 \(|C|-1\asymp\sqrt n\) 个梳点用 Hölder 得
\[
 M_{5,-}\ \ge\ \frac{n^{3/2}D_C^5}{(|C|-1)^4}\ \gtrsim\ n^{1/18}.
\]
该判别针对有界五阶输入，也排除平方侧的 \(M_{5,-}=O(n^\delta)\) 对固定 \(\delta<1/18\)。这个范围在素数端仍足以支付正部。平方价差下界 \(b^{-2/3}\) 小于原前缀比较所需的 \(s_b\asymp T^{-1/2}\) 尺度。它本身不裁决平方侧的完整前缀估计。[R306 截断证明](../../research/gpt-review-wide-gap-transfer-square-306.md#moving-cap-root-correction-and-net-improvement) · [R307 平方梳恒等式](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-genuine-square-comb-and-the-critical-sixth-moment)

## 有限诊断与剩余义务

| 实际优化器 | \(b=32\) 的 \(M_5\) | \(b=72\) 的 \(M_5\) | \(b=148\) 的 \(M_5\) |
|---|---:|---:|---:|
| 真素数负 | 76.4 | 120.2 | 149.4 |
| 真素数正 | 77.7 | 151.8 | 140.6 |
| 真平方负 | \(3.57\cdot10^5\) | \(7.81\cdot10^6\) | \(9.51\cdot10^7\) |
| 真平方正 | 12.6 | 40.9 | 67.7 |

上表保留来稿的 binary64 便阅读数。已另行逐字节复放 \(b=32,72\) 的八行 160 位 Arb 向外区间。两对域分别是 \(1009/31^2\) 与 \(10193/103^2\)，每个域核正负两侧。先用收缩残差在计数范数中圈定真实固定点，再恢复实际根归一对偶 \(d_\sigma\)，只对非根坐标求归一五阶矩。两对的平方负侧下端均超过 \(300000\)，其余六行的上端均低于 \(160\)。最大固定点计数范数半径的上界小于 \(1.011\times10^{-12}\)。此前 R306 的 \(h=b\) 四域区间是有限价差比较。[五阶矩区间](../drafts/round-307-terminal-fifth-replay/interval.jsonl) · [复放回执](../drafts/round-307-terminal-fifth-replay/replay.json) · [R306 有限价差](round-306.md)

以下仍为来稿 binary64 诊断。三宽样本仅在平方负侧观察到非根 \(Z_i=\sqrt n\,d_{\sigma,i}>0.1L_b\)。另有 \(b=172\) 的 \(p=151337\) 正、负侧五阶矩分别为 \(146.2,143.7\)，真平方 \(389^2\) 正、负侧分别为 \(69.6,1.615\times10^8\)。在旧宽 \(h=\lceil 2T^{9/10}\rceil\)，\(Z>0.25L\) 的五阶截尾读数在 \(p=1032193\) 两侧为 \(0.297,0.106\)，来稿未标明这两个数的符号次序。真平方负、正侧分别为 \(5.293\times10^6,0.103\)。

这一候选用原终端宽度减轻了正预算的假设，并给同一个矩输入提出了渐近平方对照。可对照审查平移试验的新尺度、平方截断误差和梳上的 \(1/18\) 指数。真素数的实际 \(M_{5,-}\) 估计及对侧平方能量仍待证明，均属于原第一道尾项的同一充分路线。
