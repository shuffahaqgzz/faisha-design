# ITS FAISHA™ — DESIGN.md
## Gate C Penpot Production Design, Frontend Contract & Governance Package

| Metadata | Value |
|---|---|
| Document ID | FAISHA-GC-DESIGN-01 |
| Version / Status | v0.9.1 / APPROVAL CANDIDATE — COMPLETE PAGE REGISTER MATERIALIZED — NATIVE PENPOT BUILD PENDING |
| Prepared Date | 2026-08-18 |
| Intended repository location | `/DESIGN.md` in `shuffahaqgzz/faisha-digital-ecosystem` |
| Controlled approval store | Project Folder GDrive |
| Target production design source | Penpot — CANDIDATE AUTHORITATIVE after CR approval |
| Existing approved design source | Figma Project FAISHA — remains authoritative until `CR-GC-DESIGN-001` becomes effective |
| Master planning inventory | 103 base screens / 824 planned ID–EN breakpoint frames |
| Current build commitment | 88 base screens / 704 frames |
| Controlled exclusion/reference | 15 base screens / 120 frames |
| Languages | Bahasa Indonesia and English |
| Breakpoints | 360, 768, 1024, 1440 |
| Owner / Final Approver | Davina |
| Custodian | Julian |
| Technical / UX execution | Gilang |
| Design review | Davina and Faris |
| QA | Faris |
| Content / localization | Revyna |
| Classification | Confidential & Proprietary |

> **Gate verdict:** `NOT PASSED — FRONTEND NOT READY FOR DEVELOPMENT`. The 103-row page register and 704 R1 frame Stable IDs are now materialized. This does not claim that native Penpot objects, native UUIDs, exact component records, final content, approvals or production evidence already exist.

## 1. Purpose

`DESIGN.md` is the combined engineering and Gate C governance contract for the ITS FAISHA™ R1 frontend. It translates approved product, assessment, commerce, safety, privacy and visual sources into:

1. Frontend stories and acceptance criteria.
2. Complete page inventory and explicit build treatment.
3. Production component, variant, state and responsive contracts.
4. Prototype flow specifications.
5. Stable ID and native UUID governance.
6. Machine-readable registries for screens, frames, components, flows, tokens, evidence and traceability.
7. Gate C blockers, decisions needed, approval and change control.

This package does not replace Gate A, Gate B, Gate E–G, Product Master, controlled Finance records or native Penpot execution evidence.

## 2. Source, version and status

### 2.1 Source hierarchy

1. Source that explicitly states `Supersedes`.
2. Gate A Final Owner Decision Record v1.0.
3. Approved Gate B Owner decisions and complete development baseline.
4. Approved/latest Gate C–G baseline.
5. Phase 1 v1.1 for R1 scope, access and result structure.
6. Volume III for implementation, data, security, QA and operations where not superseded by Gate A.
7. Volume I and Phase 2 for vision/future release.
8. Volume II, boards, storyboards and original PNGs as design reference.
9. Brainstorming/research as analysis, not decision.

### 2.2 Package source

The page register is derived directly from:

- `source/Complete Frame Inventory v1.0.xlsx`
- Sheet/range: `Sheet1!A1:N104`
- SHA256: `7d057e028a2c820eaa27da2749077d2a3e0acf143c100d6e0e2a64b503776001`
- 103 data rows, 14 source columns
- No blank source fields
- No duplicate `Base ID`
- `Seq` 1–103 continuous
- `Base ID` matches `FAI-SCR-{SEQ3}`

Normalized JSON and CSV derivatives are included for deterministic tooling. They do not silently modify source fields.

## 3. Confirmed task directions

| Decision | Selected direction | Package treatment | Governance status |
|---|---|---|---|
| 1A — Design source | Penpot authoritative; Figma reference | `CR-GC-DESIGN-001`; no silent supersession | CANDIDATE until approval |
| 2B — Scope | `R1/P0` + `R1/P0-CONDITIONAL` + `R1/LITE` | 88 base screens / 704 frames | DEVELOPMENT BASELINE INPUT |
| 3C — Document function | Engineering contract + Gate C governance | One `DESIGN.md` plus registries | CANDIDATE PACKAGE |
| 4B — Visual parity | Pixel parity at source viewport; responsive parity elsewhere | Source SHA registry and reflow rules | DEVELOPMENT BASELINE |
| 5A — IDs | External registries canonical | All 824 planning IDs and 704 R1 IDs materialized; native UUID pending | CONTROLLED |
| 6B — Existing Wave 0 | Rebuild from scratch | Previous native objects are not imported | CR REQUIRED |
| 7B — Output | `DESIGN.md` plus supporting files | Full package and validation evidence | COMPLETE AS SPECIFICATION |

## 4. Facts

- Gate A v1.0 approves the R1 full-custom stack: Next.js, React, TypeScript, NestJS modular monolith, managed PostgreSQL with production data in Indonesia, Payload CMS, Medusa Commerce and PWA.
- Gate A currently names Figma Project FAISHA as design source; therefore Penpot cannot be declared approved without a formal Change Request.
- The supplied inventory contains 103 base screens and exactly 824 planned variants when each screen is expanded to two languages and four breakpoints.
- The selected 2B labels produce exactly 88 base screens and 704 frame variants.
- Fifteen base screens and 120 variants remain controlled exclusions or references.
- Twenty-seven original PNG references remain byte-preserved and hash-registered.
- All current native Penpot file/page/frame/component/interaction UUIDs remain pending.
- Exact 171-component source records are not present in this package; only the existing component contract is retained.
- Approved R1 requires 12 structured-choice assessment questions, while the inventory contains seven question-layer rows. This is an unresolved source conflict, not permission to invent five additional IDs.
- The inventory does not contain a dedicated Crystal Configuration page. The final page/component model remains a controlled decision.

## 5. Controlled TBDs and Decisions Needed

### 5.1 Controlled TBDs

- Formal approval and effective date of `CR-GC-DESIGN-001`.
- Fresh Penpot file ID, page UUIDs, component UUIDs, frame UUIDs and interaction IDs.
- Exact component inventory source and 171-record materialization.
- Final font families, licenses, semantic state colors, radius, shadows and icon library.
- Approved ID/EN production copy and legal text.
- Full Product Master, mapping, stock, claims and media rights.
- Crystal catalog, matrix, evidence, compatibility and stock.
- Payment, shipping, transactional email and observability providers.
- Requirement IDs, GitHub ticket IDs, Test IDs and final Design Owner approval.

### 5.2 Decision Needed

See [`design/decision-needed-register.md`](design/decision-needed-register.md).

- `DN-GC-001`: decide how 12 approved runtime questions map to seven current question-layer screen rows, or approve an inventory revision.
- `DN-GC-002`: decide whether Crystal Configuration is a component/state flow inside existing result/PDP screens or a new base page.

No additional page or frame ID is created until the relevant decision is approved.

## 6. Scope boundary

### 6.1 Included current build envelope

- Global shell, Home, returning Home, The Journey, About, support, FAQ, search and legal/trust pages.
- Community Lite and public Journal Lite.
- Shop, ritual overview, Morning Ritual, conditional Focus Ritual and Davina Signature collection.
- Conditional PDP, cart, checkout, payment, order and shipping/returns pages.
- Assessment landing, privacy/how-it-works, resume, question-layer templates, processing and guest preview.
- Registration/auth, core result, recommendation, Crystal result/state contract and ritual.
- Dashboard Lite, result, ritual, order, profile, consent, privacy and security.
- Internal assessment/order/unlock administration.
- Shared loading, empty, error, success, locked, consent, overlay, 404 and offline states.

