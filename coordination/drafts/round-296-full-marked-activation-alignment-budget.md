# Localize the joint budget to signed cold activation alignment

Use the genuine zero-start cold orbit, \(a=a_0\), \(m=b-q\), \(h=m-a\), \(N=T^{1/4}\), and the original qualifying class. Let \(\delta_s=x_{s+1}-x_s\), \(d=x_m-x_a\), and \(\phi_s=\phi^0(x_s)\). Write \(A_s=(\phi_s-x_s)/2\), \(C_s=(\phi_s+x_s)/2\), and \(\mu_s=j_*^*\phi_s/2\). A bar denotes the arithmetic mean over \([a,m)\). The original first-gate probes and the full price are used when applying the physical-average budget \(J=J_{a,m}\). This draft awaits independent review. [Joint velocity and mean budget](round-296-full-marked-physical-average-budget.md)

## The exact budget separates kinetic variation and two-time contact

For every lag \(j=1,\ldots,h\), telescope the genuine same-floor loss between \(x_s\) and \(x_{s+j}\), \(a\le s<m-j\). Its endpoint difference is the lag-energy drop in the physical-average budget. Summing first over lags visits every unordered pair of clocks in \([a,m)\) exactly once. For any time trace \(f_s\), the pairwise squared differences divided by \(h\) sum to \(\sum_s\|f_s-\bar f\|^2\). At the activation loss, use
\[
 \|x_s-x_t\|^2-\|\phi_s-\phi_t\|^2
   =4\big(\langle A_s,C_t\rangle+\langle C_s,A_t\rangle-2\big),
\]
since \(\langle A_s,C_s\rangle=1\) at every clock. This yields the independent exact expression
\[
 \boxed{\quad J=\sum_s\|\delta_s\|^2
      +2\sum_s|\mu_s-\bar\mu|^2
      +2\|d\|^2/h+2h(\langle\bar A,\bar C\rangle-1).\quad}            \tag{1}
\]
The last term is nonnegative. In fact \(\bar A(0)\bar C(0)\ge1\), and the rest is the nonnegative off-mark contact. If \(\chi_s=\operatorname{arsinh}(x_s(0)/2)\), the marked product minus one is \(2h^{-2}\sum_{s<t}(\cosh(\chi_t-\chi_s)-1)\). Thus the last term of (1) also controls \(2\sum_s|\chi_s-\bar\chi|^2\) and \(2h\sum_{i\ne0}\bar A(i)\bar C(i)\). The mean contact is between two physical time means over the same interval.

## Remove the phase and keep the signed absolute-height pairing

By definition \(J=E_a-E_m+2\langle d,K\bar\phi\rangle\), where \(E_s=\|x_s\|^2\). Applying \(K\) to the true midpoint equation gives
\[
 Kx_s=\phi_s-2\mu_s j_*-2K\delta_s .
\]
The original endpoint bounds and speed give \(\|x_a\|+\|x_m\|=O(N)\), \(\|\delta_a\|+\|\delta_m\|=O(N^{-1/2})\), and \(\mu_a+\mu_m=O(1+N^{1/4})\). The energy budget bounds \(\bar\mu=O(1)\), and zero-start growth gives \(\|\bar\phi\|=O(N^2)\). Consequently
\[
 J=2\left\langle \phi_m-\phi_a,\bar\phi-\tfrac12(\phi_a+\phi_m)\right\rangle
       +O(N^{3/2}).                                                 \tag{2}
\]
This keeps the signs of the activation alignment. The \(O(N^{3/2})\) is the pairing of the true endpoint velocities with the possibly larger interior mean. The \(O(N^{1/4})\) contribution from the constant mode is included.

The marked coordinate in (2) costs \(O(1+N^{1/2})\). The stable physical marked recurrence and the flat column bound give
\(|x_{s+1}(0)|\le |x_s(0)|/2+O(\mu_s)\).
With the physical speed and zero-start growth it gives \(|x_a(0)|=O(N^{1/4})\). The same recurrence and the mean square budget give \(h^{-1}\sum_{s=a}^{m-1}|x_s(0)|=O(1)\). Near \(m\) the true norm is \(O(N)\) on a strip of length \(a\), so \(\mu_s=O(1)\) there and \(|x_m(0)|=O(1)\). On the bulk put \(y_s(i)=|x_s(i)|\), \(U_i=y_m(i)-y_a(i)\), and
\[
 Z_i=\bar y(i)-\tfrac12(y_a(i)+y_m(i)).
\]
Then \(J=2\sum_{i\ne0}U_i Z_i+O(N^{3/2})\). Equivalently, the two same-factor alignments for \(A\) and \(C\) sum to \(J\) with the same error. The cross pairings between \(\Delta A\) and \(\bar C\), and between \(\Delta C\) and \(\bar A\), cost \(O(N^{3/2})\): use \(Q_+^0\Delta A=Q_+^0(\delta_m-\delta_a)\), \(Q_-^0\bar C=-Q_-^0d/h\), and the corresponding identities for the other sign. This last representation separates the signed negative and positive factors. [Audited physical sector identities](../../research/gpt-independent-audit-277.md)

