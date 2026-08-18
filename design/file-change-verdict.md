# ITS FAISHA™ — File Change Verdict

**Comparison:** Gate C DESIGN Package v0.9.0 → v0.9.1  
**Date:** 2026-08-18  
**Verdict:** `REVISED PACKAGE COMPLETE AS SPECIFICATION — NATIVE BUILD STILL BLOCKED`

## Summary

| Classification | Count | Verdict |
|---|---:|---|
| Existing and changed | 16 | Content or validation behavior changed in v0.9.1 |
| Existing and byte-identical | 41 | Preserved without modification |
| New | 20 | Added to close the register/materialization defect |
| Removed | 0 | None |
| **Total v0.9.1 files** | **77** | Complete package inventory |

No previous file is removed. Visual references, legacy reference, component/prototype/source registries and unaffected contracts are retained.

## Existing files changed

| File | Verdict | Reason |
|---|---|---|
| `DESIGN.md` | CHANGED | Version bumped to v0.9.1; embeds all 103 source rows; adds complete 824/704 registry model, source conflict controls, blockers and revised next gate. |
| `README.md` | CHANGED | Updated package counts, source integrity, validation and next-step instructions. |
| `design/acceptance-matrix.json` | CHANGED | Corrected out-of-scope references, added missing stories and exact 88-screen coverage metadata. |
| `design/change-control/CR-GC-DESIGN-001.md` | CHANGED | Updated regression evidence and dependencies to reflect completed frame materialization and open decisions. |
| `design/frame-registry.json` | CHANGED | Replaced metadata-only filter contract with 704 actual materialized R1 frame records. |
| `design/frontend-stories.md` | CHANGED | Corrected screen references, expanded exact IDs, added Journal Lite and shipping/returns stories, and added Decision Needed notes. |
| `design/gate-c-blockers.md` | CHANGED | Closed BLOCK-GC-DES-003 as a materialization defect and added DN-related blockers. |
| `design/native-id-policy.md` | CHANGED | Locked deterministic 824/704 Stable-ID generation order and example. |
| `design/screen-scope-matrix.md` | CHANGED | Expanded to all seven source scopes and linked canonical registries. |
| `design/traceability-template.csv` | CHANGED | Rebuilt from 28 story-level rows to 88 exact base-screen rows with eight frame Stable IDs each. |
| `evidence/package-validation.txt` | CHANGED | Updated validator outcome and controlled blockers. |
| `package-manifest.json` | CHANGED | Rebuilt for the v0.9.1 file set, source hashes, materialized registries, validation evidence and file-change counts. |
| `schemas/frame-registry.schema.json` | CHANGED | Now validates exactly 704 materialized frame records and Stable-ID structure. |
| `source/UPSTREAM_IMPORT_README.md` | CHANGED | Frame source bytes are now included; component source remains pending. |
| `tools/materialize_filtered_frame_registry.py` | CHANGED | Now reproducibly materializes 824/704 records from packaged source JSON with XLSX SHA check. |
| `tools/validate_package.py` | CHANGED | Now validates source hash, 103/824/88/704 counts, uniqueness, story coverage, RTM rows and visual SHA files. |

## New files

| File | Verdict | Reason |
|---|---|---|
| `design/base-screen-registry.csv` | NEW | Human-readable 103-screen master register. |
| `design/base-screen-registry.json` | NEW | Machine-readable 103-screen master register with build treatment and frame IDs. |
| `design/change-control/CHG-GC-DESIGN-002.md` | NEW | Controlled documentation-correction record for v0.9.1. |
| `design/decision-needed-register.md` | NEW | Records unresolved assessment and Crystal screen-model decisions. |
| `design/excluded-reference-screen-register.json` | NEW | Machine-readable 15-screen / 120-frame exclusion register. |
| `design/excluded-reference-screen-register.md` | NEW | Human-readable exclusion/reference register. |
| `design/file-change-verdict.md` | NEW | Complete v0.9 → v0.9.1 file verdict. |
| `design/frame-registry.csv` | NEW | Human-readable 704-frame current R1 registry. |
| `design/page-register.md` | NEW | Standalone mirror of the 103-row source table embedded in DESIGN.md. |
| `design/planned-frame-registry-all.csv` | NEW | Human-readable 824-frame planning registry. |
| `design/planned-frame-registry-all.json` | NEW | Machine-readable 824-frame planning registry. |
| `evidence/SHA256SUMS` | NEW | Package file-integrity list; self-excluded. |
| `evidence/file-change-verdict.json` | NEW | Machine-readable file comparison evidence. |
| `evidence/register-validation.json` | NEW | Structured count, uniqueness, coverage and source-integrity evidence. |
| `evidence/register-validation.txt` | NEW | Human-readable register-validation result. |
| `schemas/base-screen-registry.schema.json` | NEW | Schema for the exact 103-screen registry. |
| `schemas/complete-frame-inventory-source.schema.json` | NEW | Schema for normalized source inventory. |
| `source/Complete Frame Inventory v1.0.xlsx` | NEW | Exact user-supplied source workbook. |
| `source/complete-frame-inventory-v1.0.csv` | NEW | Source-derived normalized CSV. |
| `source/complete-frame-inventory-v1.0.json` | NEW | Source-derived normalized JSON used by deterministic tools. |

