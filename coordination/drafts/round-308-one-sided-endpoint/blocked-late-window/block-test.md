# A credit-preserving exterior test on the weak-amplitude receivers

Take the R227/R308 cold unit mark, actual warm floor tau=1/T,
a=floor(sqrt(T)), b=h=4T, d=b-a, and either sign K'. In counting
coordinates let L_i=(-z_b(i))_+, C_i=|z_a(i)|+sum of A^tau_{+,s}(i)
for a<s<b, theta=eta*d/sqrt(n), and R_i=[L_i-C_i-theta]_+ off
root. Keep eta>0 fixed. Let w be the true cold damped point with
K' Phi(w)=kappa w, kappa=(2b+1)/(2b-1). Write
U={i off root: |w_i|<gamma R_i}, and denote R restricted to U and
then extended by zero by r. Take any fixed 0<gamma<=1/8.

Partition U into disjoint sets S of size at most
floor(n/(4 sqrt(q))) (sufficiently large n). Put A_S=K'_{SS},
B_S=(I_S+A_S)^(-1). The Jacobi entry bound gives ||A_S||<=1/4
and ||B_S||<=4/3. Let B and A be the corresponding block operators
extended by zero elsewhere; p=Br. Put
psi=K'p-Ap, or equivalently (I+K')Br-r. Each summand in psi uses
the complement of its own block, which includes the other weak
blocks. It is not the complement of U. Disjoint supports give
||psi|| <= (5/3)||r|| regardless of the number of blocks.

Write delta=z_{b+1}-z_b and H=Phi(z_b)-Phi(w). Directly from the
terminal update and stationary relation, on each block
[
 K'_{S,S^c}H_{S^c}=-(I+A_S)L_S+g_S,qquad
 g_S=2\delta_S-\kappa w_S+A_S|w_S|.
]
Indeed the activation difference inside S is L_S-|w_S|.
Multiplication by B_S and then by r_S preserves the complete
credit with its original sign because L_i=R_i+C_i+theta on U.
Summing over blocks gives the exact identity
[
 -\langle\psi,H\rangle-\langle r,C+\theta\mathbf1\rangle
 =\|r\|_2^2 - \langle Br,g\rangle .
]
The last error is at most
`3 gamma ||r||^2 + (8/3)||r|| ||delta||`.
Nonexpansiveness bounds ||delta|| by the first step, itself <=1.
This is an exterior estimate for actual terminal minus damped
activation. The old persistent-receiver Schur identity
already used the terminal exterior, without this subtraction
or the blockwise removal of the global compression condition.

Let ell=o(sqrt(T)) be a positive integer, and replace Phi(z_b)
in the test by the mean of the original warm activations on the
last ell steps strictly before b. R220/R227 cross-floor comparison
and ||z_b-z_s|| <= ||z_{b-s}|| <= sqrt(2(b-s)) give a counting
norm replacement error O(1+sqrt(ell)). The norm bound for psi
prices the entire replacement at O((1+sqrt(ell))||r||), with
no block-count factor. For
[
 \mathcal Q=-\langle\psi,\overline{\Phi_\tau(y)}_{\rm tail}
                 -\Phi(w)\rangle-\langle r,C+\theta\mathbf1\rangle,
]
we have
[
 |\mathcal Q-\|r\|^2|\le 3\gamma\|r\|^2+
                   O((1+\sqrt\ell)\|r\|).
]
Thus limsup Q/sqrt(T)<=0 is equivalent to ||r||^2=o(sqrt(T)).
This is a localized reformulation of the same weak branch
and leaves its signed arithmetic estimate open.

## Temporal part that can be paid separately

The warm step G=(I+K' Phi_tau)/2 is firmly nonexpansive. For
its increments d_k, comparison of the two true translated-in-time
orbits gives
`sum_{k>=0} ||d_{k+h}-d_k||^2 <= ||y_h||^2`.
Let M_a^tau=max_{s<=a}||y_s||^2. The mean of a successive
increments has norm at most sqrt(M_a^tau)/a by ordinary
contraction. The sum of squares of the differences between
d_k and those averages is at most M_a^tau by Jensen and the lag
budget. On any interval [floor(m/2),m] before or including m,
step norms are at least ||d_m||. Comparison with the averages
there gives `||d_m|| <= sqrt(M_a^tau)/a + O(sqrt(M_a^tau/m))`.
Near b, this is O(sqrt(M_a^tau/T)) and hence O(T^(-1/4)),
since the exact warm energy identity gives M_a^tau<=O(a).
The same derivation applies on the cold floor.

Using the cross-floor error only once at b and the sum of the
absolute last increments gives
[
 \left\|\max_{b-\ell\le s<b}|y_s-z_b|\right\|_2^2
 \lesssim 1+\ell^2 M_a^\tau/T
 \lesssim 1+\ell^2/\sqrt T .
]
The maximum is coordinatewise. Therefore the subset of U with
y_s(i)>-R_i/2 at even one such time has squared mass
O(1+ell^2/sqrt(T))=o(sqrt(T)). The same statement on all receivers
does not require the weak criterion. On the remaining receivers,
`A^tau_{-,s} >= R_i/2`, so exact bulk complementarity
`A^tau_{+,s} A^tau_{-,s}=1/(nT)` gives
[
 \sum_{i\ {m remaining}} R_i\sum_{b-\ell\le s<b}
 A^\tau_{+,s}(i) \le 2\ell/T .
]
This isolates persistent weak receivers and, for them only,
allows removing the last ell terms from the original credit
within the displayed paired error. For large T the last strip
lies strictly after a. Earlier credit retains all its terms.
The branch with persistent weak mass and its signed exterior
work remain open, as do the other R308 inputs.

## Finite replay

check.py uses the actual symbols, cold and warm orbits, the
same h=b fixed point, eta=1/200, and both signs. For numerical
tests only it uses ell=a and gamma in {1/8,1,2}; the last two
thresholds exercise the identities without the absorption
claim. The eight field rows contain seven nonempty
field/sign/threshold masks. The endpoint identity and the
combined test norm bound are checked in binary64. The maximum
endpoint identity error is about 2.72e-13.
