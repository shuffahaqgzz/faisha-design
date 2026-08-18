# ITS FAISHA™ — Change Record CHG-GC-DESIGN-002

**Change ID:** CHG-GC-DESIGN-002  
**Title:** Materialize Complete Frame Inventory and correct Gate C package traceability  
**Version / Status:** v1.0 / DOCUMENTATION CORRECTION — APPROVAL CANDIDATE  
**Effective package:** v0.9.1  
**Date:** 2026-08-18  
**Owner:** Gilang  
**Custodian:** Julian  
**Reviewers:** Faris / Davina  

## Reason

Package v0.9 declared 88 base screens and 704 frames but did not contain the 103-row master page register or the 704 materialized frame records. This created a documentation and traceability defect.

## Changes

- Added exact source workbook and normalized derivatives.
- Added 103-record base-screen registry.
- Added 824-record complete planning frame registry.
- Replaced metadata-only `frame-registry.json` with 704 materialized R1 frame records.
- Embedded all 103 source rows in `DESIGN.md`.
- Added controlled 15-screen exclusion/reference register.
- Rebuilt RTM template to cover exactly 88 in-scope base screens.
- Corrected Frontend Story references that previously included excluded screens.
- Added missing Journal Lite and shipping/returns Frontend Stories.
- Added `DN-GC-001` and `DN-GC-002` for material source conflicts.

## Scope impact

No screen is silently promoted into or removed from the selected scope. The selected 2B scope remains 88 base screens / 704 frames. The 15 excluded/reference screens remain traceable but are not current build commitments.

## Rollback

Restore package v0.9. This rollback is not recommended because v0.9 contains an acknowledged materialization defect.

## Verification

See `evidence/register-validation.json`, `evidence/package-validation.txt`, and `design/file-change-verdict.md`.
