# ITS FAISHA™ — Gate C Design Blocker Register

**Version / Status:** v0.9.1 / ACTIVE BLOCKER REGISTER  
**Tanggal:** 2026-08-18  
**Gate verdict:** `NOT PASSED — FRONTEND NOT READY FOR DEVELOPMENT`

| Blocker ID | Severity / Status | Condition | Owner | Closure evidence | Impact |
|---|---|---|---|---|---|
| BLOCK-GC-DES-001 | CRITICAL / OPEN | Penpot authoritative source belum disahkan melalui formal Change Request yang menggantikan Gate A Figma source. | Davina / Julian | Approved `CR-GC-DESIGN-001` dengan effective date, impact, rollback dan updated traceability. | Seluruh package tetap CANDIDATE; Figma belum sah dinyatakan superseded. |
| BLOCK-GC-DES-002 | CRITICAL / OPEN | Fresh native Penpot production file, page IDs, frame UUIDs dan component UUIDs belum dibuat. | Gilang | Fresh file + registries + native UUID evidence; previous Wave 0 tidak digunakan. | Tidak ada frame/component yang boleh `READY_FOR_DEVELOPMENT`. |
| BLOCK-GC-DES-003 | RESOLVED IN v0.9.1 | Exact Complete Frame Inventory telah dimaterialisasi. | Gilang / Julian | 103 base screens, 824 planned frames, 88 in-scope base screens dan 704 R1 frames tervalidasi dari workbook SHA `7d057e028a2c820eaa27da2749077d2a3e0acf143c100d6e0e2a64b503776001`. | Documentation/materialization defect closed; native object coverage masih berada pada BLOCK-GC-DES-002. |
| BLOCK-GC-DES-004 | HIGH / OPEN | 171 native components, variants dan complete states belum dibangun ulang; exact component source bytes belum tersedia dalam package. | Gilang / Faris | 171 exact component records imported; native variants/states QA passes; zero duplicate combinations/detached exceptions. | Component library belum production-ready. |
| BLOCK-GC-DES-005 | HIGH / OPEN | Final fonts, licenses, icon library, semantic colors, radius dan shadows belum approved. | Davina / Faris / Gilang | Foundation approval record + license refs + AA contrast evidence. | Visual parity dan frontend token lock belum final. |
| BLOCK-GC-DES-006 | HIGH / OPEN | Approved bilingual ID/EN production copy belum lengkap. | Revyna / Davina / Faris | Copy IDs, parity review, phrase/claim approval and stress-test evidence. | Text geometry dan content lock belum final. |
| BLOCK-GC-DES-007 | HIGH / OPEN | Product Master, product mapping, price/SKU/stock/claims/assets belum approved. | Davina / Faris / Gusna | Full Commercial Product Master and claim/evidence references. | PDP/checkout tetap `DRAFT_NON_PURCHASABLE` atau blocked. |
| BLOCK-GC-DES-008 | HIGH / OPEN | Crystal catalog/matrix/R&D-QC/compatibility/stock evidence belum lengkap. | Davina / Ais / Faris / Julian | Approved catalog, matrix, evidence register, assembly/QC and stock state. | Crystal configuration/checkout tidak dapat diaktifkan. |
| BLOCK-GC-DES-009 | HIGH / OPEN | Payment, shipping, transactional email dan observability provider belum production-approved. | Faris / Julian / Davina | Vendor/contract/data location/security/credential/sandbox test evidence. | Live checkout/integration tetap disabled. |
| BLOCK-GC-DES-010 | HIGH / OPEN | Privacy, consent, legal and claims text Gate E belum approved. | Julian / Davina / independent reviewer | Gate E approval and linked copy versions. | Closed beta/public release blocked. |
| BLOCK-GC-DES-011 | HIGH / OPEN | Asset rights, consent, provenance and final alt text belum lengkap. | Davina / Revyna / Faris | Asset register with rights/releases/alt ownership. | Affected images cannot be published. |
| BLOCK-GC-DES-012 | HIGH / OPEN | Native prototype interactions belum dibuat dan diuji pada 8 flows. | Gilang / Faris | Run all flows in Penpot; record entry UUID, interaction IDs, focus and recovery evidence. | Prototype specification ada; runnable native prototype belum ada. |
| BLOCK-GC-DES-013 | HIGH / OPEN | P0 Requirement IDs, GitHub tickets and Test IDs belum terhubung. | Gilang / Faris / Julian | Completed RTM for every P0 requirement. | Frontend sprint commitment blocked. |
| BLOCK-GC-DES-014 | HIGH / OPEN | Final Design Owner approval belum direkam. | Davina / Faris | Approval record referencing package version and Penpot release snapshot. | Gate C cannot pass. |
| BLOCK-GC-DES-015 | HIGH / DECISION NEEDED | Approved R1 requires 12 structured-choice questions, tetapi Complete Frame Inventory v1.0 hanya memuat seven question-layer rows `FAI-SCR-047`–`053`. | Davina / Faris / Gilang / Julian | Approved `DN-GC-001` selecting 12 unique page records or an explicit 12-question-to-seven-template mapping; updated inventory/RTM if counts change. | Question-flow parity dan final frame count cannot be certified. |
| BLOCK-GC-DES-016 | HIGH / DECISION NEEDED | Inventory tidak memuat dedicated Crystal Configuration base page, sedangkan R1 journey membutuhkan controlled configuration and one-swap state. | Davina / Ais / Faris / Gilang | Approved `DN-GC-002`: component/state treatment within existing screens or approved new base-screen record with updated counts. | Crystal flow traceability belum final; no extra ID may be invented. |

## Resolution recorded in v0.9.1

`BLOCK-GC-DES-003` ditutup sebagai **documentation/materialization blocker**. Package kini memuat:

- 103 exact source-derived base-screen records.
- 824 deterministic planned frame Stable IDs.
- 88 exact R1 build base-screen records.
- 704 exact R1 frame Stable IDs.
- 15 controlled excluded/reference screens dan 120 frame variants.
- 88-row base-screen RTM template dengan exact 8 frame Stable IDs per row.

Penutupan ini tidak menyatakan bahwa native Penpot objects atau UUIDs sudah dibuat.

## Exit rule

Gate C hanya dapat dinyatakan passed ketika tidak ada Critical blocker, seluruh High blocker yang memengaruhi frame terkait sudah closed, `DN-GC-001` dan `DN-GC-002` telah diputuskan, native Penpot registries lengkap, dan Design Owner approval direkam. Development approval Gate A tidak menggantikan Gate C atau Go-Live approval.
