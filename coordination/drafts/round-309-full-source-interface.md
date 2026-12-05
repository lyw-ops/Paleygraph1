# R309 · 完整实际源的直接配对

第 50 代收尾核查。接口来自原协调会话 `01a23680-e24b-7361-b9dd-4c7e8dcfc1e5` 的派后补充。甲的冻包保持原字节。这里仍取真素数 \(p\equiv1\pmod 4\)、\(a=\lfloor\sqrt T\rfloor\)、\(h=b=4T\)、\(t=1/(2b)\)，以及原单位软标记、暖体底板 \(1/(nT)\)、实际冷暖轨道和每个固定阈值 \(\eta>0\)。

设 \(r\) 是原记账铰链限制到持续弱接收点后的非负向量。取 \(0<\gamma\le1/8\) 且在支撑上 \(|w_i|<\gamma r_i\)。记 \(P=\langle r,C+\theta\mathbf1\rangle\) 为完整原价，\(H=\Phi(z_b)-\Phi(w)\)，\(e=\overline{\Phi_\tau(y)}_{\rm tail}-\Phi(w)\)，\(\delta=z_{b+1}-z_b\)，\(\kappa=(2b+1)/(2b-1)\)。晚窗长度为正整数 \(\ell=o(\sqrt T)\)。同侧方程给出 \(K'H=z_b+2\delta-\kappa w\)。在 \(r\) 支撑上 \(z_b=-r-C-\theta\mathbf1\)，故自伴性给出

\[
 -\langle e,K'r\rangle-P
 =\|r\|^2+\kappa\langle w,r\rangle-2\langle\delta,r\rangle-\langle e-H,K'r\rangle.
\]

用 \(\|K'\|\le1\)、\(\|\delta\|=O(1)\) 和原跨底板及晚窗替换误差 \(\|e-H\|=O(1+\sqrt\ell)\)，右侧相对 \(\|r\|^2\) 的误差至多 \(\kappa\gamma\|r\|^2+O((1+\sqrt\ell)\|r\|)\)。因 \(\kappa\gamma\le3/8\)，在 \(\sqrt T\) 归一后，左侧的上极限非正等价于 \(\|r\|^2=o(\sqrt T)\)。这个完整源接口可直接用真实 \(r\) 做列权重，完整价保留一次。需要各块外补集的步骤沿用分块测试。[原分块与晚窗估计](round-308-one-sided-endpoint/blocked-late-window/block-test.md)

记 \(W=\|w\|\)，\(v_s=y_{s+1}-y_s\)。在临界能量分支 \(W^2=O(\sqrt T)\)，晚窗有 \(\|y_s\|=O(W+1)\)、\(\|v_s\|=O((W+1)/\sqrt T)\)，故单步质量式 \(g_s^2=1+\tau_* -\langle y_s,v_s\rangle-\|v_s\|^2\) 给 \(g_s=O(1)\)。暖激活的第一范数为 \(2\sqrt n\,g_s\)，阻尼激活的质量有界，因而 \(\|e\|_1=O(\sqrt n)\)。一般分支使用瞬时质量的对数界，得到 \(\|e\|_1=O(\sqrt n\log(2+T))\)。以单位范数接收向量定义原两列诊断的 \(M\)，一般 Cauchy 充分条件是 \(\||e|\|_1 M=o(p^{1/6})\)。临界分支可以用 \(M=o(p^{-1/3})\)，一般分支据上述对数界可以用 \(M=o(p^{-1/3}/\log(2+T))\)。实际带符号估计仍待证。[晚窗质量式](../roadmaps/delayed-window-receiver-fourth-moment.md#bounded-terminal-mass-at-critical-energy) · [一般瞬时质量界](../../research/astra-iterate-8.md#3-a-logarithmic-bound-for-instantaneous-mass) · [原两列诊断](round-309-jacobi-two-column-input/diagnostic.md)
