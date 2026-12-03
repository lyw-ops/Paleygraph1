# One marked readout for the whole comparison, with the mark fixed in the projected dynamics

Use the actual R292 qualifying family, original bank tests, single receiver price and marked comparator. Take qualifying primes first at each sufficiently large fixed \(M\). This calculation uses the common physical time \(m=b-q\) and awaits independent review. [R292 audit](../../research/gpt-independent-audit-292.md) · [Common-time identities](round-293-common-time-window-and-comparator.md)

## Put all tests on the actual cold state through m

Let \(b_j\) be the original signed state tests for \(B_{\mathcal H}\). Gather the tests at \(j\ge m\) into \(\widetilde b_m=\sum_{j\ge m}b_j\); the actual cold speed costs \(O_M(N_T/G)\). Let \(c_j\) be the original signed marked tests **before** the maximal row comparator is added. Their pooled work is
\[
 D_{\rm sep}=\sum_j\langle c_j,F_j\rangle-(\Theta+V).
\]
This is the exact R291 warm-match identity written before reallocating the row cap. In particular all rows and the true warm time gate are contained in \(V\). Pull the tests at \(j\ge m\) through the true chord to \(\widetilde c_m=\sum_{j\ge m}P_{j,m}^*c_j\), using homogeneity of \(F_j\) after \(m\). Keep both earlier sequences unchanged. For all \(j\le m\) the marked response has no omitted marked terms before its terminal time, so \(\|F_j-x_j\|=O(1)\) by the R289 bound on propagated bulk work. With \(f_j=\widetilde b_j+\widetilde c_j\), we have \(\sum_{j\le m}\|f_j\|=O_M(1)\) and
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-(\Theta+V)+
       \sum_{j\le m}\langle f_j,x_j\rangle+O_M(1+N_T/G).             \tag{1}
\]
The spatial sites, bank receiver and all original warm payments are those of the original comparison. No projection has been applied to the states that determine them.

## Project only the constant and the actual marked site

Write \(j=\mathbf1/\sqrt n\), \(p_0=e_0-\mathbf1/n\), \(q_0=Ke_0\), and \(a=\|p_0\|^2=1-1/n\). Let \(P=I-jj^*-p_0p_0^*/a\). Its range is the centered fields that vanish at the mark. The true states are centered, so
\[
 \langle f_j-Pf_j,x_j\rangle=x_j(0)\langle p_0,f_j\rangle/a.
\]
The genuine mark height bound \(\sup_{j\le b}|x_j(0)|=O(T^{1/8})\) follows from the kernel column bound, the cold speed, and the exact mean energy identity. Thus replacing all the tests by \(Pf_j\) costs \(O_M(T^{1/8})\), including the original marked tests that have no low Fourier support. [Actual marked height](round-293-one-mark-trace.md)

Run a **single** projected bank and comparator adjoint
\[
 \lambda_m=Pf_m,\qquad \lambda_s=Pf_s+P L_s^*\lambda_{s+1},\qquad k_s=K\lambda_{s+1},\qquad 0\le s<m .
\]
Here \(L_s=(I+KD_s)/2\) is the true cold–warm chord. The projected step \(PL_s^*\) is unchanged if the marked entry \(D_s(0,0)\) is set to zero for the purposes of propagating \(\lambda\): the extra adjoint term is supported on \(e_0\) and \(Pe_0=0\). Apply midpoint dissipation with that zero marked entry. It gives
\[
 \sum_{s<m}|k_s(0)|^2\ll_M1,
 \qquad \sum_{s<m,i\ne0}(1-D_s(i,i)^2)|k_s(i)|^2\ll_M1 .           \tag{2}
\]
For multiple terminal tests, telescope individually and then take the space-time triangle inequality. The off-mark affine work remains \(O_M(1)\) by the same physical R289 ratio. The observation bound in (2) contains no marked damping factor.