## Existing files preserved byte-identical

| File | Verdict |
|---|---|
| `design/change-control/supersession-register.json` | UNCHANGED |
| `design/component-registry.json` | UNCHANGED |
| `design/design-token-status.json` | UNCHANGED |
| `design/localization-contract.md` | UNCHANGED |
| `design/prototype-registry.json` | UNCHANGED |
| `design/responsive-parity-rules.md` | UNCHANGED |
| `design/source-reference-registry.json` | UNCHANGED |
| `legacy/ITS_FAISHA_Gate_C_Complete_Package_v0.9_REFERENCE_ONLY.md` | UNCHANGED |
| `reference/R01_ChatGPT Image Jul 23, 2026, 06_03_16 PM.png` | UNCHANGED |
| `reference/R02_ChatGPT Image Jul 23, 2026, 06_03_19 PM.png` | UNCHANGED |
| `reference/R03_ChatGPT Image Jul 23, 2026, 06_03_23 PM.png` | UNCHANGED |
| `reference/R04_ChatGPT Image Jul 23, 2026, 06_03_26 PM.png` | UNCHANGED |
| `reference/R05_ChatGPT Image Jul 23, 2026, 06_03_30 PM.png` | UNCHANGED |
| `reference/R06_ChatGPT Image Jul 23, 2026, 06_03_34 PM.png` | UNCHANGED |
| `reference/R07_ChatGPT Image Jul 23, 2026, 06_03_37 PM.png` | UNCHANGED |
| `reference/R08_ChatGPT Image Jul 23, 2026, 06_03_44 PM.png` | UNCHANGED |
| `reference/R09_ChatGPT Image Jul 23, 2026, 06_03_47 PM.png` | UNCHANGED |
| `reference/R10_ChatGPT Image Jul 23, 2026, 06_03_51 PM.png` | UNCHANGED |
| `reference/R11_ChatGPT Image Jul 23, 2026, 06_03_54 PM.png` | UNCHANGED |
| `reference/R12_ChatGPT Image Jul 23, 2026, 06_03_58 PM.png` | UNCHANGED |
| `reference/R13_ChatGPT Image Jul 23, 2026, 06_04_01 PM.png` | UNCHANGED |
| `reference/R14_ChatGPT Image Jul 23, 2026, 06_04_06 PM.png` | UNCHANGED |
| `reference/R15_ChatGPT Image Jul 23, 2026, 06_04_10 PM.png` | UNCHANGED |
| `reference/R16_ChatGPT Image Jul 23, 2026, 06_04_14 PM.png` | UNCHANGED |
| `reference/R17_ChatGPT Image Jul 23, 2026, 06_04_17 PM.png` | UNCHANGED |
| `reference/R18_ChatGPT Image Jul 23, 2026, 06_04_20 PM.png` | UNCHANGED |
| `reference/R19_ChatGPT Image Jul 23, 2026, 06_04_24 PM.png` | UNCHANGED |
| `reference/R20_ChatGPT Image Jul 23, 2026, 06_04_28 PM.png` | UNCHANGED |
| `reference/R21_ChatGPT Image Jul 23, 2026, 06_04_32 PM.png` | UNCHANGED |
| `reference/R22_ChatGPT Image Jul 23, 2026, 06_04_35 PM.png` | UNCHANGED |
| `reference/R23_ChatGPT Image Jul 23, 2026, 06_04_39 PM.png` | UNCHANGED |
| `reference/R24_ChatGPT Image Jul 23, 2026, 06_04_45 PM.png` | UNCHANGED |
| `reference/R25_ChatGPT Image Jul 23, 2026, 06_04_50 PM.png` | UNCHANGED |
| `reference/R26_ChatGPT Image Jul 23, 2026, 06_04_54 PM.png` | UNCHANGED |
| `reference/R27_ChatGPT Image Jul 23, 2026, 06_04_58 PM.png` | UNCHANGED |
| `reference/faisha_visual_contact_sheet.jpg` | UNCHANGED |
| `schemas/component-registry.schema.json` | UNCHANGED |
| `schemas/prototype-registry.schema.json` | UNCHANGED |
| `schemas/source-reference-registry.schema.json` | UNCHANGED |
| `source/source-hierarchy.md` | UNCHANGED |
| `tools/import_component_registry.py` | UNCHANGED |

## Removed files

None.

## Material findings

1. Package v0.9 declared 88/704 but did not contain materialized screen/frame records; this is corrected.
2. The source workbook itself is now included and hash-pinned.
3. All 103 page rows now appear in `DESIGN.md` and the standalone page register.
4. All 824 planning frame IDs and 704 current R1 frame IDs are deterministic and unique.
5. Previous Frontend Story references to excluded `FAI-SCR-024`, `025`, `026`, and `084` were corrected.
6. `FAI-SCR-012`, `013`, and `018` now have explicit Frontend Story coverage.
7. Assessment 12-question versus seven-row conflict and missing dedicated Crystal Configuration page are not silently resolved; they remain controlled decisions.

