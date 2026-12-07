# Independent audit: round 311 one-sided cold energy reduction

Auditor: Claude (native audit session, round 311). This is an audit, not an acceptance, and it certifies nothing.

Audited report: `research/gpt-one-sided-cold-energy-reduction-311.md` (SHA-256 04c27ee9d7689e4c59ad224c5d429660d6ea53f75c8079faaa321696c2b55354, to be verified when the file is first opened).

## Independent outline before reading the candidate

This section was written from `AGENTS.md`, `docs/WORKFLOW.md`, the audit brief and the mission statement `coordination/missions/round-311/prove-one-sided-cold-energy-reduction.md` only. At the time of writing I had not opened the candidate report, its scripts or rows, nor the R220 and R308 sources. It is kept unchanged below.

### Setting as I read it from the mission

- Group Z_n, n=(q-1)/2. K is a real symmetric circulant whose Fourier symbol is 0 at frequency 0 and +1 or -1 at every other frequency (this is what K1=0, K^2=I-J say, with J the orthogonal projection on constants). For the Paley operator the frequency set is identified with the squares z of F_q, and the symbol is s(z)=chi_q(1-z).
- Cold orbit x_0=0, x_{t+1}=(x_t+K phi_t)/2, phi_t(0)=sqrt(4+x_t(0)^2), phi_t(i)=|x_t(i)| for i!=0.
- Notation I use: delta_t=phi_t(0)-|x_t(0)| in (0,2], Pi_+=(I-J+K)/2 and Pi_-=(I-J-K)/2 (orthogonal projections on the +1 and -1 eigenspaces), k=K e_0 (the row of K at the mark), k_0=K(0,0).

### 1. Replacing K by -K

phi is an even function of every coordinate of x, including the marked one, because sqrt(4+x^2) is even. So if y_t=-x_t then phi(y_t)=phi(x_t) and
y_{t+1}=(y_t-K phi(y_t))/2=-(x_t+K phi(x_t))/2=-x_{t+1}.
By induction from y_0=0=x_0 the -K orbit is exactly the negative of the +K orbit at every step and at every coordinate, the mark included. Consequences I expect the report to use:

- E_b is the same for K and -K.
- N_b and P_b are exchanged: N_b(-K)=P_b(K), P_b(-K)=N_b(K). The marked coordinate is excluded from both, and x_b(0) changes sign.
- Hence the reversed control at a square order has N_b(rev)=P_b(ord). A one-sided criterion can separate the ordinary and reversed squares although the two-sided energy cannot.

No hypothesis on the field is needed; this is a statement about every real K.

### 2. Basic identities I expect

- sum_i x_t(i)=0 for all t (K symmetric, K1=0, x_0=0). Therefore sum of positive parts equals sum of negative parts over all coordinates, mark included.
- Splitting x=x_+-x_-, |x|=x_++x_- and using I+K=2Pi_++J, I-K=2Pi_-+J together with Jx_t=0:
  x_{t+1}=Pi_+ a_t-Pi_- c_t, where a_t=(x_t)_++(delta_t/2)e_0 and c_t=(x_t)_-+(delta_t/2)e_0 are nonnegative, a_t-c_t=x_t, a_t+c_t=phi_t.
  So the +1 component of x_{t+1} is the projection of a nonnegative vector and the -1 component is minus the projection of a nonnegative vector.
- Energy cap valid for every such K: ||x_{t+1}||<=(||x_t||+||phi_t||)/2 with ||phi_t||^2=E_t+4, which gives E_{t+1}<=E_t+2 and E_t<=2t. In particular |x_t(0)|<=sqrt(2t).

### 3. Recursion for the comb mean

Let D be the coherent frequency subgroup of order d, m=n/d. The functions with frequencies in D are those constant on cosets of the subgroup C=dZ_n of order m (the comb; it contains the mark 0). Let A be the coset averaging operator. Then A commutes with K and K A=eps(A-J). Put u_t=(A x_t)(0)=mean of x_t over the comb, v_t=(A phi_t)(0), mu_t=mean of phi_t over Z_n. Then

u_{t+1}=(u_t+eps(v_t-mu_t))/2.

Using sum x_t=0, for eps=+1:
m(v_t-u_t)=delta^+_t+2 S^-_C(t), n mu_t=delta^+_t+2 S^-(t),
where delta^+_t=sqrt(4+x_t(0)^2)-x_t(0), S^-_C is the sum of negative parts over the comb without the mark and S^- the sum of negative parts over all i!=0. Hence

u_{t+1}-u_t=(1/2)(1/m-1/n) delta^+_t+(1/m) S^-_C(t)-(1/n) S^-(t).   (O1)

Equivalently u_{t+1}=(1/m)(sum over C of (x_t)_++delta_t/2)-(1/n)(sum over Z_n of (x_t)_++delta_t/2). The case eps=-1 is the mirror image by item 1 (replace K by -K, x by -x, negative parts by positive parts, delta^+ by delta^-=sqrt(4+x_t(0)^2)+x_t(0)).

What (O1) gives and what it does not:

- The gain per step is at most about 1/m and is at least (1/2)(1/m-1/n)delta^+_t, which is of order 1/m only when x_t(0) is bounded above. If x_t(0) is large and positive, delta^+_t is about 2/x_t(0). So linear growth c b/m needs an upper bound on the marked coordinate. The only unconditional bound is |x_t(0)|<=sqrt(2t), which gives a gain of order sqrt(b)/m, not b/m.
- The loss term is (1/n)S^-(t)<=sqrt(N_t/n). With m<=(1-kappa)sqrt(n) the gain beats the loss when sqrt(N_t)<(delta^+_t/2)(sqrt(n)/m)(1-m/n), that is when N_t stays below an explicit constant. Under the unconditional bound N_t<=E_t<=2t the loss is not controlled.
- So I expect: linear growth of the comb mean is a conditional statement (bounded mark from above, and N_t=O(1) with a small enough constant on 0<=t<b), not an unconditional theorem.
- If u_b>=c b/m is granted, the one-sidedness of the excess does follow: sum over C without the mark of x_b is at least m u_b-x_b(0)>=m u_b-sqrt(2b), and by Cauchy-Schwarz P_b>=(m u_b-sqrt(2b))_+^2/(m-1), of order b^2/m when m is large compared with b^0... more precisely when c b>sqrt(2b). The mark cannot carry the comb mean because of the energy cap.

### 4. My guess for (b)

Refuted as stated in the abstract class, for two independent reasons.

