**R259 gives a new exact cancellation and two partial estimates for the prime problem. The prime hinge remains open.** Relative to R255, the main advance is that each receiver atom can mix the two marked identities using its own forward phase. This cancels the whole matching block, including transfer between distinct sites of a mirror pair. The price is an exterior coupling unequal phases and an Abel sum whose terminal input changes with time.

### What R259 inherits

- **The target and the charge.** At each fixed \(\eta>0\), the R220 same-threshold comparison reduces the original tail to \(H=o(T^{1/4})\) for the specified warm and cold zero starts. The signed prefix \(B_0\), all \(d\) threshold units in \(D\), and the warm positive occupation \(C_v\) already occur in R255. The prefix can itself be of decision scale.
- **The marked-row algebra.** The centered adjoint, midpoint loss, two scalar rows \(r_t,s_t\), marked product \(q_+q_-=1\), and conversion of either row to the common source \(\epsilon_t(0)r_{t+1}\) are inherited. R259’s equation (1) is R255’s signed identity applied to an arbitrary fixed terminal by linearity. The logarithmic mark bounds, weighted time-difference estimate for \(q_\sigma\), and fixed-terminal observation bounds also come from R255.
- **The prime arithmetic.** Inversion invariance of the Legendre symbol on squares, \(K^2=P\), the Jacobi flatness estimate for \(k\), and \(k_0=-1/n\) supply the arithmetic used here. R259 uses inversion to group equal-phase sites. Its rectangle estimate uses saturation and contraction. It introduces no new character-sum estimate controlling opposite phases. R255’s charged Fourier deletions concern a different masked expression and do not automatically apply to the mixed exterior.

### What changes materially

For an inversion atom \(B\), R259 applies both identities to the full propagated terminal \(v^B\). The choice \(\lambda=(1+e^{2(\gamma_B-\gamma_0)})^{-1}\) zeros the matching coefficient before pairing with \(h_t(v^B)\). This explains why the cross entries cancel along with the diagonal, and why the construction also works at a singleton. More generally, the coefficient for donor \(i\) and terminal \(j\) is \(k_i c_{tj}(m_{ti}-m_{tj})\). The resulting commutator in (2) identifies precisely which interactions survive. In particular, a donor in one receiver atom can still interact with a different receiver atom.

The time-dependent split \(f_{+,t}=\lambda_t v,\ f_{-,t}=(1-\lambda_t)v\) changes the Abel calculation. The internal input correction \(J\) uses the **old** marked weights, the row at \(t\), and \(v(\lambda_{t-1}-\lambda_t)\). The ordinary weight-difference term \(Q\) uses the new terminal. Both enter (3) with factor two. R255 selected cuts using observations of one unsplit terminal and chose one sign per common block. That cut estimate supplies no uniform bound for independently switching atom terminals.

R259 gives three ways to control parts of this extra cost.

- The variation and dyadic suffix estimates bound \(Q\) by \(O(G^2\min\{1+V,1+GW\})\). A subcritical value pays \(Q\) while leaving \(2J\) in the signed test. The stronger condition \(G^2(1+V)=o(T^{1/4})\) pays both. Trace duality instead bounds the whole signed half-increment against a static profile by \(O(G^2+G\inf_\beta\|\mathcal M_\beta\|_*)\). This can pay the temporal terms together without establishing separate small absolute variations.
- For hard signs, summing the fixed-atom losses uses \(\sum_B\|v^B\|^2\le1\). Instantaneous minimization then pays the absolute matching contribution at \(O_\eta(\sqrt{E_b/T})\). A constrained schedule incurs the additional square price \(M(s)\). The stated switch estimates require a common grid of \(m\) allowed boundaries and at most \(r\) switches per atom. Small mismatch and small switching cost are separate requirements. R255’s covered-cell argument spent an allocated half-charge. R259’s matching estimate leaves the original charge intact.
- Two savings concern the **actual prime orbit**. The same-sign saturated rectangles of the true exterior cost \(O(T^{1/4}/G^3)\) over the full window. On a violating subsequence \(H\gtrsim T^{1/4}\), the hinge and endpoint comparison also pay the actual moving half-increment on the last \(\lfloor T^{1/3}/G\rfloor\) times. The rectangle saving holds throughout the energy range. The terminal-slice saving uses the lower bound on \(H\) and gives no comparable estimate near the beginning of the window.

### Remaining estimate and proof dependencies

After the rectangle deletion, the prime obligation is
\[
\big[-B_0-D-C_v-X_{\rm rem}-2J-2Q\big]_+
=o(T^{1/4}).
\]
The unresolved transverse terms in \(X_{\rm rem}\) couple opposite saturated signs or have at least one index in the transition band. They contain the true propagated adjoints and have no established favorable sign. For every static atomwise convex profile \(\beta\), the reported identity gives
\[
X_{\rm mix}+2J+2Q=X_\beta+I_\beta+O(1+G^2).
\]
Thus reducing a matching objective, or improving an exterior in isolation, does not establish an improvement in the charged expression. The branch \(E_b=o(\sqrt T)\) follows from \(H\le\sqrt{E_b}\). Critical energy \(E_b\asymp\sqrt T\) and higher energy up to \(8T\) remain unresolved.

The principal proof risk is **using a fixed-terminal loss after changing the input at every observation time**. Holding the terminal fixed inside each \(\Delta R_{\sigma,t}\), then paying its movement by the suffix or trace estimate, addresses that issue. It does not bound the resulting all-window price on primes. The receiver \(v\) depends on the cold endpoint and warm occupation, \(\lambda_t\) depends on the warm forward phases, and \(L_t\) uses the same orbit’s slopes. No independence between these objects is available. Snapping \(\lambda\) has a proved cost in the half-increment estimate only. The exterior still uses the true soft weights, and occupation alone gives no visit count near zero. The asserted equivalence to R258’s particular propagated-return expression also relies on the R258 comparison as reported, since its derivation is absent from the two texts.

### Scope of the obstructions

At \(\eta=1/200\), the reported interval enclosures at \(p=37\) put both integrated matching endpoints strictly below zero on the sole receiver atom. This rules out universal **exact** integrated matching cancellation by a static convex profile, even in aggregate. It leaves asymptotic smallness open. The opposite reported signs of \(J\) at \(p=13\) and \(53\) rule out a sign valid on every prime at that threshold. They leave eventual sign behavior open.

The asymptotic obstruction uses the inherited five-cell **Walsh reflection**, with \(0<\eta<\sqrt2-1\). On its actual receiver, \(V=W\to0\) and matching cancels exactly, yet the negative exterior leaves a decision-scale positive hinge after the debit. This rules out a reflection-uniform inference from small variation and matching cancellation to the required charged bound. It supplies no Legendre-prime counterexample.

The interval enclosures and FFT screens are reported evidence. The screens establish no uniform variation, trace-norm, or charged-remainder estimate, and the two largest primes have forward screens only. The two texts support this mathematical dependency comparison. They cannot establish actual dispatch or prior recognition.
