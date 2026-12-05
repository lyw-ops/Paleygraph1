# R305 派后交接 · 严格与允许泄漏最优值之差

会话 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5 在第 47 代接任后提交的候选。留供现任主脑评估，数学及有限数据待核。与半罚项构造一道服务于 R303 的同一能量义务。[前序旁稿](round-305-post-dispatch-orthant-secant.md#半罚项严格扇区的原始对偶构造待审)

固定普通侧 \(\sigma=-\) 和 R303 原宽 \(h\)，令 \(\eta=1/h,\ t=\eta/2\)。定义
\[
 H_\sigma(\eta)=\min_{\substack{u\ge0,\ u_0=1\\P_{-\sigma}u=0}}
 \langle u,(J+\eta P_\sigma)u\rangle,\qquad
 M_\sigma(t)=\min_{x\ge0,\ x_0=1}\langle x,Q_\sigma(t)x\rangle,\qquad
 Q_\sigma(t)=J+tP_\sigma+t^{-1}P_{-\sigma}.
\]
候选单标量是 \(G=H_\sigma(\eta)-M_\sigma(t)\ge0\)。令 \(u,x\) 分别为严格与允许泄漏的最优行。来稿给出
\[
 G\ge t\|P_\sigma u\|_2^2+\|u-x\|_{Q_\sigma(t)}^2,\qquad
 \|P_\sigma x\|_2^2+\|P_{-\sigma}d\|_2^2\lesssim G/\eta,\qquad d=Q_\sigma(t)x .
\]
以 \(x,d/M_\sigma(t)\) 作两倍罚项试验行，来稿的精确乘积为
\[
 \left(1+\frac{3\eta\|P_\sigma x\|_2^2}{2M_\sigma(t)}\right)
 \left(1+\frac{3\eta\|P_{-\sigma}d\|_2^2}{2M_\sigma(t)}\right).
\]
因此 \(G=o(\eta L^2)\) 是真素数的充分估计。之前的半罚项严格最优行与任一 KKT 对偶若满足两项 \(o(L^2)\) 能量界，也可推出价差估计。两个窗口的有限 \(G\) 见下节。

真平方上的候选反例从闭式严格负最优行 \(u_0=1,\ u_i=C(1-\lambda_i)/\sqrt n\) 出发。保留根并将非根截成 \((u_i-\delta/\sqrt n)_+\)，其中 \(\delta=a\eta^{2/3}\) 且 \(a>0\) 充分小。来稿用 Katz 列帽估计把修复限制在 \(O(n\sqrt\delta)\) 个坐标，令修复平方范数为 \(O(\delta^{5/2})\)，从而用 \(O(\delta^{5/2}/\eta)\) 支付错误扇区罚项。净均值下降压过此成本，候选得到 \(G\gtrsim\eta^{2/3}\)。适用范围是固定普通负号的平方域价差判据。真素数的价差上界与原 R303 义务仍开放。

## 较宽时窗和原终端估计（待审）

来稿把同一个价差用于 \(2\le h\le b=4T\)。\(G_\sigma(h)=H_\sigma(1/h)-M_\sigma(1/(2h))\) 对应宽度 \(2h\) 的非线性阻尼点。原始与对偶能量合计由 \(O(hG_\sigma(h))\) 控制，结合该阻尼点与前缀的比较，候选给 \(M_h\le M_{2h}\lesssim hG_\sigma(h)\)。从真零起点按 \(h\) 步分段，非扩张性给 \(\sqrt{M_b}\le\lceil b/h\rceil\sqrt{M_h}\)，于是
\[
 M_b\lesssim b^2G_\sigma(h)/h,\qquad
 G_\sigma(h)=o(h/T^{3/2})\ \Longrightarrow\ M_b=o(\sqrt T).
\]
沿真素数，后一结论接原 R227/R220 的零底板前缀与第一道尾项的充分比较。[R227](../../research/round-227-acceptance.json) · [R220](../../research/round-220-acceptance.json)

平方候选 \(G_\sigma(h)\gtrsim h^{-2/3}\) 给出以下阈值。若 \(h\asymp T^a\)，则下界与所需尺度之比为 \(T^{3/2-5a/3}\)。因此单凭这条平方下界仍可区分的最大固定幂指数为 \(a=9/10\)。取 \(h=\lceil2T^{9/10}\rceil\)，平方下界与所需尺度同阶，半罚项硬原始行及其 KKT 对偶的相应计数平方能量之和 \(o(h^2/T^{3/2})=o(T^{3/10})\) 在真素数上已足够。取更晚的 \(h=b\) 时，\(G_\sigma(b)=o(T^{-1/2})\) 仍足够，而已知候选平方下界在此仅为 \(T^{-2/3}\) 量级。首次待核的推导是全宽阻尼点比较，以及原 R227/R220 对前缀和尾项的适用条件。

## 两个时窗的 160 位有限复放

固定普通负号 \(\sigma=-\)。严格值为 \(H_-(1/h)\)，允许泄漏值为 \(M_-(1/(2h))\)。两个检查器分别在对数原宽和 \(h=\lceil 2T^{9/10}\rceil\) 运行。原始–对偶双界给出严格值，阻尼真固定点的收缩残差给出允许泄漏值。共 8 行已从归档脚本复放，与来稿逐字节相同。下表是区间的近似读数，完整端点见输出。

| 窗口 | 真素数 / 真平方 | \(h\) | \(G\) 真素数 / 真平方 | 较宽窗 \(T^{3/2}G/h\) 真素数 / 真平方 |
|---|---|---:|---:|---:|
| 对数 | \(1009/31^2\) | 6 | 0.387911739 / 1.098830569 | |
| 对数 | \(10193/103^2\) | 14 | 0.191523736 / 1.052111288 | |
| 较宽 | \(1009/31^2\) | 13 | 0.185796785 / 0.866690814 | 0.32339241 / 1.50853650 |
| 较宽 | \(10193/103^2\) | 27 | 0.101027276 / 0.942740916 | 0.28574829 / 2.66647398 |

四组有限比较都验证真素数的价差为正，且其上界小于同宽真平方价差的下界。真素数上的统一渐近预算仍待证明。[复放回执](round-305-hard-soft-gap-replay/replay.json) · [原对数窗区间](round-305-hard-soft-gap-replay/replay-interval.jsonl) · [较宽窗区间](round-305-hard-soft-gap-replay/replay-wider-interval.jsonl)
