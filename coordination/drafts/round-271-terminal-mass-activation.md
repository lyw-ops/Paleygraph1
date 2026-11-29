# The centered constant mass from earlier activation on the terminal negative set

Coordinator calculation pending independent review. Use the original cold trajectory and exact centered compression from the [R270 atom proposal](round-270-centered-constant-atoms.md). Let \(N\) be the terminal negative bulk, \(C_c=P_NQ_cP_N\), \(A=P_NQ_c\), \(Q_c=(I-jj^{\mathsf T}+K)/2\), and \(t=\rho/4\), where \(\rho=T^{-2}G^{-2}\) and \(G=\log(2+T)\). Define
\[
 R_n=(C_c-itI_N)^{-1},\qquad s=|1+j_N^{\mathsf T}R_nj_N|^{-1},\qquad
 B_t=\left[t(C_c^2+t^2I_N)^{-1/2}\right]^{1/2}.
\]
Use the original window \(I=\{a+1,\ldots,b-1\}\) and \(m=|I|\). Write \(f_k=\phi^0(x_k)\), \(\mu_k=j^{\mathsf T}f_k/2\), and \(c_k^0=(x_k+f_k)/2\) for cold activation. Let \(\overline F_N=m^{-1}\sum_{k\in I}P_Nc_k^0\). For the genuine critical energy \(E_b\asymp\sqrt T\), the mass condition of the centered velocity comparison satisfies
\[
            \frac{s}{\sqrt\rho}\longrightarrow\infty
       \quad\Longleftrightarrow\quad
                  \|B_t\overline F_N\|=o(t^{1/4}).       \tag{1}
\]

The real and imaginary parts of \(j_N^{\mathsf T}R_nj_N\) are nonnegative. Since \(\lambda+t\asymp\sqrt{\lambda^2+t^2}\) on \([0,1]\), their sum is comparable to \(t^{-1}\|B_tj_N\|^2\). In particular
\[
        s^{-1}\asymp 1+t^{-1}\|B_tj_N\|^2.             \tag{2}
\]
At every \(k\), the cold midpoint gives \(Q_cf_k=c_k^0+\delta_k-\mu_k j\). With \(\bar f=m^{-1}\sum_I f_k\) and \(\bar\mu=m^{-1}\sum_I\mu_k\), sum in physical space on the *fixed* terminal mask to get
\[
       \bar\mu j_N=\overline F_N+m^{-1}P_N(x_b-x_{a+1})-A\bar f. \tag{3}
\]
The endpoint term is \(O(T^{-3/4})\) in norm from \(E_b=O(\sqrt T)\) and \(E_{a+1}\le2(a+1)\). Since \(AA^{\mathsf T}=C_c\),
\[
\|B_tA\|^2\le t\sup_{\lambda\in[0,1]}\frac{\lambda}{\sqrt{\lambda^2+t^2}}\le t.
\]
The global energy bound yields \(\|\bar f\|\ll\sqrt T\). Thus
\[
   \big\|\bar\mu B_tj_N-B_t\overline F_N\big\|
     \ll T^{-3/4}+T^{-1/2}/G=o(t^{1/4}).              \tag{4}
\]

The exact cold energy identity and the uniform late speed from [R260](../../research/gpt-cold-binary-marking-260.md) bound \(\bar\mu\) away from zero in this window. First,
\[
 \frac1m\sum_I\mu_k^2
    =1-\frac{E_b-E_{a+1}+\sum_I\|\delta_k\|^2}{2m}=1+o(1).
\]
The lag loss proved in the [R266 audit](../../research/gpt-independent-audit-266.md) gives \(\sum_{k\ge0}|\mu_{k+h}-\mu_k|^2\le h\) for every positive integer \(h\). Consequently
\[
 \frac1m\sum_I(\mu_k-\bar\mu)^2
 =\frac1{m^2}\sum_{h=1}^{m-1}\sum_{k,k+h\in I}|\mu_{k+h}-\mu_k|^2
 \le\frac{m-1}{2m}.
\]
So \(1/2-o(1)\le\bar\mu^2\le1+o(1)\). Combining with (2) and (4) proves (1).

The mass hypothesis therefore holds when all of \(N\) stays cold nonpositive through \(I\), with \(s\gg T^{-1}\) by (2)–(4). With only honest empty visits on the hinge support, \(\overline F_N\) is nonnegative and disjoint from that support. Its projected norm in (1) can still receive contributions from coordinates elsewhere on the terminal negative set. The equivalent estimate splits into the squared low spectral mass and the weighted upper mass of this actual earlier activation.
\[
 \|\mathbf1_{[0,t]}(C_c)\overline F_N\|^2+
 t\!\int_{(t,1]}\lambda^{-1}\,d\|\mathbf1_{[0,\lambda]}(C_c)\overline F_N\|^2
       =o(\sqrt t).
\]
This criterion includes the zero atom. Its control would justify the weak mass premise in the signed centered comparison. The marked and constant receiver pairings and their joint bound with the genuine annulus are still separate obligations.
