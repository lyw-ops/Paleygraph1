"""Generation 12 replay, part 2: checks of statements added by the R348 audit (finite evidence)."""
import math, itertools, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('rep', __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'paley-348-coordinator-replay.py')); rep = importlib.util.module_from_spec(spec); spec.loader.exec_module(rep)

# (1) q = 25: audit Section 5.2 hand values
n, s, inZ = rep.setup_square(5); rt = 5.0
k = rep.spectrum(n, s, rt); b2 = 1 - k * k; b2[0] = 0
E0 = np.where(b2 <= 1e-9)[0]
w0 = np.linalg.eigvalsh(rep.gram(n, s, E0))
g, dp = rep.gapT(n, s, rt)
print('q=25: |E0|=%d eig(E0 Gram)=%s  audit: 0, (13-sqrt73)/12=%.6f, 4/3, 3/2 (and one more)' % (len(E0), np.round(w0, 6), (13 - math.sqrt(73)) / 12))
print('q=25: gap=%.6f  audit (9-sqrt33)/10=%.6f  |D_+|=%d' % (g, (9 - math.sqrt(33)) / 10, dp))

# (2) audit (A11): n = 2l, every hole with e <= min(2m, d-m) is injective; exhaustive at small p
for p in (29, 53):
    n, s, _ = rep.setup_prime(p); l = n // 2; d = int((s == -1).sum())
    assert rep.is_prime(l) and l % 2 == 1
    dm = (s == -1)
    m = int(sum(1 for i in range(l) if dm[i] and dm[(i + l) % n]))   # pairs {x,-x} in D_-: -1 is the index n/2 = l
    estar = min(2 * m, d - m)
    c = np.fft.fft(dm.astype(float)).real
    for e in (estar, estar + 1):
        if e > d: print('p=%d e=%d exceeds d' % (p, e)); continue
        combos = np.array(list(itertools.combinations(range(n), e)), dtype=np.int64)
        worst = 1.0; cnt0 = 0
        for st in range(0, len(combos), 20000):
            C = combos[st:st + 20000]
            A = c[(C[:, :, None] - C[:, None, :]) % n] / d
            lam = np.linalg.eigvalsh(A)[:, 0]
            worst = min(worst, lam.min()); cnt0 += int((lam < 1e-9).sum())
        print('p=%d l=%d d=%d m=%d e*=%d: e=%d holes=%d min lambda_min=%.3e singular=%d' % (p, l, d, m, estar, e, len(combos), worst, cnt0))
