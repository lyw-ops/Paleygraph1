# R296 · Squared receiver mass of the physical sender

Local investigator note for `physical-sender-squared-receiver-mass`, under `cand:delayed-window-negative-tail`. The nine supplied SHA-256 pins, including the coordinator record and checkpoint, match this checkout. The accepted R295 audit supplies the complementary transfer, including the endpoint and sector restorations for which the side draft cites other working notes. The conclusions below do not use those working notes as premises.

## Physical family

Fix the R295 energy constants, marking parameters, \(\eta,\varepsilon>0\) and \(0<\delta<1\). Use counting norms. Take genuine primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(q=\lfloor a_0/G\rfloor\). The zero-start cold and warm midpoint orbits have a common unit mark and bulk floors zero and \(1/(nT)\). Write \(A,C\) for the cold negative and positive factors, \(c\) for the warm positive factor, \(I=(a_0,b)\cap\mathbb Z\), \(\theta=\eta(b-a_0)/\sqrt n\). Use \(c_*\sqrt T\le\|x_b\|^2\le C_*\sqrt T\), the original empty positive cold visits on the receiver, and
\[
 g_i=[-x_b(i)-|x_{a_0}(i)|-\sum_{s\in I}c_s(i)-\theta]_+
 \quad(i\ne0),\qquad g_0=0,\quad H=\|g\|\ge\varepsilon N,\quad v=g/H .
\]
Let \(S=\operatorname{supp}g\), \(r=-x_b\) on \(S\), \(U=A_b-A_{a_0}\), \(\psi=a_{\rm keep}U\), \(Y=-K\psi\). The R283 mask is \(a=\mathbf1_E m_0\). On off-mark \(E\) the R295 cut keeps the maximum positive factor over both floors and both endpoint lists \(a_0-j,b-j\), \(\lfloor T^{3/20}\rfloor<j\le q\), at most \(T^{-3/40}|U_i|\). Every price below uses the original \(\pi_i\). Put \(h_i=\pi_i+(1-\delta)g_i\) on \(S\) and \(b_\delta=\sum_{i\in S:Y_i\le h_i}v_i^2\). All inner prime limits are at sufficiently large fixed \(M\), before the outer \(M\)-limit. A class with only finitely many qualifiers at a given \(M\) has no cofinal test there.

[Original mask and prices](gpt-independent-audit-283.md) · [Accepted R295 transfer](gpt-independent-audit-295.md) · [R295 checkpoint](../coordination/checkpoints/round-295.md)

## What the fixed physical sender can put on the original rows

There is an independent counting-norm estimate, stronger than the accepted weighted estimate. On the entire prescribed qualifying class, including the arithmetic exceptions,
\[
 \limsup_{p\ {\rm qual}}\frac{\|\mathbf1_S(Y-g-\pi)\|_2}{N}
       \ll_\eta M^{-1},\qquad
 \limsup_{p\ {\rm qual}} b_\delta
       \ll_\eta (\delta\varepsilon M)^{-2}.                               \tag{A}
\]
Constants can also depend on the fixed energy constants. The proof uses the physical sender before the Schur lift and the signed deep rectangle in the *same row price*. It does not assume R283's comparison of \(Y\) or \(Z\) with \(g+\pi\). In particular replacing a weighted first-moment estimate by Cauchy–Schwarz in the reverse direction would not give (A).

