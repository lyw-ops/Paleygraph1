"""Round 196 (call l2-criterion-necessity): markdown tables of the report from the saved JSONL rows.

  .venv/bin/python -B research/paley-196-l2nec-tables.py > research/paley-196-l2nec-tables.md

Reads research/paley-196-l2nec-*.jsonl; missing files are reported and skipped.
"""

import json
from math import log, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAUS = [0.2, 0.05, 0.01, 0.002]


def rows(name):
    path = HERE / f"paley-196-l2nec-{name}.jsonl"
    if not path.exists():
        print(f"\n(missing: {path.name})\n")
        return []
    return [json.loads(line) for line in path.open() if line.strip()]


def slope(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    den = sum((x - mx) ** 2 for x in xs)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den if den else float("nan")


def norms_table(title, data, label="order"):
    print(f"\n### {title}\n")
    orders = []
    for d in data:
        if d[label] not in orders:
            orders.append(d[label])
    taus = [t for t in TAUS if any(d["tau"] == t for d in data)]
    head = "| order | n | " + " | ".join(f"‖A₊‖ τ={t}" for t in taus) + " | " + " | ".join(f"‖A₋‖ τ={t}" for t in taus) + " | max residual | max steps |"
    print(head)
    print("|" + "---|" * (4 + 2 * len(taus)))
    for o in orders:
        sel = {d["tau"]: d for d in data if d[label] == o}
        n = next(iter(sel.values()))["n"]
        plus = " | ".join(f"{sel[t]['norm_A_plus']:.4f}" if t in sel else "–" for t in taus)
        minus = " | ".join(f"{sel[t]['norm_A_minus']:.4f}" if t in sel else "–" for t in taus)
        print(f"| {o} | {n} | {plus} | {minus} | {max(d['residual_l2'] for d in sel.values()):.1e} | {max(d['steps'] for d in sel.values())} |")


def main():
    # ---------- part (iii): primes ----------
    pipe = rows("norms-pipeline")
    ladder = rows("norms-ladder-small") + rows("norms-ladder-5e6a") + rows("norms-ladder-5e6b") + rows("norms-ladder-5e6c") + rows("norms-ladder-1e7a") + rows("norms-ladder-1e7b") + rows("norms-ladder-1e7c")
    ladder.sort(key=lambda d: (d["n"], -d["tau"]))
    norms_table("Pipeline primes (Round 195 rows reproduced)", pipe)
    norms_table("Prime ladder R1", ladder)
    print("\n### Prime ladder: mean over the primes of a rung, and log-log slopes over all ladder primes\n")
    print("| rung (n ≈) | primes | " + " | ".join(f"mean ‖A₊‖ τ={t}" for t in TAUS) + " | " + " | ".join(f"mean ‖A₋‖ τ={t}" for t in TAUS) + " |")
    print("|" + "---|" * (2 + 2 * len(TAUS)))
    rungs = [1e3, 1e4, 1e5, 1e6, 2e6, 5e6, 1e7]
    for N in rungs:
        sel = [d for d in ladder if N <= d["n"] < 1.05 * N]
        if not sel:
            continue
        count = len({d["order"] for d in sel})
        def mean(key, t):
            vals = [d[key] for d in sel if d["tau"] == t]
            return f"{sum(vals) / len(vals):.4f} ({len(vals)})" if vals else "–"
        print(f"| {N:.0e} | {count} | " + " | ".join(mean("norm_A_plus", t) for t in TAUS) + " | " + " | ".join(mean("norm_A_minus", t) for t in TAUS) + " |")
    print()
    for key in ("norm_A_plus", "norm_A_minus"):
        for t in TAUS:
            sel = [d for d in ladder if d["tau"] == t]
            if len(sel) > 2:
                all_slope = slope([log(d["n"]) for d in sel], [log(d[key]) for d in sel])
                big = [d for d in sel if d["n"] >= 9e4]
                big_slope = slope([log(d["n"]) for d in big], [log(d[key]) for d in big]) if len(big) > 2 else float("nan")
                print(f"- {key}, τ = {t}: slope of log norm against log n over {len(sel)} primes = {all_slope:+.5f}; over the {len(big)} primes with n ≥ 10⁵: {big_slope:+.5f}; range over n ≥ 10⁵: [{min(d[key] for d in big):.4f}, {max(d[key] for d in big):.4f}]")

    # ---------- non-square orders and matched primes ----------
    ns = rows("norms-ns")
    norms_table("Non-square orders and their matched primes (R3)", ns)

    # ---------- squares ----------
    sq = rows("norms-squares")
    norms_table("Squares (R4)", sq)
    if sq:
        print("\n### Squares: size of ‖A₊‖₂ against the predictions, and subgroup masses\n")
        print("| r | r mod 4 | τ | ‖A₊‖₂ | ansatz | audit √((r−1)W) | Σf₊ | (r−1)/W | Σ_B f₊ | (r−1)(1−τ)/(1+τ) | ‖A₋‖₂ | Σf₋ | (r+1)/2 | sign on N²∖1 | Σ_{N²} f₋ | Σ_{N²} f₊ |")
        print("|" + "---|" * 16)
        for d in sq:
            r, tau, W = d["p"], d["tau"], d["W"]
            a, b = (1 - tau) / (1 + tau), 2 * tau / (1 + tau)
            ans = sqrt(W * ((r - 2) * a * a + 1 + b * b))
            print(f"| {r} | {r % 4} | {tau} | {d['norm_A_plus']:.4f} | {ans:.4f} | {sqrt((r - 1) * W):.4f} | {d['f_plus_sum']:.3f} | {(r - 1) / W:.3f} | {d['f_plus_mass_on_B']:.3f} | {(r - 1) * a:.3f} | {d['norm_A_minus']:.4f} | {d['f_minus_sum']:.3f} | {(r + 1) / 2:.1f} | {d['sign_on_N2_minus_identity']} | {d['f_minus_mass_on_N2']:.3f} | {d['f_plus_mass_on_N2']:.3f} |")
        for cls in (1, 3):
            for t in TAUS:
                sel = [d for d in sq if d["p"] % 4 == cls and d["tau"] == t]
                if len(sel) > 2:
                    print(f"\n- r ≡ {cls} mod 4, τ = {t}: slope of log ‖A₊‖ against log n = {slope([log(d['n']) for d in sel], [log(d['norm_A_plus']) for d in sel]):+.4f}; of log ‖A₋‖: {slope([log(d['n']) for d in sel], [log(d['norm_A_minus']) for d in sel]):+.5f}")

    # ---------- parity ----------
    for name, title in (("parity-ns", "Parity quantities: non-square orders and matched primes (R3)"),
                        ("parity-ladder", "Parity quantities: prime ladder (R5)"),
                        ("parity-squares", "Parity quantities: squares (R4)"),
                        ("parity-pipeline", "Parity pipeline rows")):
        data = rows(name)
        if not data:
            continue
        print(f"\n### {title}\n")
        print("| order | n | τ | T | H̄_T | marked part | bulk part | z_{T,0} | max_{t≤T} \\|z_{t,0}\\| | √n·H̄_T | √n·z_{T,0} | d₊(T) | d₋(T) | H(v) |")
        print("|" + "---|" * 14)
        for d in data:
            if d.get("kind") != "averaged":
                continue
            rn = sqrt(d["n"])
            print(f"| {d['order']} | {d['n']} | {d['tau']} | {d['T']} | {d['Hbar_T']:+.3e} | {d['Hbar_T_marked']:+.3e} | {d['Hbar_T_bulk']:+.3e} | {d['z_T_0']:+.3e} | {d['max_abs_z_t_0_t_le_T']:.3e} | {rn * d['Hbar_T']:+.3f} | {rn * d['z_T_0']:+.3f} | {d.get('d_plus', float('nan')):.5f} | {d.get('d_minus', float('nan')):.5f} | {d.get('H_v', float('nan')):+.3e} |")
        print(f"\nPicard marks v^(t)_0, t = 1..8 ({name}):\n")
        print("| order | τ | max_{t≤8} \\|v^(t)_0\\| | √n·max | v^(1)_0 … v^(8)_0 |")
        print("|---|---|---|---|---|")
        for d in data:
            if d.get("kind") != "picard_marks":
                continue
            m = max(abs(x) for x in d["v_t_0_t1_to_8"])
            print(f"| {d['order']} | {d['tau']} | {m:.3e} | {sqrt(d['n']) * m:.3f} | " + ", ".join(f"{x:+.2e}" for x in d["v_t_0_t1_to_8"]) + " |")

    # RMS summaries of the parity quantities by class
    par = [d for name in ("parity-ns", "parity-ladder", "parity-squares") for d in rows(name) if d.get("kind") == "averaged"]
    if par:
        print("\n### Parity quantities: root mean square by group (√n-scaled)\n")
        print("| group | orders | τ | T | RMS √n·H̄_T | RMS √n·z_{T,0} | max \\|H̄_T\\| | max_{t≤T}\\|z_{t,0}\\| (max over group) |")
        print("|---|---|---|---|---|---|---|---|")
        def group(d):
            if d["k"] == 2:
                return f"squares r≡{d['p'] % 4} (4), n≥2·10⁵" if d["n"] >= 2e5 else f"squares r≡{d['p'] % 4} (4), n<2·10⁵"
            if d["k"] > 2:
                return "non-square prime powers"
            for lo, hi, lab in ((1e3, 1.1e3, "primes n≈10³"), (1e4, 1.1e4, "primes n≈10⁴"), (1e5, 1.1e5, "primes n≈10⁵"),
                                (7e5, 9.9e5, "matched primes n≈7–9.8·10⁵"), (1e6, 1.1e6, "primes n≈10⁶")):
                if lo <= d["n"] < hi:
                    return lab
            return "other primes"
        groups = {}
        for d in par:
            groups.setdefault((group(d), d["tau"], d["T"]), []).append(d)
        for (g, tau, T), ds in sorted(groups.items()):
            if T not in (8, 128, 512):
                continue
            rmsH = sqrt(sum(d["n"] * d["Hbar_T"] ** 2 for d in ds) / len(ds))
            rmsz = sqrt(sum(d["n"] * d["z_T_0"] ** 2 for d in ds) / len(ds))
            print(f"| {g} | {len(ds)} | {tau} | {T} | {rmsH:.3f} | {rmsz:.3f} | {max(abs(d['Hbar_T']) for d in ds):.3e} | {max(d['max_abs_z_t_0_t_le_T'] for d in ds):.3e} |")

    # ---------- models ----------
    for name, title in (("models", "Counter-models (R6)"), ("models-random", "Degree-matched random even sign arrays (R6)"),
                        ("models-planted", "Planted subgroup in a random array (added after the first results; exploratory)"),
                        ("models-planted-boundary", "Planted subgroup, boundary point c = 1.05 (exploratory)")):
        data = rows(name)
        if not data:
            continue
        print(f"\n### {title}\n")
        print("| model | n | √n | θ₊ | θ₋ | τ | ‖A₊‖₂ | ‖A₋‖₂ | Σf₊ = √(n/W)A₊(0) | θ₊/√n bracket from A₊(0) | max\\|λ_k\\|/√n (k≠0) | #{s=+1} |")
        print("|" + "---|" * 12)
        for d in data:
            if d.get("kind") != "stationary":
                continue
            tp = d.get("theta_plus_exact")
            tm = d.get("theta_minus_exact")
            lp = f" (LP {d['theta_plus_lp']:.3f}/{d['theta_minus_lp']:.3f})" if d.get("theta_plus_lp") else ""
            br = d["theta_plus_over_sqrt_n_bracket"]
            lam = d.get("max_abs_lambda_over_sqrt_n")
            print(f"| {d['model']} | {d['n']} | {d['sqrt_n']:.2f} | {tp if tp is not None else '?'}{lp} | {tm if tm is not None else '?'} | {d['tau']} | {d['norm_A_plus']:.4f} | {d['norm_A_minus']:.4f} | {sqrt(d['n'] / d['W']) * d['A_plus_0']:.3f} | [{br[0]:.4f}, {br[1]:.4f}] | {f'{lam:.2f}' if lam is not None else 'n/a'} | {d.get('count_plus', 'n/a')} |")
        print(f"\nAveraged iteration in the models ({name}), τ = 0.05:\n")
        print("| model | T | H̄_T | marked part | z_{T,0} | d₊(T) | d₋(T) | H(v) |")
        print("|---|---|---|---|---|---|---|---|")
        for d in data:
            if d.get("kind") == "averaged" and d["tau"] == 0.05 and d["T"] in (8, 128, 512):
                print(f"| {d['model']} | {d['T']} | {d['Hbar_T']:+.4f} | {d['Hbar_T_marked']:+.4f} | {d['z_T_0']:+.4f} | {d['d_plus']:.4f} | {d['d_minus']:.4f} | {d['H_v']:+.4f} |")


if __name__ == "__main__":
    main()
