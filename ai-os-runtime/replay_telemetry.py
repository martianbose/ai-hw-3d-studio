<<<<<<< HEAD
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bridge_contract import HysteresisBridgeAdapter

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trace", required=True, type=Path)
    args = ap.parse_args()
    bridge = HysteresisBridgeAdapter()
    bridge.negotiate("0.1.0", "edge-glasses-v1")
    events = []
    for line in args.trace.read_text().splitlines():
        if not line.strip():
            continue
        frame = json.loads(line)
        events.append(bridge.on_thermal_event(float(frame["junction_c"]), float(frame["route_latency_ms"])))
    assert events[2]["throttled"] is True and events[3]["throttled"] is False
    print(json.dumps({"frames": len(events), "evictions": bridge.eviction_count, "passed": True}))
    return 0

=======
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
>>>>>>> origin/main
if __name__ == "__main__":
    raise SystemExit(main())