**Exact source expansion.** Split the terminal negative factor \(A_b=u_0+u_1+u_2\) at \(t_0=(TG^2)^{-1}\), \(t_1=\max(t_0,2L_K\|A_b\|^2/(\eta(b-a_0)))\), with ties lower. Set \(L_K=\sqrt n\max_{ij}|K_{ij}|=O(1)\), \(q_0=M^{-3}/T\), \(q_1=M/(4\sqrt T)\). Use the original prefix water clip \(B\), so \(F=u_1-A_{a_0}+B=\gamma(u_1-A_{a_0})\), \(m_0=\gamma\mathbf1_{|F|>q_0}\), \(0\le\gamma\le1\). Write \(F_{\rm lo}=F\mathbf1_{|F|\le q_0}\). With \(R_i\le r_i<2R_i\) on each original dyadic block, put \(h_R=\max(q_0,M^2T^{-3/2}/R^2)\), \(\Gamma_R=m_0\mathbf1_{|F|\le h_R,\,W\le G^3|F|}\). Write \(X\) for the original signed deep rectangle's sender set, specified below. Define
\[
 D_i=\big(K[(m_0-\Gamma_{R_i}-\mathbf1_{r_i\le M\theta}m_0\mathbf1_X)u_2]\big)_i.
\]
The multiplier lies between zero and one since \(X\) fails the occupation test in every \(\Gamma_R\). Its Paley image is signed. The identity
\[
 m_0U=U+B-(1-m_0)(u_0+u_2)-F_{\rm lo}
\]
follows by first multiplying \(u_1-A_{a_0}\) by \(m_0\). Consequently, on *every* \(i\in S\),
\[
 Y_i-g_i-\pi_i=(\Omega_i-\beta_i)+[x_{a_0}(i)]_+-D_i+e_i ,
 \quad
 e=-(I+K)U+K\big((1-m_0)u_0+F_{\rm lo}
              +m_0\mathbf1_{E^c}U+(a-a_{\rm keep})U\big).                 \tag{B}
\]
Here \(\Omega=\sum_I c_s\). The minus sign on \(KB\) in the price cancels the same term from \(-K\psi\). The minus sign on \(d_i^*\) in the price gives the subtraction of its sender from the multiplier in \(D_i\). These cancellations would fail if one changed the price after selecting receiver rows.

**Counting costs in (B).** R277 (7) gives \(\|\mathbf1_S(\Omega-\beta)\|\ll_\eta1+N/G\) by the three original strict gates. The first cold visit at \(a_0+1\) pays \(\|\mathbf1_S[x_{a_0}]_+\|\le\|x_{a_0+1}-x_{a_0}\|\le1\). The cold endpoint identity gives \(\|(I+K)U\|\ll1+T^{1/16}\), including the constant mode. We have \(\|u_0\|\ll N/G\). At the cutoff \(q_0\), \(|F_{\rm lo}|\le\min(A_b,q_0)+\min(A_{a_0},q_0)\). The terminal first norm and the R275 prefix clipping estimate with \(\asymp a_0/M^2\) preceding steps give costs \(O(N/M^{3/2})\) and \(O(N/M)\) respectively. The preceding average is used only to bound the clipped prefix norm. The R295 physical sender deletion costs \(O_M(T^{7/40})\). All these errors can use counting contraction of \(K\). [R275 endpoint clipping](gpt-independent-audit-275.md) · [R277 counting estimates](gpt-independent-audit-277.md)

For the remaining term split \(E^c=L\sqcup C\) exactly as in R280. Write \(\mathcal P=\{W\le M^3|U|\}\), \(s'=r\) on \(S\) and \(s'=|U|\) elsewhere. Take \(E=\mathcal P\cap\{q_0<s'\le q_1\}\), \(C=\mathcal P\cap\{s'>\max(q_0,q_1)\}\). R280 (D) gives \(\limsup_p\|U_L\|/N\ll_\eta1/M\). On \(C\),
\[
 \|U_C\|_1\le q_1^{-1}\sum_j s'_j|U_j|\ll N^2/q_1 .
\]
Use Cauchy–Schwarz and \(\|U\|+\|r\mathbf1_S\|\ll N\). Hence \(K(m_0 U_C)\) costs \(O_\eta(\theta/M)\) per row by entry flatness, and \(O_\eta(N/M)\) on \(S\) since \(\theta\sqrt{|S|}\le\|x_b\|\). This last step is a restriction to the original receiver. [R280 low-set estimate](gpt-independent-audit-280.md)