- Energy obstruction: m u_b^2<=E_b<=2b for every K, so |u_b|<=sqrt(2b/m). The claim |u_b|>=c b/m is impossible when m<c^2 b/2. The hypothesis m<=(1-kappa)sqrt(n) puts no lower bound on m, so small m is allowed (m=1 is allowed, where the comb is the mark alone and the mean is x_b(0), which is neither in P_b nor in N_b).
- Explicit example K=I-J: the symbol is +1 on every nonzero frequency, so every subgroup is coherent with eps=+1, with any m dividing n. Off the mark x_{t+1}(i)=(x_t(i))_+-mu_t/2, so every off-mark coordinate is negative for all t>=1, P_b=0, and x_b(0)^2 grows like 2b. The comb mean is positive but of size about sqrt(2b)/m, not c b/m, and the excess energy sits in the marked coordinate, not in P_b. K=-(I-J) is the mirror image for eps=-1.

For the genuine ordinary square q=r^2 (D=F_r^*, d=r-1, m=(r+1)/2, eps=+1) and the reversed square (eps=-1) I expect:

- the sign of the comb mean to be provable or at least true for every h>=1, using the exact structure of K on the comb. My computation: k_0=-1/n for every q (Jacobi sum J(chi,chi)=-1) and the comb sum of the row is 1-m/n, which forces K(0,ld)=r/n for every l!=0, the largest possible value since |k_i|<=sqrt(q)/n for i!=0;
- the size c b/m not to be provable without a numerical hypothesis on the mark and on the one-sided mass, for the reasons under (O1). I would mark a claimed unconditional proof of the size as suspect and look for where the mark or the term (1/n)S^-(t) is bounded.

How I would test: exact rational arithmetic is not available for the orbit (square roots), so binary64 orbits at r=5,7,9,11,13 in both orientations, tracking u_t, x_t(0), N_t, P_t, and exact checks of the kernel facts (symbol, k_0, comb values) with integer arithmetic in F_{r^2}.

### 5. One-step balance for N_t and guess for (c)

With f(x)=(x_-)^2, f is convex and C^1 with f'(x)=-2x_-. For i!=0, x_{t+1}(i)-x_t(i)=((K phi_t)(i)-x_t(i))/2. Exact form:

N_{t+1}-N_t=sum over i!=0 of [f(x_{t+1}(i))-f(x_t(i))].

Convexity gives the two-sided bracket

-sum_{i!=0} (x_t(i))_-((K phi_t)(i)-x_t(i))<=N_{t+1}-N_t<=-sum_{i!=0} (x_{t+1}(i))_-((K phi_t)(i)-x_t(i)).

Another exact form: N_{t+1}+((x_{t+1}(0))_-)^2=-<y,x_{t+1}> with y=(x_{t+1})_-, which with item 2 reads
N_{t+1}+mark term=<y,Pi_- c_t>-<y,Pi_+ a_t>.
By Cauchy-Schwarz the diagonal part gives sqrt(N_{t+1})<=(1/2)sqrt(N_t)+(1/2)||restriction of (K phi_t)_- to the negative set of x_{t+1}||, so a natural sufficient condition is a bound on the summed positive parts of a one-step work term W_t over t<b. I expect the report to name an estimate of the kind sum_t (W_t)_+=o(sqrt(T)), possibly written with a commutator of K with the diagonal projection on the negative set. Ties (coordinates equal to zero) need a convention for the indicator of the negative set; because f is C^1 the balance itself should not depend on it, but any formula written with sign(x) does.

Guess for (c): the balance is derivable and elementary; the named estimate will not be proved for primes; the control test (true for ordinary squares, false for reversed squares) can only be finite evidence on the ordinary side, while on the reversed side a lower bound of order b^2/m for N_b(rev)=P_b(ord) would be a proof only if the comb growth of item 3 is proved, which I expect to be conditional or to need an extra input.

### 6. Guess for (a)

I do not know the R218-R220 definitions from the mission. I expect the credited tail to be a hinge in the scaled endpoint that only charges coordinates lying beyond a threshold eta on one side, so that a Chebyshev bound of the form tail<=const*scale*N_b/eta would give the implication. Points I will check before believing it:

- orientation: that the hinge charges the negative side of x_b for the +K orbit and not the positive side;
- units: the scaling between x_b and the R220 endpoint, the threshold in the same units, and the exponent count from N_b=o(sqrt(T)) to o(sqrt(n));
- the marked coordinate: N_b excludes i=0, so the mark must be handled separately (|x_b(0)|<=sqrt(2b) is the only free bound);
- the D2 error: whether its bound depends on the full energy E_b (two-sided) or on a quantity that N_b controls. If the earlier transfer used E_b=o(sqrt(T)) anywhere other than in the hinge itself, the one-sided version needs a new argument there, and the only unconditional substitute is E_b<=2b=8T;
- quantifiers: every fixed eta>0, a=floor(sqrt(T)), warm floor 1/(nT), true cold endpoint at b=4T.

Guess: (a) supported if the earlier transfer is a pointwise hinge bound; otherwise conditional on the D2 error. (b) refuted as stated in the abstract class; sign true and size conditional for the genuine squares. (c) balance supported, first estimate named but open.

## After reading the candidate

### Inputs

| file | SHA-256 | note |
|---|---|---|
| `research/gpt-one-sided-cold-energy-reduction-311.md` | 04c27ee9d7689e4c59ad224c5d429660d6ea53f75c8079faaa321696c2b55354 | matches the brief; same bytes at the end of the audit |
| `research/paley-311-one-sided-reduction-balance.py` | 39dc22d89c87c44787b3cd710518eb2917424a00c45e81004630510be6abafb0 | candidate script, not modified |
| `research/paley-311-one-sided-reduction-balance.jsonl` | a0ece7edb368cba410ef44bab64ad21c736322b6ce9da09560bdeb9708909ff4 | candidate rows, not modified |
| `research/paley-311-one-sided-reduction-interval.py` | 0e1fc44b4ff8ed6c6e879633504d94f929862eeacbffb354689362f735900df0 | candidate script, not modified |
| `research/paley-311-one-sided-reduction-interval.jsonl` | d58342c9603d8edc0587914b6d48936acb2f90ea4876b136d089358409a8b7fc | candidate rows, not modified |
| `research/gpt-isolated-audit-220.md` | 467288ad2864cb4c2e1dfe5763890b53417d63aea6e79da0d6a4875d697b9e58 | matches the mission |
| `research/gpt-review-direct-optimizer-energy-308.md` | 333fcba253fcd6bc4837c0df623aa3ab21f7edbedff0fdf1617cf7ff381a009f | matches the mission |

