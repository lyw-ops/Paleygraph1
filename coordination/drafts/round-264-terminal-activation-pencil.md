# Where the actual terminal activation lies in the real pencil

Post-dispatch calculation pending independent review. Use the genuine centered \(K,S,C,A,D=I-C,L=K-S,\Lambda=KD^2=LKL\) of the [R264 starting calculation](round-264-real-pencil-binomial-cut.md). Let \(E_\tau=\mathbf1_{[-\tau,\tau]}(\Lambda)\). The other \(D\) in the charged debit is the original threshold payment, which stays in the definition of \(g\).

## A high-pencilled inverse estimate with one derivative

For any centered \(y\) and integer \(h\ge1\), summing \(C^{t+1}y-C^ty=-C^tDy\) twice gives
\[
 C^hy-y=-hDy+\sum_{t=0}^{h-2}(h-1-t)C^tD^2y.
\]
Contraction implies \(\|Dy\|\le 2\|y\|/h+(h-1)\|D^2y\|/2\). Optimizing the integer \(h\), using \(\|D\|\le2\) when \(\|D^2y\|\ge\|y\|\), and letting \(h\to\infty\) if \(D^2y=0\), proves
\[
 \|Dy\|\ll\sqrt{\|y\|\|D^2y\|}.
\]
For \(y=\Lambda^{-1}(I-E_\tau)f\), the two factors are at most \(\|f\|/\tau\) and \(\|f\|\), respectively, because \(D^2=K\Lambda\). Since \(L=KD\) and \(K\) is orthogonal on the centered space, taking adjoints gives
\[
 \|\Lambda^{-1}(I-E_\tau)L\|
 =\|L\Lambda^{-1}(I-E_\tau)\|\ll\tau^{-1/2}.
 \tag{1}
\]
All inverses are restricted to the high spectral space. In particular for any centered \(a\),
\(\|(I-E_\tau)a\|\ll\tau^{-1/2}\|Da\|\), using \(\Lambda a=L Da\). This is an estimate for the true nonnormal contraction and the signed real self-adjoint pencil, rather than a transfer from the binary projector.

## Use the genuine two terminal activations

Write \(A_\pm^0=(\phi_b^0\pm x_b)/2\), \(a_\pm=P A_\pm^0\), \(\mu=\langle j,A_\pm^0\rangle\), \(j=\mathbf1/\sqrt n\), \(e_0\) for the marked coordinate, \(q=Pe_0\), \(k=Ke_0\), \(h_0=PM_bj\) and \(\varepsilon_b=2/\phi_b^0(0)\). The equality of the two means follows from centering \(x_b\). The genuine terminal signs and marked slope give
\[
 S a_-=-a_-+\varepsilon_b q-\mu h_0,\qquad
 S a_+= a_+-\varepsilon_b q-\mu h_0.
\]
For example the marked coefficient in the first identity is \((1+M_b(0))A_-^0(0)=2/\phi_b^0(0)\). The second coefficient uses \((1-M_b(0))A_+^0(0)\) and has its displayed minus sign. Apply \(K\), and use \(\delta_b=P_+A_-^0-P_-A_+^0\), where \(P_\pm=(P\pm K)/2\). The exact equations are
\[
 Da_-=2P_+A_-^0-\varepsilon_b k+\mu K h_0,\qquad
 Da_+=2P_-A_+^0+\varepsilon_b k+\mu K h_0 .
 \tag{2}
\]
Here \(\|h_0\|\le1,\ \varepsilon_b\|k\|\le1\), and both forbidden sector norms are at most \(\|\delta_b\|\). In particular (1) gives
\[
 \|(I-E_\tau)a_\pm\|\ll \tau^{-1/2}(1+\mu+\|\delta_b\|).
 \tag{3}
\]
At critical terminal energy \(E_b=O(\sqrt T)\), the exact energy law gives \(\mu^2=1-\langle x_b,\delta_b\rangle-\|\delta_b\|^2=O(1)\), using \(\|\delta_b\|\ll T^{-1/4}\). With \(\tau=T^{-1/2}\log(2+T)\), (3) is \(o(T^{1/4})\). Across \(E_b\le8T\), use the inherited \(\mu=O(G)\), \(G=\log(2+T)\), and \(\tau=T^{-1/2}G^3\) for the same conclusion. Both thresholds also permit the two-sided binomial cut in the starting calculation.

## A sufficient spatial test for the charged score

