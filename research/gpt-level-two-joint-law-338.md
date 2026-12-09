# R338: the level-two joint law. First case and the level-two cap proved conditionally; the general law open

Worker: GPT Astra (gpt-6.2-astra), one OpenAI API call with hosted web search and no repository access, made by the coordinator through .paley-local/openai_research.py on 2026-12-09. This is a worker report. It is not an acceptance, not an audit and not a mathematical certification. The text below the rule is the raw output, unchanged; the raw file is coordination/drafts/round-338-gpt-raw-output.md. Brief: coordination/missions/round-338/gpt-level-two-joint-law-338.brief.md.

---

## 1. Verdict

**[P, given the R23 and R32 group identifications] (J2a) proved.** The group is the R32 determinant-constrained group times the two symplectic groups for each \(3\le m\le M\). The law holds on all nonzero frequencies, and separately on each parity class.  
**[P, on the same inputs] (C2) proved.** The sharp ceiling is \(1/\sqrt2\). Conditional centering of \(z\) holds, but centering alone is not the cancellation needed by the R337 separator. A further bounded tilt on the determinant cosets gives the required cancellation.  
**[Gap] (J2) open.** I obtain a pure generator for each pair, its generic and Mellin ranks, its three inertia representations, its failure of convolution self-duality, and the four terms (generator, twist and their duals) in the limiting trace word. For \(a<b\) the single-generator group is \(GL\). I do not identify the general joint group or its arithmetic determinant phases.

## 2. Statements and proofs

### 2.1. Joining the groups before restricting frequencies

**[P, given R23 and R32]** Put \(s_q=\sqrt{q/n}\), \(u=x/s_q\), \(t_i=T_i(u)\), and write \(P_M=\prod_{m=3}^M Sp(d_m)^2\), \(d_m=2\lfloor m/2\rfloor\). In the full-character Mellin category the joint geometric and arithmetic group for (J2a) is
\[
                         H\times P_M,
\]
where \(H\) is `joint-law-32.md` (2). In particular, the marginal vector \((Y_3,\ldots,Y_M)\) is independent of the **whole** triple \((x,Y_2,z)\) in the limit.

**[P] Proof.** Use R23's group statement **before** \([2]_*\), not just its weak law on even frequencies. The \(m=2\) pair is the R32 Legendre pair: it is the twist of the type \((2,2)\) convolution of the Jacobi kernel, with the normalization in R23, “Classical independence.” In particular it must not be included twice. The joint geometric group projects onto \(H\) and onto the full symplectic product **including** \(m=2\). The identity component still projects onto both connected groups (the images have finite index). Its derived Lie algebra is subdirect in
\[
                 \mathfrak{sl}_3^2\ \oplus\
                    \bigoplus_{m=2}^M\mathfrak{sp}_{d_m}^2.
\]
Indeed the solvable radical maps to the centers in both projections and is central. Each simple ideal of the derived algebra maps either isomorphically or trivially onto a simple coordinate to which it projects nontrivially; this follows since its image is an ideal and the map's kernel is an ideal. A common ideal for two coordinates would give a diagonal projection. Such diagonals are excluded within each of the two displayed blocks by the known projections. Across blocks they are impossible: no \(\mathfrak{sp}_{2j}\) has dimension eight (\(j(2j+1)=3,10,21,\ldots\)). Thus the geometric group contains the entire connected derived product. That product is the whole kernel of \(H\times P_M\to\mathbb G_m\). The Jacobi projection is onto, so the geometric group equals the claimed group. The arithmetic upper bound is the same product by the two arithmetic projection bounds. This argument uses Lie algebras over the characteristic-zero coefficient field, not in the characteristic of the Paley field.

