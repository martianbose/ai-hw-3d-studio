# ai-hw-3d-studio

Overview

ai-hw-3d-studio is a hardware-software co-design repository and verification harness for edge-compute products—principally edge-glasses-v1 and desk-hub-v1. Rather than treating mechanical envelopes, thermal/power budgets, bill-of-materials (BOM) limits, runtime throttling policies, and 3D workstation edits as loosely coupled artifacts, the repository binds every proposed change to schema validation, coupled physics gates, SHA-256 bench telemetry manifests, deterministic CAD/BOM exports, and rollback-safe patch rails.

Technical Scope & Capabilities
Contract-Driven Product Specifications (specs/): JSON Schema definitions paired with SKU envelopes (edge-glasses-v1.json, desk-hub-v1.json) formalize ambient and maximum junction temperatures, thermal resistance, battery capacity, runtime targets, mass and balance caps, BLE/Wi-Fi link margins, BOM ceilings, quantization profiles, cooling topologies, and per-rail workloads.
Coupled Physics & Release Gates (physics-sim/): gate.py evaluates spec consistency, steady-state junction temperature, battery endurance, mass compliance, RF margins, and BOM caps prior to promotion.
Cryptographic Bench Calibration (bench-logs/ & verify_bench_manifest.py): Grounds thermal and power constants (such as PR-042 bench calibration) in SHA-256 manifest verification over raw CSV telemetry so simulation assumptions remain auditable.
AI-OS Hysteresis & Replay (ai-os-runtime/): Replays thermal and power traces (replay_telemetry.py) against bridge negotiation contracts to verify eviction counts, sawtooth recovery, and throttle-release behavior.
CAD & BOM Export Pipeline (cad-pipeline/): Produces deterministic rollups (bom_rollup.csv, temple_artifact.json) and STEP/clearance reports (edge_glasses_temple.step, cad_clearance_report.json) aligned with cost and interference constraints.
Rollback-Safe 3D Workstation & Evals (workstation-3d/): Routes natural-language/structured spec edits through rail-scoped validation (patch_engine.py, run_evals.py), returning inverse operations on valid patches, restoring snapshots on rejection, and surfacing assembly rejection flashes in the UI (InspectorFlashBridge.ts, useAssemblyFlash.ts).
Deterministic Verification & CI (tests/, .github/workflows/pr-gates.yml): Centralizes sys.path resolution in tests/conftest.py and pairs pytest -q with CLI gate checks on pull requests.

Subsystem Responsibilities
Subsystem	Primary Artifacts	Verification Contract
Product Contracts	specs/schemas/product.schema.json, specs/products/*.json	Enforces structural and envelope bounds across SKUs
Physics & Integrity	physics-sim/gate.py, physics-sim/verify_bench_manifest.py	Confirms steady-state thermal/power/RF/BOM pass and SHA-256 match
Runtime Telemetry	ai-os-runtime/replay_telemetry.py, traces/*.jsonl	Validates hysteresis transitions, evictions, and recovery
Manufacturing Exports	cad-pipeline/export_temple_bom.py, export_step_and_check.py	Emits BOM rollups within cap and zero-interference STEP reports
Patch & UI Rails	workstation-3d/evals/patch_engine.py, src/ui/*.ts	Rejects disallowed/out-of-range edits with inverse rollback
Test & PR Harness	tests/conftest.py, tests/test_gates_and_patches.py, pr-gates.yml	Guarantees repeatable collection and multi-gate CI checks
