# Research Python archive

`round-NNN/` groups scripts whose filenames carry a round number. [Unnumbered scripts](unnumbered/) have no round label in the filename. For a searchable list, use the [Python catalogue](../../docs/PYTHON.md). For the status of a round, use its [acceptance record](../README.md).

Each archived file has a byte-identical copy at its original `research/<filename>.py` path for direct replay, relative data references and recorded hashes. To launch from a round-folder path, pass it to the shared runner from the repository root.

```sh
python3 scripts/paley.py list --round 220
.venv/bin/python -B scripts/paley.py run research/rounds/round-220/paley-220-pair-spread-census-lp.py --test 1213
```

The [replay guide](../../docs/REPLAY.md) has setup instructions and the original command form. `python3 scripts/paley.py index --check` checks that each archived source still matches its replay copy.
