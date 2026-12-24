import copy,json
from pathlib import Path
from patch_engine import PatchValidationError,apply_patch_with_rollback
def main()->int:
 base=json.loads(Path("specs/products/edge-glasses-v1.json").read_text(encoding="utf-8"))
 p,inv=apply_patch_with_rollback(base,[{"op":"replace","path":"/compute/quantization","value":"q4_k_m"}])
 r,_=apply_patch_with_rollback(p,inv);assert r==base
 snap=copy.deepcopy(base)
 try:apply_patch_with_rollback(base,[{"op":"replace","path":"/envelope/max_junction_c","value":999}]);raise AssertionError
 except PatchValidationError as e:assert e.rejection.rail=="security" and base==snap
 print("NLP EVAL PASS");return 0
if __name__=="__main__":raise SystemExit(main())
