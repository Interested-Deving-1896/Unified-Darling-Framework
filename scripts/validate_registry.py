#!/usr/bin/env python3
"""Validate UDF's source registry without network access."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "components" / "sources.json"
REQUIRED = {"id", "repository", "ref", "role", "status", "license_observation", "integration"}
ALLOWED_STATUS = {"foundation", "research", "experimental"}

def main() -> int:
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    assert data.get("schema_version") == 1, "unsupported schema_version"
    components = data.get("components")
    assert isinstance(components, list) and components, "components must be a non-empty list"
    ids = [item.get("id") for item in components]
    assert len(ids) == len(set(ids)), "component ids must be unique"
    for item in components:
        missing = REQUIRED - item.keys()
        assert not missing, f"{item.get('id', '<unknown>')}: missing {sorted(missing)}"
        assert item["status"] in ALLOWED_STATUS, f"{item['id']}: invalid status"
        assert item["repository"].startswith("https://github.com/"), f"{item['id']}: repository must be HTTPS GitHub URL"
        assert item["ref"].strip(), f"{item['id']}: ref must not be empty"
    print(f"Validated {len(components)} UDF source entries.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