**[P] Frequency and uniformity argument.** On all lifts, the R23 exact trace normalization and R32 (5) express the observables with uniformly vanishing errors off the bad characters. In particular \(y=(s_q^2/2)Y_2\), with \(s_q^2/2\to1\). For a fixed tensor word use the fixed-word estimate of `parallel-witness-6.md`, “Why conditioning on the Jacobi coordinates is allowed”: for the direct sum just formed all the inputs and duals are tame and adapted to \(\{1\}\). Their ranks and Mellin dimensions are bounded at fixed \(M\). The middle product has bounded rank by the iterated rank inequality there, and only boundedly many bad input characters must be removed. Orthogonality takes the average to the stalk at \(1\); nonpunctual contributions are \(O_M(q^{-1/2})\) at fixed word degree, and the punctual contributions are the invariant multiplicities, with trivial arithmetic action since the two groups agree. Thus polynomial moments give compact Haar integrals, and uniform approximation gives continuous tests. The lift averages descend since the observable is invariant under exchange of the two lifts. This proves the all-mode law, not merely a combination of two marginal weak limits.

**[P]** For even \(k\) sample \(\alpha^2\) with \(\alpha\) uniform on the full character group. This uses \([2]_*\) of the **entire direct sum**. The full group is connected, so the finite-index geometric restriction does not change it, and the arithmetic sandwich again gives equality. Tameness, bounded ranks and adaptedness survive the degree-two pushforward. The same moment proof applies. Subtracting the even sums from the all-mode sums gives the identical odd-mode law. Here the cited finite-index theorem is Katz, *Convolution and Equidistribution*, Theorem 8.1, a fieldwise geometric statement for power prime to the characteristic. ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/mellin331.pdf))

**[P]** Concretely take R32 (4), with \(X=\sqrt2\operatorname{Re}J\), \(Y_2=Y\), and adjoin independent pairs of Haar compact symplectic traces, averaged within each pair. There is no extra phase, even for \(d_3=2\). Given \(J\), either rank-three matrix may be multiplied by a scalar cube root of unity without changing its law. Hence
\[
                      E[Z\mid J,Y_2,\ldots,Y_M]=0.
\]
This does not assert independence of \(Z\) and \(X\); the R32 contraction \(E[XZ^3]=1/8\) persists. Reversal negates \(x,y,z\) and sends \(Y_m\) to \((-1)^{m+1}Y_m\). R32's central translations and symmetry of each additional trace law preserve the model. The single root can be dropped; it is not a Haar sample.

### 2.2. The separator for (C2)

**[P]** Fix \(L\ge4\), \(v_m=(1-m/L)_+\), \(t=v_1\). Use R337's Fejér density \(p_L(u)\) and its product of densities \(r_m(Y_m)\), \(2\le m<L\), with \(E[r_m]=1\), \(E[Y_m r_m]=v_m\). In this tilted measure the mean of \(XY_2\) is
\[
                             c=\sqrt2\,t\,v_2 .
\]
The mean of \(Z\) is **zero**, not \(c\). Thus the unmodified separator gives the wrong answer on \(D(xy)\).

**[P] Additional tilt.** There is a bounded nonnegative continuous density \(d(J,Z)\) such that, on every determinant fiber,
\[
                         E[d\mid J]=1,\qquad E[Zd\mid J]=c.
\]
Indeed for \(J=e^{i\theta}\), \(|\theta|\le\pi\), the two scalar matrices \(e^{\mp i\theta/3}I_3\) are allowed; they give \(Z\ge3/\sqrt2>\sqrt2\). Full support of Haar on the cosets implies \(A(J)=E[(Z-\sqrt2)_+\mid J]>0\). Both \(A(J)\) and \(B(J)=E[Z(Z-\sqrt2)_+\mid J]\) are continuous, by using the continuous diagonal sections in R32 (23) of `astra-prime-phase-32.md`, §8. Compactness bounds \(A\) away from zero, and \(B/A>\sqrt2>c\). Mix the constant density with \((Z-\sqrt2)_+/A\), giving the latter mixing weight \(cA/B\). Conditional centering proves the two identities. Both normalizers are invariant under \(J\mapsto\bar J\) by exchanging the matrices, so the density depends on \(J\) only through \(\operatorname{Re}J\). It may be evaluated on field observables, with \(u_q\) supplying this real part. This also avoids any choice of lift at a frequency.

