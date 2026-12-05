# R298 侧诊断 · 入口受限反射的线性终端能量

来源为提交给第 44 代主脑的解析构造，以下为协调端对构造、入口估计和接触下界的复核。此件待独立审查。它给 R298 划定纯算子论证的范围。

## 陈述

令 \(n=2^{2k}\)、\(T=\lceil n^{1/3}\rceil\)、\(b=4T\)。对充分大的 \(k\)，存在实对称算子 \(K\)，满足
\[
 K\mathbf1=0,\qquad K^2=I-J,\qquad
 \max_{i,j}|K_{ij}|<\sqrt{2n+1}/n,\qquad J=jj^*,\quad j=\mathbf1/\sqrt n.
\]
在计数范数中，保留单位软标记、零体部底板、真实零起点
\[
 x_0=0,\qquad x_{t+1}=\tfrac12(x_t+K\Phi(x_t)),\qquad
 \Phi(x)_i=\sqrt{x_i^2+4\mathbf1_{\{i=0\}}},
\]
则 \(E_b=\|x_b\|^2\asymp T\)。对 \(-K\) 真实轨道逐时为 \(-x_t\)，故能量相同。以 \(\mu_t=\langle j,\Phi(x_t)\rangle/2\) 计，原带符号缺额 \(b-\sum_{t<b}\mu_t^2\asymp T\) 由 R298 中点恒等式及 \(0\le\sum_t\mu_t^2\) 得到。

## 反射和入口

取二次幂 \(M=2^d\in[256^2 b,2\cdot256^2b]\)，\(s=n/M\)。大 \(k\) 有 \(d\le k\)。在 \(\mathbb F_2^{2k}\) 的频域中取相交仅零的 \(d\) 维子空间 \(U_\pm\)，各取一个不含标记的 \(U_\pm^\perp\) 的陪集 \(S_\pm\)。则 \(|S_\pm|=s\)，\(|S_+\cap S_-|=s^2/n\)。令 \(P=I-J\)、\(H=\sqrt{s(1-s/n)}\)、\(u_\pm=P\mathbf1_{S_\pm}/H\)。两个 \(u_\pm\) 正交归一，标记坐标同为 \(\eta=-\sqrt{s}/(n\sqrt{1-s/n})\)。

以 Walsh 乘子 \((-1)^{\alpha\cdot\beta}\) 起步，\(\alpha,\beta\in\mathbb F_2^k\)，其卷积核各项模 \(1/\sqrt n\)。在 \(U_+\setminus0\) 改为 \(-1\)，在 \(U_-\setminus0\) 改为 \(+1\)，零频仍为 \(+1\)。所得实对称反射 \(Q_0\) 逐项偏离初始核 \(O(M/n)=o(n^{-1/2})\)，且 \(Q_0j=j,\ Q_0u_\pm=\mp u_\pm\)。

令
\[
 \beta_0=\sqrt{1-1/n-2\eta^2},\qquad
 e=(e_0-j/\sqrt n-\eta(u_++u_-))/\beta_0,\qquad
 a=\langle Q_0e,e\rangle=((Q_0)_{00}-1/n)/\beta_0^2 .
\]
故 \(e(0)=\beta_0,\ e_i=O(1/n)\)（\(i\ne0\)），\(a=O(n^{-1/2})\)。取 \(B=\sqrt{1-a^2}\)、\(v=(Q_0e-ae)/B\)。它与 \(j,e,u_\pm\) 正交，根处为零，非根入口至多 \((1+o(1))/\sqrt n\)。将 \(v\) 在 \(S_+\cup S_-\) 上置零，其余非根坐标减去在那里留下的均值，最后重新归一为 \(v'\)。删去的平方质量是 \(O(s/n)\)，居中修正逐项 \(O(s/n^{3/2})\)，归一因子为 \(1+O(s/n)\)。因此 \(v'\) 仍正交于 \(j,e,u_\pm\)，并有
\[
 \|v'-v\|_\infty=O(n^{-1/2}),\qquad
 \|v'-v\|_1=O(s/\sqrt n),\qquad
 \|v'-v\|_2^2=O(s/n).
\]
此外 \(v'\) 在其余非根坐标仍有 \(|v'_i|\le(1+o(1))/\sqrt n\)。

作固定 \(j,e,u_\pm\) 且送 \(v\) 到 \(v'\) 的平面旋转 \(C\)，设 \(Q_1=CQ_0C^*\)。于是 \(Q_1e=ae+Bv'\)，且 \(Q_1u_\pm=\mp u_\pm\)。为核对非根子矩阵，令 \(c_0=\langle v,v'\rangle\)、\(z=v'-c_0v\)。有
\[
 C-I=zv^*-vz^*+(c_0-1)vv^*-zz^*/(1+c_0),
 \qquad Q_0v=Be-av .
\]
其中 \(\|z\|_\infty=O(n^{-1/2})\)、\(\|z\|_1=O(s/\sqrt n)\)，故 \(\|Q_0z\|_\infty=O(s/n)\)。展开 \(CQ_0C^*\)，线性项在非根子矩阵至多为 \(O(n^{-1/2})(O(s/n)+O(1/n))=o(n^{-1/2})\)，二次项由 \(C-I\) 的行范数给出 \(O(1/n)\)。

取 \(g=0.9\)，\(f_\pm=e_0+(g\sqrt n/s)\mathbf1_{S_\pm}\)，\(A=g\sqrt{n/s-1}\)，\(w=(u_++u_-)/\sqrt2,\ d_0=(u_+-u_-)/\sqrt2\)。于是 \(Q_1w=-d_0,\ Q_1d_0=-w\)，且
\[
 Pf_\pm=\beta_0e+\gamma w\pm\zeta d_0,\qquad
 \gamma=(A+2\eta)/\sqrt2,\quad \zeta=A/\sqrt2 .
\]
令 \(D=\sqrt{\gamma^2+\beta_0^2}\)、\(c=\gamma/D\)、\(t=\beta_0/D\)。旋转 \(R\) 送 \(w\) 至 \(cw+te\)，送 \(e\) 至 \(ce-tw\)，固定其余方向。设 \(Q_2=RQ_1R^*\)、\(K=Q_2-J\)。这保留 \(Q_2j=j\) 与 \(Q_2^2=I\)。非根处 \(w,d_0=O(s^{-1/2})\)、\(e=O(n^{-1})\)、\(Q_1e=O(n^{-1/2})\)。展开 \(R Q_1 R^*\)，线性变化由 \(1-c=O(s/n)\)、\(t=O(\sqrt{s/n})\) 给出 \(O(1/n)\)。二次项用 \(Q_1\) 在 \((w,e)\) 上的压缩仅为 \(a\,ee^*\)，也为 \(O(1/n)\)。

根列直接用
\[
 Q_2e=ca(ce-tw)+cBv'-td_0,\qquad
 Q_2w=-c d_0-ta(ce-tw)-tBv',\qquad
 Ke_0=\beta_0 Q_2e+\sqrt2\eta Q_2w .
\]
对非根行，除 \(c\beta_0 Bv'\) 和 \(-\beta_0 t d_0\) 外的项合计 \(O(1/n)\)。两主项支撑不交，因 \(d_0=(\mathbf1_{S_+}-\mathbf1_{S_-})/(\sqrt2 H)\)，且 \(v'\) 在两集合上为零。第一项上界 \((1+o(1))/\sqrt n\)，第二项上界由 \(t/(\sqrt2 H)=(1/g+o(1))/\sqrt n\) 给出。根对角精确为 \(K_{00}=a(\beta_0c-\sqrt2\eta t)^2\)，其模至多 \((1+o(1))/\sqrt n\)。因此全局入口上界为 \((1/g+o(1))/\sqrt n\)，严格低于所要求的 cap。

## 实际全程与终端

