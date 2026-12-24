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
