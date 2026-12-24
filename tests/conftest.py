import sys
from pathlib import Path

def pytest_configure(config):
    root = Path(__file__).resolve().parents[1]
    for rel in ("physics-sim", "workstation-3d/evals", "cad-pipeline", "ai-os-runtime"):
        p = str(root / rel)
        if p not in sys.path:
            sys.path.insert(0, p)
