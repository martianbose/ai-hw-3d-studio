# ai-hw-3d-studio

AI-assisted hardware and 3D studio workspace combining physics simulation gates, runtime telemetry replay, and CI checks.


## Overview

-  **Physics simulation & gates:** physics-sim/gate.py and physics-sim/verify_bench_manifest.py
-  **Runtime & telemetry:** ai-os-runtime/bridge_contract.py, ai-os-runtime/replay_telemetry.py, and ai-os-runtime/traces/edge_glasses_throttle.jsonl
-  **CI checks:** .github/workflows/pr-gates.yml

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

## System Architecture

```mermaid
flowchart LR
  PR[".github/workflows/pr-gates.yml"] --> PYTEST["pytest -q"]
  TRACES["ai-os-runtime/traces/edge_glasses_throttle.jsonl"] --> REPLAY["ai-os-runtime/replay_telemetry.py"] --> BRIDGE["ai-os-runtime/bridge_contract.py"]
  BRIDGE --> GATE["physics-sim/gate.py"] --> MANIFEST["physics-sim/verify_bench_manifest.py"]
  PYTEST --> TESTS["tests/test_gates_and_patches.py"]
```
