#!/usr/bin/env bash
set -e
python - <<'PY'
import os, json, pathlib
path = pathlib.Path("data")
path.mkdir(parents=True, exist_ok=True)
ldb = path/"learning_db.json"
if not ldb.exists():
    ldb.write_text(json.dumps({"rules":{}, "categories":{}, "feedback":[]}, ensure_ascii=False, indent=2))
print("Initialized data/learning_db.json")
PY
