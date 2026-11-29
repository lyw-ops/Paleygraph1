# R251 fixed bias at one marked coordinate

**Verdict for \(\texttt{cand:fixed-bias-antisymmetric-root}\).** Dividing each actual activation row by its marked entry gives the same vector at every bias. The resulting antisymmetric Paley column pairing vanishes identically. Subtracting just the applied bias leaves a measurable symmetric-bias difference, exactly \(W_0(0)^2/4\) per unit bias. A coherent centered reflection has this difference below the proposed scale while its energy is critical. Thus the comparison supplies no new implication for the prime first tail. The obstruction to a second bulk measurement holds on the eligible primes themselves.

## Actual stationary rows

Let \(p\equiv1\bmod4\) be prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(r=(4T+1)^{-1}\), \(t_*=\tfrac12\log(4T+1)\), and \(\delta=\tanh t_*=(1-r)/(1+r)\). Use counting inner products, \(e=e_0\), \(j=\mathbf1/\sqrt n\), \(P=I-jj^\top\), and the real symmetric centered Paley operator \(K\), with \(Kj=0\) and \(K^2=P\). Biases are fixed independently of \(p\) in \([-H,H]\) for a fixed \(0<H<2\). Put \(m_h=1-h^2/4>0\). The zero-bulk-floor family solves
\[
 W_h=\delta K U_h+h e,\qquad U_h(i)=|W_h(i)|\ (i\ne0),\qquad
 s_h:=U_h(0)=\sqrt{W_h(0)^2+4m_h}.
\]
The activation is 1-Lipschitz in counting norm, so the map on \(W_h\) is a contraction with constant at most \(\delta<1\). Its unique solution is inversion-even by uniqueness. Its nonnegative factors \(X_h=(U_h+W_h)/2,\ Y_h=(U_h-W_h)/2\) have pointwise product \(m_he\). At zero damping \(s_h=2\). Bias zero at \(t_*\) recovers the true hard endpoint. Denote it by \(u=U_0,\ w=W_0\), and write \(x=w(0),\ s=s_0=\sqrt{4+x^2},\ E=\|w\|^2\).

Normalize \(V_h=U_h/s_h\). The equation for \(V_h\) resets the mark to 1 and maps each bulk coordinate to \(\delta|(K V_h)(i)|\). This map is also a contraction with constant at most \(\delta\). Hence \(V_h=V_0\) for every \(h\). In particular \(U_h=c_h u,\ W_h=h e+c_h w\) with \(c_h=s_h/s>0\). The marked product gives \(4c_h^2-2hx c_h-4=0\), so
\[
 c_h=\sqrt{1+(hx/4)^2}+hx/4,\qquad
 c_hc_{-h}=1,\qquad c_h-c_{-h}=hx/2.                         \tag{1}
\]
These formulas also construct the solution directly. Every actual bulk sign, including every zero, agrees across all biases. The marked sign can switch. The unit-mark argument applies to every strictly positive choice of compensation at this single mark with the same bulk and damping. Changing that product alone can only change \(c_h\).

## Crossed identities with both switch terms and the mean

Use the physical marked log \(\xi_h=\log(X_h(0)/\sqrt{m_h})\). Thus \(X_h(0),Y_h(0)=\sqrt{m_h}\exp(\pm\xi_h)\), respectively. For biases \(h,k\) set
\[
 B_{hk}=\sum_{i\ne0}X_h(i)Y_k(i),\qquad
 C=(B_{hk}+B_{kh})/2,\qquad S=(B_{hk}-B_{kh})/2.
\]
Here \(C=\tfrac12\sum_{i\ne0:W_h(i)W_k(i)<0}|W_h(i)W_k(i)|\ge |S|\). Zeros give zero in both directions. Put \(\mu_h=\langle j,U_h\rangle,\ \nu_h=\langle j,W_h\rangle=h/\sqrt n\). Adding and subtracting the two actual crossed pairings gives
\[
\begin{aligned}
 4\big[\sqrt{m_hm_k}\cosh(\xi_h-\xi_k)+C\big]
 &=\mu_h\mu_k-hk/n
   +\langle PU_h,PU_k\rangle-\langle PW_h,PW_k\rangle,\\
 4\big[\sqrt{m_hm_k}\sinh(\xi_h-\xi_k)+S\big]
 &= (h\mu_k-k\mu_h)/\sqrt n
    +\langle PW_h,PU_k\rangle-\langle PU_h,PW_k\rangle\\
 &= h s_k-k s_h.                                                \tag{2}
\end{aligned}
\]
Indeed \(PW_h=\delta KU_h+hPe\). Self-adjointness cancels the two \(K\) terms on the second line, and \(\langle Pe,PU_k\rangle=s_k-\mu_k/\sqrt n\) restores the full marked value. Both mean terms in (2) matter for exact equality. In the symmetric identity one may expand the right side as
\[
 \mu_h\mu_k+(1-\delta^2)\langle PU_h,PU_k\rangle
        -k c_h x-h c_k x-hk.
\]
In particular its diagonal says \(\mu_h^2+(1-\delta^2)\|PU_h\|^2=4+2h c_h x\). The polarization in (2) already includes all switches. Applying (1) to the actual bulk gives \(C=S=0\) identically. This conclusion uses uniqueness of the nonlinear row, without freezing a sign matrix.