Other sources read after the outline: `research/native-claude-audit-218.md` (Section D2), `research/gpt-isolated-audit-219.md` (Section A), `research/native-claude-audit-199.md` (the Katz transcription), the `proof_scope` and `failed_paths_and_open_bounds` fields of `research/round-308-acceptance.json`, `round-309-acceptance.json`, `round-310-acceptance.json`, and the headers of `coordination/drafts/round-296-square-order-control-check.py` and `python/square_control.py`, which the candidate scripts import. I did not open the excluded coordination files, the other round-311 mission and briefs, or the screen files `research/paley-311-one-sided-controls-screen.*` and `research/native-claude-screen-one-sided-energy-controls-311.md`.

### Outline against the candidate

- Reflection: same statement and proof.
- My (O1) is the candidate's (2) after the substitution n mu_t(mine) = 2 sqrt(n) mu_t(candidate) = delta^+_t + 2 S^-(t). My energy cap is the last part of (1).
- (b): the candidate's first counterexample is the K = I - J I named. My second obstruction (m u_b^2 <= 2b) only excludes small m; the candidate's examples are stronger because they live at the square-field comb size.
- Sign on genuine squares: I expected a proof and did not have one. The candidate's proof uses two nonnegative witnesses and the energy identity, not the exact comb kernel I had in mind. I checked it line by line (component 5).
- Size: conditional in both, with the same two obstructions (mark, global mass).
- (c): the candidate's W_t is the upper end of my convexity bracket, and (5) is the exact form with the two loss terms written out.
- (a): the earlier transfer is the pointwise hinge bound I hoped for, and its error does not involve E_b.

I found no error in a displayed equation or in a stated result. The remarks R1 to R7 below are clarifications, dependencies and limits of evidence.

## Component assessment

Labels: [proof] mathematical proof checked here by hand; [exact] integer or rational computation, or outward interval enclosure; [b64] binary64 diagnostic.

### 1. Part (a): supported

Statement used. Proposition D2 of `research/native-claude-audit-218.md` (Section D2): for primes p = 1 mod 4 with the round's window, off the root E_i - U_i = (x_i - C_i)/d + rho_i, x_i = (-sqrt(n) z_b^0(i))_+, C_i >= 0, ||rho||_2 <= c n^(1/6) log(2+T), and E_0 - U_0 < 0 for all large p; its form (a) reads "||(z_{4T}^0)_-||_2^2 = o(sqrt(T)) off the root implies (Z)", and (Z) implies the tail. It was rechecked in round 219 (`native-claude-zero-floor-negative-part-219.md` Section 2 and `gpt-isolated-audit-219.md` Section A, with c = 4 for p >= 13) and is restated in `gpt-isolated-audit-220.md` Section E as the chain ||(z_b^0)_{-,bulk}||^2 = o(sqrt(T)) => (Z) => (Tail). The R308 transfer is the same computation with the larger quantity n||z_b||^2 in place of n N_b. So part (a) is form (a) of D2; it is a restatement of an implication recorded since round 218, not a new result. The candidate says this ("R220 Section E already records this one-sided implication").

Checks against the definitions in R220 Sections A and E.

- Endpoint and credit [proof]: the candidate's L_i = (-sqrt(n) x_b(i))_+ and C_i = |sqrt(n) x_a(i)| + sum_{a<t<b} sqrt(n) A_{+,t}^tau(i) are R220's x_i and C_i, with x_b = z_b^0 and x_a = z_a^0 the cold orbit of the mission at b = 4T and a = floor(sqrt(T)), tau = 1/T, w_0 = 1, w_i = tau/n = 1/(nT), window mean over a <= t < b, l = d = b - a. The orbit of rounds 218 to 220 is the +K orbit: R219 Section A uses 2 sqrt(n) delta_t = K psi_t - y_t.
- Orientation [proof]: the hinge charges (-x_b(i))_+, the negative part of the +K endpoint. This is N_b and not P_b. Cross-check that the K of round 218 is the mission's ordinary multiplier and not its negative [b64]: the table of R218 Section D2 gives ||(-y_b^0)_+||^2/n from 2.4 to 2.7 on the forward square side for r = 97 to 997, and my ordinary N_b at r = 1009 is 2.67 while the reversed one is 19.4.
- Threshold in the same units [proof]: (E_i - U_i - eta)_+ = ((L_i - C_i - eta l)/l + e_i)_+, the same eta on both sides, no shift to eta/2.
- Domination [proof]: C_i >= 0 and eta l > 0 give 0 <= (L_i - C_i - eta l)_+ <= L_i, so the bulk credited numerator is at most sum L_i^2 = n N_b. This is an identity of definitions, valid for each p and each eta > 0.
- Exponent count [proof]: sqrt(T) = n^(1/6)(1+o(1)), so n N_b = o(n^(7/6)); l = 4T - floor(sqrt(T)) and l^2 sqrt(n) ~ 16 n^(7/6), so ||((L-C)/l - eta)_+||^2 = o(sqrt(n)); ||e|| = O(n^(1/6) log(2+T)) = o(n^(1/4)); the hinge is 1-Lipschitz, so by the triangle inequality in the counting norm the bulk part of the tail is (o(n^(1/4)) + o(n^(1/4)))^2 = o(sqrt(n)).
- Marked coordinate [proof]: N_b excludes i = 0 and so does the bulk numerator; the root enters the tail only through (E_0 - U_0 - eta)_+, which is zero for all large p because E_0 - U_0 < 0. No bound on x_b(0) is needed.
- Size of the D2 error, and what it depends on. I re-derived the pieces: the exact terminal formula -l (J+Pi_+) mean(A_+) = A_{-,b} - phi_a - sum_{a<t<b} A_{+,t} - J(phi_b - phi_a)/2 + (r_b - r_a)/2 with r_t = K z_t - (I-J) phi_t = -2K delta_t [proof]; the activation replacements, at most sqrt(tau/n) and 2 sqrt(tau/n) per bulk entry [proof]; the cross-floor identity ||D_{t+1}||^2 + ||D_{t+1}-D_t||^2 + Q_t + <j,V_t>^2/2 = ||D_t||^2 + 2 tau (1-1/n), which gives ||z_b^tau - z_b^0||^2 <= 2 tau b = 8 [proof]; ||r_t|| <= 2 sqrt(W) by nonexpansiveness [proof]; and the logarithmic bound g_t <= sqrt(W)(sqrt(2) + ceil(log_2 t)/2) from sum_k (g_{k+L} - g_k)^2 <= W L and doubling of block averages [proof]. None of these uses E_b or any prime input. The remainder is therefore O(n^(1/6) log(2+T)) whatever the size of the cold energy.
- Root sign. R219 Section A proves it with the basic plus row; I did not re-derive that argument. An independent route gives the same conclusion [proof]: |z_t^tau(0)| <= max_s |(K phi_s)(0)| <= 2 sqrt(q/n) max_s g_s = O(log T) by the entry bound |k_i| <= sqrt(q)/n, hence mean A_+(0) >= 1/(1 + O(log T)), while ||P_-(z_b - z_a)||/l <= sqrt(2W/l); so R_+(0) > 0 eventually.
- Quantifiers: D2 is stated for every prime p = 1 mod 4 and each fixed eta > 0, with the limit in p taken after eta is fixed. The hypothesis of form (a) is the mission's N_b = o(sqrt(T)) verbatim, for the true cold endpoint at b = 4T. The hypotheses are met.