取真实 \(0\le t<b\) 上的 \(F=b^{-1}\sum_t\Phi(x_t)\)、\(X=b^{-1}\sum_t x_t\)、\(\bar\mu=\langle j,F\rangle/2\)。中点恒等式给 \(\bar\mu\le1\)、\(E_t\le2t\)，故 Jensen 给 \(\|F\|\le\sqrt{b+3}\)。真实全程满足 \(KF=X+2x_b/b\)。两个 \(X_\pm=(F\pm X)/2\) 逐坐标非负，且 \(X_+(0)+X_-(0)=F(0)\ge2\)。由 \(Q_2d_0=-Rw\) 和 \(Pf_\pm=DRw\pm\zeta d_0\)，
\[
 W=(P+K)f_++(P-K)f_-=2(D-\zeta)Rw,\qquad
 D^2-\zeta^2=1-1/n-2g/\sqrt n .
\]
故 \(\|W\|=(\sqrt2+o(1))/A\)、\(\|f_+-f_-\|=\sqrt2 A\)。保留原终端项的接触式为
\[
 2\le\langle X_+,f_+\rangle+\langle X_-,f_-\rangle
 =2\bar\mu(g+1/\sqrt n)+\tfrac12\langle F,W\rangle
       -\langle x_b,f_+-f_-\rangle/b.
\]
第一项上界趋于 \(1.8\)，第二项上界最终小于 \(0.01\)，因为 \(A\sim g\sqrt M\) 且 \(M\ge256^2b\)。所以最后一项至少为固定正数，Cauchy–Schwarz 给 \(\|x_b\|\gtrsim b/A\gtrsim\sqrt b\)。结合 \(E_b\le2b\) 得结论。

## 范围

原版构造的 \(\operatorname{tr}K=\operatorname{tr}Q_0-1=\sqrt n+O(M)-1\) 由乘子的符号计数与旋转保持迹得出。R298 有限域算子在两侧的迹为 \(-\epsilon\)。下节给出匹配该迹、同时保持线性终端能量的变体。R218 的五单元 Walsh 例在 \(C/\sqrt n\) 入口界下检验带电尾项；R261 的同类例有 \(E_b\asymp\sqrt T\) 并检验带符号滞后付款。这里的候选诊断保留严格的 Paley 数值入口上限，直接给 \(E_b\asymp T\)。R298 的全体合格有限域目标保持开放。

### 匹配有限域算子迹的变体

固定粗层为四点，细层为 \(G_{\mathrm f}=\mathbb F_2^{2(k-1)}\)，标记在细层零点。令 \(\Pi\) 交换前两点并固定后两点，\(j_{\mathrm c}=\mathbf1/2\) 为粗层单位常向量，取
\[
 H_{\mathrm c}=\tfrac12(\mathbf1\mathbf1^*-2\Pi)=2j_{\mathrm c}j_{\mathrm c}^*-\Pi .
\]
\(\Pi\) 是固定 \(j_{\mathrm c}\) 的对称正交矩阵，所以 \(H_{\mathrm c}\) 也是保常数的实对称反射。各项模为 \(1/2\)，对角为 \((1/2,1/2,-1/2,-1/2)\)，迹为零。令 \(B_{\mathrm f}\) 为细层的原 bent Walsh 反射。\(H_{\mathrm c}\otimes B_{\mathrm f}\) 的每个入口模仍为 \(1/\sqrt n\)，且迹为零。

选 \(S_\pm\) 为全粗层乘细层陪集。充分大的 \(k\) 有 \(d\le k-1\)，故细层内可照原规定取相交仅零的 \(U_\pm\)。各细层陪集避开细根，体积为 \((n/4)/M\)，相交体积为 \((n/4)/M^2\)。因此全域仍有 \(|S_\pm|=s\)、\(|S_+\cap S_-|=s^2/n\)，相应 \(u_\pm\) 的粗因子为 \(j_{\mathrm c}\)，其细频支撑分别为 \(U_\pm\setminus\{0\}\)。

令 \(a_{\mathrm c}=(0,0,1,-1)/\sqrt2\)，有 \(H_{\mathrm c}a_{\mathrm c}=-a_{\mathrm c}\)。对每个需要改号的单位细字符 \(\chi\)，同时翻转 \(j_{\mathrm c}\otimes\chi\) 和 \(a_{\mathrm c}\otimes\chi\) 的特征值。这两个正交方向原来的特征值相反，所以翻转对迹的改变量为零。不同细字符的配对正交，且零频从未被翻转。每个配对里的向量入口模至多 \(2/\sqrt n\)，故至多 \(2(M-1)\) 个配对总共只改变每个矩阵入口 \(O(M/n)\)。所得 \(Q_0\) 满足 \(Q_0j=j\)、\(Q_0u_\pm=\mp u_\pm\)、\(\operatorname{tr}Q_0=0\)，同时保留入口上界。

后续两次旋转及实际轨道接触只用这两组精确特征关系和入口上界，因而原严格入口 cap 与 \(E_{4T}\asymp T\) 均成立。正交共轭保迹，减 \(J\) 后两侧分别有 \(\operatorname{tr}K=-1\)、\(\operatorname{tr}(-K)=+1\)。因此把有限域的迹条件加进原抽象算子假设，仍不足以推出 R298 的亚线性能量界。

这个版本还有一个显式的卷积障碍。原细层核的对角为 \(+1/\sqrt{n/4}\)，所以张量起点的非根对角在两类粗点分别为 \(+1/\sqrt n\) 与 \(-1/\sqrt n\)。配对翻转、两次旋转和减 \(J\) 合计只改动非根子矩阵 \(o(n^{-1/2})\)，故这些对角的两种符号都留下来。卷积算子具有常对角，故本变体在任何坐标重排下都无法成为卷积，也不满足有限域 Paley 的逐点对角值。

### 卷积对常权陪集的限制

构造中 \(Kf_\pm=-D d_0\mp\zeta Rw\)，故 \((Kf_\pm)_0=\mp\zeta(c\sqrt2\eta+t\beta_0)=\mp1+o(1)\)。与 \((Pf_\pm)_0=1-1/n-g/\sqrt n\) 合用，得到两个测试行各自所需的标记抵消。

在大小 \(n\) 的任意有限 Abel 群上，若 \(K\) 是乘子模至多 1 的卷积，卷积核 \(k\) 对每个子群陪集 \(S\) 都满足 \(\left|\sum_{i\in S}k(i)\right|\le1\)。以 \(k(i)=n^{-1}\sum_{\chi}\sigma(\chi)\chi(i)\) 展开即可：只有子群的 \(n/s\) 个零化字符存活，每个存活内和模为 \(s=|S|\)。对根行使用 \(-S\) 给同一界。若同时有入口上界，则本构造的常权探针仅能给
\[
 |(Kf_\pm)_0|\le |K_{00}|+g\sqrt n/s=o(1),
\]
因为 \(s=n/M\asymp n^{2/3}\)。因此该常权陪集的标记抵消在卷积类中已被特征标正交排除。这一核对无需素性。一般非负权重和真实循环 Paley 的终端能量仍是独立问题。

### 有限域上少量异根陪集的任意权重

设 \(q\equiv1\pmod4\) 是奇素数幂，\(Q=(\mathbb F_q^\times)^2\)，\(n=|Q|=(q-1)/2\)。沿 R298 在 \(\widehat Q\) 用计数范数，在 \(Q\) 用单位 DFT。取 \(B\le Q\) 阶 \(m\)，并令 \(h\) 支撑在至多 \(L\) 个互异的 \(B^\perp\) 陪集上，排除含根的陪集 \(B^\perp\)。权重可任意，令 \(f=a e_0+h\)。给定名义扇区，\(P_{\mathrm{bad}}\) 为真实 Paley 符号的相反扇区投影，零频不进入相反扇区。两种侧别及两种相反扇区都可写为在满足 \(\chi(1-x)=-\delta\) 处投影，\(\delta\in\{-1,1\}\)。则
\[
 \|P_{\mathrm{bad}} f\|_2^2\ \ge\
 |a|^2\left[\frac12-\frac1n-
 \left(1+\frac1n\right)\frac{4L+16L^2}{m}\right].
\]
若另加任意余项 \(r\)，取方括号的正部开根、乘 \(|a|\)，再扣 \(\|r\|_2\)，即得 \(\|P_{\mathrm{bad}}(f+r)\|_2\) 的下界。

