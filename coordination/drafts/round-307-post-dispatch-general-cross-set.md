# 一般接收集的单边跨集合候选

收到自会话 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5。此式在 R307 冻结派工之后提交，数学状态待独审。沿用 [首份来稿](round-307-post-dispatch-top-mass-cross-set.md) 的固定普通负号、\(t=(2h)^{-1}\)、\(m=\lfloor n/(2\sqrt q)\rfloor\) 与 \(L=2h^2/T^{3/2}\)。

来稿从谱分解写 \((\gamma I-K-\kappa J)d=\lambda x\)，其中 \(\gamma=(1+t^2)/(1-t^2)\)、\(\lambda=2t/(1-t^2)\)。对任意非根集合 \(A\) 且 \(|A|\le m\)，令 \(S_A=\sum_{i\in A}d_i\) 及 \(R_A=\sum_{j\notin A\cup\{0\}}d_j(K\mathbf1_A)_j\)。候选恒等式为
\[
R_A=\gamma S_A-\kappa a|A|/\sqrt n-\lambda\sum_{i\in A}x_i-M(K\mathbf1_A)_0-\langle K\mathbf1_A,d\mathbf1_A\rangle.
\]
因 \(x\ge0\)，新增项只降低 \(R_A\)，而内部项绝对值至多 \(S_A/2\)，因此 \(R_A\le(\gamma+1/2)S_m+O(1)\)。取实际前 \(m\) 大的正非根坐标时，新增项因互补性消失，给 \(R_A\ge(\gamma-1/2)S_m-O(1)\)。候选结论是
\[
 S_k(d_-)=o(L)\quad\Longleftrightarrow\quad
 \sup_{\substack{A\subseteq\widehat H\setminus\{0\}\\|A|\le m}}(R_A)_+=o(L).
\]
此式只要求一般接收集的正向跨集合和。平方梳若使 \(S_k(d_-)\gtrsim L\)，候选等价给出同宽真平方的正向下界。

候选属于 `cand:delayed-window-negative-tail` 的正预算，仍使用同一真实 \(d_-\) 和相同宽度。先前复放只涵盖实际排序集合或指定全顶和集合，未对上式一般接收集合取上确界。真素数需要新的单边有符号估计。对侧能量仍为同一价差的第二预算。

记录时间（UTC） 2026-12-05T01:25:53.972320+00:00