Limits. The implication is one way. D2 and its rechecks are agent-checked records; this audit adds one more independent derivation and no acceptance. The candidate's two remarks on R309 and R310 are consistent with the acceptance scopes I read: R309 has a small negative part at a damped point of a noncirculant family while its credited hinge with true cold endpoints is critical, which with the domination above means N_b is of order sqrt(T) there; there is no conflict with (a).

### 2. Identities (1), (2) and the reflection: supported

- Reflection [proof]: phi is even in every coordinate, including sqrt(4 + x(0)^2) at the mark, so the -K orbit is the negative of the +K orbit at every time and coordinate. N_t[-K] = P_t[K], E_t and mu_t are unchanged, x_t(0) changes sign. [b64]: I ran the -K orbit directly, not by negation, at fourteen field and orientation pairs; N and P are exchanged and the mark changes sign to the last digit (`paley-311-audit-reduction-orbit.jsonl`).
- (1) [proof]: ||x_{t+1}||^2 + ||x_{t+1} - x_t||^2 = (||x_t||^2 + ||K phi_t||^2)/2 and ||K phi_t||^2 = E_t + 4 - 4 mu_t^2 with mu_t = <j,phi_t>/2. Telescoping gives the identity; then sum mu_t^2 <= h, sum mu_t <= h by Cauchy-Schwarz (mu_t >= 0), E_h <= 2h. [b64]: largest one-step residual 2.6e-14 over all runs.
- (2) [proof]: the multiplier of the comb average is the indicator of the multiples of m, which is the subgroup of order d; K D = eps (D - J); sum over C of K phi = eps (sum over C of phi - 2 m mu_t / sqrt(n)); the rest is |u| - u = 2 u_- off the mark. Agrees with my (O1). [b64]: largest residual 2.9e-14.

### 3. The two counterexamples: supported

K = I - J at n = (r^2-1)/2, d = r-1, m = (r+1)/2 [proof].
- Hypotheses: real symmetric circulant, K1 = 0, K^2 = I - J, symbol +1 on every nonzero frequency, hence on the subgroup of order d with eps = +1; m <= (3/4) sqrt(n) exactly when r >= 17, so kappa = 1/4 works for r >= 17.
- Orbit: by permutation symmetry and zero sum x_t = (R_t, -R_t/(n-1), ...); the root of K phi_t is (1-1/n)(sqrt(4+R_t^2) - R_t/(n-1)) > 0 when R_t >= 0, so R_t > 0 for t >= 1, every bulk entry is negative, P_b = 0, and m y_b = R_b (n-m)/(n-1) <= sqrt(2b). So m y_b / b <= sqrt(2/b) -> 0 and no c(kappa) > 0 exists; the mean is positive while the bulk carries no positive energy at all. K = -(I - J) is the mirror image with N_b = 0.
- [b64] (`paley-311-audit-reduction-controls.jsonl`): r = 243, b = 124: comb sum 15.54 <= sqrt(2b) = 15.75, P_b = 0, mark 15.60; r = 27 with 1600 steps: comb sum 18.34 against 56.57, comb sum / steps = 0.0115.

K = S - J with S the translation by n/2, r = 3^(2j+1) [proof].
- r = 3 mod 4, so m is even and n is even. Symbol (-1)^h off zero: +1 on every nonzero multiple of m (eps = +1), ranks (n/2 - 1, n/2), K_00 = -1/n. All hypotheses of (b) hold, with m <= (3/4) sqrt(n) for r >= 27.
- The permutations that commute with S and fix the mark act transitively outside the pair {0, n/2}; the comb contains that pair because m is even; m y_b = s_b (n-m)/(n-2) with s_b = x_b(0) + x_b(n/2), |s_b| <= sqrt(2 E_b) <= 2 sqrt(b).
- [b64]: r = 243: comb sum 21.91 <= 2 sqrt(b) = 22.27; ranks 14761 and 14762; entries outside the marked pair equal to rounding.
- Scope of this example: it refutes the lower bound on the mean with both eigenspaces present. It does not have small P_b (P_b = 122.0 at r = 243, carried by the site n/2), and the candidate does not claim that.

R1 (clarification, not an error). The refutation is of the size c b/m and of the location of the excess. The candidate does not decide whether the sign of the comb mean including the mark can fail in the abstract class. In 18000 random even symbols equal to +1 on the multiples of m, at six sizes and 200 steps each, the comb sum with the mark stayed positive (least value 0.71), while the sum without the mark went negative in five of the six sizes (least value -0.26) [b64, block `sign_search`]. So "the sign survives removal of the mark" is a property of the genuine square operator, as the candidate states, and the sign with the mark in the abstract class is open as far as this audit goes.

### 4. The genuine square witnesses: supported

[proof] With beta = (r-1)/sqrt(n), A = beta 1_C, B = j + beta Pi_- e_0, k = K e_0:
- K 1_C = 1_C - (m/n) 1 because the symbol is +1 on the subfield units other than 1, and beta m/n = 1/sqrt(n), so K A = A - j; K B = -beta Pi_- e_0 = j - B.
- k_0 = -1/n (the symbol sums to -1), so (Pi_-)_00 = 1/2, (Pi_+)_00 = 1/2 - 1/n, B_0 = 1/sqrt(n) + beta/2 = (r+1)/(2 sqrt(n)) = 1/beta, A_0 = beta.
- B_i = r (1 - n k_i / r)/((r+1) sqrt(n)) on the bulk, and n k_i = Re J(nu, chi) with |J(nu, chi)| = r for the two lifts nu, nu chi of a bulk site, so k_i <= r/n and B >= 0.

[exact] `paley-311-audit-reduction-exact.py`, own field arithmetic for F_(r^2), r = 3, 5, 7, 9, 11, 13, 25, 27, 29, 31, 49, 81, 103 (r = 9, 25, 27, 49, 81 are prime powers), integers and fractions only: symbol even with values +1, -1 off zero; symbol sum -1; the subfield units are the multiples of m and the symbol is +1 on them; the symbol sums to -2 over every nontrivial class mod m, which is equivalent to n k_i = r at every comb site i != 0; P[-a] = (-1)^a P[a] for P[a] = chi(1 - g^a) on Z/(q-1), and the cyclic autocorrelation of P equals q-2, -2, 0 at lag 0, even nonzero lags, odd lags, which is equivalent to |J(nu, chi)|^2 = q for every nu outside {1, chi} and gives |n k_i| <= r for i != 0; the rational identities beta^2 = 2(r-1)/(r+1), beta B_0 = 1 and (1-1/n)/2 - beta^2/4 = (r-2)/(r^2-1). All pass at all thirteen r.