**[P]** Multiply the R337 separator by this density, evaluated on \((u_q,z_q)\); set the result to zero at the root. Denote it by \(w_q\). It is supported on the nonzero even modes, includes the density compensation factor 2, and is uniformly bounded for this \(L\). All the R337 level-one tilted integrals are unchanged: the new density integrates to one conditionally on \(J\) and all symplectic factors. The two tilted integrals of \(xy\) and \(z\) now both tend to \(c\). Meanwhile the untilted all-mode means of \(xy\) and \(x^2y\) tend to zero by (J2a); the root inputs \(x(0),y(0)\) are bounded by the exact R23 alias. The root formula
\[
     (DF)(0)/\sqrt n=(F(0)-\operatorname{mean}F)/\sqrt n
                               -\langle x,F\rangle_n
\]
therefore gives \((D(xy))(0)/\sqrt n\to0\). This proves the R337 cancellation on the extra column.

**[P]** Explicitly, for \(m\ge2\) the pairings of the new test with \(t_m\) and \(Y_m\) both tend to \(v_m\), while \(\operatorname{mean}t_m\to0\) and \((Dt_m)(0)/\sqrt n\to0\) by arcsine orthogonality. For \(m=1\), \(Ku\) tends uniformly to zero off the root and \((Du)(0)/\sqrt n\to-1/\sqrt2\). Thus on all generators and hence their span
\[
            \langle w_q,h_q\rangle_n+\sqrt2\,t\,h_q(0)/\sqrt n\to0 .
\]
Polynomial approximation gives continuous inputs \(f(x)\) since \(s_q\to\sqrt2\) and \(\|D\|\le2\). The test functional has norm at most \(\sup_q\|w_q\|_{2,n}+\sqrt2\,t\), which gives the assertion on the closure in the R337 limsup seminorm. Condition 4 and Cauchy–Schwarz now give
\[
 0\le\liminf_q\langle w_q,1-x+h_q\rangle_n
    =\liminf_q\{1-\sqrt2\,t(1+h_q(0)/\sqrt n)\}.
\]
Send \(L\to\infty\) **after** the field limsup. This proves (C2); in fact no separate use of conditions 1 and 2 is needed on this closure. The level-one example \((1-1/\sqrt2)Dx\) from R337 §2.2 attains the ceiling. The property of the nested law used here is a conditional **range of tilted means** on the rank-three fibers, not independence of every nested column.

### 2.3. The general single-product word

**[P] Exact finite word.** Let \(F=F_Q\), \(s=\chi(1-\cdot)|_Q\), \(g_i=T_i^{*}(s/\sqrt q)\), where polynomial evaluation uses counting convolution and unit \(\delta_1\). Then, including the root,
\[
                      W_{a,b}=F\{s\,[g_a*(s g_b)]\}.                 \tag{1}
\]
This follows by applying \(F^{-1}\) at each product. Reversal multiplies \(W_{a,b}\) by \((-1)^{a+b}\).

**[P] Pure word for the law.** Use the ordinary orientation. Write \(\tau\) for tensor by \(\mathcal L_{\chi(t)}\), \(\vee\) for convolution dual, \(\star\) for middle convolution, and \(L=\mathcal M\) for the **perverse** Jacobi object. Set
\[
 B=L^{\star a}\star N_b,\qquad
 C=C_{a,b}=j_{!*}\big(B|_{\mathbb G_m-\{1\}}
                                   \otimes\mathcal L_{\chi(1-t)}\big).
                                                               \tag{2}
\]
Here \(j_{!*}\) is perverse middle extension. In normalized \(\ell^2\), \(W_{a,b}\) differs by \(O_{a,b}(q^{-1/2})\) from the full-character trace
\[
             \frac{(-1)^a}{4}\,
              m_{\,C+\tau C+C^\vee+\tau C^\vee}(\alpha).             \tag{3}
\]
The sum denotes direct sum; (3) is invariant under changing the lift. Equation (1), not equality in (3), is the formula if exact exceptional values are wanted.

