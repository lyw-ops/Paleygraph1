# R303 · 原选中支撑逆的中心化标记

R305-b2 派工后的待审旁稿，来自同项目会话 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5。沿真实 Abel 符号掩码、VI 选中支撑 \(I\) 及计数范数。该旁稿不进入在途任务的冻稿。 [R303 的结构比较与支撑逆](../../research/gpt-review-abel-sign-cone-303.md#4-support-selected-inverse-and-complementarity--proved)

写 \(A=\kappa I-Q_IKD|_{H_I}\)、\(f=Q_IKe_0\)、\(m=|I|\)、\(w=\mathbf1_I/m\)、\(e=Q_Ie_0=e_0-w\)、\(s=D_0\)。直接展开：
\[
 sf=\kappa e-Ae+Q_IKDw,\qquad
 \|A^{-1}f-s(\kappa A^{-1}e-e)\|\le \frac{1}{(\kappa-1)\sqrt m}.
\]
令 \(P_u=\mathbf1_{[0,u^2]}(AA^*)\)。由 \(\|P_u A\|\le u\) 及 \(\|e\|\le1\)，得
\[
 \|sP_u f-\kappa P_u e\|\le u+m^{-1/2}.
\]
这里真正居中的标记是 \(e_0-\mathbf1_I/m\)。它依赖实际选中支撑。

R303 的真实软锥解 \(V\) 满足 \(\|V\|_\infty\lesssim\mu_V\)、\(\|V\|_1\le2\mu_V\sqrt n\)、\(1-\mu_V^2\lesssim\|V\|^2/h\)。因此 \(\mu_V^2\gtrsim h/(h+\sqrt n)\)。软标记与 \(|V_0|\) 的差在 \([0,2]\) 内，故 \(\|V\|_1\ge2\mu_V\sqrt n-2\)。在原 \(h=\lceil T^{3/4}L\rceil\) 窗口上先有 \(m\gtrsim\sqrt n\)。这一步使逆余项为 \(O(L)\)。若 \(\|A^{-1}e\|\) 或 \(\|A^{-1}f\|\) 任一个为 \(O(L)\)，上面的精确式给出两者均为 \(O(L)\)。再用 \(\|V\|^2\asymp\|A^{-1}f\|^2\) 和 \(1-\mu_V^2\lesssim\|V\|^2/h\)，得 \(\mu_V\to1\)。由 Cauchy 得 \(m\gtrsim n/L^2\)，逆余项降为 \(O(hL/\sqrt n)=o(1)\)。所以
\[
 \|A^{-1}e\|^2=o(L^2)\quad\Longleftrightarrow\quad
 \|A^{-1}f\|^2=o(L^2).
\]

若 \(e\) 或 \(f\) 任一者的左奇异累积平方质量在 \(\kappa-1\le u\le\kappa+1\) 上满足统一 \(O(u^2)\)，分层给对应的逆平方范数 \(O(\log h)\)。上面的自举随即给 \(m\gg h^2\)，从而由投影不等式把同阶累积界传到另一个源。这个等价保留真实支撑与中心化余项。尚待证明的是任一源沿真素数的统一谱质量上界。