The original hinge satisfies \(g\le A_-^0\) pointwise and \(v=g/H\) is nonnegative, with zero at \(H=0\). For \(H>0\),
\(\langle A_-^0,v\rangle\ge H\) and \(\langle A_-^0,v\rangle=\langle a_-,Pv\rangle+\mu\langle j,v\rangle\). The mean term is \(O(G)=o(T^{1/4})\). Thus at the appropriate threshold above,
\[
 H\le \langle E_\tau a_-,E_\tau Pv\rangle+o(T^{1/4})
 \le \sqrt{E_b+2}\,\|E_\tau Pv\|+o(T^{1/4}).
 \tag{4}
\]
All terms used to select \(v\) are the original debit. This sufficient test for the first tail needs no late phase payment, no zero-visit hypothesis and no drift substitution. On a violating critical subsequence it instead forces nonvanishing low-pencilled receiver mass for the same actual \(E_\tau\) that enters the localized binomial score. In the higher energy range it preserves the scale \(H/\sqrt{E_b+2}\). A uniform bound \(\|E_\tau Pv\|=o(T^{1/4}/\sqrt{E_b+2})\) would suffice. Equations (1)–(4) give the necessary low concentration and the conditional conclusion. The actual prime bound on this low mass and the original signed comparison remain open.

## A fixed-moment test for the genuine centered pencil

The spectrum of \(\Lambda=KD^2\) lies in \([-4,4]\). Define the positive self-adjoint contraction \(R=I-\Lambda^2/16\) on the centered space. For an integer \(q_1\ge1\), let \(f_{q_1}(\lambda)=[1-(1-\lambda^2/16)^{q_1}]/\lambda\), with value zero at zero. Since the numerator lies between zero and \(\min(1,q_1\lambda^2/16)\), the operator bounds are \(\|f_{q_1}(\Lambda)\|\ll\sqrt{q_1}\) and \(\|\Lambda f_{q_1}(\Lambda)\|\le1\). Applying the interpolation behind (1) to \(f_{q_1}(\Lambda)y\) and taking adjoints gives \(\|f_{q_1}(\Lambda)L\|\ll q_1^{1/4}\). Thus
\[
 \|(I-R^{q_1})a_-\|
 \le \|f_{q_1}(\Lambda)L\|\|Da_-\|
 \ll q_1^{1/4}(1+\mu+\|\delta_b\|).
\]
The original hinge obeys
\[
 H\le \sqrt{E_b+2}\,\langle Pv,R^{2q_1}Pv\rangle^{1/2}
    +O(q_1^{1/4}(1+\mu+\|\delta_b\|)+\mu).
 \tag{5}
\]
At critical energy, a sufficient test along that branch is
\[
 \lim_{q_1\to\infty}\ \limsup_{p\to\infty}
       \langle Pv,R^{2q_1}Pv\rangle=0 .
\]
Here the inner limit is at fixed power, and the error in (5) divided by \(T^{1/4}\) tends to zero before increasing \(q_1\). Every power uses the full actual centered pencil and true receiver. In the growing branch, (5) permits a quantitative moving-power test with \(q_1 G^4=o(T)\) and \(\langle Pv,R^{2q_1}Pv\rangle=o(T^{1/2}/(E_b+2))\). This parallels the R262 alternative but permits an analysis directly on the true pencil including both rank effects. Neither a prime estimate for these returns nor an interchange of limits has been established.

## The exact fixed atom in the signed outgoing score

Let \(P_0=\mathbf1_{\{0\}}(\Lambda)\) on the centered space. The interpolation in (1) shows \(\ker\Lambda=\ker(I-C)\). Since \(C\) is a contraction, its fixed space is reducing and is also \(\ker(I-C^*)\). Moreover \(KCK=C^*\), so \(K\) preserves this fixed space. On it the true defect
\[
 I-C^*C=\varepsilon_b^2q q^*+h_0h_0^*
\]
vanishes, and \(P_0q=P_0k=P_0h_0=0\). For the genuine centered affine expansion
\(\delta_t=(A-I)x_t+\varepsilon_b k+K r_t\), it follows that
\[
 P_0\delta_b=0,\qquad
 P_0\delta_s=P_0Kr_s,\qquad
 P_0Y_A=-P_0Kr_s ,
 \quad Y_A=\sum_{t=s}^{b-1}A^{b-1-t}K(r_{t+1}-r_t).
\]
Thus in the exact outgoing score one can remove the fixed atom simultaneously from the centered homogeneous term and its entire signed activity term, without any smallness premise. On a phase-paid comparison it can be removed from the homogeneous term alone at the proved activity cost. The two-sided cut of the starting draft then only needs \(E_\tau-P_0\) in the retained pairing when using \(P_0^\perp Pv\) on the outgoing score. The original debit, drift and any earlier contribution stay signed. This fact does not remove the fixed atom from (4) or (5), which test the terminal activation itself rather than the outgoing velocity.