**The deep row field.** Always \(|D_i|\le L_K\|u_2\|_1/\sqrt n\le\theta/2\) by the definition of \(t_1\). Thus \(r_i>M\theta\) costs at most \(r_i/(2M)\) per row. For \(r_i\le M\theta\), divide the donors into three groups.

1. On \(W\le G^3|F|\), the remaining deep multiplier is \(m_0\mathbf1_{|F|>h_{R_i}}\). Flatness and \(\sum_{|F|>h}u_2\le\|u_2\|\,\|F\|/h\) bound the row by \(O(N^2/(\sqrt n\,h_{R_i}))\). This is \(O_\eta(r_i^2/(M^2\theta))=O_\eta(r_i/M)\) here. The estimate is pointwise for the actual varying depth cutoff.
2. On \(W>G^3|F|\) outside \(\mathcal P\), both \(\Gamma_{R_i}\) and the rectangle vanish. This is one **common** sender \(m_0u_2\) restricted to these sites. On a deep donor \(U=u_2-A_{a_0}\) and \(|F|=\gamma A_{a_0}\), so \(m_0u_2\le |F|+|U|\). The counting norm is bounded by \(\|F\mathbf1_{W>G^3|F|}\|+\|U_L\|\). R276 (3) at \(G^3\) bounds the first term by \(O(N/G)\), and R280 prices the second. Applying \(K\) once before restricting the receiver gives normalized cost \(O_\eta(1/M)\) in prime limsup. An entrywise absolute kernel estimate on this part is unnecessary. [R276 rejection of each sign](gpt-independent-audit-276.md)
3. On \(W>G^3|F|\) inside \(\mathcal P\), donors with \(m_0\le1/G\) cost at most \(\theta/(2G)\) per row. Donors with \(u_2>Mt_1\) cost at most \(L_K\|A_b\|^2/(Mt_1\sqrt n)\le\theta/(2M)\). Every other nonzero deep coefficient cancels. Indeed \(m_0=\gamma>1/G\), so \(A_{a_0}<M^3|U|/G^2\). At fixed \(M\) eventually \(M^3/G^2<1\). Since \(U=u_2-A_{a_0}\) and \(u_2>0\), this forces \(U>0\) and \(A_{a_0}<M^3u_2/G^2\). All original tests of \(X\) now hold, including \(|F|>q_0\) and \(0<u_2\le Mt_1\), and the receiver satisfies the original closed rectangle gate. The multiplier is exactly zero.

Summing the squared row costs uses \(\|r\mathbf1_S\|\ll N\) and \(\theta\sqrt{|S|}\ll N\). Thus \(\limsup_p\|D\|_{2,S}/N\ll_\eta1/M\). Together with (B) this proves the first part of (A). On the closed subthreshold rows, \(\delta^2 H^2 b_\delta\le\sum_{i\in S}|Y_i-g_i-\pi_i|^2\), proving the second. This identifies the physical obstruction to a uniform lower bound at fixed positive \(\delta\). A proof of that lower bound would exclude cofinal qualification on the class it covers. The counting estimates yield no cofinality in either direction.

There is also a rate improvement for the complementary sign. On \(S\), put \(s_i=g_i+\pi_i\). The original clip \(\nu_i=\mathbf1_{i\in S,\,z_i>0}v_i/\max(s_i,z_i)\) on \(S\), extended by zero, satisfies \(|v_i-\nu_i z_i|\le v_i|s_i-z_i|/s_i\le |s_i-z_i|/H\) on all three branches, including \(z_i\le0\). Both terms vanish off \(S\). With \(e_M=M^{-1}+1/\log(2+M)\), the audited **counting** Schur estimate \(\|z-Z\|/N=O_\eta(e_M)\) in prime limsup, \(Z=-K(aU)\), the sender deletion, and (A) give \(\|v-\nu z\|=O_{\eta,\varepsilon}(e_M)\) in the same sense. The genuine early mean gives \(\|Kf+Z\|=o_M(N)\). Using \(H\nu_i\le1\) then gives
\[
 \limsup_{p\ {\rm qual}}\|t+v\|\ll_{\eta,\varepsilon}e_M .                \tag{C}
\]
The late leg keeps its own original mean. This rate improves the receiver replacement on the full complementary input, including on exceptional primes. [R283 Schur and synchronized-lag estimates](gpt-independent-audit-283.md)

