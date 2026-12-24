# ai-hw-3d-studio

Hardware-software co-design repository for **edge-glasses-v1** and **desk-hub-v1**, binding JSON Schema product envelopes to coupled thermal/power gates, SHA-256 bench manifests, AI-OS hysteresis replay, CAD/BOM exporters, and a rollback-safe 3D workstation.

## Architecture

- **Specs & Schemas (`specs/`):** Enforces thermal, mass, RF, BOM, and workload contracts for `edge-glasses-v1` and `desk-hub-v1`.
- **Physics & Manifest Gates (`physics-sim/`, `bench-logs/`):** Runs `gate.py` checks and verifies SHA-256 bench telemetry manifests (e.g., `PR-042`).
- **AI-OS Runtime (`ai-os-runtime/`):** Replays hysteresis and throttling traces via `replay_telemetry.py`.
- **CAD & BOM Pipeline (`cad-pipeline/`):** Exports BOM rollups and STEP clearance reports.
- **Workstation & Patch Rails (`workstation-3d/`):** Validates edits with inverse rollback in `patch_engine.py` and drives `InspectorFlashBridge.ts`.
- **Verification & CI (`tests/`, `.github/workflows/pr-gates.yml`):** Uses `tests/conftest.py` and `pytest -q` alongside gate scripts on pull requests.
