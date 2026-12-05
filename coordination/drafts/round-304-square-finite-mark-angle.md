# R298 旁稿 · 平方阶原有限窗的终端能量判据

这份待审补充于 R304 收尾后由同项目会话 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5 提出。第 45 代核对了有限端点、标记预算的符号和有限复放。适用范围为平方阶 \(q=r^2\)、两侧真实零起点冷轨道、原零体底板、单位软标记和计数范数。令 \(n=(q-1)/2\)、\(T=\lceil n^{1/3}\rceil\)、\(b=4T\)。普通侧使用下述公式，另一侧由精确反射获得。 [同一见证的 Abel 诊断](round-304-square-abel-mark-angle.md) · [R298 独审](../../research/gpt-independent-audit-298.md) · [R302 独审](../../research/gpt-independent-audit-302.md#b-full-horizon-signed-budget)

## 终端项和非负见证

在原时刻 \(0\le t<b\) 上取均匀平均。设 \(F=\operatorname{Av}\phi_t\)、\(X=\operatorname{Av}x_t\)、\(U^\pm=(F\pm X)/2\)、\(\bar\mu=\langle j,F\rangle/2\) 及 \(E_b=\|x_b\|^2\)。从 \(2x_{t+1}-x_t=K\phi_t\) 求和得到 \(KF=X+2x_b/b\)。R298 的能量式给 \(\operatorname{Av}\mu_t^2\le1\)，故 \(0\le\bar\mu\le1\)。

取 \(\beta=(r-1)/\sqrt n\)、\(A=\beta\mathbf1_C\)、\(B=j+\beta P_-e_0\)，其中 \(C\) 是 \(\mathbb F_r^\times\) 在物理位置的湮灭子，\(P_-=(I-jj^*-K)/2\)。普通侧有
\[
 KA=A-j,\qquad KB=-(B-j),\qquad A_0=\beta,\qquad B_0=1/\beta.
\]
两见证非负，且两中心化部分分别在正负扇区，因而正交。于是
\[
 \|A-B\|^2=r-2+\beta^2/2,\qquad
 \langle A,U^-\rangle=\bar\mu+\langle A,x_b\rangle/b,\qquad
 \langle B,U^+\rangle=\bar\mu-\langle B,x_b\rangle/b .
\]
所有 \(U^\pm\) 均非负。根上 \(U^\pm(0)=\operatorname{Av}e^{\pm z_t}\)，\(z_t=\operatorname{arcsinh}(x_t(0)/2)\)。因此
\[
 \begin{aligned}
 G &:= \operatorname{Av}\bigl[\cosh(z_t-\log\beta)-1\bigr]+(1-\bar\mu)\\
   &\le \frac{\langle A-B,x_b\rangle}{2b}
    \le \frac{\sqrt{r-2+\beta^2/2}\sqrt{E_b}}{2b}.
 \end{aligned}
\]
这里 \(G\ge0\)，给出直接的终端下界 \(E_b\ge 4b^2G^2/(r-2+\beta^2/2)\)。因为 \(\cosh u-1\ge u^2/2\)，\(G\) 支配相对 \(\log\beta\) 的均方距离的一半。这项均方距离等于方差加上均值偏差平方。任意固定正均值差或方差下界都给出 \(E_b\gtrsim\sqrt T\)，其中 \(b^2/r\asymp\sqrt T\)。沿平方阶若 \(E_b=o(\sqrt T)\)，则原有限窗的标记角按均匀时刻权在 \(L^2\) 收敛到 \(\log\sqrt2\)。反侧的中心变号，终端能量不变。

## R302 原带符号预算

令 \(u=\beta U^-(0)\)、\(v=U^+(0)/\beta\)，\(e_A=|\langle A,x_b\rangle|/b\)、\(e_B=|\langle B,x_b\rangle|/b\)。由根上界和 \(u+v=2\operatorname{Av}\cosh(z_t-\log\beta)\ge2\)，有
\[
 1-e_B\le u\le1+e_A,\qquad 1-e_A\le v\le1+e_B,\qquad
 1-(e_A+e_B)/2\le\bar\mu\le1 .
\]
所以 \(E_b=o(\sqrt T)\) 时 \(F(0)=\beta v+\beta^{-1}u\to3/\sqrt2\)、\(\bar\mu\to1\)。保留 R302 的定义 \(r_t=(Kx_t)(0)\)、\(S_b=\sum_{t<b}(r_t-2\mu_t)\)，精确求和给出
\[
 \frac{S_b}{b}=F(0)-2\bar\mu-\frac{2\bar\mu}{\sqrt n}-\frac{2r_b}{b}.
\]
用 \(|r_b|\le\sqrt{E_b}\) 及见证范数直接得到
\[
 \left|\frac{S_b}{b}-(\beta+\beta^{-1}-2)\right|
 \lesssim \frac{\sqrt{rE_b}}{b}+\frac1{\sqrt n}.
\]
从而 \(E_b=o(\sqrt T)\) 会迫使 \(S_b/b\to3/\sqrt2-2\)，两侧相同。定量二择一是，存在绝对 \(c>0\)，在充分大平方阶上，若 \(S_b/b\le(3/\sqrt2-2)/2\)，则 \(E_b\ge c\sqrt T\)。待证的仍是真实平方轨道的固定正均值分离、方差下界或足以触发二择一的标记预算上界。R302 原素数命题使用 \(S_b/\sqrt T\) 及真素数族。

## 原有限窗复放

从零迭代普通侧至 \(b\)，复核两条见证接触和原 \(S_b\) 的端点校正。反侧的根角由反射变号。表内为 binary64 有限对照。

| \(q\) | \(b\) | 平均根角 | 根角方差 | \(G\) | \(E_b/\sqrt T\) | 由 \(G\) 得到的 \(E_b/\sqrt T\) 下界 | \(S_b/b\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| \(31^2\) | 32 | 0.046607950 | 0.000666791 | 0.139257838 | 3.058698011 | 0.938077498 | 0.006590950 |
| \(103^2\) | 72 | 0.029699579 | 0.000301174 | 0.108703401 | 2.998656785 | 0.566313240 | 0.042468934 |
| \(317^2\) | 148 | 0.017935289 | 0.000136887 | 0.089816068 | 2.725815110 | 0.367715721 | 0.037539840 |
| \(1009^2\) | 320 | 0.014274378 | 0.000060094 | 0.076543454 | 2.473225459 | 0.266177526 | 0.027282936 |

在 \(31^2\) 另用 160 位 Arb/Acb 验证 \(G\in(0.13925783,0.13925785)\)、由 \(G\) 给出的归一化下界落在 \((0.93807749,0.93807751)\)，原 \(E_b/\sqrt T\) 落在 \((3.05869800,3.05869803)\)。区间针对原恰好 \(b\) 次更新。从原 checkout 运行复放程序。 [复放程序](round-304-square-finite-mark-angle-replay.py)

```sh
.venv/bin/python -B coordination/drafts/round-304-square-finite-mark-angle-replay.py
```

待审旁稿保持在 R304 四次权重的验收和冻稿之外。
