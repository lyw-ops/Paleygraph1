# A shared block contact bound for occupation and the original warm debit

Use the genuine cold and warm zero starts, the original receiver \(S\), and the original full signed first-gate comparison. Keep the retained negative exact orders and their signed probes \(g_e\). The prime limit is taken at fixed sufficiently large \(M\) before the outer limit. This draft constrains the shared occupation variable by the actual time-local negative depth. It awaits independent review. [Shared signed occupation dual](round-296-warm-bank-shared-occupation-dual.md) · [Actual warm debit and cross-floor identity](round-296-full-marked-near-time-warm-debit.md)

## Use the true warm occupation with the original price still in the score

Write \(A_s^x\) for the cold negative activation and \(C_s^y\) for the warm positive activation. Use common early and late references \(s_a,m-1\) as in the endpoint reduction, and take \(I=[a_0+1,m)\). Let \(P=\sum_e P_e^-\) be the orthogonal aggregate exact-order projector in physical coordinates, with lifted probe \(g=\sum_e I_e g_e\). The same-floor phase relation at either endpoint gives \(P(A_{s+1}^y-A_s^y)=P C_{s+1}^y\). Hence the actual bank can use the shared warm occupation
\[
 H^y(i)=\mathbf1_{i\notin S\cup\{0\}}\sum_{s\in I}C_s^y(i),
 \qquad W^*=\langle g,H^y\rangle+O_M(1+N/G).                            \tag{1}
\]
Indeed the omitted short early prefix costs \(O_M(N/G)\) by the same telescope and physical lag growth. On \(S\), the actual full warm occupation has first mass \(O_\eta(T)\) from the original hinge. The mark has first mass \(O(T)\) by the true marked-height recurrence and summed means. Each column of \(P\) has norm \(\sqrt{|\Lambda_\sharp|/n}=T^{-5/4+o(1)}\), so both of these omissions have projected norm \(T^{-1/4+o(1)}\). This also gives, in the full product norm, the analogue of the mismatch bound in the shared occupation dual with \(H^y\) as its variable. [Signed endpoint transfer and original probe](round-296-warm-bank-sparse-negative-endpoints.md) · [Receiver first mass and shared projection](round-296-warm-bank-shared-occupation-dual.md)

## Sum the same lag once across all blocks of a slab

Split \(I\) into dyadic slabs at clocks \(s\asymp D\), then into consecutive blocks \(B\) of comparable lengths on each slab. Let the maximum block length on the slab be \(L_D\) and the minimum be at least \(L_D/2\); a shortened slab can use a smaller \(L_D\). On each block define
\[
 b_B=|B|^{-1}\sum_{t\in B}A_t^x,\qquad
 H_B(i)=\mathbf1_{i\notin S\cup\{0\}}\sum_{s\in B} C_s^y(i).
\]
Let \(\beta_{si}\) be the already gated warm summand in the original price. It satisfies \(0\le\beta_{si}\le C_s^y(i)\) on \(S\). For the true cross-floor contact
\[
 B_{t,s}=\langle A_t^x,C_s^y\rangle+\langle C_t^x,A_s^y\rangle-2,
\]
the mark part after subtracting two is nonnegative. Thus within one block, both the off-receiver occupation and the already priced warm visits can be charged against the same nonnegative contact:
\[
 \langle b_B,H_B\rangle+\sum_{s\in B,i\in S} b_B(i)\beta_{si}
 \le \frac1{|B|}\sum_{s,t\in B} B_{t,s}.                              \tag{2}
\]
For a fixed lag \(j=t-s\), all pairs from these blocks in one slab are contained in the full simultaneous lag interval in that slab. The losses are nonnegative. The genuine two-floor identity bounds the sum of contacts over that full interval by half the initial squared gap plus the number of steps times the floor gap. The initial gap is \(O(1+|j|D^{-1/4})\) by the same-start comparison and actual cold speed. The floor gap is \(O(1/T)\). Consequently the single lag costs \(O(1+j^2D^{-1/2}+D/T)\) on the slab. Sum only over \(|j|<L_D\) and use \(1/|B|\le2/L_D\). It follows that
\[
 \boxed{\quad
  \sum_B\langle b_B,H_B\rangle+\mathcal D_\beta\le\mathcal D,
 \qquad \mathcal D_\beta=\sum_{B,s\in B,i\in S}b_B(i)\beta_{si},\qquad
 \mathcal D\ll\sum_D(1+L_D^2D^{-1/2}+D/T).
 \quad}                                                              \tag{3}
\]
One can take for \(\mathcal D\) the actual union-of-lags upper sum from the preceding telescopes instead of an asymptotic estimate. In particular there is no factor equal to the number of blocks in the lag budget. The cold-only version uses the corresponding same-floor contacts and works for the shared cold occupation of the earlier dual.

## Pay positives during blocks of sufficiently large averaged cold negative depth