### 6.2 Excluded or reference only

- Home, Sleep and Soul Ritual extended landing pages.
- Ritual-set composer.
- Share Result extended page.
- Advanced Soul Petals ledger/overview and public tiers.
- Wishlist and Event/Deep Talk P1 pages.
- Full Academy module pages.
- Private My Journal editor/history and raw-journal AI processing.
- Full Community member feed.
- Open-ended Davina AI, marketplace and native app.

The exact excluded list is in `design/excluded-reference-screen-register.*`.

## 7. Fresh Penpot production file architecture

| Order | Page | Purpose | Initial status |
|---:|---|---|---|
| 00 | `00_PACKAGE_CONTROL` | Version, approval, source hierarchy, change and release snapshot | PLANNED |
| 01 | `01_SOURCE_REFERENCE` | R01–R27 exact references, crop/focal notes and deviation log | PLANNED |
| 02 | `02_FOUNDATIONS` | Color, type, layout, motion and icon foundations | PLANNED |
| 03 | `03_COMPONENT_LIBRARY` | Native components, variants, states and documentation | PLANNED |
| 04 | `04_R1_PUBLIC_TRUST` | Global, public, legal, support, Community Lite and Journal Lite | PLANNED |
| 05 | `05_R1_COMMERCE_RITUAL` | Shop, ritual, PDP, cart, checkout and orders | PLANNED |
| 06 | `06_R1_ASSESSMENT_RESULT` | Assessment, preview, result, recommendation and Crystal | PLANNED |
| 07 | `07_R1_IDENTITY_DASHBOARD` | Auth, Dashboard Lite, result, ritual, orders and privacy | PLANNED |
| 08 | `08_R1_ADMIN_STATES` | Admin exception and shared state libraries | PLANNED |
| 09 | `09_PROTOTYPE` | Eight primary and recovery flows | PLANNED |
| 10 | `10_HANDOFF_QA` | Registries, RTM, QA, approvals and release evidence | PLANNED |

No native page ID is stated until the page exists.

## 8. Registry model

### 8.1 Canonical files

| Registry | Records | Purpose |
|---|---:|---|
| `design/base-screen-registry.json` | 103 base screens | Complete source-derived page register |
| `design/planned-frame-registry-all.json` | 824 frames | Complete planning Stable-ID register |
| `design/frame-registry.json` | 704 frames | Current R1 build Stable-ID register |
| `design/excluded-reference-screen-register.json` | 15 screens / 120 frames | Controlled exclusion/reference register |
| `design/acceptance-matrix.json` | 30 stories | Exact coverage of all 88 included base screens |
| `design/traceability-template.csv` | 88 rows | One row per included base screen and eight exact frame IDs |

### 8.2 Stable ID contract

- Base screen: `FAI-SCR-{SEQ3}`
- Frame: `FAI-FRM-{AREA}-{SCREEN}-{BREAKPOINT}-{LANG}-{SEQ3}`
- Language order: ID, then EN
- Breakpoint order per language: 360, 768, 1024, 1440
- Native UUID placeholder: `PENDING_NATIVE_CREATION`

Custom Stable IDs remain tool-independent. Native UUIDs are recorded only after actual Penpot objects exist.

## 9. Complete Page Register — 103 source rows

The following table is embedded directly from Complete Frame Inventory v1.0. Scope interpretation is performed separately; source values below are not rewritten.

