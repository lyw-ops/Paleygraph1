# Paley synthesis after round 214

For primes $p\equiv1\pmod4$, let $Q$ be the nonzero squares, $n=(p-1)/2$, and $H$ the Paley graph induced on $Q$. The ordinary limit $\vartheta(\overline H)/\sqrt n\to1$ remains open.

## Question examined

Can an actual prime local clique contain a fixed positive fraction of $\sqrt p$ vertices in a square dilate of $\{t^2:1\le t\le C\sqrt p\}$ for fixed $C$?

## What we learned

| Change | Result and evidence |
|---|---|
| clique-supported | **Uniform prime occupancy bound.** On $N=\lfloor C\sqrt p\rfloor$ roots let $A_{ts}=\chi(t-s)\chi(t+s)$ and set its diagonal to zero. Its fourth trace equals the character sum of the homogeneous four-cycle product on the full short box. The eight distinct linear factors span four dimensions. The pinned Pierce–Xu bound with $r=7$ and $\Theta=2$ gives $\lVert A\rVert_{\rm op}\ll_C p^{1/2-1/224}(\log p)^{5/4}$. A nonempty clique intersection has square multiplier and all off-diagonal signs equal to one in its preimage. Its occupancy is at most $1+\lVert A\rVert_{\rm op}$. [Pierce–Xu v1](https://arxiv.org/pdf/1907.03108v1#page=2) |
| clique-supported | **Consequence for mass capture.** A fixed number of short quadratic pieces adds $o(\sqrt p)$ vertices and captures $o(1)$ squared mass of near-saturating top eigenvectors by R208 delocalization. It cannot make a fixed leading change in residual size. **Auditor addition, coordinator checked.** For each fixed $\lvert evert\ge2$ use the degree-$4\lvert evert$ form, omit zero for negative exponents and select distinct physical labels. With R213 for $\lvert evert=1$, every bounded cover of the stated fixed-power type has subcritical occupancy, including shifted root intervals. |
| clique-supported | **Controls.** In either odd square-root class at $q=r^2$, an actual subfield clique within the numerical prime size cutoff can capture order $\sqrt q$ quadratic images. On the appropriate non-antipodal root sets the kernel is $J-I$. Finite prime searches reproduce the two R213 values at 457 and determine the maxima at the stated additional primes. |
| free-completion and prime-theta | **Unchanged.** The general signed clique deficit, unrestricted PSD saving and ordinary theta remain open. |

The study and independent checker were replayed from their locked bytes. The accepted results are agent assessments.

## What resists

| Obligation | Scope and affected route |
|---|---|
| Signed clique block | Rule out real unit vectors with nonsquare-row energy $o(p)$ on a cofinal sequence of actual residual square-root-size high-energy prime local cliques. Fixed bounded short-power covers cannot supply leading mass. |
| cand:large-prime-clique-quotient-energy | A uniform normalized quotient-energy bound on actual large prime local cliques remains separate. Divergence does not force a quotient with fixed linear overlap. |
| cand:free-codegree-prime-saving | Decide whether $\limsup c_{\rm free}(p)/p<1/8$ for the full PSD completion. |
| cand:theta-plus-upper-primes, cand:theta-minus-upper-primes | Prove both ordinary bounds at leading constant one in $\sqrt n$. |

## Proposed next step

Test a true repeated quotient $\lvert K\cap aK\rvert\ge\eta\lvert K\rvert$ on an actual residual prime clique, with fixed $\eta>0$ and square $a\ne1$. Measure the normalized minimum of the full nonsquare-row Gram matrix on that clique. A uniform gap excludes this class. A cofinal actual sequence whose Gram minimum is $o(p)$ supplies a signed witness. The class with diffuse multiplicities remains an independent obligation.

| Route set aside | What stops it |
|---|---|
| Fixed bounded short-power pieces as a leading capture mechanism | Their actual clique occupancy is $o(\sqrt p)$. |
| Unweighted or signed-as-unsigned character proxies | They do not bound the actual nonsquare-row Gram minimum. |
| Inferring linear overlap from divergent normalized energy | The energy is a sum over all quotient multiplicities and may be diffuse. |

**Reading path.** [Acceptance](../../research/round-214-acceptance.json), [study](../../research/gpt-prime-quadratic-image-clique-intersection-214.md), [isolated audit](../../research/gpt-isolated-audit-214.md), [dispatch and replays](../round-214-inflight.json), [R213 synthesis](round-213.md).
