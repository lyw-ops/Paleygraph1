# R298 旁稿 · 平方阶 Abel 标记角的条件估计

这条诊断于 R304 派工后由同项目会话 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5 提交。第 45 代初核代数、两个见证和尺度。适用范围为真实平方阶普通冷轨道，保留原零起点、零体底板、单位软标记与计数范数。这是单独的待审材料。 [R298 原轨道](../../research/gpt-independent-audit-298.md#energy-identity-and-the-first-unpaid-estimate) · [R303 Abel 比较](../../research/gpt-review-abel-sign-cone-303.md)

令 \(q=r^2\)、\(n=(q-1)/2\)，\(C\) 是物理子域梳，即 \(\mathbb F_r^\times\subseteq H\) 的湮灭子，大小为 \((r+1)/2\)。写 \(j=\mathbf1/\sqrt n\)、\(P=I-jj^*\)、\(P_-=(P-K)/2\)、\(\beta=(r-1)/\sqrt n\)，取
\[
 A=\beta\mathbf 1_C,\qquad B=j+\beta P_-e_0 .
\]
两行都非负且常数系数为一。梳的非平凡 Fourier 支撑在 \(\mathbb F_r^\times\) 的正扇区，故 \(KA=A-j\)，而 \(KB=-(B-j)\)。有 \(A_0=\beta\)、\(B_0=(r+1)/(2\sqrt n)=1/\beta\)。在非根，由 \(K_{i0}\le r/n\) 得 \(B_i\ge n^{-1/2}-\beta(1+r)/(2n)=0\)。范数为 \(\|A-j\|^2=r-2\)、\(\|B-j\|^2=\beta^2/2\)，因为 \((P_-)_{00}=1/2\)。

对任意整数 Abel 宽 \(h\ge2\)，令 \(F=\operatorname{Av}_h\phi_t\)、\(a_h=(h-1)/(h+1)\)、\(X=a_h KF\)、\(U^\pm=(F\pm X)/2\)、\(\mu_h=\langle j,F\rangle/2\)。两行接触为
\[
 \langle A,U^-\rangle=\mu_h+\tfrac{1-a_h}{2}\langle A-j,F\rangle,\qquad
 \langle B,U^+\rangle=\mu_h+\tfrac{1-a_h}{2}\langle B-j,F\rangle .
\]
令 \(\eta_A=(1-a_h)\|A-j\|\|PF\|/2\)，\(\eta_B\) 同理。由 \(\mu_h\le1\) 以及两行和 \(U^\pm\) 非负，得到
\[
 U^-(0)\le(1+\eta_A)/\beta,\qquad U^+(0)\le\beta(1+\eta_B).
\]
在根写 \(z_t=\operatorname{arcsinh}(x_t(0)/2)\)，则 \(U^\pm(0)=\operatorname{Av}_h e^{\pm z_t}\)。Jensen 对两种指数给
\[
 \log\beta-\log(1+\eta_A)\ \le\ \operatorname{Av}_h z_t
 \ \le\ \log\beta+\log(1+\eta_B).
\]
两根乘积等于在两个独立 Abel 时刻上取 \(\cosh(z_t-z_s)\) 的期望，所以
\[
 \operatorname{Var}_h(z_t)\le\eta_A+\eta_B+\eta_A\eta_B.
\]
利用已审的 Abel 能量比较和 \(\|\phi_t\|^2=E_t+4\)，有 \(\|PF\|\lesssim\sqrt{1+M_h}\)。因此 \(\eta_A\lesssim\sqrt{r(1+M_h)}/h\)，\(\eta_B\lesssim\sqrt{1+M_h}/h\)。

在原宽 \(h=b=4T\) 上，假如 \(M_b=o(\sqrt T)\) 沿平方阶成立，则全宽 Abel 标记角按该概率权在 \(L^2\) 收敛到 \(\log\sqrt2\)。反侧由精确反射给相反的中心。若沿平方阶 \(\operatorname{Av}_b z_t\le\log\sqrt2-\delta\) 或 \(\operatorname{Var}_b(z_t)\ge\delta\)，固定 \(\delta>0\) 会推出 \(M_b\gtrsim_\delta\sqrt T\)。下一个有区分力的输入是全宽真实均值或方差的统一分离。现有公式仍容许标记已经靠近平方阶驻点，也保留 \(M_b\) 与原终端 \(E_b\) 的区别。正、负两见证给出的全宽标记统计量，可与 R302 的单梳条件对照。

## 同一两见证的直接测量

将两条根上界保留共同的 \(\mu_h\)，得到更紧凑的形式
\[
 \operatorname{Av}_h \cosh(z_t-\log\beta)
 = \tfrac12\!\left(\frac{U^+(0)}{\beta}+\beta U^-(0)\right)
 \le\mu_h+\tfrac12(\eta_A+\eta_B).
\]
利用 \(\cosh u\ge1+u^2/2\)，直接得
\[
 \operatorname{Av}_h (z_t-\log\beta)^2\le\eta_A+\eta_B,\qquad
 1-\tfrac12(\eta_A+\eta_B)\le\mu_h\le1.
\]
若 \(h=b\) 且 \(M_b=o(\sqrt T)\)，两项归一根上界均为 \(1+o(1)\)，它们的平均至少为一，故各项收敛到一。于是 \(U^+(0)\to\sqrt2,\ U^-(0)\to1/\sqrt2,\ \mu_b\to1\)，从而 \(b(F_b(0)-2\mu_b)\sim(3/\sqrt2-2)b\)。这一结论使用真实全宽 Abel 权。

## 有限复放

普通侧 \(h=b=4T\)，跑到 \(20b\) 的 binary64 读数。协调端从零复现了四行。均值和方差使用截断 Abel 矩，截断权未重新归一。驻点中心为 \(\log((r-1)/\sqrt n)\)。

| \(q\) | 标记角均值 | 驻点中心 | 标记角方差 | \(M_b/\sqrt T\) |
|---|---:|---:|---:|---:|
| \(31^2\) | 0.084523816 | 0.314304330 | 0.005918595 | 3.059 |
| \(103^2\) | 0.058154629 | 0.336864547 | 0.003607147 | 2.999 |
| \(317^2\) | 0.037164130 | 0.343419006 | 0.001599050 | 2.726 |
| \(1009^2\) | 0.027178675 | 0.345582510 | 0.000673587 | 2.473 |

有限对照支持单独研究真实全宽均值能否与驻点保持固定距离。方差、均值的渐近行为及真实 \(E_b\) 都需要额外算术。此稿与这些数据均在 R304 的审查和验收范围之外。

\(31^2\) 还用 160 位 Arb 和 Acb 从零迭代到 \(N=40b\)。中点误差用冷迭代的非扩张性逐步外推，截尾用 \(|z_t|\le\sqrt{t/2}\) 及几何和控制。真无限 Abel 均值落在 \((0.08452381,0.08452383)\)，方差落在 \((0.00591858,0.00591861)\)，驻点中心减均值大于 \(0.2297\)。其他三个域仍为 binary64 对照。 [复放程序](round-304-square-abel-mark-angle-replay.py)

在实际 checkout 运行以下命令以复放。第二条给出 \(31^2\) 的真无限区间。

```sh
.venv/bin/python -B coordination/drafts/round-304-square-abel-mark-angle-replay.py
.venv/bin/python -B coordination/drafts/round-304-square-abel-mark-angle-replay.py --interval
```