[exact, interval] For r <= 31, Arb enclosures at 256 bits of every n k_i: all in [-r, r]; the ball of r - n k_i contains zero at every comb site and is certified positive elsewhere except at the sites of R2. [b64] Dense K for r <= 31: K A - A + j, K B - j + B, K^2 - I + J, the diagonal entries and ||Pi_+ A||^2 = r - 2 hold to 4e-14.

R2 (audit remark, not an error). B vanishes at more sites than the comb when r = 3 mod 4. The subgroup of order m of the frequencies (h a multiple of d) is the group of squares of norm-one elements, and there chi_q(1 - z) = chi_r(N(1 - z)) = -chi_r(-1): the ordinary symbol is +1 on it when r = 3 mod 4 and -1 when r = 1 mod 4 [proof; exact check E7 at the thirteen r]. Its comb has d = r - 1 points, so m'/sqrt(n) = beta tends to sqrt(2) and it is outside the range m' <= (1-kappa) sqrt(n) of question (b); in (2) its drift coefficient exceeds its injection. Consequences seen in the enclosures for r <= 31, not proved here: n k_i = r at the odd multiples of m when r = 3 mod 4 (outside the comb: r = 7: sites 4, 20; r = 11: 6, 18, 42, 54; r = 27: twelve sites; r = 31: fourteen sites), and n k_i = -r at the odd multiples of m when r = 1 mod 4 (r = 5, 9, 13, 25, 29), with a few further sites of value -r in fixed characteristic (site 20 at r = 9; sites 78, 104, 208, 234 at r = 25). Nothing in the candidate needs B > 0 off the comb, and the cap count in (7) absorbs these O(r) sites. The table rows r = 31, 103 and r = 317, 1009 fall in the two different classes.

### 5. Inequality (3) and the strict signs: supported

[proof]
- Increment: <A-B, x_{t+1} - x_t> = <A, (phi_t - x_t)/2> + <B, (phi_t + x_t)/2> - 2 mu_t, from K(A-B) = A + B - 2j and <j, phi_t> = 2 mu_t.
- The bulk parts are <A, (x_t)_-> >= 0 and <B, (x_t)_+> >= 0. The marked part is beta e^(-z_t) + e^(z_t)/beta = 2 cosh(z_t - log beta), z_t = arsinh(x_t(0)/2).
- 2(1 - mu) = (1 - mu^2) + (1 - mu)^2 and (1) give (3).
- With the mark: <A, x_h> = <A-B, x_h> + beta <Pi_- e_0, x_h> >= ... - beta sqrt(E_h/2), since ||Pi_- e_0||^2 = 1/2. Without the mark: <A - beta e_0, x_h> = <A-B, x_h> - beta <Pi_+ e_0, x_h> on vectors orthogonal to j, and ||Pi_+ e_0||^2 = 1/2 - 1/n <= 1/2.
- E_h/2 - beta sqrt(E_h/2) = (sqrt(E_h/2) - beta/2)^2 - beta^2/4 >= -beta^2/4; V_h >= ||x_1||^2 = (K^2)_00 = 1 - 1/n for h >= 1; (1-1/n)/2 - beta^2/4 = (r-2)/(r^2-1) > 0 for r >= 3 (checked as a rational identity).
- Hence beta times either sum is at least 2 sum_{t<h} (cosh(z_t - log beta) - 1) + (r-2)/(r^2-1) > 0 for every h >= 1 and every odd prime power r, with no hypothesis on the mark. The reversed statement follows by reflection.

R3 (sharpness). (3) is an equality at h = 1 because the two dropped bulk pairings vanish at t = 0; the strict sign comes from the constant (r-2)/(r^2-1), not from (3) being strict.

[b64] Direct runs in both orientations at r = 3, 5, 7, 9, 11, 13, 25, 27, 31 over 200 b steps and at r = 31, 103, 317, 1009 over b steps (`paley-311-audit-reduction-orbit-small.jsonl`, `paley-311-audit-reduction-orbit.jsonl`): the oriented sums with and without the mark are positive at every step; their least values are attained at h = 1 and equal (r-2)/(r-1) and r/(r+1) (for example 0.966667 and 0.968750 at r = 31), which are the exact values from x_1 = k; the margin of (3) is never below -4.5e-16; the final lower bound has margin at least 0.375 with the mark and 0.625 without it.

### 6. Inequality (4) and the Cauchy-Schwarz bound: supported, as a conditional statement

[proof] (sqrt(4+s^2) - s)/2 >= 1 - |s|/2 for all real s; summing (2) over t < b and dropping the nonnegative comb term gives sum over C of u_b >= b - sum |x_t(0)|/2 - (m/sqrt(n)) sum mu_t; removing the mark costs |x_b(0)| <= sqrt(2b). Cauchy-Schwarz on the m - 1 sites of C without the mark gives signed bulk energy at least b^2 (D_b)_+^2/(m-1): this is a lower bound for P_b when eps = +1 and for N_b when eps = -1, and b^2/m is of order sqrt(T) at the square-field sizes. D_b is invariant under reflection. (4) holds for every K of the abstract class with the coherent subgroup, not only for the genuine squares.

What is proved: (4) and the bound b^2 (D_b)_+^2/(m-1), for each field. What is conditional: any positive lower bound on D_b. On squares the sufficient condition limsup b^(-1) sum_{t<b} |x_t(0)| < 2(1 - 1/sqrt(2)) is correct (it uses sum mu_t <= b and m/sqrt(n) -> 1/sqrt(2)) and is not proved; the alternative through (3) is also unproved. The candidate says so. Consistent with the counterexamples: for K = I - J the mark is large and D_b is negative.

[b64] (4) and its energy form hold in every square run. D_b = 0.2924, 0.2982, 0.2978, 0.2927 at r = 31, 103, 317, 1009; the mean of |x_t(0)| over t < b is 0.093, 0.059, 0.036, 0.029 and the mean of mu_t is 0.897, 0.939, 0.964, 0.979, so D_b sits near 1 - 1/sqrt(2) = 0.2929 in these rows. The Cauchy-Schwarz step is nearly tight: the signed comb energy divided by sqrt(T) is 2.091, 2.141, 2.028, 1.948 against the bound 2.063, 2.130, 2.021, 1.946.

### 7. Balance (5), N_b <= sum (W_t)_+, the commutator form, sufficiency of (6): supported

