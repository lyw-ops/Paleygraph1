# R308 派后补议 · 真素数任务固定在 \(h=b=4T\)

会话 `01a23680-e24b-7361-b9dd-4c7e8dcfc1e5` 提出下列宽度比较及静态筛选。补议保留 R308 限定验收的范围。下一次真素数算术任务使用 \(h=b=4T\)，\(t=1/(2b)\)。[R308 检查点](round-308.md) · [当前协调](../round-308.json)

## 前缀等价与宽度选择

设 \(F_-(z)=(z-K\Phi(z))/2\)、\(V_h=(1-t)F_-(V_h)\)、\(\lambda_h=t/(1-t)=1/(2h-1)\)，其中 \(t=1/(2h)\)。由非扩张性，\(I-F_-\) 单调，且 \((I-F_-)V_h=-\lambda_h V_h\)。取 \(h_2\ge h_1>1\)，记 \(a_i=\|V_{h_i}\|\)、\(\lambda_i=\lambda_{h_i}\)。两式相减配对给
\[
 \lambda_1a_1^2+\lambda_2a_2^2
 \le(\lambda_1+\lambda_2)\langle V_{h_1},V_{h_2}\rangle
 \le(\lambda_1+\lambda_2)a_1a_2 .
\]
从而 \(a_1\le a_2\le(\lambda_1/\lambda_2)a_1\)，并有 \(\|V_{h_2}-V_{h_1}\|^2\le(\lambda_1-\lambda_2)(a_2^2-a_1^2)/(\lambda_1+\lambda_2)\)。

