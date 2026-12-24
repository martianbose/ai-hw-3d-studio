# ai-hw-3d-studio

> Hardware-software co-design and verification harness for **edge-glasses-v1** and **desk-hub-v1**.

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

## Prerequisites

- Python `3.12+` with `jsonschema` and `pytest`.
- Generated artifacts under `artifacts/<product-id>/`: `temple_artifact.json`, `bom_rollup.csv`, `edge_glasses_temple.step`, and `cad_clearance_report.json`.
