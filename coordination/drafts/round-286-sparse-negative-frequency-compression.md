# Compensated deletion of sparse negative-sector frequencies

Post-dispatch calculation for **cand:delayed-window-negative-tail**, pending independent review. Keep the original frozen \(D_f=aK(\nu Kf)\), its physical sender \(E\), the compensated forcing columns \(J'\), and the complete original charge in [R285 (10)](../../research/gpt-signed-cold-bulk-occupation-285.md). Let \(w'=R_{J'}D_f\), \(Q=Q_-\), \(N_T=T^{1/4}\), and \(O_h=\sum_{t\in I}\gamma_h(t)C_t\). Work in counting norm, fixing sufficiently large \(M\) in the qualifying-prime limit. This gives a separate sufficient way to remove a family of height levels with a shared short cyclic period, even if their component counts in R286 are large.

## Spectral coefficients of the original compensated adjoint

Use unit counting-norm characters \(\chi_\xi(i)=n^{-1/2}e_n(\xi i)\). For a negative mode \(s(\xi)=-1\), write \(G_{J'}=I_{J'}^* Q I_{J'}\) and \(c=G_{J'}^{-1}I_{J'}^*QD_f\). Since \(D_f\) is supported on \(E\), \(\|D_f\|=O_{\eta,\varepsilon}(1)\), and \(\|c\|=O_{\eta,\varepsilon}(1)\), one has
\[
 |\langle w',\chi_\xi\rangle|
 \le \|D_f\|\sqrt{|E|/n}+\|c\|\sqrt{|J'|/n}
 \ll_{\eta,M,\varepsilon}T^{-1/4}.                                  \tag{1}
\]
The actual lower height cut gives \(|E|\le M^6 T^2(\|x_b\|^2+\|U\|^2)\ll_{\eta,M}T^{5/2}\), as in the original route. The compensated columns satisfy \(|J'|=O_{\eta,\varepsilon}(\sqrt n)\) and \(G_{J'}\succeq I/4\). The corresponding coefficients vanish identically on the complementary modes by the defining projector. In particular a decision family with \(\|w'\|\gg1\) needs \(\gg_{\eta,M,\varepsilon}\sqrt T\) frequencies carrying its squared norm, even before any choice of cyclic order.

## A joint spatial and frequency projection

Let \(\Lambda\) be any possibly adaptive symmetric set of negative frequencies with \(|\Lambda|=o(\sqrt T)\), and let \(\mathcal F_\Lambda\) include their orthonormal Fourier vectors. Symmetry means invariance under \(\xi\mapsto-\xi\). Equivalently use a real cosine and sine basis when needed. This leaves all resulting probes real. Define
\[
 B_\Lambda=\mathcal F_\Lambda^* R_{J'}\mathcal F_\Lambda .
\]
It satisfies
\[
 B_\Lambda=I_\Lambda-
        (I_{J'}^*\mathcal F_\Lambda)^*G_{J'}^{-1}
                         (I_{J'}^*\mathcal F_\Lambda),\qquad
 \|I_\Lambda-B_\Lambda\|\le 4|J'||\Lambda|/n=o(1).
\]
The formula follows by using \(Q\chi_\xi=\chi_\xi\), and the bound is the squared Frobenius bound on the rectangular restriction with all entries of modulus \(n^{-1/2}\). With the empty case interpreted as zero correction, put
\[
 e=R_{J'}\mathcal F_\Lambda B_\Lambda^{-1}\mathcal F_\Lambda^*w',
 \qquad w_\Lambda=w'-e .
\]
The correction is the orthogonal projection of \(w'\) onto the span of \(R_{J'}\mathcal F_\Lambda\) inside \(\mathrm{ran}\,R_{J'}\). In particular \(w_\Lambda\) still vanishes on \(J'\), belongs to the negative sector, and satisfies \(\mathcal F_\Lambda^* w_\Lambda=0\) exactly. By (1) and the inverse bound,
\[
 \|e\|^2=\langle\mathcal F_\Lambda^* w',
                 B_\Lambda^{-1}\mathcal F_\Lambda^* w'\rangle
     \ll_{\eta,M,\varepsilon}|\Lambda| T^{-1/2},\qquad
 |\langle e,O_h\rangle|\ll_{\eta,M,\varepsilon}\sqrt{|\Lambda|}.
 \tag{2}
\]
The scalar uses the actual whole \(QO_h\), whose norm is \(O(N_T)\) by R284 (8). This is a compensation of the same score, including the changes on columns outside \(J'\).

Off \(J'\), each row of \(R_{J'}\mathcal F_\Lambda\) has \(\ell^2\)-norm \(O(\sqrt{|\Lambda|/n})\). Indeed its direct character row has exactly that norm, and the correction through \(I_{J'}\) costs at most \(O(\sqrt{|J'|/n})\cdot4\sqrt{|J'||\Lambda|/n}\) by flatness. Thus \(\|e\|_\infty\ll_{\eta,M,\varepsilon}|\Lambda|T^{-1/4}/\sqrt n=o(T^{-5/4})\), including the zero entries on \(J'\). The original cap \(O_{\eta,\varepsilon}(G/\sqrt T)\) for the full adjoint is preserved.

## Price in the actual time-gated comparison

Use the auxiliary height \(F_i^0=\mathbf1_{i\notin J'\cup S}\sum_{t\in I}\gamma_h(t) C_t(i)\mathbf1_{L_t(i)\le\theta}\), with the original cold \(L_t\). This uniform time gate avoids dependence on the particular adjoint used for a subsequent spectral deletion. For \(w_\Lambda\) the gross price of \(L_t>\theta\) is at most \(\|w_\Lambda\|_\infty\theta^{-1}\sum C_tL_t\ll_{\eta,\varepsilon}N_T/G\) by R285 (7). Both \(w'\) and \(w_\Lambda\) vanish on \(J'\), and the true cold visits on \(S\) are zero. R285 (9) handles the original relative gate of \(w'\). Therefore the actual score satisfies
\[
 B_{\rm keep}=\langle w_\Lambda,F^0\rangle
       +O_{\eta,M,\varepsilon}(N_T/G+\sqrt{|\Lambda|}).               \tag{3}
\]
The whole original \(P_M^*\) is used in comparing the scores. This statement compares the net signed tests against the common charge.

Consider a measurable set of levels \(\mathcal L\subset[0,\max F_i^0]\). If all the negative frequencies of \(\mathbf1_{\{F_i^0>y\}}\), for almost every \(y\in\mathcal L\), are contained in one common set \(\Lambda\) of size \(o(\sqrt T)\), those levels have zero signed contribution against \(w_\Lambda\). A special case is a common shift period \(d\mid n\), \(d=o(\sqrt T)\), for these superlevel sets. The indicator of each such set has Fourier support in the modes divisible by \(n/d\), so use the negative part of that subgroup. This handles periodic levels even if they have many spatial runs in the selected R286 order. The remaining levels and any lack of a small common spectral set still need their signed comparison.

## Finite checks

An in-memory 1024-bit replay used the actual R285 taper and compensated adjoint on five archived allocations at \(p=53,97,181\). It selected a true nonzero negative frequency and its conjugate per prime. In real sine and cosine coordinates, it compared the joint Gram solve with the nested correction above, checked all eliminated coordinates and modes, and checked the exact signed difference against the whole tapered cold occupation. These are finite controls of the projection and score identities. The asymptotic cardinality allowance follows from (1)–(2).
