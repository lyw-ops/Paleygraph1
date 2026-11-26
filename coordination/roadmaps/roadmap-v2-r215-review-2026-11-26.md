# Paley 路线图复核 · R215

2026-11-26，Codex 协调评估。基线为 R215 的 agent 验收及综合检查点。本次复核检查目标、各归约的覆盖范围和下一轮的判定条件。

## 原目标的两条证明义务

对素数 $p\equiv1\pmod4$，令 $n=(p-1)/2$，$H$ 为非零平方元上的 Paley 局部图，$\theta_+=\vartheta(\overline H)$，$\theta_-=\vartheta(H)$。乘法作用使 $H$ 顶点传递，故 $\theta_+\theta_-=n$。因此原极限等价于同时证明 $\limsup\theta_+/\sqrt n\le1$ 和 $\limsup\theta_-/\sqrt n\le1$。在后续评估里分别跟踪 `cand:theta-plus-upper-primes` 和 `cand:theta-minus-upper-primes`。路线图 v2 的适用域以更正为准，素数幂与平方阶用于检测归约的范围。

两条精确界均开放。直接 Fourier 路线的入口是两个真实 SDP 的字符概率及对边掩码约束。Jig #7 陈述 20 已形式化正向提取及目标值 $n\mu(0)$，逐侧取得 $\mu(0)\le(1+o(1))/\sqrt n$ 仍是证明义务。图积上的独立码界只检验下侧的必要后果。[路线图 v2](roadmap-v2-2026-11-24.md) · [适用域更正](roadmap-v2-corrections-2026-11-24.md) · [Jig #7 陈述 20](https://jig.so/p/7?s=20) · [R203 检查点](../checkpoints/round-203.md)

## 余度补全的里程碑

现有补全公式给出 $\theta_+\le 2+\sqrt{p/2+4c}$。若无限制补全代价满足 $\limsup c_{\mathrm{free}}(p)/p<1/8$，即可得到相对 $\sqrt p$ 的固定比例改进。Jig #7 陈述 18 的普通数学推导给出 $c>p/192$（合格的 $p\ge1024$），这使当前公式的精确目标所需条件 $c=o(p)$ 无法成立。R208 的有限证书还分离了全 PSD 对偶与团支持对偶，后者的候选上界须限定于该子类。[Jig #7 陈述 6](https://jig.so/p/7?s=6) · [Jig #7 陈述 18](https://jig.so/p/7?s=18) · [R208 检查点](../checkpoints/round-208.md)

## R216 的派工条件与收尾判断

按 R215 `ready` 记录选 `antipodal-core-signed-deficit`。它考察 $p\equiv1\pmod8$ 的实际团 $D=X\sqcup(-X)\subset Q$，其中 $h=|X|\ge(1/4-\xi)\sqrt p$，$k=2h$ 满足 $k(k+1)\le(p-1)/2$。先检验两种成对 Legendre 迹的绝对行和，再检验 $A+F$、$A-F$ 的真实最小特征值或归一化交叉 Gram。沿用 `cand:antipodal-core-signed-gap`。一轮只派这一个研究调用，报告冻结后做独立审计与复算。

| 结果 | 对路线的影响 |
|---|---|
| 两个符号分量均有一致的阶 $p$ 缺口 | 排除实际对径核心，并经 R215 输运覆盖并集大小满足其固定余量的部分不变情形。 |
| 绝对行和检验在余尾上失败 | 退出该充分检验，由真实符号谱决定能否给出障碍。 |
| 在趋于无穷的合格素数上有实际核心，其一符号分量最小特征值为 $o(p)$ | 构成重商比例为一的反例，并由 R208 的团支持恒等式提供补全里程碑的对偶障碍。 |
| 只复得旧界，或只得到有限样本 | 记录精确缺失的估计。下一轮比较直接两侧 Fourier 证书与全 PSD 的候选，仅在有可区分的新估计时继续同一子类。 |

收尾时复核更大并集、其他轨道阶、长链、弥散商能量、全 PSD 对偶与两条原目标义务。保留有限证据、统一定理与条件推论各自的量词。[R215 验收](../../research/round-215-acceptance.json) · [R215 综合](../checkpoints/round-215.md) · [R215 协调记录](../round-215.json)
