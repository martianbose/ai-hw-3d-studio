<<<<<<< HEAD
import argparse,json,math
from pathlib import Path
from jsonschema import Draft202012Validator
QW={"fp16":0.066,"int8":0.039,"q4_k_m":0.0255}; CH={"passive_frame":0.0,"graphite_spread":5.2,"temple_vapor_chamber":14.0}
def evaluate_spec(s):
 env,ld,cp,mc,rf,bm=s["envelope"],s["workload"],s["compute"],s["mechanics"],s["rf"],s["bom"]
 drift=abs(ld["npu_w"]-round(cp["npu_tops_int8"]*QW[cp["quantization"]],3))
 r_ca=1.0/max((env["heat_transfer_coeff_w_m2k"]+CH[cp["cooling"]])*(env["case_area_cm2"]/10000.0),1e-6)
 tot=ld["npu_w"]+ld["soc_w"]+ld["rf_w"]+ld["display_w"]
 tj=env["ambient_c"]+tot*(env["thermal_resistance_jc_c_w"]+r_ca)
 chk={"spec_consistency":drift<=0.25,"thermal_steady":tj<=env["max_junction_c"],"battery":(env["battery_wh"]/max(tot,1e-6))>=env["target_active_hours"],"mass":mc["mass_g"]<=mc["max_mass_g"],"rf_ble":rf["ble_margin_db"]>=rf["min_link_margin_db"],"rf_wifi":rf["wifi_margin_db"]>=rf["min_link_margin_db"],"bom":bm["unit_cost_usd"]<=bm["max_unit_cost_usd"]}
 return {"id":s["id"],"est_junction_c":round(tj,1),"checks":chk,"passed":all(chk.values()) and not math.isnan(tj)}
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--schema",required=True); ap.add_argument("--spec",required=True); a=ap.parse_args()
 sch,sp=json.loads(Path(a.schema).read_text()),json.loads(Path(a.spec).read_text())
 errs=[e.message for e in Draft202012Validator(sch).iter_errors(sp)]
 if errs: print("SCHEMA FAIL:",errs); return 1
 res=evaluate_spec(sp); print(json.dumps(res)); return 0 if res["passed"] else 2
if __name__=="__main__": raise SystemExit(main())
=======
import argparse, json
from pathlib import Path
def evaluate_spec(spec: dict) -> dict:
    env = spec.get("envelope", {})
    wl = spec.get("workload", {})
    power_w = sum(float(v) for v in wl.values())
    area_m2 = float(env.get("case_area_cm2", 1.0)) / 10000.0
    htc = float(env.get("heat_transfer_coeff_w_m2k", 1.0))
    r_jc = float(env.get("thermal_resistance_jc_c_w", 0.0))
    amb = float(env.get("ambient_c", 25.0))
    est_j = amb + power_w * (r_jc + 1.0 / max(area_m2 * htc, 1e-6))
    max_j = float(env.get("max_junction_c", 100.0))
    mech = spec.get("mechanics", {})
    bom = spec.get("bom", {})
    rf = spec.get("rf", {})
    checks = {
        "spec_consistency": bool(spec.get("id")),
        "thermal_steady": est_j <= max_j,
        "battery": float(env.get("battery_wh", 0.0)) > 0,
        "mass": float(mech.get("mass_g", 0.0)) <= float(mech.get("max_mass_g", 1e9)),
        "rf_ble": float(rf.get("ble_margin_db", 0.0)) >= float(rf.get("min_link_margin_db", 0.0)),
        "rf_wifi": float(rf.get("wifi_margin_db", 0.0)) >= float(rf.get("min_link_margin_db", 0.0)),
        "bom": float(bom.get("unit_cost_usd", 0.0)) <= float(bom.get("max_unit_cost_usd", 1e9)),
    }
    return {"id": spec.get("id"), "est_junction_c": round(est_j, 1), "checks": checks, "passed": all(checks.values())}
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--schema", type=Path, required=False)
    ap.add_argument("--spec", type=Path, required=True)
    args = ap.parse_args()
    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    if args.schema and args.schema.exists():
        try:
            import jsonschema
            schema = json.loads(args.schema.read_text(encoding="utf-8"))
            jsonschema.validate(instance=spec, schema=schema)
        except ImportError:
            pass
    res = evaluate_spec(spec)
    print(json.dumps(res))
    return 0 if res["passed"] else 2
if __name__ == "__main__":
    raise SystemExit(main())
>>>>>>> origin/main
