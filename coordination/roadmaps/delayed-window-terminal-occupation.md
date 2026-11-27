# 原延迟窗口的末端负占用

2026-11-27，第 19 代 Codex 协调复核。采用[原窗口](delayed-window-negative-spectrum.md)的 \(n=(p-1)/2\)、\(T=\lceil n^{1/3}\rceil\)、\(\tau=1/T\)、\(a=\lfloor\sqrt T\rfloor\)、\(b=4T\)、\(d=b-a\)，符号和归一化不变。下述归约保留实际逐频正谱余量。固定阈值下的全素数尾界仍开放，R218 的决定为 hold。

## 末端速度

设 \(W=\sum_iw_i\)、\(\delta_t=z_{t+1}-z_t\)、\(F(z)=(z+K\Phi(z))/2\)。因为 \(K\Phi\) 非扩张，平行四边形恒等式给出

$$
\|Fx-Fy\|_2^2+\|(I-F)x-(I-F)y\|_2^2\le\|x-y\|_2^2.
$$

因此 \(\|\delta_t\|_2\) 递减。对每个整数 \(j\ge1\)，沿相距 \(j\) 步的两条轨迹望远镜求和，再用单轨迹能量界，得到

$$
\sum_{k=0}^{N-1}\|\delta_{k+j}-\delta_k\|_2^2\le\|z_j\|_2^2\le2Wj,
\qquad \|z_{k+h}-z_k\|_2^2\le 2Wh.
$$

令 \(h=\lfloor\sqrt t\rfloor\)、\(N=t-h+1\)（\(t\ge1\)）。把 \(\delta_k\) 写成 \((z_{k+h}-z_k)/h\) 与 \(h^{-1}\sum_{j<h}(\delta_k-\delta_{k+j})\) 之和。先用平方范数的二项上界，再平均 \(0\le k<N\)，得到

$$
\|\delta_t\|_2^2\le\frac1N\sum_{k<N}\|\delta_k\|_2^2
\le \frac{4W}{h}+\frac{2W(h-1)}{N}=O\!\left(\frac{W}{\sqrt t}\right).
$$

## 固定阈值下的等价条件

写 \(y_t=\sqrt n z_t\)、\(\psi_t=\sqrt n\phi_t\)、\(s_t=Ky_t\)、\(A^*_{\pm,t}=(\psi_t\pm y_t)/2\)，并令 \(J\) 为频率常数投影。由 \(s_{t+1}=(s_t+(I-J)\psi_t)/2\)，余量 \(r_t=s_t-(I-J)\psi_t\) 满足

$$
r_{t+1}=\tfrac12r_t+(I-J)(\psi_t-\psi_{t+1}),\qquad
\|\psi_t-\psi_{t+1}\|_2\le\sqrt n\|\delta_t\|_2.
$$

初始误差至多 \(2\sqrt{nW}\)。对递推分开处理早于 \(t/2\) 的几何尾与后半段增量，得到 \(\|r_t\|_2=O(\sqrt{nW}(t+1)^{-1/4})\)。将它代入原来的 \(E\) 与 \(U\) 有精确等式

$$
E-U=\frac{A^*_{-,b}-\psi_a-\sum_{t=a+1}^{b-1}A^*_{+,t}}{d}
      -\frac{g_b-g_a}{d}\mathbf 1+\frac{r_b-r_a}{2d},
\qquad g_t=\frac1{2n}\sum_i\psi_t(i).
$$

最后一项的平方和是 \(O(n/(d^2\sqrt a))=O(n^{1/4})\)。由 \(\|\psi_t\|_2^2=n(\|z_t\|_2^2+4W)\) 得 \(|g_b-g_a|/d=O(T^{-1/2})\)。非零频上 \(0\le A^*_{\pm,t}-(\pm y_t)_+\le\sqrt\tau\) 且 \(0\le\psi_a-|y_a|\le2\sqrt\tau\)。因此在非零频上

$$
E-U=H+e+u,\qquad
H_i=\frac{(-y_b(i))_+-|y_a(i)|-\sum_{t=a+1}^{b-1}(y_t(i))_+}{d},
\qquad \|e\|_2^2=O(n^{1/4}),\quad \|u\|_\infty=O(T^{-1/2}).
$$

