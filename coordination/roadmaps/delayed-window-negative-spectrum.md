# 延迟窗口的实际负谱与钉扎前零频

2026-11-27，Codex 协调复核。保留 \(T=\lceil n^{1/3}\rceil\)、\(\tau=1/T\)、\(a=\lfloor\sqrt T\rfloor\)、\(b=4T\)、\(d=b-a\)，其中 \(n=(p-1)/2\) 且 \(p\equiv1\pmod4\) 为素数。实际负谱有保留正谱余量的精确公式。钉扎前归一化零频有统一下界 \(1/\sqrt2-O(n^{-1/6})\)。主常数和实际修复均值的 \(o(1)\) 估计仍开放，R218 保持暂缓。[窗口复算程序](delayed-pinned-fourier-check.py)

## 实际负谱

设 \(J\) 为常数投影，\(K\) 为 Paley 符号乘子，\(K^2=I-J\)，\(P_\sigma=(I-J+\sigma K)/2\)。从 \(z_0=0\) 开始，令

$$
\phi_t(i)=\sqrt{z_t(i)^2+4w_i},\qquad z_{t+1}=(z_t+K\phi_t)/2,\qquad
A_{\sigma,t}=(\phi_t+\sigma z_t)/2,
$$

其中 \(w_0=1\)，其他 \(w_i=\tau/n\)。横线表示时间 \(a,\ldots,b-1\) 的平均。写 \(R_\sigma=\sqrt n(J+P_\sigma)\overline A_\sigma\)，取 \(g=\operatorname{mean}(R_+)=\operatorname{mean}(R_-)\)，\(m=R_+(0)/\sqrt n\)，\(\Delta z=z_b-z_a\)。令 \(\ell=P_+e_0\)，\(B=\mathbf1-\ell/\ell_0\)。\(B\) 的均值为一、零频为零。投影的对角为常数 \(\ell_0\)，其二阶主子式给出 \(|\ell_i|\le\ell_0\)，所以 \(0\le B_i\le2\)。

由 \(P_-(z_{t+1}-z_t)=-P_-A_{+,t}\) 得 \(R_+=\sqrt n(\overline A_++P_-\Delta z/d)\)。把时间平均向后移一步，得到

$$
R_+=U-E,\qquad
U=\frac{\sqrt n}{d}\sum_{t=a+1}^{b}A_{+,t}\ge0,\qquad
E=\frac{\sqrt n}{2d}(K\Delta z+\phi_b-\phi_a).
$$

因此钉扎行 \(Y=R_+/m+(1-g/m)B\) 的实际负谱为

$$
(-Y_i)_+=\frac1m[E_i-U_i+(g-m)B_i]_+.
$$

基础正侧 Jacobi 谱 \(L_+\) 的均值为一，零频 \(h=L_+(0)\sim\sqrt{n/2}\)，且 \(L_+\ge0\)。记 \(\operatorname{av}_h\) 为最大 \(h\) 个值的平均，最后一个名次按小数部分计权。平移 Jacobi 修复的最佳阈值成本等于 \(\operatorname{av}_h((-Y)_+)\)。直接的充分上界为

$$
r_{\rm repair}\le\frac{\operatorname{av}_h((E-U)_+)}m+(g/m-1)_+\|B\|_\infty.
$$

八个原样本的浮点复算中，逐点恒等式最大残差小于 \(1.3\cdot10^{-14}\)。最后一列在钉扎前丢弃 \(U\)，再以 \(m\) 归一化。

| \(p\) | 未钉扎修复均值 | 钉扎后修复均值 | \(\operatorname{av}_h(E_+)/m\) |
|---:|---:|---:|---:|
| 1,000,033 | 0.00505501 | 0.00993908 | 0.00812809 |
| 1,000,037 | 0.00505728 | 0.00963286 | 0.00813659 |

## 统一零频下界

令 \(c_p=h/\sqrt n\)，\(C_p=\|L_+\|_2/\sqrt n\)，\(\epsilon_p=\|\Delta z\|_2/d\)，其中 \(\|\cdot\|_2\) 为未归一化的欧氏范数。基础正侧行在允许位置的值为 \(2/(\sqrt p+1)\)，在单位元的值为一。Jacobi 系数界给出 \(L_+\ge0\)，并且 \(c_p=1/\sqrt2+O(n^{-1/2})\)，\(C_p=O(1)\)。[基础谱和平移修复](../../iterate_majorants.py)

两侧的非恒定位置支撑互斥，所以 \(\langle L_+,R_-\rangle=ng\)。由 \(R_-=\sqrt n(\overline A_--P_+\Delta z/d)\) 得

$$
c_p\overline A_-(0)+\frac1{\sqrt n}\sum_{i\ne0}L_+(i)\overline A_-(i)
=g+\frac{\langle L_+,P_+\Delta z\rangle}{\sqrt n\,d}.
$$

左端第二项非负，右端至多 \(g+C_p\epsilon_p\)。同时 \(A_{+,t}(0)A_{-,t}(0)=1\)，故 \(\overline A_+(0)\overline A_-(0)\ge1\)。计入正侧投影的零频增量就得到

$$
m\ge\frac{c_p}{g+C_p\epsilon_p}-\epsilon_p.
$$

写 \(W=\sum_iw_i\)，\(g_t=(\sum_i\phi_t(i))/(2\sqrt n)\)。能量恒等式给出 \(\|z_{t+1}\|_2^2-\|z_t\|_2^2\le2W-2g_t^2\)。因此 \(\|z_a\|_2^2\le2Wa\)，且 \(g^2\le W+\|z_a\|_2^2/(2d)=1+O(T^{-1/2})\)。更新映射非扩张，故 \(\|\Delta z\|_2\le\|z_d\|_2\le\sqrt{2Wd}\)。合并得到 \(m\ge1/\sqrt2-O(n^{-1/6})\)。

同一论证推进到主常数的一个充分条件是去掉零频后的配对满足

$$
\frac1{\sqrt n}\sum_{i\ne0}L_+(i)\overline A_-(i)\ge g-c_p-o(1).
$$

这会给出 \(\overline A_-(0)\le1+o(1)\) 和 \(m\ge1-o(1)\)。修复仍需要 \(\operatorname{av}_{h}((E-U)_+)=o(1)\) 或直接控制含钉扎项的实际负谱。

平方阶反侧提供范围检验。\(q=r_0^2\) 时 \(\theta_-=(r_0+1)/2\)。反侧钉扎行均值为一且零频为 \(\sqrt n\)。任何保持允许支撑、将谱修复为非负且保留或增加零频的操作，其额外均值至少 \(\sqrt n/\theta_- -1\to\sqrt2-1\)。平移 Jacobi 修复满足这些条件。[平方阶对照](../../research/square-order-control.md)
