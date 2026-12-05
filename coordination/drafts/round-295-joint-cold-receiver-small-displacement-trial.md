# Small cold displacement supplies extra receiver trial rows

Use the genuine R294 decision family, both actual zero starts, original receiver \(v=g/H\) with \(H\ge\varepsilon N\), same signed lag windows and complete price. Write \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(q=\lfloor a/G\rfloor\), and \(\ell=b-a\). Take qualifying primes at each sufficiently large fixed \(M\) before the outer limit. This calculation strengthens the receiver necessary test and constructs trial coefficients on additional actual coordinates. It awaits independent review. [Original signed comparison](../../research/gpt-independent-audit-294.md) · [Previous soft-row trial](round-295-joint-cold-warm-receiver-soft-row-trial.md)

At each aligned start \(s\) let \(u_s=x_{s+\ell}-x_s\) be the actual cold lag and \(\mathcal E_s=-\langle u_s,u_{s+1}-u_s\rangle\). Use the centered Fourier projectors \(Q=Q_-^0\), \(Q_+^0\), and \(Z=\{i\ne0:x_t(i)\le0\text{ for all }a<t<b\}\). The original receiver is contained in \(Z\). Let \(P_Z^-\) project onto the negative Fourier vectors supported in \(Z\). Define the orthogonal projector \(\widehat Q=Q-P_Z^-\), so \(\widehat QK=-\widehat Q\). Write \(m_s=P_Z^-u_s\), \(z_s=\widehat Q u_s=Qu_s-m_s\), and \(f_0=\widehat Qv\). These are the same witness and receiver after subtracting the paid persistent zero component.

## The true cold sign estimate pays rows of small displacement

Let \(W_s\) be the previous soft four-secant weight, set to zero on \(Z\). Its averaged quadratic cost on \(Qu_s\) is \(O(N/\sqrt L+1)\) on the original blocks with \(L=q\), and on \([a-L,a-1]\) with \(L=\lfloor c a\rfloor\). Since it annihilates \(m_s\), this is also its cost on \(z_s\).

Define a second weight directly from the *displacements*, on every physical coordinate, by
\[
 B_s(i)=\min\left(1,\frac1{n(|u_s(i)|^2+|m_s(i)|^2)}\right),            \tag{1}
\]
with value one at a zero denominator. Then \(\|B_s^{1/2}u_s\|^2+\|B_s^{1/2}m_s\|^2\le1\). Let \(R_s^+,R_s^-\) be the actual hard signs of the same-floor **cold** secant at \(s,s+\ell\), before any \(Z\) exclusion. The true lag identity gives
\[
 \|R_s^+Qu_s\|^2+\|R_s^-Q_+^0 u_s\|^2\le2\mathcal E_s .               \tag{2}
\]
On the first mask, simply drop \(B_s\) from the norm. On the second use \(Qu_s=u_s-Q_+^0u_s\) and the squared triangle inequality. Thus
\[
 \|B_s^{1/2}Qu_s\|^2\le4\mathcal E_s+2,
 \qquad \|B_s^{1/2}z_s\|^2\le8\mathcal E_s+6.                         \tag{3}
\]
The second bound follows by subtracting \(m_s\) and using its weighted norm in (1). This permits weights on \(Z\), including at permanently negative sites. The proof uses the paid Fourier component there and does not require \(B_s\) to vanish on it. [Exact cold lag mismatch](round-295-joint-cold-lag-sign-gram.md)

Put \(\widehat W_s=\max(W_s,B_s)\) coordinatewise and \(\widehat G_s=\widehat Q\widehat W_s\widehat Q\) on \(\operatorname{ran}\widehat Q\). Using the telescope for \(\mathcal E_s\) and (3) gives
\[
 \mathbb E_s\langle z_s,\widehat G_s z_s\rangle\ll N/\sqrt L+1.          \tag{4}
\]
Thus the enlarged rows preserve the earlier averaged scale. In particular the argument neither assumes nor requires a gap at the persistent zero modes. Compression by \(\widehat Q\) enforces that removal exactly on both sides of the new Gram.

## Construct coefficients on the new rows and retain the base-scale test

