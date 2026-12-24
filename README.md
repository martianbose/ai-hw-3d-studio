# ai-hw-3d-studio

Hardware-software co-design repository and verification harness for **edge-glasses-v1** and **desk-hub-v1**, binding JSON Schema product envelopes to coupled thermal/power gates, SHA-256 bench manifests, AI-OS hysteresis replay, deterministic CAD/BOM exporters, and a rollback-safe 3D workstation.

## Architecture

```mermaid
flowchart LR
    UI[3D Workstation & Flash Bridge] <--> PATCH[Patch Engine & Rollback]
    PATCH --> SPEC[Product Specs & Schemas]
    SPEC --> PHYS[Physics Gate]
    BENCH[Bench CSV + Manifest] --> VERIFY[SHA-256 Verifier] --> PHYS
    SPEC --> CAD[CAD & BOM Exporters]
    PHYS --> OS[AI-OS Telemetry Replay]
    OS -.-> UI
    PHYS & VERIFY & CAD & OS --> CI[PR Gates CI]
```

## Subsystems

- **Contracts (`specs/`):** Schema-backed envelopes for `edge-glasses-v1` and `desk-hub-v1`.
- **Physics & Manifests (`physics-sim/`, `bench-logs/`):** Steady-state gate checks and `PR-042` SHA-256 verification.
- **Runtime Replay (`ai-os-runtime/`):** Hysteresis and throttle-release trace validation.
- **CAD & BOM (`cad-pipeline/`):** Deterministic BOM rollups and STEP clearance exports.
- **Workstation Rails (`workstation-3d/`):** Guardrailed edits, inverse rollback, and inspector flash bridges.
- **Tests & CI (`tests/`, `.github/workflows/pr-gates.yml`):** `tests/conftest.py` path setup, `pytest -q`, and PR gates.