**[P] Proof.** At good lifts \(t_a=(-1)^a(m_{L^{\star a}}+m_{L^{\star(-a)}})/2\) by the unit-modulus Jacobi identity. R23 gives \(Y_b=(m_{N_b}+m_{\tau N_b})/2+O_b(q^{-1/2})\). Multiply the two expressions. Since \(\tau L=L^\vee\) and \(N_b=N_b^\vee\), the four tensor words are \(B,B^\vee,\tau B,\tau B^\vee\). Bad-lift product discrepancies are bounded at \(O_{a,b}(1)\) characters by the rank and Mellin bounds of pass 13 §2. Pass the resulting normalized-\(\ell^2\) error through the contraction \(K\). On each pair of lift-averaged traces \(K\) multiplies the positional trace by \(s\). Away from \(1\) this is exactly the twist in (2); at \(1\) the middle extension may restore a stalk, whose trace is \(O_{a,b}(q^{-1/2})\) by weight. The object \(B\) is geometrically simple since convolution with an invertible object preserves simplicity; it has Mellin dimension \(d_b\ge2\), so is not punctual. The ordinary twist on the open preserves irreducibility. Its normalized perverse weight is zero (generic ordinary weight \(-1\)). Inversion changes the quadratic twisting sheaf by \(\mathcal L_{\chi(t)}\), since \(\chi(-1)=1\), also over every extension. Thus twisting \(B^\vee\) in (2) gives \(\tau C^\vee\); twisting commutes with \(\tau\). These facts prove (3) with the stated coefficient. All comparisons here use the fixed-word bounds, not any decorrelation of the new traces.

### 2.4. Local data of the pure generator

**[P, using the local theorems specified below]** The following block recipe gives the inertia of \(C\), including when \(a=b\). Write \(d=d_b\), \(h=(b-a)_+\), and \(r=ad+h\). Write \([i]\) for an unipotent block of size \(i\), omit blocks of size zero, and let exponents outside brackets denote multiplicities. Then \(C\) has generic rank \(r\), is tame, and has boundary blocks
\[
\begin{array}{c|l}
0 &[a+b]\ \oplus [a]^{d-2}\ \oplus [(a-b)_+]\\
\infty &[a]^d\ \oplus\ \chi[h].
\end{array}                                                       \tag{4}
\]
For inertia at \(1\), form a list \(E\) of lengths: it is \((2,1^{b-2})\) for even \(b\), and \((1^{b-1})\) for odd \(b\). Write \(l=|E|\) for the number of entries; their sum is \(d\).
* For odd \(a\), take \(\chi[e+1]\) for each \(e\in E\), and \(\chi[1]^{r-d-l}\) in addition. The Mellin dimension is \(r\).
* For even \(a\), take \([e]\) for each \(e\in E\), and \(\chi[1]^{r-d}\) in addition. The Mellin dimension is \(r-l\).

**[P] Proof of (4).** Apply Katz's weight/block formula, *Convolution and Equidistribution*, Theorem 16.1, also after Kummer twist. On the Deligne fiber at a character, negative weights give the negatives of the corresponding zero-boundary block lengths, positive weights give the infinity lengths. The Deligne fiber, unlike naive compact cohomology, is tensorial even at a bad character. For \(N_b\) the weight multiset at the trivial character is \((-b,b,0^{d-2})\), from the two size-\(b\) blocks of R23. At \(\chi\) all its weights are zero. For \(L\) the weights are \(-1\) at the trivial character and \(+1\) at \(\chi\). Thus for \(B\) subtract \(a\) from every entry of the first multiset; at \(\chi\) take \(d\) copies of \(+a\). All other characters have only weight zero, also after field extension. Reading the signs gives precisely (4) before interchanging the two characters at infinity. The final ordinary twist makes that interchange, and is unramified at zero. Tameness ensures this accounts for the entire generic rank. ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/mellin331.pdf))

