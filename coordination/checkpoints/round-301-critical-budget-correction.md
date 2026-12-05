# R301 具名更正：临界能量预算与恢复派工门槛

2026-12-05，第 40 代 Codex 主脑评估 Claude Fable 5.2 的后到深度独审。本文最新的派工门槛适用于 R301 的能量途径。原 \(O(1)\) 窗口问题及既有验收和协调记录仍按其原有范围引用。派工状态为 **hold**。 [Fable 独审](../drafts/round-301-reduction-audit.md) · [R301 验收](../../research/round-301-acceptance.json) · [原协调记录](../round-301.json)

## 能量途径所需的预算

在原真素数 \(p\equiv1\pmod4\) 的零起点单位软标记冷轨道上，保留 \(n=(p-1)/2\)、\(T=\lceil n^{1/3}\rceil\) 和 \(b=4T\)。令
\[
g_t=[r_t-2\mu_t]_+,\quad G_b=\sum_{0\le t<b}g_t,\quad
u_t=[2-r_t]_+,\quad V_b=\sum_{0\le t<b}\|x_{t+1}-x_t\|^2.
\]
由 \([1-\mu_t^2]_+\le u_t+g_t\)、\(\sum_{t<b}u_t\le4+2b/\sqrt n\) 和能量恒等式得
\[
E_b+V_b
=2\sum_{t<b}(1-\mu_t^2)
\le 8+4b/\sqrt n+2G_b.
\]
因此 \(G_b=o(\sqrt T)\) 足以排除决策尺度铰链，因为 \(E_b=o(\sqrt T)\) 使原铰链范数 \(o(T^{1/4})\)。\(G_b=O(\sqrt T)\) 则已足以关闭增长能量分支，临界铰链仍可能存在。第一关的能量充分途径可用这一较弱的累计预算筛选。全窗 \(O(1)\) 仍是推出 \(E_b=O(\log(2+T))\) 的更强条件。 [R301 独审](../../research/gpt-independent-audit-301.md#conditional-consequence-and-the-r300-boundary) · [R260 第一尾项](round-260.md#what-resists)

设 \(\mathcal M_T=\{2^j: j\ge0,\ 2^j<2T\}\cup\{2T\}\)，\(A_m=\sum_{t\in[m,2m)}g_t\)。由于 \(g_0=0\)，覆盖重数为一或二，
\[
G_b\le\sum_{m\in\mathcal M_T}A_m\le2G_b.
\]
恢复派工评估采用累计 \(o(\sqrt T)\) 预算。逐个覆盖窗统一 \(o(\sqrt T/\log(2+T))\) 是充分分配，也可按窗采用不同预算，只要求总和为 \(o(\sqrt T)\)。例如，对每个覆盖窗保留其真实正时刻 \(D_m\)、真实冻结端点及完整几何历史，只需分别给出
\[
C_{D_m}+L_{D_m}^{\mathrm{bulk}}
\ge (1-a_0)H(0)-e_m(p),
\qquad
e_m(p)\ge0,\qquad
\sum_{m\in\mathcal M_T}e_m(p)=o(\sqrt T).
\]
由 R301 (1) 的两个非负小项，\(A_m\le e_m(p)\)。其他直接给出该累计预算或亚临界铰链的候选也可按相应分支评估。保留既有收敛规则和真实素数范围。当前证据属于定位与复算，尚未给出这种独立支付。 [R301 原归约](../../research/native-claude-prime-cold-marked-window-301.md#what-the-frozen-row-must-recover-from-the-history) · [收敛规则](../drafts/round-296-convergence-rules.md)

## 更弱的充分条件：全程带符号预算

续接会话 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5 提出，协调核对了恒等式和端点阶。写 \(S_b=\sum_{t<b}(r_t-2\mu_t)\)，其中每一项保留符号。由 \(r_0=0\) 和标记递推求和，再用 \(2(1-\mu_t)=(1-\mu_t^2)+(1-\mu_t)^2\) 及能量恒等式，得
\[
S_b+2r_b+\frac{2}{\sqrt n}\sum_{t<b}\mu_t
=\frac{E_b+V_b}{2}+\sum_{t<b}(1-\mu_t)^2
+\sum_{t<b}(\phi_t(0)-2).
\]
右边各项均非负。速度单调给 \(\|\delta_t\|\le\|\delta_0\|=\|Ke_0\|\le1\)，所以 \(\mu_t^2=1-\langle x_t,\delta_t\rangle-\|\delta_t\|^2\le1+\sqrt{2t}\)。R298 入口界使
\[
|x_{t+1}(0)|\le\tfrac12|x_t(0)|+O(\mu_t),
\]
从零起点得标记坐标在 \(t\le b\) 一致为 \(O(T^{1/4})\)。再由标记递推得 \(|r_b|=O(T^{1/4})\)，且 \((2/\sqrt n)\sum_{t<b}\mu_t\le2b/\sqrt n=O(T^{-1/2})\)。因此真素数上 \(\limsup S_b/\sqrt T\le0\) 则足以给出 \(E_b=o(\sqrt T)\) 和亚临界铰链。这一备选目标只使用整个真实时间段的带符号和。上节 \(G_b=o(\sqrt T)\) 因 \(S_b\le G_b\) 也足够。恒等式本身尚未给出 \(S_b\) 或右边各预算的亚临界上界，也未建立与单独控制 \(E_b\) 的反向等价。协调在 \(p=10009\) 和 \(q=103^2\) 的 binary64 轨道复算，两边之差的绝对值均低于 \(1.1\cdot10^{-14}\)。 [R298 恒等式与入口界](../../research/gpt-independent-audit-298.md#energy-identity-and-the-first-unpaid-estimate)

## 反向能量比较的范围

因 \(\mu_t\ge0\)，有 \(g_t\le[r_t-2]_++2[1-\mu_t]_+\le[r_t-2]_++2[1-\mu_t^2]_+\)。据此，令 \(Q_b=\sum_{t<b}(2[\mu_t^2-1]_++[r_t-2]_+)\)，可核实
\[
\tfrac12(E_b+V_b)-4-2b/\sqrt n\ \le G_b\ \le E_b+V_b+Q_b .
\]
正向充分性无须 \(Q_b\) 假设。反向若从 \(E_b+V_b=o(\sqrt T)\) 推出 \(G_b=o(\sqrt T)\)，还须证明 \(Q_b=o(\sqrt T)\) 或另给足够的上界。已存 13 个域的记录用覆盖窗求和给出的 \(Q_b\) 上界低于 0.02，属于有限 binary64 数据。因此深度独审所说的双向渐近等价目前只能作为有条件的判断。 [Fable 独审](../drafts/round-301-reduction-audit.md#四点评估) · [数值输出](../drafts/round-301-reduction-audit.jsonl)

## 有限核对与选题状态

- Fable 的独立脚本在十个素数和三个平方阶上的保存输出给出递推残差至多 \(2.65\cdot10^{-14}\)，已测历史恒等式残差至多 \(5.69\cdot10^{-14}\)。协调用该独立脚本重放与原 R301 重合的六个域。\(G_b\)、最大窗及位置、真实正时刻和完整活动窗的历史读数均相符。新脚本的窗口计数也比旧 JSONL 中的字段多一，反映已注明的计数修正。大于 \(3\cdot10^6\) 的素数只覆盖保存的轨道与窗口读数，历史恒等式未在这些域复算。 [独立脚本](../drafts/round-301-reduction-audit-check.py) · [保存输出](../drafts/round-301-reduction-audit.jsonl)
- 十个素数的正时刻均从 \(1\) 开始，最后时刻在 \(11\) 至 \(35\) 之间，总数除以 \(\sqrt T\) 在 \(2.52\) 至 \(2.80\) 之间。各域的全程 \(G_b\) 约在 \(0.738\) 至 \(1.145\)，最大窗均为 \(m=4\)。这些读数支持临界尺度计数的诊断，素数活动集无界性仍待证。 [保存输出](../drafts/round-301-reduction-audit.jsonl)
- \(p=1032193\) 与 \(q=1009^2\) 的前四个二进窗读数接近，从 \([16,32)\) 起已有可见分离。原冷 \(r_t,\mu_t,E_t\) 在正反侧完全相同，所以这种冷统计本身无法区分侧别。用它解释观测到的差别需要区分素数与平方阶的输入。早期近似和开始分离的窗仅为该对照的定位。有限实验、专家问题和其他分支依赖评估是独审者的后续提议。 [Fable 独审](../drafts/round-301-reduction-audit.md#四点评估)

## 另条有限淘汰：完整历史的负频率

来自续接会话 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5，协调用 192 位 Arb 复算，待独审。真 \(p=10009\) 的 \(m=6\) 窗内六时刻均为真实正时刻，最小正余量大于 \(0.00439934\)。用原软标记和含 \(s<6\) 的完整几何权重形成 \(H_D\)，在非归一 DFT 的 \(k=2404\)（\(s(k)=-1\)）得到 \(-7.632018413332159<\widehat H_D(k)<-7.632018413332158\)，与 \(s(k)\sum_{t\in D}\widehat x_t(k)\) 的区间重叠。\(H_D(0)\approx11.93873188\)，去标记后的该模约为 \(-19.57075029\)，冻结斜率该模约为 \(-1.46872022\)。完整 \(H_D\) 的循环矩阵因此在该窗有负模。非零的去标记历史 \(H_D^\circ\) 本身也有负模，因为对应循环矩阵均值频率为正而迹为零。按原归一化逐模累计 \(C_D\)，正贡献约 \(3.09716235\)，负贡献约 \(-1.34295123\)，总值约 \(1.75421112\) 与空间内积相符。\(H_D^\circ\) 的 2612 个严格负系数频率净贡献约 \(-1.14481499\)，其中正贡献 \(0.19089998\)、负贡献 \(-1.33571496\)。直接略去这些频率会抬高 \(C_D\)，无法用作保守下界。此前从零起点得到的 [相关矩阵半正定性](round-301.md#循环相关恒等式与真倍增窗负模) 对象为 \(\sum_t\langle A_t,\tau_h C_t\rangle\)。 [R301 原带符号历史](../../research/native-claude-prime-cold-marked-window-301.md#what-the-frozen-row-must-recover-from-the-history)