Set \(\lambda=N^{-2}=T^{-1/2}\). On \([a-\lfloor c(\varepsilon)a\rfloor,a-1]\) with \(c(\varepsilon)>0\) fixed sufficiently small, the actual witness satisfies \(-\langle f_0,z_s\rangle\ge\varepsilon N/2\) and \(\|z_s\|=O(N)\) by the original receiver hinge and lag comparison. Cauchy–Schwarz in the shifted Gram and Jensen's inequality with (4) show
\[
 \mathbb E_s\widehat\Psi_s(\lambda)\ge c_\varepsilon>0,
 \qquad \widehat\Psi_s(\lambda)=\lambda\langle f_0,(\widehat G_s+\lambda I)^{-1}f_0\rangle.       \tag{5}
\]
On each original lag block the same reasoning keeps the fixed lower bound at shift \(\sqrt G/N^2\). Since \(\widehat W_s\succeq W_s\), inverse monotonicity makes \(\widehat\Psi_s\) no larger than the previous soft mass on this same compressed space. [Actual receiver and base-scale witness](round-295-joint-cold-receiver-base-gram-mass.md)

The exact physical weighted dual now reads
\[
 \widehat\Psi_s(\lambda)=\min_{\alpha_i=0\ {m when}\ \widehat W_s(i)=0}
 \left(\|f_0-\widehat Q\alpha\|^2+\lambda\sum_{i:\widehat W_s(i)>0}|\alpha_i|^2/\widehat W_s(i)\right).              \tag{6}
\]
Use the row map \(\widehat W_s^{1/2}\widehat Q\) on the compressed space. In particular, the finite positive or soft physical rows can include sites in \(Z\) because the target and trial are already projected off its exact negative Fourier atom.

Let \(E_s=\{i:\widehat W_s(i)\ge\lambda G^2\}\). It contains the earlier shallow warm rows and every site, including in \(Z\), at which
\[
 |x_{s+\ell}(i)-x_s(i)|^2+|m_s(i)|^2\le\frac{N^2}{nG^2}.              \tag{7}
\]
This condition uses the endpoint difference rather than the two absolute heights. The explicit trial \(\alpha=-\mathbf1_{E_s}Kv\) in (6) has penalty at most \(G^{-2}\); its approximation error is exactly \(-\widehat Q\mathbf1_{E_s^c}Kv\). Hence
\[
 \widehat\Psi_s(\lambda)\le\|\widehat Q\mathbf1_{E_s^c}Kv\|^2+G^{-2}.   \tag{8}
\]
There is also a smooth explicit trial \(\alpha_i=-\widehat W_s(i)(Kv)_i/(\widehat W_s(i)+\lambda)\), giving \(\widehat\Psi_s(\lambda)\le\sum_i\lambda|(Kv)_i|^2/(\widehat W_s(i)+\lambda)\). This follows by dropping the contraction \(\widehat Q\) in the residual norm and adding the pointwise penalty. Equation (8) retains the exact projected residual and makes its remaining region explicit. A qualifying family still needs a nonvanishing average of that residual. An upper bound tending to zero would exclude the class, but the remaining upper estimate and the signed first gate against the full original price are open.

## Finite replay

On the enlarged \(p=181\), \(T=5\) control, use the same illustrative usable threshold \(1/4\) and shift \(1/\sqrt5\) as in the soft-row test. The inherited interval pivots certify \(P_Z^-=0\) on this fixture. At the actual pair \((2,20)\), the usable rows increase from 50 to 80, with all 30 additions on persistent negative coordinates. The old and enlarged shifted receiver masses are \(0.4191342968037\) and \(0.3004701600154\), and the explicit smooth trial costs \(0.3371357755073\). At \((0,18)\) the usable count is 76, including 26 persistent rows, with enlarged mass \(0.3122419452365\). The 1024-bit Arb replay checks the physical weighted mismatch bound, monotonicity of the mass and the two explicit trial upper bounds. The exact threshold-trial residual identity is enclosed below \(10^{-50}\) in absolute value. [Replay script](round-295-joint-cold-receiver-small-displacement-trial-check.py)