**[P] Proof at \(1\).** For a nonpunctual simple middle extension with generic inertia \(V\), the interior vanishing-cycle module in Rojas-León's convolution formula is \(V/V^I\). In particular one shortens each unipotent block by one but leaves the nontrivial-character blocks intact. The Jacobi convolution power has one-dimensional vanishing cycles of character \(\chi^a\) (its hypergeometric pseudoreflection). For \(N_b\) the nontrivial blocks at \(1\) have lengths \(E\), all with character \(\chi\): for even \(b\) the hypergeometric pseudoreflection is a transvection before the twist; for odd \(b\) it is a semisimple reflection. There are no other vanishing cycles. By Rojas-León, *Local convolution of \(\ell\)-adic sheaves on the torus*, Theorem 5.1, Corollaries 5.3, 5.7, 5.9, the sole interior vanishing cycles of \(B\) are at \(1\), with lengths \(E\) and character \(\chi^{a+1}\). Here both inputs are tame; this is the tensor product of the **vanishing-cycle modules**, not of the whole generic inertia. For trivial character restore one dimension per listed block and fill the remaining rank by trivial lines. For nontrivial character restore just the missing trivial lines. Now twist by \(\chi\). This gives the stated table; the Mellin dimension is the drop at \(1\). In particular the twist has not introduced a Kummer object. ([arxiv.org](https://arxiv.org/pdf/1106.1398))

**[P] Consequences.** No \(C_{a,b}\) is geometrically convolution-self-dual: the largest block at zero has size \(a+b\), larger than every block at infinity. Thus there is no self-duality sign on the individual generator. The dual has the boundaries exchanged and dualized; \(\tau\) toggles the two boundary characters and leaves the interior unchanged. The word (3) includes dual pairs, not four independent samples. For \(a<b\), \(\tau C\) has a single unipotent block of size \(b-a\) at infinity and none at zero. Its only interior singularity is \(1\), so there is no nonidentity stabilizing translation. Katz Theorem 17.1 (using inversion to exchange the boundaries) gives \(G_{\rm geom}=G_{\rm arith}=GL(\dim\omega C)\) for \(\tau C\), hence for \(C\). The theorem is a single-object criterion, not a product theorem. ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/mellin331.pdf))

**[P]** More generally the *geometric* convolution determinant of \(C\) is \(L^{\star h}\). Indeed the total weight at the trivial character in (4) is \(-r+ad=-h\), and at \(\chi\) it is \(h\). Katz Corollary 16.3 gives the dimension-one object up to translation; only \(1\) is allowed as support of a singularity or punctual summand in this adapted tensor category (R31 §6, Katz Lemma 19.3). For \(h=0\) this means the geometric unit. This does **not** evaluate a constant-field twist. For \((1,2)\) the orientation \(L\), as opposed to \(L^\vee\), is consistent with R31's statement that the raw full-field nested word uses the dual of its chosen generator. ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/mellin331.pdf))

### 2.5. Low mixed moments over all frequencies

**[P]** For \(a,a'\ge1,\ b,b',c\ge2\), and fixed continuous \(f\),
\[
\begin{split}
 \langle W_{a,b},1\rangle_n&=0,\qquad
 \langle W_{a,b},f(x)\rangle_n\longrightarrow0,\\
 \langle W_{a,b},Y_c\rangle_n&\longrightarrow0,\\
 \langle W_{a,b},W_{a',b'}\rangle_n
       &\longrightarrow \tfrac14\,\mathbf1_{a=a'}\mathbf1_{b=b'}.
\end{split}
\]
In particular all the variances are \(1/4\) in the normalization of the question; \(W_{1,2}=2z/s_q^3\).

**[P] Proof.** Write \(A=t_aY_b\). The mean of \(KA\) is zero. Pair it with \(t_j\) by moving \(K\) across. For \(j\ge2\) the resulting moment tends to \(E[T_a(u)Y_bY_j]=0\) by (J2a). For \(j=1\) the root spike in \(Ku\) pairs to \(O(n^{-1/2})\) since \(A\) is uniformly bounded. Polynomial approximation and the norm bound on \(KA\) prove the continuous claim. Pairing with \(Y_c\) gives \(\langle A,t_c-Jt_c\rangle_n\to0\) by centering \(Y_b\). Finally the Gram entry is exactly the covariance of the two inputs. Their limiting means vanish; cosine orthogonality gives \(\delta_{a,a'}/2\) and the symplectic trace averages give \(\delta_{b,b'}/2\) (the standard representation is irreducible and self-dual, hence its Haar trace has second moment one). These are **all-frequency** inner products: one cannot move \(K\) through an even-mode indicator by the same proof.

