# A longer physical cold-height gate for the original warm debit

Use the true zero-start cold and warm trajectories \(x,y\) with their common unit mark and respective bulk floors \(0,1/(nT)\). Set \(a=a_0\), \(m=b-q\), \(h=m-a\), \(N=T^{1/4}\), and \(G=\log(2+T)\). The receiver \(S\), depth \(r_i=-x_b(i)\), and weight \(v_i=g_i/H\) are the original ones, with \(H=\|g\|\ge\varepsilon N\) and \(r_i\ge Hv_i\) on \(S\). Let \(\beta_{si}\) be the actual contribution \([y_s(i)]_+\) with all original gates, and \(\beta_i=\sum_{s=a}^{m-1}\beta_{si}\). This draft awaits independent review. [Original gates and full row price](../../research/gpt-physical-sender-squared-receiver-mass-296.md#transfer-back-to-the-first-gate) · [Full time-mean contact](round-296-full-marked-warm-debit-cold-depth.md)

## Sum the genuine cross-floor loss at every small lag

Use \(A^f=(\phi^f-f)/2\) and \(C^f=(\phi^f+f)/2\) for either actual floor \(f=x,y\), and \(\mu^f=j_*^*\phi^f/2\). For two clocks \(t,s\), put
\[
 B_{t,s}^{xy}=\langle A_t^x,C_s^y\rangle+\langle C_t^x,A_s^y\rangle-2 .
\]
At the common mark the two summands in its row have product one, so their sum is at least two. Off the mark both products are nonnegative. In particular \(B_{t,s}^{xy}\) bounds the sum of all off-mark products of either orientation.

Write \(W_x=1\), \(W_y=1+(n-1)/(nT)\), and \(z=y_s-x_t,\ z'=y_{s+1}-x_{t+1}\). The exact two-floor loss is
\[
 \|z\|^2-\|z'\|^2+2(W_y-W_x)
 =\|z'-z\|^2+2|\mu_s^y-\mu_t^x|^2+2 B_{t,s}^{xy}.                 \tag{1}
\]
Indeed \(\|z\|^2-\|\phi_s^y-\phi_t^x\|^2+4(W_y-W_x)=4 B_{t,s}^{xy}\), using \(\langle A^f,C^f\rangle=W_f\). The missing constant mode in \(K\) gives the separate mean loss. The identity compares the actual two floors at any two clocks.

Fix an integer lag \(j=t-s\), and sum (1) over the simultaneous steps with \(0\le s,t<b\). At the first pair one orbit is at zero. For \(j\ge0\) the initial squared gap is \(\|x_j\|^2\le2j\); for \(j<0\) it is \(\|y_{-j}\|^2\le2W_y|j|\). These estimates follow directly from the single-floor energy identity. Dropping the nonnegative final gap and using \(b=4T\) yields
\[
 \sum_{\substack{0\le s<b\\ 0\le s+j<b}} B_{s+j,s}^{xy}
   \le \tfrac12\|z_{\mathrm{initial}}\|^2+b(W_y-W_x)
   \ll |j|+1 .                                                      \tag{2}
\]
This bound starts before the decision interval and keeps the original clocks when restricted to the warm debit. [Original same-clock identity](round-296-full-marked-common-sign-velocity.md#one-actual-coldwarm-loss-controls-both-time-traces)

## Apply the estimate to each original warm summand

Let \(L\ge1\) and choose nonnegative \(w_{si,j}\le C_0/L\) supported on \(|j|\le L,\ 0\le s+j<b\). The weights can depend on the time, site and original trajectories. Define the corresponding local cold depth by
\[
 D_{si}=\sum_j w_{si,j}A_{s+j}^x(i).
\]
The original warm contribution lies between zero and \(C_s^y(i)\). Consequently nonnegativity and (2) yield
\[
 \begin{aligned}
 \sum_{s=a}^{m-1}\sum_{i\in S}\beta_{si}D_{si}
 &\le \frac{C_0}{L}\sum_{|j|\le L}
               \sum_{\substack{0\le s<b\\0\le s+j<b}}B_{s+j,s}^{xy}
 \ll C_0(L+1).
 \end{aligned}                                                       \tag{3}
\]
In particular the depth-weighted debit and the debit on locally deep visits satisfy
\[
 \boxed{\quad
   \sum_{s,i\in S} v_i\beta_{si}\frac{D_{si}}{r_i}
      \ll \frac{C_0(L+1)}{H},\qquad
   \sum_{\substack{s,\ i\in S\\ D_{si}\ge\rho r_i}}v_i\beta_{si}
      \ll \frac{C_0(L+1)}{\rho H}.
 \quad}                                                             \tag{4}
\]
Each sum uses the already gated debit at its original row and clock with its original \(v_i\).

Take \(L=\max(1,\lfloor a/G^2\rfloor)\) and \(D_{si}=L^{-1}\sum_{j=0}^{L-1}|x_{s+j}(i)|\) on the original admitted clocks. For large primes \(L\le q\), and the whole forward block lies in \([a+1,b)\) by the original warm cutoff. The empty cold positive visits on \(S\) make this exactly the average of \(A^x\) there. Setting \(\rho=1/G\) charges all summands failing this longer test at
\[
 \sum_{\substack{s,\ i\in S\\
          L^{-1}\sum_{j=0}^{L-1}|x_{s+j}(i)|\ge r_i/G}}
       v_i\beta_{si}
     =O_\varepsilon(N/G).
\]
The forward observation grows from \(\lfloor\sqrt T/G^3\rfloor\) to \(\lfloor a/G^2\rfloor\) at the same relative threshold. At width \(q\) one can impose both the forward and backward \(q\)-clock cold negative-factor means below \(r_i/\sqrt G\) at total cost \(O_\varepsilon(N/\sqrt G)\). These two means are over \([s,s+q)\) and \((s-q,s]\). Each backward clock lies on the real trajectory even when the block reaches the early prefix; its factor is always \([-x_t(i)]_+\) on the receiver. In the full comparison these costs bound portions of the original additive warm charge. All row prices, selectors, signed work and other corrections are formed using their original formulas.

## The same lag cut localizes the cold budget

For the cold joint budget \(J_{a,m}\), the exact lag summand \(D_j^{xx}\) of separation \(j\) is the sum of the true squared velocity differences, twice the squared mean differences, and twice the cold contact excess \(B_{s+j,s}^{xx}\). It equals the loss of the same lag from the first pair to the last, which is at most \(\|x_{a+j}-x_a\|^2\le2j\) by contraction from the zero-start pair. Therefore the total contribution of \(1\le j\le L\) to \(J_{a,m}\), with its factor \(1/h\), is \(O(L^2/h)\), independent of the current bound on \(J_{a,m}\).

The far end of the lag range admits a complementary estimate. Put \(d=x_m-x_a\) and \(j=h-k\). The same loss is
\[
 D_{h-k}^{xx}
 =\|d-(x_m-x_{m-k})\|^2-\|d-(x_{a+k}-x_a)\|^2
 \le 4\|d\|\sqrt{2k}+4k,
\]
using \(\|x_{s+k}-x_s\|\le\sqrt{2k}\). With the reviewed critical endpoint bound \(\|d\|=O(N)\), all \(h-L\le j\le h\) contribute \(O((NL^{3/2}+L^2)/h)\). For any \(L=o(T^{3/4})\) both ends of the lag range thus contribute \(o(N^2)\), and the explicit end correction \(3\|d\|^2/h\) is \(O(N^{-2})\). The subcritical budget on this route requires the losses on \(L<j<h-L\). The original signed upper comparison against the full price remains open. [Exact cold lag budget](round-296-full-marked-physical-average-budget.md#compare-with-the-mean-of-the-actual-one-step-outputs)

## Compare the two charges on a specified set of clocks

Fix the averages \(\bar A,\bar C,\bar\mu\) of the true cold factors and mean over \([a,m)\). Write \(w=K(\bar A+\bar C)\) and let \(f=x\) or \(y\). The nonnegative fixed-reference charge is
\[
 \mathcal L_s^f=\langle A_s^f,\bar C\rangle+\langle C_s^f,\bar A\rangle-2
       +\tfrac12\|f_{s+1}-f_s\|^2+|\mu_s^f-\bar\mu|^2 .
\]
The sector identities \(Q_+^0\bar A=Q_+^0d/h\) and \(Q_-^0\bar C=-Q_-^0d/h\) give
\[
 \langle f_{s+1}-f_s,w\rangle
 =\langle A_s^f,\bar C\rangle+\langle C_s^f,\bar A\rangle
       -2\mu_s^f\bar\mu-\langle f_s,d\rangle/h .
\]
The physical energy equation now yields the one-clock identity
\[
 \mathcal L_s^f
 =\tfrac12\big(\|f_s-w\|^2-\|f_{s+1}-w\|^2\big)
       +\bar\mu^2+W_f-2+\langle f_s,d\rangle/h .
\]
In particular for any clock set \(I\subseteq[a,m)\) formed from at most \(k\) disjoint intervals, the sums of \(\mathcal L^y\) and \(\mathcal L^x\) over \(I\) differ by \(O(kN^{5/3}+N)\). The difference of the distance drops uses only the endpoints of those intervals, where \(\|y_s-x_s\|=O(1)\) and the interior norm and \(w\) are \(O(N^{5/3})\). The floor sum is \(O(1)\), and the total projected term is at most \(|I|\sup_s\|y_s-x_s\|\|d\|/h=O(N)\). Thus the two charges agree to \(o(N^2)\) even for sets with \(k=o(N^{1/3})\) intervals. The warm debit bound for such a set can use the cold sum there because \(\sum_{s\in I,i\in S}\beta_{si}\bar A(i)\le\sum_{s\in I}\mathcal L_s^y\). [Interior norm and same-start bound](round-296-full-marked-warm-debit-cold-depth.md#the-cold-return-controls-the-interior-norm-and-the-budget-difference)

## Finite replay

The 1024-bit Arb replay verifies the exact telescopes for each cross-floor lag from \(-4\) through \(4\) at \(p=181\), and from \(-8\) through \(8\) at \(p=2069\). It also checks the fixed-reference one-clock identity on both floors and the cold loss bounds at both ends of the lag range. It reconstructs the original gated debit and checks both a forward observation and an illustrative two-sided one. At \(p=2069\) two original visits carry a total weighted debit of approximately \(4.379640\cdot10^{-5}\). Both are above \(r_i/16\) in the illustrative two-sided test, with total unweighted contact about \(1.759834\cdot10^{-5}\). The prescribed longer forward width rounds to one on both fixtures. The logarithmically growing window bound follows from (2)–(4). [Replay script](round-296-full-marked-near-time-warm-debit-check.py)
