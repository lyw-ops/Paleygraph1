# R302 派后复核 · 三角权与双高位协方差

第 42 代协调复核，候选来自续接会话 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5。沿用 R302 的零起点、真实冷轨道和计数范数。取奇素数幂 \(q\equiv1\bmod4\)，\(n=(q-1)/2\)、\(r=T=\lceil n^{1/3}\rceil\)、\(b=4T\)。素数义务只取 \(q=p\) 的真素数。原 R302 接受范围截至其独审，以下为派后协调复核。

## 协方差与全前缀能量等价

设 \(j=\mathbf1/\sqrt n\)、\(P=I-jj^*\)，\(K^2=P\)。令 \(F_r\) 与 \(F=F_b\) 分别为 \([0,r)\)、\([0,b)\) 的**无权**激活均值，\(C\) 为这两行在 \(n-1\) 个非标记坐标上中心化后的内积。仅在中间混合接触中使用三角权 \(\omega_t=2(r-t)/(r(r+1))\)，并写
\[
u=\sum_{t<r}\omega_t\mu_t,\quad
X_\omega=\sum_{t<r}\omega_t x_t,\quad
F_\omega=\sum_{t<r}\omega_t\phi_t,\quad
D_\omega=\sum_{t<r}\omega_t(x_{t+1}-x_t).
\]
记 \(m=\operatorname{Av}_{t<b}\mu_t\)、\(X=\operatorname{Av}_{t<b}x_t\)、\(Y=r(1-u^2)\) 和 \(V_b=\sum_{t<b}\|x_{t+1}-x_t\|_2^2\)。三角求和给出
\[
 2Y=\frac{2}{r+1}\sum_{t=1}^r E_t+
 r\sum_{t<r}\omega_t\|x_{t+1}-x_t\|_2^2+
 2r\operatorname{Var}_\omega\mu,\qquad \|X_\omega\|_2^2\le 2Y .
\]
最后一条用 Jensen 和 \(\omega_t\le2/(r+1)\)。特别地 \(0\le u\le1\)。

