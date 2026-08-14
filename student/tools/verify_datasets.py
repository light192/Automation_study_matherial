from __future__ import annotations

import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
manifest_path = root / "student" / "expected" / "dataset_manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
errors = 0
for rel, info in manifest.items():
    path = root / rel
    if not path.exists():
        print(f"MISSING {rel}")
        errors += 1
        continue
    h = hashlib.sha256(path.read_bytes()).hexdigest()
    if h != info["sha256"]:
        print(f"HASH FAIL {rel}")
        errors += 1
    else:
        print(f"OK {rel}")
raise SystemExit(1 if errors else 0)