| Seq | Base ID | Group | Area | Screen | Title (ID) | Title (EN) | Route | Scope | Gate | Source | States | Flow | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FAI-SCR-001 | A — Global, Public & Trust | HOME | LANDING | Beranda Utama | Main Home | / | R1/P0 | Owner/Brand + responsive QA | R01,R22,VOL2-B14 | guest, returning, loading, reduced-motion, error | MAIN,COMMERCE | Hero poster fallback; one primary CTA per section. |
| 2 | FAI-SCR-002 | A — Global, Public & Trust | HOME | RETURNING | Beranda Pengguna Kembali | Returning User Home | / | R1/P0 | Auth + consented personalization | R21,R25,VOL2-B14/B38 | authenticated, incomplete-assessment, saved-result, order-state | RETURNING | Login state replaces generic CTA with Continue/My Journey. |
| 3 | FAI-SCR-003 | A — Global, Public & Trust | JOURNEY | LANDING | The Journey of You | The Journey of You | /the-journey | R1/P0 | Owner/IP + claims approval | R17,R18,VOL2-B15 | default, expanded, reduced-motion | MAIN | Use Board 14 / Visual B as final visual direction. |
| 4 | FAI-SCR-004 | A — Global, Public & Trust | JOURNEY | PYRAMID | Detail Self-Alignment Pyramid | Self-Alignment Pyramid Detail | /the-journey#pyramid | R1/P0 | Owner/IP + accessibility QA | R17,R18,VOL2-B15 | collapsed, expanded, focus, selected | MAIN | Desktop pyramid becomes vertical stepper on small screens. |
| 5 | FAI-SCR-005 | A — Global, Public & Trust | ABOUT | BRAND | Tentang ITS FAISHA | About ITS FAISHA | /about | R1/P0 | Legal identity + claim evidence | R19,VOL2-B17 | default, returning-cta | TRUST | Use ITS FAISHA™; do not use ®. |
| 6 | FAI-SCR-006 | A — Global, Public & Trust | ABOUT | FOUNDER | Kisah Founder | Founder Story | /about/founder | R1/P0 | Founder portrait/copy approval | R19,VOL2-B17 | summary, expanded, media-error | TRUST | Long-form expand; portrait/quote/timeline require alt text. |
| 7 | FAI-SCR-007 | A — Global, Public & Trust | SUPPORT | LANDING | Hubungi & Dukungan | Contact & Support | /contact | R1/P0 | Support owner + channel/SLA approval | R20,VOL2-B18 | default, authenticated-prefill, loading | SUPPORT | Channel shortcuts, FAQ, response expectation. |
| 8 | FAI-SCR-008 | A — Global, Public & Trust | SUPPORT | FORM | Form Kontak & Partnership | Contact & Partnership Form | /contact/form | R1/P0 | Routing taxonomy + privacy approval | R20,VOL2-B18 | default, conditional-fields, validation-error, submitting | SUPPORT | Order support asks order ID only after authenticated/verified context. |
| 9 | FAI-SCR-009 | A — Global, Public & Trust | SUPPORT | SUCCESS | Konfirmasi Tiket Dukungan | Support Ticket Confirmation | /contact/success | R1/P0 | Ticket/reference integration | VOL2-B18 | success, email-pending, recovery | SUPPORT | Display ticket/reference and next step. |
| 10 | FAI-SCR-010 | A — Global, Public & Trust | FAQ | LANDING | Pertanyaan Umum | Frequently Asked Questions | /faq | R1/P0 | Content owner approval | R20,R04,VOL2-B18/B26 | default, search, accordion-open, no-result | TRUST,COMMERCE | Separate product, shipping, assessment, account categories. |
| 11 | FAI-SCR-011 | A — Global, Public & Trust | COMMUNITY | LITE | Beautiful Soul Community Lite | Beautiful Soul Community Lite | /community | R1/LITE | Moderation/ops readiness + active destination | R15,VOL2-B33 | visitor, returning-member, event-empty | RELATIONSHIP | R1 landing only; full internal feed remains future scope. |
| 12 | FAI-SCR-012 | A — Global, Public & Trust | JOURNAL | LANDING | Beautiful Soul Journal | Beautiful Soul Journal | /journal | R1/LITE | Content model + SEO approval | R16,VOL2-B35 | default, category-filtered, empty | RELATIONSHIP | Public editorial content; clearly separate from private journal. |
| 13 | FAI-SCR-013 | A — Global, Public & Trust | JOURNAL | ARTICLE | Artikel Journal | Journal Article | /journal/[slug] | R1/LITE | Content/claim + SEO approval | R16,VOL2-B35 | default, long-form, related-content-empty | RELATIONSHIP | Readable 65–75 character line length. |
| 14 | FAI-SCR-014 | A — Global, Public & Trust | SEARCH | RESULTS | Hasil Pencarian | Search Results | /search | R1/P0 | Search index/taxonomy ready | R14,VOL2-B12 | default, loading, filters-applied, partial-result | DISCOVERY | Return relevant products and content with transparent filters. |
| 15 | FAI-SCR-015 | A — Global, Public & Trust | SEARCH | NORESULT | Pencarian Tanpa Hasil | Search No Results | /search | R1/P0 | Search recovery copy approval | VOL2-B12/B13 | zero-result, typo-suggestion, category-recovery | DISCOVERY | Always provide recovery paths. |
| 16 | FAI-SCR-016 | A — Global, Public & Trust | LEGAL | PRIVACY | Privasi, Consent & Preference | Privacy, Consent & Preferences | /privacy | R1/P0 | Gate E privacy/legal approval | VOL2-B13,GA-A05/A06 | default, consent-accept, consent-reject, preference-saved | TRUST | Reject must be as easy as accept; no prechecked marketing. |
| 17 | FAI-SCR-017 | A — Global, Public & Trust | LEGAL | TERMS | Syarat & Ketentuan | Terms & Conditions | /terms | R1/P0 | Legal approval | MASTER-R1 | default, updated-version | TRUST,COMMERCE | Version/effective date visible. |
| 18 | FAI-SCR-018 | A — Global, Public & Trust | LEGAL | SHIPPING | Pengiriman, Retur & Refund | Shipping, Returns & Refunds | /shipping-returns | R1/P0-CONDITIONAL | Vendor + operations + finance approval | R04,R20,VOL2-B26/B27 | default, policy-updated, unavailable-region | COMMERCE | Do not publish unsupported estimates. |
| 19 | FAI-SCR-019 | B — Commerce & Rituals | SHOP | ALL | Semua Produk | Shop All | /shop | R1/P0 | Product Master metadata + visual QA | R11,R14,VOL2-B20 | default, loading, filters, sort, pagination | COMMERCE | Purchasable CTA remains conditional until Product Master/vendor gates close. |
| 20 | FAI-SCR-020 | B — Commerce & Rituals | SHOP | FILTER | Filter & Urutkan | Filter & Sort | /shop | R1/P0 | Taxonomy/index ready | R14,VOL2-B12/B20 | drawer-open, chips-applied, reset, no-result | COMMERCE | Mobile bottom sheet; apply/result count always visible. |
| 21 | FAI-SCR-021 | B — Commerce & Rituals | RITUAL | OVERVIEW | Semua Ritual | All Rituals | /rituals | R1/P0 | Ritual taxonomy + content approval | R01,R22,VOL2-B14/B21 | default, recommended, coming-soon | COMMERCE,MAIN | Morning, Focus, Home, Sleep, Soul. |
| 22 | FAI-SCR-022 | B — Commerce & Rituals | RITUAL | MORNING | Morning Ritual | Morning Ritual | /rituals/morning | R1/P0 | Product availability + claims approval | R06,VOL2-B21/B22 | default, routine-selected, bundle-summary, unavailable-item | COMMERCE | Routine remains usable without buying entire set. |
| 23 | FAI-SCR-023 | B — Commerce & Rituals | RITUAL | FOCUS | Focus Ritual | Focus Ritual | /rituals/focus | R1/P0-CONDITIONAL | Product availability + claims approval | R07,VOL2-B21/B22 | default, routine-selected, coming-soon | COMMERCE | May remain coming soon until product data final. |
| 24 | FAI-SCR-024 | B — Commerce & Rituals | RITUAL | HOME | Home Ritual | Home Ritual | /rituals/home | R1/EXTENDED | Product availability + safety copy | R03,VOL2-B21/B23 | default, room-selected, safety-open | COMMERCE | Candle/diffuser/textile safety required. |
| 25 | FAI-SCR-025 | B — Commerce & Rituals | RITUAL | SLEEP | Sleep Ritual | Sleep Ritual | /rituals/sleep | R1/EXTENDED | Product availability + safety/claims approval | R02,R10,VOL2-B21/B23 | default, sleep-variant, safety-open | COMMERCE | Non-medical sleep language only. |
| 26 | FAI-SCR-026 | B — Commerce & Rituals | RITUAL | SOUL | Soul Ritual | Soul Ritual | /rituals/soul | R1/EXTENDED | Ingredient/content approval | R08,R12,VOL2-B21/B24 | default, moment-selected, prompt-save | COMMERCE,RELATIONSHIP | Content remains valuable without purchase. |
| 27 | FAI-SCR-027 | B — Commerce & Rituals | SIGNATURE | COLLECTION | Davina Signature Collection | Davina Signature Collection | /davina-signature | R1/P0 | Six musk + product mapping + compliance | R09,VOL2-B25 | anonymous, assessed, format-selected, crystal-info-open | COMMERCE,ASSESSMENT | Six directions: Amber, Vanilla, Terra, Cashmere, Sea Salt, Vetiver. |
| 28 | FAI-SCR-028 | B — Commerce & Rituals | PDP | SIMPLE | Detail Produk Sederhana | Simple Product Detail | /product/[slug] | R1/P0-CONDITIONAL | Full Product Master + vendor gates | R04,VOL2-B26 | default, gallery, qty-changed, sticky-cta | COMMERCE | No enabled purchase until required product data/approval is complete. |
| 29 | FAI-SCR-029 | B — Commerce & Rituals | PDP | VARIANT | Detail Produk Varian | Variant Product Detail | /product/[slug] | R1/P0-CONDITIONAL | Variant/SKU/stock mapping | R04,R09,VOL2-B26 | default, option-missing, option-valid, variant-unavailable | COMMERCE | Add-to-cart disabled until required options valid. |
| 30 | FAI-SCR-030 | B — Commerce & Rituals | PDP | RECOMMENDED | Produk yang Direkomendasikan | Recommended Product Detail | /product/[slug]?match=1 | R1/P0-CONDITIONAL | Assessment mapping + stock-aware alternative | R13,VOL2-B25/B26 | recommended, explanation-open, alternative-shown | MAIN,COMMERCE | Generic view remains complete; recommendation is explainable. |
| 31 | FAI-SCR-031 | B — Commerce & Rituals | PDP | PREORDER | Status Pre-Order | Pre-Order Product State | /product/[slug] | R1/P0-CONDITIONAL | PO timeline + operations approval | VOL2-B20/B26 | preorder, acknowledgement-unchecked, acknowledgement-checked | COMMERCE | Timeline acknowledgement required before add-to-cart. |
| 32 | FAI-SCR-032 | B — Commerce & Rituals | PDP | OUTOFSTOCK | Stok Habis & Alternatif | Out of Stock & Alternatives | /product/[slug] | R1/P0 | Inventory source + alternative rules | VOL2-B20/B26 | out-of-stock, notify-optin, alternative-available | COMMERCE | Never show unavailable product as ready stock. |
| 33 | FAI-SCR-033 | B — Commerce & Rituals | BUNDLE | COMPOSER | Penyusun Ritual Set | Ritual Set Composer | /bundle/[slug] | R1/EXTENDED | Bundle product rules + finance approval | R02,R03,R06,R07,VOL2-B26 | default, selection-incomplete, summary, invalid-combination | COMMERCE | Summary, stock and price update after every change. |
| 34 | FAI-SCR-034 | B — Commerce & Rituals | CART | DEFAULT | Keranjang | Cart | /cart | R1/P0-CONDITIONAL | Commerce adapter/sandbox ready | VOL2-B27 | default, quantity-updated, coupon-error, recalculating | COMMERCE | Preserve cart across payment failure. |
| 35 | FAI-SCR-035 | B — Commerce & Rituals | CART | EMPTY | Keranjang Kosong | Empty Cart | /cart | R1/P0 | Recovery content ready | VOL2-B27/B13 | empty, recommended-products, session-expired | COMMERCE | Offer ritual/shop recovery, not a dead end. |
| 36 | FAI-SCR-036 | B — Commerce & Rituals | CHECKOUT | SHIPPING | Checkout — Kontak & Pengiriman | Checkout — Contact & Shipping | /checkout | R1/P0-CONDITIONAL | Shipping/vendor/privacy approval | VOL2-B27 | guest, authenticated-prefill, address-error, shipping-loading | COMMERCE | Single-column on mobile; no hidden fees. |
| 37 | FAI-SCR-037 | B — Commerce & Rituals | CHECKOUT | PAYMENT | Checkout — Pembayaran | Checkout — Payment | /checkout/payment | R1/P0-CONDITIONAL | Payment vendor + sandbox approval | VOL2-B27 | method-default, pending, invalid, unavailable | COMMERCE | Marketing opt-in separate from transaction. |
| 38 | FAI-SCR-038 | B — Commerce & Rituals | CHECKOUT | REVIEW | Checkout — Tinjau Pesanan | Checkout — Review Order | /checkout/review | R1/P0-CONDITIONAL | Final total + policies approved | VOL2-B27 | default, terms-unchecked, total-updated | COMMERCE | Total must reconcile with cart and payment. |
| 39 | FAI-SCR-039 | B — Commerce & Rituals | PAYMENT | PROCESSING | Pembayaran Diproses | Payment Processing | /payment/processing | R1/P0-CONDITIONAL | Gateway callback behavior defined | VOL2-B27 | processing, delayed, duplicate-callback-safe | COMMERCE | Do not allow duplicate submission. |
| 40 | FAI-SCR-040 | B — Commerce & Rituals | PAYMENT | FAILURE | Pembayaran Gagal | Payment Failure | /payment/failure | R1/P0-CONDITIONAL | Recovery/retry policy approved | VOL2-B27 | failed, pending, retrying, alternate-method | COMMERCE | Preserve cart and provide safe retry. |
| 41 | FAI-SCR-041 | B — Commerce & Rituals | ORDER | THANKYOU | Terima Kasih, Beautiful Soul | Thank You, Beautiful Soul | /order/thank-you | R1/P0-CONDITIONAL | Order confirmation + email integration | VOL2-B27 | paid, pending, COD/other, email-delayed | COMMERCE,RETURNING | CTA: View Order / Begin Your Ritual. |
| 42 | FAI-SCR-042 | B — Commerce & Rituals | ORDER | TRACKING | Lacak Pesanan | Order Tracking | /account/orders/[id] | R1/P0-CONDITIONAL | Shipping status integration | VOL2-B27 | confirmed, processing, shipped, delivered, exception | COMMERCE,RETURNING | Clear status, estimate and support path. |
| 43 | FAI-SCR-043 | B — Commerce & Rituals | ORDER | NEXTRITUAL | Ritual Setelah Pembelian | Post-Purchase Next Ritual | /order/[id]/next-ritual | R1/P0 | Purchase-to-ritual mapping | VOL2-B27 | default, unlocked, content-unavailable | RETURNING | Purchase is start of the ritual relationship. |
| 44 | FAI-SCR-044 | C — Assessment & Personalized Result | ASSESS | LANDING | Landing Personal Fragrance Analysis | Personal Fragrance Analysis Landing | /analysis | R1/P0 | Gate B logic/copy + privacy approval | R05,VOL2-B28 | new, returning, campaign-intro, reduced-motion | MAIN,ASSESSMENT | No account required to start. |
| 45 | FAI-SCR-045 | C — Assessment & Personalized Result | ASSESS | HOWITWORKS | Cara Kerja & Privasi Assessment | Assessment How It Works & Privacy | /analysis#how-it-works | R1/P0 | Gate B ethics/disclaimer approval | R05,VOL2-B28 | collapsed, expanded, privacy-open | ASSESSMENT | Explain duration, data purpose, short result and full access. |
| 46 | FAI-SCR-046 | C — Assessment & Personalized Result | ASSESS | RESUME | Lanjutkan Assessment | Resume Assessment | /analysis/resume | R1/P0 | Autosave/session contract ready | R05,VOL2-B28/B29 | resume-found, expired, conflict, no-session | ASSESSMENT | Never lose valid answers without explanation. |
| 47 | FAI-SCR-047 | C — Assessment & Personalized Result | ASSESS | Q1 | Pertanyaan 1 — Identitas | Question 1 — Identity | /analysis/1 | R1/P0 | Gate B question/answer contract locked | VOL2-B29 | unanswered, selected, focus, autosaving, validation-error | ASSESSMENT | One question per viewport; layer: Identity. |
| 48 | FAI-SCR-048 | C — Assessment & Personalized Result | ASSESS | Q2 | Pertanyaan 2 — Emosi | Question 2 — Emotion | /analysis/2 | R1/P0 | Gate B question/answer contract locked | VOL2-B29 | unanswered, selected, focus, autosaving, validation-error | ASSESSMENT | One question per viewport; layer: Emotion. |
| 49 | FAI-SCR-049 | C — Assessment & Personalized Result | ASSESS | Q3 | Pertanyaan 3 — Pola Pikir | Question 3 — Mindset | /analysis/3 | R1/P0 | Gate B question/answer contract locked | VOL2-B29 | unanswered, selected, focus, autosaving, validation-error | ASSESSMENT | One question per viewport; layer: Mindset. |
| 50 | FAI-SCR-050 | C — Assessment & Personalized Result | ASSESS | Q4 | Pertanyaan 4 — Energi | Question 4 — Energy | /analysis/4 | R1/P0 | Gate B question/answer contract locked | VOL2-B29 | unanswered, selected, focus, autosaving, validation-error | ASSESSMENT | One question per viewport; layer: Energy. |
| 51 | FAI-SCR-051 | C — Assessment & Personalized Result | ASSESS | Q5 | Pertanyaan 5 — Perilaku | Question 5 — Behavior | /analysis/5 | R1/P0 | Gate B question/answer contract locked | VOL2-B29 | unanswered, selected, focus, autosaving, validation-error | ASSESSMENT | One question per viewport; layer: Behavior. |
| 52 | FAI-SCR-052 | C — Assessment & Personalized Result | ASSESS | Q6 | Pertanyaan 6 — Kebutuhan | Question 6 — Need | /analysis/6 | R1/P0 | Gate B question/answer contract locked | VOL2-B29 | unanswered, selected, focus, autosaving, validation-error | ASSESSMENT | One question per viewport; layer: Emotional Need. |
| 53 | FAI-SCR-053 | C — Assessment & Personalized Result | ASSESS | Q7 | Pertanyaan 7 — Visi | Question 7 — Vision | /analysis/7 | R1/P0 | Gate B question/answer contract locked | VOL2-B29 | unanswered, selected, focus, autosaving, validation-error | ASSESSMENT | One question per viewport; layer: Vision. |
| 54 | FAI-SCR-054 | C — Assessment & Personalized Result | ASSESS | PROCESSING | Memproses Hasil | Processing Result | /analysis/processing | R1/P0 | Deterministic scoring endpoint ready | VOL2-B30 | processing, ready-early, timeout, retry | ASSESSMENT | 2–5 second expected transition; skippable when ready. |
| 55 | FAI-SCR-055 | C — Assessment & Personalized Result | RESULT | SHORT | Hasil Singkat | Short Result | /analysis/result/preview | R1/P0 | Gate B mapping + approved phrase library | R13,VOL2-B30 | default, partial-data, fallback-copy | ASSESSMENT | Must appear before registration; never paywall short result. |
| 56 | FAI-SCR-056 | C — Assessment & Personalized Result | RESULT | SAVE | Simpan Hasil / Daftar | Save Result / Register Prompt | /analysis/result/save | R1/P0 | Auth/result-token contract ready | VOL2-B30 | default, login-existing, register-new, failure-preserved | ASSESSMENT | Registration failure must not remove result. |
| 57 | FAI-SCR-057 | C — Assessment & Personalized Result | RESULT | SUMMARY | Ringkasan Hasil Lengkap | Full Result Summary | /my-result/[id] | R1/P0 | Entitlement + mapping + AI safety pass | R13,VOL2-B31 | eligible, locked, fallback, stock-warning | ASSESSMENT,RETURNING | Summary first; product CTA after insight. |
| 58 | FAI-SCR-058 | C — Assessment & Personalized Result | RESULT | ARCHETYPE | Detail Aroma Archetype | Aroma Archetype Detail | /my-result/[id]#archetype | R1/P0 | 12 archetype handbook approved | R13,VOL2-B31 | default, explanation-open | ASSESSMENT | Non-diagnostic language. |
| 59 | FAI-SCR-059 | C — Assessment & Personalized Result | RESULT | SCENTPROFILE | Personal Scent Profile | Personal Scent Profile | /my-result/[id]#scent-profile | R1/P0 | Six musk mapping approved | R13,VOL2-B31 | default, preference-edit, retake-info | ASSESSMENT | Do not expose raw internal scores. |
| 60 | FAI-SCR-060 | C — Assessment & Personalized Result | RESULT | CRYSTAL | Crystal Trinity | Crystal Trinity | /my-result/[id]#crystal | R1/P0 | Crystal mapping + claims review | R13,VOL2-B31 | default, meaning-open, disclaimer-open | ASSESSMENT | Symbolic ritual meaning; no certainty claims. |
| 61 | FAI-SCR-061 | C — Assessment & Personalized Result | RESULT | RITUAL | Rekomendasi Ritual Personal | Personal Ritual Recommendation | /my-result/[id]#ritual | R1/P0 | Ritual mapping + content approval | R13,VOL2-B31 | default, saved, unavailable-product | ASSESSMENT,RETURNING | One actionable ritual. |
| 62 | FAI-SCR-062 | C — Assessment & Personalized Result | RESULT | PRODUCT | Rekomendasi Produk | Product Match | /my-result/[id]#product | R1/P0-CONDITIONAL | Product Master + stock-aware mapping | R13,VOL2-B31 | matched, alternative, no-stock, not-purchasable | ASSESSMENT,COMMERCE | AI cannot override deterministic product match. |
| 63 | FAI-SCR-063 | C — Assessment & Personalized Result | RESULT | WHY | Mengapa Ini Direkomendasikan | Why This Recommendation | /my-result/[id]#why | R1/P0 | Reason codes + approved phrase library | R13,VOL2-B31 | collapsed, expanded, fallback | ASSESSMENT | Explain signals in plain language without raw weights. |
| 64 | FAI-SCR-064 | C — Assessment & Personalized Result | RESULT | SHARE | Pratinjau Bagikan Hasil | Share Result Preview | /my-result/[id]/share | R1/EXTENDED | Privacy/share policy + renderer | VOL2-B32 | default-safe, fields-selected, link-created, revoked | ASSESSMENT,REFERRAL | Default includes only archetype + approved descriptors. |
| 65 | FAI-SCR-065 | D — Identity, Dashboard & Relationship | AUTH | LOGIN | Masuk | Login | /login | R1/P0 | Identity/session/security contract | R21,VOL2-B38 | default, submitting, invalid, throttled, locked | AUTH | Accessible recovery and support path. |
| 66 | FAI-SCR-066 | D — Identity, Dashboard & Relationship | AUTH | REGISTER | Daftar | Register | /register | R1/P0 | Consent + identity contract | VOL2-B30/B38 | default, result-linked, validation-error, submitting | AUTH,ASSESSMENT | Minimal data; separate marketing consent. |
| 67 | FAI-SCR-067 | D — Identity, Dashboard & Relationship | AUTH | FORGOT | Lupa Kata Sandi | Forgot Password | /forgot-password | R1/P0 | Email provider/sandbox | VOL2-B38 | default, unknown-email-safe, submitted | AUTH | Avoid account enumeration. |
| 68 | FAI-SCR-068 | D — Identity, Dashboard & Relationship | AUTH | RESET | Atur Ulang Kata Sandi | Reset Password | /reset-password | R1/P0 | Token/session contract | VOL2-B38 | valid-token, expired, weak-password, success | AUTH | Password requirements contextual. |
| 69 | FAI-SCR-069 | D — Identity, Dashboard & Relationship | AUTH | VERIFY | Verifikasi Email | Email Verification | /verify-email | R1/P0 | Verification delivery contract | VOL2-B38 | pending, verified, expired, resent | AUTH | Support resend and result linking. |
| 70 | FAI-SCR-070 | D — Identity, Dashboard & Relationship | AUTH | MERGE | Akun Duplikat / Gabungkan | Duplicate Account / Merge | /account/merge | R1/P0 | Ownership verification + merge SOP | VOL3-B07 | detected, verify-owner, merge-success, manual-support | AUTH | Never merge without verified ownership. |
| 71 | FAI-SCR-071 | D — Identity, Dashboard & Relationship | DASH | HOME | Dashboard Lite | Dashboard Lite | /my-journey | R1/P0 | Result/order/entitlement data contracts | R21,R25,VOL2-B38 | new-user, saved-result, customer, locked-module, loading | RETURNING | P0: welcome, profile, recommendation, Crystal, orders, one ritual, settings. |
| 72 | FAI-SCR-072 | D — Identity, Dashboard & Relationship | DASH | RESULT | Hasil Saya | My Result | /my-journey/result | R1/P0 | Saved result access control | R21,R13,VOL2-B38 | available, locked, expired, retake-eligible | RETURNING | No sensitive data in public cache. |
| 73 | FAI-SCR-073 | D — Identity, Dashboard & Relationship | DASH | RITUAL | Ritual Saya | My Ritual | /my-journey/ritual | R1/P0 | Ritual mapping/content ready | R21,R25,VOL2-B38 | today, saved, completed, unavailable | RETURNING | Completion can be undone where applicable. |
| 74 | FAI-SCR-074 | D — Identity, Dashboard & Relationship | ACCOUNT | ORDERS | Daftar Pesanan | Orders List | /account/orders | R1/P0 | Order API/access control | R21,VOL2-B40 | loading, empty, active, completed, failed | RETURNING,COMMERCE | Self-service status and support. |
| 75 | FAI-SCR-075 | D — Identity, Dashboard & Relationship | ACCOUNT | ORDERDETAIL | Detail Pesanan | Order Detail | /account/orders/[id] | R1/P0 | Order/shipping access control | VOL2-B40 | paid, pending, shipped, refunded, exception | RETURNING,COMMERCE | Reorder only when item is available. |
| 76 | FAI-SCR-076 | D — Identity, Dashboard & Relationship | REWARDS | LEDGER | Ledger Soul Petals | Soul Petals Ledger | /account/rewards | R1/EXTENDED | Finance final + auditable ledger | R21,R24,VOL2-B37/B40 | disabled, ledger-only, empty, earned, reversed | RETURNING | R1 ledger-only; no redemption/value/tier public until approval. |
| 77 | FAI-SCR-077 | D — Identity, Dashboard & Relationship | REWARDS | STORY | Beautiful Soul Rewards Overview | Beautiful Soul Rewards Overview | /rewards | FUTURE/REFERENCE | Finance + reward policy + change request | R23,R24,VOL2-B37 | reference, future-tier, disabled-cta | REFERENCE | Design now; not Ready for Development. Soul Petals nomenclature only. |
| 78 | FAI-SCR-078 | D — Identity, Dashboard & Relationship | ACCOUNT | WISHLIST | Wishlist | Wishlist | /account/wishlist | R1/P1 | Stock/price opt-in behavior | R21,VOL2-B40 | empty, items, out-of-stock, changed-price | RETURNING | Notifications only with opt-in. |
| 79 | FAI-SCR-079 | D — Identity, Dashboard & Relationship | ACCOUNT | PROFILE | Profil & Alamat | Profile & Addresses | /account/profile | R1/P0 | Identity/profile contract | R21,R25,VOL2-B40 | view, edit, validation-error, saved | RETURNING | Email primary ID; phone stored separately. |
| 80 | FAI-SCR-080 | D — Identity, Dashboard & Relationship | ACCOUNT | NOTIFICATIONS | Preferensi Notifikasi | Notification Preferences | /account/notifications | R1/P0 | Email/WA consent rules | VOL2-B13/B40 | default, partial-optin, saved, delivery-warning | RETURNING | Email and WA controlled independently. |
| 81 | FAI-SCR-081 | D — Identity, Dashboard & Relationship | ACCOUNT | PRIVACY | Privasi & Permintaan Data | Privacy & Data Requests | /account/privacy | R1/P0 | Gate E retention/delete/export rules | VOL2-B40,GA-A05 | default, export-request, delete-warning, verify, submitted | RETURNING | Destructive actions require explicit confirmation/re-auth. |
| 82 | FAI-SCR-082 | D — Identity, Dashboard & Relationship | ACCOUNT | SECURITY | Keamanan & Perangkat | Security & Devices | /account/security | R1/P0 | Session/device security contract | VOL2-B38/B40 | sessions, revoke-confirm, password-change, MFA-future | RETURNING | Admin MFA may be separate; user recovery required. |
| 83 | FAI-SCR-083 | D — Identity, Dashboard & Relationship | COMMUNITY | MEMBERHOME | Beranda Member Community | Community Member Home | /community/home | FUTURE/REFERENCE | Moderation, privacy and operations readiness | R25,VOL2-B33/B34 | feed, empty, muted, report-menu | RELATIONSHIP,REFERENCE | Full feed deferred; design retained as future reference. |
| 84 | FAI-SCR-084 | D — Identity, Dashboard & Relationship | COMMUNITY | EVENT | Detail Event / Deep Talk | Event / Deep Talk Detail | /community/events/[slug] | R1/P1 | Host, recording, moderation, platform rules | R15,R25,VOL2-B34 | upcoming, registered, live, replay, cancelled | RELATIONSHIP | Recording consent/timezone/platform clear. |
| 85 | FAI-SCR-085 | D — Identity, Dashboard & Relationship | COMMUNITY | REGISTER | Daftar Community | Community Registration | /community/join | R1/LITE | Active community destination + guidelines | R15,VOL2-B33/B34 | default, terms-unchecked, submitting, success | RELATIONSHIP | Explicit guideline/eligibility acceptance. |
| 86 | FAI-SCR-086 | D — Identity, Dashboard & Relationship | ACADEMY | LANDING | Kursus Gratis Beautiful Soul | Beautiful Soul Free Course | /academy/free-course | R1/P1 | Course content + enrollment integration | R26,VOL2-B36 | visitor, enrolled, capacity-full | RELATIONSHIP | Capacity permitting; not a P0 launch blocker. |
| 87 | FAI-SCR-087 | D — Identity, Dashboard & Relationship | ACADEMY | MODULE | Detail Modul Kursus | Course Module Detail | /academy/course/[slug]/lesson/[id] | FUTURE/REFERENCE | LMS/progress/accessibility readiness | R26,VOL2-B36 | locked, available, in-progress, complete | REFERENCE | Future learning dashboard behavior. |
| 88 | FAI-SCR-088 | D — Identity, Dashboard & Relationship | JOURNAL | PRIVATEHOME | My Journal — Beranda | My Journal — Home | /my-journal | R1/P1-CONDITIONAL | Privacy/access/autosave + no AI raw-journal processing | R27,VOL2-B35/B39 | empty, today, streak, saved-draft, loading | RELATIONSHIP | Private by default; raw journal not sent to AI in R1. |
| 89 | FAI-SCR-089 | D — Identity, Dashboard & Relationship | JOURNAL | EDITOR | Tulis Refleksi | Write Reflection | /my-journal/new | R1/P1-CONDITIONAL | Private storage/autosave/delete rules | R27,VOL2-B35 | draft, autosaving, saved, error-recovered | RELATIONSHIP | No public publish by default. |
| 90 | FAI-SCR-090 | D — Identity, Dashboard & Relationship | JOURNAL | HISTORY | Riwayat & Insight Journal | Journal History & Insights | /my-journal/history | FUTURE/REFERENCE | Privacy + analytics ethics + product decision | R27,VOL2-B39 | empty, history, weekly, monthly | REFERENCE | No inference/AI processing from raw journal in R1. |
| 91 | FAI-SCR-091 | E — Internal Admin P0 | ADMIN | RESULTLIST | Admin — Daftar Hasil Assessment | Admin — Assessment Result List | /admin/results | R1/P0 | RBAC/audit + Gate B data model | MASTER-R1,PHASE1-P0 | loading, empty, filtered, access-denied | ADMIN | No raw sensitive answers in analytics list. |
| 92 | FAI-SCR-092 | E — Internal Admin P0 | ADMIN | RESULTDETAIL | Admin — Detail Hasil Assessment | Admin — Assessment Result Detail | /admin/results/[id] | R1/P0 | RBAC/audit + support workflow | MASTER-R1,PHASE1-P0 | default, fallback-used, complaint-flag, access-denied | ADMIN | Expose only data needed for support/review. |
| 93 | FAI-SCR-093 | E — Internal Admin P0 | ADMIN | ORDERLIST | Admin — Daftar Pesanan | Admin — Order List | /admin/orders | R1/P0 | RBAC + commerce adapter | MASTER-R1,PHASE1-P0 | loading, empty, filtered, integration-error | ADMIN | Operational status and exception visibility. |
| 94 | FAI-SCR-094 | E — Internal Admin P0 | ADMIN | ORDERDETAIL | Admin — Detail Pesanan & Unlock | Admin — Order & Unlock Detail | /admin/orders/[id] | R1/P0 | RBAC/audit + entitlement reconciliation | MASTER-R1,PHASE1-P0 | paid, pending, unlock-success, unlock-failure, refund | ADMIN | Manual recovery requires actor, reason and timestamp. |
| 95 | FAI-SCR-095 | F — Shared System-State Frames | STATE | LOADING | Library Loading & Skeleton | Loading & Skeleton Library | system://loading | R1/P0 | Component library + accessibility | VOL2-B13/B41 | page, card, list, form, checkout | SYSTEM | Announcements and reduced-motion behavior documented. |
| 96 | FAI-SCR-096 | F — Shared System-State Frames | STATE | EMPTY | Library Empty State | Empty State Library | system://empty | R1/P0 | Copy/action ownership | VOL2-B13/B41 | generic, cart, orders, journal, search | SYSTEM | Each state explains situation and recovery. |
| 97 | FAI-SCR-097 | F — Shared System-State Frames | STATE | ERROR | Library Error & Recovery | Error & Recovery Library | system://error | R1/P0 | Error taxonomy + retry contracts | VOL2-B13/B41 | inline, page, network, permission, integration | SYSTEM | Preserve valid user input. |
| 98 | FAI-SCR-098 | F — Shared System-State Frames | STATE | SUCCESS | Library Success State | Success State Library | system://success | R1/P0 | Next-action copy | VOL2-B13/B41 | form, auth, order, preference, support | SYSTEM | Always include next step. |
| 99 | FAI-SCR-099 | F — Shared System-State Frames | STATE | LOCKED | Library Locked & Gated | Locked & Gated Library | system://locked | R1/P0 | Entitlement/access matrix | VOL2-B38/B41 | login-required, purchase-required, future, permission-denied | SYSTEM | Explain requirement without shaming. |
| 100 | FAI-SCR-100 | F — Shared System-State Frames | STATE | CONSENT | Library Consent State | Consent State Library | system://consent | R1/P0 | Gate E approval | VOL2-B13/B41 | accept, reject, granular, withdraw | SYSTEM | No dark patterns. |
| 101 | FAI-SCR-101 | F — Shared System-State Frames | UTILITY | MODALDRAWER | Library Modal, Drawer & Bottom Sheet | Modal, Drawer & Bottom Sheet Library | system://overlays | R1/P0 | Keyboard/focus specification | VOL2-B10/B12/B41 | open, closing, destructive-confirm, mobile-sheet | SYSTEM | Escape closes and returns focus. |
| 102 | FAI-SCR-102 | F — Shared System-State Frames | SYSTEM | NOTFOUND | 404 & Route Recovery | 404 & Route Recovery | /404 | R1/P0 | Navigation/content approval | VOL2-B13 | not-found, expired-link, unauthorized-route | SYSTEM | No dead end. |
| 103 | FAI-SCR-103 | F — Shared System-State Frames | SYSTEM | OFFLINE | Offline / Maintenance | Offline / Maintenance | /offline | R1/P0 | PWA/offline strategy + operations | GA-A01,PWA | offline, maintenance, stale-cache, reconnecting | SYSTEM | Clear data freshness and recovery. |

