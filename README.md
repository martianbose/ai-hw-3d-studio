# ai-hw-3d-studio

> Hardware-software co-design and verification harness for **`edge-glasses-v1`** and **`desk-hub-v1`**, binding JSON Schema envelopes to coupled physics gates, SHA-256 bench manifests, runtime hysteresis replay, deterministic CAD/BOM exports, and rollback-safe 3D workstation rails.

## System Architecture

```mermaid
flowchart LR
    subgraph Authoring["Authoring & Rails"]
        UI["3D Workstation UI\nInspectorFlashBridge.ts / useAssemblyFlash.ts"] <--> PATCH["Patch Engine & Rollback\npatch_engine.py / run_evals.py"]
    end

    subgraph Contracts["Contracts & Evidence"]
        SPEC["Product Envelopes\nspecs/schemas + specs/products/*.json"]
        BENCH["Bench Telemetry\nbench-logs/*.csv + manifest.json"]
    end

    subgraph Gates["Verification & Exports"]
        PHYS["Physics Gate\nphysics-sim/gate.py"]
        VERIFY["Manifest Verifier\nverify_bench_manifest.py"]
        CAD["CAD & BOM Exporters\ncad-pipeline/*.py"]
        TESTS["Test Harness\nconftest.py + pytest -q"]
    end

    subgraph Runtime["Runtime & CI"]
        OS["AI-OS Replay\nreplay_telemetry.py"]
        CI["PR Gates CI\npr-gates.yml"]
    end

    PATCH --> SPEC
    PATCH -. "rejection flash" .-> UI
    SPEC --> PHYS & CAD & TESTS
    BENCH --> VERIFY --> PHYS
    PHYS --> OS
    OS -. "throttle / hysteresis" .-> UI
    PHYS & VERIFY & CAD & TESTS & OS --> CI
```

## Subsystem Responsibilities

| Subsystem | Primary Artifacts | Verification Contract |
|---|---|---|
| **Product Contracts** | `specs/schemas/product.schema.json`, `specs/products/*.json` | Formalizes SKU envelopes (ambient/junction temps, `R_jc`, battery, mass, RF margins, BOM caps, quantization, cooling, workloads) |
| **Physics & Integrity** | `physics-sim/gate.py`, `physics-sim/verify_bench_manifest.py`, `bench-logs/` | Validates steady-state thermal, battery, mass, RF, and BOM gates; verifies SHA-256 digests & row counts over `PR-042` CSVs |
| **Runtime Telemetry** | `ai-os-runtime/replay_telemetry.py`, `traces/*.jsonl` | Replays thermal/power frames against bridge contracts to verify evictions, sawtooth recovery, and throttle release |
| **Manufacturing Exports** | `cad-pipeline/export_temple_bom.py`, `export_step_and_check.py`, `artifacts/<sku>/` | Emits deterministic `bom_rollup.csv`, `temple_artifact.json`, `edge_glasses_temple.step`, and `cad_clearance_report.json` |
| **Patch & UI Rails** | `workstation-3d/evals/patch_engine.py`, `run_evals.py`, `src/ui/*.ts` | Enforces rail-scoped edits with inverse rollback, snapshot recovery, and assembly rejection flashes |
| **Test & PR Harness** | `tests/conftest.py`, `tests/test_gates_and_patches.py`, `.github/workflows/pr-gates.yml` | Keeps `pytest -q` path setup repeatable and pairs unit/negative tests with CLI gate checks |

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