## 3. Cited inputs, field scope and gaps

* **[C]** R23, “Exact trace normalization” and “Convolution groups”: the full-lift aliases, the normalized arithmetic self-dual objects \(N_b\), the tame local types, and the full symplectic product **prior to pushforward**. The proof here takes these as cited group results, not as independently audited facts. The relevant Katz criteria are Theorems 13.1 and 18.1; different generic ranks distinguish equal-dimension cases of different degree, and the marked singularity rules out the negative translate. These are fieldwise criteria, not uniform error estimates. R23 uses disjoint trivial/quadratic parameter lists, not \(b\) distinct characters; no \(p>b\) is assumed. ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/mellin331.pdf))
* **[C]** R31 §§2–4 and R32 `joint-law-32.md` §§1–2, including the **arithmetic** determinant computation of `astra-prime-phase-32.md` §§1–4. Both field regimes, including squares. The old rank-three data (weights, inertia and non-self-duality) are R31 §2 and are compatible with (4) after the dual/twist convention. The joining proof does not require a generalization of the R32 epsilon-factor calculation.
* **[C]** `parallel-witness-6.md`, fixed-word proof following (5), and `parallel-fixed-width-13.md` §§1–2: uniform bounded complexity, bad-character bounds, and identity-stalk averaging. These give both varying characteristic and fixed characteristic with growing extension degree. It is fixed rank/word length, not growing depth, that is used. Katz Theorem 8.1 used here needs only \(p\nmid2\). ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/mellin331.pdf))
* **[C]** For the new local calculation: pass 13 §5 (hypergeometric repetition for \(L^{\star a}\)); Katz Theorem 3.1, Theorem 16.1, Corollary 16.3 and Theorem 17.1 (Deligne tensor fiber, weights, determinant recipe, \(GL\) criterion); Rojas-León §2 and Theorem 5.1 with the tame corollaries cited above. These are geometric or fieldwise arithmetic theorems, applicable anew in each odd characteristic, hence usable in both regimes; their application here does not use a vertical limit as a substitute for a horizontal estimate. The Jordan lengths are in characteristic-zero coefficient representations. No coprimality of \(a,b\) with \(p\) occurs in convolution powers. ([web.math.princeton.edu](https://web.math.princeton.edu/~nmk/mellin331.pdf))
* **[C]** R336 Proposition F5 and R337 §§2.1–2.2 for the closure, root normalization and level-one separator. These frame and approximation steps work in both regimes. No asymptotic optimality claim about unrestricted rows is used.
* **[Gap]** For \(a\ge b\) the single-block-versus-empty boundary test used above is unavailable in general. Even single-object \(GL\) in the other range does not rule out shared derived factors up to rank-one convolution twists. Nor does the local determinant recipe fix arithmetic scalars. I have not proved a characteristic-independent set of such identifications or the even/odd-mode law for the unclassified words. In particular (3) is a trace description, not a claim that each marginal is an average of independent unitary traces.

## 4. Single missing group statement

**[Gap]** For the explicit list \(C_{a,b}\) in (2), determine the **represented arithmetic Mellin group with its represented geometric normal subgroup and degree-one Frobenius coset** of
\[
 L\ \oplus\ \bigoplus_{b=2}^M(N_b\oplus\tau N_b)
      \ \oplus\ \bigoplus_{a=1}^M\bigoplus_{b=2}^M
                        (C_{a,b}\oplus\tau C_{a,b})
\]
over each \(\mathbb F_q\), \(q\equiv1\bmod4\), including its restriction to squared characters. The identifications must specify the actual standard-coordinate representations, not just abstract Lie types, and the scalar in each arithmetic lift of \(\det C_{a,b}=L^{\star(b-a)_+}\) from geometry. This one classification would give the missing joint trace law by (3) and fixed-word averaging; all and even laws then determine the odd law by subtraction. The low Gram matrix does not supply the classification: it tests pairings, whereas determinant couplings can first occur in higher tensor powers.

Sources
-  (https://web.math.princeton.edu/~nmk/mellin331.pdf)
-  (https://arxiv.org/pdf/1106.1398)
