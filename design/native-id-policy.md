# ITS FAISHA™ — Stable ID and Native Penpot UUID Policy

**Version / Status:** v0.9.1 / CONTROLLED ID POLICY  
**Tanggal:** 18 Agustus 2026

## Stable IDs

- Base screen: `FAI-SCR-{SEQ3}`
- Frame: `FAI-FRM-{AREA}-{SCREEN}-{BREAKPOINT}-{LANG}-{SEQ3}`
- Component: `FAI-CMP-{DOMAIN}-{NAME}-{SEQ}`
- Flow: `FAI-FLOW-{DOMAIN}-{SEQ}`
- Interaction: `FAI-INT-{FLOW}-{SEQ}`
- Visual source: `R01`–`R27`

Custom Stable IDs are tool-independent and are the primary traceability keys.

## Materialized frame order

For each base screen, frame variants are generated deterministically in this order:

1. Language `ID`: 360, 768, 1024, 1440.
2. Language `EN`: 360, 768, 1024, 1440.

Example for `FAI-SCR-001`:

- `FAI-FRM-HOME-LANDING-360-ID-001`
- `FAI-FRM-HOME-LANDING-768-ID-001`
- `FAI-FRM-HOME-LANDING-1024-ID-001`
- `FAI-FRM-HOME-LANDING-1440-ID-001`
- `FAI-FRM-HOME-LANDING-360-EN-001`
- `FAI-FRM-HOME-LANDING-768-EN-001`
- `FAI-FRM-HOME-LANDING-1024-EN-001`
- `FAI-FRM-HOME-LANDING-1440-EN-001`

The materialized registry contains 824 unique planning IDs, of which 704 belong to the selected R1 build envelope.

## Native UUIDs

Native Penpot UUIDs are generated only after actual objects exist. Until then use exactly:

`PENDING_NATIVE_CREATION`

Do not guess, copy or manufacture a UUID. Previous Wave 0 UUIDs cannot be attached to fresh objects.

## Required object metadata

Every production frame/component must record:

- Stable ID and native UUID.
- Version and status.
- Base screen and Penpot page key.
- Scope and build commitment.
- Language and breakpoint.
- Source reference and source inventory row.
- Dependencies and Gate state.
- Analytics, accessibility and owner.
- Readiness and approval evidence.

## Rename and migration

Changing a Stable ID requires a formal Change Request, old-to-new migration map, updated RTM, prototype links and regression evidence. Renaming a Penpot display label does not change the Stable ID.

Open decisions `DN-GC-001` and `DN-GC-002` may change the inventory only after approval. No additional page/frame IDs may be invented before that approval.
