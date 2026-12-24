import hashlib, json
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
