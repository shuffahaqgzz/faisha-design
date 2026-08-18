# ITS FAISHA™ — Gate C Decision Needed Register

**Version / Status:** v0.9.1 / OPEN CONTROLLED DECISIONS  
**Tanggal:** 2026-08-18

## DN-GC-001 — Assessment question-frame model

**Fact:** Approved R1 baseline requires exactly 12 structured-choice questions across seven layers. Complete Frame Inventory v1.0 records only seven question-layer base screens: `FAI-SCR-047`–`FAI-SCR-053`.

| Option | Treatment | Impact |
|---|---|---|
| A | Add five additional question base-screen records so all 12 questions have distinct base IDs. | Inventory becomes v1.1; current 103/824 and 88/704 counts increase by 5 base screens and 40 frame variants; CR, RTM and prototype updates required. |
| B | Retain seven layer-level page templates and map the approved 12 runtime questions to those templates. | Counts remain 103/824 and 88/704; requires approved question-to-template mapping and 12 runtime prototype instances/test cases. |
| C | Replace the seven rows with one generic dynamic question template. | Requires larger inventory re-baseline and Stable-ID migration; current rows cannot be silently collapsed. |

**Dependency:** Gate B Question Bank, Answer Option Matrix, versioning and prototype model.  
**Owner:** Davina / Faris / Gilang.  
**Custodian:** Julian.  
**Gate:** Gate C before final native question-flow build.  
**Current status:** `OPEN — NO OPTION APPROVED`.  
**Fail-safe:** Do not add `FAI-SCR-104`–`108`, do not claim 12 native question pages exist, and do not certify final frame count until the option is approved.

## DN-GC-002 — Crystal configuration screen model

**Fact:** R1 journey requires Crystal Configuration with controlled one-swap behavior. Complete Frame Inventory v1.0 has Crystal result (`FAI-SCR-060`) and PDP screens, but no dedicated Crystal Configuration base page.

| Option | Treatment | Impact |
|---|---|---|
| A | Model configuration as a component/state flow inside `FAI-SCR-060`, `FAI-SCR-028`, and `FAI-SCR-029`. | No base-screen count change; requires component Stable IDs, state matrix, prototype interactions and audit contract. |
| B | Add a dedicated Crystal Configuration base-screen record. | Inventory, counts, frame registry, RTM and prototype registry must be versioned and rematerialized. |

**Dependency:** Approved Crystal matrix, Product Master, R&D/QC evidence, stock and configuration audit contract.  
**Owner:** Davina / Ais / Faris / Gilang.  
**Custodian:** Julian.  
**Gate:** Gate C before final Crystal flow.  
**Current status:** `OPEN — NO OPTION APPROVED`.  
**Fail-safe:** No new page ID is invented; current temporary traceability is component/state-level only.
