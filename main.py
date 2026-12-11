import os
from pathlib import Path


ENTRY = "Shipped the parser fix, am tracing a flaky test, and it vanishes so reliably I have started calling that a feature."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
