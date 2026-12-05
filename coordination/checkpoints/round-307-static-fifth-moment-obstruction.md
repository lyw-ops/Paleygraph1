# R307 派后淘汰 · 静态五阶界和二范数端点

来源为会话 `01a23680-e24b-7361-b9dd-4c7e8dcfc1e5`。按来稿记录的精确构造，待独立审查。此补记属于 `cand:delayed-window-negative-tail` 的正预算。[R307 检查点](round-307.md) · [限定验收](../../research/round-307-acceptance.json)

## 淘汰范围

令 \(p\equiv1\bmod4\) 为真素数，\(n=(p-1)/2\)，取原宽 \(h=\lceil2T^{9/10}\rceil\)，其中 \(T=\lceil n^{1/3}\rceil\)、\(L=2h^2/T^{3/2}\asymp n^{1/10}\)。设 \(k=\lceil\sqrt n\rceil\)、\(m=\lfloor n/(2\sqrt p)\rfloor\)。对非根集合 \(I\)，计数范数及跨集合和沿用
\[
 S_I(d)=\sum_{i\in I}d_i,\qquad
 R_I(d)=\sum_{j\notin I\cup\{0\}}d_j(K\mathbf1_I)_j.
\]
来稿构造偶、非负、根一的静态行 \(d\in\operatorname{ran}(J+P_+)\)。对每个固定 \(0<r\le5\)，其非根归一矩 \(n^{r/2-1}\sum_{i\ne0}d_i^r=O(1)\)。它和均匀尺度的正硬见证 \(b\) 的计数二范数距离为 \(O(n^{-3/20})\)，同时 \(S_k(d)\gtrsim L\)，且某个 \(|I|\le m\) 有 \(R_I(d)\gtrsim L\)。因此静态纯度、普通有界五阶矩及该端点精度的无方向二范数控制，合用仍不能推出正预算。实际软优化器的 KKT 条件在此构造中未施加。[跨集合表述](../drafts/round-307-post-dispatch-general-cross-set.md)

## 构造与尺度

取
\[
 b=\frac{(2/\sqrt n)\mathbf1+P_+e_0}{2/\sqrt n+(P_+)_{00}},
 \qquad
 v=b+n^{-2/5}P_+\mathbf1_I,\qquad d=v/v_0 .
\]
基行根一且偶。由 \(P_+=(I-J+K)/2\) 和 Jacobi 入口界，非根 \(b_i\asymp n^{-1/2}\)。

避开 \(0,n/2\)，在其余坐标上按反演对 \(\{i,-i\}\) 做独立 Bernoulli 抽样，选取概率使 \(\mathbb E|I|=m/2\)。每个坐标的 \((K\mathbf1_I)_j\) 的成对系数为 \(O(n^{-1/2})\)，方差为 \(O(n^{-1/2})\)，利用 \(K\mathbf1=0\) 后均值为 \(O(n^{-1})\)。Bernstein 不等式、并集界和样本数集中给出 \(|I|\asymp\sqrt n\)、\(|I|\le m\) 及
\[
 \|K\mathbf1_I\|_\infty=O(n^{-1/4}\sqrt{\log n}).
\]
这沿用 [R302 静态 Bernoulli 投影构造](../drafts/round-302-triangular-covariance-screen.md) 的方法。

投影扰动在 \(I\) 内增加 \(\Theta(n^{-2/5})\)，在 \(I\) 外及根处为 \(O(n^{-13/20}\sqrt{\log n})\)。根归一保持正性、偶性与精确扇区。高位对第 \(r\) 阶归一矩的贡献为 \(O(n^{r/10-1/2})\)。投影收缩和根归一给出 \(\|d-b\|_2=O(n^{-2/5}\sqrt{|I|})=O(n^{-3/20})\)。\(I\) 是实际的最高 \(|I|\) 个位置，故 \(S_k(d)\ge S_I(d)\asymp n^{1/10}\)。另一方面 \(Kd=d-Jd\)，所以
\[
 R_I(d)=S_I(d)-\langle\mathbf1_I,Jd\rangle-d_0(K\mathbf1_I)_0
              -\langle K\mathbf1_I,d\mathbf1_I\rangle
        \ \ge\ \tfrac12 S_I(d)-O(1).
\]
这里总质量 \(O(\sqrt n)\)、根一及 \(|I|\le m\) 控制均值与根项，入口界给 \(|\langle K\mathbf1_I,d\mathbf1_I\rangle|\le S_I(d)/2\)。基行的同一跨集合和为 \(O(1)\)。以 Cauchy 界 \(\sqrt{k}\|d-b\|_2\) 支付顶和时，\(o(n^{-3/20})\) 足够，而仅有端点 \(O(n^{-3/20})\) 在上述静态类中不足。

## 同一正预算的五阶尾条件

对原软优化器 \(d_-\) 的非根坐标置 \(Z_i=\sqrt n\,d_{-,i}\)。若沿全体规定真素数，对任一固定 \(\varepsilon>0\) 有
\[
 \frac1n\sum_{\substack{i\ne0\\Z_i>\varepsilon L}} Z_i^5=o(1),
\]
则选中 \(k\) 个点的高位贡献由 Hölder 界为 \(o(L)\)，低位贡献至多 \(k\varepsilon L/\sqrt n=(\varepsilon+o(1))L\)，故 \(S_k(d_-)=o(L)\)。普通有界五阶矩不排除上述静态反例。五阶尾在实际优化器上待证，同一价差还需对侧 \(d_+\) 的非根平方能量预算。

来稿报告八个有限域、两种扇区的 binary64 静态复核。在真素数 \(1032193\) 和所配真平方的正负对照中，\(R_I/L\) 约为 \(0.108\)。这些读数用于静态构造对照，未由协调端复放。
