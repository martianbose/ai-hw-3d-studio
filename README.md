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
    subgraph Authoring["Authoring & Rails"]
        UI["3D UI Flash Bridge\nInspectorFlashBridge.ts"] <--> PATCH["Patch Engine & Rollback\npatch_engine.py"]
    end
    subgraph Contracts["Contracts & Evidence"]
        SPEC["Product Specs & Schemas\nspecs/products/*.json"]
        BENCH["Bench Logs & Manifest\nbench-logs/*.csv + manifest.json"]
    end
    subgraph Verification["Gates & Exports"]
        PHYS["Physics Gate\nphysics-sim/gate.py"]
        VERIFY["SHA-256 Verifier\nverify_bench_manifest.py"]
        CAD["CAD & BOM Exporters\ncad-pipeline/*.py"]
        TESTS["Evals & Tests\nrun_evals.py + pytest"]
    end
    subgraph Runtime["Target Runtime & CI"]
        OS["AI-OS Replay\nreplay_telemetry.py"]
        CI["PR Gates CI\npr-gates.yml"]
    end
    PATCH --> SPEC
    SPEC --> PHYS & CAD & TESTS
    BENCH --> VERIFY --> PHYS
    PHYS --> OS
    OS -.-> UI
    PHYS & VERIFY & CAD & TESTS & OS --> CI
```

## Prerequisites

- **Runtime:** Python `3.12+` with `jsonschema` and `pytest` (`pip install jsonschema pytest`).
- **Generated artifacts (`artifacts/<product-id>/`):** `temple_artifact.json`, `bom_rollup.csv`, `edge_glasses_temple.step`, and `cad_clearance_report.json` produced by `cad-pipeline/export_temple_bom.py` and `cad-pipeline/export_step_and_check.py`.