[proof]
- v_{t+1} = (-x_t - H_t)_+/2 on the bulk, and on D_t^- the product v_{t+1}(x_t - H_t) equals (H_t^2 - x_t^2)/2, so W_t = <v_{t+1}, x_t - H_t>.
- x_t - H_t = 2(x_t - x_{t+1}) and <v_{t+1}, x_{t+1}> = -N_{t+1} give W_t = 2 N_{t+1} + 2<v_{t+1}, p_t> - 2<v_{t+1}, v_t>, which is (5). At t = 0, W_0 = 2 N_1 and the movement is N_1.
- Ties: at a site with H_t(i) = -x_t(i) the summand H^2 - x^2 is zero and v_{t+1}(i) = 0, so W_t, (5), (6) and the commutator form do not depend on the convention. The interval script uses the continuous formula, the binary64 script uses clipped vectors, my script uses the strict mask; they agree to rounding.
- Summation: N_h = sum_{t<h} W_t - (losses) <= sum_{t<h} (W_t)_+ for every h, for every real symmetric K with K1 = 0, K^2 = I - J. So (6) implies N_b = o(sqrt(T)) and, by component 1, the credited tail on the primes.
- Commutator: <H, [D,K] phi> = <H, D H> - <K H, D phi> = <H, D H> - <phi, D phi> + <J phi, D phi>, and <H, D H> - <phi, D phi> = 2 W_t because D vanishes at the mark and phi^2 = x^2 on the bulk; the boundary double sum follows from the symmetry of K; <J phi, D phi> >= 0. The mark belongs to the complement. ||H_t||^2 - ||x_t||^2 = 4(1 - mu_t^2).
- Orientation: under K -> -K, H and x change sign, H^2 and x^2 do not, and the mask becomes H_t > -x_t.

[b64] One-step residual of (5) at most 1.8e-14 over all fields, both orientations and up to 200 b steps; both commutator forms against a dense K at most 4.5e-15 for n <= 480; N_h <= sum_{t<h} (W_t)_+ at every prefix of every run.

R4 (clarification). Since N_b <= sum_{t<b} W_t <= sum_{t<b} (W_t)_+, estimate (6) is at least as strong as the target N_b = o(sqrt(T)); it is a reformulation at the same scale and not a reduction to an arithmetic input. The candidate does not claim otherwise ("its necessity is unknown"). The signed sum sum_{t<b} W_t = o(sqrt(T)) is a weaker sufficient input by the same line; the positive parts are what give the prefix maximum used in (7). In the rows the two differ little at primes (0.8523 against 0.8548 at p = 10009) and more at ordinary squares (0.987 against 1.104 at r = 31).

### 8. Bound (7): supported, resting on the cited two-lift moment bound

[proof] Step by step.
- Pairings: <A, x_{t+1} - x_t> = <A, (phi_t - x_t)/2> - mu_t and <B, x_{t+1} - x_t> = mu_t - <B, (phi_t + x_t)/2>; averaging over t < b gives the two displayed identities. [b64] residuals below 4e-15 at r = 31, 103, 317, 1009.
- Errors: <A, x_b> <= beta (|x_b(0)| + sqrt((m-1) P_b)) <= beta (sqrt(2b) + sqrt((m-1) P_b)); |<B, x_b>| = beta |<Pi_- e_0, x_b>| <= beta sqrt(b). Both are at most b s with s = C(b^(-1/2) + sqrt(m P_b)/b), C absolute.
- u = beta U^-_0, v = U^+_0/beta, w = sum over the bulk of B_i U^+_i >= 0. The marked activations are e^(-z_t) and e^(z_t), so u v >= 1 by Cauchy-Schwarz in t. u <= <A, U^-> because A and U^- are nonnegative on the bulk; v + w = <B, U^+>. Then 1 <= (mubar + s)^2, v <= 1 + s, w <= 1 + s - 1/(1+s) <= 2s, using mubar <= 1 from (1).
- Branch s > 1/128: for large r the term C b^(-1/2) is below 1/256, so P_b >= c b^2/m.
- Branch s <= 1/128, eps = 32 s <= 1/4: off the cap B_i >= (r/(r+1)) eps/sqrt(n) >= 3 eps/(4 sqrt(n)); the mass of U^+ off the cap and off the root is at most 4 sqrt(n) w/(3 eps) <= sqrt(n)/12; the total mass of U^+ is mubar sqrt(n) >= (1-s) sqrt(n) because <j, x_t> = 0, and its root is at most beta (1+s); so at least sqrt(n)/2 lies in the cap for large r.
- Cap count: |cap|/n << sqrt(eps) + 1/(r sqrt(eps)) + r^(-2), and eps >= 32 C b^(-1/2) with b of order r^(2/3) makes the last two terms << sqrt(eps).
- Cauchy-Schwarz on the cap and Jensen in time: M^P >= mean over t < b of P_t >= ||U^+ on the bulk||^2 >= n/(4 |cap|) >> s^(-1/2).
- m >= b eventually, so s^2 << m(1 + P_b)/b^2 and (M^P)^4 (1 + P_b) >> b^2/m; with the first branch, (1 + M^P)^4 (1 + P_b) >> b^2/m in both.
- Exponent: P_b <= M^P because the maximum includes t = b, so (1 + M^P)^5 >> b^2/m, and b^2/m is of order T^2/T^(3/2) = sqrt(T); hence M^P >> T^(1/10) for large r.
- Reversed work: N_h[-K] = P_h[K] and N_h[-K] <= sum_{t<h} (W_t[-K])_+ <= sum_{t<b} (W_t[-K])_+ for every h <= b, so the reversed work is at least M^P. No hypothesis on the mark is used.

The cap count and its scope. The count is the Fejer argument of `gpt-review-direct-optimizer-energy-308.md` (section "The moving cap and the quantitative degree estimate") for the same column k and the same set {i != 0 : n k_i / r >= 1 - eps}; it is a static statement about the field and does not depend on how eps arises. R308 states it for q = r^2 with r any odd prime power, and the accepted scope of round 308 reads "for all sufficiently large odd prime powers r". Its input is the two-lift moment bound |mean over nu outside {1, chi} of w_nu^k| <= |k|/r + 4/(q-1), taken from the round-199 transcription of Katz, Theorem 9.6, which is stated for an arbitrary finite field with no restriction on the characteristic. So the count was established for all odd prime powers r, not only for primes, to the extent that the transcription is right: R199 read the statement from a scan, did not audit Katz's proof, and tested the transcription numerically at q = 13, 29, 25, 27. I did not read the primary source.

