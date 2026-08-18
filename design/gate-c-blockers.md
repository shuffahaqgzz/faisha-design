# ITS FAISHA™ — Gate C Design Blocker Register

**Version / Status:** v0.9 / ACTIVE BLOCKER REGISTER  
**Tanggal:** 18 Agustus 2026  
**Gate verdict:** `NOT PASSED — FRONTEND NOT READY FOR DEVELOPMENT`

| Blocker ID | Severity | Condition | Owner | Closure evidence | Impact |
|---|---|---|---|---|---|
| BLOCK-GC-DES-001 | CRITICAL | Penpot authoritative source belum disahkan melalui formal Change Request yang menggantikan Gate A Figma source. | Davina / Julian | Approved CR-GC-DESIGN-001 dengan effective date, impact, rollback dan updated traceability. | Seluruh package tetap CANDIDATE; Figma belum sah dinyatakan superseded. |
| BLOCK-GC-DES-002 | CRITICAL | Fresh native Penpot production file, page IDs, frame UUIDs dan component UUIDs belum dibuat. | Gilang | Fresh file + registries + native UUID evidence; previous Wave0 tidak digunakan. | Tidak ada frame/component yang boleh Ready for Development. |
| BLOCK-GC-DES-003 | HIGH | 704 frame records belum dimaterialisasi dari exact hashed upstream registry ke fresh native build. | Gilang / Julian | Run materialization tool against exact SHA256 source; verify 88 base screens / 704 frames. | Stable IDs tetap referenced, tetapi native object coverage belum terbukti. |
| BLOCK-GC-DES-004 | HIGH | 171 native components, variants dan complete states belum dibangun ulang. | Gilang / Faris | 171 component records imported; native variants/states QA passes; zero duplicate combinations/detached exceptions. | Component library belum production-ready. |
| BLOCK-GC-DES-005 | HIGH | Final fonts, licenses, icon library, semantic colors, radius dan shadows belum approved. | Davina / Faris / Gilang | Foundation approval record + license refs + AA contrast evidence. | Visual parity dan CSS token lock belum final. |
| BLOCK-GC-DES-006 | HIGH | Approved bilingual ID/EN production copy belum lengkap. | Revyna / Davina / Faris | Copy IDs, parity review, phrase/claim approval and stress test evidence. | Text geometry dan content lock belum final. |
| BLOCK-GC-DES-007 | HIGH | Product Master, product mapping, price/SKU/stock/claims/assets belum approved. | Davina / Faris / Gusna | Full Commercial Product Master and claim/evidence references. | PDP/checkout tetap DRAFT_NON_PURCHASABLE atau blocked. |
| BLOCK-GC-DES-008 | HIGH | Crystal catalog/matrix/R&D-QC/compatibility/stock evidence belum lengkap. | Davina / Ais / Faris / Julian | Approved catalog, matrix, evidence register, assembly/QC and stock state. | Crystal configuration/checkout tidak dapat diaktifkan. |
| BLOCK-GC-DES-009 | HIGH | Payment, shipping, transactional email dan observability provider belum production-approved. | Faris / Julian / Davina | Vendor/contract/data location/security/credential/sandbox test evidence. | Live checkout/integration tetap disabled. |
| BLOCK-GC-DES-010 | HIGH | Privacy, consent, legal and claims text Gate E belum approved. | Julian / Davina / independent reviewer | Gate E approval and linked copy versions. | Closed beta/public release blocked. |
| BLOCK-GC-DES-011 | HIGH | Asset rights, consent, provenance and final alt text belum lengkap. | Davina / Revyna / Faris | Asset register with rights/releases/alt ownership. | Affected images cannot be published. |
| BLOCK-GC-DES-012 | HIGH | Native prototype interactions belum dibuat dan diuji pada 8 flows. | Gilang / Faris | Run all flows in Penpot; record entry UUID, interaction IDs, focus and recovery evidence. | Prototype specification ada, runnable native prototype belum ada. |
| BLOCK-GC-DES-013 | HIGH | P0 Requirement IDs, GitHub tickets and Test IDs belum terhubung. | Gilang / Faris / Julian | Completed RTM for every P0 requirement. | Frontend sprint commitment blocked. |
| BLOCK-GC-DES-014 | HIGH | Final Design Owner approval belum direkam. | Davina / Faris | Approval record referencing package version and Penpot release snapshot. | Gate C cannot pass. |

## Exit rule

Gate C hanya dapat dinyatakan passed ketika tidak ada Critical blocker, seluruh High blocker yang memengaruhi frame terkait sudah closed, native Penpot registries lengkap, dan Design Owner approval direkam. Development approval Gate A tidak menggantikan Gate C atau Go-Live approval.