## Root increments at the requested scale

The bias at zero damping contributes \(\alpha_h=\operatorname{atanh}(h/2)\) to the marked log. Indeed \(\sinh\alpha_h=h/(2\sqrt{m_h})\). With \(k=0\), (2) gives the exact signed log increment after subtracting that contribution:
\[
 D_h=(\xi_h-\alpha_h)-\xi_0
 =\operatorname{arsinh}\!\left(\frac{h s}{4\sqrt{m_h}}\right)
  -\operatorname{arsinh}\!\left(\frac{h}{2\sqrt{m_h}}\right).
                                                                    \tag{3}
\]
Equivalently,
\[
 \sqrt{m_h}\,[\sinh(\xi_h-\xi_0)-\sinh\alpha_h]
    =\frac{h}{4}(s-2)=\frac{h x^2}{4(s+2)}.
\]
Thus \(D_{-h}=-D_h\), the symmetric pair returns \(2D_h\) after subtracting the bare log difference, and the average of the two physical logs returns \(\xi_0\). To check uniformity, at \(h=0\) the diagonal of (2) gives \(\langle j,u\rangle\le2\). Positivity and the Paley entry bound \(\max |K_{ij}|\le\sqrt p/n\) give \(|x|\le 2\delta\sqrt{p/n}=O(1)\). Formula (1) bounds \(c_h\) above and away from zero uniformly. On this bounded range the derivative of \(\operatorname{arsinh}\) is bounded above and away from zero at all arguments in (3). Consequently \(|D_h|\asymp_H |h|x^2\), with the sign of \(h\) when \(x\ne0\).

