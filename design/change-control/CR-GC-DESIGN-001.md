# ITS FAISHA™ — Change Request CR-GC-DESIGN-001

**Change ID:** CR-GC-DESIGN-001  
**Title:** Mengubah authoritative production design source dari Figma ke Penpot dan membangun ulang Gate C package dari nol  
**Version / Status:** v0.1 / DRAFT — APPROVAL REQUIRED  
**Prepared Date:** 18 Agustus 2026  
**Requested Direction:** Penpot authoritative; Figma legacy/reference; previous Wave 0 native implementation tidak digunakan  
**Owner / Final Approver:** Davina  
**Custodian:** Julian  
**Technical Evaluation:** Gilang  
**Design Review:** Davina dan Faris  
**QA Review:** Faris  

## 1. Reason

Gate A v1.0 menetapkan Figma Project FAISHA sebagai design source. Pekerjaan terbaru diarahkan ke native Penpot. Perubahan ini material karena memengaruhi authoritative source, stable-link governance, native node IDs, handoff, traceability, review workflow dan existing Wave 0 artifacts.

## 2. Proposed Decision

1. Penpot menjadi authoritative production design source untuk Gate C setelah CR disetujui.
2. Figma dipertahankan sebagai `LEGACY / VISUAL REFERENCE` sampai migration closure selesai.
3. Custom Stable IDs dari approved planning registry dipertahankan.
4. Seluruh native Penpot UUID dari Wave 0 sebelumnya tidak dipakai pada fresh production build.
5. Previous Wave 0 component/frame/prototype artifacts menjadi `SUPERSEDED — REFERENCE ONLY` setelah effective date CR.
6. Fresh build mencakup `R1/P0`, `R1/P0-CONDITIONAL`, dan `R1/LITE`: 88 base screens dan 704 bilingual/breakpoint frames.

## 3. Impact

| Area | Impact |
|---|---|
| Governance | Gate A tool decision harus diperbarui; evidence links pindah ke Penpot. |
| Design IDs | Custom IDs retained; all production native UUIDs reminted only on fresh objects. |
| Delivery | Frontend stories remain blocked until new references and RTM exist. |
| QA | Previous Wave 0 structural QA tidak dapat dijadikan acceptance evidence untuk fresh package. |
| Timeline | Native rebuild, parity review and 704-frame materialization add delivery effort. |
| Data/Security | No production data or credentials are involved in the design migration. |
| Cost | Controlled TBD; no finance amount is stated in this document. |

## 4. Dependencies

- Fresh Penpot file/workspace availability.
- Exact hashed planning frame and component registries.
- Final font/icon/token decisions.
- Product Master, claims, Crystal and provider closures.
- Bilingual copy and Gate E legal/privacy closure.

## 5. Rollback

Until approval/effective date, Gate A Figma source remains authoritative. If the Penpot migration is cancelled or fails acceptance, rollback is to Gate A Figma source; custom Stable IDs and source reference registry remain reusable. No previous native Penpot UUID becomes authoritative by rollback.

## 6. Regression Evidence Required

- 88/88 base screens selected from approved scope labels.
- 704/704 exact frame Stable IDs materialized.
- 171/171 component Stable IDs imported.
- Native UUID uniqueness and zero duplicate variant combinations.
- 27/27 visual source SHA verification.
- 8/8 prototype flows complete.
- ID/EN text stress and 360/768/1024/1440 responsive QA.
- Accessibility and source traceability evidence.

## 7. Approval Record

| Authority | Decision | Date / Evidence |
|---|---|---|
| Davina — Final business/brand | PENDING | |
| Julian — Program/change control | PENDING | |
| Gilang — Technical evaluation | PENDING | |
| Faris — Design/QA review | PENDING | |

**Effective Date:** `PENDING_APPROVAL`  
**Change result:** `NOT EFFECTIVE` until all required approval fields are recorded.