在每个谱陪集 \(cB\) 上，\(\widehat f(cb)=a/\sqrt n+\sum_{j=1}^L z_j(c)\xi_j(b)\)。其中 \(\xi_j\) 是相应支撑陪集对 \(B\) 的限制，互异且非平凡。允许系数 \(z_j(c)\) 在每个谱陪集独立自由选择，放宽原权重的拟合。对 \(B\) 的任意字符 \(\psi\)，记
\[
 S_\psi(c)=\sum_{b\in B}\psi(b)\chi(1-cb).
\]
在全域求和时，同一 \(b\) 的二平移内和为 \(q-1\)。若 \(b\ne b'\)，映射 \(c\mapsto (1-cb)/(1-cb')\) 在去掉 \(1/b'\) 后遍历除 \(b/b'\) 的域值，且比值与乘积有相同的二次特征。这给异项内和 \(-\chi(b/b')=-1\)。因此
\[
 \sum_{c\in\mathbb F_q}|S_\psi(c)|^2=qm-\left|\sum_{b\in B}\psi(b)\right|^2\le qm .
\]
同一 \(cB\) 上 \(|S_\psi|\) 不变，故对 \(Q/B\) 选一组代表后，\(\sum_{cB}|S_\psi(c)|^2\le q\)。

设 \(W_c=\{b\in B:\chi(1-cb)=-\delta\}\)。对 \(B\) 的任一字符 \(\psi\)，掩码偏差为
\[
 D_\psi(c)=\sum_{b\in W_c}\psi(b)-\tfrac12\sum_{b\in B}\psi(b)
 =-\tfrac{\delta}{2}S_\psi(c)-\tfrac12\psi(c^{-1})\mathbf1_{\{c\in B\}},
\]
其中最后的项只在 \(c\in B\) 时取值。结合 \(|u+v|^2\le2(|u|^2+|v|^2)\) 得
\(\sum_{cB}|D_\psi(c)|^2\le(q+1)/2=n+1\)。
截到 \(W_c\) 后，\(\xi_j\) 的 Gram 矩阵 \(G_c=(\sum_{b\in W_c}\overline{\xi_i(b)}\xi_j(b))_{ij}\) 为 \(mI/2+H_c\)，由偏差界有
\(\sum_c\|H_c\|_{\mathrm F}^2\le L^2(n+1)\)。
常向量与这些列的相关 \(v_{c,j}=\sum_{b\in W_c}\overline{\xi_j(b)}\) 有
\(\sum_c\|v_c\|^2\le L(n+1)\)，这里用到 \(\xi_j\) 非平凡。

若 \(G_c\succeq (m/4)I\)，在 \(W_c\) 拟合根常向量所能移除的平方能量至多
\[
 \frac{|a|^2}{n}\,v_c^*G_c^{-1}v_c
 \le \frac{|a|^2}{n}\,\frac4m\|v_c\|^2 .
\]
其余陪集各有 \(\|H_c\|_{\mathrm F}>m/4\)，数量至多 \(16L^2(n+1)/m^2\)。每个最多移除 \(|a|^2 m/n\)。R298 的 Paley 符号和为 \(-1\)（或反侧 \(+1\)），只有单位元处为零，两种符号各至少有 \(n/2-1\) 个点。用初始根常向量的这笔能量扣去两类投影预算，给出上式。

当 \(m\to\infty\)、\(L=o(\sqrt m)\) 时，单位根源的错误扇区范数至少 \(1/\sqrt2-o(1)\)。对于前面的两行机制，\((P+K)f_+\) 和 \((P-K)f_-\) 分别是两倍的相反扇区投影，且所在扇区正交，所以这种范数余量排除了少量异根陪集任意加权后仍使两行之和很小的办法。前述非循环构造各用 \(L=1\)、\(m=M\to\infty\)。这一结论适用于平方阶和非平方阶。上面写成有限域二平移证明，所需的二阶上界也可由下文的卷积 Parseval 直接给出。它约束的是根向量与整组非平凡角色的距离。旧的陪集界约束非负行在某类陪集中的多数质量，两者假设和结论不同。含根陪集的限制字符在 \(B\) 上是平凡角色，故这一步投影估计不适用；即使余项在标记处为零，也须另行处理这类主体。一般散开权重与 R298 终端能量界仍开放。 [既有陪集质量界](../roadmaps/delayed-window-dual-cosets.md)

### 四阶矩筛加强

沿用同一 \(B,m,L,a,f\) 与相反扇区，假设 \(L\le m/4\)。协调端复核四阶矩筛给出另一个下界
\[
 \|P_{\mathrm{bad}}f\|_2^2\ \ge\
 |a|^2\left[\frac12-O\!\left(\frac1n+\frac{L}{m}
                 +\frac{L^3}{m^2}+\frac{L^2}{\sqrt q}\right)\right],
\]
常数绝对。可与上面的二平移界取优。特别地 \(m\to\infty\) 且 \(L=o(\min\{m^{2/3},q^{1/4}\})\) 时，下界为 \(|a|^2(1/2-o(1))\)。若 \(m\asymp q^{1/3}\)，允许 \(L=o(q^{2/9})\)。两个版本的支撑都只取异根陪集。

令 \(v_b=(\overline{\xi_j(b)})_{j=1}^L\)、\(A(c)=\sum_{b\in B}\chi(1-cb)v_bv_b^*\)。用上节的掩码展开可得
\[
 G_c=\frac m2 I-\frac{\delta}{2}A(c)-
      \frac12\mathbf1_{\{c\in B\}}v_{c^{-1}}v_{c^{-1}}^* .
\]
最后一项的算子范数至多 \(L/2\)。因此 \(\|A(c)\|_{\mathrm{op}}\le m/4\) 即给 \(G_c\succeq(m/4)I\)。好陪集仍用二平移给 \(O(|a|^2 L/m)\) 的常向量拟合成本。

展开 \(\sum_{c\in\mathbb F_q}\operatorname{tr}(A(c)^4)\)。每个 \((b_1,b_2,b_3,b_4)\) 的迹系数是四个环状内积的乘积。若各位置均为偶重，完全二次特征和的绝对值至多 \(q\)。这类四元组由三种配对所覆盖，每种的迹系数绝对和至多
\[
 L^2\sum_{b,b'\in B}|\langle v_b,v_{b'}\rangle|^2=m^2L^3 .
\]
其中相邻配对给 \(L^2|\langle v_b,v_{b'}\rangle|^2\)，交错配对给四次方并用 \(|\langle v_b,v_{b'}\rangle|\le L\)。等号来自 \(\sum_b v_bv_b^*=mI\)。

其余四元组的多项式 \(\prod_i(1-c b_i)\) 有奇重根。保留奇重根得正次数的平方自由部分，非零常数因子不改绝对值。对这一部分用有限域二次特征的 Weil 界，得 \(3\sqrt q\)；补回去掉的偶重零点改变至多 2。设实对称矩阵 \(N_{bb'}=|\langle v_b,v_{b'}\rangle|\)，全部迹系数的绝对和恰为 \(\operatorname{tr}(N^4)\le(\operatorname{tr}(N^2))^2=m^4L^2\)。所以
\[
 \sum_{c\in\mathbb F_q}\operatorname{tr}(A(c)^4)
 \ll q m^2 L^3+\sqrt q\,m^4L^2 .
\]
[Weil 界的有限域表述，定理 A.1](https://link.springer.com/article/10.1007/s40879-021-00521-5)

\(c\) 乘 \(B\) 只使 \(A(c)\) 对角酉共轭。\(\operatorname{tr}(A(c)^4)\) 非负，且至少为 \(\|A(c)\|_{\mathrm{op}}^4\)，故 \(\|A(c)\|_{\mathrm{op}}>m/4\) 的陪集数至多为上式除以 \(m(m/4)^4\)。乘每坏陪集最大损失 \(|a|^2m/n\)，得坏陪集成本 \(O(|a|^2(L^3/m^2+L^2/\sqrt q))\)。与好陪集成本以及两侧相反扇区的点数下界合并，即得加强式。

#### 四相桶的精确有限核对

取 \(4\mid m\)、\(L=3\)，三列为 \(B\) 上三个非平凡四次角色。对每个谱陪集 \(cB\)，按子群生成元指数模 \(4\) 将相反符号分成四桶，桶数为 \(N_0,\ldots,N_3\)。根振幅先取 \(1\)。拟合后的四个相位残差 \(r_i\) 满足 \(\sum_i r_i=4\)，且这就是三个非平凡角色给出的全部线性约束。四桶非空时，Cauchy–Schwarz 给 \(\inf\sum_i N_i|r_i|^2=16/\sum_i 1/N_i\)，取 \(r_i\) 与 \(1/N_i\) 成比例即取到。有空桶时可把残差全留在空桶，最小值为零。

协调端用八个明确的有限域复核，包含非平方扩域。令 \(m\) 为 \(n\) 的最小不小于 \(64\) 的四倍数因子，沿 R298 的整数符号例程生成 \(\chi(1-g^{2k})\)。对 \(c=0,\ldots,n/m-1\)，枚举 \(c+j(n/m)\)、\(0\le j<m\)，用 Fraction 精确相加各谱陪集的最小残差后除以 \(n\)。下表只四舍五入展示结果，两个符号栏互换即对应另一侧。选择这些域和 \(m\) 的规则是协调端的复核参数。

| \(q\) | \(m\) | 相反点取 \(\chi=+1\) | 相反点取 \(\chi=-1\) |
|---:|---:|---:|---:|
| 1009 | 72 | 0.4723083639 | 0.4694986242 |
| 10009 | 556 | 0.4974846392 | 0.4974012885 |
| 100049 | 104 | 0.4848078739 | 0.4844911021 |
| \(103^2\) | 68 | 0.4774719486 | 0.4716556794 |
| \(317^2\) | 212 | 0.4882345341 | 0.4888468990 |
| \(1009^2\) | 72 | 0.4774840798 | 0.4781132293 |
| \(3^{10}\) | 244 | 0.4921921508 | 0.4921952951 |
| \(17^3\) | 1228 | 0.4982037991 | 0.4988452598 |

\(17^3\) 的两个精确分数依照表中列序为 \(102762318/206265625\) 与 \(186992640/374850991\)。

### 不要求子群的分离区间版

仍取任意合格奇素数幂、\(n=(q-1)/2\) 和真实 Paley 错误掩码。令 \(m=\lfloor n^{1/3}\rfloor\)、\(f=a e_0+h\)，其中 \(|a|\) 有固定正下界，\(\|h\|_1=O(\sqrt n)\)。假设 \(h\) 支撑在固定个数 \(R\) 的循环区间内，半径至多 \(C n/m\)，且中心彼此及与 \(0\) 的循环距离至少 \((\log n)^6 n/m\)。对任意实或复权重，
\[
 \|P_{\mathrm{bad}}f\|_2\ \ge\ |a|\bigl(1/\sqrt2-o(1)\bigr)
\]
在两侧均成立。这里的区间分离是渐近条件。

**任意谱窗口。** 令 \(B\subset Q\) 为任意大小 \(m\) 的集合。令 \(U\) 的列为 \(\mathbb C^B\) 中子空间 \(V\) 的计数正交基，\(\lambda_b=\sum_j|U_{bj}|^2\)、\(\ell=\max_b\lambda_b\le1/4\)，并令 \(r=(I-UU^*)\mathbf1\)。对 \(c\in Q\)，用 \(D_c\) 表示选中 \(cb\) 为错误点的对角投影，令
\[
 A_c=U^*\operatorname{diag}\bigl(\chi(1-cb)\bigr)U .
\]
完整二平移的同一内和也适用于矩阵或向量系数。对于任意这类系数 \(Y_b\)，把 Frobenius 或欧氏范数记作 \(\|\cdot\|_{\mathrm H}\)，有
\[
 \sum_{c\in\mathbb F_q}
       \left\|\sum_{b\in B}\chi(1-cb)Y_b\right\|_{\mathrm H}^2
   =q\sum_b\|Y_b\|_{\mathrm H}^2-\left\|\sum_b Y_b\right\|_{\mathrm H}^2 .
\]
取 \(Y_b\) 为 \(U\) 第 \(b\) 行的外积，得
\[
 \frac1n\sum_{c\in Q}\|A_c\|_{\mathrm F}^2
 \le(q/n)\sum_b\lambda_b^2 .
\]
\(\|A_c\|_{\mathrm{op}}>1/4\) 的坏窗口比例为 \(O(\sum_b\lambda_b^2)\)。其余窗口内，掩码的一半常项给 \(I/2\)，符号项及零位修正的范数分别不超过 \(1/8\) 和 \(\ell/2\)，故 \(U^*D_cU\succeq I/4\)。

与 \(V\) 拟合前可把 \(\mathbf1\) 换成 \(r\)，因为两者之差在 \(V\) 内。\(U^*r=0\) 消掉掩码的常项。再对 \(Y_b=r_b U_{b,\cdot}^*\) 用二平移，且每个 \(b\) 只有一个 \(c\in Q\) 满足 \(cb=1\)，得
\[
 \frac1n\sum_{c\in Q}\|U^*D_cr\|^2\ll \ell\|r\|^2 .
\]
对所有 \(c\) 的 \(\|D_cr\|^2\) 取均值，得到 \((|\mathrm{wrong}|/n)\|r\|^2\)，因为每个 \(cb\) 遍历 \(Q\)。好窗口可拟合掉的平方能量至多 \(4\|U^*D_c r\|^2\)，坏窗口最多扣 \(\|r\|^2\)。所以掩码上从 \(\mathbf1\) 到 \(V\) 的平均最小平方距离至少
\[
 \|r\|^2\left[\frac12-O\!\left(\frac1n+\ell+\sum_b\lambda_b^2\right)\right].
\]
如果每个窗口的 \((\widehat h(cb))_{b\in B}\) 都可由 \(V\) 逐点近似到绝对误差 \(\varepsilon_n\)，则把所有窗口堆叠，每个全谱点恰计 \(m\) 次。除以 \(\sqrt m\) 后应用三角不等式，得到
\[
 \|P_{\mathrm{bad}}f\|_2
 \ \ge\ |a|\frac{\|r\|}{\sqrt m}
     \sqrt{\left[\frac12-O\!\left(\frac1n+\ell+\sum_b\lambda_b^2\right)\right]_+}
           -\sqrt n\,\varepsilon_n .
\]
这里对所有 \(c\in Q\) 取平均，拟合始终使用各窗口内的真实错误掩码。协调端以 \(q=97\)、不含 \(1\) 的首 16 个平方点和一列前八项 \(1/4\)、后八项 \(-1/4\) 的 \(U\) 做精确有理核对。重叠计数与两笔二平移矩均通过。此项只检验任意窗口的归一化。

**分离区间应用。** 取真正的长度 \(m\) 谱窗口 \(b_l=g^{2l}\)、\(0\le l<m\)，令 \(t_l=l/(m-1)\)。对中心 \(x_j\) 的区间，使用向量子空间
\[
 V_j=\bigl\{(e^{2\pi i x_j l/n}\,P(t_l))_{l=0}^{m-1}:\deg P\le d\bigr\},
 \qquad d=\lceil C_0\log n\rceil,\qquad V=\sum_{j=1}^R V_j .
\]
在单位 DFT 中，平移窗口 \(cB\) 只改变每个物理点的系数相位。在第 \(j\) 个区间内取满足 \(|i-x_j|\le Cn/m\) 的循环代表，额外因子 \(e^{2\pi i(i-x_j)l/n}\) 的指数自变量在整个网格上绝对值有界。Taylor 截断至 \(d\) 给逐项误差 \(O(n^{-6})\)；乘系数和 \(\|h\|_1/\sqrt n=O(1)\)，所有 \(cB\) 统一有 \(\varepsilon_n=O(n^{-6})\)。

令 \(\|P\|_m^2=m^{-1}\sum_l |P(t_l)|^2\)。Markov 导数界经区间缩放给 \(\|P'\|_\infty\ll d^2\|P\|_\infty\)，复多项式可在待估点转相位后取实部。于是 \(|P|\) 在最大点附近长度 \(\gg d^{-2}\) 的区间内至少为峰值的一半。\(m\gg d^2\) 时，该区间有 \(\gg m/d^2\) 个网格点，故 \(\|P\|_\infty\ll d\|P\|_m\)。[Markov 导数界](https://people.tamu.edu/~terdelyi/papers-online/MCP.pdf#page=1)

对两个不同载波，几何和的任意部分和模至多 \(O(n/\mathrm{dist}(x_j,x_k))\)。\(P\overline Q\) 的最大值和总变差由 Markov 界合计支付 \(O(d^4\|P\|_m\|Q\|_m)\)，其中共轭按实变量上的复系数多项式理解。Abel 求和因而给归一交叉内积的界
\[
 O\!\left(\frac{d^4 n}{m\,\mathrm{dist}(x_j,x_k)}\right)\|P\|_m\|Q\|_m .
\]
常向量对应零载波和常多项式，用同一估计。中心的分离和固定 \(R\) 使各 \(V_j\) 的和范数与各项平方范数和相差 \(1+o(1)\)，并给 \(\|\Pi_V\mathbf1\|/\sqrt m=o(1)\)。逐点使用 \(|P(t_l)|\ll d\|P\|_m\) 后对 \(R\) 项用 Cauchy–Schwarz，得 \(\ell=O(R d^2/m)\)。因 \(\sum_b\lambda_b=\dim V\le R(d+1)\)，有 \(\sum_b\lambda_b^2=O(R^2d^3/m)\)。将这些估计和 \(\|r\|/\sqrt m=1-o(1)\) 代回窗口界，即得区间结论。

窗口只要求 \(m\) 个不同谱点，不要求 \(m\mid n\)。需要的二阶上界也可由下文的卷积 Parseval 给出。例如有限点 \(q=10000121\) 的 \(n=5000060\) 与本节的 \(m=170\) 不整除，也能定义该窗口。这里没有把该样本代入渐近区间分离结论。一般散开权重仍超出这个排除的范围。

### 二阶投影与四阶完成和的输入

**二阶投影只需卷积和入口界。** 令 \(Q\) 为任意有限 Abel 谱群，\(|Q|=n\)，卷积符号为 \(s\)，计数卷积核为
\(k_i=n^{-1}\sum_{a\in Q}s(a)i(a)\)，其中 \(i\in\widehat Q\)。对任意集合 \(B\subseteq Q\)，取欧氏或 Frobenius 范数的系数 \(Y_b\)。在 \(c\) 上 Fourier 展开并应用 Parseval，得到精确关系和上界
\[
 \begin{aligned}
 \sum_{c\in Q}\left\|\sum_{b\in B}s(cb)Y_b\right\|^2
 &= n\sum_{i\in\widehat Q}|k_i|^2
          \left\|\sum_{b\in B}\overline{i(b)}Y_b\right\|^2\\
 &\le n^2\|k\|_\infty^2\sum_{b\in B}\|Y_b\|^2
 \le(2n+1)\sum_{b\in B}\|Y_b\|^2 .
 \end{aligned}
\]
最后一步使用同一个 Paley 数值入口上限。若 \(B\) 是阶 \(m\) 的子群且 \(Y_b=\psi(b)\)，则模在同一 \(cB\) 上不变，故除以 \(m\) 后得到相同的 \(2n+1\) 陪集预算。此前二阶投影只用了上界；任意窗口、常向量相关和异根陪集的二阶证明都可据此在抽象卷积反射上成立。仍保留单位元处唯一零值、其余符号为 \(\pm1\) 及迹为 \(\pm1\)，以处理单点零位和计数错误点。分离区间版在循环群上沿用这一上界及原几何窗口。抽象版的二阶论证不要求有限域完整二平移的负交叉项。

**四阶非偶重完成和需要额外输入。** 取趋大的素数 \(p\equiv1\pmod4\)、\(n=4p\)，在 \(\mathbb Z_4\times\mathbb Z_p\simeq\mathbb Z_n\) 上固定
\[
 \sigma=(1,1,-1,1),\qquad \tau(v)=\chi_p(v)\ (v\ne0),\quad
 \tau(0)=-1 .
\]
令 \(s(u,v)=\sigma(u)\tau(v)\)，并把 \(s(0,0)=-1\) 改成 \(0\)。符号偶，零点唯一，符号和为 \(2(-1)+1=-1\)。所以所得卷积 \(K\) 实对称、\(K\mathbf1=0\)、\(K^2=P\)，常对角为 \(-1/n\)，迹为 \(-1\)；反侧取反。

\(\sigma\) 的四项归一反变换均为 \(\pm1/2\)。对 \(\tau\)，Legendre 特征延零的未归一 Fourier 系数在非零频模相同，因频率缩放只差一个符号，且零频为零。Parseval 给每个非零频的模为 \(\sqrt p\)，再改零位得归一反变换的模至多 \((\sqrt p+1)/p\)。张量加上最终单个符号修正给
\[
 \|k\|_\infty\le \frac{1}{\sqrt n}+\frac3n
      <\frac{\sqrt{2n+1}}{n}
\]
对充分大 \(p\) 成立。四个互异平移取 \((j,0)\)、\(j=0,1,2,3\)。当 \(v\ne0\)，乘积为 \(\prod_{j}\sigma(j)\tau(v)^4=-1\)；当 \(v=0\)，乘积中有一项为零。故
\[
 \sum_{u,v}\prod_{j=0}^3s(u+j,v)=-4(p-1)=-n+4 .
\]
这排除了仅用循环性、逐点 Paley 对角、迹和入口上限来导出对所有四个互异平移的 \(O(\sqrt n)\) 界。四阶筛中的有限域非偶重完全和因此是比二阶投影额外的输入。协调端用 \(p=17,101\) 的整数符号另核了符号和及四移和。

**该循环模型的真实冷能量有界。** \(s\) 在细坐标乘任意非零平方下不变，故对偶物理群中的卷积也对该缩放等变。单位根和初值固定，实际迭代在四个粗坐标分别对应的平方、非平方细类上常值，共八类，类大小 \((p-1)/2\asymp n\)。记 \(\mu_t=\langle j,\Phi(x_t)\rangle/2\)。八类的总能量至多 \(C\|x_t\|_1^2/n\le C'\mu_t^2\)。剩下四个细零单点，原根递推同样适用入口上界
\[
 |x_t(i)|\ll\sum_{s<t}2^{s-t}\mu_s,\qquad
 |x_t(i)|^2\ll\sum_{s<t}2^{s-t}\mu_s^2 .
\]
后一式用权重总和至多一。完整中点能量式给 \(\sum_{t\le b}\mu_t^2\le b+1\)，故 \(\sum_{t\le b}E_t\ll b\)。对 \(s\le b/2\)，非扩张比较给 \(\|x_s\|\le\|x_{t+s}\|+\|x_t\|\)；在 \(0\le t\le b-s\) 平均平方，得 \(E_s=O(1)\)。对 \(b/2<s\le b=4T\)，把 \(s\) 拆成两个不超过 \(b/2\) 的整数前缀，再用同一比较，得 \(M_b=O(1)\)。因此这个循环模型同时具有失效的四阶完成界和有界真实冷能量。上面非循环构造的线性能量是另一项诊断。

### 真实 Abel 轨道的双宽度异号卷积

本段回到实际有限域 Paley 的真冷轨道。保留两侧、零起点、单位软标记和零体部底板。对整数 \(h\ge2\)，记 \(F_h,X_h\) 为归一的无限 Abel 激活均值和状态均值，权重 \((1-\rho_h)\rho_h^t\)、\(\rho_h=1-1/h\)，并记
\[
 a_h=(h-1)/(h+1),\qquad
 \mu_h=\langle j,F_h\rangle/2,\qquad
 U_h^\pm=(F_h\pm X_h)/2,\qquad P=I-jj^* .
\]
零起点的 Abel 移位给 \(X_h=a_h K F_h\)，逐点有 \(|X_h|\le F_h\)。所有 \(X_h\) 均去均值，因此
\(\pi_h^\pm=U_h^\pm/(\sqrt n\,\mu_h)\) 和 \(\pi_h=F_h/(2\sqrt n\,\mu_h)\) 都是概率。带权中点能量恒等式和 Jensen 给 \(\mu_h\le1\)。另有统一的正下界
\[
 \mu_h\ \ge\ \frac{a_h}{\sqrt{q/n}+a_h/\sqrt n}.
\]
事实上，\(KX_h=a_h PF_h\) 的根坐标至少为 \(2a_h(1-\mu_h/\sqrt n)\)，而 R298 的入口界和 \(\|X_h\|_1\le2\sqrt n\,\mu_h\) 将其模限制在 \(2\mu_h\sqrt{q/n}\) 内。

**两种有符号方向。** 对任意 \(h,k\ge2\) 及平移 \(T_d\)（取 \(T_d f(i)=f(i-d)\)），用实际卷积的交换性、\(K=K^*\)、\(K^2=P\)，逐项展开得
\[
 \langle U_h^\pm,T_d U_k^\mp\rangle
 =a_ha_k\mu_h\mu_k+\frac14\bigl[
 (1-a_ha_k)\langle F_h,T_d F_k\rangle
 \ \pm(a_h-a_k)\langle KF_h,T_d F_k\rangle\bigr].
\]
写 \(C=\langle F_h,T_d F_k\rangle\ge0\)。交叉项的模同时不超过 \(C/a_h\) 与 \(C/a_k\)，因为第二种估计可先把 \(K\) 移到 \(F_k\) 上。在 \(a_h\ge a_k\) 时，\(1-a_k/a_h\le1-a_ha_k\)，反序同理。因而括号中的整个剩余项逐点介于 \(0\) 与 \(2(1-a_ha_k)C\) 之间。令 \(\check\pi(d)=\pi(-d)\)，则
\[
 \pi_h^\pm*\check\pi_k^\mp=a_ha_k\,\mathrm{Unif}+(1-a_ha_k)\nu_{h,k}^{\pm},
 \qquad 0\le\nu_{h,k}^{\pm}(d)\le 2(\pi_h*\check\pi_k)(d),
\]
其中 \(\nu_{h,k}^{\pm}\) 为概率。同宽时 \(\nu_{h,h}^{\pm}=\pi_h*\check\pi_h\)，总变差距离至多 \(1-a_h^2=4h/(h+1)^2\)。跨宽度版本同样保留各自的有符号交叉项。

取任意 \(I,J_0\subset\mathbb Z_n\)、\(D=I-J_0\)。独立抽取的一对 \(I,J_0\) 位置，其差落在 \(D\)，因而
\[
 \pi_h^\pm(I)\pi_k^\mp(J_0)
 \le \frac{|D|}{n}
   +\min\!\left(1-a_ha_k,\
       \frac{2(1-a_ha_k)\|F_h\|_2\|F_k\|_2|D|}
            {4n\mu_h\mu_k}\right).
\]
第二项用 \(\nu\) 的点态上界和 Cauchy–Schwarz。这里同时控制不同宽度的实际两行。旧的任意近纯双行读数以其平方范数误差给差集界。 [旧双行差集不等式 (6)](../roadmaps/delayed-window-dual-cosets.md#the-pair-on-translated-sumsets)

在 \(d=0\) 时把两方向相加。标记坐标有 \(F_h(0)^2-X_h(0)^2\ge4\)，由凸性或双曲标记因子的 Cauchy–Schwarz，故每个 \(h\) 上 \(U_h^+(0)U_h^-(0)\ge1\)。两方向的根接触之和由算术几何平均至少为 \(2\)。消去常数模后得到
\[
 \langle PF_h,PF_k\rangle
 \ge \frac{4(1-\mu_h\mu_k)}{1-a_ha_k}.
\]
例如 \(h\le k\) 时右端至少为 \((h+1)(1-\mu_k)\)。因此晚窗缺额约束它与实际早窗中心化激活的接触。一般散开项还缺素数算术估计。

**原终端能量的双宽度充分条件。** 令 \(b=4T\)、\(2\le h\le b\)、\(M_b=\max_{t\le b}E_t\)，记真实混合接触 \(C_{h,b}=\langle PF_h,PF_b\rangle\)。Abel 中点恒等式和 Jensen 给
\[
 1-\mu_b^2\ \ge\ \frac{\operatorname{Av}_b E_t}{2(b-1)}.
\]
又 \(\mu_h\le1\) 给 \(1-\mu_b^2\le2(1-\mu_h\mu_b)\)。用上面的根接触、\(1-a_h a_b\asymp h^{-1}\)，以及 R303 的 \(M_b\ll\operatorname{Av}_b E_t\)，得到
\[
 E_b\le M_b\ \ll\ \frac{b}{h}\,C_{h,b}.
\]
因此在 \(h=\lceil T^\alpha\rceil\)、\(1/2<\alpha\le1\) 的某个原 Abel 宽度，若统一证明 \(C_{h,b}=O(h/\sqrt T)\)，便得到 R298 的终端能量界。在真素数上，\(C_{h,b}=o(h/\sqrt T)\) 给出已知的第一关能量充分条件 \(E_b=o(\sqrt T)\)。

两宽度的标记激活均为 \(O(1)\)。例如把根递推的绝对值取 Abel 平均，由零起点移位得 \(\operatorname{Av}_h|x_t(0)|\le a_h\operatorname{Av}_h|(K\Phi(x_t))(0)|\le2a_h\sqrt{q/n}\,\mu_h\)，而 \(\Phi(x_t)(0)\le2+|x_t(0)|\)。对 \(h\gg\sqrt T\)，可从 \(C_{h,b}\) 扣除标记乘积的 \(O(1)\)。在非负乘积 \(\langle F_h,F_b\rangle\) 中，任一因子不超过 \(u/\sqrt n\) 的部分用另一因子的 \(\ell^1\) 范数支付 \(O(u)\)；故 \(u=o(h/\sqrt T)\) 的低幅部也可扣除，同时保留原常数模扣款 \(4\mu_h\mu_b\)。真正待证的仍是剩余的真轨道混合接触上界。R302 用有限权重研究过相关的混合接触；此处两个宽度都使用无限 Abel 平均。 [R303 的 Abel 能量比较](../../research/gpt-review-abel-sign-cone-303.md) · [R302 的第一关充分条件](../../research/gpt-independent-audit-302.md#verdict)

**精确扣除早宽缺额与双根超额。** 对同一 \(b,h\)，记
\[
 A=(1-a_ha_b)C_{h,b}/4,\qquad
 R_0=\bigl(F_h(0)F_b(0)-X_h(0)X_b(0)-4\bigr)/4 .
\]
由上面的根接触 \(R_0\ge0\)。两种异号零平移相关之和是 \(2\mu_h\mu_b+2A\)，其中根项恰为 \(2+2R_0\)。逐项分账给出
\[
 A-(1-\mu_h)-R_0
 =\mu_h(1-\mu_b)
   +\frac12\sum_{i\ne0}
       \bigl(U_h^+(i)U_b^-(i)+U_h^-(i)U_b^+(i)\bigr)
 \ \ge\ \mu_h(1-\mu_b).
\]
早宽缺额以其实际值扣除，根超额也完整扣除。由于 \(\mu_h\) 有绝对正下界、\(1-\mu_b^2\le 2(1-\mu_b)\)，上面的 Abel 中点和前缀比较直接给出
\[
 E_b\le M_b\ll b\bigl[A-(1-\mu_h)-R_0\bigr].
\]
因此带符号剩余额的 \(O(T^{-1/2})\) 上界足以得到 R298 的 \(E_b=O(\sqrt T)\)。真素数上的 \(o(T^{-1/2})\) 上界给第一关所用的 \(E_b=o(\sqrt T)\)。同宽 \(h=b\) 时，非根成本简化为 \(\sum_{i\ne0}U_b^+(i)U_b^-(i)\)。剩余额的算术上界仍待证，未扣款的 \(A\) 混有早宽缺额。

**真素数上的负 Fourier 系数。** 协调端以 \(p=769\)、原根 \(11\)、\(n=384\)、\(T=8\)、R303 原对数窗 \(h=6\) 复核指数 \(184\)。时间权重以 \(1-\rho_h\) 归一；下表的空间 DFT 采用未除 \(\sqrt n\) 的系数。在两侧直接从零做 \(N=40h=240\) 步 192 位 Arb/Acb 递推，并分别累计 \(F\) 与 \(X\)。每步取区间中点，用 \(R_{t+1}\le R_t+\sqrt n\max_i\operatorname{rad}(G(\mathrm{mid}_t)_i)\) 通过非扩张性传播计数 \(\ell^2\) 半径。对 \(F\) 和 \(X\) 的未算尾均用 \(\rho_h^N\sqrt{2(N+h-1)+4}\)。变换至该系数后，尾界和累计轨道误差共小于 \(4.33\cdot10^{-17}\)；下列区间还包括已算项的舍入误差。该系数的虚部由符号、状态和激活的偶性恰为零。

| 物理侧 | \(\widehat F_h[184]\) | \(\widehat U_h^+[184]\) | \(\widehat U_h^-[184]\) |
|---|---|---|---|
| 普通 | \((-0.077253,-0.077251)\) | \((-0.011037,-0.011035)\) | \((-0.066217,-0.066215)\) |
| 反侧 | \((-0.077253,-0.077251)\) | \((-0.066217,-0.066215)\) | \((-0.011037,-0.011035)\) |

实际符号在该指数为 \(-1\)（普通侧），且复核了 \(\widehat X_h=a_h s\widehat F_h\)。因此两侧的两条非负实际行都可有严格负的无限 Abel Fourier 系数；这直接排除了把其谱作逐项非负量使用的简化。 [Abel 归一及尾估计](../../research/gpt-review-abel-sign-cone-303.md)

### 真实三行的奇偶带权进程

仍使用真实有限域 Paley 零底板轨道及无限 Abel 权重。把物理索引写作 \(\mathbb Z_n\)，谱群 \(Q\) 通过平方原根标号。设 \(\epsilon\) 为物理侧，\(s_\epsilon(a)=\epsilon\chi(1-a)\)。对三条概率行 \(\pi_{h_j}^{\sigma_j}\)，记 \(\Phi_j\) 为其未单位化 Fourier 变换，\(\Psi_j=\widehat\pi_{h_j}\) 为对应激活概率的变换。由实际 Abel 恒等式，
\[
 \Phi_j=(1+\sigma_j a_{h_j}s_\epsilon)\Psi_j,\qquad \Phi_j(1)=1 .
\]
对 \(a\notin\{1,-1\}\)，因为 \((1-a)(1+a)(1-a^2)=(1-a^2)^2\)，真符号满足 \(s_\epsilon(a)s_\epsilon(-a)s_\epsilon(a^2)=\epsilon\)。若 \(\sigma_1\sigma_2\sigma_3=-\epsilon\)，三处至少一处属错误符号，因此那一因子的乘子至多为相应的 \(1-a_{h_j}\)，其余两个乘子至多为 \(2\)。

在真实概率行上取
\[
 \mathcal P=\sum_{\substack{i+j=2k\\\text{于 }\mathbb Z_n}}
      (-1)^j\,\pi_{h_1}^{\sigma_1}(i)\pi_{h_2}^{\sigma_2}(j)
              \pi_{h_3}^{\sigma_3}(k).
\]
用有限 Fourier 正交展开等式 \(i+j=2k\)。因 \(-1\) 对应谱索引 \(n/2\)，奇偶权把第二条 Fourier 行从 \(a\) 移至 \(-a\)，第三条在 \(a^2\) 取共轭。单位元与二阶元的两项分别为 \(\Phi_2(-1)\) 和 \(\Phi_1(-1)\)，故
\[
 n\mathcal P-\Phi_1(-1)-\Phi_2(-1)
 =\sum_{a\ne\pm1}\Phi_1(a)\Phi_2(-a)\overline{\Phi_3(a^2)} .
\]
逐点用错扇区乘子上界、\(|\Psi_3|\le1\) 及 Cauchy–Schwarz，得到
\[
 \left|n\mathcal P-\Phi_1(-1)-\Phi_2(-1)\right|
 \le 4\max_j(1-a_{h_j})\,\|\Psi_1\|_2\,\|\Psi_2\|_2
 \ll\frac{\sqrt{(1+M_{h_1})(1+M_{h_2})}}{\min_j h_j}.
\]
末项用计数 Parseval 给 \(\|\Psi_j\|_2=\|F_{h_j}\|_2/(2\mu_{h_j})\)，再用 Abel 前缀能量比较与 \(\mu_h\) 的绝对正下界。三行的空间权重可散开；上式逐侧保留对应的禁用符号三元组。

旧的子群论证使用过同一 \(-a,a^2\) 符号律来计数错误点。此次核对在旧的子群、双行差集和相关路线说明中只找到这一符号律和相邻的两行估计，未找到对真实三条加权行写出的这条进程恒等式。上一节的循环模型也能说明该点态输入的额外性：以加法表示其谱群，对 \(v\ne0\)，\(a=(u,v)\) 上的三项 \(a,a+(2,0),2a\) 乘积为 \(-\chi_p(2v)\)，因而在 \(2v\) 为平方处违反普通侧符号乘积 \(+1\)。此例只检验符号输入。 [既有子群符号律](../../research/subgroup-modes.md#compression-to-frequency-cosets) · [旧两行陪集计数](../roadmaps/delayed-window-dual-cosets.md#single-cosets-and-prime-odd-order-subgroups)

**有限诊断。** 固定标签 \((+,-,+)\) 和宽度 \((h,b,b)\)，其中 \(h=\lceil T^{3/4}\log(2+T)/2\rceil\)、\(b=4T\)。该标签在普通侧为禁用三元组，在反侧为允许三元组。协调端用 binary64 在真实零起点轨道上把每个宽度截到 \(40h\) 或 \(40b\)，分别用三项 Fourier 和及物理卷积采样重算中心化进程；反侧由精确的轨道反射交换 \(U^+\)、\(U^-\)。两种读法逐行相差小于 \(10^{-12}\)。真双宽度的已扣剩余额用前述有符号恒等式交叉复核，在反侧取同值。下表的读数均乘 \(\sqrt T\)。

| 域 | 普通侧中心化奇偶进程 | 反侧中心化奇偶进程 | 双宽度已扣剩余额 |
|---:|---:|---:|---:|
| 10009 | 0.013482699 | 0.128125121 | 0.151045354 |
| \(103^2\) | 0.067307794 | 0.097623713 | 0.317433984 |
| 100049 | 0.002958477 | 0.058258592 | 0.130628965 |
| \(317^2\) | 0.028397560 | 0.047645187 | 0.325321803 |
| \(17^3\) | 0.019860471 | 0.161978220 | 0.163434712 |

前两对的反侧素数读数均高于配对平方阶，故原始读数未通过这次独立判别筛。禁用三元组的真实加权上界仍成立。尚缺把该进程控制转成原有符号剩余额上界的等式或不等式，第一关和 R298 的终端估计均仍开放。

### 双宽度权重下逐角色完成的预算

在同一个真实 \(Q\) 上固定四个互异 \(b_j\in Q\)，令
\(\Xi(a)=\prod_{j=1}^4s_\epsilon(ab_j)\)、\(W(a)=\Psi_h(a)\overline{\Psi_b(a)}\)。\(W\) 的 Fourier 展开系数来自概率 \(\pi_h*\check\pi_b\)，绝对总和为 \(1\)。

每个 \(Q\) 上的角色 \(\xi\) 可延拓到 \(\mathbb F_q^\times\)。将 \(Q\) 的指示函数用 \((1+\chi)/2\) 展开，得到两个完全角色和。取阶 \(q-1\) 的乘法角色 \(\eta\)，其多项式可写为
\(x^r\prod_j(1-xb_j)^{(q-1)/2}\)，其中 \(r\in\{0,\ldots,q-2\}\) 包括该次延拓及平方掩码。四个不同非零根的指数为 \((q-1)/2\)，故 Weil 界所需的非幂条件成立，而且不同根至多五个。补去或补回 \(x=0\) 只产生 \(O(1)\) 改动。由此逐角色有 \(\left|\sum_{a\in Q}\xi(a)\Xi(a)\right|\ll\sqrt q\)。连续使用绝对值和系数总量 \(1\)，就只得到 \(\left|\sum_{a\in Q}W(a)\Xi(a)\right|\ll\sqrt q\)。[乘法角色 Weil 界，定理 A.1](https://link.springer.com/article/10.1007/s40879-021-00521-5)

另一方面，\(|\Xi|\le1\) 和 Cauchy–Schwarz 直接给
\[
 \left|\sum_{a\in Q}W(a)\Xi(a)\right|
 \le \|\Psi_h\|_2\|\Psi_b\|_2
 \ll \sqrt{(1+M_h)(1+M_b)}
 \ll \sqrt{hb}\le O(T).
\]
这里 \(2\le h\le b=4T\)。这些上界的尺度仍超出 \(h/\sqrt T\) 的原混合接触预算。逐角色完成加 Fourier 系数总量 \(1\) 在此没有支付该预算；上面的真加权和实际有多大仍待估计。这里的四移发生在位置符号，R302 中逐个估计的有序 Jacobi 列四元组是另一项对象。 [R302 的绝对包络分析](../../research/gpt-independent-audit-302.md#exact-clip-subtraction-and-tensor-obstruction)

### 同刻异号重叠的正密度位移判据

在两侧实际零起点冷轨道上，保留原零体底板和全软标记。令 \(\Phi_t=\Phi(x_t)\)、\(A_t^\pm=(\Phi_t\pm x_t)/2\)、\(v_t=x_{t+1}-x_t\)。对物理位移 \(d\)，令 \(C_t(d)=\langle A_t^+,T_d A_t^-\rangle\)、\(Z_t=x_t-T_dx_t\)。由于符号偶且标记在根，真轨道和激活均为物理反演偶，故 \(C_t(d)=C_t(-d)\)。展开两种符号给
\[
 \langle\Phi_t,T_d\Phi_t\rangle-\langle x_t,T_dx_t\rangle
 =2(C_t(d)+C_t(-d))=4C_t(d).
\]
又 \(K\) 与平移交换，\(\Phi_t-T_d\Phi_t\) 去均值，故 \(K\) 在其上保范。对
\(Z_{t+1}=(Z_t+K(\Phi_t-T_d\Phi_t))/2\) 用中点恒等式及 \(\|\Phi_t\|^2-\|x_t\|^2=4\)，得到
\[
 \|Z_{t+1}\|^2-\|Z_t\|^2+\|v_t-T_dv_t\|^2=4(1-C_t(d)).
\]
因 \(Z_0=0\)，原有限窗口上的带符号和恰满足
\[
 b-\sum_{t<b}C_t(d)=\tfrac14\bigl(\|Z_b\|^2+\sum_{t<b}\|v_t-T_dv_t\|^2\bigr).
\]
各时刻的缺额按原符号相加。对真归一无限 Abel 宽 \(b\)，由零起点移位得
\[
 D_b(d):=1-\operatorname{Av}_b C_t(d)
 =\tfrac14\bigl((b-1)^{-1}\operatorname{Av}_b\|Z_t\|^2
                   +\operatorname{Av}_b\|v_t-T_dv_t\|^2\bigr).
\]

设 \(D\subseteq\mathbb Z_n\) 满足 \(|D|\ge\delta n\)，其中 \(\delta>0\) 固定。对阶 \(m\ge4/\delta\) 的角色 \(\xi\)，辐角在 \([-\pi\delta/2,\pi\delta/2]\) 内的群元总共不超过 \(n(\delta/2+1/m)\le3\delta n/4\)。故
\(\operatorname{Av}_{d\in D}(1-\Re\xi(d))\ge \tfrac14(1-\cos(\pi\delta/2))\gg\delta^2\)。低阶角色只有 \(O_\delta(1)\) 个。用单位 DFT，对其中每个角色，原零起点更新展开为
\[
 \widehat x_t(\xi)=s_\epsilon(\xi)\sum_{s<t}2^{s-t}\widehat\Phi_s(\xi),
 \qquad |\widehat\Phi_s(\xi)|\le2\mu_s,\qquad
 \mu_s=\langle j,\Phi_s\rangle/2 .
\]
平方后以几何权重作 Jensen，继而用
\(\sum_{t>s} w_t2^{s-t}\le w_s\) 和 \(\operatorname{Av}_b\mu_s^2\le1\)，得每个低阶角色的 Abel 平均平方至多 \(4\)。高阶质量由位移差范数的 Parseval 等式支付。结合 \(M_b\ll\operatorname{Av}_b E_t\)，有
\[
 E_b\le M_b\ll_\delta 1+b\,\operatorname{Av}_{d\in D} D_b(d).
\]
\(D\) 可随真实轨道选取，只须统一有正密度。若 \(D\) 为子群，则每个状态的平均位移差范数平方恰为 \(2\sum_{\xi\notin D^\perp}|\widehat x_t(\xi)|^2\)。

**原有限终端的双向判据。** 记 \(D_{\mathrm{fin}}(d)=1-b^{-1}\sum_{t<b}C_t(d)\)。同一个角色分离引理施于 \(x_b\)。高阶部分由 \(\operatorname{Av}_{d\in D}\|x_b-T_dx_b\|^2\) 支付，低阶只有 \(O_\delta(1)\) 项，各单位 Fourier 系数为 \(O(\log(2+b))\)。这一点用原更新系数的几何和及 R302 的 \(\max_{t<b}\mu_t=O(\log(2+b))\)：等长相邻块的均值差至多一，向前倍增块长，直到块长至少 \(t+1\)，再用原前缀 \(\mu^2\) 界控制该块均值。于是
\[
 E_b\ll_\delta \log^2(2+b)+b\operatorname{Av}_{d\in D}D_{\mathrm{fin}}(d).
\]
反向由差轨道的有限恒等式给 \(D_{\mathrm{fin}}(d)\le (E_b+V_b)/b\)，其中 \(V_b\le4\sqrt b\)。因此原 \(E_b=O(\sqrt T)\) 当且仅当对固定正密度组 \(D\) 的有限同刻带符号平均缺额为 \(O(T^{-1/2})\)：一个这样的组足以给能量界，能量界反向控制每个位移。真素数上的有限 \(o(T^{-1/2})\) 缺额给第一关的充分方向。 [R302 的时序均值界](../../research/gpt-independent-audit-302.md#b-full-horizon-signed-budget)

**无限 Abel 的最大能量同阶。** 对每个动力学前缀 \(u\)，沿 R298 分块，取 \(m=\lceil\sqrt u\rceil\)。长度 \(\ell\) 的段位移平方至多 \(E_\ell\le M_m\)（\(\ell\le m\)）。满块的均值平方贡献为 \(O((u/m^2)M_m)\)，全部满块的块内方差至多 \(m^{-1}\sum_{\ell<m}E_\ell\le M_m\)，因同一滞后的平方增量差共享原预算 \(E_\ell\)。长度 \(r\) 的余块同理分别至多 \(M_m/r\) 和 \(r^{-1}\sum_{\ell<r}E_\ell\)，为 \(O(M_m)\)。故 \(V_u\ll M_m\)。取 \(m_0=\lceil\sqrt b\rceil\)，非扩张的前缀拼接给 \(M_{\lceil\sqrt u\rceil}\ll(1+u/b)M_{m_0}\)。因此
\[
 \operatorname{Av}_b\|v_t\|^2
  =(1-\rho_b)^2\sum_{u\ge1}\rho_b^{u-1}V_u
  \ll M_{m_0}/b .
\]
代回 Abel 位移恒等式，给每个 \(D_b(d)\ll M_b/b\)。此前下界的加性常数可由实际第一步吸收：对 \(d\ne0\)，\(v_0=Ke_0\) 满足 \(\|v_0-T_dv_0\|^2=\|e_0-e_d\|^2=2\)。其 Abel 权重为 \(1/b\)，固定正密度 \(D\) 在大 \(n\) 时至少一半为非零位移，故 \(b\operatorname{Av}_{d\in D}D_b(d)\ge1/4\)。综合得到
\[
 \operatorname{Av}_{d\in D}D_b(d)\asymp_\delta M_b/b .
\]
这一版本对真 Abel 的最大能量同时给出大 \(O\) 和小 \(o\) 的双向判据。

旧方法的中点及滞后估计只用来支付截面或动力学项。这里先配同一时刻的两条空间平移行，再作有限或 Abel 平均。在所查旧滞后、双宽度和差集记录中未找到这一正密度位移判据。真正缺的是原有符号同刻重叠的算术上界。 [R298 的动力学前缀账](../../research/gpt-independent-audit-298.md#energy-identity-and-the-first-unpaid-estimate) · [R303 的 Abel 前缀比较](../../research/gpt-review-abel-sign-cone-303.md)

[R298 独审](../../research/gpt-independent-audit-298.md#energy-identity-and-the-first-unpaid-estimate) · [R218 Walsh 对照](../roadmaps/delayed-window-signed-sector-obstruction.md) · [R261 独审](../../research/gpt-independent-audit-261.md)
