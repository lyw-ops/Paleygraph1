# Combining time and receiver deletions for cold positive visits

Unreviewed follow-up to the cold marking and moment bounds. Use the original cold orbit, original warm occupation and threshold, honest cold binary masks with a fixed even zero-tie convention, and the shared backward operator. Put \(P_t=\{i\ne0:m_{ti}=1\}\). Let \(\mathcal P\) have time row \((1_{P_t}v)^\mathsf T\).

For an even subset \(U\subseteq S\) and a set of charged times \(E\subseteq I\), use the unnormalized terminal \(w=1_{S\setminus U}v\). In the exact charged identity its hinge value is \(H_w=\langle g,w\rangle\). Thus \(H-H_w=\|1_Ug\|^2/H\) for \(H>0\). The original test's signed prefix, threshold and entire warm occupation use \(w\) in each pairing. All donor sites remain allowed, even those in \(U\).

Discard the complete marked observations on \(E\) at cost \(O(\sqrt{|E|})\) by fixed-terminal loss. The static plus increment restricted to \(I\setminus E\) differs from its all-window sum by a term of cost \(O(G\sqrt{|E|})\), again by fixed-terminal loss. On \(I\setminus E\), the difference between the mixed and static-plus increments, and the whole minus rectangle there, are paid by the operator/trace price for the moving \(1_{P_t}w\). Consequently
\[
 \left|H+B^c(w)+D(w)+C_w+
     2\sum_{t\in I\setminus E}q_{+,t}
       \langle1_{P_t}k,L_t(1_{N_t}w)\rangle\right|
 \ll \frac{\|1_Ug\|^2}{H}+1+G^2+G\sqrt{|E|}
       +G\|\mathcal P_{I\setminus E,S\setminus U}\|_* .
\]
For \(H=0\), all pairings and the quotient are taken as zero. The proof uses each fixed-terminal bound uniformly on norm at most one. It permits selecting \(E,U\) from the actual data. Restricting the test in columns does not require rebuilding the honest adjoint.

As a purely forward sufficient case, form the bipartite graph on charged times and terminal inversion atoms, with edges at assigned positive visits. If a vertex cover consists of \(o(\sqrt T/G^2)\) times and \(o(T)\) frequency sites at \(E_b=O(\sqrt T)\), the trace remainder vanishes and all errors above are subcritical, using the fourth-moment site bound. For the full \(E_b\le8T\) range, the sixth-moment site budget is \(o(T^{2/3}/G^{4/3})\). This accepts a union of a sparse time set and sparse site set, even if neither type alone covers the graph at its own budget.

For a finite diagnostic the weighted vertex cover can be found by a minimum cut. Give a time capacity \(1/(\sqrt T/G^2)\) and an atom capacity its number of sites divided by the chosen site budget. Send directed edges from source to times, from times to their incident atoms with capacity larger than the sum of all vertex capacities, and from atoms to sink. The cut value is the minimum sum of scaled time and site counts and equals the maximum fractional visit flow under the same capacities. A uniform \(o(1)\) bound would carry the positive visits and their temporal terms to the one remaining signed rectangle. This is a conditional reduction. It supplies no uniform cover bound or sign estimate for that rectangle.
