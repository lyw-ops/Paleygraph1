"""Replay the finite R300 screen from the repository root with .venv/bin/python -B."""
import os
from pathlib import Path
from runpy import run_path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"
DRAFT = ROOT / "coordination/drafts"
for name in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np


def check_parity(symbol, unit):
    """Test the reversed real inverse transform on a single negative Fourier mode."""
    n = len(symbol)
    sites = np.arange(n, dtype=np.int64)
    phases = (unit * sites) % n
    wave = np.exp((2j * np.pi / n) * phases)
    parity = 1 - 2 * (sites % 2)
    witness = parity * wave.real
    image = np.fft.irfft(symbol[:n//2 + 1] * np.fft.rfft(witness), n=n)
    np.testing.assert_allclose(image, -witness, atol=2e-14, rtol=0)
    for c in (0, 1):
        inside = sites % 2 == c
        moment = np.sum(witness[inside] * wave[inside]) / n
        assert abs(moment - (-1)**c / 4) < 1e-14


def main():
    checker = RESEARCH / "paley-287-signed-high-component-crossings-check.py"
    archive = RESEARCH / "paley-287-signed-high-component-crossings-interval.jsonl"
    replay = subprocess.check_output([sys.executable, "-B", str(checker)], cwd=ROOT,
                                     env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    assert replay == archive.read_bytes() and len(replay.splitlines()) == 8
    print("R287 eight interval rows match byte for byte.", flush=True)

    receiver = run_path(str(RESEARCH / "paley-299-general-receiver-gap.py"))
    receiver["verify_inputs"]()
    transfer = run_path(str(DRAFT / "round-296-square-control-transfer-audit-check.py"))
    control = transfer["CONTROL"]
    for p, r in receiver["SCALES"]:
        for kind, base, side in (("prime", p, 1), ("square", r, -1),
                                 ("prime", p, -1), ("square", r, 1)):
            symbol, apply, _, sites, displacement = receiver["run_cell"](control, kind, base, side)
            if side == -1 and kind == "square":
                unit, length = transfer["check_reverse_sign"](-symbol)
                check_parity(symbol, unit)
                print(f"  reversed square unit={unit} run={length} parity moments/n=+1/4,-1/4")
            if (kind, side) in (("prime", 1), ("square", -1)):
                print(f"  R272 normalized activity={transfer['activity'](symbol):.9f}")
            f = sites * displacement
            exterior = displacement - f
            image = apply(f)
            mass = f @ f
            exterior_work = -(image @ exterior)
            bound = np.linalg.norm(image[~sites]) * np.linalg.norm(exterior)
            constant_mass = f.sum()**2 / len(f)
            assert abs(exterior_work) <= bound + 1e-12 * mass
            assert abs(exterior_work - (f @ (f + image) - f @ (displacement + apply(displacement)))) < 1e-10 * mass
            print(f"  (work-Jmass)/F^2={(exterior_work-constant_mass)/mass:.7f}"
                  f"  (bound-Jmass)/F^2={(bound-constant_mass)/mass:.7f}", flush=True)


if __name__ == "__main__":
    main()