## 10. Scope summary

| Scope | Base screens | Planned frames | Package treatment |
|---|---:|---:|---|
| `R1/P0` | 69 | 552 | R1 build commitment |
| `R1/P0-CONDITIONAL` | 15 | 120 | Included in design; activation blocked by row dependency |
| `R1/LITE` | 4 | 32 | R1 Lite build commitment |
| `R1/EXTENDED` | 6 | 48 | Excluded current build |
| `R1/P1` | 3 | 24 | Excluded current build |
| `R1/P1-CONDITIONAL` | 2 | 16 | Excluded current build |
| `FUTURE/REFERENCE` | 4 | 32 | Reference only |
| **Total** | **103** | **824** | **88 / 704 included; 15 / 120 excluded or reference** |

## 11. Visual-reference contract

See `design/source-reference-registry.json` and `/reference`.

- Original image bytes are preserved and hashed.
- Pixel parity is evaluated at the source/reference viewport.
- 360, 768, 1024 and 1440 preserve hierarchy, visual atmosphere, focal point and component intent through documented reflow.
- Screenshots cannot authorize price, SKU, stock, formula, product/Crystal claim, vendor, entitlement, KPI, finance or legal content.
- Every material deviation requires source, reason, dependency, owner and approval evidence.

R18 / The Journey B remains the master visual direction. Dashboard, Community, rewards, Academy and private Journal references are reduced or excluded according to the written R1 scope.

