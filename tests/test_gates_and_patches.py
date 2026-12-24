<<<<<<< HEAD
=======
import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
for _r in ("physics-sim", "workstation-3d/evals", "cad-pipeline", "ai-os-runtime"):
    if str(_ROOT / _r) not in sys.path:
        sys.path.insert(0, str(_ROOT / _r))

>>>>>>> origin/main
import copy,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
[sys.path.insert(0,str(ROOT/r)) for r in ("physics-sim","workstation-3d/evals","cad-pipeline","ai-os-runtime")]
import gate
from patch_engine import PatchValidationError,apply_patch_with_rollback
from export_temple_bom import export_artifacts
from bridge_contract import HysteresisBridgeAdapter
from verify_bench_manifest import verify_manifest
def test_specs_pass():
 for s in ("edge-glasses-v1.json","desk-hub-v1.json"):
  assert gate.evaluate_spec(json.loads((ROOT/"specs/products"/s).read_text(encoding="utf-8")))["passed"] is True
def test_rollback_and_manifest(tmp_path:Path):
 spec=json.loads((ROOT/"specs/products/edge-glasses-v1.json").read_text(encoding="utf-8"));snap=copy.deepcopy(spec)
 try:apply_patch_with_rollback(spec,[{"op":"replace","path":"/envelope/max_junction_c","value":999}]);assert False
 except PatchValidationError as e:assert e.rejection.rail=="security" and spec==snap
 assert export_artifacts(ROOT/"specs/products/edge-glasses-v1.json",tmp_path)["within_bom_cap"] is True
 assert verify_manifest(ROOT/"bench-logs/manifest.json",ROOT/"bench-logs")["verified_files"]["edge-glasses-ir-power.csv"]["verified"] is True
def test_hysteresis_sawtooth():
 b=HysteresisBridgeAdapter();b.negotiate("0.1.0","edge-glasses-v1")
 assert b.on_thermal_event(77.0,40.0)["evictions"]==1
 [b.on_thermal_event(t,35.0) for t in (69.0,74.8,69.5,75.0,68.5)]
 assert b.on_thermal_event(67.9,25.0)["throttled"] is False
<<<<<<< HEAD
=======

def test_invalid_max_junction_rail_rejected():
    spec = json.loads((ROOT / "specs/products/edge-glasses-v1.json").read_text(encoding="utf-8"))
    snap = copy.deepcopy(spec)
    try:
        apply_patch_with_rollback(spec, [{"op": "replace", "path": "/envelope/max_junction_c", "value": 150.0}])
        assert False
    except PatchValidationError as e:
        assert e.rejection.rail == "security" and spec == snap
def test_bom_cap_failure():
    spec = json.loads((ROOT / "specs/products/edge-glasses-v1.json").read_text(encoding="utf-8"))
    spec["bom"]["unit_cost_usd"] = spec["bom"]["max_unit_cost_usd"] + 50.0
    res = gate.evaluate_spec(spec)
    assert res["passed"] is False and res["checks"]["bom"] is False
def test_tampered_sha256_manifest_detected(tmp_path: Path):
    csv_file = tmp_path / "edge-glasses-ir-power.csv"
    csv_file.write_text("t_s,ir_c,power_w\n0,35.0,2.0\n", encoding="utf-8")
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({"pr_ref": "PR-042", "files": {"edge-glasses-ir-power.csv": {"sha256": "0" * 64}}}), encoding="utf-8")
    res = verify_manifest(manifest, tmp_path)
    assert res["verified_files"]["edge-glasses-ir-power.csv"]["verified"] is False
>>>>>>> origin/main
