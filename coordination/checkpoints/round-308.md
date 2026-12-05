# R308 · 实际软对偶的平方负荷与原前缀

## What we learned · 可用结果

- **r308-direct-prefix（限定数学审查）**。固定普通负号，\(b=4T\)，在整数 \(h\ge b\) 以 \(t=1/(2h)\) 取同一阻尼下的实际双侧软优化器。令 \(M=M_-(t)\)、\(V=(x_--d_-)/\sqrt M\)。非根互补及互易给 \(\|V\|^2=(1-M)^2/M+\|(d_-)_{\rm bulk}\|^2/M+M\|(d_+)_{\rm bulk}\|^2\)。普通侧的阻尼点为 \(-V\)，原零起点、零体底板、单位软标记的完整平方前缀 \(M_b\lesssim1+\|(d_-)_{\rm bulk}\|^2+\|(d_+)_{\rm bulk}\|^2\)，包括时刻 \(b\)。在任一规定宽度上付清真素数两个负荷，可接 R227/R220 原端点、地板、信用项和每个固定正阈值。[独审式 (2)](../../research/gpt-review-direct-optimizer-energy-308.md#both-soft-optimizers-and-the-inclusive-prefix)
- **r308-square-localized-product（限定数学审查）**。真平方 \(q=r^2\)，\(r\) 为任意充分大的奇素数幂。对每个整数 \(b\le h\le4T^2\)，以 \(C\) 为子域梳，有 \((1+\|(d_-)_{\rm bulk}\|^2)^4(1+\|(d_-)_{C\setminus\{0\}}\|^2)\gtrsim h^2/r\)。单侧负对偶因此在 \(h=b\) 至少为 \(n^{1/30}\) 量级，在 \(h=4T^2\) 达到 \(\sqrt T\) 预算。上限用于 Fejér–Katz 移动列帽。[独审式 (5)](../../research/gpt-review-direct-optimizer-energy-308.md#the-moving-cap-and-the-quantitative-degree-estimate)
- **派后有限复放。** 在 \(h=4T^2=256,1296\) 的两组配对，协调端重跑八行 160 位 Arb 区间，逐字节一致。归一非根平方负荷的平方负侧下界均超过 16，其余六行上界均低于 1。最大计数范数残差半径上界小于 \(5.47\times10^{-10}\)。[复放](../drafts/round-308-damped-bulk-replay/replay.json)

## What resists · 余下的义务

`cand:delayed-window-negative-tail` 仍需在每个足够大的真素数 \(p\equiv1\bmod4\) 取一个 \(h\in[b,4T^2]\)，使实际双侧非根平方负荷之和 \(o(\sqrt T)\)。R306 原较宽真素数价差、R298 全域终端上界、R303 原对数宽、两项 R302、R287 (7) 和普通 theta 仍开放。

## Proposed next step · 调度状态

`ready / hold`，零待派和零正式在途。出现新的真素数机制后只选一宽开展。同一义务的严格非负扇区充分式先筛静态极端行。

| 暂置路线 | 依据 |
|---|---|
| 同时派 \(h=b\) 和 \(h=4T^2\) | 同一实际双侧负荷，不重复派发。 |
| 从静态平方下界推出原冷轨道下界 | 独审只验证原轨道的充分上界与静态平方障碍。 |
| 用有限域分离作为素数渐近证据 | 区间范围为四个有限域。 |

## Reading path · 归档

[限定验收](../../research/round-308-acceptance.json) · [独审](../../research/gpt-review-direct-optimizer-energy-308.md) · [协调](../round-308.json) · [共享收尾](../shared-obligations/round-308-after.json) · [派后静态充分式](../drafts/round-308-post-dispatch-static-sector-screen.md)
