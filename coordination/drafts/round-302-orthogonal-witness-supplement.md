# R302 派后补件 · 投影去除 A 的见证方向

续接会话 01a23680-e24b-7361-b9dd-4c7e8dcfc1e5 的候选，未独审。原 A、B 任务及正式结果保留。

取 \(f_0=|k|-\operatorname{Av}|k|\)，按真实时刻定义
\(c_t=\langle w_t,f_0\rangle/\|f_0\|_2^2\) 和 \(w_t^\perp=w_t-c_tf_0\)。
候选利用 Xi 角律给出的 \(\|f_0\|_2^2\to1-8/\pi^2\) 和 R266 的时间预算得到 \(\operatorname{Av}c_t^4=O(1)\)。
令 \(X=nk/\sqrt q\)。候选用 \(|\cdot|\) 的偶 Chebyshev 系数 \(O(j^{-2})\) 和 \(\|KT_{2j}(X)\|_\infty=O(j)\)，在 \(j\le\sqrt n\) 截断，得到 \(\sqrt n\|Kf_0\|_\infty=O(\log n)\) 和 \(n\|Kf_0\|_4^4=O(\log^2 n)\)。核查路径为 R74 或 [Katz, Gauss Sums, Kloosterman Sums, and Monodromy Groups, §9.6](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=84)，需核对四个 Gauss twists、退化 lift 和位移零项。

所报支付为 \(O(Q_\lambda^{3/4}\sqrt{\log n})\)，因而保留 \(B_\lambda\) 目标的等价性。候选也保留 \(C_\lambda,D_\lambda\) 的原尺度。A 的具体见证 \(g\propto|k|\) 与 \(w_t^\perp\) 逐时正交，四互异张量收缩仅有重复项成本 \(O(an)\)。剩余张量的绝对质量和原带符号支付仍待证。所报三组 binary64 \(D_\lambda^\perp/\sqrt T\) 为 \(-.00703236/+.02518204\)、\(+.00443469/+.13378116\)、\(-.00020151/+.22979007\)，平方阶的渐近下界据候选保留。以上证据单列，待完整复核。
