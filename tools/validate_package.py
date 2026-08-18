#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "DESIGN.md",
    "README.md",
    "design/frame-registry.json",
    "design/component-registry.json",
    "design/prototype-registry.json",
    "design/source-reference-registry.json",
    "design/design-token-status.json",
    "design/gate-c-blockers.md",
    "design/frontend-stories.md",
    "design/change-control/CR-GC-DESIGN-001.md",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    errors = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"missing: {rel}")

    for path in ROOT.rglob("*.json"):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"invalid JSON {path.relative_to(ROOT)}: {exc}")

    source_path = ROOT / "design/source-reference-registry.json"
    if source_path.exists():
        registry = json.loads(source_path.read_text(encoding="utf-8"))
        refs = registry.get("references", [])
        if len(refs) != 27:
            errors.append(f"expected 27 source refs, got {len(refs)}")
        for ref in refs:
            img = ROOT / ref["packaged_filename"]
            if not img.exists():
                errors.append(f"missing image {ref['packaged_filename']}")
            elif sha256_file(img) != ref["sha256"]:
                errors.append(f"image SHA mismatch {ref['reference_id']}")

    frame = ROOT / "design/frame-registry.json"
    if frame.exists():
        data = json.loads(frame.read_text(encoding="utf-8"))
        scope = data.get("scope", {})
        if scope.get("expected_base_screen_count") != 88 or scope.get("expected_frame_count") != 704:
            errors.append("frame registry does not declare 88/704")

    proto = ROOT / "design/prototype-registry.json"
    if proto.exists():
        data = json.loads(proto.read_text(encoding="utf-8"))
        if len(data.get("flows", [])) != 8:
            errors.append("prototype registry must contain exactly 8 flows")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("PASS_WITH_CONTROLLED_BLOCKERS")
    print("Package files and 27 visual references are internally consistent.")
    print("Native Penpot objects/UUIDs, 704 materialized records and approvals remain pending by design.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
