from pathlib import Path
import runpy

module = runpy.run_path(str(Path(__file__).with_name("scan.py")))
for low, high in ((6000, 10000), (10000, 20000), (20000, 35000)):
    values = [p for p in range(low + 1, high, 4) if module["prime"](p)]
    for k in range(32):
        module["evaluate"]("prime", values[k * len(values) // 32])