## 12. Responsive and bilingual contract

See `design/responsive-parity-rules.md` and `design/localization-contract.md`.

Every included base screen has eight materialized frame Stable IDs:

- ID: 360, 768, 1024, 1440.
- EN: 360, 768, 1024, 1440.

Required controls include no horizontal overflow, no text overlap, logical reading/focus order, minimum 44 px target, 200% text scaling, reduced-motion alternative, responsive imagery and safe sticky controls. Missing approved copy remains a dependency; it is not fabricated or silently mixed.

## 13. Component, variant and state contract

`design/component-registry.json` remains the component rebuild contract, not proof of 171 exact records.

Universal states where applicable:

`default → hover/pointer equivalent → pressed → focus → disabled → loading → success → error`

Domain states include selected, locked, out-of-stock, preorder, no-match, fallback, permission-denied, consent-rejected, refund, unlock-pending and similar states.

Every component requires:

- Stable ID and actual native UUID.
- Anatomy and variant axes.
- ID/EN text stress.
- 360/768/1024/1440 behavior.
- Keyboard, focus and assistive-technology behavior.
- Source and used-by screen IDs.
- Analytics hook.
- Dependency and readiness status.

## 14. Assessment and result boundary

- Beautiful Soul Assessment™ is reflective fragrance discovery, not diagnosis or scientific personality measurement.
- R1 is 18+.
- Approved requirement is 12 structured-choice questions across seven layers, with no free text.
- Same input and versions produce the same deterministic result.
- AI does not calculate score, change archetype, product or Crystal.
- Processing must not imitate AI typing or intentionally delay a ready result.
- Guest receives preview; registered user receives core result; purchaser receives controlled deeper meaning and ritual access.
- Retake occurs after 7×24 hours and history is retained.
- Low confidence uses exploratory language; no random match percentage.