这里 \(e=(r_b-r_a)/(2d)\)，\(u\) 收集均值与正部替换的误差。上一份笔记的零频下界 \(m\ge1/\sqrt2-O(n^{-1/6})\) 保证充分大的素数上 \((E-U)_+(0)=0\)。对每个固定 \(\eta>0\)，充分大的 \(n\) 上有 \((E-U-\eta)_+\le(H-\eta/2)_++|e|\)，反过来也有 \((H-\eta)_+\le(E-U-\eta/2)_++|e|\)。故要求的全部固定阈值的结论等价于

$$
\sum_{i\ne0}(H_i-\eta)_+^2=o(\sqrt n)\qquad(\eta>0).
$$

## 将剩余计数限制在持续负状态

取任意整数 \(L\to\infty\)、\(L=o(\sqrt T)\)，例如 \(L=\lfloor\sqrt T/\log(2+T)\rfloor\)。定义

$$
S_{\eta,L}=\{i\ne0:y_t(i)\le-\eta d/2\ \text{对每个}\ b-L\le t\le b\}.
$$

由末端速度和 Minkowski 不等式，

$$
\frac1{d^2}\sum_i\max_{0\le j\le L}|y_{b-j}(i)-y_b(i)|^2
\le \frac{n}{d^2}\left(\sum_{t=b-L}^{b-1}\|\delta_t\|_2\right)^2
=O\!\left(\frac{nL^2}{d^2\sqrt T}\right)=o(\sqrt n).
$$

若 \(H_i>\eta\) 且 \(i\notin S_{\eta,L}\)，则 \(-y_b(i)>\eta d\)，且某个所列时刻的 \(y_t(i)>-\eta d/2\)。故 \(d(H_i-\eta)\le -y_b(i)-\eta d\le |y_t(i)-y_b(i)|\)。上式给出

$$
\sum_{i\ne0}(H_i-\eta)_+^2
=\sum_{i\in S_{\eta,L}}(H_i-\eta)_+^2+o(\sqrt n).
$$

平方根尺度的缺口只剩右端的持续负状态集合。\(H\) 在该集合上仍扣除真实的起点幅度和整个窗口的正占用。能量界只给 \(|S_{\eta,L}|=O_\eta(n/T)\) 与 \(\sum_{i\in S_{\eta,L}}(H_i-\eta)_+^2=O(n/T)\)，尚差所需的 \(o(\sqrt n)\)。

## 以零底轨迹定位同一批频率

令 \(z_t^0\) 为同一更新的零底轨迹，零频权仍为一。记 \(\phi_t^0\) 为它的激活，\(w^0\) 为它的权重。逐频 Cauchy–Schwarz 给

$$
\phi_t\phi_t^0\ge z_tz_t^0+4\sqrt{w w^0}.
$$

令 \(D_t=z_t-z_t^0\)、\(V_t=\phi_t-\phi_t^0\)、\(Q_t=\sum_i(\phi_t(i)\phi_t^0(i)-z_t(i)z_t^0(i)-4\sqrt{w_i w_i^0})\ge0\)。对 \(D_{t+1}=(D_t+KV_t)/2\) 应用平行四边形恒等式，取 \(K^2=I-J\)，得到

$$
\|D_{t+1}\|_2^2+\|D_t-D_{t+1}\|_2^2+Q_t+\tfrac12\|JV_t\|_2^2
=\|D_t\|_2^2+2\tau(1-1/n).
$$

特别地，\(\|D_t\|_2^2\le 2t\tau(1-1/n)\) 且 \(\sum_{t<b}Q_t\le 2b\tau(1-1/n)\)。因此用 \(y_b^0=\sqrt n z_b^0\) 替换 \(H\) 中的末端 \(y_b\)，平方误差至多 \(2nb\tau/d^2=O(n^{1/3})\)。在保留实际起点扣减和实际时间正占用的前提下，仍可用固定阈值的吸收不等式。末端速度也适用于零底轨迹。因此在前一节的归约中，可以只保留同时满足 \(i\in S_{\eta,L}\) 和 \(y_t^0(i)\le-\eta d/2\) 对所有 \(b-L\le t\le b\) 的频率。确切地说，若 \(H_i>\eta\) 且某个这样的 \(t\) 上 \(y_t^0(i)>-\eta d/2\)，则

$$
d(H_i-\eta)\le |y_b(i)-y_b^0(i)|+\max_{0\le j\le L}|y_b^0(i)-y_{b-j}^0(i)|.
$$

右端除以 \(d\) 后的平方和仍为 \(o(\sqrt n)\)。以上推导未用到素域消去。下一项所需估计是这个特定集合上的加权平方和，之后才到非零频 Jacobi 配对。