## A lower bound from translated copies of the same physical sender

In (1)–(6) the frequency set is denoted by \(\mathcal F\), distinct from the clipped physical source \(F\) in (B). For a nonzero cyclic shift \(d\), write \(T_df(i)=f(i+d)\), and use the unitary DFT. Define quantities computable **before applying the Paley multiplier** by
\[
 J_d=\sum_i\min(v_i^2,v_{i+d}^2),\qquad
 D_{d,\mathcal F}=\sum_{k\notin \mathcal F\cup\{0\}}
       4\cos^2(\pi kd/n)|\widehat\psi(k)|^2 ,
 \tag{1}
\]
where \(\mathcal F=-\mathcal F\) is an adaptive set of nonzero frequencies. The first independent estimate is a bound on the signed sum \(\psi+T_d\psi\) relative to this overlap. In particular, whenever \(2\|\psi\|\sqrt{|\mathcal F|/n}\le\theta/2\),
\[
 \boxed{\quad b_\delta\ \ge\ \tfrac12
  \left[J_d-\frac{D_{d,\mathcal F}}{4(1-\delta)^2 H^2}\right]_+.\quad}           \tag{2}
\]
This is a sufficient test with no price or Schur field in its right side. Frequencies are removed only in this auxiliary calculation. The same inequality works before qualification's weighted approximation, including when that approximation is poor.

Indeed \(Y+T_dY=-K(\psi+T_d\psi)\) exactly. Let \(P_{\mathcal F}\) be the Fourier projection for this paragraph. The contribution of \(\mathcal F\) has sup norm at most \(2\|\psi\|\sqrt{|\mathcal F|/n}\) by flat Fourier columns and \(|s(k)|\le1\). The zero mode gives zero. On a pair of strictly superthreshold rows the sum of the two prices is at least \(\theta/2\), by the original row floor \(\pi_i\ge\beta_i+\theta/4\). The remaining field there is strictly greater than \((1-\delta)H(v_i+v_{i+d})\). Its total squared norm is exactly \(D_{d,\mathcal F}\), since \(|s(k)|=1\) for \(k\ne0\). The directed pair weight \(\min(v_i^2,v_{i+d}^2)\) is at most \((v_i+v_{i+d})^2/4\). Pairs incident to a closed subthreshold row have total weight at most \(2b_\delta\), by charging that row in each of its two positions. This count also holds for the involution \(2d=0\). Only positive-weight pairs use a threshold, at two sites in \(S\). These two bounds prove (2).

For example, take \(|\mathcal F|\le\lfloor T^{3/2}/G^2\rfloor\). Then the discarded sup norm is \(O(\theta/G)\) uniformly in \(d,\mathcal F\), since \(\|\psi\|\le\|U\|\ll N\). One may keep out the largest Fourier contributions in (1), in conjugate pairs. If \(d=n/2\), only even frequencies enter (1). This tests the even-frequency part of the **masked** endpoint difference. It does not move a multiplier through the original mask. More generally the maximum of the bracket in (2) over all allowed \(d,\mathcal F\) is a source-and-hinge test. For any fixed \(c>0\), the subclass on which this maximum is at least \(2c\) has \(b_\delta\ge c\), with the same \(c\) at every sufficiently large fixed \(M\). By (A) the positive bracket itself has prime limsup \(O_\eta((\delta\varepsilon M)^{-2})\), uniformly under choice of shift and packet. Once this bound is strictly below \(2c\), the intersection has only finitely many qualifying primes at that fixed \(M\). The R295 weighted upper bound alone would also suffice for this exclusion. This reasoning makes no assertion of a uniform last prime in \(M\).

