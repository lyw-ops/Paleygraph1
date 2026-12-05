# R306 · 较宽价差到原完整前缀

第 47 代主脑完成两条原任务的回收及限定验收。乙为独立数学审查；甲保留原作者的待审论证。共享义务收尾确认两条任务没有共同待证估计或彼此的数据依赖。

## What we learned · 可用结果

- **r306-wide-gap-prefix（限定数学审查）**。令 \(q\equiv1\pmod4\) 为合格奇素数幂，\(n=(q-1)/2\)、\(T=\lceil n^{1/3}\rceil\)、\(b=4T\)。固定普通负扇区，价差 \(G_-(h)=H_-(1/h)-M_-(1/(2h))\) 对原零起点、单位软标记、零体底板、计数范数的完整前缀给出 \(M_b\le C b^2G_-(h)/h\)，覆盖全部整数 \(2\le h\le b\)。真实阻尼点 \(V\) 属于 \(-K\) 侧，普通 \(+K\) 侧为 \(-V\)。输入真素数上所需的价差小量，R227／R220 可支付原带信用第一尾，保留原底板、实际端点、信用项和每个固定正阈值。 [独审](../../research/gpt-review-wide-gap-transfer-square-306.md#the-soft-optimum-its-sign-and-the-full-prefix)
- **r306-wide-gap-square（限定数学审查）**。真平方 \(q=r^2\) 允许任意奇素数幂 \(r\)。在精确 \(h=\lceil2T^{9/10}\rceil\)，闭式严格负行的非根截断及根恢复给 \(G_-(h)\gtrsim h^{-2/3}\)，常数与特征、扩张次数无关。归一价差沿真平方有正下极限。该下界约束此充分判据。 [平方审查](../../research/gpt-review-wide-gap-transfer-square-306.md#moving-cap-root-correction-and-net-improvement)
- **r306-wide-gap-prime（原研究，待独审）**。甲报告以实际允许泄漏最优行为输入，提出常数修正试验的有符号 Jacobi 判据，以及更强的充分加性 Fourier 延拓条件。报告的阶二构造针对优化器约束之外的一般非负偶权。统一真素数价差仍开。 [甲原报告](../../research/gpt-prime-wide-negative-gap-306.md)
- **派后有限检查**。协调端仅在运行时把现有 160 位检查器的宽度改为 \(h=4T\)。\(1009/31^2\) 和 \(10193/103^2\) 两对的向外区间均严格分离，归一读数为 0.054521803954／0.424909981083（\(h=32\)）和 0.040749401983／0.79744948040（\(h=72\)）。范围为四个有限域，处于乙的独审和 R306 限定验收范围之外。 [记录](../round-306-inflight.json)

## 派后外展淘汰项（待独审）

会话 `01a23680-e24b-7361-b9dd-4c7e8dcfc1e5` 在甲乙终态后补交：对所有充分大的规定真素数，在甲的精确宽度和固定普通负号下，实际允许泄漏最优行 \(x\) 的权重 \(w=x+Qx\) 候选满足 \(A_p(w)\gtrsim p^{1/4}\)。甲的延拓预算是 \(o(L)\)，其中 \(L=2h^2/T^{3/2}\asymp p^{1/10}\)。这条候选若成立，就淘汰对实际优化器的这一延拓预算。它属于派后待核结果。

- 取 \(S=H\setminus\{1\}\)、\(c=w_0\)、\(z=w-ce_0\)、\(k=Ke_0\)。利用 \(w\) 的偶性，甲的 \(f(u)=\chi(1-u)[B(u)-c]\) 在 \(S\) 上反演不变。任一加性延拓 \(F\) 的系数记为 \(a_\ell\)。展开 \(n^{-1}\sum_S(F(u)-a_0)\overline{(F(u^{-1})-a_0)}\)，两指标 \(\ell,m\) 均非零。每个内和是普通和二次扭曲 Kloosterman 和的半和，再去一个 \(u=1\) 项，绝对值至多 \(2\sqrt p+1\)。因而候选有 \(n^{-1}\sum_S|f-a_0|^2\ll p^{-1/2}(\sum_\ell|a_\ell|)^2\)。原始文献已核对模素数的普通与扭曲一致界。 [Knightly–Li, Proposition 9.4](https://arxiv.org/pdf/1202.0189#page=121)
- 乘法 Parseval 将 \(S\) 上到常数的最小归一距离写成 \(\Delta=\min_a\|Kz-a(I-J)e_0\|_2\)。根方程和 \(k_0=-1/n\) 给最优 \(a=O(1)\)。作用 \(K\) 后，非根 \(w\) 到 \(\mathrm{span}\{\mathbf 1,k\}\) 的距离至多 \(\Delta\)；另一方面真实 KKT 在非根给 \(w_i=\kappa|(Kw)_i|\)，从而 \(\|w_{\rm bulk}-\kappa c|k|_{\rm bulk}\|_2\le\kappa(\Delta+O(n^{-1/2}))\)。待核最后的均匀正下界来自归一列 \(nk/\sqrt p\) 的反正弦极限，\(|k|_{\rm bulk}\) 到常数和原列张成空间的距离平方趋于 \(2(1/2-4/\pi^2)>0\)。结合前一项即候选的 \(p^{1/4}\) 下界。 [Katz §9.5–9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84) · [R199 转录](../../research/native-claude-audit-199.md#katz-9496-at-the-primary-source) · [R305 两提升归一](../../research/gpt-review-square-prefix-energy-305.md#jacobi-column-and-the-moving-cap)
- 来稿另报三个匹配宽度的 binary64 诊断。真素数 \(1009,10193,100049\) 的 \(A_p/L\) 下界读数为 0.541、1.579、2.966；平方对照 \(31^2,103^2,317^2\) 为 0.565、1.375、2.542。来稿的固定点残差均小于 \(9\times10^{-14}\)。这些浮点读数未由协调端复放，不承担渐近结论。

## 派后平移正修正（待独审）

会话 `01a23680-e24b-7361-b9dd-4c7e8dcfc1e5` 补充了同一较宽价差的一种可行行。沿用甲的普通负号、\(h=\lceil2T^{9/10}\rceil\)、\(t=1/(2h)\)、\(s=h/T^{3/2}\)、\(L=s/t\asymp n^{1/10}\)。令 \(x\) 为软最优行、\(d=Qx\)，\(S_k\) 为最大的 \(k=\lceil\sqrt n\rceil\) 个非根 \(d_i\) 之和。原常数修正的正部预算是 \(\sqrt n\max_{i\ne0}d_i\)；平移修正将候选预算放宽为 \(S_k\)。两者共用实际优化器的负扇区计数能量 \(\|P_-x\|_2^2\)。 [甲原判据 (1)](../../research/gpt-prime-wide-negative-gap-306.md#exact-cost-criterion-for-this-trial)

- **试验行与等价范围。** 复用 R17 的平移正见证。取 \(\omega=(1+\sqrt q)/(2n)\)、\(\psi=(\omega\mathbf1+P_-e_0)/(\omega+(P_-)_{00})\)，则 \(\psi\in\operatorname{ran}(J+P_-)\)、\(\psi\ge0\)、\(\psi_0=1\)，均值坐标 \(a_\psi=\langle j,\psi\rangle\asymp1\)、计数范数 \(O(1)\)、非根 \(O(n^{-1/2})\)。令 \(\tau\) 为第 \(k\) 大的非根 \(d_i\)，取 \(r_0=0\)、\(r_i=(d_i-\tau)_+\)。用非归一卷积构成 \(u=x-td+t(\tau\mathbf1+r*\psi)\)。\((r*\psi)_i\ge r_i\) 支付非根修复，\(P_+u=0\)。因 \(r_0=0\) 且 \(\|r\|_1=O(\sqrt n)\)，根 \(D=u_0=1+O(t)\)。来稿用 \(S_k=k\tau+\|r\|_1\)，得到均值坐标 \(a(1-t)+t(\sqrt n\tau+a_\psi\|r\|_1)\)，以及 \(\|P_-(t(r*\psi))\|_2=O(tS_k)\)。候选等价是这条根归一试验行的硬目标减 \(M\) 为 \(o(s)\)，当且仅当 \(S_k+\|P_-x\|_2^2=o(L)\)。补充的逆向核对写 \(y=u/D\)。若 \(E(y)-M=t\|P_-y\|^2+\|y-x\|_Q^2+2\sum_{i\ne0}d_i y_i=o(s)\)，前两项分别给 \(t\|P_-y\|^2=o(s)\)、\(t\|P_-(y-x)\|^2=o(s)\)，合并得 \(t\|P_-x\|^2=o(s)\)。严格性还给 \(\|y-x\|_Q^2\ge t\|P_+d\|^2\)，故 \(a^2=M-o(s)\gg1\)。最后由硬目标中的均值平方、\(D=1+O(t)\)、\(t=o(s)\) 和均值增量 \(t\Theta(S_k)\) 得 \(S_k=o(L)\)，均值正下界无需预设 \(S_k\) 小。任一方向只就此试验行陈述。 [R17 平移正见证](../../research/iterate-majorants.md#repair-with-translated-witnesses)
- **平方负侧正部障碍。** 在同一宽度，令 \(C\) 为子域梳、\(\beta=\sqrt n/|C|\)。记 \(X_C,D_C\) 为 \(x,d\) 在 \(C\setminus\{0\}\) 上的和。来稿配对 \(x-d=-\kappa K(x+d)\)，以 \(K\mathbf1_C=(I-J)\mathbf1_C\) 得 \(tD_C-X_C=1-tM-(1-t)a/\beta\)。乙已审的硬值 \(\beta^2+O(t)\) 与同宽价差下界给 \(a\le\sqrt M\le\beta-\Omega(h^{-2/3})\)。由于 \(|C|-1<k\) 且 \(X_C\ge0\)，候选得 \(S_k\ge D_C\gtrsim h^{1/3}\asymp L\)。仅正部预算便达到临界量级。再在子域梳的非根坐标上用 Hölder，待核推论为 \(n^2\sum_{i\ne0}d_{-,i}^6\ge n^2 D_C^6/(|C|-1)^5\gtrsim n^{1/10}\)。因此较强六阶输入的 \(\delta<1/10\) 在此平方负侧失效。 [已审硬值与平方价差](../../research/gpt-review-wide-gap-transfer-square-306.md#the-hard-negative-minimizer-on-genuine-squares)
- **待证素数输入。** 若沿所有规定真素数有 \(n^2\sum_{i\ne0}d_i^6=O(n^\delta)\) 且固定 \(\delta<1/10\)，则 Hölder 给 \(S_k\le k^{5/6}(\sum_{i\ne0}d_i^6)^{1/6}=O(n^{1/12+\delta/6})=o(L)\)。该较强输入只支付正部预算，仍需 \(\|P_-x\|_2^2=o(L)\)。

**同一价差的两个算术子问。** 固定 \(t\)，令 \(x_\sigma,d_\sigma,M_\sigma\) 分别为该符号的软最优行、其 KKT 对偶和最优值。已审的逆矩阵 KKT 配对给 \(Q_+=Q_-^{-1}\) 及 \(d_+=x_-/M_-\)。因此正部需控实际 \(S_k(d_-)\)，负部可等价检查 \(\|(d_+)_{\rm bulk}\|_2^2\) 的 \(o(L)\)。这里 \(\|(x_-)_{\rm bulk}\|_2^2=\|P_-x_-\|_2^2+O(1)\)：均值平方与根有界，软目标给 \(t^2\|P_+d_-\|^2\le tM_-=O(t)\)，且 \(M_-\asymp1\)、\(L\to\infty\)。两项可分别检验，合起来服务同一 \(G_-\)；平方障碍只用第一项。 [逆矩阵 KKT 配对](../../research/gpt-review-wide-gap-transfer-square-306.md#the-soft-optimum-its-sign-and-the-full-prefix)

**160 位复放。** 在 \(h=13\) 的 \(1009/31^2\) 和 \(h=27\) 的 \(10193/103^2\)，分别核了正负两符号，共八行。用收缩残差圈定真实软优化器的 \(d_i\)，分别排序各区间的上下端，得到实际 \(S_k/L\) 的向外界。平方负侧的下端在每一配对均严格超过其余三行上端。最大固定点计数范数半径小于 \(1.33\times10^{-13}\)，归一坐标和区间半宽小于 \(6\times10^{-13}\)。归档脚本重跑与原输出逐字节相同。 [区间](../drafts/round-306-top-mass-replay/interval.jsonl) · [复放回执](../drafts/round-306-top-mass-replay/replay.json)

下表保留来稿在 \(13,27,52\) 三档的便阅读数，每格按宽度顺序列数。前两档实际 \(S_k/L\) 的认证范围见上；第三档及全部六阶矩仍是 binary64。来稿最坏 KKT 二范数残差为 \(3.6\times10^{-12}\)，六阶矩的增长指数未验证。

| 域与普通扇区 | \(S_k/L\) | \(n^2\sum_{i\ne0}d_i^6\) |
|---|---|---|
| 真素数负侧 | .256, .249, .241 | 186, 389, 587 |
| 真素数正侧 | .246, .268, .232 | 177, 539, 532 |
| 真平方负侧 | .589, .946, 1.395 | \(8.60\times10^4,1.92\times10^6,2.77\times10^7\) |
| 真平方正侧 | .210, .228, .226 | 66, 233, 399 |

真素数负侧两种可行行的硬目标差除以 \(s\)，常数修正依次为 .548、.641、.619，平移修正为 .512、.528、.503。 这些硬目标差也仍为 binary64。渐近等价、平方正部障碍及素数六阶矩均处于限定验收之外。

## What resists · 余下的义务

第一道带信用尾项 `cand:delayed-window-negative-tail` 现在有一条已审的充分传递。在真素数 \(p\equiv1\bmod4\)、固定普通负号、原规定较宽 \(h=\lceil2T^{9/10}\rceil\) 上，仍须证明 \(G_-(h)=o(h/T^{3/2})=o(T^{-3/5})\)。若付清这一项，便给 \(M_b=o(\sqrt T)\)，再经 R227/R220 D2 接尾项。末端与带信用铰链仍各以原定义为准。R298 的全域终端上界、R303 原对数宽上界、R302 两项估计、R287 (7) 和普通 Lovász theta 极限仍开放。

## Proposed next step · 调度状态

R306 `ready / hold`，零在途、零待派提议。保留甲的直接带符号判据 (1) 及真素数价差上界为开放项。加性延拓小量暂置，实际权重的下界列为派后待核的淘汰项。把常数修正与平移正修正并入同一项限定核验。下一项算术工作仍须控制实际优化器的正部集中量和负扇区平方能量。

| 暂置路线 | 当前依据 |
|---|---|
| 用加性 Fourier 延拓小量支付带符号预算 | 原稿的阶二障碍覆盖一般权。新增的实际权重下界候选使用反演和 KKT 方差，待独审。 |
| 把另一个半罚项或左源写法派作独立证明 | 仍在同一响应义务上，需新增不同的真素数算术机制。 |
| 以 \(h=4T\) 有限分离更换证明窗口 | 仅核四个有限域。已审的平方临界尺度比较使用精确 \(h=\lceil2T^{9/10}\rceil\)。 |
| 从平方价差下界推断原终端、尾项或普通 theta | 审查的平方下界直接控制的是价差。真素数尾项仍依赖统一上界。 |

## Reading path · 归档

[限定验收](../../research/round-306-acceptance.json) · [协调](../round-306.json) · [派工和终态](../round-306-inflight.json) · [共享义务收尾](../shared-obligations/round-306-after.json) · [乙独审](../../research/gpt-review-wide-gap-transfer-square-306.md) · [甲待审](../../research/gpt-prime-wide-negative-gap-306.md) · [R227](../../research/gpt-damped-trial-audit-227.md) · [R220 D2](../../research/gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)
