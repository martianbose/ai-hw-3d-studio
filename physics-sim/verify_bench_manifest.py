import argparse, csv, hashlib, json, sys
from pathlib import Path
def verify_manifest(m_path, b_dir):
    m = json.loads(Path(m_path).read_text())
    out = {}
    for fn, meta in m["files"].items():
        p = Path(b_dir) / fn
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        if h != meta["sha256"]: raise ValueError(f"SHA mismatch {fn}")
        with p.open() as f:
            r = csv.DictReader(f)
            cols = r.fieldnames or []
            if any(c not in cols for c in meta["required_columns"]): raise ValueError("Missing cols")
            rows = list(r)
            if not rows: raise ValueError("Empty CSV")
        out[fn] = {"sha256": h, "rows": len(rows), "verified": True}
    return {"pr_ref": m["pr_ref"], "verified_files": out}
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--manifest", required=True); ap.add_argument("--bench-dir", required=True); a = ap.parse_args()
    try: print(json.dumps(verify_manifest(a.manifest, a.bench_dir))); return 0
    except Exception as e: print(f"FAIL:{e}", file=sys.stderr); return 1
if __name__ == "__main__": raise SystemExit(main())
