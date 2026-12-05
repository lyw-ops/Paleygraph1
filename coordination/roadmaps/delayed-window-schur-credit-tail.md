# An equivalent capped tail on the original charged window

Eliminating high-credit coordinates from the negative-sector projection gives a capped source on the original charged window. Its associated tail agrees with the original fixed-threshold credited tail up to an error below \(T^{1/4}\) in counting norm, uniformly over the full energy range of the orbit. The deductions await independent review.

## The cap leaves the actual receiver in place

Use the actual positive-floor orbit from zero, \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(q=(b-a)/\sqrt n\), \(\tau=1/T\), and bulk floor \(\tau/n\). Let \(U_t,V_t\) be the positive and negative activations, \(v_t=z_{t+1}-z_t\), \(g_t=\langle V_t,j\rangle\), and \(j=\mathbf1/\sqrt n\). Keep the actual charged source and original tail
\[
 C=\sum_{a<s<b}U_s,\qquad
 B_\eta=[(-z_b)_+-|z_a|-C-\eta q]_+\quad\text{off the mark},\qquad B_\eta(0)=0.
\]
Put \(\mathcal M=1+\max_{0\le t\le b}\|z_t\|^2=O(T)\), by the single-step energy identity. With \(m=b-a-1\) and \(\bar U=C/m\), define, for a sufficiently large absolute constant \(A\),
\[
 \lambda=A\sqrt{\mathcal M}\,T^{-3/4},\qquad
 E=\{0\}\cup\{i:\bar U_i>\lambda\},\qquad \Omega=E^c,\qquad
 C^\circ=\mathbf1_\Omega C .
\]
The cap on the original charged row is \(0\le C^\circ\le m\lambda\) coordinatewise. Thus it is \(O_A(\sqrt T)\) at energy \(O(\sqrt T)\) and \(O_A(T^{3/4})\) in general. The bound \(\|\bar U\|^2=O(\mathcal M)\) gives \(|E|\le 1+O(T^{3/2}/A^2)\).

The actual receiver is disjoint from \(E\) at every \(\eta>0\). On \(\{B_\eta>0\}\), \(C_i\le V_b(i)\ll\sqrt{\mathcal M}\), while \(m\lambda\asymp A\sqrt{\mathcal M}T^{1/4}\). This also shows why the cutoff can depend directly on the original charged row.

## Negative projection and endpoint errors

