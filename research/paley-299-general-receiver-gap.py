"""R299. Run from the repository root with .venv/bin/python -B."""
import argparse
from hashlib import sha256
import json
from math import isqrt, log, sqrt
import os
from pathlib import Path
import re
from runpy import run_path

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from scipy.fft import irfft, rfft
from scipy.linalg import eigvalsh

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "coordination/drafts"
ENGINE = DRAFT / "round-296-square-order-control-check.py"
SCALES = ((10009, 103), (100049, 317), (1032193, 1009))
ETA = 1 / 200


def verify_inputs():
    mission = ROOT / "coordination/missions/round-299/general-receiver-positive-sector-gap.md"
    brief = mission.with_suffix(".brief.md")
    pins = re.findall(r"^- ([\w./-]+) \(SHA-256 ([0-9a-f]{64})\)", mission.read_text(), re.M)
    pins += [
        ("coordination/round-298.json", "8c53cb969dacc13a3e7e179ebf7eb1cbea8a74290974910926acfa54b2467bf0"),
        ("coordination/checkpoints/round-298-general-receiver-reassessment.md", "fa766f66f486b81ee7f4cbc9e7b2ec54dbc4d3260882f5b4a067cfd43883caf9"),
        ("coordination/drafts/round-296-convergence-rules.md", "fb5d13ba9ad1382dee1a05c1fbf4f32a609e3fe3d300e32568dcf8ed7ae99f68"),
        (ENGINE, "94c69e8644f3fbd8da2d48f7521c2a111aad1485b136481b204b96a4a7b95e71"),
        ("coordination/drafts/round-296-square-order-control.md", "8401e4b04d63a90527679da8ad3f7670b75ff337f6b4ef3abfdc231cff10c669"),
        ("coordination/drafts/round-296-square-control-transfer-audit.md", "39c3639d148af446b06abd67f44c094ddf7b311b3f7cc6277cc80938e87e5bce"),
        ("research/paley-297-independent-affine-coset-review-receiver.py", "c386453f8ff6086b7acef27c8a8b1843f7a19d623a92c351d199ec3299547a6f"),
        ("coordination/drafts/round-296-affine-overlap-progression-gap-check.py", "59e460b1a95870ffd38b82622f9766a4990e75c36df166fa4f8a4309635a3917"),
        (mission, "8bc5a9847e4ce0c2cc52bd1b1aec9d3c34f6ba16b3c78c72832f798456f7fe1b"),
        (brief, "3c2ddb97c7068999b1236ecbc55dfa2dad4b9257d943fc80b03425ecc4f19a70"),
    ]
    pins.extend([
        ("research/paley-296-physical-sender-squared-receiver-mass-orbit.py", "544df72c14a058246974dc62ac199e51f0ceee7c0940473fef88726091d607ca"),
        ("coordination/drafts/round-296-square-order-control.jsonl", "c7a60cdf78d2071002fe9ae9d01687194e02eaf9e300382e3e06690903976dde"),
        ("python/square_control.py", "ce5f906833a054edc4943273c82fc20c7aed2217af7ec69cb327d5be72df3122"),
        ("python/smoothing.py", "39c7a64f2473e3c25d6b06f1e14bb154da4913b451fd9413d64137a26e7e12bb"),
        ("python/theta.py", "95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2"),
    ])
    assert len(pins) == 22
    for path, digest in pins:
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest, path


def gap(row, symbol):
    """Twice positive spectral mass divided by the full counting mass."""
    n = len(row)
    coeff = rfft(row)
    power = abs(coeff) ** 2
    power[1:-1] *= 2  # n is even
    pos = symbol[:len(power)] == 1
    total = power.sum()
    return (2 * power[pos].sum() / total, power[0] / total)


