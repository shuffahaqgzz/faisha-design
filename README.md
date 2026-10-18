# ITS FAISHA™ Gate C DESIGN Package v0.9.1

> **ARCHIVED — 2026-10-18.** This package is no longer a baseline. The FAISHA website UI
> baseline is the mockup in [`shuffahaqgzz/faisha-new-mockup`](https://github.com/shuffahaqgzz/faisha-new-mockup)
> (88/88 R1 screens, brand FAISHA™). This repository is kept read-only as a historical
> reference; the content below describes its state when it was last active (2026-08-27).

This archive contains the combined `DESIGN.md` engineering/governance contract, the complete source-derived page register, materialized frame Stable-ID registries, frontend stories, change control, validation tools and 27 exact visual reference PNG files.

## Current verdict

`NOT PASSED — FRONTEND NOT READY FOR DEVELOPMENT`

Registry materialization is complete:

- 103 base-screen source records.
- 824 complete planning frame Stable IDs.
- 88 current R1 build base screens.
- 704 current R1 frame Stable IDs.
- 15 excluded/reference base screens and 120 variants.
- 30 grouped Frontend Stories covering all 88 included screens.
- 88-row RTM template.

The package does not contain a native Penpot file. All native Penpot file/page/frame/component/interaction UUIDs remain `PENDING_NATIVE_CREATION`.

## Start here

1. Read `DESIGN.md`.
2. Review `design/file-change-verdict.md`.
3. Review `design/change-control/CR-GC-DESIGN-001.md`.
4. Close `DN-GC-001` and `DN-GC-002` in `design/decision-needed-register.md`.
5. Approve/reject the source migration before creating the fresh Penpot file.
6. Obtain the exact component inventory source.
7. Create native Penpot objects and record their UUIDs.
8. Complete RTM, QA and approval evidence.

## Source integrity

- Workbook: `source/Complete Frame Inventory v1.0.xlsx`
- SHA256: `7d057e028a2c820eaa27da2749077d2a3e0acf143c100d6e0e2a64b503776001`
- Normalized source: JSON and CSV under `/source`

## Validation

```bash
python tools/validate_package.py
```

Expected result:

```text
PASS_WITH_CONTROLLED_BLOCKERS
103 base screens / 824 planned frames / 88 R1 screens / 704 R1 frames validated.
```

The validator confirms package structure, JSON validity, page/frame counts, Stable-ID uniqueness, Story coverage, RTM row count and visual-reference SHA values. It does not claim native Penpot completion.