R227 的参数 \(t_0=1/(b+1)\) 对应 \(h_0=(b+1)/2\)，原普通侧固定点为 \(-V_{h_0}\)。其反向比较给 \(\|V_{h_0}\|\le4\sqrt{M_b}\)，其中 \(M_b=\max_{0\le s\le b}\|z_s\|^2\)。上式的比值给 \(\|V_b\|\le((2b-1)/b)\|V_{h_0}\|<8\sqrt{M_b}\)。用 R308 的前向比较、\(M_b\ge\|Ke_0\|^2=1-1/n\) 及精确根／体范数式，得到
\[
 M_b\asymp 1+\|(d_-(b))_{\rm bulk}\|^2+\|(d_+(b))_{\rm bulk}\|^2.
\]
因此在真素数上，逐素数可择任一 \(h\ge b\) 使实际双负荷之和为 \(o(\sqrt T)\)，等价于固定 \(h=b\) 取得同一小量。带信用第一尾仍只使用从完整前缀得到的充分方向。长宽 \(h=4T^2\) 保留作平方对照。实际真素数双负荷的小量仍开放。[R227 反向比较](../../research/gpt-damped-trial-audit-227.md#prescribed-width-and-energy-comparison) · [R308 前向比较及范数式](../../research/gpt-review-direct-optimizer-energy-308.md#both-soft-optimizers-and-the-inclusive-prefix)

## 静态纯扇区初筛

均值坐标固定为一，取偶、非负的静态行。来稿以一个根目标和六个多点目标做 LP 线性化，各至多八步并保留最大可行读数。

| 真素数／真平方 | 真素数两侧最大读数范围 | 平方正扇区 | 平方负扇区 |
|---|---:|---:|---:|
| \(173/13^2\) | 3.96–5.05 | 12 | 4.51 |
| \(1009/31^2\) | 4.80–5.07 | 30 | 5.05 |
| \(2801/53^2\) | 4.55–4.78 | 52 | 4.62 |

来稿浮点结果是有限可行下界，复放见下。真平方正扇区的静态最大平方范数可由 R305 见证 \(B\) 的所有平移确定。若正扇区行 \(f\) 的均值坐标为一，则与每个平移的 \(B\) 内积均为一，正性给 \(f_i\le1/B_0=\beta\)。所以 \(\|f\|^2\le\beta\sqrt n=r-1\)，子域梳 \(\beta\mathbf1_C\) 取等。真素数静态上界仍开放，长宽静态充分式继续作为较强候选筛选。[R305 两见证](../../research/gpt-review-square-prefix-energy-305.md#the-two-rows) · [静态充分式](../drafts/round-308-post-dispatch-static-sector-screen.md)


### 补充静态界与固定宽度

同一来稿续补。令 \(R_\sigma\) 为均值坐标一的偶、非负 \(J+P_\sigma\) 行的最大计数平方范数，\(R_{\max}=\max_\sigma R_\sigma\)。

- **固定 \(h=b\) 的较强充分条件。** 对非负偶行 \(z\)，R307 平移见证可用含根的第 \(k=\lceil\sqrt n\rceil\) 大阈值，在指定扇区作 \(m_z\ge z\)，且均值坐标为 \(O(S_k(z))=O(n^{1/4}\|z\|)\)。在实际软最优 \(x,d\) 上，分别选配扇区，使 \(d-tx+t m_x\in J+P_{-\sigma}\) 与 \(x-td+t m_d\in J+P_\sigma\)，并各自逐点支配 \(d,x\)。记 \(X=\|x\|,D=\|d\|\)。由公共均值有界及静态半径定义，
  \[
  X+D\lesssim\sqrt{R_{\max}}\,[1+t n^{1/4}(X+D)].
  \]
  在 \(h=b\)、\(t=1/(2b)\)，若真素数上 \(R_{\max}=o(n^{1/6})\)，则吸收右侧含 \(X+D\) 的项并得 \(X^2+D^2=o(\sqrt T)\)。互易关系给 R308 的双负荷小量。这个统一静态界仍待证，强于控制实际行。[R307 平移见证](../../research/gpt-review-wide-gap-optimizer-repairs-307.md#the-translated-trial-and-its-two-budgets)
- **两侧真素数静态半径不能有界。** Weil 全符号进程给 \(m\gg\log p\) 的 Fejér 行。其平方范数恰为 \(1+2\sum_{j=1}^m(1-j/(m+1))^2=1+m(2m+1)/(3(m+1))\)，故两侧 \(R_\sigma\gtrsim\log p\)。协调端以整数平方剩余和模幂复核 \(p=1032193\) 的负、正侧，进程基元分别为 928982 和 569013，长度分别为 20 与 16，阶均大于两倍长度，给静态可行下界 \(883/63\)、\(193/17\)。旧 LP 读数同样是可行下界。[Fejér 构造](../../research/quadratic-fourth.md#unbounded-allowed-energy-with-vanishing-residual)
- **真平方的两个静态半径。** 正侧 \(R_+=r-1\) 如上。若 \(r\equiv1\bmod4\)，R297 已审的范数一群平方子群 \(U^2\) 有阶 \((r+1)/2\)，非单位处的普通符号为负。其物理湮灭子群梳经均值归一给负扇区平方范数 \((r+1)/2\)。对任意负扇区均值一行 \(f\)，与所有平移的正子域梳配对得 \(f_i\le1/\beta\)，故 \(\|f\|^2\le\sqrt n/\beta=(r+1)/2\)，即 \(R_-=(r+1)/2\)。有限实际平方正对偶的读数只描述对应优化器。[R297 子群见证](../../research/gpt-independent-audit-297.md)


### 并行分工评估

- **一份真素数证明稿。** 固定 \(h=b=4T\)、\(t=1/(2b)\)。未来若有可检验的新算术机制，由一个 Astra 任务使用实际同 \(t\) 的原始／对偶和互易关系，尝试支付两侧非根平方负荷之和 \(o(\sqrt T)\)，或指出首个未付估计。两个符号、两个宽度或统一静态半径不另拆为同一目标的并行证明。
- **可独立并行的核对。** 协调端可同时进行已冻结的宽度、Fejér 和 LP 有限复放。它们无需该证明的输出，只决定归一、有限对照及可行下界。若某个输入缺口会改变真素数任务的假设或判据，应在派发前解决，再用一份任务书。正式证明稿终态后由 fresh 审查核数学与依赖。
- **当前判断。** 已有比较与筛选给出了检验尺度，尚无能支付实际真素数双负荷的新算术输入。维持 `ready / hold`，下一任继续复用此分工，不为两种宽度重复派工。

### 复放归档

从原 Paley 根目录并行复跑三项，各自 exit 0，输出均逐字节一致。宽度比较 18 行是六域三宽的 binary64 阻尼诊断，Fejér 24 行保留整数模符号与阶核对及精确有理能量，LP 12 行仍为有限可行下界。三项分别固定了脚本、输出、依赖摘要、运行版本和命令。[复放回执](../drafts/round-308-static-screen-replay/replay.json)

## 单侧冷端点的符号比较

会话 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5 来稿。第 49 代协调端核对了常数、符号和 R227 的带信用接口，作为派后候选归档，待正式独审。[原稿](../drafts/round-308-one-sided-endpoint/overlap.md)

固定 \(h=b=4T\)、\(t=1/(2b)\)，取任一侧 \(K'=\sigma K\) 的零起点、单位软标记、零体底板冷轨道 \(z_s=F^s(0)\) 及同侧实际阻尼点 \(w\)，其中 \(F=(I+K'\Phi)/2\)。令 \(W=\|w\|_2\)、\(c=1/(2b-1)\)、\(e_s=z_s-w\)、\(\Delta_s=z_{s+1}-z_s\)、\(u_s=\Phi(z_s)-\Phi(w)\)，并记非根异号乘积和为
\[
 B_s=\sum_{i\ne0}\bigl((z_s)_{i,-}w_{i,+}+(z_s)_{i,+}w_{i,-}\bigr).
\]
在 R227 的比较中保留平行四边形耗散。由 \(F(w)=(1+c)w\) 及 \((K')^2=I-J\) 得
\[
 \|e_{s+1}-cw\|_2^2+\|\Delta_s-cw\|_2^2
 =\|e_s\|_2^2-2B_s-\tfrac12 R_{0,s}-\tfrac12|\langle j,u_s\rangle|^2,
\]
其中根项 \(R_{0,s}=e_s(0)^2-u_s(0)^2\ge0\)。体坐标的差平方减去绝对值差平方为异号乘积的四倍。用 \(\|e_s\|\le (1+sc)W\le2W\) 求和，得 \(2\sum_{s<b} B_s+\sum_{s<b}\|\Delta_s-cw\|^2\le5W^2\)。步长单调给 \(\|\Delta_s\|\le\sqrt{24/b}\,W\)（\(b/2\le s<b\)）。\(B\) 对轨道点为 \(W\)-Lipschitz，在末 \(m=\lfloor b^{1/4}\rfloor\) 步平均给
\[
 B_b\ll W^2(m^{-1}+m/\sqrt b)\ll b^{-1/4}W^2 .
\]
对固定 \(\gamma>0\)，在 \(S_\gamma=\{i\ne0:|w_i|\ge\gamma(z_b)_{i,-}\}\) 上，\(w_i<0\) 的负端点平方由 \(\gamma^{-2}\|(w_{\rm bulk})_-\|^2\) 控制，\(w_i>0\) 的部分由 \(\gamma^{-1}B_b\) 控制。[R227 阻尼比较](../../research/gpt-damped-trial-audit-227.md#prescribed-width-and-energy-comparison) · [R260 平行四边形与步长](../../research/gpt-independent-audit-260.md)

原第一带信用尾取普通侧 \(K'=K\)。按 R308 的归一 \(w=D-X\)，逐点互补给 \((w_{\rm bulk})_-=\sqrt{M_-}(d_+)_{\rm bulk}\)。在 \(S_\gamma\) 上，R227 未缩放的原带信用铰链 \(\big[(z_b)_{i,-}-C_i/\sqrt n-\xi(b-a)/\sqrt n\big]_+\) 对每个固定 \(\xi>0\) 由 \((z_b)_{i,-}\) 支配。于是 \(W^2=O(\sqrt T)\) 即足以把幅度可比、符号相反的部分降到 \(o(\sqrt T)\)。这条局部途径还需总能量界、普通侧阻尼负部平方 \(o(\sqrt T)\)，以及 \(S_\gamma\) 外保留原信用的铰链平方和 \(o(\sqrt T)\)。在 \(w_i=0\) 处异号乘积为零，故弱幅度余集须另有估计。[R308 互易归一](../../research/gpt-review-direct-optimizer-energy-308.md#both-soft-optimizers-and-the-inclusive-prefix) · [R227 原信用及阈值](../../research/gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)

R250 在 \(t=(b+1)^{-1}\) 只用实际阻尼点的静态符号掩码，把全能量条件化到带符号低谱配对。这里的耗散用 \(h=b\) 的阻尼点和冷轨道两者，给出条件性的局部删项。总能量和低谱配对仍待素数估计，原第一关仍开，本次调度为 ready／hold。[R250 余下义务](../../research/gpt-prime-mixed-boundary-saturation-250.md#remaining-proof-obligation)

### 单侧有限诊断

来稿十域的 binary64 检验在 \(h=b\) 比较端点与同侧阻尼点。根坐标排除，阈值取 \(0.04(b-a)/\sqrt n\)，未扣信用，平方和除以 \(\sqrt T\)。在 \(q=1009^2\)，普通／反侧端点为 \(0/1.598800\)，阻尼点为 \(0/6.395692\)，完整前缀能量最大值两侧共为 \(2.473225\sqrt T\)。在 \(p=1032193\)，两个符号的端点和阻尼铰链均读到零。脚本测量整侧负部和未扣信用铰链，\(B_b\)、\(S_\gamma\) 及原信用的分项仍留作诊断。浮点残差折算量未包住 FFT 舍入。[脚本](../drafts/round-308-one-sided-endpoint/replay.py) · [前八域](../drafts/round-308-one-sided-endpoint/replay.jsonl) · [最后一对](../drafts/round-308-one-sided-endpoint/large.jsonl)

协调端从真实 checkout 分两批复放。两批进程均 exit 0，8 行和 2 行分别逐字节一致。[复放回执](../drafts/round-308-one-sided-endpoint/receipt.json)

### 按原带信用铰链分割

同一来稿续补。取 \(a=\lfloor\sqrt T\rfloor\)、\(b=4T\)、\(\tau=1/T\)，保留单位软标记、真实零体底板端点和正体底板信用。对每个固定 \(\eta>0\)，令
\[
 R_i=\big[(z_b)_{i,-}-C_i/\sqrt n-\eta(b-a)/\sqrt n\big]_+,\qquad
 U_\gamma=\{i\ne0:|w_i|<\gamma R_i\}
\]
为计数单位下的原带信用铰链和固定 \(\gamma>0\) 的弱幅度余集。由 \(0\le R_i\le(z_b)_{i,-}\)，在 \(U_\gamma\) 外且 \(w_i>0\) 时，\(\gamma R_i^2\le(z_b)_{i,-}w_{i,+}\)。在 \(U_\gamma\) 外且 \(w_i\le0\) 时，\(\gamma^2 R_i^2\le(w_i)_-^2\)。由上节的末步耗散直接得
\[
 \sum_{i\ne0}R_i^2
 \le \sum_{i\in U_\gamma}R_i^2+\gamma^{-2}\|(w_{\rm bulk})_-\|_2^2
       +O(\gamma^{-1}b^{-1/4}W^2).
\]
\(U_\gamma\) 包含于未扣信用分割的 \(S_\gamma^c\)。耗散误差在 \(W^2=o(T^{3/4})\) 下已是 \(o(\sqrt T)\)。原第一关仍需该总能量界、普通侧 \(M_-\|(d_+)_{\rm bulk}\|_2^2=o(\sqrt T)\)，以及对每个固定正阈值的 \(\sum_{i\in U_\gamma}R_i^2=o(\sqrt T)\)。R308 维持 ready／hold，待正式独审。[续补原稿](../drafts/round-308-one-sided-endpoint/overlap-credited.md) · [R227 原信用](../../research/gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)

第二组 binary64 诊断取 \(\eta=1/200\)。脚本按原时间窗累计 \(C_i/\sqrt n=|z_a(i)|+\sum_{a<s<b}A_{+,s}^{\tau}(i)\)，体底板为 \(1/(nT)\)。两侧用各自的实际暖正因子。诊断以较强的未扣信用幅度条件 \(|w_i|\ge\gamma(z_b)_{i,-}\) 判定覆盖，以原带信用铰链计算质量。十域中，19 个域侧有正的铰链质量，共 3471 个接收点。取 \(\gamma=1/4\) 时，各域侧的弱幅度和可比异号质量比例都读到零。在 \(\gamma=1\)，例如 \(p=1032193\) 两侧的弱幅度质量比例为 \(0.6611/0.8717\)。\(q=1009^2\) 的普通／反侧 \(\|R\|_2/T^{1/4}\) 为 \(0.0019870/1.318108\)，\(p=1032193\) 为 \(0.0017048/0.0019908\)。掩码和质量读数均为浮点有限诊断。[脚本](../drafts/round-308-one-sided-endpoint/coverage.py) · [前八域](../drafts/round-308-one-sided-endpoint/coverage.jsonl) · [最后一对](../drafts/round-308-one-sided-endpoint/coverage-large.jsonl)

协调端从归档脚本复放，两批进程均 exit 0，8 行和 2 行逐字节一致。[带信用复放回执](../drafts/round-308-one-sided-endpoint/coverage-receipt.json)

### 全域全幅支配的区间反例

同一来稿在普通侧给出 \(R_i\le(-w_i)_+\) 的有限域反例。取 \(q=17^2\)、\(n=144\)、\(T=6\)、\(a=2\)、\(b=h=24\)，在 \(\mathbb F_{17}[\sqrt3]\) 中用生成元 \(3+\sqrt3\) 编号。站点 \(i=117\) 及其反演 \(27\) 有相同端点、信用及阻尼值。160 位 Arb 证书以 Euler 幂独立构造符号并与 R296 生成器逐项核对，冷暖步沿计数二范数传播舍入外包，阻尼点用压缩残差外包。

在 \(\eta=1/200\)，\(R_i\approx0.3084255726632599\)，\((-w_i)_+\approx0.25536335297148674\)，外包比值在 \((0.8279,0.8281)\)。仅这对反演站点对 \(\gamma=1\) 的弱幅度质量就贡献约 \(0.0776703264\sqrt T\)。在 \(\eta=1/1000\)，比值介于 \(0.8086\) 和 \(0.8089\)，也严格违反全幅比较。两例排除用全域点态全幅支配消去余集。真素数上的点态比较、较小固定 \(\gamma\) 及渐近带信用弱幅度预算仍待处理。[区间脚本](../drafts/round-308-one-sided-endpoint/weak-amplitude/certificate.py) · [区间输出](../drafts/round-308-one-sided-endpoint/weak-amplitude/certificate.json)

单独的 binary64 扫描覆盖所有 \(p\equiv1\bmod4,\ p\le6000\) 的真素数、20 个 \(q=r^2\le6000\) 的素数平方，以及 \(6000<p<35000\) 的 96 个附加真素数，共 479 个真素数和 20 个平方域。对 \(\eta=1/200,1/1000\)，各有 944 个非零真素数域侧，接收点的最小带符号浮点比值 \(-w_i/R_i\) 分别为 \(1.283563716257\) 和 \(1.204010831844\)，均出现在 \(p=3449\) 的反侧。两阈值的全扫描在 \(\gamma=1/4\) 下均读到零弱幅度质量。有限扫描用于诊断，统一素数及渐近估计仍开放。R308 维持 ready／hold。[小域扫描](../drafts/round-308-one-sided-endpoint/weak-amplitude/scan.jsonl) · [附加素数扫描](../drafts/round-308-one-sided-endpoint/weak-amplitude/medium.jsonl)

协调端从归档脚本复放了区间证书和两批扫描，三个进程均 exit 0，证书、403 行和 96 行逐字节一致。[复放回执](../drafts/round-308-one-sided-endpoint/weak-amplitude/receipt.json)

### 抽象反射模型中的阻尼零点

同一来稿给出 \(n=4098\) 的有限抽象族，保持 \(K=K^{\mathsf T}\)、\(K\mathbf1=0\)、\(K^2=I-J\)，以及 \((\operatorname{rank}P_+,\operatorname{rank}P_-)=(2048,2049)\)。模型有两个单点组和十六个 256 点组。18 维组均值空间使用由有理参数控制的秩九中心投影构造反射，组内中心补空间使用两个归一 Walsh 矩阵构成的张量。后者的逐项界为 \(17/1024\)，两组间的组均值项不超过 \(1/256\)，单点行的外包上界低于 \(0.016007\)。全矩阵满足 \( |K_{ij}|\le21/1024<\sqrt{2n+1}/n\)。协调端复核了 Walsh 系数与秩的整数计算。[模型说明](../drafts/round-308-one-sided-endpoint/flat-reflection/flat-model.md)

取 \(T=17\)、\(a=4\)、\(b=h=68\)，用单位软标记、零起点冷热轨道、真实零体底板端点及暖体底板 \(1/(nT)\)，保留 \(\eta=1/200\) 的原信用。192 位 Arb 在整个参数区间外包 \(0.044<R_1<0.046\)，两端的同侧实际阻尼坐标分别满足 \(w_1<-4\times10^{-9}\) 和 \(w_1>7\times10^{-9}\)。参数区间内的 Gram 逆有外包，阻尼映射共享压缩系数，故 \(w_1\) 连续，存在精确参数使 \(w_1=0\) 且 \(R_1>0\)。区间证书协调复放 exit 0，输出逐字节一致。[固定输入](../drafts/round-308-one-sided-endpoint/flat-reflection/flat-path-input.json) · [区间输出](../drafts/round-308-one-sided-endpoint/flat-reflection/flat-certificate.json) · [复放回执](../drafts/round-308-one-sided-endpoint/flat-reflection/receipt.json)

由此，反射条件、扇区秩和 Jacobi 项界合用仍不足以推出任意固定 \(\gamma>0\) 的 \(|w_i|\ge\gamma R_i\) 点态覆盖。构造只用有限维非循环矩阵。Paley 有限域乘子上的点态问题与原尺度的渐近弱幅度预算仍开放，R308 维持 ready／hold。

### 暖窗与阻尼因子的平移交叠

同一来稿的卷积诊断。固定 \(h=b=4T\)、\(t=1/(2b)\)。取所选符号的真实阻尼因子 \(w=D-X\) 和暖轨道因子 \(X_s=(\Phi_\tau(y_s)-y_s)/2\)、\(D_s=(\Phi_\tau(y_s)+y_s)/2\)，其中 \(\tau=1/T\)。\(g,\bar g\) 分别为阻尼因子和暖窗平均因子的 \(j\) 坐标，\(v=(y_b-y_a)/(b-a)\)。由更新得 \(P_+X_s=P_+(y_{s+1}-y_s)\)、\(P_-D_s=-P_-(y_{s+1}-y_s)\)。用同侧投影、阻尼互易和投影与平移 \(\tau_\ell\) 的交换关系，得
\[
\begin{aligned}
G_1(\ell)=\langle\bar X,\tau_\ell D\rangle
 &=g\bar g+t\langle\bar X,\tau_\ell P_-X\rangle+\langle v,\tau_\ell P_+D\rangle,\\
G_2(\ell)=\langle\bar D,\tau_\ell X\rangle
 &=g\bar g+t\langle\bar D,\tau_\ell P_+D\rangle-\langle v,\tau_\ell P_-X\rangle.
\end{aligned}
\]
酉 Fourier 归一中，正性给 \(|\widehat X(k)|,|\widehat D(k)|\le g\le1\)。R227 跨底板比较给 \(\max_{s\le b}\|y_s\|=O(W+1)\)，其中 \(W=\|w\|\)。故原延迟窗 \(a=\lfloor\sqrt T\rfloor\) 和全前缀 \(a=0\) 均满足以下平移均方根界，RMS 的平方取 \(n^{-1}\sum_\ell\)。
\[
 \|G_i-g\bar g\|_{\mathrm{RMS}}=O((W+1)/b)=O(b^{-1/2}),\qquad i=1,2 .
\]
最后一步来自同宽质量恒等式给 \(W^2=O(b)\)。这项自身均值周围的混合界同时覆盖真素数和平方域，第一关还需要控制均值偏离单位常数。[来稿](../drafts/round-308-one-sided-endpoint/mixed-overlap/mixed.md) · [R227 能量与跨底板比较](../../research/gpt-damped-trial-audit-227.md#prescribed-width-and-energy-comparison)

取零平移时，根乘积互易及体部非负给 \(G_1(0)+G_2(0)\ge2\)。两个误差项的逐移位绝对值均为 \(O((W+1)^2/b)\)，故两种窗都有 \(1-g\bar g\le O((W+1)^2/b)\)。全前缀 \(a=0\) 的暖能量恒等式还给 \(\bar g\le1+O(1/b)\)。结合 \(1-g\asymp W^2/b\) 得全前缀下界 \(1-g\bar g\ge cW^2/b-O(1/b)\)。因此全前缀下，任一单独交叠的 \(\|G_i-1\|_{\mathrm{RMS}}=o(T^{-1/2})\) 等价于 \(W^2=o(\sqrt T)\)，再由 R308 比较接原延迟带信用条件的充分方向。均值下界和这项等价使用 \(a=0\)，原延迟窗保留前述精确式及居中估计。R227 在合格对上的原比值命题仍保留其原范围。[R227 合格对与原比值](../../research/gpt-damped-trial-audit-227.md#paired-obstructions-and-one-arithmetic-test) · [R308 宽度比较](#前缀等价与宽度选择)

八域两窗普通号的 binary64 逐移位最大恒等式残差小于 \(5.2\times10^{-13}\)。全前缀的总交叠以 \((G_1(0)+G_2(0)-2g\bar g)/(\|G_1+G_2-2g\bar g\|_{\mathrm{RMS}}T^{1/4})\) 记录，四个真素数读数为 \(4.58,\ 9.92,\ 24.80,\ 64.35\)。这些只描述有限读数。此诊断沿用同一原义务，R308 维持 ready／hold。[脚本](../drafts/round-308-one-sided-endpoint/mixed-overlap/mixed.py) · [输出](../drafts/round-308-one-sided-endpoint/mixed-overlap/mixed.jsonl)

协调端从归档脚本复放，exit 0，八行逐字节一致。[复放回执](../drafts/round-308-one-sided-endpoint/mixed-overlap/receipt.json)

### 带原信用的晚窗分块比较

同一来稿在 \(h=b\) 的原弱幅度余项上接入两项比较。仍取 \(a=\lfloor\sqrt T\rfloor\)、\(b=4T\)、暖体底板 \(1/(nT)\) 和每个固定 \(\eta>0\)。记 \(c_i=C_i/\sqrt n\)、\(\theta=\eta(b-a)/\sqrt n\)，用原 \(R_i=[(z_b)_{i,-}-c_i-\theta]_+\) 选取弱幅度集 \(U_\gamma\)，其中 \(0<\gamma\le1/8\) 固定。[来稿](../drafts/round-308-one-sided-endpoint/blocked-late-window/block-test.md)

**晚窗持续性。** 对暖步长 \(d_s=y_{s+1}-y_s\)，同一底板上的两条错时轨道给 \(\sum_{k\ge0}\|d_{k+j}-d_k\|^2\le\|y_j\|^2\)。用 \(0\le j<a\) 的步长平均和 \(\|y_{k+a}-y_k\|\le\|y_a\|\)，在末半段利用步长递减，得 \(\|d_s\|\lesssim\sqrt{M_a^\tau/T}\)（\(s\asymp b\)），其中 \(M_a^\tau=\max_{s\le a}\|y_s\|^2=O(a)\)。取正整数 \(\ell=o(\sqrt T)\)，仅在 \(b\) 比较两种底板，再沿暖步累加，得
\[
 \left\|\max_{b-\ell\le s<b}|y_s-z_b|\right\|_2^2
 \ll 1+\ell^2 M_a^\tau/T.
\]
有某一晚窗时刻 \(y_s(i)>-R_i/2\) 的接收点只贡献 \(O(1+\ell^2/\sqrt T)=o(\sqrt T)\) 的原铰链平方量。在其余持续接收点，\(A_{-,s}^{\tau}(i)\ge R_i/2\) 与 \(A_{+,s}^{\tau}(i)A_{-,s}^{\tau}(i)=1/(nT)\) 给原晚窗暖正信用的配对上界 \(2\ell/T\)。可在持续子集的配对中省去这段暖信用，接收集及其权重仍按完整原信用生成。[R276 滞后耗散与晚段切除](../../research/gpt-signed-depth-band-comparison-276.md) · [R227 跨底板比较](../../research/gpt-damped-trial-audit-227.md#prescribed-width-and-energy-comparison)

**分块外部测试。** 令 \(r\) 为原 \(R\) 限制到 \(U_\gamma\) 或其持续子集后补零的向量。将所选点任意分成 \(|S|\le\lfloor n/(4\sqrt q)\rfloor\) 的块，令 \(A_S=K'_{SS}\)、\(B_S=(I+A_S)^{-1}\)，在块上作直和并向外补零得到 \(A,B\)。设 \(\psi=K'Br-ABr\)。入口界给 \(\|A\|\le1/4\)、\(\|B\|\le4/3\) 和 \(\|\psi\|\le(5/3)\|r\|\)，与块数无关。每块的外部包含其余接收块。记 \(H=\Phi(z_b)-\Phi(w)\)、\(\Delta_b=z_{b+1}-z_b\)、\(\kappa=(2b+1)/(2b-1)\)，则
\[
 -\langle\psi,H\rangle-\langle r,c+\theta\mathbf1\rangle
 =\|r\|^2-\langle Br,\,2\Delta_b-\kappa w+A|w|\rangle .
\]
恒等式保留全部原信用。它在 R296 冷接收压缩与外部式的基础上扣除了真实同侧阻尼点，并以分块入口界解除对整个接收集的压缩要求。[R296 持续接收归约](../drafts/round-296-persistent-receiver-spectral-reduction.md)

用原暖轨道最后 \(\ell\) 步的激活均值替代 \(\Phi(z_b)\)，计数范数误差为 \(O(1+\sqrt\ell)\)。令 \(Q\) 为替换后的左侧，则 \(|Q-\|r\|^2|\le3\gamma\|r\|^2+O((1+\sqrt\ell)\|r\|)\)。因 \(\ell=o(\sqrt T)\) 且 \(3\gamma<1\)，\(\limsup Q/\sqrt T\le0\) 等价于该支 \(\|r\|^2=o(\sqrt T)\)。对持续子集可用上面的配对界省去晚窗信用。仍缺全体真素数上真实持续子集的带符号上界，R308 维持 ready／hold。

八域有限复放以 \(\eta=1/200\) 和 \(\ell=a\) 演练，查看 \(\gamma=1/8,1,2\)。七个非空掩码均来自 \(\gamma=1,2\)，恒等式残差不超过 \(2.72\times10^{-13}\)。这些掩码用于核对原信用、符号和块外求和，吸收范围仍为固定 \(0<\gamma\le1/8\)、\(\ell=o(\sqrt T)\)。协调端复放 exit 0，八行逐字节一致。[二进制浮点脚本](../drafts/round-308-one-sided-endpoint/blocked-late-window/check.py) · [输出](../drafts/round-308-one-sided-endpoint/blocked-late-window/check.jsonl) · [复放回执](../drafts/round-308-one-sided-endpoint/blocked-late-window/receipt.json)

### 原渐近尺度的抽象反射淘汰

第 49 代独立核对了来稿的矩阵补齐和逐步极限。此项作为派后抽象诊断记录，待正式独审。取 \(m=4^k\)、\(n=m^2+2\)。五维粗空间杀均值并有两正两负，Walsh 张量原有各 \(m(m-1)/2\) 个符号。与额外坐标的中心对比向量交换使负秩加一。两个储层的均值对比具有相反迹，六个活动对比向量分别与三正三负储层模交换，使剩余 \(m-4\) 维平衡。总投影秩为 \((n/2-1,n/2)\)。张量项、粗空间项和均值对比项在普通阵列坐标合计至多 \((1+1/4+o(1))/m\)，根列至多 \((1.2+o(1))/m\)，额外坐标与阵列之间至多 \((1+o(1))/m\)。各常数均严格低于 \(\sqrt2\)，故对充分大的 \(m\) 满足原项界 \(\sqrt{2n+1}/n\)。[构造与证明](../drafts/round-308-one-sided-endpoint/cofinal-reflection/cofinal-model.md)

以 \(\delta=\sqrt{4m/n}\)、\(s_m=\delta b\) 归一。关键余项满足 \(\delta s_m\to0\)。活动坐标从旋转坐标还原时误差 \(O(\delta^2(1+s_m))=o(\delta)\)，暖体底板的活动平滑费为 \(O(\delta/\sqrt T)\)。活动块 Taylor 余项 \((\delta^2+b^{-2}+\delta/b)O(1+s_m)\) 亦为 \(o(\delta)\)。储层差坐标经绝对值后为 \(o(1)\)，乘活动耦合 \(O(\delta)\) 后仍为 \(o(\delta)\)。因此两条真实轨道的归一逐步误差均为 \(o(b^{-1})\)，初始储层暂态另外给可求和的 \(O(2^{-s}/b)\)。持续性由第二活动坐标的正漂移给出，其暖负深度在第 \(s\ge1\) 步至少是常数乘 \(\delta s\)。暖正信用的组坐标和为 \(O(\delta\log b/T)=o(s_m)\)，早端点也为 \(o(s_m)\)。同宽阻尼商的互补极限为 \((2p,0)\)，其中 \(p=1/5\)。[轨道、定常与信用](../drafts/round-308-one-sided-endpoint/cofinal-reflection/cofinal-model.md#3-orbital-and-stationary-limits-in-the-macro-subspace)

固定 \(\eta=1/200\)、任意固定 \(\gamma>0\)，模型同时满足 \(W^2=O(\sqrt T)\) 和 \(\|(w_{\rm bulk})_-\|^2=o(\sqrt T)\)，而原持续弱幅度平方和除以 \(\sqrt T\) 的下极限至少为 \(64(Y(1)-1/200)^2>0\)。这排除了只用抽象反射、原逐项界、持续性及这两项预算支付原弱幅度余项的论证。模型为非循环抽象矩阵族，原真素数的持续弱幅度预算仍开放，R308 维持 ready／hold。五维 binary64 复放六行逐字节一致。[五维输出](../drafts/round-308-one-sided-endpoint/cofinal-reflection/quotient-4m.jsonl)

下界常数的浮点值约为 \(0.12588943\)。六档复放仅为五维商的 binary64 诊断，矩阵项界和渐近结论来自上述解析核对。[复放回执](../drafts/round-308-one-sided-endpoint/cofinal-reflection/receipt.json)