**Open conflict:** the inventory's seven question-layer rows do not by themselves prove 12 final page instances. `DN-GC-001` must close before final native flow certification.

## 15. Product, Crystal and commerce fail-safe

Until approved Product Master and evidence exist:

- Use `PRODUCT-R1-01`–`PRODUCT-R1-07` only as `DRAFT_NON_PURCHASABLE`.
- Do not invent product name, public SKU, price, stock, composition, performance or claim.
- Product recommendation may show controlled no-match or blocked state.
- Crystal names and evidence are not invented.
- No silent Crystal substitution.
- Maximum one approved swap; second swap rejected.
- Configuration is locked and auditable.
- Conditional checkout/payment stays disabled until providers and Gate E–G evidence close.

`DN-GC-002` controls whether Crystal Configuration is a component/state flow or an added page.

## 16. Frontend architecture mapping

| Design domain | Next.js / React | NestJS | Payload CMS | Medusa |
|---|---|---|---|---|
| Global/public content | App Router pages and server components | Content/API orchestration as needed | Approved localized blocks/content | Product slots only when approved |
| Assessment | Client interaction shell and API client | Rules, versioning, result and audit modules | Approved phrase/content blocks | Availability adapter only |
| Result | Accessible result modules | Result and reason-code API | Approved archetype/musk/ritual copy | Product lookup without changing archetype |
| Commerce | Product/cart/checkout UI | Provider adapters and entitlement orchestration | Product-story content | Product, stock, cart and order source |
| Dashboard | Authenticated no-public-cache views | Profile/result/order/entitlement aggregation | Ritual/content slots | Order/product data |
| Admin | Restricted internal UI | Audit, exception, override and incident modules | Content review where relevant | Order/stock adapters |

