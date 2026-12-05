# Weak receiver with zero damped coordinate in a flat centered-reflection model

Use the same zero-start dynamics, the unit soft mark at site 0, the
warm bulk floor 1/(nT), cold endpoints a and b, and the R227 credit
and threshold eta=1/200. The claim concerns the exact original
credited hinge in counting coordinates of this model.

There are n=4098 sites, with two singleton groups and sixteen
groups of size 256. Work first on the 18-dimensional group-constant
subspace in the basis of normalized group indicators. Let j be
the normalized mean in that basis, P=I-jj^T, and let B(t) be the
group-constant lifting of the stored integer affine basis, with
one sqrt(group size) multiplier for each row. Define
A(t)=P B(t), G(t)=A(t)^T A(t) and
K_c(t)=P-2 A(t) G(t)^(-1) A(t)^T.
The interval certificate inverts the Gram matrix throughout the
parameter bracket. Thus K_c is a symmetric centered reflection.

The remaining space is the tensor of the 16-dimensional group
space with the centered space inside a group of 256 sites. There
let K act by H_16 tensor L_256. H_m is the normalized symmetric
Sylvester Walsh matrix. Define L_256=H_256 diag(s) H_256, where
s(0)=0, and away from 0 write s(x)=(-1)^(x_1 x_2 + x_3 x_4 +
x_5 x_6 + x_7 x_8) for x in F_2^8. The Walsh transform of the
unmodified quadratic sign has magnitude 16 at every character:
each of the four two-variable sums has magnitude 2. Removing its
trivial-frequency term changes each matrix entry by at most 1/256.
Consequently the absolute entry bound on the tensor part is
17/1024. The centered involution property follows from s^2=1
away from 0 and H_16^2=I.

The two singleton rows have entry magnitudes at most 0.016007 by
interval evaluation. Entries between non-singletons are bounded
by 1/256 from the group-constant part plus 17/1024 from its
complement. Thus the full entry bound is 21/1024 < sqrt(8197)/4098,
the Jacobi entry allowance. H_16 has equal-dimensional signs
because it is an involution of trace zero. The remaining centered
tensor contributes ranks 2040,2040; the coarse ranks are 8,9.
Together they are 2048,2049 as in the Paley projection ranks at
this n. The model is not a field sign multiplier and does not
supply convolution identities. In particular the proof uses no
constant-diagonal hypothesis.

All true orbit rows and fixed points stay group-constant, since
constant rows on each group are preserved by the activation.
Their normalized group activation uses floor m_i times the
per-site floor, with m_i the group size; the designated root is
a singleton. The verifier propagates the counting 2-norm enclosure
over the whole parameter bracket. For the true K at any parameter
the cold and warm maps are nonexpansive. At each step the Arb
evaluation on the old midpoint encloses the image for every K in
the bracket. Add the 2-norm of the enclosure radii to propagate the
previous error. The per-site warm positive factor is 1-Lipschitz,
so that same radius controls each credit term on the singleton
receiver.

The parameter endpoints have true w(1) < -4e-9 and w(1) > 7e-9.
These signs use the contraction residual with common coefficient
(2b-1)/(2b+1). The fixed-point map depends continuously on the
parameter, as does the fixed point by this uniform contraction.
The entire parameter bracket has 0.044 < R_1 < 0.046. Thus some
exact model has w(1)=0 and R_1>0, defeating pointwise coverage at
every gamma>0 deduced only from these reflection, rank and entry
hypotheses. This is one finite abstract model. It does not give
a cofinal sequence, a finite-field counterexample or a conclusion
about normalized asymptotic weak mass.

Run the certificate from the Paley checkout using its existing
Python with python-flint. Its sole input is flat-path-input.json.
The deterministic path input was obtained from the grouped
optimization and a one-dimensional continuation; the certificate
does not trust the optimization or the continuation.
