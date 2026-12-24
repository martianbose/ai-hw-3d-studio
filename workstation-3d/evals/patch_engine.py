import copy
from dataclasses import dataclass
from typing import Any
@dataclass
class PatchRejection:
 path:str;rail:str;target_assembly_id:str;reason:str
class PatchValidationError(ValueError):
 def __init__(self,rejection:PatchRejection):self.rejection=rejection;super().__init__(rejection.reason)
RAILS={"/envelope/max_junction_c":("security","thermal_guard_policy"),"/bom/unit_cost_usd":("bom","chassis_frame"),"/compute/quantization":("compute","npu_die_module"),"/compute/cooling":("thermal","temple_cooling_assembly")}
def apply_patch_with_rollback(spec:dict[str,Any],ops:list[dict[str,Any]]):
 cand=copy.deepcopy(spec);inv=[]
 for op in ops:
  p=op.get("path","");v=op.get("value");rail,aid=RAILS.get(p,("security","chassis_frame"))
  if p=="/envelope/max_junction_c" and not (40.0<=v<=105.0):raise PatchValidationError(PatchRejection(p,rail,aid,"out of range"))
  if p=="/bom/unit_cost_usd" and not (0<=v<=5000.0):raise PatchValidationError(PatchRejection(p,rail,aid,"invalid cost"))
  if p not in RAILS:raise PatchValidationError(PatchRejection(p,rail,aid,"disallowed path"))
  parts=[x for x in p.strip("/").split("/") if x];cur=cand
  for k in parts[:-1]:cur=cur[k]
  prev=cur[parts[-1]];cur[parts[-1]]=v;inv.insert(0,{"op":"replace","path":p,"value":prev})
 return cand,inv
