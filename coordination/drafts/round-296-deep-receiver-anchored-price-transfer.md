# Transfer the deep receiver's original warm debit to a positive-sector exterior difference

Use the genuine R295 cold and warm zero starts \(x,y\), original \(v=g/H\), support \(S\), terminal depths \(r_i=-x_b(i)\) on \(S\), and \(\theta=\eta(b-a_0)/\sqrt n\). Keep \(I=[l,m)=[a_0+1,b-\lfloor a_0/G\rfloor)\), the original price \(\beta\), all signed corrections, and the qualifying-prime limsup at fixed sufficiently large \(M\). Let \(C^x_s,C^y_s\) be the actual cold and warm positive factors, \(Z^x=\sum_I C_s^x\), \(Z^y=\sum_I C_s^y\), and \(Z=Z^y-Z^x\). Write \(P,Q,J\) for the positive, negative, and constant projectors and \(Q_*\) for the negative projector anchored to vanish at the mark. The formulas keep the cold receiver occupation explicitly so that the role of the inherited empty-cold-visits hypothesis is visible. [Original price and qualifying family](../../research/gpt-independent-audit-295.md) · [R277 empty-cold-visits hypothesis](../../research/gpt-independent-audit-277.md#physical-class-and-the-original-ledger) · [Earlier anchored negative endpoint test](round-296-warm-restart-anchored-negative-endpoint.md)

## The physical depth cut supplies an anchored Gram gap

For \(L\ge1\) let \(D=\{i\in S:r_i>L\theta\}\), \(v_D=\mathbf1_Dv\), \(S_0=S\setminus D\), and let \(E\) be the off-mark complement of \(S\). The critical endpoint bound gives
\[
 |D|\le \|x_b\|^2/(L\theta)^2=O_\eta(\sqrt n/L^2).
\]
For a sufficiently large fixed \(L_0(\eta)\), all cuts \(L\ge L_0(\eta)\) have \(A_D=I_D^*Q_*I_D\ge cI_D\), with absolute \(c>0\), for large primes. Indeed the physical kernel is flat, so \(\|K_{DD}\|\le L_K|D|/\sqrt n\), and the constant and anchoring rank-one corrections have norm \(O(|D|/n)\). This also works for growing \(L\). If \(D\) is empty the deep probe and debit are zero. Otherwise put
\[
 \psi_D=Q_*I_D A_D^{-1}(v|_D).
\]
It restricts to \(v|_D\) and has \(\|\psi_D\|\ll\|v_D\|\). Increasing the fixed \(L_0\) if necessary, the same entry estimates give \(\|I-2A_D\|_{1\to1}\le1/2\), so \(\|A_D^{-1}(v|_D)\|_1\le4\|v_D\|_1\). Flatness off \(D\) gives
\[
   \|\psi_D|_{D^c\setminus\{0\}}\|_\infty
           \ll \|v_D\|_1/\sqrt n\le C\sqrt{|D|/n}\,\|v_D\|
           =O_\eta(N^{-3}/L)\,\|v_D\|.                                 \tag{1}
\]
There is no Gram-gap assumption on the whole receiver. [Anchored compression and gap criterion](round-296-warm-restart-anchored-negative-endpoint.md#a-price-drop-with-a-gram-gap-fails-the-actual-endpoint-test)

## The deep actual price uses only the exterior centered positive difference

The two true phase identities give
\[
 QZ=-Q\big[(y_m-x_m)-(y_l-x_l)\big],\qquad \|QZ\|=O(1).
\]
By anchoring \(\psi_D\) at the mark, the corresponding exact signed price decomposition is
\[
 \langle v_D,Z^y\rangle=\langle\psi_D,QZ\rangle+\langle\mathbf1_S\psi_D,Z^x\rangle
        -\langle\mathbf1_{S_0}\psi_D,Z^y\rangle
        -\langle\mathbf1_E\psi_D,Z\rangle .                              \tag{2}
\]
The original hinge gives \(\sum_{i\in S}Z_i^y\le\sum_S r_i\le\|x_b\|^2/\theta=O_\eta(T)\). With (1) the second term on the right costs \(O_\eta(N/L)\|v_D\|\). For the last term the negative sector costs \(O(1)\|v_D\|\). The constant value of \(JZ\) is \(n^{-1/2}\sum_s(\mu_s^y-\mu_s^x)=O(T^{-1})\), since the true cross-floor loss gives squared mean difference sum \(O(1)\). Because \(\psi_D\) is centered and vanishes at the mark,
\[
 \left|\sum_{i\in E}\psi_D(i)\right|
   =\left|\sum_{i\in S}\psi_D(i)\right|
   \le \sqrt{|D|}\|v_D\|+|S|\|\psi_D|_{S_0}\|_\infty
   =O_\eta(N^3/L)\|v_D\|.
\]
The exterior constant-sector cost is therefore \(O_\eta(N^{-1}/L)\|v_D\|\). In particular,
\[
 \boxed{\displaystyle
 \langle v_D,\beta\rangle=-\langle\mathbf1_E\psi_D,PZ\rangle
        +\langle\mathbf1_S\psi_D,Z^x\rangle
        +O_\eta\big((1+N/L+N/G)\|v_D\|\big).}                           \tag{3}
\]
Under the inherited assumption \(x_s(i)\le0\) for all \(s\in I,i\in S\), the cold receiver term vanishes. The \(O_\eta((1+N/G)\|v_D\|)\) price correction occurs only once: the original upper bound on \(\|Z^y|_S-\beta\|\) is tested against the restricted original receiver under its hypotheses. In (2) the exact signed full-occupation identity can be evaluated before that correction. [True cold and warm phase estimates](../../research/gpt-independent-audit-277.md) · [Strict-gate price conversion](round-296-warm-bank-joint-warm-price-support.md#bound-the-exterior-and-the-original-receiver-price-with-one-support-function)

On the empty-cold-visits branch and for a depth cut tending to infinity, a uniform bound \(\|\mathbf1_E PZ\|_1=O_\eta(T)\) would give an \(o(N)\) deep price by (1) and (3). The alternative one-sided proof obligation is the exact signed exterior pairing in (3), with a leading minus sign for the price. In the full first-gate upper comparison the deep debit therefore enters with a **plus** sign on \(\langle\mathbf1_E\psi_D,PZ\rangle\) and a minus sign on the retained cold receiver term when it is present. The shallow debit \(\langle\mathbf1_{S_0}v,\beta\rangle\), marked work, threshold, signed bank, and Gram term all retain their original values. The proposed exterior bound and the full first gate remain open. [Original full signed comparison](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Finite replay

The 1024-bit Arb replay at \(p=181,2069\) verifies the two true endpoint phases, the anchored Gram solve, and the exact finite restorations in (2) and (3), including the sign when inserted into the full debit. The finite depth cuts are illustrative. At \(p=2069\) the deep rows carry the original gated price of about \(4.38\cdot10^{-5}\) and a cumulative warm occupation price of about \(0.17981\). Their difference is retained in the finite check. The exterior positive pairing is about \(0.04056\) on this fixture; the replay supplies no uniform bound for it. [Replay](round-296-deep-receiver-anchored-price-transfer-check.py)
