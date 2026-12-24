# ai-hw-3d-studio

> Hardware-software co-design and verification harness for **edge-glasses-v1** and **desk-hub-v1**, binding JSON Schema envelopes to physics gates, SHA-256 bench manifests, runtime replay, CAD/BOM exports, and rollback-safe 3D workstation rails.

## Subsystems

- **Contracts (`specs/`):** SKU envelopes for thermal, mass, RF, BOM, and workload budgets.
- **Physics & Manifests (`physics-sim/`, `bench-logs/`):** `gate.py` checks and `PR-042` SHA-256 manifest verification.
- **Runtime Replay (`ai-os-runtime/`):** Hysteresis and throttle-release trace checks via `replay_telemetry.py`.
- **CAD & BOM (`cad-pipeline/`):** Deterministic BOM rollups and STEP clearance artifacts.
- **Workstation Rails (`workstation-3d/`):** Guardrailed edits, inverse rollback, and `InspectorFlashBridge.ts`.
- **Tests & CI (`tests/`, `.github/workflows/pr-gates.yml`):** `tests/conftest.py` path setup, `pytest -q`, and PR gates.

## Architecture

```mermaid
flowchart LR
    UI[3D UI Flash Bridge] <--> PATCH[Patch Engine & Rollback]
    PATCH --> SPEC[Specs & Schemas]
    SPEC --> PHYS[Physics Gate]
    BENCH[Bench CSV + Manifest] --> VERIFY[SHA-256 Verifier] --> PHYS
    SPEC --> CAD[CAD / BOM Exporters]
    PHYS --> OS[AI-OS Replay]
    OS -.-> UI
    PHYS & VERIFY & CAD & OS --> CI[PR Gates CI]
```
