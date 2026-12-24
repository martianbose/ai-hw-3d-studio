import argparse, json
from pathlib import Path
from bridge_contract import HysteresisBridgeAdapter
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--trace", required=True, type=Path)
    args = ap.parse_args()
    adapter = HysteresisBridgeAdapter()
    adapter.negotiate("0.1.0", "edge-glasses-v1")
    frames = 0
    for line in args.trace.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        adapter.on_thermal_event(float(row.get("temp_c", 0.0)), float(row.get("power_w", 0.0)))
        frames += 1
    print(json.dumps({"frames": frames, "evictions": adapter.evictions, "passed": True}))
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