## A two-scalar comparison with the binary block on a negative test

Let \(Q=K+J\), \(D_b\) be the positive-root binary completion, \(\Delta_0=M_b(0)-1\) and \(\Lambda_0=Q-2D_b+D_b QD_b\). Write \(D_bj\) for its binary signed mean row. For a full-space real \(y\) supported on the assigned negative block of \(D_b\), one has \(M_b y=D_b y=-y\) and \(y(0)=0\). Thus \(S Py=-Py-\langle j,y\rangle h_0\). Expanding the real pencils gives the exact residual
\[
 \Lambda Py-P\Lambda_0y=
 -\Delta_0 q\langle k,y\rangle+
 \langle j,y\rangle\left(2h_0-SK h_0+P D_bj\right).
 \tag{6}
\]
In particular for \(y=v\) the two scalar inputs are both \(O(\|v\|_1/\sqrt n)\) by the true prime column bound. This is \(O_\eta(T^{-3/4})\) at \(E_b=O(\sqrt T)\) from \(|\operatorname{supp}v|\ll_\eta n E_b/T^2\), and \(O_\eta(T^{-1/2})\) over the full energy range. It controls the first pencil comparison on the genuine sparse receiver. It provides no operator comparison on every negative vector.

The binary pencil preserves its negative block, so for any fixed integer \(r\ge1\) the exact difference \(\Lambda^r Pv-P\Lambda_0^r v\) is the sum of \(\Lambda^{r-1-j}\) applied to (6) with \(y=\Lambda_0^j v\), \(j=0,\ldots,r-1\). Thus for fixed \(r\) an \(o(1)\) bound on those two scalar histories suffices to transfer the \(r\)-th moment on the genuine receiver. On a fixed polynomial in the pencil the same condition applies to the finitely many degrees in that polynomial. Iterated measurements are needed, since the new \(y\)'s can spread over the whole assigned negative block. For example
\[
 \langle j,\Lambda_0 v\rangle
     =(3-\langle j,D_b j\rangle)\langle j,v\rangle
        -\langle K D_bj,v\rangle .
\]
The last pair is a genuine arithmetic test on the terminal sign mask. Formula (6) places the two scalars inside an exact transfer. It does not bound their iterates, justify ignoring the signed rank correction, or prove any required moment decay.

## Separate exact-input enclosures for the inner mean sign

The [post-dispatch checker](round-264-inner-mean-interval.py) encloses both original zero-start orbits at \(\eta=1/200\), including the genuine cold outgoing step. For each \(p\in\{97,149,389\}\) it verifies no strict visits and uses the closed inner interval \(|\lambda|\le T^{-2}/G^2\), \(G=\log(2+T)\). The computed Ritz pairs are used as exact dyadic trial inputs during each calculation. Their residuals against the exact Arb operator and the gaps to both boundaries bound their incorrectly classified components; the test reconstruction error is added. All final sign comparisons use Arb balls. The extension by zero on the constants does not change the exact centered projection on \(Pv\).

| \(p\) | \(m\mu\langle h_0,E_\rho Pv\rangle\) | \(-m\langle\delta_b,E_\rho Pv\rangle\) |
|---:|---:|---:|
| 97 | \(0.07430158136\) | \(0.068315927581\) |
| 149 | \(-0.00465293477\) | \(-0.004642418081\) |
| 389 | \(-0.0250855153\) | \(-0.025063671556\) |

The exact outward [enclosures](round-264-inner-mean-interval.jsonl) determine these signs. This rules out a universal exact one-sided sign for either of these inner pairings on the tested class of genuine primes with no strict visits. The same cases have a nonzero signed velocity replacement. They provide neither a sequence satisfying its asymptotic payment nor an all-primes rate. This post-dispatch material is separate from the investigator's frozen study and is pending independent review.

Run from the repository root.
~~~sh
set -eu
dir=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1
.venv/bin/python -B coordination/drafts/round-264-inner-mean-interval.py > "$dir/mean.jsonl"
cmp "$dir/mean.jsonl" coordination/drafts/round-264-inner-mean-interval.jsonl
~~~
