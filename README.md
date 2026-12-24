# ai-hw-3d-studio

> Hardware-software co-design and verification harness for **`edge-glasses-v1`** and **`desk-hub-v1`**.

## Overview

Every proposed spec edit, thermal assumption, BOM revision, or 3D workstation patch moves through schema validation, SHA-256 manifest checks, coupled physics gates, runtime hysteresis replay, and deterministic CAD/BOM exports before promotion.

## System Architecture

```mermaid
flowchart LR
    subgraph Authoring["Authoring & Rails"]
        UI["3D Workstation UI\nInspectorFlashBridge.ts"] <--> PATCH["Patch Engine & Rollback\npatch_engine.py"]
    end
    subgraph Contracts["Contracts & Evidence"]
        SPEC["Product Envelopes\nspecs/products/*.json"]
        BENCH["Bench CSV & Manifest\nbench-logs/*"]
    end
    subgraph Gates["Verification & Exports"]
        PHYS["Physics Gate\ngate.py"]
        VERIFY["SHA-256 Verifier\nverify_bench_manifest.py"]
        CAD["CAD & BOM Exporters\ncad-pipeline/*.py"]
        TESTS["Tests & Evals\npytest + run_evals.py"]
    end
    subgraph Delivery["Runtime & CI"]
        OS["AI-OS Telemetry Replay\nreplay_telemetry.py"]
        CI["PR Gates Workflow\npr-gates.yml"]
    end
    PATCH --> SPEC
    SPEC --> PHYS & CAD & TESTS
    BENCH --> VERIFY --> PHYS
    PHYS --> OS
    OS -. "throttle / hysteresis" .-> UI
    PATCH -. "rejection flash" .-> UI
    PHYS & VERIFY & CAD & TESTS & OS --> CI
```

## Subsystems

| Layer | Primary Paths | Verification Contract |
|---|---|---|
| **Contracts** | `specs/schemas/`, `specs/products/*.json` | Validates SKU envelopes and workload caps |
| **Physics Gate** | `physics-sim/gate.py` | Checks steady-state junction temp, RF, mass, and BOM |
| **Bench Integrity** | `physics-sim/verify_bench_manifest.py`, `bench-logs/` | Verifies SHA-256 digests and row counts (`PR-042`) |
| **Runtime Replay** | `ai-os-runtime/replay_telemetry.py`, `traces/*.jsonl` | Validates hysteresis transitions and evictions |
| **CAD & BOM** | `cad-pipeline/*.py`, `artifacts/<sku>/` | Emits BOM rollups and STEP clearance artifacts |
| **Patch Rails** | `workstation-3d/evals/patch_engine.py`, `src/ui/*.ts` | Enforces inverse rollback and inspector flashes |
| **Tests & CI** | `tests/conftest.py`, `.github/workflows/pr-gates.yml` | Deterministic `pytest -q` and PR gate checks |

## Prerequisites

- **Runtime:** Python `3.12+` with `jsonschema` and `pytest` (`pip install jsonschema pytest`).
- **Generated artifacts (`artifacts/<product-id>/`):** `temple_artifact.json`, `bom_rollup.csv`, `edge_glasses_temple.step`, and `cad_clearance_report.json`.
