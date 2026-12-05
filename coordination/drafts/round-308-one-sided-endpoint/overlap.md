# Fixed-width terminal sign comparison

Use the R308 zero-floor `Phi`, `b=4T` and either sign `K'=sigma K`. Let
`F=(I+K' Phi)/2`, `z_s=F^s(0)`, and let `w` be the damped point on
the same sign with `h=b`. Then `F(w)=(1+c) w`, where
`c=1/(2b-1)`. Write `W=||w||_2`, `e_s=z_s-w`,
`u_s=Phi(z_s)-Phi(w)` and `Delta_s=z_{s+1}-z_s`.

The identity
[
 \|e_{s+1}-cw\|^2+\|\Delta_s-cw\|^2
 =\tfrac12(\|e_s\|^2+\|K' u_s\|^2)
]
follows from the parallelogram identity. Since `K'^2=I-J`,
the right side equals
[
 \|e_s\|^2-2B_s-\tfrac12R_{0,s}-\tfrac12|\langle j,u_s\rangle|^2,
 \qquad
 B_s=\sum_{i\ne0}\big((z_s)_{i,-}w_{i,+}+(z_s)_{i,+}w_{i,-}\big).
]
The root term `R_{0,s}=(z_s(0)-w(0))^2-u_s(0)^2` is nonnegative
by the Lipschitz property of the marked activation. This leaves both
signs in the same budget. Nonexpansiveness gives
`||e_s||<= (1+sc) W <= 2W` for `s<=b`. Expand the first square and
sum to obtain
[
 2\sum_{s<b} B_s+\sum_{s<b}\|\Delta_s-cw\|^2
 \le W^2+2c\sum_{s<b}\langle w,e_{s+1}\rangle
 \le 5W^2 .
]
Consequently `sum_{s<b} ||Delta_s||^2 <= 12 W^2` and the decreasing
step lengths satisfy `||Delta_s|| <= sqrt(24/b) W` for `s>=b/2`.

For fixed `w`, `B` as a function of the orbit point is
`W`-Lipschitz. Indeed, each off-root coordinate contributes a single
hinge with weight `|w_i|`; the root contributes zero. Average
`B_b <= B_s + sqrt(24/b) W^2 (b-s)` on the last
`floor(b^(1/4))` indices strictly below b. Then
[
 B_b\lesssim b^{-1/4}W^2.
]
In particular for fixed `gamma>0`, put `S_gamma={i!=0:
|w_i|>=gamma(z_b)_{i,-}}`. Split by the sign of w to obtain
[
 \sum_{S_\gamma}(z_b)_{i,-}^2
 \le \gamma^{-2}\|(w_{\rm bulk})_-\|^2
       +O(\gamma^{-1} b^{-1/4}W^2).
]
On the opposite-sign subset alone the first term is absent. The
inequality also bounds the same part of the credited hinge in cold
units because the credit is nonnegative. If `W^2=O(sqrt T)`, the
opposite-sign subset costs `o(sqrt T)`. Two inputs remain for this
route: the sign-specific damped negative energy and the terminal
set where `|w_i|<gamma(z_b)_{i,-}`. The comparison itself is
field-general and does not prove the first tail.

## Finite controls

`replay.py` uses the existing R296 field symbols, the true zero-floor
prefix and the actual same-sign damped fixed point evaluated by
Picard. Normalization is squared counting norm divided by `sqrt T`.
The hinge is at the fixed uncredited threshold
`0.04(b-floor(sqrt(T)))/sqrt(n)`. Root excluded. By evenness of Phi,
one solve per field gives both signs. Residual/(1-alpha) is the
contraction error formula evaluated in floating point. It does not
enclose FFT rounding.

From the Paley checkout, run `OPENBLAS_NUM_THREADS=1
VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B
/tmp/paley-r308-one-sided.mYGkwIWO/replay.py square:13 prime:173
square:31 prime:1009 square:103 prime:10009 square:317 prime:100049
square:1009 prime:1032193` as one shell line.
