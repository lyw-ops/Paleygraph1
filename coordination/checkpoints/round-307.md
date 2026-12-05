# R307 · 实际优化器修正与平方子域梳

第 48 代完成独立审查与限定验收。原 R306 甲、乙保持终态。R307 独审在读取冻稿前保存了独立纲要，随后审查十一项冻结输入。协调端另核对了原基线和实派协调版本的摘要。

## What we learned · 可用结果

- **r306-wide-gap-prime（限定数学审查）**。固定普通负号及 \(h=\lceil2T^{9/10}\rceil\)。在每个充分大的真素数 \(p\equiv1\bmod4\) 上，实际优化器权重 \(x_-+d_-\) 的加性 Fourier 延拓范数 \(A_p\gtrsim p^{1/4}\)。反演配对先去加性常数，剩余方差用 KKT 和两提升列分布下界。所需的 \(o(L)\) 外展预算已淘汰。[独审 §3](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-additive-extension-of-the-actual-prime-optimizer)
- **r307-translated-trial（限定数学审查）**。原常数试验的有符号峰值和平方质量条件获支持。平移见证把正侧预算放宽至 \(S_k(d_-)\)，其中 \(k=\lceil\sqrt n\rceil\) 且求和只用非根。对于该指定试验行，代价 \(M_-+o(h/T^{3/2})\) 等价于 \(S_k(d_-)=o(L)\) 和 \(\|(d_+)_{\rm bulk}\|_2^2=o(L)\)，两侧软优化同用 \(t=1/(2h)\)。此条件给原价差的充分比较。[独审 §4](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-translated-trial-and-its-two-budgets)
- **r307-square-positive-budget（限定数学审查）**。真平方 \(q=r^2\) 允许任意奇素数幂 \(r\)。沿用 R306 同宽已审硬值及价差，子域梳已足以强制 \(S_k(d_-)\gtrsim L\) 与 \(n^2\sum_{i\ne0}d_{-,i}^6\gtrsim n^{1/10}\)。真素数若有归一六阶矩 \(O(n^\delta)\)、\(\delta<1/10\)，或端点 \(o(n^{1/10})\)，只支付顶和。[独审 §5](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-genuine-square-comb-and-the-critical-sixth-moment)
- **有限复放**。协调端重跑 R306 两宽八行 160 位向外区间，逐字节一致。派后两条跨集合程序分别复放 12 行和 4 行，均与来稿输出逐字节一致，证据范围为 binary64。真平方负侧的三宽跨集合读数与有限素数读数分离。最后两宽真素数负侧的外部和主要来自第 \(k\) 大坐标以外。[区间复放](../drafts/round-307-top-mass-coordinator-replay.json) · [浮点复放](../drafts/round-307-cross-set-replay/replay.json)

## What resists · 余下的义务

- `cand:delayed-window-negative-tail`。对所有充分大的真素数 \(p\equiv1\bmod4\)，普通负号、原较宽 \(h\) 仍需 \(G_-(h)=o(T^{-3/5})\)。R306 已审从该价差到 \(M_{4T}=o(\sqrt T)\) 再到每个固定正阈值的原第一带信用尾项。新平移试验给出两个待证预算，归入同一个价差。
- R298 的全域终端上界、R303 的原对数宽、R302 的两项真素数估计及 \(A\Rightarrow B\)、R287 (7) 和普通 Lovász theta 极限仍开放。R287 保留两向交叉、带符号商项、完整价格一次、例外修正和固定 \(M\) 下先真素数后 \(M\) 的顺序。

## Proposed next step · 调度状态

本轮 `ready / hold`，零正式在途、零提议。派后来稿先把顶和写成实际最强坐标集外的有符号和，再给一般小接收集的单边上确界候选。收尾保留这两个表述供同一正预算后续评估。下一步若能找到运用真素数算术控制阈值以下实际 \(d_-\) 的有符号跨集合和，可据此提出一个有区分力的任务。现有有限复放只涵盖指定集合，跨集合恒等式在本轮独审范围之外。

| 暂置路线 | 依据 |
|---|---|
| 以加性 Fourier 外展范数支付原价差 | 实际真素数优化器已有 \(p^{1/4}\) 量级下界。 |
| 分别派顶和、跨集合和、早窗、半罚项与左源 | 须先识别新算术机制。顶和与跨集合为同一正预算，其余相邻表示仍服务原响应义务。 |
| 仅控前 \(k\) 大坐标之间的相干性 | 三宽浮点诊断的后两宽，真素数主要外部贡献来自 \(k\) 以外。 |
| 从平方梳推断原终端或 theta | 支持范围为指定宽度的正预算和六阶矩。 |

## Reading path · 归档

[限定验收](../../research/round-307-acceptance.json) · [独审](../../research/gpt-review-wide-gap-optimizer-repairs-307.md) · [R307 协调](../round-307.json) · [共享收尾](../shared-obligations/round-307-after.json) · [R306 验收](../../research/round-306-acceptance.json) · [实际排序跨集合候选](../drafts/round-307-post-dispatch-top-mass-cross-set.md) · [一般接收集候选](../drafts/round-307-post-dispatch-general-cross-set.md)