## Where the physical input obstructs this lower bound

On \(S\) the *unmasked* physical sender has the exact positive value
\[
 U_i=g_i+\theta+\Omega_i+[x_{a_0}(i)]_+,\qquad \Omega_i=\sum_I c_s(i).
 \tag{3}
\]
In particular both copies have the same positive sign on overlapping retained receivers. There is a whole depth interval on which one can prove retention up to a small squared receiver mass, without R283's weighted comparison. Use the original deep threshold \(t_1=\max((TG^2)^{-1},2L_K\|A_b\|^2/(\eta(b-a_0)))\), where \(L_K=\sqrt n\max_{ij}|K_{ij}|=O(1)\). Let \(S_1=\{i\in S:r_i\le t_1\}\) (ties included) and \(m_{\rm lost}=\sum_{S_1:a_{\rm keep}(i)\ne1}v_i^2\). Then
\[
 \limsup_{p\ {\rm qual}} m_{\rm lost}\ll_{\eta,\varepsilon} M^{-2}.       \tag{4}
\]
For sufficiently large fixed \(M\), \(q_1=M/(4\sqrt T)\ge t_1\) eventually by the endpoint energy bound. All receivers have \(r>\theta>\max((TG^2)^{-1},M^{-3}/T)\) eventually. At \(i\in S_1\) the middle piece \(u_1(i)=A_b(i)=r_i\), so \(u_1(i)-A_{a_0}(i)=U_i\ge g_i+\theta>0\). The water clip \(B_i\) of the prefix is zero there and \(m_0(i)=1\). Hence failure of the R283 mask here puts the row in the low set \(L=(E\cup C)^c\) of R280. On the other rows in \(S_1\), a failed R295 envelope removes all of \(a_i U_i=U_i\). Since \(g_i\le U_i\), the lost mass is bounded by \((\|U_L\|^2+\|(a-a_{\rm keep})U\|^2)/H^2\). Use the audited R280 estimate \(\limsup_p\|U_L\|/N\ll_\eta M^{-1}\) and the R295 deletion cost \(O_M(T^{7/40})\). [R280 low-set estimate](gpt-independent-audit-280.md) · [R295 sender deletion](gpt-independent-audit-295.md)

Write \(J_d^{11}\) for (1)'s overlap restricted to \(i,i+d\in S_1\). Uniformly in \(d\) and the preceding size of \(\mathcal F\), for all sufficiently large primes at fixed \(M\),
\[
 \frac{D_{d,\mathcal F}}{4H^2}\ \ge\ J_d^{11}-2m_{\rm lost}.                  \tag{5}
\]
To see this, remove from \(\psi+T_d\psi\) its physical-space Fourier projection on \(\mathcal F\cup\{0\}\). This changes *each input coordinate* by at most \(2\|\psi\|\sqrt{(|\mathcal F|+1)/n}=O(\theta/G)\). The remaining squared norm is \(D_{d,\mathcal F}\). On two fully retained receivers (3) leaves at least \(g_i+g_{i+d}+2\theta-O(\theta/G)\ge H(v_i+v_{i+d})\) there. Sum the squared inequality and allow the two appearances of a lost row. This argument applies also to other depth ranges wherever full retention is known.

