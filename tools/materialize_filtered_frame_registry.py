#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

EXPECTED_SOURCE_SHA256 = "7d057e028a2c820eaa27da2749077d2a3e0acf143c100d6e0e2a64b503776001"
INCLUDED_SCOPES = {"R1/P0", "R1/P0-CONDITIONAL", "R1/LITE"}
EXPECTED_SOURCE_SCREENS = 103
EXPECTED_ALL_FRAMES = 824
EXPECTED_R1_SCREENS = 88
EXPECTED_R1_FRAMES = 704
LANGUAGES = ("ID", "EN")
BREAKPOINTS = (360, 768, 1024, 1440)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def clean_token(value: str) -> str:
    return re.sub(r"[^A-Z0-9]+", "-", value.upper()).strip("-")


def frame_id(record: dict, lang: str, breakpoint: int) -> str:
    return (
        f"FAI-FRM-{clean_token(record['area'])}-{clean_token(record['screen'])}-"
        f"{breakpoint}-{lang}-{int(record['seq']):03d}"
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Materialize ITS FAISHA complete and R1 frame registries from the normalized source JSON."
    )
    parser.add_argument(
        "--source-json",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "source/complete-frame-inventory-v1.0.json",
    )
    parser.add_argument(
        "--source-xlsx",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "source/Complete Frame Inventory v1.0.xlsx",
    )
    parser.add_argument(
        "--r1-output",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "design/frame-registry.generated.json",
    )
    parser.add_argument(
        "--all-output",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "design/planned-frame-registry-all.generated.json",
    )
    args = parser.parse_args()

    actual_sha = sha256_file(args.source_xlsx)
    if actual_sha != EXPECTED_SOURCE_SHA256:
        raise SystemExit(f"XLSX SHA mismatch: expected {EXPECTED_SOURCE_SHA256}, got {actual_sha}")

    source = json.loads(args.source_json.read_text(encoding="utf-8"))
    records = source.get("records")
    if not isinstance(records, list) or len(records) != EXPECTED_SOURCE_SCREENS:
        raise SystemExit(f"Expected {EXPECTED_SOURCE_SCREENS} source records")

    all_frames = []
    r1_frames = []
    for record in records:
        included = record["scope"] in INCLUDED_SCOPES
        for lang in LANGUAGES:
            title = record["title_id"] if lang == "ID" else record["title_en"]
            for bp in BREAKPOINTS:
                item = {
                    "stable_id": frame_id(record, lang, bp),
                    "base_screen_id": record["base_id"],
                    "seq": int(record["seq"]),
                    "area": record["area"],
                    "screen": record["screen"],
                    "language": lang,
                    "breakpoint": bp,
                    "title": title,
                    "route": record["route"],
                    "scope": record["scope"],
                    "included_in_r1_build": included,
                    "native_penpot_uuid": "PENDING_NATIVE_CREATION",
                    "ready_for_development": False,
                }
                all_frames.append(item)
                if included:
                    r1_frames.append(item)

    if len(all_frames) != EXPECTED_ALL_FRAMES:
        raise SystemExit(f"Expected {EXPECTED_ALL_FRAMES} all-frame records, got {len(all_frames)}")
    if len(r1_frames) != EXPECTED_R1_FRAMES:
        raise SystemExit(f"Expected {EXPECTED_R1_FRAMES} R1-frame records, got {len(r1_frames)}")
    if len({x["stable_id"] for x in all_frames}) != EXPECTED_ALL_FRAMES:
        raise SystemExit("Duplicate Stable ID detected")

    r1_base = {x["base_screen_id"] for x in r1_frames}
    if len(r1_base) != EXPECTED_R1_SCREENS:
        raise SystemExit(f"Expected {EXPECTED_R1_SCREENS} R1 base screens, got {len(r1_base)}")

    args.r1_output.write_text(
        json.dumps({"source_sha256": actual_sha, "records": r1_frames}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    args.all_output.write_text(
        json.dumps({"source_sha256": actual_sha, "records": all_frames}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"PASS: {len(records)} source screens / {len(all_frames)} all frames / {len(r1_base)} R1 screens / {len(r1_frames)} R1 frames")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