[b64] My own test of the moment bound at prime-power squares (block `katz`): for r = 9, 25, 27, 49, 81, 121, 125 and the primes 31, 103, all degrees 1 to 12, the largest ratio of the left side to k/r + 4/(q-1) is 0.84 (at r = 81); the phases have modulus one to 9e-16; the cap fractions at eps = 1/4, 1/16, 1/64, 1/256 are below the explicit Fejer bound in every case. This supports the input in fixed characteristic at small size and proves nothing about large r.

[b64] Consistency of (7) itself: M^P = 6.64, 10.27, 13.99, 19.44 and reversed work 7.62, 11.25, 14.95, 20.38 at r = 31, 103, 317, 1009, so the reversed work exceeds M^P in each row; u v = 1.00067, 1.00030, 1.00014, 1.00006.

What (7) does not give, as the candidate states: a lower bound for the endpoint P_b at the scale sqrt(T), or a failure of (6) itself on reversed squares.

### 9. The control answers: accurate

- (6) on ordinary squares: "finite screen supports decay, the little-oh is unproved". Accurate. The four normalized values 1.104, 0.831, 0.594, 0.410 decrease; the unnormalized works are 3.12, 3.53, 3.62, 3.67. Finite evidence only.
- (6) on reversed squares: "finite screen supports failure; failure is forced along any cofinal subsequence with liminf D_b > 0; existence of such a subsequence is unproved". Accurate. R5: the normalized reversed work itself decreases over the four rows (2.695, 2.653, 2.458, 2.279), so the trend of that column alone does not separate a positive limit from slow decay; the support for failure is the conditional chain (4), (5) with the measured D_b near 0.29, which gives reversed N_b/sqrt(T) at least 2.06, 2.13, 2.02, 1.95 in the four rows.
- Stronger benchmark o(T^(1/10)): "unknown on ordinary squares; fails on all sufficiently large reversed squares by (7)". Accurate, with the dependency of component 8. The quoted readings 2.536, 2.641, 2.520, 2.365 and 6.191, 8.430, 10.419, 13.149 are the table values times T^(0.4) and reproduce.
- Primes: 0.855, 0.608, 0.412 and 0.645, 0.463, 0.314 reproduce. They are finite evidence and the candidate labels them so.

R6 (limit of the evidence). The candidate's scripts build the square symbol with a routine that accepts prime r only, so all finite evidence in the report is at prime r; statements for prime powers r rest on the proofs. My exact checks and small orbit checks include r = 9, 25, 27, 49, 81.

R7 (dependency of the replay). The candidate scripts import `coordination/drafts/round-296-square-order-control-check.py` (SHA-256 94c69e8644f3fbd8da2d48f7521c2a111aad1485b136481b204b96a4a7b95e71) and `python/square_control.py` (SHA-256 ce5f906833a054edc4943273c82fc20c7aed2217af7ec69cb327d5be72df3122), both tracked in Git. The mission lists the round-296 control as unreviewed context. My recomputation does not use them and agrees, so the rows do not depend on an error in those routines.

## Replay and independent recomputation

### Replay of the saved scripts

Commands as printed in the candidate report, from the repository root, with OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 and `.venv/bin/python -B` (Python 3.12.11, numpy 2.3.5, scipy 1.16.3, python-flint 0.9.0).

| script | arguments | exit | wall time | comparison with the saved rows |
|---|---|---|---|---|
| `paley-311-one-sided-reduction-balance.py` | square=31 square=103 square=317 square=1009 prime=10009 prime=100049 prime=1032193 | 0 | 36 s | byte-identical (`cmp`), 14 rows |
| `paley-311-one-sided-reduction-interval.py` | 31 103 | 0 | 105 s | byte-identical (`cmp`), 4 rows |

The replays wrote to a scratch directory outside the repository; the saved rows were not touched.

### Independent recomputation

Own code: `paley-311-audit-reduction-field.py` builds F_q from a primitive polynomial found by search (also for prime powers), and `paley-311-audit-reduction-orbit.py` runs the cold orbit with numpy's complex FFT, runs the reversed orbit directly with -s, and evaluates the left side of (6) from the mask formula. Nothing is imported from the candidate's scripts or from the routines they use. All values are binary64.

| field | orientation | (6) left side / sqrt(T), audit | candidate | N_b / sqrt(T), audit | candidate | D_b, audit | candidate |
|---|---|---|---|---|---|---|---|
| r = 31 | ordinary | 1.1037712252198 | 1.1037712252198 | 0.6992441641507 | 0.6992441641507 | 0.2923912352653 | 0.2923912352653 |
| r = 31 | reversed | 2.6947365725239 | 2.6947365725239 | 2.3475632571151 | 2.3475632571151 | 0.2923912352653 | 0.2923912352653 |
| r = 103 | ordinary | 0.8312202353851 | 0.8312202353851 | 0.5736823161739 | 0.5736823161739 | 0.2981941607675 | 0.2981941607675 |
| r = 103 | reversed | 2.6527878731312 | 2.6527878731312 | 2.4216782136818 | 2.4216782136818 | 0.2981941607675 | 0.2981941607675 |
| p = 10009 | ordinary | 0.8548129281515 | 0.8548129281515 | 0.6448245816389 | 0.6448245816389 | not defined | not reported |
| p = 10009 | reversed | 0.8517475737235 | 0.8517475737235 | 0.6426614154990 | 0.6426614154990 | not defined | not reported |

D_b needs a comb, so it has no value at the prime; there the mean of |x_t(0)| over t < b is 0.01372 and the mean of mu_t is 0.96505. I also recomputed the remaining rows r = 317, r = 1009, p = 100049, p = 1032193 in both orientations. Over all 14 rows and the three columns the largest absolute difference from the candidate's saved values is 2.0e-14 (at r = 1009, reversed). The candidate's report table is these rows rounded to three or four decimals, and the rounding is correct. Cross-check with an older independent record: my E_b = 5.46255076 at p = 10009 and 5.64985701 at p = 100049 equal the 4T energies in the table of `gpt-isolated-audit-220.md` Section D.

Interval rows. A dense-matrix Arb recomputation at r = 31 (300 bits, kernel from exact cosines of rational multiples of pi and my own symbol, no DFT; block `arb31`) gives for (6)/sqrt(T) the millionth brackets [1103771, 1103772] ordinary and [2694736, 2694737] reversed, and for N_b/sqrt(T) [699244, 699245] and [2347563, 2347564]: the same brackets as the candidate's row. For r = 103 I rely on the byte-identical replay and on the binary64 agreement (0.831220235 and 2.652787873 lie in the candidate's brackets).

### Audit files

All from the repository root with the environment above; the longest run took under two minutes.