Consequently (2) cannot certify fixed positive mass from predominantly middle–middle overlap when \([(1-\delta)^2J_d-J_d^{11}]_+\) vanishes in the iterated limit (in particular when all the overlap lies there). More quantitatively a bracket of at least \(2c\) requires
\[
 J_d-J_d^{11}\ \ge\ (2\delta-\delta^2)J_d+2c(1-\delta)^2-2m_{\rm lost}.\tag{6}
\]
At least one end of these additional positive-weight pairs has \(r>t_1\). This is an obstruction **on the genuine orbits to this particular norm test**. It uses the two endpoint values, the physical occupation cut and both floors' keep mask. The remaining prospect for (2) is appreciable overlap incident to deep rows *and* small translated-sender energy (1) outside the deletable frequencies. Deep incidence alone does not prove that energy estimate. Equations (1)–(6) use neither a model of the signs nor a distribution hypothesis on primes.

## Transfer back to the first gate

Here the original two injected lag sources are the means of \(a(x_{a_0-j}-x_{b-j})\) on \([1,\lfloor q/4\rfloor]\) and \([\lceil3q/4\rceil,q]\), inclusive. With the early mean \(f\), use \(t=\nu Kf\) on the original clipped Schur selector. The negative-sector bank means at the successors have window signs \(+\) at \(a_0\) and \(-\) at \(b\). The positive-sector differences keep both endpoints in each window. The late injections use \(+\xi_c,-\xi_c\) at the two physical endpoints of each lag, \(\xi_c=(Q_--P_\Lambda)aKt\). Only the residual bank uses the shallow \(\tau\), including in its Gram coefficient at the sites chosen on the full input. The homogeneous suffix pullback and pooled shortage are those of R294.

For clarity, in the audited endpoint expression let \(u=x_b-x_{a_0}\), \(Q=Q_-\), \(Q_c=Q-P_\Lambda\). The physical complement replaces \(-\langle t,KaQ_cu\rangle\) by \(-\langle v,K(a_{\rm keep}U-aP_\Lambda U)\rangle\). Algebraically old minus new is
\[
 -\langle t+v,KaQ_cu\rangle+\langle v,KaQ_c(u+U)\rangle
 +\langle v,Ka(I-Q)U\rangle-\langle v,K((a-a_{\rm keep})U)\rangle .
\]
The first uses \(t\approx -v\) with normalized prime-limsup cost \(O_{\eta,\varepsilon}(e_M)\) by (C), improving the square-root rate recorded in R295. The second uses \(Q_c(u+U)=Q_c(C_b-C_{a_0})\) and endpoint speed. The third retains the constant mode as well as the positive-sector velocity, at cost \(O(1+T^{1/16})\). The last uses the genuine sender deletion. Thus on exceptional primes the full leading expression is
\[
 \langle v,Y\rangle-P_M^* + e_J[\tau]-\langle g_-,u\rangle
       +\langle v,K(aP_\Lambda U)\rangle .
\]
There is no change to \(aP_\Lambda U\) when cutting frequencies of \(\psi+T_d\psi\) in (1). On the entire divisor-gap class the bank vanishes and the projected-mask norm is \(O_M(G^{-2})\). Residual-bank emptiness alone kills its work and Gram term. The projected correction requires its own bound. Ford's ambient density statement, conditional here on the estimates quoted in the R295 audit, enters none of (1)–(6).

