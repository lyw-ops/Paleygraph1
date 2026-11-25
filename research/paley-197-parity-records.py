"""List the acceptance records that name research/iteration-parity.md.

Read-only bookkeeping for the Round 197 review of the fixed-depth draft.
For each research/*acceptance*.json that contains the string
"iteration-parity", print the JSON key paths at which it occurs, the hash
recorded next to it (if any) and a short excerpt, as JSON lines.

Run from the repository root:

    .venv/bin/python -B research/paley-197-parity-records.py \
        > research/paley-197-parity-records.jsonl
"""

import glob
import hashlib
import json
import sys

NEEDLE = "iteration-parity"
DRAFT = "research/iteration-parity.md"


def walk(node, path, hits):
    if isinstance(node, dict):
        for key, value in node.items():
            here = path + [str(key)]
            if NEEDLE in str(key):
                excerpt = value if isinstance(value, str) else json.dumps(value)[:160]
                hits.append({"path": "/".join(here), "as": "key", "excerpt": excerpt[:160]})
            walk(value, here, hits)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            walk(value, path + [str(index)], hits)
    elif isinstance(node, str) and NEEDLE in node:
        at = node.find(NEEDLE)
        hits.append({
            "path": "/".join(path),
            "as": "value",
            "excerpt": node[max(0, at - 110):at + 130],
        })


def main():
    with open(DRAFT, "rb") as handle:
        current = hashlib.sha256(handle.read()).hexdigest()
    total = 0
    for name in sorted(glob.glob("research/*acceptance*.json")):
        with open(name, encoding="utf-8") as handle:
            text = handle.read()
        if NEEDLE not in text:
            continue
        total += 1
        hits = []
        walk(json.loads(text), [], hits)
        top = sorted({hit["path"].split("/")[0] for hit in hits})
        print(json.dumps({
            "record": name,
            "top_level_fields": top,
            "hash_matches_current_draft": current in text,
            "hits": hits,
        }, ensure_ascii=False))
    print(json.dumps({"records_naming_the_draft": total, "draft_sha256": current}))


if __name__ == "__main__":
    sys.exit(main())