def run_cell(control, kind, base, side):
    symbol = side * control[f"{kind}_symbol"](base)
    n = len(symbol)
    T = control["window"](n)
    a, b, N = isqrt(T), 4*T, T**0.25
    def K(x):
        return irfft(symbol[:n//2+1] * rfft(x), n=n)

    last, prefix, A, A0, occupation, _, _, visited, _ = control["endpoints"](
        n, T, a, b, int(a/log(T+2)), int(T**0.15), K)
    g = np.maximum(-last - abs(prefix) - occupation - ETA*(b-a)/sqrt(n), 0)
    g[0] = 0
    sites = g > 0
    U = A-A0
    row = U*sites
    label = f"{kind} {base} {side:+d}"
    E = (last @ last) / sqrt(T)
    h = np.linalg.norm(g)/N
    archived = [json.loads(line) for line in (DRAFT / "round-296-square-order-control.jsonl").read_text().splitlines()]
    saved, = [r for r in archived if (r["kind"],r["base"],r["side"]) == (kind,base,side)]
    assert int(sites.sum()) == saved["receivers"]
    assert int(visited[sites].sum()) == saved.get("cold_positive_visits_on_S", 0)
    assert abs(h-saved["H_over_N"]) < 1e-11 and abs(E-saved["energy_over_sqrt_T"]) < 1e-11
    print(f"{label} T={T} E={E:.8f} H={h:.9f} m={sites.sum()} visited={visited[sites].sum()}", end=" ")
    if not sites.any():
        print("empty", flush=True)
        return
    assert np.all(U[sites] >= g[sites]-1e-14)
    z, mean = gap(row, symbol)
    delta = 1 + (row @ K(row)) / (row @ row)
    assert abs(z+mean-delta) < 1e-12
    print(f"F={np.linalg.norm(row)/N:.8f} delta={delta:.9f} J={mean:.9f} "
          f"gap={z:.9f} margin={z-0.25:+.9f}", flush=True)
    norm2 = row @ row
    minority = min(row[::2] @ row[::2], row[1::2] @ row[1::2])/norm2
    pushed = np.zeros(n)
    np.add.at(pushed, (2*np.flatnonzero(sites)) % n, row[sites])
    affine_return = irfft(rfft(pushed)*rfft(row).conj(), n=n).max()/norm2
    rhs = max(0, affine_return-sqrt(2*minority))**2/8
    print(f"  R297 max-return={affine_return:.9f} minority={minority:.9f} "
          f"ordinary-expression={rhs:.9f}", flush=True)
    return symbol, K, T, sites, U


def restricted_matrix(symbol, sites):
    n = len(symbol)
    k = irfft(symbol[:n//2+1], n=n)
    idx = np.flatnonzero(sites)
    return np.eye(len(idx)) + k[(idx[:, None]-idx) % n] - 1/n


def subset_readings(symbol, sites, U, T):
    block = restricted_matrix(symbol, sites)
    bottom = eigvalsh(block, subset_by_index=[0, 0])[0]
    f = U[sites]
    depth_order = np.argsort(-f, kind="stable")
    # Scan nested true subsets, deepest first, breaking ties by physical index.
    w = f[depth_order]
    ordered = block[np.ix_(depth_order, depth_order)]
    numer = np.cumsum(2*w*(np.tril(ordered, -1) @ w) + w*w*np.diag(ordered))
    denom = np.cumsum(w*w)
    ratios = numer/denom
    print(f"  compression={bottom:.9f} deepest-chain-min={ratios.min():.9f} "
          f"at={ratios.argmin()+1} half={ratios[(len(f)-1)//2]:.9f} "
          f"half-norm/N={sqrt(denom[(len(f)-1)//2])/T**0.25:.8f}", flush=True)


def time_prefix(control, kind, base, symbol, K, T, terminal, U):
    n = len(symbol)
    a, b = isqrt(T), 4*T
    cold = np.zeros(n)
    warm = cold.copy()
    floor = np.full(n, 1/(n*T))
    floor[0] = 1
    scale = 2*np.sqrt(floor)
    occ = cold.copy()
    fixed_block = restricted_matrix(symbol, terminal)
    records = []
    for t in range(b+1):
        C, A = control["R296"]["cold_factors"](cold)
        if t == a:
            depth_a = A.copy()
            prefix = cold.copy()
        if t > a:
            delta = A-depth_a
            fixed = delta[terminal]
            norm2 = fixed @ fixed
            zfixed = (fixed @ (fixed_block @ fixed))/norm2 if norm2 else float("nan")
            raw = np.maximum(-cold-abs(prefix)-occ-ETA*(t-a)/sqrt(n), 0)
            raw[0] = 0
            moving = raw > 0
            f = delta*moving
            zlive, constant = gap(f,symbol) if moving.any() else (float("nan"), float("nan"))
            comb = None
            if kind == "square" and moving.any():
                # Projection onto all subfield frequencies, including the zero mode.
                means = f.reshape(-1,base-1).mean(axis=0)
                comb = (n//(base-1))*(means@means)/(f@f)
            records.append((t-a, zfixed, zlive, comb, int(moving.sum()),
                            np.linalg.norm(f)/T**0.25, constant))
            if t == b:
                assert np.array_equal(terminal, moving)
                assert np.allclose(delta, U, atol=2e-13, rtol=2e-13)
                assert abs(zlive-zfixed) < 2e-12
                break
        hyp = np.hypot(warm, scale)
        if t > a:
            occ += control["R296"]["warm_positive"](warm, hyp, floor)
        cold = (cold+K(C+A))/2
        warm = (warm+K(hyp))/2
    # Print first values and all changes of threshold regime (including empty).
    def regime(value):
        if not np.isfinite(value):
            return "empty"
        return "above" if value >= 0.25 else "below"
    def changes(column):
        runs = []
        for rec in records:
            key = regime(rec[column])
            if not runs or runs[-1][1] != key:
                runs.append((rec[0],key))
        return runs
    print(f"  first(a+1) fixed={records[0][1]:.9f} live={records[0][2]:.9f} "
          f"live-m={records[0][4]} live-F/N={records[0][5]:.7f} "
          f"regimes(k=t-a) fixed={changes(1)} live={changes(2)}", flush=True)
    live_changes = changes(2)
    for k, fixed, live, comb, m, fn, constant in records:
        if comb is not None and (k in (1,b-a) or
                (k,"below") in live_changes or (k+1,"below") in live_changes):
            print(f"  k={k} live-gap={live:.9f} live-m={m} live-F/N={fn:.8f} "
                  f"subfield-including-zero={comb:.9f} constant={constant:.9f} "
                  f"nonconstant-subfield={comb-constant:.9f}", flush=True)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scales", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--terminal-only", action="store_true")
    args = parser.parse_args()
    verify_inputs()
    control = run_path(str(ENGINE))
    for p, r in SCALES[:args.scales]:
        series = []
        for kind, base, side in (("prime", p, 1), ("square", r, -1),
                                 ("prime", p, -1), ("square", r, 1)):
            cell = run_cell(control, kind, base, side)
            if cell is not None and not args.terminal_only:
                symbol, K, T, sites, U = cell
                subset_readings(symbol, sites, U, T)
                series.append(time_prefix(control, kind, base, symbol, K, T, sites, U))
        if len(series) == 4:
            for col, name in ((1, "frozen S"), (2, "live S")):
                for rows in zip(*series):
                    values = np.array([row[col] for row in rows])
                    if values[1] < 0.25 and np.all(values[[0,2,3]] >= 0.25):
                        print(f"  {name} first joint split k={rows[0][0]} gaps={values}", flush=True)
                        break
                else:
                    print(f"  {name} no joint split", flush=True)


if __name__ == "__main__":
    main()
