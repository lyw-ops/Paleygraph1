"""Round 197 audit: acceptance records that carry research/iteration-parity.md.

Independent recount (does not import research/paley-197-parity-records.py).
For every research/*acceptance*.json and *.jsonl: where the draft's path
occurs (which top-level field, as a key or inside text), the hash stored
next to it, and which of a fixed list of phrases occur in the record's text
outside its hash maps.  Read-only.  Prints JSON lines and a summary.

    .venv/bin/python -B research/paley-197-audit-records.py > research/paley-197-audit-records.jsonl
"""

import glob
import hashlib
import json
import re

DRAFT = "research/iteration-parity.md"
PHRASES = [
    "fixed-depth", "fixed depth", "marked cancellation", "marked window", "marked-window",
    "parity", "odd-word", "odd word", "inertia", "punctual", "log-star", "growing depth",
    "growing-depth", "iteration-parity", "vanishing-floor-38", "parallel-depth-window-30",
    "uniform-fixed-depth", "signed-drift", "averaged-mark-35", "critical-shell-44",
    "square-order-control",
]


def strip_hash_maps(node):
    """Text of the record with every {path: 64-hex} map removed."""
    if isinstance(node, dict):
        values = list(node.values())
        if values and all(isinstance(v, str) and re.fullmatch(r"[0-9a-f]{64}", v) for v in values):
            return ""
        return " ".join(str(k) + " " + strip_hash_maps(v) for k, v in node.items())
    if isinstance(node, list):
        return " ".join(strip_hash_maps(v) for v in node)
    return str(node)


def occurrences(node, path, out):
    if isinstance(node, dict):
        for key, value in node.items():
            if DRAFT in str(key):
                out.append(("key", "/".join(path), value if isinstance(value, str) else None))
            occurrences(value, path + [str(key)], out)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            occurrences(value, path + [str(i)], out)
    elif isinstance(node, str) and "iteration-parity" in node:
        out.append(("text", "/".join(path), None))


def round_number(name):
    m = re.search(r"round-(\d+)-acceptance", name)
    if m:
        return int(m.group(1))
    m = re.search(r"-(\d+)-acceptance", name)
    return int(m.group(1)) if m else None


def main():
    with open(DRAFT, "rb") as handle:
        current = hashlib.sha256(handle.read()).hexdigest()
    json_files = sorted(glob.glob("research/*acceptance*.json"))
    jsonl_files = sorted(glob.glob("research/*acceptance*.jsonl"))
    naming, summary = [], {"key_only_in_inherited_map": 0, "other_field": 0, "text_mentions": 0,
                           "hash_is_current": 0, "own_proof_file": 0}
    for name in json_files:
        with open(name, encoding="utf-8") as handle:
            text = handle.read()
        if "iteration-parity" not in text:
            continue
        data = json.loads(text)
        occ = []
        occurrences(data, [], occ)
        fields = sorted({o[1].split("/")[0] for o in occ})
        hashes = sorted({o[2] for o in occ if o[2]})
        own = [o[1] for o in occ if o[0] == "key" and re.search(r"proof_and_code|proof_sha|accepted|own", o[1]) and "inherited" not in o[1]]
        body = strip_hash_maps(data).lower()
        found = [ph for ph in PHRASES if ph in body]
        row = {
            "record": name, "round": round_number(name), "fields": fields,
            "as_key": sorted({o[1] for o in occ if o[0] == "key"}),
            "as_text": sorted({o[1] for o in occ if o[0] == "text"}),
            "stored_hashes": hashes, "hash_is_current": hashes == [current] or (not hashes and current in text),
            "own_proof_file_paths": own, "phrases_outside_hash_maps": found,
        }
        naming.append(row)
        if fields == ["inherited_proof_dependency_sha256"]:
            summary["key_only_in_inherited_map"] += 1
        else:
            summary["other_field"] += 1
        if row["as_text"]:
            summary["text_mentions"] += 1
        if row["hash_is_current"]:
            summary["hash_is_current"] += 1
        if own:
            summary["own_proof_file"] += 1
        print(json.dumps(row))
    # records that do not name the draft but name a note that rests on it
    indirect = []
    carriers = ["vanishing-floor-38", "parallel-depth-window-30", "uniform-fixed-depth", "signed-drift",
                "averaged-mark-35", "critical-shell-44", "square-order-control"]
    named = {row["record"] for row in naming}
    for name in json_files:
        if name in named:
            continue
        with open(name, encoding="utf-8") as handle:
            text = handle.read()
        hit = [c for c in carriers if c in text]
        if hit:
            indirect.append({"record": name, "round": round_number(name), "names": hit})
    jsonl_hits = []
    for name in jsonl_files:
        with open(name, encoding="utf-8") as handle:
            if "iteration-parity" in handle.read():
                jsonl_hits.append(name)
    rounds = sorted(r["round"] for r in naming if r["round"] is not None)
    print(json.dumps({
        "summary": True, "draft_sha256": current,
        "acceptance_json_files": len(json_files), "acceptance_jsonl_files": len(jsonl_files),
        "records_naming_the_draft": len(naming), **summary,
        "rounds_naming": rounds,
        "records_naming_up_to_round_195": sum(1 for r in naming if r["round"] is not None and r["round"] <= 195),
        "jsonl_files_naming_the_draft": jsonl_hits,
        "records_not_naming_the_draft_but_naming_a_dependent_note": indirect,
    }))


if __name__ == "__main__":
    main()
