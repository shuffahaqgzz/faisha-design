#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SOURCE_SHA = "7d057e028a2c820eaa27da2749077d2a3e0acf143c100d6e0e2a64b503776001"

REQUIRED = [
    "DESIGN.md",
    "README.md",
    "design/base-screen-registry.json",
    "design/base-screen-registry.csv",
    "design/frame-registry.json",
    "design/frame-registry.csv",
    "design/planned-frame-registry-all.json",
    "design/planned-frame-registry-all.csv",
    "design/excluded-reference-screen-register.json",
    "design/page-register.md",
    "design/component-registry.json",
    "design/prototype-registry.json",
    "design/source-reference-registry.json",
    "design/design-token-status.json",
    "design/gate-c-blockers.md",
    "design/decision-needed-register.md",
    "design/frontend-stories.md",
    "design/acceptance-matrix.json",
    "design/traceability-template.csv",
    "design/change-control/CR-GC-DESIGN-001.md",
    "design/change-control/CHG-GC-DESIGN-002.md",
    "source/Complete Frame Inventory v1.0.xlsx",
    "source/complete-frame-inventory-v1.0.json",
    "source/complete-frame-inventory-v1.0.csv",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"missing: {rel}")

    for path in ROOT.rglob("*.json"):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"invalid JSON {path.relative_to(ROOT)}: {exc}")

    source_xlsx = ROOT / "source/Complete Frame Inventory v1.0.xlsx"
    if source_xlsx.exists() and sha256_file(source_xlsx) != EXPECTED_SOURCE_SHA:
        errors.append("source workbook SHA mismatch")

    if (ROOT / "design/base-screen-registry.json").exists():
        base = load_json("design/base-screen-registry.json")
        records = base.get("records", [])
        if len(records) != 103:
            errors.append(f"expected 103 base-screen records, got {len(records)}")
        ids = [x.get("base_id") for x in records]
        if len(set(ids)) != 103:
            errors.append("base-screen IDs are not unique")
        included = [x for x in records if x.get("included_in_r1_build")]
        if len(included) != 88:
            errors.append(f"expected 88 included base screens, got {len(included)}")

    if (ROOT / "design/frame-registry.json").exists():
        frame = load_json("design/frame-registry.json")
        records = frame.get("records", [])
        ids = [x.get("stable_id") for x in records]
        if len(records) != 704 or len(set(ids)) != 704:
            errors.append("R1 frame registry must contain 704 unique records")
        for item in records:
            if item.get("scope") not in {"R1/P0", "R1/P0-CONDITIONAL", "R1/LITE"}:
                errors.append(f"out-of-scope frame in R1 registry: {item.get('stable_id')}")
                break
            if not re.match(r"^FAI-FRM-[A-Z0-9-]+-(360|768|1024|1440)-(ID|EN)-[0-9]{3}$", item.get("stable_id","")):
                errors.append(f"invalid frame Stable ID: {item.get('stable_id')}")
                break

    if (ROOT / "design/planned-frame-registry-all.json").exists():
        all_reg = load_json("design/planned-frame-registry-all.json")
        records = all_reg.get("records", [])
        if len(records) != 824 or len({x.get("stable_id") for x in records}) != 824:
            errors.append("all-frame registry must contain 824 unique records")

    if (ROOT / "design/excluded-reference-screen-register.json").exists():
        excluded = load_json("design/excluded-reference-screen-register.json")
        if len(excluded.get("base_screens", [])) != 15 or len(excluded.get("frames", [])) != 120:
            errors.append("excluded/reference register must contain 15 base screens / 120 frames")

    if (ROOT / "design/acceptance-matrix.json").exists():
        acc = load_json("design/acceptance-matrix.json")
        stories = acc.get("stories", [])
        refs = {}
        for story in stories:
            for sid in story.get("screens", []):
                if re.fullmatch(r"FAI-SCR-[0-9]{3}", sid):
                    refs.setdefault(sid, []).append(story.get("story_id"))
        base = load_json("design/base-screen-registry.json")
        included_ids = {x["base_id"] for x in base["records"] if x["included_in_r1_build"]}
        if set(refs) != included_ids:
            errors.append(f"Frontend Story coverage mismatch: missing={sorted(included_ids-set(refs))}, extra={sorted(set(refs)-included_ids)}")

    if (ROOT / "design/traceability-template.csv").exists():
        with (ROOT / "design/traceability-template.csv").open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        if len(rows) != 88:
            errors.append(f"traceability template must contain 88 rows, got {len(rows)}")

    source_path = ROOT / "design/source-reference-registry.json"
    if source_path.exists():
        registry = load_json("design/source-reference-registry.json")
        refs = registry.get("references", [])
        if len(refs) != 27:
            errors.append(f"expected 27 source refs, got {len(refs)}")
        for ref in refs:
            img = ROOT / ref["packaged_filename"]
            if not img.exists():
                errors.append(f"missing image {ref['packaged_filename']}")
            elif sha256_file(img) != ref["sha256"]:
                errors.append(f"image SHA mismatch {ref['reference_id']}")

    proto = ROOT / "design/prototype-registry.json"
    if proto.exists() and len(load_json("design/prototype-registry.json").get("flows", [])) != 8:
        errors.append("prototype registry must contain exactly 8 flows")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("PASS_WITH_CONTROLLED_BLOCKERS")
    print("103 base screens / 824 planned frames / 88 R1 screens / 704 R1 frames validated.")
    print("Exact page register and R1 frame registry are materialized.")
    print("Native Penpot objects/UUIDs, component materialization, open decisions and approvals remain pending.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