Business logic remains server-side, auditable, configuration-driven, versioned and tested.

## 17. Prototype contract

`design/prototype-registry.json` specifies eight flows:

1. Discover → Assessment → Guest Preview.
2. Preview → Register/Login → Core Result.
3. Result → Recommendation → Crystal state.
4. Product → Cart → Checkout → Purchase.
5. Purchase → Entitlement → Dashboard → Ritual.
6. Community Lite → Self-Declaration → Join/Appeal.
7. Privacy/Consent → Error/Offline → Recovery.
8. Admin Assessment/Commerce Exception.

The registry is a `RUNNABLE_SPECIFICATION`; native interactions and IDs remain pending. Normal, blocked and recovery paths, focus destination, reduced motion, conditions and analytics annotations are mandatory.

## 18. Frontend stories and traceability

- `design/frontend-stories.md` contains 30 grouped stories.
- `design/acceptance-matrix.json` covers exactly all 88 included base screens.
- `design/traceability-template.csv` contains 88 rows and eight exact frame Stable IDs per base screen.
- Requirement IDs, GitHub ticket IDs and Test IDs remain pending rather than fabricated.
- No excluded/reference screen appears as current build commitment.

## 19. Definition of Ready for Development

A frame/story is `READY_FOR_DEVELOPMENT` only when all are true:

1. Exact Stable ID and actual native Penpot UUID exist.
2. Source and deviation traceability are complete.
3. Required states and four breakpoints exist in ID and EN.
4. Relevant copy, claim, legal, Product and Crystal dependencies are approved.
5. Conditional integration dependency is closed or the frame is explicitly fail-safe/disabled.
6. Accessibility and responsive QA pass.
7. GitHub ticket, Requirement ID and Test ID are recorded.
8. Design Owner approval is recorded.
9. No relevant Critical/High blocker or Decision Needed remains open.

## 20. Blockers

See `design/gate-c-blockers.md`.

`BLOCK-GC-DES-003` is resolved as a registry materialization defect. Gate C remains blocked by:

- Figma-to-Penpot authority CR.
- Fresh native Penpot objects and UUIDs.
- Exact component inventory and 171-component native rebuild.
- Final foundations and bilingual content.
- Product, Crystal, provider and Gate E closures.
- Native prototype and RTM.
- `DN-GC-001` and `DN-GC-002`.
- Design Owner approval.

## 21. Risks

| Risk | Status | Control |
|---|---|---|
| Dual design source and drift | HIGH | CR establishes one authority; Figma remains approved until effective date. |
| Rebuild destroys traceability | HIGH | Custom IDs retained; only native UUIDs are reminted. |
| Source table is summarized instead of materialized | RESOLVED | 103/824 and 88/704 registries included and validated. |
| 12-question requirement conflicts with seven rows | HIGH | `DN-GC-001`; no invented IDs. |
| Crystal Configuration has no page row | HIGH | `DN-GC-002`; component/state or approved inventory addition. |
| Conditional commerce looks active | HIGH | `DRAFT_NON_PURCHASABLE`, disabled CTA and dependency labels. |
| Assessment appears clinical | HIGH | Reflective language, disclaimer, reason codes and no fake precision. |
| Crystal claims overreach | HIGH | Symbolic wording and evidence gate. |
| Bilingual overflow | HIGH | Separate frames and text stress at four breakpoints. |
| Private-data leakage | HIGH | No public cache; minimization; no raw answers/journal in analytics. |
| Accessibility regression | HIGH | WCAG 2.2 AA target, focus, reflow and reduced-motion QA. |

## 22. Inference

- The source inventory appears to combine page-level records and reusable state/template records. This is an inference from rows such as shared system-state libraries and repeated routes; it is not an approved decision about runtime routing.
- The seven assessment rows may have been intended as layer templates rather than seven final questions. This is not confirmed and therefore remains `DN-GC-001`.
- Crystal configuration may have been intended as a state inside result/PDP rather than a separate route. This is not confirmed and therefore remains `DN-GC-002`.

## 23. Recommendations

These are recommendations, not approved decisions:

1. Approve or reject `CR-GC-DESIGN-001` before fresh native build.
2. Close `DN-GC-001` before producing final assessment prototype and frame-count sign-off.
3. Close `DN-GC-002` before building Crystal configuration interactions.
4. Obtain the exact component inventory source before claiming 171 materialized components.
5. Build foundations and reusable components before mass frame production.
6. Verify a fresh Golden Path in Penpot before scaling to all 704 current frames.
7. Keep all conditional commerce frames visibly disabled until dependencies close.
8. Link the same package version and manifest hash in GitHub and controlled GDrive.

## 24. Next Gate

**Next Gate:** `Gate C Native Penpot Rebuild — Foundation & Fresh Golden Path Verification`.

### Entry criteria

- `CR-GC-DESIGN-001` approved.
- `DN-GC-001` and `DN-GC-002` closed or formally accepted as explicit temporary constraints.
- Fresh Penpot file created.
- Source references imported and SHA-verified.
- Component inventory source obtained or component scope explicitly re-baselined.
- Initial foundations marked TEMP or approved.
- Owners and review cadence confirmed.

### Exit criteria

- Custom Stable IDs imported without change.
- Fresh native component/frame UUIDs recorded.
- No previous Wave 0 native object is authoritative.
- Fresh Golden Path passes parity, bilingual, responsive, states and accessibility QA.
- Decision to proceed with full 704-frame current build is recorded.

## 25. Package contents

The complete list is in `package-manifest.json`. Primary artifacts:

- `DESIGN.md`
- 103-screen and 824-frame master registries
- 88-screen and 704-frame current R1 registries
- 15-screen exclusion/reference register
- 30 Frontend Stories and 88-row RTM template
- component, prototype, source-reference and token contracts
- Decision Needed and blocker registers
- source workbook and normalized derivatives
- validation, schemas, change control and file-change verdict
- 27 exact PNG references and contact sheet

## 26. Approval

| Authority | Decision | Evidence |
|---|---|---|
| Davina — Business/brand/final | PENDING | |
| Julian — Program/change | PENDING | |
| Gilang — Technical/UX execution | PENDING | |
| Faris — Design/QA | PENDING | |
| Revyna — ID/EN content | PENDING | |

**This package is not a Go-Live approval.** Gate E, F, G and Founder/Product Owner Go-Live Sign-Off remain mandatory.

## 27. Version history

| Version | Date | Status | Summary |
|---|---|---|---|
| v0.9.0 | 18 Agustus 2026 | Approval Candidate | Declared scope and contracts; page/frame records were not materialized. |
| v0.9.1 | 18 Agustus 2026 | Approval Candidate | Added complete 103-page register, 824 planning frames, 704 R1 frames, exact coverage, corrected stories, decisions needed and validation evidence. |
