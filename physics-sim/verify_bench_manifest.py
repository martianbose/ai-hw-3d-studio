import argparse, hashlib, json
from pathlib import Path
def verify_manifest(manifest_path: Path, bench_dir: Path) -> dict:
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    verified = {}
    for name, meta in data.get("files", data).items():
        if not isinstance(meta, dict) or "sha256" not in meta:
            continue
        p = bench_dir / name
        digest = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""
        rows = max(0, len(p.read_text(encoding="utf-8").splitlines()) - 1) if p.exists() else 0
        verified[name] = {"sha256": digest, "rows": rows, "verified": digest == meta["sha256"]}
    return {"pr_ref": data.get("pr_ref", "PR-042"), "verified_files": verified}
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--bench-dir", type=Path, required=True)
    args = ap.parse_args()
    res = verify_manifest(args.manifest, args.bench_dir)
    print(json.dumps(res))
    ok = bool(res["verified_files"]) and all(v["verified"] for v in res["verified_files"].values())
    return 0 if ok else 2
if __name__ == "__main__":
    raise SystemExit(main())
