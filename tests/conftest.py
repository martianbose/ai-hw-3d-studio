import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for rel in ("physics-sim", "workstation-3d/evals", "cad-pipeline", "ai-os-runtime"):
    p = str(ROOT / rel)
    if p not in sys.path:
        sys.path.insert(0, p)
