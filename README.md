# ai-hw-3d-studio

## Problem

The post-merge state needs reproducible gates and zero conflict markers across physics-sim/, ai-os-runtime/, and tests/.

## Architecture

- physics-sim/ - Physics gates and manifest verification.
- aI-os-runtime/ - Runtime bridge contracts and telemetry replay.
- .github/workflows/pr-gates.yml - Pull request gate workflow.

## Verified Run Command

```bash
grep -rnE '^("[<){77} | [=]{7} | [>]{7})"' . || echo "No conflict markers"
pytest --rootdir=. -v
```

## Known Limitations

- CI status: Depends on .github/workflows/pr-gates.yml and repo branch protection.
- Fixtures primarily cover synthetic/recorded traces rather than live hardware.
