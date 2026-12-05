# R307 后续补议 · 真实软优化器的直接平方负荷

材料来自会话 `01a23680-e24b-7361-b9dd-4c7e8dcfc1e5`。下列比较和平方接触是本次拟独审的派后候选，服务同一第一道带信用尾项。

## What we learned · 可用前提与新候选

取合格 \(q\equiv1\bmod4\)、\(n=(q-1)/2\)、\(T=\lceil n^{1/3}\rceil\)、原终端 \(b=4T\)。令 \(b\le h\le4T^2\) 为整数、\(t=1/(2h)\)，\(x_-\) 为普通负号真实根一软优化器，\(d_-=Q_-x_-\)、\(M=M_-(t)\)。原普通零起点轨道以 \(z_s\) 记，\(M_b=\max_{0\le s\le b}\|z_s\|_2^2\)。下文范数均为计数范数。

**直接传递候选。** 令 \(V=(x_--d_-)/\sqrt M\)。R306 压缩到价差前的比较来自原 \(-K\) 阻尼点、普通侧 \(-V\) 和非扩张性，给 \(\|z_s\|\le(2+s/(2h-1))\|V\|\)。在 \(h\ge b\) 可直接取前缀最大值。用互易 \(x_-=M d_+\)，真实非根互补和根 \(x_{-,0}=1,d_{-,0}=M\)，候选有精确拆分
\[
 \|V\|^2=\frac{(1-M)^2}{M}+\frac{\|(d_-)_{\rm bulk}\|^2}{M}+M\|(d_+)_{\rm bulk}\|^2 .
\]
因此两个实际非根平方负荷之和 \(o(\sqrt T)\) 足以给 \(M_b=o(\sqrt T)\)，再接原 R227/R220 的固定阈值、底板、真实零底板端点与带信用尾项。宽度上界 \(4T^2\) 用于下述平方障碍。新充分比较绕开严格试验的正修正、旧标量价差和五阶矩。[R306 阻尼点及遍历比较](../../research/gpt-review-wide-gap-transfer-square-306.md#the-soft-optimum-its-sign-and-the-full-prefix) · [R307 互易 KKT](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-translated-trial-and-its-two-budgets)

**真平方单侧下界候选。** 对 \(q=r^2\) 的任意奇素数幂 \(r\)，复用 R305 两见证 \(A=\beta\mathbf1_C,\ B=j+\beta P_-e_0\)，其中 \(C\) 为子域梳、\(\beta=(r-1)/\sqrt n\)、\(j=\mathbf1/\sqrt n\)。均值坐标各为一，根为 \(\beta,1/\beta\)，中心部分分别位于正负扇区。 \(\|P_+A\|\lesssim\sqrt r\)。非根 \(B_i=\frac r{r+1}(1-\lambda_i)/\sqrt n\)，\(\lambda_i=n(Ke_0)_i/r\)。置 \(X=x_-/\sqrt M,\ D=d_-/\sqrt M,\ Y=1+\|D_{\rm bulk}\|^2\)。公共均值坐标 \(g\le1\)、根乘积一、两根有界。谱分解及两见证给
\[
 \beta X_0\le\langle A,X\rangle=g+t\langle P_+A,D\rangle
       \le g+Ct\sqrt{rY},\qquad
 \langle B,D\rangle=(1-t)g+t\langle B,X\rangle\le g+Ct.
\]
配对后 \(g\ge(1+Ct\sqrt{rY})^{-1}-Ct\)，并有 \(W=\sum_{i\ne0}B_iD_i\lesssim t\sqrt{rY}\)。若 \(t\sqrt{rY}\) 超过固定小常数，\(Y\gtrsim h^2/r\) 已足。否则用 \(\varepsilon=C_0t\sqrt{rY}\le1/4\)，取 \(C_0\) 足够大。此时 \(g\ge3/4\)，而 \(D\) 的非根总质量是 \(g\sqrt n-O(1)\)。\(\lambda_i<1-\varepsilon\) 上的权重 \(B_i\gtrsim\varepsilon/\sqrt n\)，所以至少固定比例的 \(\sqrt n\) 质量留在列帽。

令 \(N\asymp\varepsilon^{-1/2}\) 且取常数因子足够小。列帽上，\(\lambda_i=\operatorname{Re}(\gamma w)\) 与 \(|w|=1\) 允许 Fejér 测试 \(N^{-2}|\sum_{0\le j<N}(\gamma w)^j|^2\) 有固定正下界。常数系数为 \(1/N\)，系数绝对和一。Katz 的两提升矩给列帽密度 \(O(1/N+N/r+q^{-1})\)。因为 \(\varepsilon\gtrsim t\sqrt r\)、\(h\le4T^2\)，\(r\varepsilon\gtrsim r^{3/2}/h\to\infty\)，密度至多 \(O(\sqrt\varepsilon)\)。Cauchy 于是给 \(Y\gtrsim\varepsilon^{-1/2}\)，即 \(Y^{5/4}\gtrsim t^{-1/2}r^{-1/4}\)。由 \(M\asymp1\)，候选为 \(1+\|(d_-)_{\rm bulk}\|^2\gtrsim(h^2/r)^{1/5}\)。在 \(h=b\) 量级为 \(n^{1/30}\)，在 \(h=4T^2\) 量级达到 \(\sqrt T\)。此下界只涉及平方实际软对偶。原平方 \(b\) 冷轨道是否有临界下界仍开放。[R305 见证与列](../../research/gpt-review-square-prefix-energy-305.md#the-two-rows) · [R199 Katz 转录](../../research/native-claude-audit-199.md#katz-9496-at-the-primary-source)

## What resists · 同一义务

`cand:delayed-window-negative-tail`。需要真素数全族的实际两侧平方负荷和 \(o(\sqrt T)\)，在选定的单一宽度上才能使用新比较。若先查 \(h=b\)，负侧 \(O(n^\delta)\)、固定 \(\delta<1/30\)，可与平方下界区分，且仍需对侧预算。若选 \(h=4T^2\)，可直接对同一预算做临界对照。来稿的两配对在 \(h=256,1296\) 的负、正侧归一非根平方负荷依次为 \(1009\) 的 \(0.866,0.905\)，\(31^2\) 的 \(16.694,0.273\)，\(10193\) 的 \(0.644,0.671\)，\(103^2\) 的 \(42.847,0.181\)。这些是来稿报告的 binary64 数据，暂未复放。

## Proposed next step · 调度选择

只提一项限定独审，核直接传递及真平方单侧接触，特别核宽度范围、根乘积、列帽质量、Fejér 次数和两个端点。若通过，原尾项新增一条不经硬价差的充分路，平方障碍只在 \(4T^2\) 触及拟议预算。若不通过，记录最先断点及可支持的宽度范围。

| 暂置路线 | 依据 |
|---|---|
| 同时派 \(b\) 与 \(4T^2\) 的真素数研究 | 两者都要实际对偶负荷。先审不同尺度的传递与对照，复用之后只选一宽。 |
| 重做原宽五阶或严格价差 | 现候选直接用平方负荷，原候选及已验收范围保留。 |
| 用平方负荷下界推出原冷轨道下界 | 直接比较只有从优化器负荷上界到冷前缀上界这一方向。 |

## Reading path · 归档

[R307 验收](../../research/round-307-acceptance.json) · [R306 比较](../../research/gpt-review-wide-gap-transfer-square-306.md) · [R305 平方见证](../../research/gpt-review-square-prefix-energy-305.md) · [R307 互易](../../research/gpt-review-wide-gap-optimizer-repairs-307.md) · [原终端五阶候选](round-307-terminal-width-fifth-moment-candidate.md)