Write \(F_\sharp=\sqrt{|\Lambda_\sharp|/n}\) and \(R_\sharp=\max(1,TN F_\sharp)\). For a nonempty bank, choose widths of order at most
\[
 L_D=\left\lfloor \frac{N D^{1/4}}{G^{3/2}\sqrt{R_\sharp}}\right\rfloor .
\]
They grow on all the slabs, since \(R_\sharp=T^{o(1)}\) and the first clocks are of order \(N^2\). The last short slab may be partitioned at its smaller natural width. By (3), \(\mathcal D\ll G+N^2/(G^2 R_\sharp)\). Every lifted combination \(w=\sum_e I_e\xi_e\) of the same exact orders satisfies \(\|w\|_\infty\le F_\sharp(\sum_e\|\xi_e\|^2)^{1/2}\). With \(\tau=1/(TG)\),
\[
 \sum_B\sum_{i:b_B(i)\ge\tau}|w(i)|H_B(i)
 \le \|w\|_\infty\mathcal D/\tau
 =O\!\left(\frac{N}{G}\Big(\sum_e\|\xi_e\|^2\Big)^{1/2}\right).           \tag{4}
\]
Indeed the contribution of the \(G\) term is \(O(F_\sharp T G^2)=T^{-1/4+o(1)}\), and the other term uses \(R_\sharp\ge TN F_\sharp\). This is an absolute payment of that set of block sites. With \(w=g\), the remaining bank is a signed sum on block sites with averaged cold negative depth \(<1/(TG)\), which is below the original donor cutoff \(M^{-3}/T\) for each fixed \(M\) at large primes. This is a time-local condition on the physical occupation, while the donor cutoff continues to act at its original endpoints.

The cutoff can be lowered further. For fixed \(0<\epsilon<1/2\), multiply the slab widths by \(T^{-\epsilon/2}\) before rounding and use \(\tau=T^{-1-\epsilon}/G\) in (4). The quadratic term in \(\mathcal D\) gains \(T^{-\epsilon}\); the \(G\) term costs \(T^{-1/4+\epsilon+o(1)}=o(N/G)\) after pairing. For the cold occupation version the same-floor contact cost has only the quadratic term, since its initial gap is at most \(|j|\|\delta_D\|\) and there is no floor injection. Hence there one can use any fixed \(0<\epsilon<3/4\), the range in which the block lengths still grow on the earliest slab. In particular the cold-bank cutoff can be smaller than \(n^{-1/2}\).

## Include the contact in the shared occupation support

Let \(\mathcal U_B\) be any compact convex container for the true block \(H_B\), such as site intervals with fixed first mass. With the actual \(\beta_{si}\), put \(\mathcal D_0=\mathcal D-\mathcal D_\beta\). The joint occupation support for the common test \(w\) is exactly
\[
 \sup_{\substack{H_B\in\mathcal U_B\\ \sum_B\langle b_B,H_B\rangle\le \mathcal D_0}}
       \sum_B\langle w,H_B\rangle
 =\inf_{\rho\ge0}
       \left\{\rho\mathcal D_0+\sum_B h_{\mathcal U_B}(w-\rho b_B)\right\}.    \tag{5}
\]
The inequality follows by introducing the single nonnegative multiplier \(\rho\). Equality follows by separating the compact convex image of the block product under the contact and work functionals, after adding the rays of increased contact allowance and decreased work. A feasible point at contact allowance \(\mathcal D_0\) makes the vertical coefficient of a strict separator positive, so it can be normalized to one. This also covers contact constraints attained on the boundary.

Use (5) for \(h_{\mathcal U}\) in the shared occupation dual with \(w=\sum_e I_e\xi_e\). The same already priced \(\beta\) limits the physical contact left for the off-receiver occupation, and the full original price is still subtracted in the first-gate expression. Setting \(\rho=0\) uses the independent block capacities alone. A subcritical bound for the surviving signed shallow block work, or the combined comparison of (5) against the complete original price, is still required. [Exact dual and complete signed price](round-296-warm-bank-shared-occupation-dual.md#charge-one-shared-occupation-vector-in-the-signed-comparison)

## Finite replay

The 1024-bit Arb replay checks the cold–warm lag contact, the block budgets, and the original gated summands on the genuine \(p=181\) and \(p=2069\) trajectories. At \(p=2069\) the priced receiver contact in (3) is about \(7.99\cdot10^{-6}\), alongside about \(1.433\) off-receiver contact in the illustrative ten-block partition. At \(p=181\) the enlarged parity probe and auxiliary order-nine probe have warm off-receiver work about \(-0.085831\). The box-only upper is about \(-0.072098\). The full bulk contact cap leaves this finite upper unchanged, while the tighter observed block-mask contact cap gives about \(-0.072191\). These finite bounds concern the occupation contribution before the remaining first-gate terms. [Replay script](round-296-warm-bank-block-contact-budget-check.py)
