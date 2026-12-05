# The restart contact budget alone allows a full-size price change

Use the actual R295 receiver \(v\ge0\) with counting norm one, support \(S\), the genuine zero-start cold and warm paths \(x,y\), and the common decision interval \(I=[l,m)\) with \(l=a_0+1\). Let \(u_l=x_l\) and continue on the same warm floor as \(y\). Write \(w_s=C_F(u_s)\), \(c_s=C_F(y_s)\), \(f=1/(nT)\) for the common off-mark floor, and
\[
 W_i=\sum_{s\in I}w_{si},\qquad V^u=\sum_{i\in S}v_i W_i,\qquad
 B=f|I|\,|S|,\qquad D_0=\frac{l(n-1)}{nT} .
\]
The warm restart identity gives \(\sum_{s,i}F_i(c_{si}-w_{si})^2/(c_{si}w_{si})\le D_0\). On \(S\) the original terminal depth satisfies \(r_i=-x_b(i)>\theta=\eta(b-a_0)/\sqrt n\). The qualifying norm gives \(\theta^2 |S|\le \|x_b\|^2=O(N^2)\), so \(|S|=O_\eta(T^{3/2})\), \(B=O_\eta(N^{-6})\) and \(D_0\asymp N^{-2}\). The mark is outside \(S\). [Restart loss](round-296-warm-bank-chronological-price-support.md#restart-on-the-warm-floor-to-obtain-a-contact-budget-without-boxes) · [Original receiver and threshold](../../research/gpt-independent-audit-295.md#reviewed-family-and-original-comparison)

## Optimizing the previous scalar bound still gives almost the entire price

For \(t>0\), the receiver certificate with the known contact cap is
\[
 \mathcal U(t)=tD_0+\sum_{s\in I,i\in S}(\sqrt{tf+v_iw_{si}}-\sqrt{tf})^2.
\]
For \(a\ge0\), the difference \(a-(\sqrt{tf+a}-\sqrt{tf})^2\) lies in \([0,2\sqrt{tf a}]\). Cauchy–Schwarz over the receiver clocks, followed by completing the square in \(\sqrt t\), shows
\[
 \mathcal U(t)\ge tD_0+V^u-2\sqrt{t B V^u}
                \ge \big(1-B/D_0\big)V^u .                            \tag{1}
\]
As \(t\downarrow0\), the upper bound tends to \(V^u\). Thus even its optimum with the known cap can improve on the full restarted receiver price by at most the relative factor \(B/D_0=O_\eta(T^{-1})\). It cannot yield a subscale price error on a subclass with \(V^u\ge cN\) for fixed \(c>0\). This conclusion is uniform and uses no assumptions about the time distribution of \(w\). [Previous scalar certificate](round-296-warm-restart-receiver-price-transfer.md#a-one-sided-receiver-certificate-using-only-the-restarted-occupation)

An explicit positive array explains the limitation. For a total allowance \(D>0\), scale \(w_{si}\) by \(\sigma=(1+D/B)^{-1}\) on all receiver rows and leave other coordinates equal to \(w\). Its loss against \(w\) is exactly \(B(1-\sigma)^2/\sigma=D^2/(D+B)\le D\); its price drop is \(DV^u/(D+B)\). Thus any conclusion using only this contact relaxation would need a receiver-restricted allowance \(D=o(B)\) when \(V^u\asymp N\) to force an \(o(N)\) price drop. This is a necessary scale for that relaxation. The array is only a scalar relaxation, since its chronological recurrence and time-slice first masses are not imposed.

## Use the exact physical hinge caps to test whether that obstruction survives

The original hinge gives positive row caps on \(S\) for occupation in \(I\):
\[
 U_i=r_i-|x_{a_0}(i)|-\theta-Hv_i
       =\sum_{a_0<s<b}c_{si}\ge \sum_{s\in I}c_{si}>0.
\]
Neither \(v\) nor the hinge is recomputed on the restarted path. For any row cap \(U_i\) define its relative excess and an explicit bound for the associated contact cost by
\[
 k_i=[W_i/U_i-1]_+,\qquad C_{\rm cap}= f|I|\sum_{i\in S} k_i .
\]
When \(C_{\rm cap}<D\), take \(\lambda=(D-C_{\rm cap})/B\) and \(m_i=\max(\lambda,k_i)\). The single row factor \(\sigma_i=1/(1+m_i)\) makes \(\sigma_iW_i\le U_i\) and yields a price drop at least \(\lambda V^u/(1+\lambda)\). Indeed its row loss is exactly \(f|I|m_i^2/(1+m_i)\le f|I|(\lambda+k_i)\), so summing over \(S\) stays within \(D\). This constructs a feasible array even for the joint contact and exact physical row-cap relaxation. If \(C_{\rm cap}\le (1-\epsilon)D_0\) for fixed \(\epsilon>0\), then its price drop is at least \((1-O_{\eta,\epsilon}(T^{-1}))V^u\).

There is also an exact scalar test for row-cap feasibility with a given contact budget. For each row, minimize its contact over positive arrays with sum at most \(U_i\). The minimizer is \(w_{si}\) if \(W_i\le U_i\); otherwise it is
\[
  u_{si}(\xi_i)=\frac{w_{si}}{\sqrt{1+\xi_i w_{si}/f}},\quad
  \sum_{s\in I}u_{si}(\xi_i)=U_i,\quad \xi_i>0 .                       \tag{2}
\]
The displayed sum decreases continuously from \(W_i\) to zero, and the formula follows by minimizing \(f(z/w_{si}+w_{si}/z-2)+\xi_i z\) over each \(z>0\). The summed contact of (2) is the exact minimum required by the row caps in this relaxation. In particular it is bounded above by \(C_{\rm cap}\) and bounded below by the rowwise Cauchy–Schwarz test
\[
 \sum_{i\in S}\frac{f(W_i-U_i)_+^2}{U_i \max_{s\in I}w_{si}}.
\]
For the lower bound, multiply \(\sqrt{w/z}-\sqrt{z/w}\) by \(\sqrt{wz}\), sum over the row, and use \(\sum_s w_sz_s\le U_i\max_s w_s\). These bounds are on a constraint of the original receiver and the restarted history.

## Restore every actual off-mark first mass at subscale contact cost

Let \(E\) be the off-mark complement of \(S\), and \(M_{E,s}=\sum_E w_{si}\). Keep the row factors \(\sigma_i\) on \(S\) and the restarted mark. On \(E\), multiply every \(w_{si}\) at clock \(s\) by \(1+\tau_s\), where
\[
 \tau_s=\frac{\sum_{i\ne0}c_{si}-\sum_{i\ne0}w_{si}+d_s}{M_{E,s}},
 \qquad d_s=\sum_{i\in S}(1-\sigma_i)w_{si} .                         \tag{3}
\]
This restores the genuine warm off-mark first mass at every clock. For the denominator, the true warm mean is bounded below uniformly at clocks \(s\ge1\). In fact \((Ky_{s+1})(0)=(Ky_s)(0)/2+\phi_F(y_s)(0)/2-\mu_s^y/\sqrt n\). The unit mark gives \(\phi_F(y_s)(0)/2\ge1\); the zero-start growth bound gives \(\mu_s^y/\sqrt n=O(T^{-1})\) for \(s\le b\). The zero start gives \((Ky_s)(0)\ge1-O(T^{-1})\), and flatness of the genuine marked row gives \(|(Ky_s)(0)|\le 2L_K\mu_s^y\), with \(L_K=\sqrt n\max_{ij}|K_{ij}|=O(1)\). Hence \(\mu_s^y\gtrsim1\), also \(\mu_s^u\gtrsim1\) by the restart gap. The restart mark is \(O(\sqrt T)\). On \(S\), \(\sum_{s,i\in S}c_{si}\le \sum_S r_i\le\|x_b\|^2/\theta=O_\eta(T)\), and at each clock \(\sum_S|w_{si}-c_{si}|\le \sqrt{|S|}\,O(N^{-1})=O_\eta(\sqrt T)\) by the 1-Lipschitz positive activation. Thus \(M_{E,s}\gtrsim\sqrt n\) uniformly at large primes.

In (3), the squared sum of the removed receiver masses satisfies \(\sum_s d_s^2\ll_\eta T^2\) by the same \(O_\eta(T)\) total bound on the true receiver and the \(O_\eta(\sqrt T)\) per-clock difference. The off-mark first-mass gap is \(\sqrt n(\mu_s^y-\mu_s^u)-(c_{s0}-w_{s0})\). The exact restart loss gives \(\sum_s|\mu_s^y-\mu_s^u|^2=O(N^{-2})\). The squared marked gaps sum to \(O(T/N^2)\) by the pointwise restart bound. It follows that \(\sum_s\tau_s^2=O_\eta(N^{-2})\) and \(|\tau_s|=o(1)\) uniformly. The additional off-receiver contact is therefore
\[
    f|E|\sum_{s\in I}\frac{\tau_s^2}{1+\tau_s}=O_\eta(N^{-6}).        \tag{4}
\]
If \(C_{\rm cap}\le (1-\epsilon)D_0\), apply the receiver construction at \(D=(1-\epsilon/2)D_0\). Equation (4) fits in the remaining allowance for large primes. The same near-total receiver price drop is then feasible even with all original off-mark first masses imposed. The test does not require an artificial constraint on the first masses.

Where the actual restarted receiver carries decision-size price and the cap costs little, the unweighted contact certificate, the original hinge caps and the true off-mark first masses still allow nearly all of that price to disappear in a relaxed array. Additional information is needed to pay the price difference there. The signed chronological positive-sector pairing and a receiver-specific contact improvement remain available. The two signed selected-mask terms, the Gram term and the full original first gate remain open. No existence of a cofinal subclass with large \(V^u\) and small cap cost is assumed. [Signed chronological comparison](round-296-warm-restart-receiver-price-transfer.md#keep-the-timed-selected-masks-in-the-signed-contrast)

## Finite replay

The 1024-bit Arb replay uses the genuine receivers and restart paths at \(p=97,2069\). It verifies the original row caps from the hinge, the scalar lower bound for seventeen trial multipliers, the receiver scaling loss and the exact restoration of the actual time-slice first masses. In these fixtures the row caps already contain the restarted receiver masses. The constructed scaling drops about \(85.45\%\) and \(61.62\%\) of the corresponding restarted price, and rebalancing the time-slice masses uses about \(0.0003551\) and \(0.00002996\) of \(D_0\), respectively. The arrays illustrate the relaxation and are not warm paths. [Replay script](round-296-warm-restart-receiver-contact-obstruction-check.py)