The price \(P_M^*=\sum_Sv_i\pi_i\) is charged once. In full, \(\pi_i=\beta_i+\theta-(KB)_i+(K[(1-\Gamma_{R_i})u_2])_i-d_i^*\), including the signed deep rectangle. The warm summands in \(\beta_i\) obey \(s\in I\), \(s<b-\lfloor\sqrt T/G\rfloor\), \(|x_s(i)|<G^2r_i/\sqrt T\), and \(J_0^{-1}\sum_{0\le j<J_0}|x_{s+j}(i)|<r_i/G\) for \(J_0=\max(1,\lfloor\sqrt T/G^3\rfloor)\). The lower price floor in the proof of (2) leaves this score intact. Deep and trimmed rows keep their charge. Every original row keeps slack \(v_i(([z_i]_+-\pi_i)^2/\pi_i+2[-z_i]_+)\), including zero and negative Schur rows. The full-score transfer carries \(+e_L+e_0+e_\Lambda-e_r-E_{\rm few}-E_{287}\) with \(e_r=D_+-D_-\), and the complementary correction restores \(-e_0-e_L\). Both signed gross height crossings, the signed quotient, both \(+2E_{\rm few}+2E_{287}\) donor restorations and all original coefficient cuts persist. The activity or matched signed-activity, pre-\(3T\) drift, first-rectangle prefix and matching payments, and both exterior Schur legs and Gram cuts remain the inherited transfer premises. The signed test off the excluded subclass is still
\[
 \limsup_M\limsup_{p\ {\rm qual}} N^{-1}
 [W^*+e_J[\tau]+\sum_{s<b}w_s-L]_+=0\quad\text{(open)} .
\]
Here \(W^*\) uses the accepted R295 deletions and the pooled work and original shortage are unchanged. [Accepted joint comparison and restorations](gpt-independent-audit-295.md) · [Original signed crossings](gpt-signed-high-component-crossings-287.md)

## Evidence and bounded replay

**Analytic evidence.** (B) is an identity for the original endpoint masks. The three estimates for its deep field give (A) in counting norm before using any weighted row comparison. The translated-pair lower bound (2) is finite whenever its explicit frequency condition holds. Its value and the mask obstruction (5) can be computed without reading \(Y\). Only a fixed positive margin in (2) gives the class-specific exclusion. None of the estimates assumes the existence of infinitely many qualifying primes.

**Exact arithmetic and models.** The standard-library replay checks 3,456 rational donor configurations in (B), including 24 forced cancellations by the signed rectangle. Nonzero residuals exercise each of the three deep-donor cases. This checks the scalar algebra on model inputs. A four-site cyclic model with \(K=-(I-\mathbf1\mathbf1^*/4)\), \(\psi_i=2(-1)^i\), \(g_i=1\), \(\pi_i=\delta=1/2\), and shift one attains \(b_\delta=1/2\) at zero translated cost. Reducing the sender amplitude to one puts the positive outputs exactly at the cutoff and gives \(b_\delta=1\). The first example shows sharpness of the factor \(1/2\) in the pair count. Neither is a Paley orbit.

**Outward interval controls.** A 1024-bit Arb replay reconstructs the genuine small cold and warm endpoints and the full prices. The following checks use \(\delta=1/2\). The first mass uses the off-mark R283 sender before the occupation-envelope deletion. For the second column of masses, maximize each signed row over *all* even submasks of that sender by summing the positive parts of the contributions grouped by \(\{j,-j\}\). Each row whose maximum is below threshold is bad for every such deletion.

| \(p\) | \(M,\eta\) | Receivers | \(b_{1/2}\) before keep | Lower mass for all such submasks | Nonzero shifts checked |
|---:|---|---:|---:|---:|---:|
| 53 | \(4,119/1000\) | 2 | 1 | 1 | 25 |
| 97 | \(2,1/200\) | 2 | 0 | 0 | 47 |
| 181 | \(2,119/1000\) | 2 | 1 | 1 | 89 |

For each shift the spatial squared norm of the paired output agrees with the centered translated input norm squared within an enclosure containing zero of absolute size below \(10^{-50}\). The same tolerance verifies (B) on each priced row. On these fixtures the prescribed long-lag sender list is empty. No altered lag list or deep bank enters the table.

**Physical binary64 diagnostic with a nonempty sender list.** Take \(p=1{,}032{,}193\), generator 11, \(n=516{,}096\), \(T=81\), \(a_0=9\), \(b=324\), \(\eta=1/200\), \(\delta=1/2\). The replay checks primality, the primitive generator and the even symbol by integer arithmetic. It evolves both true zero starts and takes the envelope over both floors at the two prescribed clocks \(a_0-2,b-2\), since \(L=1,q=2\). A second pass computes the original gated debit. Numerically \(\|x_b\|^2/\sqrt T=0.627323205\), \(H/N=0.00170482542\). The finite endpoint tests pass for \((c_*,C_*,\varepsilon)=(1/2,1,10^{-3})\). The 150 receivers have strictly negative interior cold visits (largest value about \(-0.00122343\)). All lie in \(S_1\) and all retain their full physical sender.

