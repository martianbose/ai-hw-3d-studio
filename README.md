# ai-hw-3d-studio

<<<<<<< HEAD
## Overview

`ai-hw-3d-studio` is an AI-assisted hardware and 3D engineering workspace focused on verifying runtime behavior, physics checks, and release readiness before code is merged.

Instead of treating hardware simulation, device telemetry, and pull-request checks as disconnected scripts, the repository organizes them into a traceable pipeline:

- **Runtime & Telemetry (`ai-os-runtime/`):** Defines the bridge contract (`bridge_contract.py`), replays recorded device telemetry (`replay_telemetry.py`), and stores sample edge-device traces such as `traces/edge_glasses_throttle.jsonl` to reproduce throttling and runtime conditions.
- **Physics Simulation & Gates (`physics-sim/`):** Enforces simulation-side checks (`gate.py`) and validates benchmark manifests (`verify_bench_manifest.py`) so regressions in expected constraints are caught early.
- **Automated Testing (`tests/`):** Runs `pytest` suites (`test_gates_and_patches.py` and `conftest.py`) to verify gate logic, patches, and conflict-free integration.
- **CI & Merge Hygiene (`.github/workflows/pr-gates.yml`):** Automates pull-request gates so branches stay clean, tested, and free of unresolved merge markers.

> **Scope note:** Where 3D/CAD asset pipelines or hardware-specific tolerances are still evolving in your local checkout, document exact file formats, target devices, and reproduction commands alongside the verified test gates.

## Repository Layout

-  physics-sim/ - Gate logic and benchmark manifest verification.
-  ai-os-runtime/ - Bridge contracts, telemetry replay, and trace fixtures.
-  tests/ - Pytest suite (test_gates_and_patches.py, conftest.py).
-  .github/workflows/ - Pull request gate workflow.

## Quick Start

```bash
git clone https://github.com/martianbose/ai-hw-3d-studio.git
cd ai-hw-3d-studio
pytest -q
```

## Verification & Release Notes

- Current branch: `feat/v1-release-docs` (synced with `origin/main`)
- Conflict check: `grep -rnE '^(<<<<<<<|=======|>>>>>>>)' . || echo "No conflict markers"`
- Test suite: `pytest -q`
=======
> Hardware-software co-design and verification harness for **edge-glasses-v1** and **desk-hub-v1**.
>>>>>>> origin/main

## System Architecture

```mermaid
flowchart LR
<<<<<<< HEAD
  PR[".github/workflows/pr-gates.yml"] --> PYTEST["pytest -q"]
  TRACES["ai-os-runtime/traces/edge_glasses_throttle.jsonl"] --> REPLAY["ai-os-runtime/replay_telemetry.py"] --> BRIDGE["ai-os-runtime/bridge_contract.py"]
  BRIDGE --> GATE["physics-sim/gate.py"] --> MANIFEST["physics-sim/verify_bench_manifest.py"]
  PYTEST --> TESTS["tests/test_gates_and_patches.py"]
```

## Runnable Verification & Schema Contract

- **Schema contract:** `specs/schemas/product.schema.json` (verify exact required properties and draft version in the file before editing).
- **Input trace:** `ai-os-runtime/traces/edge_glasses_throttle.jsonl` and `bench-logs/manifest.json`.
- **Gate & manifest checks:** `physics-sim/gate.py` and `physics-sim/verify_bench_manifest.py`.

```bash
grep -rnE '^(<<<<<<<|=======|>>>>>>>)' . || echo "No conflict markers"
pytest -q
# Expected: exit 0 and all gate/rollback/manifest tests passing
```
=======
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

## Prerequisites

- Python `3.12+` with `jsonschema` and `pytest`.
- Generated artifacts under `artifacts/<product-id>/`: `temple_artifact.json`, `bom_rollup.csv`, `edge_glasses_temple.step`, and `cad_clearance_report.json`.
>>>>>>> origin/main