| file | SHA-256 |
|---|---|
| `research/paley-311-audit-reduction-field.py` | 50016b8b3ca3fda9a12b32d7681745444a185b07cd26ae5770cec12986c04c27 |
| `research/paley-311-audit-reduction-exact.py` | 6cb08bf9bd14effd2408df0fd660ad5581d1af4123c9f7cc999c2d35b6bec430 |
| `research/paley-311-audit-reduction-exact.jsonl` | 3bec95d8bc4b72d471d7f6daffd458b056eb30fca49ebac505f32c3a1efb1607 |
| `research/paley-311-audit-reduction-orbit.py` | ea4232b15727a6d9cb36c112a24a8d9d71bf34f4f45d9e9502ba7199adba6525 |
| `research/paley-311-audit-reduction-orbit.jsonl` | a661a27d79bf706122ef1c86bb4e910282d790d459461d03191df069a2ed15fe |
| `research/paley-311-audit-reduction-orbit-small.jsonl` | 5247a16b92a0587c7a7027c371fa1681e825303f8f0bc05c80be784bf88e6ff6 |
| `research/paley-311-audit-reduction-controls.py` | bee17ff6e3de091f699ae4e4ec503ee7dca217d901c3ec85188bc1ff6955c05d |
| `research/paley-311-audit-reduction-controls.jsonl` | fe3f323b0e035c16017213e610f9c3e6734c3e8f95fc68fca6e500bfeea927ff |

~~~sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-311-audit-reduction-exact.py 3 5 7 9 11 13 25 27 29 31 49 81 103 \
  > research/paley-311-audit-reduction-exact.jsonl
.venv/bin/python -B research/paley-311-audit-reduction-orbit.py square=31 square=103 square=317 square=1009 \
  prime=10009 prime=100049 prime=1032193 > research/paley-311-audit-reduction-orbit.jsonl
.venv/bin/python -B research/paley-311-audit-reduction-orbit.py horizon=200 square=3 square=5 square=7 square=9 \
  square=11 square=13 square=25 square=27 square=31 > research/paley-311-audit-reduction-orbit-small.jsonl
.venv/bin/python -B research/paley-311-audit-reduction-controls.py all \
  > research/paley-311-audit-reduction-controls.jsonl
~~~

### Not checked

- The proof of Katz, Theorem 9.6, and the primary source of its statement (component 8).
- The R305 argument that the candidate says (7) localizes; I checked (7) directly.
- The root-sign argument of R219 Section A through the basic plus row; I used a different derivation.
- The definitions of E and U in the round-218 drafts; I used their restatement in R219 Section A and R220 Sections A and E, as the brief directs.
- Anything asymptotic by computation. Every number above is a finite check.

## Verdict

1. Part (a): supported. It is form (a) of Proposition D2 of the round-218 audit, as restated in R220 Section E; units, threshold, mark, error size and exponents check, and the D2 error does not involve E_b.
2. Identities (1), (2) and the reflection with the mark: supported.
3. Counterexamples K = I - J and K = S - J: supported; both meet every hypothesis of question (b), with kappa = 1/4 for r >= 17 and r >= 27 respectively.
4. Square witnesses: supported; exact integer checks pass at r = 3, 5, 7, 9, 11, 13, 25, 27, 29, 31, 49, 81, 103.
5. Inequality (3) and both strict signs for every h >= 1: supported; the constant (r-2)/(r^2-1) is right.
6. Inequality (4) and the Cauchy-Schwarz bound: supported as stated, that is, proved as an inequality in D_b and conditional on a positive lower bound for D_b, which is not proved.
7. Balance (5), N_b <= sum (W_t)_+, commutator form, sufficiency of (6): supported; independent of tie conventions.
8. Bound (7): supported, for all sufficiently large odd prime powers r, given the two-lift moment bound of Katz, Theorem 9.6, as transcribed in round 199 and used in R308; the exponent 1/10 and the passage to the reversed work are right.
9. Control answers: accurate, with the reading R5 of the reversed column.

No component is marked corrected or inconclusive. I found no error and no gap in a displayed equation. The remarks R1 to R7 are clarifications and limits, the most relevant for later use being R4 (estimate (6) is at least as strong as the target it is meant to prove) and R5 and R6 (what the finite rows do and do not show).

Statements I consider established by proof, at the stated generality:

- For primes p = 1 mod 4 tending to infinity, n = (p-1)/2, T = ceil(n^(1/3)), a = floor(sqrt(T)), b = 4T, the ordinary +K cold orbit with unit soft mark: if N_b = o(sqrt(T)), then for every fixed eta > 0 the credited tail sum_i (E_i - U_i - eta)_+^2 is o(sqrt(n)), with the original credit, warm floor 1/(nT) and threshold. One direction only; this was already form (a) of D2.
- For every real symmetric K with K1 = 0 and K^2 = I - J: the -K orbit is the negative of the +K orbit; (1); (5); N_h <= sum_{t<h} (W_t)_+ for every h; the commutator form of W_t. For a circulant K with a coherent subgroup: (2) and (4).
- Question (b) is false as stated: for K = I - J and K = -(I - J) at the square-field sizes the comb sum is at most sqrt(2b) and the bulk energy on the claimed side is zero; for K = S - J the comb sum is at most 2 sqrt(b).
- For the genuine ordinary square operator, q = r^2, r any odd prime power, and every h >= 1: the sum of x_h over the comb and the sum over the comb without the mark are strictly positive, each at least beta^(-1)[2 sum_{t<h} (cosh(z_t - log beta) - 1) + (r-2)/(r^2-1)]; both are strictly negative for the reversed operator.
- For genuine ordinary squares and all sufficiently large odd prime powers r, given Katz 9.6: (1 + M^P)^4 (1 + P_b) >> b^2/m and the reversed positive work is at least M^P >> T^(1/10).

Conditional or finite evidence only:

- A lower bound of order b^2/m for ordinary P_b and reversed N_b at squares: conditional on liminf D_b > 0. Measured D_b is 0.292 to 0.298 at r = 31, 103, 317, 1009 (binary64).
- (6) on ordinary squares: four decreasing normalized values (binary64; outward enclosures at r = 31, 103). Not proved.
- Failure of (6) on reversed squares: conditional on liminf D_b > 0; the reversed column alone decreases slowly over the four rows.
- (6) and N_b/sqrt(T) at the primes 10009, 100049, 1032193: decreasing normalized values (binary64). Not proved.
- The sign of the comb mean with the mark in the abstract class: not decided by the candidate or by this audit.

First remaining estimate: N_b = o(sqrt(T)) for the ordinary cold orbit on all primes p = 1 mod 4, for which the candidate offers the sufficient form (6), sum_{t<4T} (W_t)_+ = o(sqrt(T)). Neither is proved, and (6) is not weaker than the target. Nothing in this audit establishes the first gate, the credited tail, or any prime asymptotic.