## Pay small radial displacement and nearly balanced average height

For small fixed \(\alpha>0\), first pay the sites with \(|U_i|\le\alpha/T\). The genuine terminal first norm and the averaged first norm give \(\|y_m\|_1+\|\bar y\|_1=O(\sqrt n)\). To estimate \(y_a\) in the same pairing, use a preceding true lag reference. For \(0<c<1/8\) and \(L=\lfloor ca\rfloor\), let \(\ell=m-a\). For \(s\in[a-L,a]\), put \(g_s=x_{s+\ell}-x_s\). The true early and late norm bounds give \(\|g_s\|=O(N)\), and the same-floor drift bound gives \(\|g_{a-L}-g_a\|=O(\sqrt L)\). Telescoping the mean loss of these lags bounds \(\sum_{s=a-L}^{a-1}|\mu_{s+\ell}-\mu_s|^2=O(N\sqrt L)\). On those late clocks \(\mu_{s+\ell}=O(1)\). Thus there is an actual \(s_0\in[a-L,a)\) with \(\mu_{s_0}=O(c^{-1/4})\), and \(\|y_{s_0}-y_a\|=O(N\sqrt c)\). This is the same physical reference argument used for the original sender, applied at the actual clock \(m\). [Earlier physical first-norm reference](round-295-joint-cold-receiver-lower-displacement-cut.md)

Since \(\|U\|=O(N)\), on \(|U_i|\le\alpha/T\) one now has
\[
 \sum |U_i Z_i|
  \ll \frac{\alpha\sqrt n}{T}(1+c^{-1/4})+N^2\sqrt c
  \ll \alpha^{2/3}N^2,
\]
on taking \(c=\alpha^{4/3}\) and then large primes. Independently, the sites with \(|Z_i|\le\alpha(y_a(i)+y_m(i))\) cost \(O(\alpha N^2)\) by Cauchy–Schwarz and the genuine two endpoint energies.

Thus for the actual bulk set
\[
 \mathcal H_\alpha=\{\,|U_i|>\alpha/T,\quad
         |Z_i|>\alpha(y_a(i)+y_m(i))\,\}
\]
one has the signed equality
\[
 \boxed{\quad J=2\sum_{i\in\mathcal H_\alpha}U_i Z_i
       +O(\alpha^{2/3}N^2+N^{3/2}).\quad}                            \tag{3}
\]
A positive contribution on this set comes from either a height gain with mean height above the two-endpoint midpoint, or a height loss with mean height below it. The equality keeps both signs on the admitted rows. It supplies an asymptotic criterion for the joint budget at fixed \(\alpha\), followed by \(\alpha\downarrow0\). A uniform upper bound on the retained signed alignment remains open, as does the original signed terminal comparison.

## Finite replay

On the original \(p=181\) fixture, the 1024-bit Arb replay checks the exact two-time contact decomposition, the bulk alignment with its signed endpoint restoration, the separate factor identity, and both omissions. The full joint budget is about \(0.647906\), of which the two-time contact contributes \(0.0644736\). The signed bulk term is about \(0.285140\), and its endpoint phase restoration is about \(0.362766\) on this small fixture. At the illustrative \(\alpha=1/16\), the retained bulk term is \(0.185332\). Exact identity residuals enclose zero within \(10^{-50}\).

On the actual binary64 cold trace at \(p=1{,}032{,}193\), \(J/a\approx0.0599341\) and the signed bulk alignment divided by \(a\) is about \(0.0526514\). At \(\alpha=1/16\), the two positive groups have normalized contributions about \(0.0240906\) for height gains and \(0.0185837\) for height losses. The retained sum is positive on this finite diagnostic. It measures the cold alignment alone. [Replay script](round-296-full-marked-activation-alignment-budget-check.py)
