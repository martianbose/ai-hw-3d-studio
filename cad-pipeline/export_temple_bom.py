import argparse,csv,json
from pathlib import Path
BOM=[("NPU-EDGE-40",1,46.0),("VAPOR-TMP-01",1,18.5),("CELL-LIPO-28",1,14.0),("OPT-WG-MICRO",1,52.0),("RF-BLE-W6",1,11.5),("FRM-TI-58",1,16.0)]
def export_artifacts(spec_path:Path,out_dir:Path)->dict:
 spec=json.loads(spec_path.read_text(encoding="utf-8"))
 out_dir.mkdir(parents=True,exist_ok=True)
 tot=round(sum(q*u for _,q,u in BOM),2)
 res={"product_id":spec["id"],"bom_total_usd":tot,"within_bom_cap":tot<=spec["bom"]["max_unit_cost_usd"]}
 (out_dir/"temple_artifact.json").write_text(json.dumps(res,indent=2)+"\n",encoding="utf-8")
 with (out_dir/"bom_rollup.csv").open("w",newline="",encoding="utf-8") as f:
  w=csv.writer(f);w.writerow(["sku","qty","unit_usd"]);[w.writerow(r) for r in BOM]
 return res
def main()->int:
 ap=argparse.ArgumentParser();ap.add_argument("--spec",required=True,type=Path);ap.add_argument("--out-dir",required=True,type=Path);a=ap.parse_args()
 res=export_artifacts(a.spec,a.out_dir);print(json.dumps(res));return 0 if res["within_bom_cap"] else 2
if __name__=="__main__":raise SystemExit(main())