## Exact cancellation of the marked slope in the state transfer

Since \((I-P)x_s=x_s(0)p_0/a\), its transfer into the projected adjoint is exactly
\[
 \tfrac12\langle (I-P)x_s,D_s k_s\rangle
 =\frac{x_s(0)}{2a}\left( D_s(0,0)k_s(0)-\frac1n\langle \mathbf d_s,k_s\rangle\right),
\]
where \(\mathbf d_s=\operatorname{diag}D_s\). The true direct mark work using the **original** physical chord is \(\alpha_sk_s(0)\), with \(\alpha_s=(\sqrt{x_s(0)^2+4}-D_s(0,0)x_s(0))/2\). Adding the terms gives
\[
 \frac{\sqrt{x_s(0)^2+4}}2 k_s(0)+E_s,
 \qquad E_s=\frac{x_s(0)}{2a}\left(\frac{D_s(0,0)}n k_s(0)-\frac1n\langle \mathbf d_s,k_s\rangle\right).
\]
The errors have absolute sum \(O_M(T^{9/8}/\sqrt n)=o_M(1)\), using \(\|\mathbf d_s\|\le\sqrt n\), bounded adjoint norms and the actual height bound. The modified marked slope was only used in the backward loss (2), so the cancellation above still uses the original cold intercept. Telescoping from zero and substituting in (1) yields the two-sided signed comparison
\[
 S_\sharp[\tau]+D_{\rm sep}
  = e_J[\tau]-(\Theta+V)+
     \frac12\sum_{s<m}\sqrt{x_s(0)^2+4}\,(K\lambda_{s+1})(0)
       +O_M(N_T/G+T^{1/8}+1).                                      \tag{3}
\]
The two sets of tests feed the same adjoint, the same physical observation and the same coefficient at every time. There is no marked-slope threshold. The full existing warm budget and threshold are subtracted once. A proof that the positive part of (3) is subscale on the genuine family is still required. [Physical bulk ratio and loss](../../research/gpt-signed-receiver-defect-289.md)

For a quantitative near-zero test without changing the adjoint, let \(d_s=D_s(0,0)=\tanh C_s\), with \(C_s\) the mean of the two hyperbolic mark heights and \(U_s\) their half difference. At times \(|d_s|\le\varepsilon\le1/4\),
\[
 0\le \tfrac12\sqrt{x_s(0)^2+4}-1
    =\cosh(C_s+U_s)-1\ll\varepsilon^2+\sinh^2 U_s.
\]
The cross-floor loss gives \(\sum_s\sinh^2 U_s=O(1)\). Against the unweighted observation bound in (2), replacing the mark coefficient by one on these times therefore costs \(O_M(1+\varepsilon^2\sqrt T)\). For example \(\varepsilon=T^{-1/8}/G\) gives a two-sided error \(O_M(1+N_T/G^2)\). This identifies the actual direct readout even at an exact marked-slope zero, without imposing a sign on it. [Mark variation and common-floor identity](round-293-mark-direction-variation.md)

## Finite replay

The enlarged \(p=181\) R292 control has the common time \(m=18\). The 1024-bit Arb check reproduces the exact pulled-back bare mark work and its full \(\Theta+V\) subtraction. For the combined marked and bank tests, the projected cold endpoint pairing is \(+0.04811207451317\). It equals marked work \(+0.04859787212758\), bulk work \(-0.00048791687710\) and the explicit mean correction \(+0.00000211926269\). The unweighted square sum of the marked observation is \(0.00052427900686\). At every step the checker verifies that changing the backward slope at the mark to zero leaves the projected propagation exactly the same and checks its unweighted loss. Algebraic residuals enclose zero with absolute bounds below \(10^{-50}\). The finite calculation checks the combined readout and its error bookkeeping. It gives no asymptotic upper bound for its work against the genuine price. [Replay script](round-294-one-clamped-mark-readout-check.py)