令 \(H_r=\sum_{t<r}2^{t-r}\phi_t\)，则 \(x_r=KH_r\)，
\[
KD_\omega=\frac{2}{r+1}P(F_r-H_r/r).
\]
定义 \(\widetilde C=\langle P(F_r-H_r/r),PF\rangle\) 和 \(\kappa=2r/(r+1)\)。在全程平均上 \(KF=X+2x_b/b\)。取混合内积，记 \(\mathcal L=(\langle F_\omega,F\rangle-\langle X_\omega,X\rangle)/2-2\ge0\)。非标记乘积逐坐标非负，标记处由两向标记因子互为倒数和 Cauchy–Schwarz 支付 2。带符号端点恒等式为
\[
\kappa\widetilde C
 =Y+\frac r{2b}\bigl(\|x_b-X_\omega\|_2^2-\|X_\omega\|_2^2+V_b\bigr)
  +r\operatorname{Var}_{t<b}\mu+r(u-m)^2+r\mathcal L .
\]
负端点平方至多扣去 \((r/b)Y\)。所以 \(\kappa\widetilde C\ge(1-r/b)Y\)。这个版本直接吸收负项，并适用于全部合格有限域阶。它特化了已有的重叠窗口公式。 [过滤前缀的重叠恒等式](../roadmaps/delayed-window-filtered-prefix-contact.md#an-exact-identity-for-overlapping-windows)

设 \(M_h=\max_{0\le t\le h}E_t\)。非扩张性给 \(\|x_{t+h}-x_t\|_2\le\|x_h\|_2\)。若 \(s\le r\) 实现 \(M_r\)，在 \(s\ge r/2\) 时将三角式 \(\|x_s\|\le\|x_t\|+\|x_{s-t}\|\) 对 \(0\le t\le s\) 平方求和。在 \(s<r/2\) 时同样用 \(\|x_s\|\le\|x_t\|+\|x_{t+s}\|\) 对 \(0\le t\le r-s\) 求和。两种情形都给 \(\sum_{t=1}^r E_t\ge(r+1)M_r/8\)，故 \(Y\ge M_r/8\)。将任一 \(t\le b=4r\) 分成至多四段，每段长度至多 \(r\)，得 \(M_b\le16M_r\)。

端点过滤改变量为 \(|\langle PH_r,PF\rangle|/r=O(1)\)，因为 \(\|PH_r\|_2=\|x_r\|_2\le\sqrt{2r}\) 且 \(\|F\|_2=O(\sqrt b)\)。从全坐标中心化改为去标记中心化的差恰为
\((n-1)(F_r(0)-\bar F_{r,\mathrm{off}})(F(0)-\bar F_{\mathrm{off}})/n=O(1)\)。
这里各时段是完整前缀，\(\operatorname{Av}\mu\le1\) 和标记坐标的几何递推给标记激活均值 \(O(1)\)。另一方面，由矩形望远镜和 \(K\) 在中心化空间的等距性，\(\|P F_h\|_2=\|K F_h\|_2\le(1+2/h)\sqrt{M_b}\) 对 \(h=r,b\) 成立。因此
\[
 \boxed{1+[C]_+\asymp 1+M_b.}
\]
这复核了 \(E_b\ll1+[C]_+\)，并将结论加强到全前缀。推导无需使用长时平均 \(m\ge1/2\)。同一轨道上若把全程矩形窗口换成 \([a,b)\)、\(a=\lfloor\sqrt T\rfloor\)，需乘以 \((b-a)/b\)，再加的短段协方差为 \(O((a/b)\sqrt{Ta})=O(T^{1/4})\)。因此这两个矩形选择在同轨道上给同一个临界检验。旧记录中的正底板与这里的零体部底板是不同轨道。 [原延迟窗口与底板](../roadmaps/delayed-window-filtered-prefix-contact.md#an-equivalent-whole-prefix-energy-test-within-the-original-horizon)

## B 的附加标记项

写 \(\Delta=F(0)-2m\)。只保留混合接触的标记给
\[
 \Delta\le \langle D_\omega,KF\rangle+\frac{\langle X_\omega,x_b\rangle}{b}
       -2m(1-u)+\frac12 X_\omega(0)X(0).
\]
Jensen 给 \(X(0)^2\le(F(0)+2)\Delta\)。前两个内积乘 \(b\) 后由 \(O(1+[C]_+)\) 控制，负的平均亏损项可保留或划去。根部交叉用 Young 吸收半个 \(b\Delta\)，得 \(b\Delta\ll 1+[C]_++bX_\omega(0)^2\)。从标记递推对最后时刻求解，\(J_0=2(Kx_b)(0)+2bm/\sqrt n\ge0\)，因为 \(J_0=\sum_{t<b}\alpha_t\phi_t(0)+(2/\sqrt n)\sum_{t<b}(1-\alpha_t)\mu_t\)，\(\alpha_t=2^{t+1-b}\)。于是
\[
 S_b=b\Delta-J_0\le O(1+[C]_++bX_\omega(0)^2).
\]
\(bX_\omega(0)^2=o(\sqrt T)\) 也是 B 的必要后果。恒等式 \(x_t(0)^2=(\phi_t(0)-2)(\phi_t(0)+2)\) 和加权 Cauchy–Schwarz 给 \(b X_\omega(0)^2\ll\sum_{t<r}(\phi_t(0)-2)\le b\Delta\)，而 B 与 \(J_0=O(\log(2+T))\) 给 \(b\Delta=o(\sqrt T)\)。本段没有推出 B 对协方差小 \(o\) 的反向蕴含。 [R302 全程预算](../../research/gpt-independent-audit-302.md#b-full-horizon-signed-budget)

## 双高位与同扇区支付

取 \(M=2T^{1/4}\)，定义真实双高位集及候选支付
\[
 I_M=\{i\ne0:\sqrt n\min(F_r(i),F(i))>M\},\qquad
 W_M=\sum_{i\in I_M}F_r(i)F(i).
\]
非高位或单高位项总计至多 \((M/\sqrt n)(\|F_r\|_1+\|F\|_1)=O(M)\)，中心化常数成本 \(O(1)\)。所以 \(W_M=o(\sqrt T)\) 与 \([C]_+=o(\sqrt T)\) 等价，对任意非负 \(M=o(\sqrt T)\) 也有同一截断结论。B 的充分条件再加 \(bX_\omega(0)^2=o(\sqrt T)\)。

对于两个**无权**前缀 \(h=r,b\)，写 \(X_h=\operatorname{Av}_{t<h}x_t\)，\(A_h=(F_h-X_h)/2\)、\(U_h=(F_h+X_h)/2\) 及 \(d_h=x_h/h\)。全部异扇区接触为
\[
 \langle A_r,U_b\rangle+\langle U_r,A_b\rangle
 =2\bar\mu_r m+\langle d_r,KF\rangle+\langle X_r,d_b\rangle=O(1).
\]
每项逐坐标非负，故限制到 \(I_M\) 同样为 \(O(1)\)。待证量可写成
\[
 \sum_{i\in I_M}\bigl(A_r(i)A_b(i)+U_r(i)U_b(i)\bigr)=o(\sqrt T).
\]
令 \(P_\pm=(P\pm K)/2\)，望远镜给全行 \(P_+A_h=P_+d_h\)、\(P_-U_h=-P_-d_h\)，故泄漏范数为 \(O(T^{-1/2})\)。早行截断后的泄漏可由下面的单前缀估计支付。

续接会话给出的必要集中条件也成立。若沿某序列 \(W_M\ge\eta\sqrt T\)，其中 \(\eta>0\) 固定，则 \(O(M)=o(W_M)\)，所以 \(M_b\ll1+W_M\)，继而 \(\|F_r\|_2^2+\|F\|_2^2\ll W_M\)。扣除 \(O(1)\) 异扇区接触后，至少一组同扇区行在同一个 \(I_M\) 上的乘积和为 \(\gg W_M\)。Cauchy–Schwarz 迫使这两行分别在 \(I_M\) 上承载 \(\gg W_M\) 的平方质量，而各自全行平方质量仍为 \(O(W_M)\)。

## 单前缀等价与早行的截断泄漏

由 \(M_b\ll1+[C]_+\)、全坐标中心化的 \(O(1)\) 差和 \(\|PF_b\|_2\ll\sqrt{M_b}\)，有 \(M_b\ll1+\|PF_T\|_2\sqrt{M_b}\)。Young 吸收右侧半个 \(M_b\)。矩形望远镜给反向界，故
\[
  1+M_b\asymp 1+\|PF_T\|_2^2 .
\]
可用原双高位 \(D=I_M\) 或纯早窗 \(D'=\{i\ne0:\sqrt n F_T(i)>M\}\)。对 \(D\)，因为 \(F_b\ge F_T/4\)，集合外的非标记点有 \(F_T(i)\le4M/\sqrt n\)。对 \(D'\) 上界为 \(M/\sqrt n\)。用 \(\|F_T\|_1\le2\sqrt n\) 得两种截断的平方损失都是 \(O(1+M)\)，其中标记处的成本 \(F_T(0)^2=O(1)\)。再扣去至多 4 的常数模平方，得到
\[
\big|\,\|\mathbf1_D F_T\|_2^2-\|PF_T\|_2^2\,\big|=O(1+M)
\]
以及相同的 \(D'\) 式。当 \(M=o(\sqrt T)\) 时，两式都与 \(W_M=o(\sqrt T)\) 和 \(M_b=o(\sqrt T)\) 等价。

令 \(f_+=\mathbf1_D U_T\)、\(f_-=\mathbf1_D A_T\)，也允许把 \(D\) 换成 \(D'\)。被删的早行逐坐标介于零和 \(F_T\) 之间。用全行等式、投影收缩及删项平方界，得到
\[
 \|P_{-\sigma}f_\sigma\|_2^2
 \le 2\|x_T/T\|_2^2+2\|\mathbf1_{D^c}F_T\|_2^2
 =O(1+M).
\]
若沿某个真素数子序列 \(M_b\ge\eta\sqrt T\)，则截断后的 \(F_T\) 仍有 \(\Omega_\eta(\sqrt T)\) 的能量。因 \(f_++f_-=\mathbf1_D F_T\)，至少一行有 \(\Omega_\eta(\sqrt T)\) 能量。真实均值的中心化和非负性给 \(\|f_\sigma\|_1\le\|F_T\|_1/2\le\sqrt n\)。设 \(J=jj^*\)，精确恒等式为
\[
 \sigma\langle f_\sigma,Kf_\sigma\rangle
 =\|f_\sigma\|_2^2-\|J f_\sigma\|_2^2-2\|P_{-\sigma}f_\sigma\|_2^2 .
\]
因此上面的临界能量行满足 \(\sigma\langle f_\sigma,Kf_\sigma\rangle/\|f_\sigma\|_2^2\to1\)，所用消耗为 \(\|J f_\sigma\|_2^2\le1\) 及 \(O(1+M)\) 的扇区泄漏。入口 Jacobi 界又使有效支撑满足
\[
 (1-o(1))\,n/\sqrt q\ \le\
 \frac{\|f_\sigma\|_1^2}{\|f_\sigma\|_2^2}\
 \ll_\eta n/\sqrt T.
\]
全程行在单前缀判据中只用于定义可选的 \(D\)，也可直接使用 \(D'\)。保留的待证量为原真素数早行的临界能量排除。

一个精确的排除形式是对每个固定 \(\eta>0\) 给出 \(\epsilon_\eta>0\)，使得充分大真素数的实际截断行一旦 \(\|f_\sigma\|_2^2\ge\eta\sqrt T\)，就有 \(\|P_{-\sigma}f_\sigma\|_2^2\ge\epsilon_\eta\|f_\sigma\|_2^2\)。与上述泄漏上界结合，这与原早行小 \(o\) 属于同一个义务。R299 的有限压缩证书针对另一组终端接收点，既有正底板证书针对该轨道的共同支撑。要使用这些方法，仍需得到针对当前真实早行或其实际高位集的真素数估计。 [R299 限定接收集](../../research/gpt-independent-audit-299.md) · [正底板的有限支撑证书](../roadmaps/delayed-window-support-gap-certificates.md)

## 真平方阶的定位

在 \(q=s^2\) 的普通侧，\(J\) 为子域乘法群的物理零化子，\(|J|=(s+1)/2\)。令 \(d=1-|J|/\sqrt n\)。子域投影与每个前缀的 \(\operatorname{Av}\mu\le1\) 给
\[
 \sum_{i\in J}x_h(i)\ \ge\ d h-\tfrac12\sum_{t<h}x_t(0).
\]
这里用标记处 \((\phi_t(0)-x_t(0))/2\ge1-x_t(0)/2\)，保留原带符号深度。对 \(1\le h\le r\) 求和，下界为 \(\tfrac12 r(r+1)(d-X_\omega(0)/2)\)。当 \(|X_\omega(0)|\le1/8\) 时，移除最后状态的归一化成本至多 \(\sqrt{2r|J|}/r=o(r)\)，去标记激活成本 \(O(1)\)，故 \(\sum_{i\in J\setminus\{0\}}F_r(i)\gg r\)。由于 \(F\ge F_r/4\)，梳上 \(F_r(i)>4M/\sqrt n\) 的点进入 \(I_M\)。其余梳点最多损失 \(O(M)=o(r)\) 的质量。Cauchy–Schwarz 给保留梳上的 \(W_M\gg r^2/|J|\asymp\sqrt T\)。当 \(|X_\omega(0)|>1/8\) 时，三角标记平方本身为 \(\Omega(T)\)。反侧由状态翻号继承两个分支。该证明给出平方阶**联合**判据的反例，且在小标记分支定位到真实子域梳。 [平方阶梳投影](../../research/gpt-independent-audit-302.md#conditional-energy-transfer-and-square-controls)

## 有限复放与派工判断

以下均为 binary64。普通侧和反侧各自从零更新。六个原对照及两个小阶控制的带符号端点恒等式最大绝对残差低于 \(9\times10^{-13}\)，过滤恒等式低于 \(2\times10^{-16}\)。

| 域 | \(C/\sqrt T\) | \(W_M/\sqrt T\) | 保留点数 | 梳内 \(W_M/\sqrt T\) |
|---|---:|---:|---:|---:|
| \(10009\) | .241286827 | .030452675 | 28 | — |
| \(103^2\) | .343008320 | .218151241 | 74 | .191120422 |
| \(100049\) | .214988199 | .025617720 | 250 | — |
| \(317^2\) | .321864020 | .185633034 | 354 | .166242932 |
| \(1032193\) | .162011759 | .003649625 | 402 | — |
| \(1009^2\) | .277256995 | .143343689 | 798 | .140629158 |

三对的 \(bX_\omega(0)^2/\sqrt T<.0021\)。

用原双高位 \(D\)，逐例取能量较大的扇区。下表复放的相对泄漏为 \(\|P_{-\sigma}f\|_2^2/\|f\|_2^2\)。脚本对 \(D'\) 也逐侧检查了删项预算和二次型恒等式。反侧在每个掩码上严格交换两组扇区读数。空掩码的相对泄漏未定义。

| 域 | \(\|f\|_2^2/\sqrt T\) | 相对泄漏 |
|---|---:|---:|
| \(10009\) | .01527 | .4622 |
| \(103^2\) | .07430 | .1227 |
| \(100049\) | .01502 | .4659 |
| \(317^2\) | .05695 | .06448 |
| \(1032193\) | .001840 | .4923 |
| \(1009^2\) | .040025 | .01556 |

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B coordination/drafts/round-302-triangular-covariance-check.py
~~~

保留为同一协方差路线的侧估候选。真实早窗截断的泄漏已付，剩余义务是排除临界能量的非负早行。若排除成立，得到整段最大能量的小 \(o\) 及第一关的能量充分条件。若某真素数序列的归一化早窗能量有正上极限，整段最大能量的小 \(o\) 失败，终端能量和原第一关仍需各自判断。三对数值区分提供有限诊断。两个截断的等价以及两侧的符号互换把这些检验归到同一候选。现有记录尚无可独立支付的素数特有估计，R302 协调保持 hold。 [复放脚本](round-302-triangular-covariance-check.py) · [协调记录](../round-302.json)

## 单早窗高位一阶质量

第 43 代协调复核，沿用同一零起点冷轨道、计数范数和完整软标记。对整数 \(4\le h\le b\) 及阈值 \(m\ge0\)，取无权均值 \(F_h=h^{-1}\sum_{t<h}\phi_t\)、\(X_h=h^{-1}\sum_{t<h}x_t\)，并令 \(D=\{i\ne0:\sqrt n F_h(i)>m\}\)、\(H=\sum_{i\in D}F_h(i)\)。这里 \(m\) 是截断阈值。则
\[
 M_b\ll\lceil b/h\rceil^2\bigl(1+m+n^{-1/2}H^2\bigr).
\]

取 \(r=\lfloor h/4\rfloor\)，有 \(4r\le h\le7r\)。把三角—矩形恒等式的长窗换成 \(h\)，仍有 \(\kappa\widetilde C\ge (1-r/h)Y\)、\(Y\ge M_r/8\) 及 \(M_h\le49M_r\)。过滤改变量为 \(O(1)\)，因为 \(\|PH_r\|_2/r\le\sqrt{2/r}\)、\(\|PF_h\|_2=O(\sqrt h)\)。每个完整前缀满足 \(\|F_h\|_1\le2\sqrt n\)。将几何递推在标记处求绝对值再平均，入口界 \(\max_{ij}|K_{ij}|\le\sqrt q/n\) 给 \(F_h(0)\le2+(\sqrt q/n)\|F_h\|_1=O(1)\)，故去标记中心化的改变量也是 \(O(1)\)。由矩形望远镜有 \(\|PF_r\|_2\le(1+2/r)\sqrt{M_h}\)，从而 \(M_h\ll1+\sqrt{M_h}\|PF_h\|_2\)。用 Young 不等式吸收后得到 \(M_h\ll1+\|PF_h\|_2^2\)。

真实截断的删项平方和至多 \(F_h(0)^2+(m/\sqrt n)\|F_h\|_1=O(1+m)\)。令 \(f_\sigma=\mathbf1_D(F_h+\sigma X_h)/2\)。截断前的逆扇区范数至多 \(\|x_h/h\|_2\)，所以截断后的逆扇区平方为 \(O(1+m)\)。常数模平方至多 1，由非负性和 \(\|f_\sigma\|_1\le\|F_h\|_1/2\) 得出。因此
\[
 \|f_\sigma\|_2^2
 =\sigma\langle f_\sigma,Kf_\sigma\rangle+O(1+m)
 \le (\sqrt q/n)\|f_\sigma\|_1^2+O(1+m).
\]
两行非负且一阶质量和为 \(H\)，所以 \(\|PF_h\|_2^2\le 2\sum_\sigma\|f_\sigma\|_2^2+O(1+m)\ll 1+m+n^{-1/2}H^2\)。非扩张性将每一时刻分成至多 \(\lceil b/h\rceil\) 段，每段范数增量至多 \(\sqrt{M_h}\)，给出首式。

首式也成立于更小的软超额质量 \(H_{\mathrm{soft}}=\sum_{i\ne0}(F_h(i)-m/\sqrt n)_+\)。把两条全行 \((F_h+\sigma X_h)/2\) 乘同一个比例 \((1-m/(\sqrt n F_h))_+\)，在 \(F_h=0\) 和标记处取零。两行之和 \(g\) 在非标记处等于 \((F_h-m/\sqrt n)_+\)。删项总行 \(F_h-g\) 非负，在非标记处逐点等于 \(\min(F_h,m/\sqrt n)\)，故其平方和仍为 \(O(1+m)\)，任一删去的扇区行也服从此界。于是泄漏与二次型估计照旧，用 \(\|PF_h\|_2^2\le2\|g\|_2^2+2\|F_h-g\|_2^2\) 得到以 \(H_{\mathrm{soft}}\) 替换 \(H\) 的同一上界。

取 \(h=\lceil T^{3/4}L\rceil\)、\(L\to\infty\)、\(L=o(T^{1/4})\) 和 \(m=o(L^2)\)。因 \(\sqrt n\asymp T^{3/2}\)，
\[
 \frac{M_b}{\sqrt T}\ll \frac{1+m}{L^2}+(H/h)^2.
\]
右侧也可用 \((H_{\mathrm{soft}}/h)^2\)。真素数上，对于这组 \(h,m\)，证明 \(H_{\mathrm{soft}}=o(h)\) 就足以得到整段能量小 \(o(\sqrt T)\)，因而支付第一关的能量充分条件。该一阶估计仍待证明。相同阈值下 \(H_{\mathrm{soft}}\le H\)，故软超额条件弱于硬高位条件。两者都是原等价二阶判据的充分条件，反向蕴含尚无证明。

在 \(q=s^2\) 的普通侧，把子域梳 \(J\) 的原投影不等式对 \(1\le u\le h\) 求和。若 \(h\) 步三角均值的绝对标记 \(|X_{\omega,h}(0)|\le1/8\)，则 \(1-|J|/\sqrt n-X_{\omega,h}(0)/2\) 有一致的正下界。改成 \([0,h)\) 的状态均值损失至多 \(\sqrt{2|J|/h}=o(h)\)。由 \(F_h\ge X_h\)，再去掉标记并做硬截断或软扣除，梳上总损失至多 \(F_h(0)+m|J|/\sqrt n=O(1+m)=o(h)\)，故 \(H\ge H_{\mathrm{soft}}\gg h\)。反侧由 \(K\mapsto-K\) 保持 \(F_h\) 并翻转状态。大标记分支只给出三角标记下界，尚无该分支的 \(H\) 或 \(H_{\mathrm{soft}}\) 下界。

用上节相同的域符号与 FFT 更新，从零步独立复放两侧到 \(h\)。取 \(L=\tfrac12\log(2+T)\) 时，以下为 binary64 结果，状态逐步翻号时 \(H\) 保持相同。

| 域 | \(h\) | \(H/h\)，\(m=2L^{3/2}\) | \(H_{\mathrm{soft}}/h\)，\(m=2L^{3/2}\) | \(H/h\)，\(m=2L\) | \(\lvert X_{\omega,h}(0)\rvert\) |
|---|---:|---:|---:|---:|---:|
| \(10009\) | 14 | .22525449 | .01793466 | 1.30323258 | .00834967 |
| \(103^2\) | 14 | .41350590 | .06110600 | 1.37773331 | .00889260 |
| \(100049\) | 28 | .10788937 | .00654422 | 1.75177088 | .00216349 |
| \(317^2\) | 28 | .31045257 | .08134570 | 1.74405481 | .00011883 |
| \(1032193\) | 60 | .00685274 | .00014797 | 1.33795512 | .00168740 |
| \(1009^2\) | 59 | .18159892 | .09426832 | 1.46993944 | .00443509 |

续接会话报告第四对 binary64 复放正常结束，使用同一 \(L\) 和 \(m=2L^{3/2}\)。普通侧的读数如下。软超额栏为根据补充数据算出的诊断界，精度以所列近似为限。

| 域 | \(T\) | \(h\) | 保留点数 | \(H/h\) | \(X_{\omega,h}(0)\) | \(H_{\mathrm{soft}}/h\) |
|---|---:|---:|---:|---:|---:|---:|
| \(10000121\) | 171 | 122 | 2 | .0000620371 | −.00031473 | 上界约 .0000620371 |
| \(3167^2\) | 172 | 123 | 1591 | .15940296 | +.00335755 | 下界约 .11154048 |

平方阶硬高位质量中，子域梳贡献约 \(.15915979h\)。至多对 1583 个非标记梳点各扣 \(m/\sqrt n\)，归一化后扣约 .04761930。素数上直接用 \(H_{\mathrm{soft}}\le H\)。这些 binary64 读数未做区间核证。

\(m=2L\) 时两类读数重叠，\(m=2L^{3/2}\) 时已有四对的硬高位读数各自分开，软超额也如此。有限读数用于筛选阈值。当前没有支付真素数一阶质量的独立算术机制，R302 维持 hold。 [协调记录](../round-302.json)

## 早窗高位计数

令 \(Z_i=\sqrt n F_h(i)\)（\(i\ne0\)）、\(N(z)=\#\{i\ne0:Z_i>z\}\) 及 \(Q_m=\sup_{z\ge m}z^2N(z)/n\)。由 \(\sum_{i\ne0}Z_i\le2n\)，有 \(Z_i\le2n\)，且低位 \(Z_i\le m\) 的平方成本至多 \(2m\)。对 \(m\ge1\)，按层积分给出
\[
 \frac1n\sum_{Z_i>m}Z_i^2
 =\frac{m^2N(m)}n+\frac2n\int_m^\infty zN(z)\,dz
 \ll Q_m\log(2+n).
\]
计入标记处的 \(O(1)\) 成本，再用 \(M_h\ll1+\|PF_h\|_2^2\) 和非扩张分段，对前节的 \(h=\lceil T^{3/4}L\rceil\) 得
\[
 \frac{M_b}{\sqrt T}\ll\frac{1+m+Q_m\log(2+n)}{L^2}.
\]
在 \(L=\tfrac12\log(2+T)\)、\(m=2L^{3/2}\) 下，真素数上 \(Q_m=o(\log n)\) 足以支付第一关的能量充分条件。该素数计数估计仍待证明。

对任意非标记接收集 \(S\)，令 \(H_{\mathrm{soft}}(S)=\sum_{i\in S}(F_h(i)-m/\sqrt n)_+\)。其层计数至多为 \(\min(|S|,nQ_m/z^2)\)，所以
\[
 \sqrt n H_{\mathrm{soft}}(S)
 =\int_m^\infty\#\{i\in S:Z_i>z\}\,dz
 \le 2\sqrt{|S|nQ_m}.
\]
在平方阶的小绝对三角标记分支，取 \(S=J\setminus\{0\}\)。前节的真实梳投影给 \(H_{\mathrm{soft}}(S)\gg h\)，故 \(Q_m\gg h^2/|J|\asymp L^2\)。两侧由 \(x\mapsto-x\) 共享此结论。大标记分支仍缺这一计数下界。

仅凭固定阶矩的界无法保证原软超额条件。对不受轨道约束的数组，取 \(\lfloor n^{7/8}\rfloor\) 个位置为 \(Z_i=2m\)，其余取趋于 2 的同一个值，使非标记坐标均值为 2。在这组对数阈值下，每个固定 \(s>0\) 的归一化 \(s\) 阶矩趋于 \(2^s\)，而 \(H_{\mathrm{soft}}/h\asymp n^{1/8}m/L\to\infty\)。这个例子检验的是从矩界转到软超额的推断。真实轨道若有有界归一化二阶矩，连同标记成本可直接经 \(M_h\ll1+\|PF_h\|_2^2\) 控制全程能量。

加上非负性和真实素数 \(K\) 的静态单扇区纯度，仍无法由固定阶矩推出 \(H_{\mathrm{soft}}=o(h)\)。取 \(\delta=n^{-1/8}\)，让 \(\beta\) 的坐标独立服从 Bernoulli\((\delta)\)，记 \(B=\|\beta\|_1\)。因 \(K\mathbf1=0\)，每行 \((K\beta)_i\) 是中心化独立和，方差至多 \(\delta\)，且单项绝对值 \(O(n^{-1/2})\)。对阈值 \(C\sqrt{\delta\log n}\) 用 Bernstein 不等式及并集界，取足够大的常数 \(C\)，可同时得到 \(\|K\beta\|_\infty=O(\sqrt{\delta\log n})\) 和 \(B\sim n\delta\)。固定这样的样本，对任一 \(\sigma=\pm1\) 令
\[
 Z=\mathbf1+4mP_\sigma\beta
   =\mathbf1+2m(\beta-(B/n)\mathbf1+\sigma K\beta).
\]
全行均值恰为 1，且 \(P_{-\sigma}(Z/\sqrt n)=0\)。由于 \(m\sqrt{\delta\log n}=o(1)\)，在 \(\beta_i=0,1\) 的位置分别有 \(Z_i=1+o(1)\)、\(Z_i=1+2m+o(1)\)，误差一致。于是 \(Z\ge0\)，每个固定正阶矩趋于 1。去标记后，仍有 \(\asymp n\delta\) 个高位点，所以 \(H_{\mathrm{soft}}/h\asymp m n^{3/8}/h\to\infty\)，而 \(Q_m=O(m^2\delta)=o(1)\)。扇区等式针对删除标记前的全行。该构造属于静态非轨道数组，真素数轨道的计数判据仍适用。

为检验临界阶子群对有限分离的影响，对每个平方阶 \(q=r^2\) 取 \(d=(r+1)/2\)。枚举 \(p=2de+1\equiv1\pmod4\) 的真素数，通常取 \(|e/(r-1)-1|\le3\%\)，按阶为 \(e\) 的子群 \(G_e\) 上 \(\left|\sum_{x\in G_e}\chi_p(1-x)\right|/e\) 选最大者。\(r=103\) 在 ±3% 内无合格素数，回退到 ±10% 后选出 \(e=98\)，相对 \(r-1=102\) 的偏差约为 −3.92%。整数复核中四组分别有 1、1、5、38 个合格素数，各自唯一取到最大值。

按同一个 \(h,m\) 公式做 binary64 复放，\(h\) 由各域的 \(T\) 决定。对保留高度从小到大排序，用每个高度的左极限计数计算 \(Q_m\) 的上确界。

| \(p\) | \(d\) | \(e\) | 子群符号均值（精确） | \(H_{\mathrm{soft}}/h\) | 素数 \(Q_m\) | 配对平方阶 \(Q_m\) |
|---:|---:|---:|---:|---:|---:|---:|
| 10193 | 52 | 98 | \(+33/98\) | .01685258 | .14281618 | .24959863 |
| 102397 | 159 | 322 | \(−5/322\) | .00412537 | .05396212 | .14278845 |
| 1032221 | 505 | 1022 | \(+107/1022\) | .000171861 | .00234162 | .14148659 |
| 9966529 | 1584 | 3146 | \(−171/3146\) | .00000433194 | .00003151893 | 下界约 .02972585 |

最后一个素数有两个保留点，\(Z_{\max}\simeq8.86192\)，两点均在标记所在陪集外。其 \(Q_m\) 可用 \(2Z_{\max}^2/n\) 上界。最后一个平方阶 \(3167^2\) 的下界由已有梳内软超额 \(.11154048h\) 代入 \(Q_m\ge H_{\mathrm{soft}}(S)^2/(4|S|)\) 得出。两侧状态翻号使 \(F_h\) 和全部计数相同。这四个子群对照保留了有限区分，数值未做区间核证。当前尚无真素数计数估计，R302 维持 hold。 [协调记录](../round-302.json)

### 带符号时间平均

取 \(X=X_h,\ F=F_h,\ d=x_h/h,\ \mu=h^{-1}\sum_{t<h}\mu_t\)。由 \(KF=X+2d\)、\(\|KF\|_2^2=\|PF\|_2^2\) 和 \((I-P)F=2\mu j\)，得到非标记异号平方成本
\[
 B_{\mathrm{off}}:=\sum_{i\ne0}(F_i^2-X_i^2)
 =4\mu^2+4\langle X,d\rangle+4\|d\|_2^2-(F_0^2-X_0^2).
\]
逐点 \(e_i:=F_i-|X_i|\ge0\)。标记处由 \(\phi_t(0)=\sqrt{4+x_t(0)^2}\) 的凸性得 \(F_0^2-X_0^2\ge4\)，完整前缀给 \(\mu\le1\)。所以
\[
 0\le B_{\mathrm{off}}\le 4M_h/h+4M_h/h^2,\qquad
 \|e_{\mathrm{off}}\|_2^2\le B_{\mathrm{off}}.
\]
取 \(s_i=\operatorname{sign}(X_i)\)，在零值处任选 \(\pm1\)。因 \(e_i=h^{-1}\sum_{t<h}2|x_t(i)|\mathbf1_{s_ix_t(i)<0}\)，并且 \(F_ie_i\le(F_i+|X_i|)e_i\)，故该预算也控制 \(\sum_{i\ne0}F_ie_i\)。

以 \(Q_u(X)\) 表示对非标记 \(\sqrt n|X_i|\) 应用阈值为 \(u\) 的同一弱平方计数。对 \(z\ge m\)，若 \(\sqrt n F_i>z\) 且 \(\sqrt n|X_i|\le z/2\)，该点在 \(B_{\mathrm{off}}\) 中贡献至少 \(3z^2/(4n)\)。其余达标点由 \(\sqrt n|X_i|\) 的 \(z/2\) 层计数覆盖。因此
\[
 Q_m(X)\le Q_m(F)\le4Q_{m/2}(X)+\tfrac43 B_{\mathrm{off}} .
\]
由 \(M_h\le2h\) 可知 \(B_{\mathrm{off}}=O(1)\)。故在前节的对数门槛下，对真实带符号均值证明 \(Q_{m/2}(X)=o(\log n)\) 足以获得同一个全程能量上界。这里上界使用减半阈值，同阈值的直接比较为 \(Q_m(X)\le Q_m(F)\)。

令 \(E_\sigma=\{i\ne0:s_i=\sigma\}\)、\(V_\sigma=(F+\sigma X)/2\)、\(G_\sigma=F\mathbf1_{E_\sigma}+V_\sigma(0)e_0\)。两条 \(G_\sigma\) 在非标记处支撑不交，且 \(2\|G_\sigma-V_\sigma\|_2=\|e_{\mathrm{off}}\|_2\)。由 \(P_{-\sigma}V_\sigma=-\sigma P_{-\sigma}d\) 得
\[
 \|P_{-\sigma}G_\sigma\|_2\le \|d\|_2+\tfrac12\sqrt{B_{\mathrm{off}}}
 \ll \sqrt{M_h/h}.
\]
将 \(2P_{-\sigma}G_\sigma=(P-\sigma K)G_\sigma\) 限制到 \(E_{-\sigma}\)，记 \(\bar G_\sigma=n^{-1}\sum_iG_\sigma(i)\)，得到带符号外部方程
\[
 \left\|K_{E_{-\sigma},E_\sigma}F_{E_\sigma}
 +V_\sigma(0)(Ke_0)_{E_{-\sigma}}
 +\sigma\bar G_\sigma\,\mathbf1_{E_{-\sigma}}\right\|_2
 \ll \sqrt{M_h/h}.
\]
全行形式可直接由望远镜核对。令 \(D=\operatorname{diag}(s_i)\)，则 \((I-DK)F-(F_0-|X_0|)e_0=\mathbf1_{\{i\ne0\}}e-2Dd\)，其范数也为 \(O(\sqrt{M_h/h})\)。两侧翻号时，在 \(X_i=0\) 处也取相反的符号，便可交换两条 \(G_\sigma\)。这些式子保留实际均值的符号、局部深度和标记项。真素数上的排除估计仍待证明。

按前节 \(h,m\) 复放最小三对临界阶素数与平方阶的两侧，六个域的 \(Q_m(F)\) 和 \(Q_m(X)\) 在本次 binary64 计算中逐值相同。带标记的 \(B_{\mathrm{off}}\) 恒等式最大绝对残差低于 \(2\times10^{-15}\)。\(hB_{\mathrm{off}}/M_h\) 为 .0348–.1956，标记已扣的全行残差平方乘 \(h/M_h\) 为 .1130–.2964。数值与归约归入原高位计数候选，R302 维持 hold。 [协调记录](../round-302.json)

### 平方阶的慢增长窗

R197 的定步结论适用于平方阶。在固定正底板 \(\tau/n\) 和固定步数 \(t\) 下，从零启动的平均迭代标记趋于零。正底板与零底板保留相同的软标记，在非标记坐标上激活之差至多 \(2\sqrt{\tau/n}\)，故两个单步映射在同一输入处的计数范数差至多 \(\sqrt\tau\)。由非扩张性，\(\|x_t^\tau-x_t^0\|_2\le t\sqrt\tau\)。先令 \(q\to\infty\)，再令 \(\tau\downarrow0\)，得到每个固定 \(t\) 的零底板标记趋于零。对角选取整数 \(s=s(q)\to\infty\)、\(s\le T^{1/4}\)，使 \(\max_{t<s}|x_t(0)|=o(1)\)。 [R197 独审](../../research/native-claude-review-iteration-parity-197.md#verdict)

取 \(h=\lceil T^{3/4}L\rceil\)，其中 \(L\to\infty\) 且 \(L=o(\sqrt{s(q)})\)，也允许任意固定 \(L\ge1\)。若沿一列平方阶有 \(M_h=O(L^2)\)，记 \(a_t=\operatorname{arsinh}(x_t(0)/2)\)、\(\bar a=h^{-1}\sum_{t<h}a_t\)。上节恒等式、\(B_{\mathrm{off}}\ge0\) 和 \(\mu\le1\) 给出
\[
 \Delta_{\mathrm{mark}}:=\tfrac14(F_h(0)^2-X_h(0)^2)-1
 =\frac1{h^2}\sum_{t,u<h}\bigl(\cosh(a_t-a_u)-1\bigr)
 \le M_h/h+M_h/h^2 .
\]
于是 \(\operatorname{Var}(a)\le\Delta_{\mathrm{mark}}\)，且由凸性 \(\operatorname{Av}_{t<h}(\cosh(a_t-\bar a)-1)\le\Delta_{\mathrm{mark}}\)。对最初 \(s\) 步取平均，再用 Cauchy–Schwarz，得
\[
 |\bar a|\le\max_{t<s}|a_t|+\sqrt{h\operatorname{Var}(a)/s}
 \le o(1)+O(L/\sqrt s)=o(1).
\]
同时 \(\Delta_{\mathrm{mark}}=O(L^2/h)=o(1)\)。由 \(\sinh^2 u=(\cosh u-1)(\cosh u+1)\) 和 Cauchy–Schwarz，\(\operatorname{Av}|\sinh(a_t-\bar a)|\le\sqrt{\Delta_{\mathrm{mark}}(2+\Delta_{\mathrm{mark}})}\)。再用双曲加法公式得 \(\operatorname{Av}_{t<h}|x_t(0)|=o(1)\)。三角权至多 \(2/h\)，因此 \(|X_{\omega,h}(0)|=o(1)\)。

在这些自选慢窗上，取增长 \(L\) 时的 \(m=o(L^2)\) 或固定 \(L\) 时的固定阈值 \(m\ge0\)，则平方阶两侧都有
\[
 \liminf_{q\to\infty}H_{\mathrm{soft}}/h>0,\qquad
 \liminf_{q\to\infty}M_h/L^2>0,\qquad
 Q_m\log(2+n)/L^2\longrightarrow\infty .
\]
若沿子列 \(H_{\mathrm{soft}}/h\to0\)，一阶质量上界 \(M_h\ll1+m+n^{-1/2}H_{\mathrm{soft}}^2\) 给 \(M_h=O(L^2)\)。于是标记小，真实子域梳上的 \(H_{\mathrm{soft}}(J\setminus\{0\})\gg h\)，与该子列矛盾。若 \(M_h/L^2\to0\)，同样由小标记在梳上得 \(\sum_{i\in J\setminus\{0\}}F_h(i)\gg h\)。中心化在梳上的一阶扣除至多 \(2|J|/\sqrt n=O(1)\)，故 \(\|PF_h\|_2^2\gg h^2/|J|\asymp L^2\)。矩形望远镜给 \(\|PF_h\|_2^2\ll M_h\)，再次矛盾。

若沿子列 \(Q_m\log(2+n)/L^2\) 有界，计数上界给 \(M_h=O(L^2)\)。当 \(m<1\) 时，对能量上界使用阈值 1 及 \(Q_1\le Q_m\)。小标记分支的梳上软超额结合层积分给 \(Q_m\gg h^2/|J|\asymp L^2\)，与该子列有界矛盾。两侧共享这些结论，因为 \(K\mapsto-K\) 保持 \(F_h\) 并翻转状态。适用尺度由对角起步段给定，原 \(L=\tfrac12\log(2+T)\) 窗和无条件整段下界 \(M_b\gtrsim\sqrt T\) 尚待处理。R302 的真素数计数问题仍开放。

### 真实符号掩码的低谱质量

固定 \(\sigma\)，取上节带符号时间平均的非标记掩码 \(S=E_\sigma\)，记坐标嵌入为 \(E\)。令 \(g=E^*F_h\)、\(c=V_\sigma(0)\)、\(A=P_{-\sigma}\)，则 \(G_\sigma=Eg+ce_0\)。在 \(S\) 上有精确方程
\[
 B=2E^*AE=E^*(I-\sigma K-jj^*)E,\quad
 w=-2E^*Ae_0,\quad r=2E^*AG_\sigma,\quad Bg=cw+r .
\]
令 \(U=\sqrt2 AE\)，则 \(B=U^*U\)、\(w=-\sqrt2 U^*Ae_0\)、\(r=\sqrt2 U^*AG_\sigma\)。由 \(\operatorname{Ran}U^*=\operatorname{Ran}B\) 和 \(\|B^{\dagger/2}U^*\|\le1\)，两项均在 \(\operatorname{Ran}B\)，且
\[
 \|B^{\dagger/2}w\|_2\le\sqrt2\|Ae_0\|_2,\qquad
 \|B^{\dagger/2}r\|_2\le\sqrt2\|AG_\sigma\|_2 .
\]
对 \(\gamma>0\)，
\[
 g=c(B+\gamma I)^{-1}w+\gamma(B+\gamma I)^{-1}g+(B+\gamma I)^{-1}r .
\]
谱乘子 \(\sqrt\lambda/(\lambda+\gamma)\) 至多 \(1/(2\sqrt\gamma)\)，故末项范数至多 \(\|AG_\sigma\|_2/\sqrt{2\gamma}\)。取 \(\gamma=C/h\)，前节的 \(\|AG_\sigma\|_2^2=O(M_h/h)\) 将两块掩码的误差平方和控制在 \(O(M_h/C)\)。用 \(1+M_h\asymp1+\|F_h\|_2^2\)、两块掩码覆盖非标记点及 \(F_h(0)=O(1)\)，可选足够大的固定 \(C\) 吸收此项，留下标记列响应与真实低谱滤波。

在原早窗 \(h=\lceil T^{3/4}L\rceil\)、\(L=\tfrac12\log(2+T)\) 取 \(\gamma=1/L\)。由于 \(c=O(1)\) 且 \(M_h\le2h\)，标记列响应和余项范数均为 \(O(\sqrt L)\)。因此 \(M_h=o(L^2)\) 等价于两块掩码的 \(\|\gamma(B+\gamma I)^{-1}g\|_2^2\) 之和为 \(o(L^2)\)。又由 \(\|B^{1/2}g\|_2=\|B^{\dagger/2}(cw+r)\|_2=O(1)\)，谱值 \(\lambda\ge u>0\) 上的平方质量为 \(O(1/u)\)。故可改用 \([0,1/L)\) 或 \([0,\log(L)/L^2)\) 的谱投影，互补平方质量分别为 \(O(L)\) 和 \(O(L^2/\log L)\)。这里所需的是实际 \(g\) 与低谱空间的重叠。旧绝对高度侧估使用延迟窗的高度集，本式压缩到早窗的真实符号集。 [延迟窗的低谱公式](../roadmaps/delayed-window-absolute-height-observation.md#how-the-actual-low-modes-are-excited)

零起点还给出核上的驱动式。令 \(e_{t,S}=(|x_t|-\sigma x_t)|_S\)，无权均值为 \(e_S\)。权 \(\omega_t=2(h-1-t)/(h(h-1))\)（\(0\le t<h\)）给出加权均值 \(F_\omega,(e_\omega)_S\)，并记 \(\mu_\omega=\langle j,F_\omega\rangle/2\)。由 \(X_h=\tfrac{h-1}{2}\sum_{t<h}\omega_t(x_{t+1}-x_t)\)、\(\sigma K=I-jj^*-2A\) 以及 \(g=\sigma X_h|_S+e_S\)，得精确式
\[
 g=e_S+\frac{h-1}{2}\left(\frac{(e_\omega)_S}{2}-\mu_\omega j_S-E^*AF_\omega\right).
\]
核投影 \(\Pi_0\) 满足 \(\Pi_0 E^*A=0\)，所以核上的驱动是无权及三角换号项和带符号的常数扣款。对 \([0,\eta/h^2]\) 的谱投影 \(\Pi\)，有 \(\|\Pi E^*A\|\le\sqrt{\eta/(2h^2)}\)，省去末项的误差为 \(O(\sqrt\eta\,\|F_\omega\|_2)=O(\sqrt{\eta(1+M_h)})\)。

#### 有限复放和真核

对前三对临界阶素数和平方阶，选择物理高位平方质量较大的扇区，沿用 \(m=2L^{3/2}\)。表中三项是上面正则逆分解的各行在物理高位 \(\sqrt nF_h>m\) 上与 \(g\) 的内积，除以同一高位平方质量。用 binary64 共轭梯度复放，\(\mathrm{rtol}=10^{-10}\)。两侧翻号交换扇区。

| 域 | 普通侧扇区 | 标记响应，\(\gamma=1/h\) | 低谱滤波，\(\gamma=1/h\) | 余项，\(\gamma=1/h\) | 低谱滤波，\(\gamma=8/h\) |
|---:|:---:|---:|---:|---:|---:|
| \(10193\) | \(−\) | .810943 | .304271 | −.115214 | |
| \(103^2\) | \(+\) | .666261 | .438942 | −.105203 | .736642 |
| \(102397\) | \(+\) | .835389 | .225330 | −.060720 | |
| \(317^2\) | \(+\) | .470975 | .571314 | −.042289 | .750708 |
| \(1032221\) | \(−\) | .832131 | .203281 | −.035411 | |
| \(1009^2\) | \(+\) | .254574 | .757852 | −.012426 | .824814 |

在 \(p=10193,\ h=14\) 的普通侧取 \(\sigma=-1\)。320 位 Arb 从零更新并核定所有非标记符号，得到 \(\min_{i\ne0}|X_h(i)|>1.43\times10^{-5}\)。负掩码有 2565 个坐标和 1283 个反演轨道。\(P_+\) 在全空间的秩为 2547，在偶空间的秩为 1274。由 \(B=2E^*AE\) 得全核至少 18 维、偶核至少 9 维，故整个实际掩码可有精确零特征值。标记列 \(w\) 与该核正交。

在 \(p=149,\ n=74,\ T=5,\ h=4\) 的普通侧也取 \(\sigma=-1\)。以原根 2 的平方 4 排列坐标。256 位 Arb 得 \(\min_{i\ne0}|X_h(i)|>.0217\)。负掩码的偶代表为 \((2,3,4,5,7,8,9,12,15,16,18,22,23,24,28,33,34,36,37)\)，错扇区偶频率为 \((3,5,7,8,11,12,14,15,17,21,22,23,26,27,28,30,35,36)\)。将代表 12 的未归一化分量设为 1，用列顺序 \((5,16,3,34,7,4,24,33,15,36,23,8,28,9,37,18,2,22)\) 解球线性系统，行由错扇区频率 \(\kappa\) 索引，条目为 \(m_i\cos(2\pi\kappa i/74)\)，\(m_i=2\)（\(i<37\)）且 \(m_{37}=1\)。行列式的区间排除零。归一化后的偶向量 \(u\) 满足 \(P_+Eu=0\)。用真实 \(g\) 得
\[
 \langle u,g\rangle=-.020998826651183666409188672521\ldots,\qquad
 |\langle u,g\rangle|>.0209988 .
\]
在这个掩码上，三次非初始状态的坐标均严格为负，零起点也给零换号项。核上无权和三角换号项遂都为零，常数项 \(-\tfrac{h-1}{2}\mu_\omega\langle u,j_S\rangle\) 给出全部核分量。标记列与此方向严格正交。该有限例排除了真实早窗行恒与零模正交的断言，也排除了普遍由标记列单独支付零模。真素数上的渐近低谱重叠估计仍开放，R302 维持 hold。 [协调记录](../round-302.json)

#### 固定真实掩码上的时间源分解

沿用 \(S=E_\sigma\)、嵌入 \(E\) 与 \(A=P_{-\sigma}\)，本节以 \(H=E^*AE=B/2\) 作谱归一。令 \(y_t=\sigma x_t\)、\(p_t=(\phi_t+y_t)/2\)、\(u_t=E^*y_t\)、\(c_t=p_t(0)\)，写 \(p_t=Eu_t+c_t e_0+\ell_t\)。在 \(S\) 上 \(\ell_t=(\phi_t-y_t)/2\)，在其余非标记点上 \(\ell_t=(\phi_t+y_t)/2\)，标记处为零。故 \(\ell_t\ge0\)，其无权均值为 \(e_{\mathrm{off}}/2\)。设
\[
 v_t=E^*Ay_t,\qquad d_t=E^*\ell_t-\mu_t j_S,\qquad
 s_t=E^*A(c_t e_0+\ell_t).
\]
因 \(y_t\) 中心化，\(y_{t+1}=Ay_t+(I-jj^*-2A)p_t\)，且 \(A\sigma K=-A\)。限制到 \(S\) 给出精确双状态递推
\[
 u_{t+1}=(I-2H)u_t+v_t+d_t-2s_t,\qquad
 v_{t+1}=v_t-Hu_t-s_t,\qquad u_0=v_0=0 .
\]
掩码由真实 \(X_h\) 固定，每一步仍保留完整的真实 \(\ell_t\)。目标行 \(g=\operatorname{Av}_{t<h}u_t+e_S\)，其中 \(e_S\) 为前节的无权换号量。

在 \(H\) 的特征值 \(\lambda\) 上，令 \(R=\begin{psmallmatrix}1-2\lambda&1\\-\lambda&1\end{psmallmatrix}\)。对 \(0<\lambda<1\)，取 \(a=\cos\theta=\sqrt{1-\lambda}\)、\(\sin\theta=\sqrt{\lambda}\)。由 \(R\) 的幂及几何和得到
\[
 C_l=(R^l)_{12}=a^{l-1}\frac{\sin(l\theta)}{\sqrt\lambda},\qquad
 D_l=\frac{1-(R^l)_{11}}{\lambda}
     =\frac{1-a^{l-1}\cos((l+1)\theta)}{\lambda}.
\]
具体地，\((I-R)^{-1}(1,0)^{\mathsf T}=(0,-1)^{\mathsf T}\) 和 \((I-R)^{-1}(2,1)^{\mathsf T}=(1/\lambda,0)^{\mathsf T}\)，所以 \(C_l,D_l\) 分别是对应几何和的第一分量。真核上 \(C_l=l\)、\(D_l=l(l+3)/2\)。在 \(\lambda=1\) 处 \(R^2=0\)，有 \((C_1,D_1)=(1,2)\)，\(l\ge2\) 时为 \((0,1)\)。对所有这些谱值，\(|C_l|\le\min(l,1/\sqrt\lambda)\) 且 \(0\le D_l\ll\min(l^2,1/\lambda)\)，在零点按连续值解释。后一个上界用 \(1-a^{l-1}\le(l-1)\lambda\) 和 \(1-\cos((l+1)\theta)\ll l^2\lambda\)。

将每一时刻的源累计到 \([0,h)\) 的无权平均，得到
\[
 g=e_S+\frac1h\sum_{t=0}^{h-2}
 \bigl[C_{h-1-t}(H)d_t-D_{h-1-t}(H)s_t\bigr].
\]
常标记系数 \(c\) 的输入方向为 \(-cE^*Ae_0\)，其传递因子为 \((1-C_h/h)/\lambda\)。常数扣款的输入方向为 \(-\mu j_S\)，其因子为 \(\psi_h(\lambda)=(D_h-2C_h)/h\)。这两个因子分别来自 \(\sum_{l=1}^{h-1}D_l=(h-C_h)/\lambda\) 和 \(\sum_{l=1}^{h-1}C_l=D_h-2C_h\)，其中 \(C_{l+1}-C_l=(R^l)_{11}\)。由 \(\cos((h+1)\theta)+2\sin\theta\sin(h\theta)=\cos((h-1)\theta)\)，
\[
 \psi_h(\lambda)=\frac{1-a^{h-1}\cos((h-1)\theta)}{h\lambda}\ge0 ,
 \qquad \psi_h(0)=\frac{h-1}{2}.
\]
所以固定 \(\mu\ge0\) 的响应 \(-\mu\psi_h(H)j_S\) 与 \(j_S\) 的内积非正。物理高位上的局部内积另需检验。当 \(\lambda=a_0^2/h^2\)、\(a_0>0\) 固定时，\(\psi_h(\lambda)/h\to(1-\cos a_0)/a_0^2\)。在 \(a_0=2\pi\) 处此极限为零，真核上的对应极限为 \(1/2\)，所以在 \(\lambda\asymp h^{-2}\) 的谱带上，以真核传递因子替代正谱因子可产生 \(h\) 阶误差。

记 \(\bar c,\bar\mu\) 为真实无权均值。由于 \(c_t=e^{\sigma a_t}\)，其中 \(a_t=\operatorname{arsinh}(x_t(0)/2)\)，两两比较加 Cauchy–Schwarz 给
\(\operatorname{Av}|c_t-\bar c|\le\bar c\sqrt{2\Delta_{\mathrm{mark}}}\)。
由能量恒等式 \(\operatorname{Av}\mu_t^2\le1\)，再由 \(B_{\mathrm{off}}\) 恒等式和标记下界 \(F_h(0)^2-X_h(0)^2\ge4\)，有 \(1-\bar\mu^2\le M_h/h+M_h/h^2\)。故两种系数的平均绝对波动之和为 \(O(\sqrt{M_h/h})\)。在 \(H\ge C/h\) 的谱投影上，\(|C_l|\le\sqrt{h/C}\)，且 \(\sqrt\lambda |D_l|\ll\sqrt{h/C}\)。后一个权重来自 \((E^*A)(AE)=H\)。因此将这两种系数替换成各自均值时，高谱响应误差为 \(O(\sqrt{M_h/C})\)。换号源在精确式中保留，仍需独立控制其时间响应。

按前节的原 \(L,m,h\) 逐步复放同三对域。分别只开真实标记 \(c_t\)、真实常数扣款 \(-\mu_tj_S\)、实际换号 \(\ell_t\)，最后把 \(e_S\) 加到换号项。在物理高位平方质量最大的扇区，以下各值为三种响应在高位上的 \(g\) 内积除以同一高位平方质量。binary64 下两状态逐步重构误差的 \(\ell^\infty\) 小于 \(10^{-15}\)，末平均的 \(\ell^2\) 重构误差小于 \(3\times10^{-14}\)。反侧翻号交换扇区，同组数值逐值相同。

| 域 | 普通侧扇区 | 标记 | 常数扣款 | 换号 |
|---:|:---:|---:|---:|---:|
| \(10193\) | \(−\) | 1.043107 | −.023233 | −.019874 |
| \(103^2\) | \(+\) | .823171 | .189061 | −.012232 |
| \(102397\) | \(+\) | 1.018511 | .013726 | −.032236 |
| \(317^2\) | \(+\) | .558397 | .466237 | −.024634 |
| \(1032221\) | \(−\) | 1.007535 | .024798 | −.032333 |
| \(1009^2\) | \(+\) | .283186 | .735376 | −.018562 |

对第一对另用 384 位 Arb 从零更新，严格核定每个非标记 \(X_h\) 的符号和高位成员，再单独传播真实 \(\mu_t\) 的常数源。\(h=14\) 时，\(p=10193\) 的负掩码有 32 个高位点，局部内积比严格小于 \(-.0232326\)。\(q=103^2\) 的正掩码有 62 个高位点，局部内积比严格大于 \(+.1890614\)。平方阶的常数扣款确可在真实物理高位产生正贡献。后两对保留 binary64 诊断，真素数上的渐近低谱与换号响应估计仍开放。R302 维持 hold。 [协调记录](../round-302.json)

#### Abel 平均的时间源

对同一零起点轨道，取 \(\rho=1-1/h\)、\(\delta=(1-\rho)/\rho\) 和权 \(w_t=(1-\rho)\rho^t\)，\(t\ge0\)。本节 \(F,X,\mu,\bar E\) 都用这组权，分别平均 \(\phi_t,x_t,\mu_t,\|x_t\|_2^2\)。非扩张分段给 \(\|x_t\|_2\le\lceil t/h\rceil\sqrt{M_h}\)，故 \(\|X\|_2\ll\sqrt{M_h}\)。在 \(1\le t\le h\) 上权重与 \(1/h\) 同阶，原前缀的能量平均下界给 \(\bar E\gg M_h\)。零起点使 \(\operatorname{Av}_\rho x_{t+1}=X/\rho\)，故 \(KF=(1+2\delta)X\)。能量递推给
\[
 2(1-\mu^2)=\delta\bar E+\operatorname{Av}_\rho\|x_{t+1}-x_t\|_2^2+2\operatorname{Var}_\rho\mu_t .
\]
写 \(B_{\mathrm{off}}=\sum_{i\ne0}(F_i^2-X_i^2)\)、\(\Delta_{\mathrm{mark}}=(F_0^2-X_0^2)/4-1\)，结合 \(\|PF\|_2^2=\|KF\|_2^2\) 得
\[
 B_{\mathrm{off}}+4\Delta_{\mathrm{mark}}
 +2\operatorname{Av}_\rho\|x_{t+1}-x_t\|_2^2
 +4\operatorname{Var}_\rho\mu_t+2\delta(\bar E-\|X\|_2^2)
 =(2\delta+4\delta^2)\|X\|_2^2 .
\]
左端各项非负，故 \(\bar E\le(2+2\delta)\|X\|_2^2\)，从而 \(M_h\asymp\|X\|_2^2\)。同时 \(B_{\mathrm{off}}\le(2\delta+4\delta^2)\|X\|_2^2\)。与先前单试验的 Abel 能量比较沿用相同的零轨道，这里逐项保留异号与标记成本。 [原 Abel 能量试验](../roadmaps/delayed-window-activation-majorant.md)

现在令 \(S_\sigma\) 为这个 \(X\) 的真实非标记符号掩码，\(E_\sigma\) 为嵌入，\(A=P_{-\sigma}\)、\(H_\sigma=E_\sigma^*AE_\sigma\)、\(w_\sigma=E_\sigma^*Ae_0\)。写 \(g_\sigma=E_\sigma^*F\)、\(j_\sigma=E_\sigma^*j\)、\(e_{S_\sigma}=E_\sigma^*(F-|X|)\)、\(\ell=\tfrac12\mathbf1_{\{i\ne0\}}(F-|X|)\)、\(c_\sigma=(F_0+\sigma X_0)/2\)。对该掩码上的双状态递推取 Abel 均值，从第二式得 \(\delta\bar v=-H_\sigma\bar u-\bar s\)，代入第一式得 \((\delta^2 I+(1+2\delta)H_\sigma)\bar u=\delta\bar d-(1+2\delta)\bar s\)。令
\[
 \alpha=\frac{1-\rho}{2-\rho}=\frac1{h+1},\qquad
 \gamma=\frac{(1-\rho)^2}{\rho(2-\rho)}=\frac1{h^2-1},\qquad
 R_\sigma=(H_\sigma+\gamma I)^{-1}.
\]
由同权真实时间源的均值得精确公式
\[
 g_\sigma=-c_\sigma R_\sigma w_\sigma-\alpha\mu R_\sigma j_\sigma
 +R_\sigma(\alpha E_\sigma^*-E_\sigma^*A)\ell+e_{S_\sigma}.
\]
在 \(h=\lceil T^{3/4}L\rceil\)、\(L=\tfrac12\log(2+T)\) 下，所需的真素数能量估计仍是 \(M_h=o(L^2)\)。这条公式保留实际换号源的逆响应。由 \(\|x_t\|_2^2\le2t\)，对 \(F\) 和 \(X\) 截于 \(0\le t<N\) 的未归一化加权和，尾范数均至多 \(\rho^N\sqrt{2(N+h-1)+4}\)。取原 \(N=b=4T\) 时，这是 \(O(\sqrt T\,e^{-4T/h})\)；有限样本的尾界单独列在下方。

#### 成对常数逆与共同的两列

这里 \(\gamma>0\) 任意，\(S=S_+\) 与 \(S_-\) 可以是任意非标记对分。取 \(A=P_-\)、\(U=S_-\cup\{0\}\)、\(H_+=A_{SS}\)、\(G=(I-A)_{UU}\)、\(C=A_{US}\)、\(a=j_S\)、\(\beta=j_U\) 和 \(R'=(G+\gamma I)^{-1}\)。由 \(A^2=A\) 及 \(Aj=0\)，
\[
 GC=CH_+,\quad CC^*=G(I-G),\quad C a=-(I-G)\beta,\qquad
 R'\beta=\frac{\beta-CR_+a}{1+\gamma}.
\]
若 \(Qy=y|_{S_-}-y(0)(R'e_0)|_{S_-}/R'_{00}\)，则 \(Q(R'\beta)=(G_{--}+\gamma I)^{-1}j_-\)，其中下标 \(--\) 限制到 \(S_-\)。记 \(a_\pm=\langle j_\pm,R_\pm j_\pm\rangle\)。从删标记公式和 \(\langle\beta,R'\beta\rangle=(1-\gamma a_+)/(1+\gamma)\) 得到 \(\langle j_-,Q(R'\beta)\rangle=(1-\gamma a_+)/(1+\gamma)-d_m\)，其中 \(d_m=|(R'\beta)(0)|^2/R'_{00}\)。再从 \(G_{--}\) 扣除 \(j_-j_-^*\) 得 \(H_-\)，秩一逆公式给
\[
 R_-j_-=\frac{Q(R'\beta)}{d_-},\qquad
 d_-=\frac{1}{1+a_-}=\frac{\gamma(1+a_+)}{1+\gamma}+d_m .
\]
所以 \((1+a_+)(1+a_-)\le(1+\gamma)/\gamma\)。固定两块掩码取 \(\gamma\downarrow0\)，由 \(\gamma a_\sigma\to\|\Pi_{\ker H_\sigma}j_\sigma\|_2^2\)，两侧的真核至多有一侧与各自的常数行有非零重叠。

这两个源也可用同一个 \(H_+\) 的两列表示。令 \(w=A_{S,0}=C^*e_0\)、\(z=R_+a\)、\(u=R_+w\)、\(C_-=A_{S_-,S}\)。由配对块恒等式，
\[
 R'=\frac{(1+\gamma)I-G-CR_+C^*}{\gamma(1+\gamma)} .
\]
置 \(D=\gamma+A_{00}-\langle w,u\rangle\ge\gamma\)（正块的 Schur 补），\(p_0=j_0-\langle w,z\rangle\)、\(t=\gamma p_0/D\)。于是
\[
 r=\frac{(R'e_0)|_{S_-}}{R'_{00}}=\frac{A_{S_-,0}-C_-u}{D},\quad
 d_-=\frac{\gamma}{1+\gamma}\left(1+\langle a,z\rangle+\frac{p_0^2}{D}\right),\quad
 R_-j_-=\frac{j_- - C_-z-p_0r}{(1+\gamma)d_-}.
\]
这里 \(t=(R'\beta)(0)/R'_{00}=j_0+\langle j_-,r\rangle\)。对 \(w_-=(P_+e_0)|_{S_-}=G_{S_-,0}-j_-j_0\)，由 \((G_{--}+\gamma I)^{-1}G_{S_-,0}=-r\) 及同一秩一逆式，\(R_-w_-=-r-tR_-j_-\)。因此负侧的 Abel 标记与常数响应合为
\[
 -c_-R_-w_- -\alpha\mu R_-j_-
 = c_- r+(c_-t-\alpha\mu)R_-j_- .
\]
正侧的对应响应为 \(-c_+u-\alpha\mu z\)。两侧由同一个压缩 \(H_+\) 的 \(j_+\) 与 \(w_+\) 两列计算，实际带符号交叉 \(C_-\) 和删标记修正均保留。乘积界给全局标量约束，局部高位内积仍依赖这些有符号向量。 [R161 外部标记块](../../research/ordinary-exterior-mark-return-161.md) · [R267 成对常数关系](../../research/gpt-signed-schur-annulus-267.md)

复放前两对时保留 \(40h\) 步，使用未归一化的 Abel 部分和。共轭梯度重构的 \(\ell^2\) 误差小于 \(8\times10^{-12}\)，互易分母的绝对误差小于 \(2\times10^{-14}\)。用共同的两列重建 \(R_-j_-\) 和 \(R_-w_-\)，与直接求解的相对误差均小于 \(2.5\times10^{-11}\)。表中响应在主扇区的物理高位上与 \(g_\sigma\) 取内积，再除以同一高位平方质量。最后两栏是上述公式给 \(F,X\) 的尾范数上界，向上取整到所列精度。

| 域 | 标记 | 常数 | 换号 | \((1+a_+)(1+a_-)\gamma/(1+\gamma)\) | \(40h\) 尾界 | 原 \(b\) 尾界 |
|---:|---:|---:|---:|---:|---:|---:|
| \(10193\) | 1.050936 | −.017243 | −.033693 | .0625553 | \(3.3\times10^{-17}\) | .064 |
| \(103^2\) | .547300 | .476800 | −.024101 | .0666889 | \(3.3\times10^{-17}\) | .064 |
| \(102397\) | 1.029483 | −.006837 | −.022647 | .0162381 | \(1.1\times10^{-16}\) | .093 |
| \(317^2\) | .322144 | .698300 | −.020444 | .0193023 | \(1.0\times10^{-16}\) | .087 |

相近的全局乘积对应了不同符号的局部常数贡献。此表为 binary64 的 Abel 诊断，前节的 Arb 区间针对矩形平均及其掩码。真素数加权交叉和低谱重叠仍待估计。

#### 矩形真核的终点与换号差

另取原无权早窗的掩码，令 \(\Pi_0\) 投影到 \(\ker H_\sigma\)。沿用三角权 \(\omega_t=2(h-1-t)/(h(h-1))\)，令 \(\theta=\mu_\omega/\mu\)，其中 \(\mu\) 为无权平均且 \(\mu>0\)。双状态递推在真核上给 \(\Pi_0(\sigma x_h|_S)=h\Pi_0(e_S/2-\mu j_S)\)。代回前面的三角驱动式，消去常数项得
\[
 \Pi_0 g=\frac{\theta(h-1)}{2h}\Pi_0(\sigma x_h|_S)
 +\Pi_0\left[e_S+\frac{h-1}{4}\bigl((e_\omega)_S-\theta e_S\bigr)\right].
\]
在 \(p=193,\ n=96,\ T=5,\ h=4,\ \sigma=+1\) 的普通侧，以原根 5 的平方排列坐标。256 位 Arb 核定 \(\min_{i\ne0}|X_h(i)|>.000244\)。实际偶掩码的代表为 \((1,2,3,6,7,9,11,12,15,16,17,18,22,23,24,26,27,28,29,30,32,34,36,37,43,46,48)\)，错扇区的偶频率为 \((2,5,9,14,15,19,20,21,22,23,24,26,27,28,30,35,36,37,38,39,41,43,46,47)\)。令代表 24 的系数为 1、代表 30 和 48 的系数为零。用列 \((28,26,46,27,29,7,22,9,43,32,11,2,37,18,15,34,17,3,6,36,23,12,16,1)\) 解线性系统，条目为 \(m_i\cos(2\pi\kappa i/96)\)，其中 \(m_i=2\)（\(i<48\)）、\(m_{48}=1\)。Arb 的行列式球排除零，归一化得单位偶核向量。与该向量的内积分别满足：带权终点项 \(>+.0020702\)，换号差项 \(<-.0093803\)，真实平均 \(<-.0073100\)。因此矩形真核上的终点项可与真实平均反号，消去常数后仍须保留换号差。R302 维持 hold。 [协调记录](../round-302.json)

#### 凸锥限制的标记响应

回到真实 Abel 均值 \(X\)、\(\rho=1-1/h\)、\(\kappa=2/\rho-1\)。令 \(D\) 为符号对角阵，非标记处 \(D_i=\operatorname{sign}X_i\)（零处任选），标记处 \(D_0=s\in\{\pm1\}\)。取闭凸锥 \(C=\{z\in j^\perp:D_i z_i\ge0\ \text{对}\ i\ne0\}\)。由于激活 \(\Phi\) 和正交投影均为 1-Lipschitz，映射 \(z\mapsto\Pi_C(\kappa^{-1}K\Phi(z))\) 的收缩常数至多为 \(\kappa^{-1}<1\)，故有唯一不动点 \(V\)。令 \(\mathcal G(x)=(x+K\Phi(x))/2\)，则
\[
 \mathcal G(V)=V/\rho+r,\qquad r=(K\Phi(V)-\kappa V)/2\in N_C(V).
\]
这里 \(N_C(V)\) 取外法向，即 \(\langle r,z-V\rangle\le0\) 对所有 \(z\in C\)。因为 \(X\in C\)，在 \(\operatorname{Av}_\rho\|x_{t+1}-\mathcal G(V)\|_2^2\) 中展开 \(r\) 得到额外的非负项 \(2\langle V-X,r\rangle/\rho+\|r\|_2^2\)。对 \(\mathcal G\) 用非扩张性，再用零起点的 Abel 移位，得到
\[
 (\rho^{-2}-1)(2\langle X,V\rangle-\|V\|_2^2)
 \ge \delta\bar E,\qquad \delta=(1-\rho)/\rho .
\]
因此 \(2\langle X,V\rangle-\|V\|_2^2\ge \rho\bar E/(1+\rho)\ge\rho\|X\|_2^2/(1+\rho)\)，即 \(\|X-V\|_2\le\|X\|_2/\sqrt{1+\rho}\)。对 \(h\ge2\)，有 \(\|V\|_2^2\asymp\|X\|_2^2\asymp M_h\)，常数绝对。距离比较只用闭凸性及 \(X\in C\)。符号锥使非标记激活在可行域内固定为 \(Dz\)，零坐标允许法向约束生效。 [原无约束阻尼比较](../roadmaps/delayed-window-activation-majorant.md)

取唯一解 \(v=\Pi_C(\kappa^{-1}K(Dv+e_0))\)。令 \(r_0=\sqrt{4+V_0^2}-sV_0>0\)，则 \(\Phi(V)=DV+r_0e_0\)。锥投影正齐次给 \(V=r_0v\)，代回标记等式得到 \(1+2s v_0=4/r_0^2>0\) 及 \(r_0=2/\sqrt{1+2s v_0}\)。等价的线性变分不等式为
\[
 v\in C,\qquad
 \langle(\kappa I-KD)v-Ke_0,z-v\rangle\ge0\quad(z\in C).
\]
其算子强单调常数至少为 \(\kappa-1\)。对输入 \(y\)，投影可按 \(z_0=y_0-\tau\)、\(z_i=D_i[D_i(y_i-\tau)]_+\)（\(i\ne0\)）计算。令 \(\sum_i z_i=0\) 的 \(\tau\) 唯一，因为各非标记项随 \(\tau\) 非增且标记项严格递减。这个计算保留了全体真实 Abel 符号约束，包括解中的零坐标。

在原 \(h=\lceil T^{3/4}L\rceil\) 下，真素数上的能量问题 \(M_h=o(L^2)\) 等价于
\[
 \frac{\|v\|_2^2}{1+2s v_0}=o(L^2).
\]
这是同一实际掩码上的限制解，时间换号源已通过凸锥比较处理。配对逆的两列公式针对无约束压缩，约束激活后须保留法向项。

锥性给 \(\langle r,V\rangle=0\)，可在法向不等式中分别取 \(0\) 和 \(2V\)。保留比较中的 \(\|r\|_2^2\)，有 \(\|r\|_2^2\le(\rho^{-2}-1)\|X\|_2^2\ll M_h/h\)。令 \(\mu_V=\langle j,\Phi(V)\rangle/2\)。比较 \(\|K\Phi(V)\|_2^2=\|V\|_2^2+4-4\mu_V^2\) 与 \(\|\kappa V+2r\|_2^2\)，得到
\[
 1-\mu_V^2=\frac{\kappa^2-1}{4}\|V\|_2^2+\|r\|_2^2\asymp M_h/h .
\]
特别地 \(\mu_V\le1\) 且 \(\Phi(V)\ge0\)。由 Jacobi 入口界，\(y=\kappa^{-1}K\Phi(V)\) 满足 \(\|y\|_\infty\le\kappa^{-1}(\sqrt q/n)\|\Phi(V)\|_1=O(1)\)。居中投影在 \(\tau=\min y_i\) 与 \(\tau=\max y_i\) 时的坐标和分别非负和非正，故 \(\tau\) 在两端之间，\(\|V\|_\infty\le2\|y\|_\infty=O(1)\)。于是 \(r_0=\sqrt{4+V_0^2}-sV_0\asymp1\)，对两种 \(s\) 一致，且 \(1+2s v_0\asymp1\)。因此能量条件可简写为 \(M_h\asymp\|v\|_2^2\)，原真素数目标只需 \(\|v\|_2^2=o(L^2)\)。

令 \(\mathcal I=\{0\}\cup\{i:v_i\ne0\}\)，\(Q_{\mathcal I}\) 为支撑在 \(\mathcal I\) 上的均值零空间的正交投影。该空间的小双向扰动保持原符号约束，故 \(Q_{\mathcal I}\) 消去变分不等式的法向，给出
\[
 v=\bigl(\kappa I-Q_{\mathcal I}KD|_{\operatorname{Ran}Q_{\mathcal I}}\bigr)^{-1}Q_{\mathcal I}Ke_0.
\]
该逆存在，因为压缩算子范数至多 1。其支撑由原变分不等式和零坐标上的互补条件选定。前节平方阶慢增长窗的 \(M_h/L^2\) 正下界同时给 \(\|V\|_2^2/L^2\) 和 \(\|v\|_2^2/L^2\) 正下界。原对数窗的平方阶证据仍是有限对照。

作为相邻的充分条件，令 \(W=\kappa^{-1}K\Phi_D(W)\)，其中 \(\Phi_D(z)\) 在非标记处等于 \(Dz\)，标记处保留 \(\sqrt{4+z_0^2}\)。记 \(P_{\mathrm{sw}}=\langle(DW)_-,e_{\mathrm{off}}\rangle\)，负部取非负幅度，\(e_{\mathrm{off}}=\mathbf1_{\{i\ne0\}}(F-|X|)\)。在非标记处有
\[
 (|x_i|-D_iW_i)^2-(x_i-W_i)^2
   =-2D_iW_i(|x_i|-D_i x_i).
\]
用 \(\|\mathcal G(x)-W/\rho\|_2^2\le\tfrac12\|x-W\|_2^2+\tfrac12\|\Phi(x)-\Phi_D(W)\|_2^2\)，在标记处用 Lipschitz 界，再作 Abel 移位，得到
\[
 (\rho^{-2}-1)(2\langle X,W\rangle-\|W\|_2^2)
 \ge\delta\bar E+\langle DW,e_{\mathrm{off}}\rangle
 \ge\delta\bar E-P_{\mathrm{sw}} .
\]
沿给定素数序列若最终 \(P_{\mathrm{sw}}\le\eta B_{\mathrm{off}}\)，其中固定 \(\eta<1/2\)，则 \(B_{\mathrm{off}}\le(2\delta+4\delta^2)\bar E\) 使右端至少为正倍数的 \(\delta\bar E\)，故 \(M_h\ll_\eta\|W\|_2^2\)。锥限制的比较直接成立。无约束替代的换号假设仍需真素数估计。

沿用三对样本的 \(40h\) 步 Abel 部分和，binary64 中用居中投影迭代求 \(v\)。前两对另用 GMRES 求无约束冻结解，两种标记符号 \(s\) 归一后得到的 \(V\) 在所测精度内相同。

| 域 | \(\lVert V\rVert_2^2/\sqrt T\) | \(\lVert X-V\rVert_2/\lVert X\rVert_2\) | \(V\) 的非标记零坐标数 | \(P_{\mathrm{sw}}/B_{\mathrm{off}}\) |
|---:|---:|---:|---:|---:|
| \(10193\) | .87433360 | .083315 | 68 | .014809 |
| \(103^2\) | .90854329 | .078144 | 84 | .022403 |
| \(102397\) | .74415409 | .085355 | 1026 | .040759 |
| \(317^2\) | .80202702 | .079411 | 979 | .034653 |
| \(1032221\) | .56734492 | .071426 | 8948 | |
| \(1009^2\) | .62846615 | .068532 | 8988 | |

首对另以 192 位 Arb 独立复放。以精确平方字符执行 DFT，每步收回中点并用非扩张性追踪计数 \(\ell^2\) 半径。将 \(40h\) 步部分和的误差与无限 Abel 尾界合并，确认 \(10193\) 的最小非标记符号余量 \(>5.69\times10^{-5}\)，\(103^2\) 的 \(>9.70\times10^{-6}\)。将 dyadic 仿射试值的标记坐标精确修为均值零，对试值投影核定保留坐标，并用其坐标均值计算投影阈值。两例的残差范数上界分别小于 \(4\times10^{-14}\) 和 \(7\times10^{-15}\)。残差上界为 \(\varepsilon\) 时，到精确仿射锥点的距离至多 \(\varepsilon/(1-\kappa^{-1})\)。结合标量归一，得到 \(10193\) 的 \(\|V\|_2^2/\sqrt T<.87434\)，\(103^2\) 的 \(\|V\|_2^2/\sqrt T>.90854\)。

锥限制给出新的等价估计，支撑选择仍来自每个真素数的实际轨道和互补条件。现有有限读数和归约尚无支付该估计的独立算术机制，当前没有合格的单一审查派工。R302 维持 hold。 [协调记录](../round-302.json)