The actual amplitudes paired with \(Ke\) can be given without logarithms. For every fixed \(0<|h|\le H\),
\[
\begin{aligned}
 R_h
 &=\frac{[W_h(0)-h]-[W_{-h}(0)+h]}{2h}
 =\delta\left\langle Ke,\frac{U_h-U_{-h}}{2h}\right\rangle
 =\delta\langle Ke,xu/4\rangle
 =x^2/4,\\
 R^{\rm norm}_{hk}
 &=\frac{W_h(0)-h}{s_h}-\frac{W_k(0)-k}{s_k}
 =\delta\langle Ke,U_h/s_h-U_k/s_k\rangle=0 .                   \tag{4}
\end{aligned}
\]
For a single nonzero bias against zero the unscaled column difference is \((c_h-1)x\). The coefficient identity \(c_h-1=(hx/2)c_h/(1+c_h)\) gives the same scale. The exactly zero pairing in (4) is prime-uniform \(o(\sqrt r)\) for every pair. Before removing the dilation, \(R_h=o(\sqrt r)\) or \(D_h=o(\sqrt r)\) at fixed nonzero \(h\) is equivalent to \(|w(0)|=o(r^{1/4})\). Here \(\sqrt r\asymp T^{-1/2}\). This identifies the remaining scalar as a one-point question about the unbiased prime row. The family gives no estimate of its rate on primes. In R232 the quantity at this scale was a difference between two widths and could detect a sector imbalance. Equation (3) samples only one width. [R232 width comparison](gpt-moving-width-mass-growth-232.md#root-drift-detects-a-persistent-sector-imbalance-at-the-prescribed-width)

## Obstruction at critical energy for a coherent reflection

Even the retained one-point condition can hold with critical energy for actual hard stationary rows of a coherent centered reflection. Use the specific Walsh control on \(n=2m^2,\ m=2^\ell\), with the same \(T,r,\delta\). The R246 five-cell computation gives \(E\sim(2-\sqrt2)^2/[m(1-\delta)^2]\asymp\sqrt T\). We deduce the marked bound at this endpoint from that computation as follows. Write its unbiased row as \(aV+bU_0+cW_0+dV_1\), using **only in this paragraph** the four orthonormal basis vectors and coefficients of the Walsh construction. Each coefficient is \(O(\sqrt E)=O(m^{1/6})\). On the exterior of size \(N=n-2m\), the row equals \(L\pm c/\sqrt N\) in equal numbers, where \(L=av_o+ds_o\) and \(|v_o|+|s_o|=O(m^{-3/2})\). Hence \(L=O(m^{-4/3})\). The coefficient equation \(b=\delta\langle W_0,u\rangle\), with \(W_0=\pm1/\sqrt N\) on the exterior and zero elsewhere, yields \(|b|\le\delta\sqrt N |L|=O(m^{-1/3})\), since \(||L+y|-|L-y||\le2|L|\). At the mark only \(V\) and \(U_0\) contribute, with values \(O(m^{-1/2})\) and \(O(1)\). Therefore \(x=O(m^{-1/3})\). [Five-cell equations and energy, R246 (7)](gpt-two-width-scalar-prime-bound-246.md#exact-stationary-comparison-for-the-coherent-walsh-control) · [Walsh construction](../coordination/roadmaps/delayed-window-signed-sector-obstruction.md#an-exact-coherent-reflection-obstruction-at-the-same-window)

It follows that \(R_h=O(m^{-2/3})=O(r)=o(\sqrt r)\), and (3) gives the same bound on \(D_h\) for fixed \(h\). Thus the one-point condition fails to force subcritical energy even with the general centered-involution equations and \(O(n^{-1/2})\) entry size. This is an abstract obstruction. An implication from \(|w(0)|=o(r^{1/4})\) to \(E=o(\sqrt T)\) restricted to eligible Paley primes would require additional arithmetic information connecting the mark to the rest of the row.

## Exact transfer that survives on eligible primes

For every admissible \(h\) the full response gives
\[
 \frac{\|W_h-h e\|^2}{c_h^2}
 =E,\qquad
 \frac{\mu_h^2}{4c_h^2}+\frac{rE}{(1-r)^2}=1.                  \tag{5}
\]
The second identity is the unbiased diagonal of (2), using \(\|w\|^2=\delta^2\|Pu\|^2\). A full-energy or normalized mass estimate from (5) gives precisely the R250 energy test. If \(E=o(\sqrt T)\), R227's nonexpansive comparison bounds the zero-floor orbit through \(b=4T\) by \(3\sqrt E\) in counting norm. Its R220 D2 transfer then gives the unscaled original credited squared tail \(o(n^{7/6})\) for every fixed positive threshold, with \(a=\lfloor\sqrt T\rfloor,\ b=4T\) and original orbit floor \(1/T\). No converse from the tail is used. The pole-free scalar formulas (1)–(4) hold throughout the energy range; they give no new prime bound for (5). The retained flat mean pairing of R250 remains an energy-equivalent route. The prime-uniform energy estimate, original first tail and ordinary theta limit remain open. [R227 transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail) · [R250 flat mean estimate](gpt-prime-mixed-boundary-saturation-250.md#remaining-proof-obligation)

## Finite check and provenance

For \(p=5\), \(n=2,\ T=2,\ \delta=4/5\). The nonidentity Fourier sign is \(\chi_5(1-4)=-1\), so \(K=-P\). Write the unit-mark activation as \((1,v)\); its bulk equation gives \(v=\delta(1-v)/2=2/7\), and the centered response is \((-2/7,2/7)\) times the marked activation. Thus \(x=-4/\sqrt{45}\). At \(h=\pm1\) the marked activations are \(s_{\pm1}=14(\sqrt{46}\mp1)/45\), by the positive marked quadratic. The signed mark is \(W_{\pm1}(0)=\pm1-2s_{\pm1}/7\). It switches sign, its bulk stays positive, its counting sum is exactly \(\pm1\), and (4) gives \(R_1=4/45,\ R^{\rm norm}_{1,-1}=0\). This is one exact finite check, independent of an asymptotic extrapolation. [Paley sign convention](paley-220-pair-spread-census-orbit.py)

The following independent decimal Picard replay uses the two coordinates directly at all three biases. It is a rounded diagnostic of the exact example above. Run the block with Python 3.

```python
from decimal import Decimal as D, getcontext

getcontext().prec = 60
delta = D(4) / 5

def solve(h):
    a = b = D(0)
    for _ in range(300):
        s = (a*a + 4 - h*h).sqrt()
        z = delta * (abs(b) - s) / 2
        a, b = h + z, -z
    return a, b, (a*a + 4 - h*h).sqrt()

plus, zero, minus = (solve(D(h)) for h in (1, 0, -1))
a, b, s = plus
c, f, t = minus
assert c < 0 < a and min(b, f) > 0
tol = D('1e-45')
assert abs(a+b-1) < tol and abs(c+f+1) < tol
assert abs((a-1)/s - (c+1)/t) < tol
assert abs((a-c-2)/2 - D(4)/45) < tol
assert abs((a-c-2)/2 - zero[0]**2/4) < tol
print("p=5 passed")
```

The R250 coordinator record and six mission input files matched the supplied SHA-256 digests. The current-record check passed, and the checked mission export matched the stored same-stem mission byte for byte. This is the research-lane author's assessment. [Checked mission](../coordination/missions/round-251/fixed-bias-root-identity.md) · [R250 acceptance](round-250-acceptance.json)
