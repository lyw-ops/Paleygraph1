# Paying the late soft mixture from the original terminal hinge

Post-dispatch supplement to R259, pending separate review. Work with the original prime horizon, warm and cold floors, threshold \(c=\eta d/\sqrt n\), hinge \(g\) and \(H=\|g\|\). On its receiver \(S=\{g>0\}\) one has \(g_i=-z_b^0(i)-|z_a^0(i)|-F_i-c\), with the entire original occupation \(F_i=\sum_{t\in I}A_{+,t}(i)\). Use the [late speed bound](../roadmaps/delayed-window-terminal-occupation.md#%E6%9C%AB%E7%AB%AF%E9%80%9F%E5%BA%A6), which gives \(\|z_{j+1}-z_j\|=O(T^{-1/4})\) uniformly for \(j\ge b/2\), and the warm-to-cold endpoint estimate \(\|z_b-z_b^0\|=O(1)\). Both bounds allow the full energy range.

Put \(I_L=I\cap[b-L,b-1]\), \(L\le b/2\), and \(G=\log(2+T)\). On \(z_t(i)<-c\) one has \(A_{+,t}(i)\le w_i/|z_t(i)|\), so the exact soft weight satisfies \(1-\lambda_{ti}\le (q_{+,t}A_{+,t}(i)/\sqrt{w_i})^2\ll_\eta G^2/T^3\). When \(z_t(i)\ge-c\) and \(i\in S\), one has \(g_i\le z_t(i)-z_b^0(i)\), using all of the original debit. For the original normalized receiver \(v=g/H\) this gives
\[
 \|v(1-\lambda_t)\|\ll_\eta
 (1+(b-t)T^{-1/4})/H+G^2/T^3.
\]
The exact half-increment differs from the static plus half-increment on \(I_L\) by \(O_\eta(G(L+L^2T^{-1/4})/H+LG^3/T^3)\), since the difference row has one-step operator norm \(O(G)\). Summing consecutive differences gives the same bound for the signed input-change term inside this slice, up to an \(O(G)\) interface if it is joined to the preceding interval. Thus with the original \(v\) intact, on any subsequence \(H\gg T^{1/4}\) one may take \(L=\lfloor T^{3/8}/G\rfloor\) at subcritical cost.

One may pay a longer range by removing a proved small piece of the hinge. Set \(E=\{i\in S:z_t(i)\ge-c\text{ for some }t\in I_L\}\). On \(E\),
\[
 \|1_Eg\|
 \le \big\|\max_{t\in I_L}|z_t-z_b^0|\big\|
 \le \|z_b-z_b^0\|+\sum_{j=b-L}^{b-1}\|z_{j+1}-z_j\|
 =O(1+LT^{-1/4}).
\]
For \(L=o(\sqrt T)\) this is \(o(T^{1/4})\), uniformly throughout the energy range. Normalize the retained hinge \(1_{S\setminus E}g\) in the actual comparison, with the usual zero convention. Its norm differs from \(H\) at most by the displayed error, and each retained site keeps its full original prefix, threshold and occupation. The retained support is even. On the entire retained support the final \(L\) soft masks differ from static plus by \(O_\eta(G^2/T^3)\); their mixed bulk scores as well as the raw half-increments differ from the static plus values on this slice by \(O_\eta(LG^3/T^3)\), by contraction of the two aggregate backward rows. The interval may be joined with one \(O(G)\) boundary cost. The original receiver and trimmed-receiver versions have different scopes. Neither pays early or middle soft variation or bounds the remaining signed exterior.
