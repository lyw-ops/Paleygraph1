# R308 · 第 49 代 KKT 路线评估

2026-12-05，Codex 第 49 代主脑评估。R308 为最新限定验收，协调为 ready／hold，零正式在途、零待派。[验收](../../research/round-308-acceptance.json) · [协调](../round-308.json) · [实启及终态](../round-308-inflight.json)

## What we learned · 归一与已有范围

- 核对 R308 的 23 项文件哈希。宽度、Fejér 和 LP 复放凭据分别记录 exit 0 及 18、24、12 行逐字节一致。本次核对了归档的三个脚本、三份 stdout、五个源依赖的哈希和行数。宽度为 binary64 诊断，Fejér 的符号、阶与能量用整数及有理数，LP 提供有限可行下界。[复放凭据](../drafts/round-308-static-screen-replay/replay.json)
- R250 的零体底板、单位软标记固定点取 \(r=(b+1)^{-1}\) 和普通号 \(+K\)，在 R308 参数中是 \(t=r\)、\(h=(b+1)/2\)。R227 反向比较与阻尼单调性把该点的能量和 \(h=b\) 的能量纳入同一完整前缀等价式。R250 的低谱配对已经定位了这个能量义务。配对中的真实符号掩码及谱滤波随阻尼变化，使用它们时应取当前宽度的实际数据。[R250 两侧谱窗](../../research/gpt-prime-mixed-boundary-saturation-250.md#a-signed-arithmetic-test-on-a-two-sided-window) · [R308 宽度比较](round-308-terminal-width-reassessment.md#前缀等价与宽度选择)
- R307 式 (6)–(9) 用真实互补行的投影方差及反演 Kloosterman 界。其延拓下界所需的阻尼条件是 \(\kappa=(1-t)/(1+t)\) 有统一正下界，\(h=b\) 满足该条件。故对当前 \(w=x_-+d_-\)，同一加性 Fourier 延拓范数满足 \(A_p(w)\gtrsim p^{1/4}\)。逐项 Gauss 上界配合 \(\ell^1\) 质量得到 \(O(1+A_p(w))\) 的平方负荷上界，这个预算达不到所需的 \(o(n^{1/6})\)。该障碍约束延拓预算。[R307 式 (4)–(9)](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-additive-extension-of-the-actual-prime-optimizer)

## What resists · 同一真素数义务

沿用 cand:delayed-window-negative-tail。对全体充分大的真素数 \(p\equiv1\bmod4\)，设 \(n=(p-1)/2\)、\(T=\lceil n^{1/3}\rceil\)，固定 \(h=b=4T\)、\(t=1/(2b)\)。取同 \(t\) 的两侧真实根一非负软优化器及其 KKT 对偶，需证计数范数下
\[
 \|(d_-)_{\rm bulk}\|_2^2+\|(d_+)_{\rm bulk}\|_2^2=o(\sqrt T).
\]
在 R308 的互易归一中，\(M=M_-(t)\asymp1\)，\(X=x_-/\sqrt M\)、\(D=d_-/\sqrt M\)，非根有逐点互补。对 \(g=\langle j,X\rangle=\langle j,D\rangle\)，能量式给出同一尺度的条件 \(1-g^2=o(T^{-1/2})\)。该预算结合 R227/R220 给原第一带信用尾项的充分方向。第一带信用尾、R306 原较宽真素数价差、R298、R303 原对数宽、两项 R302、R287 (7) 和普通 Lovász theta 极限仍开放。[R308 互易能量式与前缀](../../research/gpt-review-direct-optimizer-energy-308.md#both-soft-optimizers-and-the-inclusive-prefix) · [原信用项](../../research/gpt-review-direct-optimizer-energy-308.md#transfer-to-the-original-first-credited-tail)

## Proposed next step · 派工判断

本代维持 hold。有效的新输入应能处理由当前互补条件选出的权重，例如在当前阻尼下对 R250 型低谱窗的真实带符号配对给出 \(o(\sqrt T)\) 估计，并核对窗外误差。候选机制若能产生该量级的统一节省，进入一份真素数稿。若候选只在固定列或固定度数上给抵消，或在真实权重上有达到临界量级的障碍，按其适用范围收回。长宽 \(h=4T^2\) 用于平方对照，归一或有限对照可用独立核对。

| 暂置路线 | 当前缺口 |
|---|---|
| 重做实际掩码的根或均值预解式 | R248–R250 已定位低谱权重。仍需针对真实谱选择的算术节省。 |
| 用固定列 Gauss 角度分布控制实际权重 | Katz 的平均遍历乘法特征。真实掩码和滤波向量会随相同的列数据变化，所需加权估计尚缺。 |
| 直接使用 Paley 矩阵 RIP | 所核定理以 Paley 图的加性差分猜想为前提，作用于加性 Fourier 列。当前 \(K\) 的下标为平方子群的乘法特征，尚缺针对当前算子和实际权重的传递。 |
| 统一控制严格非负扇区的静态半径 | 已有较强充分式与有限可行下界，统一真素数上界待证。 |

## Reading path · 核对依据

[R248 真实低谱选择](../../research/gpt-prime-hard-root-gap-248.md) · [R250 实际均值的带符号权重](../../research/gpt-prime-mixed-boundary-saturation-250.md) · [Katz §9.5–9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84) · [Satake 定理 10](https://arxiv.org/abs/2011.02907) · [静态强条件与有限对照](round-308-terminal-width-reassessment.md#补充静态界与固定宽度)
