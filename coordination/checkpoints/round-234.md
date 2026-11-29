# Paley synthesis checkpoint after R234

## What we learned

The original-width rooted inverse vectors for the two true masks give joint maximum and product bounds on the damping losses. They bound the smaller Fourier-sector energy through the full \(E=O(T)\) range. The quantitative cap \(E\lesssim B+T|L_\tau|+T\tau\) applies to either positive-floor drift of R233. [R234 review](../../research/gpt-independent-audit-234.md)

## What resists

The symmetric pointwise damping requirement relaxes to \(\max_s\mathcal D_s=o(T^{-1/2})\). A separate asymmetric product requirement is also sufficient. Both alternatives still require a prime-uniform damping estimate and a prime-uniform drift estimate. The first credited tail remains open.

## Next test

[R235](../round-235-inflight.json) tests a damping integral across a short interval of actual widths and the exact cancellation of root-height jumps with the paired constant fit.