Let \(P=P_-=(I-J-K)/2\), with \(J=jj^\mathsf T\). Use \(I_E\) for coordinate restriction, \(P_{EE}=I_E P I_E^*\), and define
\[
 {\cal R}_E=P I_E^*P_{EE}^{-1}I_E P,\qquad Q_E=P-{\cal R}_E .
\]
The entry bound on \(K\) and the cardinality bound on \(E\) give \(\|2P_{EE}-I\|_{\infty\leftarrow\infty}\le 1/2\) for sufficiently large \(A,T\). The inverse is bounded on both counting \(\ell^\infty\) and \(\ell^1\). As in the [capped-prefix projection](delayed-window-capped-credit-projection.md#projection-away-from-the-large-credit-coordinates), \(Q_E\) is the orthogonal projection onto the negative-sector vectors vanishing on \(E\). In particular, its rows and columns at \(E\) vanish.

For \(D=V_{b-1}-V_a\), the exact sector identity gives \(PC=PD\), whence \(Q_E C^\circ=Q_E D\). The correction when acting on this actual difference has a uniform coordinate bound on \(\Omega\). In detail, put \(v=\|v_a\|+\|v_{b-1}\|\). The [two-time rectangle](delayed-window-capped-credit-projection.md#a-bulk-overlap-estimate-for-every-terminal-time) with one endpoint \(t=a\) or \(b-1\), keeping its speed term before specialization to the critical regime, gives
\[
 \langle\bar U,V_t\rangle_{\rm bulk}\ll
       \sqrt{\mathcal M}\|v_t\|+\mathcal M/T+\tau .
\]
Sum the same-floor two-time distance losses at \((s,t)\) over the charged times \(a<s<b\). The displacement from moving \(t\) to \(t+1\) costs \(O(m\sqrt{\mathcal M}\|v_t\|)\), and the two endpoint distance squares from moving \(s\) cost \(O(\mathcal M)\). The bulk switching inequality and division by \(m\) give the bound. In particular the sum of \(V_t\) on \(E\setminus\{0\}\) is at most this overlap divided by \(\lambda\). The marked rows cost \(O(\sqrt{\mathcal M})\), the constant projection costs \(O(|E|\sqrt{\mathcal M}/\sqrt n)\) in \(\ell^1(E)\), and \(P_+V_t=P_+v_t\) costs \(O(\sqrt{|E|}\|v_t\|)\). It follows that
\[
 \|I_E P D\|_1
 \ll_A \sqrt{\mathcal M}
      +\frac{\sqrt{\mathcal M}\,v+\mathcal M/T+\tau}{\lambda}
      +\sqrt{|E|}\,v
 \ll_A \sqrt{\mathcal M}+T^{3/4}v .
\]
Combining the bounded inverse on \(\ell^1\) with the off-diagonal entry bound gives
\[
 \|\mathbf1_\Omega {\cal R}_E D\|_\infty
 \ll_A \frac{\sqrt{\mathcal M}+T^{3/4}v}{\sqrt n}.                  \tag{1}
\]
This uses the early overlap at \(a\) itself. The early energy \(\|z_a\|^2\) can be at the critical scale.

## The same-threshold capped tail

Define a second tail by
\[
 \widetilde B_\eta
   =\mathbf1_\Omega[Q_E C^\circ-C^\circ-(z_a)_+-\eta q]_+ .
\]
For \(i\in\Omega\) the raw argument before subtracting \(\eta q\) equals
\[
 (-z_b(i))_+-|z_a(i)|-C_i + w_i + e_i,\qquad
 e_i=-(JD)_i-({\cal R}_E D)_i.                                    \tag{2}
\]
The \(w\) term consists of the endpoint floor and one-step change, together with \(-P_+(v_{b-1}-v_a)\). Indeed \(V_a+(z_a)_+=|z_a|+O(\sqrt{\tau/n})\) off the mark, and \(V_{b-1}=(-z_b)_++O(\sqrt{\tau/n}+|v_{b-1}|)\) there. Thus
\[
 \|\mathbf1_\Omega w\|\ll\sqrt\tau+v=O(T^{-1/8}),
 \qquad
 \|\mathbf1_\Omega e\|_\infty\ll_A
       \frac{\sqrt{\mathcal M}+T^{3/4}v}{\sqrt n}=O_A(T^{-7/8}).
\]
Here \(v=O(T^{-1/8})\) is the [uniform speed estimate](delayed-window-terminal-occupation.md#%E6%9C%AB%E7%AB%AF%E9%80%9F%E5%BA%A6), applied at \(a\) and \(b-1\).

Both tails vanish on \(E\). For fixed \(\eta>0\), the union of their supports is contained, for all sufficiently large \(T\), in
\[
 \{i:(-z_b(i))_+\ge\eta q/2\}
 \ \cup\ \{i:|w_i|\ge\eta q/4\}.
\]
This follows from (2) and the bound \(\|e\|_\infty=o(q)\). The union has size \(O_\eta(\mathcal M n/T^2)\) by the norm bounds for \(z_b,w\). Applying the Lipschitz bound for the positive part on this union proves
\[
 \boxed{\quad
 \|\widetilde B_\eta-B_\eta\|
 \ll_{\eta,A} T^{-1/8}+\mathcal M/T+
                    \sqrt{\mathcal M}\,T^{-3/8}.
 \quad}                                                         \tag{3}
\]
This is \(O_{\eta,A}(T^{1/8})\) with the full energy bound and \(O_{\eta,A}(T^{-1/8})\) at critical energy. In particular \(\|\widetilde B_\eta\|^2=o(\sqrt T)\) is equivalent to the original first-tail condition at the **same** fixed \(\eta\) through all eligible primes.

On \(\Omega\) one may write \(2Q_E=I_\Omega-J_\Omega-L_E\), with \(J_\Omega\) the normalized constant projection on \(\Omega\). The operator \(L_E\) is a symmetric centered reflection, with \(L_E^2=I_\Omega-J_\Omega\), and
\[
 L_E=K_{\Omega\Omega}+2P_{\Omega E}P_{EE}^{-1}P_{E\Omega}
                                  +J_{\Omega\Omega}-J_\Omega .
\]
Its entries differ from those of \(K_{\Omega\Omega}\) by \(O(|E|/n)\), since the correction factors off \(E\) have entries \(O(n^{-1/2})\). The exact capped tail is therefore the negative hinge of \((C^\circ+L_E C^\circ+J_\Omega C^\circ)/2+(z_a)_++\eta q\). In particular, on the original receiver \(S=\{B_\eta>0\}\),
\[
 C^\circ+L_E C^\circ+J_\Omega C^\circ
 \ \le\ -2(B_\eta+(z_a)_++\eta q)+2(|w|+|e|).
\]
The error in counting norm on \(S\) has the bound in (3). The prime-uniform estimate for this capped hinge, and the second ordered Jacobi step, remain open.

## Finite replay

The [checker](../../research/paley-delayed-schur-credit-tail-check.py) forms the original charged sum and the capped sum from the same orbit. It checks the projected endpoint identity, the error decomposition in (2), and the centered reflection and hinge formulas. The finite cap is \(m A/\sqrt T\), with disjointness from the original receiver and the Gram row bound checked directly. Six primes through \(1000033\) and both orientations of three squares passed at \(A=1\), with maximum absolute identity residual below \(7.8\cdot10^{-13}\). At \(12553\) with \(A=0.3\), five coordinates were removed and the norm difference between tails was about \(0.0272\). At the reverse \(997^2\) with \(A=1\), the original and capped tail energies were about \(15.280\) and \(15.169\). These are floating-point diagnostics.

~~~sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-schur-credit-tail-check.py \
  --primes 29 61 997 12553 100049 1000033 --square-roots 31 313 997
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-delayed-schur-credit-tail-check.py \
  --cap 0.3 --primes 12553
~~~
