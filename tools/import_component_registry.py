#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

EXPECTED_COMPONENTS = 171


def main() -> int:
    p = argparse.ArgumentParser(description="Import approved component Stable IDs for the fresh Penpot rebuild.")
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()

    data = json.loads(args.source.read_text(encoding="utf-8"))
    components = data.get("components")
    if not isinstance(components, list):
        raise SystemExit("Source registry has no components array")
    if len(components) != EXPECTED_COMPONENTS:
        raise SystemExit(f"Expected {EXPECTED_COMPONENTS} components, got {len(components)}")

    output_components = []
    stable_ids = set()
    for component in components:
        c = dict(component)
        sid = c.get("component_id") or c.get("stable_id")
        if not sid or sid in stable_ids:
            raise SystemExit(f"Missing or duplicate Stable ID: {sid}")
        stable_ids.add(sid)
        c["previous_native_penpot_uuid"] = c.get("native_penpot_uuid")
        c["native_penpot_uuid"] = "PENDING_NATIVE_CREATION"
        c["developer_status"] = "NOT_READY_FOR_DEVELOPMENT"
        c["design_status"] = "PLANNED_FRESH_NATIVE_REBUILD"
        output_components.append(c)

    out = {
        "registry_id": "FAISHA-GC-COMPONENT-REGISTRY-R1-MATERIALIZED",
        "version": "0.9.0",
        "status": "MATERIALIZED_STABLE_IDS__NATIVE_REBUILD_PENDING",
        "component_count": len(output_components),
        "components": output_components,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(output_components)} component records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
