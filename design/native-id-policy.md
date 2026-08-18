# ITS FAISHA™ — Stable ID and Native Penpot UUID Policy

## Stable IDs

- Frame: `FAI-FRM-{AREA}-{SCREEN}-{BREAKPOINT}-{LANG}-{SEQ}`
- Base screen: `FAI-SCR-{SEQ}`
- Component: `FAI-CMP-{DOMAIN}-{NAME}-{SEQ}`
- Flow: `FAI-FLOW-{DOMAIN}-{SEQ}`
- Interaction: `FAI-INT-{FLOW}-{SEQ}`
- Visual source: `R01`–`R27`

Custom Stable IDs are tool-independent and remain the primary traceability keys.

## Native UUIDs

Native Penpot UUIDs are generated only after actual objects exist. Until then use exactly:

`PENDING_NATIVE_CREATION`

Do not guess, copy or manufacture a UUID. Previous Wave 0 UUIDs cannot be attached to fresh objects.

## Required object metadata

Every production frame/component must record stable ID, native UUID, version, status, source reference, scope, language/breakpoint, dependencies, analytics, accessibility, owner and readiness.

## Rename/migration

Changing a Stable ID requires a formal Change Request, old-to-new migration map, updated RTM, prototype links and regression evidence. Renaming a Penpot display label does not change the Stable ID.
