#!/usr/bin/env python3
"""Round 194 obstruction inventory helper (read-only on the archive).

Dumps `proof_scope` and `failed_paths_and_open_bounds` of every
research/*acceptance*.json into two plain-text listings, ordered by round.
Writes only research/paley-194-inventory-*.txt.
"""
import glob, json, os

ROOT = os.path.dirname(os.path.abspath(__file__))

def flat(x, ind=0):
    pad = "  " * ind
    if isinstance(x, dict):
        out = []
        for k, v in x.items():
            if isinstance(v, (dict, list)):
                out.append(f"{pad}{k}:")
                out.extend(flat(v, ind + 1))
            else:
                out.append(f"{pad}{k}: {v}")
        return out
    if isinstance(x, list):
        out = []
        for i, v in enumerate(x):
            if isinstance(v, (dict, list)):
                out.append(f"{pad}[{i}]")
                out.extend(flat(v, ind + 1))
            else:
                out.append(f"{pad}- {v}")
        return out
    return [f"{pad}{x}"]

recs = []
for f in glob.glob(os.path.join(ROOT, "*acceptance*.json")):
    try:
        d = json.load(open(f))
    except Exception as e:  # report, do not guess
        recs.append((10**9, os.path.basename(f), None, str(e)))
        continue
    r = d.get("round")
    try:
        key = float(r)
    except Exception:
        key = 10**8
    recs.append((key, os.path.basename(f), d, None))
recs.sort(key=lambda t: (t[0], t[1]))

for field, name in (("failed_paths_and_open_bounds", "failed-paths"), ("proof_scope", "proof-scope")):
    lines = []
    missing = []
    for key, fn, d, err in recs:
        if d is None:
            lines.append(f"=== {fn} :: UNREADABLE {err}")
            continue
        if field not in d:
            missing.append(f"{fn} (round {d.get('round')})")
            continue
        lines.append(f"=== round {d.get('round')} :: research/{fn} :: {field}")
        lines.extend(flat(d[field], 1))
        lines.append("")
    lines.append("=== records WITHOUT this field")
    lines.extend("  " + m for m in missing)
    with open(os.path.join(ROOT, f"paley-194-inventory-{name}.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(name, len(recs), "records;", len(missing), "without field")