| \(M\) | Nonzero kept sender sites | Nonzero sender sites removed by keep | Closed bad rows / 150 | Smallest \(Y_i-\pi_i-g_i/2\) | \(\|Y-g-\pi\|_{2,S}/N\) |
|---:|---:|---:|---:|---:|---:|
| 4 | 212,519 | 9,372 | 0 | 0.000579328 | 0.00374154 |
| 16 | 243,827 | 21,830 | 0 | 0.000568972 | 0.00374305 |
| 64 | 243,837 | 22,565 | 0 | 0.000567477 | 0.00374437 |

The largest nonzero-shift overlap is about \(0.085956\), attained at \(d=96{,}514\). For every nonzero shift, even removing any 37 nonzero frequencies leaves the normalized cost in (2) above 20,498 at all three \(M\)'s. The check uses the minimum of the full translated energies from autocorrelation and subtracts four times the largest 37 squared unitary Fourier amplitudes of the centered sender before normalization. This bound allows every such removal, including ones too large for the finite price condition. The deep donor set, rectangle and positive gated warm debit are empty on this sample. The direct row identity errors are below \(2.4\cdot10^{-18}\). This is floating-point evidence. At \(q=2\) the original early lag block is empty, so the experiment tests the well-defined physical row statistic only. There is no numerical evaluation here of a nondegenerate full-window first gate or of a cofinal family.

Run from the repository root. The last command uses two streaming orbit passes at one fixed prime. The first uses only the standard library. The other two use the repository virtual environment.

~~~sh
python3 -B research/paley-296-physical-sender-squared-receiver-mass-check.py
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-296-physical-sender-squared-receiver-mass-check.py --interval
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-296-physical-sender-squared-receiver-mass-orbit.py
~~~

## Verdict

**The general lower-mass question stays open.** On any cofinal qualifying class (A) forces squared mass \(O_\eta((\delta\varepsilon M)^{-2})\) in the inner prime limsup. The gain comes from controlling the error of the common physical sender in counting norm on every original receiver. The complementary sign error improves to \(O_{\eta,\varepsilon}(M^{-1}+1/\log(2+M))\). Neither estimate constructs a cofinal qualifying prime sequence. Formula (2) excludes qualification at sufficiently large fixed \(M\) on each class with a uniform positive translated-pair margin. No prime class specified by the divisor gap, or by qualification alone, has been shown to satisfy that margin. Finite or empty intersections have no asymptotic contribution at that \(M\). The assumption \(H\ge\varepsilon N\) already excludes empty hinges.

1. **Use the translated test only with a separate source of deep overlap.** The missing independent estimate is a fixed positive lower bound for \(J_d-D_{d,\mathcal F}/(4(1-\delta)^2H^2)\) for some actual shift and permitted frequency set on a specified class. By (6) this requires a quantified share of pairs incident to \(r>t_1\). Reusing the shallow receiver overlap, or the original weighted comparison, cannot provide it. An exclusion by this test removes only its own class from the first gate.
2. **On the remaining primes, prioritize the signed residual warm class contrast in R295 (10).** Use the original probes on the crowded, low-loss cells after the paid deletions. Even if the recent contrast is subscale, the persistent minimum still shares the pooled credit. Exceptional primes retain the Gram, sector and full-mask projection corrections with one full price. R287 (7), cofinal qualification, growing energy, ordered Jacobi and the ordinary prime theta limit remain open. [R295 residual contrast](gpt-signed-recent-warm-increments-295.md)
