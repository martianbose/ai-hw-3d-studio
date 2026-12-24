# ai-hw-3d-studio

> Hardware-software co-design and verification harness for **edge-glasses-v1** and **desk-hub-v1**, binding JSON Schema envelopes to coupled physics gates, SHA-256 bench manifests, runtime hysteresis replay, deterministic CAD/BOM exports, and rollback-safe 3D workstation rails.

## System Architecture

```mermaid
flowchart LR
    subgraph Authoring["Authoring & Rails"]
        UI["3D Workstation UI\nInspectorFlashBridge.ts"] <--> PATCH["Patch Engine & Rollback\npatch_engine.py"]
    end
    subgraph Contracts["Contracts & Evidence"]
        SPEC["Product Envelopes\nspecs/products/*.json"]
        BENCH["Bench Telemetry\nbench-logs/*"]
    end
    subgraph Gates["Verification & Exports"]
        PHYS["Physics Gate\ngate.py"]
        VERIFY["SHA-256 Verifier\nverify_bench_manifest.py"]
        CAD["CAD & BOM Exporters\ncad-pipeline/*.py"]
        TESTS["Tests & Evals\npytest + run_evals.py"]
    end
    subgraph Runtime["Runtime & CI"]
        OS["AI-OS Replay\nreplay_telemetry.py"]
        CI["PR Gates CI\npr-gates.yml"]
    end
    PATCH --> SPEC
    SPEC --> PHYS & CAD & TESTS
    BENCH --> VERIFY --> PHYS
    PHYS --> OS
    OS -. "throttle / hysteresis" .-> UI
    PHYS & VERIFY & CAD & TESTS & OS --> CI
```

## Subsystem Responsibilities

| Subsystem | Primary Artifacts | Verification Contract |
|---|---|---|
| **Product Contracts** | `specs/schemas/product.schema.json`, `specs/products/*.json` | SKU envelopes for thermal, mass, RF, BOM, and workload budgets |
| **Physics & Integrity** | `physics-sim/gate.py`, `physics-sim/verify_bench_manifest.py`, `bench-logs/` | Steady-state gate checks and `PR-042` SHA-256 verification |
| **Runtime Telemetry** | `ai-os-runtime/replay_telemetry.py`, `traces/*.jsonl` | Hysteresis, eviction count, and throttle-release checks |
| **Manufacturing Exports** | `cad-pipeline/*.py`, `artifacts/<sku>/` | Deterministic BOM rollups and STEP clearance artifacts |
| **Patch & UI Rails** | `workstation-3d/evals/patch_engine.py`, `src/ui/*.ts` | Guardrailed edits, inverse rollback, and inspector flashes |
| **Test & PR Harness** | `tests/conftest.py`, `.github/workflows/pr-gates.yml` | Repeatable `pytest -q` collection and PR gate checks |

## Prerequisites & Outputs

- **Runtime:** Python `3.12+` with `jsonschema` and `pytest` (`pip install jsonschema pytest`).
- **Generated Artifacts (`artifacts/<product-id>/`):** `temple_artifact.json`, `bom_rollup.csv`, `edge_glasses_temple.step`, and `cad_clearance_report.json`.

## Quick Verification

```bash
python3 physics-sim/gate.py --schema specs/schemas/product.schema.json --spec specs/products/edge-glasses-v1.json
python3 physics-sim/verify_bench_manifest.py --manifest bench-logs/manifest.json --bench-dir bench-logs
python3 ai-os-runtime/replay_telemetry.py --trace ai-os-runtime/traces/edge_glasses_throttle.jsonl
PYTHONPATH=workstation-3d/evals python3 workstation-3d/evals/run_evals.py
pytest -q
```
