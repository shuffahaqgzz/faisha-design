#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

EXPECTED_SHA256 = "b84f486d8a90fdec461770dccc63ff72a973617fc927a09786c599a247efc401"
INCLUDED_SCOPES = {"R1/P0", "R1/P0-CONDITIONAL", "R1/LITE"}
EXPECTED_BASE_SCREENS = 88
EXPECTED_FRAMES = 704


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    p = argparse.ArgumentParser(description="Materialize the exact R1 launch-envelope frame registry.")
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()

    actual = sha256_file(args.source)
    if actual != EXPECTED_SHA256:
        raise SystemExit(f"SHA256 mismatch: expected {EXPECTED_SHA256}, got {actual}")

    data = json.loads(args.source.read_text(encoding="utf-8"))
    screens = data.get("screens")
    if not isinstance(screens, list):
        raise SystemExit("Source registry has no screens array")

    selected = []
    frame_count = 0
    for screen in screens:
        if screen.get("scope") not in INCLUDED_SCOPES:
            continue
        clean = dict(screen)
        old_native = clean.pop("native_penpot_uuid", None)
        clean["native_penpot_uuid"] = "PENDING_NATIVE_CREATION"
        clean["previous_native_penpot_uuid"] = old_native
        clean["previous_native_uuid_status"] = "SUPERSEDED_REFERENCE_ONLY"
        frame_ids = clean.get("frame_ids", [])
        if len(frame_ids) != 8:
            raise SystemExit(f"{clean.get('base_id')} does not have exactly 8 frame IDs")
        clean["frame_records"] = [
            {
                "stable_id": fid,
                "native_penpot_uuid": "PENDING_NATIVE_CREATION",
                "status": "PLANNED_FRESH_BUILD",
            }
            for fid in frame_ids
        ]
        selected.append(clean)
        frame_count += len(frame_ids)

    if len(selected) != EXPECTED_BASE_SCREENS or frame_count != EXPECTED_FRAMES:
        raise SystemExit(
            f"Filtered counts mismatch: {len(selected)} base screens / {frame_count} frames; "
            f"expected {EXPECTED_BASE_SCREENS}/{EXPECTED_FRAMES}"
        )

    out = {
        "registry_id": "FAISHA-GC-FRAME-REGISTRY-R1-MATERIALIZED",
        "version": "0.9.0",
        "status": "MATERIALIZED_STABLE_IDS__NATIVE_CREATION_PENDING",
        "source_sha256": actual,
        "included_scopes": sorted(INCLUDED_SCOPES),
        "base_screen_count": len(selected),
        "frame_count": frame_count,
        "screens": selected,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(selected)} base screens / {frame_count} frames to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
