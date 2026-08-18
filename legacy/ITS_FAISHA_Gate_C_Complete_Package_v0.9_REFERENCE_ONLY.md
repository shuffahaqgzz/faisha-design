# ITS FAISHA™
## Gate C Complete Experience, Content & Design Readiness Package

**Version / Status:** v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending  
**Date:** 5 Agustus 2026  
**Owner:** Davina - Founder / Product Owner  
**Custodian:** Julian - Product / Program Lead  
**Classification:** Confidential & Proprietary  

> Gate C result at this version: **NOT PASSED for frontend Ready for Development**. Backend/domain spikes and reversible foundation work remain governed by Gate A.

## Document Index


- **FAISHA-GC-00** - Gate C Master Control, Scope, Governance & Approval

- **FAISHA-GC-01** - Information Architecture & Canonical Sitemap

- **FAISHA-GC-02** - Page & Template Inventory

- **FAISHA-GC-03** - Design System & Component Specification

- **FAISHA-GC-04** - Annotated Responsive Wireframe Specification

- **FAISHA-GC-05** - User Flows & Screen-State Specification

- **FAISHA-GC-06** - UI State Catalogue

- **FAISHA-GC-07** - Accessibility Requirements & Acceptance Checklist

- **FAISHA-GC-08** - Payload CMS Content Model & Taxonomy

- **FAISHA-GC-09** - Bilingual Master Copy Deck

- **FAISHA-GC-10** - Content Inventory, Ownership & Readiness

- **FAISHA-GC-11** - Media Asset, Rights, Consent & Alt-Text Register

- **FAISHA-GC-12** - Voice, Tone & Sensitive-Language Guide

- **FAISHA-GC-13** - SEO, Metadata, Canonical, Hreflang & Redirect Specification

- **FAISHA-GC-14** - Photography, Illustration & Responsive Image Specification

- **FAISHA-GC-15** - Content Approval, Localization & Publishing Workflow

- **FAISHA-GC-16** - Testimonial & Transformation Story Consent Standard

- **FAISHA-GC-17** - Gate C Readiness Checklist & Exit Decision

- **FAISHA-GC-18** - Decision, Controlled TBD & Change Log


\newpage


# ITS FAISHA™
## Gate C Master Control, Scope, Governance & Approval

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-00 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Julian - Product / Program Lead |
| Approver | Davina - Founder / Product Owner |
| Custodian | Julian - Product / Program Lead |
| Purpose | Mengendalikan ruang lingkup, sumber, keputusan, dependency, evidence dan status kelulusan Gate C. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Executive Position

Gate C adalah **Experience Readiness Gate**, bukan pembatalan Gate A. Backend/domain spike dan reversible foundation work tetap boleh berjalan. Frontend page, component, interaction dan copy-dependent story hanya boleh berstatus `Ready for Development` setelah mempunyai approved Figma design reference, Requirement ID, ticket, acceptance criteria, test reference dan named owner.

**Current Gate C outcome: NOT PASSED FOR FRONTEND READY FOR DEVELOPMENT.**

Paket dokumen sudah cukup lengkap untuk:

- Membuat native Figma production file secara terkontrol.
- Menyusun backlog frontend dan acceptance criteria dalam status Draft/Blocked.
- Membangun design-system code foundation yang tidak mengunci nilai token belum disetujui.
- Menghubungkan Gate A dan Gate B ke page, component, copy, state dan test requirements.

Gate C belum lulus karena Figma production dan approval evidence belum tersedia. Public content, commerce activation dan Crystal configuration juga tetap mengikuti controlled TBDs Gate B, Product Master, asset rights dan Gate E.

## 2. Scope

**In scope R1:** responsive web + PWA foundation, bilingual public website, Personal Fragrance Analysis, guest preview, registration/login, registered result, My Journey basic dashboard, Davina Signature commerce flow, Crystal customization UI within approved rules, Community Lite, Journal editorial lite, rituals, support, legal placeholders and transactional communications.

**Deferred:** private digital journal, custom community feed, Academy, mentor portal, advanced Soul Petals benefits/tiers, automated reseller/affiliate settlement, R3 online Davina AI, marketplace and native mobile app.

## 3. Source-of-Truth Hierarchy

1. Gate A Final Owner Decision Record v1.0.
2. Gate B GTB-00..GTB-05 v1.0, including its controlled TBD statuses.
3. Owner Gate C decisions GC-DEC-001..007.
4. Phase 1 v1.1 for R1 journey and customer-result scope.
5. Volume III for implementation/data/operations controls where not conflicting with Gate A/B.
6. Volume I and Phase 2 for ecosystem and future-release context.
7. Visual boards only as design reference when not conflicting with approved written scope.
8. External/current references only as dated references, never permanent commitments.

| Source ID | Source | Status | Date | Gate C use |
|---|---|---|---|---|
| SRC-GC-001 | FAISHA-GA-TBD-01_Final_Owner_Decision_Record_v1.0.md | v1.0 / Approved Baseline | 4 Agustus 2026 | Otoritas tertinggi: arsitektur, organisasi, usia, data/AI R1, Product Master, vendor, locale code, traceability, change control. |
| SRC-GC-002 | ITS_FAISHA_Gate_B_Complete_Baseline_v1.0.pdf | GTB-00..GTB-05 v1.0 / Approved Development Baseline - Controlled TBDs | 5 Agustus 2026 | Assessment, ethics, 12 questions, scoring, archetypes, musk, product/Crystal logic, R1 narrative, validation and controlled TBDs. |
| SRC-GC-003 | Owner Gate C decisions in this project conversation | Owner Direction / Binding for Gate C v0.9 | 5 Agustus 2026 | Experience Readiness Gate; Figma not produced; bilingual R1; ITS FAISHA umbrella; Bahasa Indonesia default; /id/ and /en/ locale prefixes. |
| SRC-GC-004 | Phase-1-MVP-Website-Personal-Fragrance-Analysis-AI-Journey-2026-v1.1.docx | Revised Master Scope | 23 Juli 2026 | R1 journey, access model, result depth, commerce and continuation experience where not conflicting with Gate A/B. |
| SRC-GC-005 | Vol-2-Experience-Design-System-v1.0.pdf | Experience Design Reference | 2026 | Visual direction, responsive/accessibility intent, board consolidation; technical handoff is adapted to Gate A stack. |
| SRC-GC-006 | Volume_III_Implementation_Data_Operations_System_v1.0.docx | Implementation Reference | 2026 | Data, operations, state, audit and testing patterns; conflicting WordPress stack is superseded by Gate A. |
| SRC-GC-007 | Vol 1-Faisha_Digital_Ecosystem_Master_Blueprint_v1.0.docx | Strategic Reference | 2026 | Brand philosophy, ecosystem intent and long-term journey. |
| SRC-GC-008 | Faisha-Phase-1-Master-Board-01-18-Recovery-v1.1-Editable.docx | Visual/Traceability Reference | 2026 | Board concepts; not every board is a P0 R1 implementation requirement. |
| SRC-GC-009 | Phase 3_Digital_Ecosystem_Master_Blueprint_Boards_01-16_v1.0.docx | Future-state Concept Archive | 2026 | Future visual reference; filename is not a release commitment. |
| SRC-GC-010 | Phase_2_Connected_Journey_AI_Personalization_2027_v1.0.docx | Future-release Reference | 2026 | R2 context only; not an R1 build requirement unless explicitly traced. |
| SRC-GC-011 | 27 visual PNG files + 1 WhatsApp JPEG | Reference Only | 23-25 Juli 2026 | Mood/layout references; production rights, consent and product accuracy are not evidenced. |
| SRC-GC-012 | Re-Brainstorming Proyek Faisha.txt | Analysis Reference | 2026 | Risk and document inventory; lower priority than approved baselines. |

## 4. Locked Gate C Decisions

| Decision ID | Decision | Status | Implementation consequence |
|---|---|---|---|
| GC-DEC-001 | Gate C adalah Experience Readiness Gate. | Closed | Backend/domain spike dan reversible foundation work boleh berjalan; frontend story tidak boleh Ready for Development tanpa approved Figma design reference. |
| GC-DEC-002 | Figma production belum dibuat. | Closed | Gate C menghasilkan build-ready specification; native Figma tetap deliverable Gilang dengan review Faris dan Davina. |
| GC-DEC-003 | R1 bilingual penuh Bahasa Indonesia dan English. | Closed | Semua P0 user-facing screen, state, metadata, email dan approved WhatsApp template wajib memiliki parity. |
| GC-DEC-004 | ITS FAISHA™ adalah umbrella identity. | Closed | Global header, account, checkout, privacy, support dan footer memakai ITS FAISHA™; sub-brand memakai endorsed architecture. |
| GC-DEC-005 | Gate B Approved Development Baseline digunakan sebagai dependency resmi. | Closed | Gate B v1.0 diterima dengan controlled TBDs; status candidate/TBD tidak dinaikkan diam-diam menjadi approved public content. |
| GC-DEC-006 | Bahasa Indonesia adalah default bagi pengunjung baru. | Closed | Root locale resolver mengarahkan pengguna baru ke /id/; preference berikutnya disimpan secara terkontrol. |
| GC-DEC-007 | Locale URL memakai /id/ dan /en/. | Closed | Setiap locale memiliki URL eksplisit, canonical dan hreflang sendiri; route task tetap ekuivalen. |

## 5. Gate B Controlled TBDs Carried into Gate C

| TBD ID | Open item | Owner | Due gate/date | Gate C effect |
|---|---|---|---|---|
| TBD-B-01 | Final names/content approval for 12 Aroma Archetypes | Davina / Revyna / Ais / Faris | Before public content lock | Blocks public result copy; does not block configurable engine or Figma structure. |
| TBD-B-02 | Full Commercial Product Master for seven variants | Davina; reviewers Gusna and Faris | 7 September 2026 | Products remain draft/non-purchasable. |
| TBD-B-03 | Actual product notes, intensity, use context and approved claims | Davina / Ais / Faris / claims reviewer | Before public content lock | Blocks final PDP and public product-match copy. |
| TBD-B-04 | Final Crystal catalog, IDs, character tags and slot-specific swap pools | Davina / Ais / Faris | Before product configuration UAT | Blocks final Crystal matrix and final choice cards. |
| TBD-B-05 | Controlled R&D evidence references for crystals inside bottle | Davina / independent claims-safety reviewer | Before public content lock / production readiness | Public safety/distribution claims and purchase activation remain blocked. |
| TBD-B-06 | Crystal stock fallback policy: approved equivalent versus configuration block | Davina / Faris / Ais | Before checkout UAT | Safe default: no silent substitution; block configuration when no approved option exists. |
| TBD-B-07 | Validate question wording, weights, thresholds and archetype distribution | Davina / Faris / Gilang / QA cohort | Before closed beta | Candidate scoring cannot be treated as final empirical truth. |
| TBD-B-08 | R3 provider contract, DPA, processing region, retention, security and availability | Julian / Gilang / Finance / Privacy reviewer | R3 vendor gate | Deferred; not an R1 Gate C blocker. |
| TBD-B-09 | R3 model and fallback provider selection | Davina / Gilang / Julian | R3 model evaluation gate | Deferred; current MiMo candidate may change. |
| TBD-B-10 | R3 training/personalization policy, raw journal policy and new DPIA | Davina / Privacy / Legal / Security | Gate A R3 + Gate E R3 | Deferred; R1 data cannot be repurposed automatically. |

## 6. Current Gate C Blockers

| Blocker ID | Severity | Condition | Owner | Closure evidence | Impact |
|---|---|---|---|---|---|
| BLOCK-GC-001 | Critical - Frontend | Native Figma production file, stable frame IDs, component variants and approved prototype do not yet exist. | Gilang; reviewers Faris and Davina | Create Figma pages/frames at 360, 768, 1024 and 1440; assign stable IDs; complete review and approval. | Blocks every frontend story from Ready for Development. |
| BLOCK-GC-002 | High | Bilingual P0 copy has not completed Revyna review and parity approval. | Revyna | Approve ID and EN values, claim classification, source and usage locations. | Blocks content lock and copy-dependent frontend acceptance. |
| BLOCK-GC-003 | High - Assessment | Gate B question wording, vectors, weights and confidence thresholds remain candidate until validation. | Davina / Faris / Gilang / QA cohort | Close TBD-B-07 with pilot validation and new approved version if changed. | Figma and engine foundation may proceed; closed beta and final public truth are blocked. |
| BLOCK-GC-004 | High - Result | Twelve archetype names/content remain candidate v0.1 pending content approval. | Davina / Revyna / Ais / Faris | Close TBD-B-01; version PFA-ARC; update copy and regression references. | Blocks public archetype/result copy. |
| BLOCK-GC-005 | High - Commerce | Full Commercial Product Master for seven variants is pending. | Davina; reviewers Gusna and Faris | Close TBD-B-02 and Gate A B-01 with IDs, SKU, sizes, price, stock, dimensions, content, assets and approvals. | Product pages can use clearly labeled non-purchasable placeholders only. |
| BLOCK-GC-006 | High - Claims | Product notes, intensity, use context and claims are not approved. | Davina / Ais / Faris / claims reviewer | Close TBD-B-03 and link claim evidence. | Blocks final PDP and product-match copy. |
| BLOCK-GC-007 | High - Crystal | Crystal IDs, swap pools, evidence references and stock fallback are not final. | Davina / Ais / Faris / reviewer | Close TBD-B-04/05/06 and attach compatibility/evidence register. | Blocks final Crystal UI, checkout configuration and public claims. |
| BLOCK-GC-008 | High - Assets | Rights, releases, consent and provenance for current visual references are not evidenced. | Davina / Revyna / Faris | Replace or clear assets; attach licenses/releases, Product Master match and approved alt text. | Blocks public publication of affected media. |
| BLOCK-GC-009 | High - Legal/Privacy | Gate E privacy, legal, cookie, claims and consent text are not production-approved. | Julian / Davina / qualified reviewer | Complete Gate E and link approved versions. | Draft layouts may proceed; closed beta/publication are blocked. |
| BLOCK-GC-010 | High - Design Foundation | Exact production fonts, licenses and numeric design-token values are not approved. | Gilang / Faris / Davina | Approve Figma foundations, licenses and contrast evidence. | Blocks final component baseline and production CSS token lock. |

## 7. Accountability

| Function | Owner | Gate C responsibility |
|---|---|---|
| Founder / Product Owner | Davina | Final scope, business, brand/IP and Gate C approval. |
| Product / Program Lead / Custodian | Julian | Document control, dependency, traceability, change and readiness decision. |
| Technical Architect / UX/UI / Frontend / Backend | Gilang | Figma production, feasibility, component/ticket mapping and technical handoff. |
| Design Owners | Faris dan Davina | Visual and brand approval of Figma references. |
| QA/Test | Faris | Acceptance/test-reference coverage and evidence review. |
| Fragrance/Product Expertise | Ais | Scent, product and Crystal domain review where assigned by Gate A/B. |
| Content/CRM | Revyna | Bilingual copy, tone, phrase parity and message-template approval. |
| E-commerce Operations | Faris | Commerce data presentation and operational accuracy. |
| Customer Support | Saidah | Support flow, FAQ, recovery and complaint-route usability. |
| Finance Approver | Gusna | Price, promotion, commercial and reward controls. |
| Legal/Privacy/Security interim | Julian | Gate routing; independent qualified review still required before production. |
| Technical/DevOps Backup | Andika | Implementation continuity and handoff support. |

## 8. Artifact Register

| Document ID | Artifact | Living format | Distribution format | Current status |
|---|---|---|---|---|
| FAISHA-GC-00 | Master Control, Scope, Governance & Approval | Markdown | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-01 | Information Architecture & Canonical Sitemap | Markdown + CSV | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-02 | Page & Template Inventory | Markdown + CSV | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-03 | Design System & Component Specification | Markdown + CSV | Combined DOCX/PDF | Figma production pending |
| FAISHA-GC-04 | Annotated Responsive Wireframe Specification | Markdown | Combined DOCX/PDF | Figma production pending |
| FAISHA-GC-05 | User Flows & Screen-State Specification | Markdown + CSV | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-06 | UI State Catalogue | Markdown + CSV | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-07 | Accessibility Requirements & Acceptance Checklist | Markdown | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-08 | Payload CMS Content Model & Taxonomy | Markdown | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-09 | Bilingual Master Copy Deck | Markdown + CSV | Combined DOCX/PDF | Draft copy / controlled approvals |
| FAISHA-GC-10 | Content Inventory & Ownership | Markdown + CSV | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-11 | Media Asset, Rights, Consent & Alt-Text Register | Markdown + CSV | Combined DOCX/PDF | Rights evidence pending |
| FAISHA-GC-12 | Voice, Tone & Sensitive-Language Guide | Markdown | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-13 | SEO, Metadata, Canonical & Redirect Specification | Markdown + CSV | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-14 | Photography & Responsive Image Specification | Markdown | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-15 | Content Approval & Publishing Workflow | Markdown | Combined DOCX/PDF | Approval Candidate |
| FAISHA-GC-16 | Testimonial & Transformation Story Consent | Markdown + CSV | Combined DOCX/PDF | Legal review pending |
| FAISHA-GC-17 | Gate C Readiness Checklist | Markdown + CSV | Combined DOCX/PDF | NOT PASSED |
| FAISHA-GC-18 | Decision, TBD & Change Log | Markdown + CSV | Combined DOCX/PDF | Active |

## 9. Completion Definition

Gate C passes only when:

- Native Figma contains approved P0 frames and components for both languages.
- Every P0 page has Page ID, Figma ID, Requirement ID, Ticket ID, acceptance criteria, test reference and owner.
- All required states and responsive frames are covered.
- Bilingual copy parity is approved by Revyna; claims-sensitive copy has required reviewers.
- Gate B candidate/TBD fields are used with their exact status and version.
- Product/Crystal pages do not expose unapproved data or purchasable states.
- Asset rights and alt text are recorded.
- Accessibility design evidence is complete.
- No Critical Gate C blocker remains open.

## 10. Approval Record

| Area | Authority | Current decision | Evidence needed |
|---|---|---|---|
| Business and scope | Davina | Pending | Review and signature of v0.9 package. |
| Experience and visual | Faris and Davina | Pending | Native Figma frames/components and prototype approval. |
| Technical feasibility | Julian with recommendation by Gilang | Pending | Figma-to-ticket traceability and feasibility review. |
| Bilingual content | Revyna | Pending | Content-key parity and sensitive-language review. |
| QA readiness | Faris | Pending | Acceptance/test references and state coverage. |



\newpage


# ITS FAISHA™
## Information Architecture & Canonical Sitemap

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-01 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Gilang - UX/UI and Technical Architect |
| Approver | Faris and Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan struktur halaman, navigasi, akses, locale, indexability dan batas R1 secara build-ready. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. IA Principles

1. ITS FAISHA™ is the stable umbrella identity in header, account, checkout, privacy and support.
2. Every important P0 page is reachable within three meaningful navigation actions from the global entry point.
3. One screen has one primary focus; progressive disclosure must not hide essential consent, price, product status or recovery information.
4. Public discovery, assessment, commerce, account, Community Lite and editorial areas remain understandable without exposing deferred modules.
5. Personalization is displayed only after the required result, access state and consent exist.
6. Private/token pages are noindex and excluded from public sitemaps.
7. Bahasa Indonesia and English provide equivalent routes, tasks, states and legal meaning.
8. Architecture never presents candidate Gate B content, draft Product Master data or rights-uncleared media as final.

## 2. Global Navigation

| Area | Bahasa Indonesia | English | Rule |
|---|---|---|---|
| Umbrella logo | ITS FAISHA™ | ITS FAISHA™ | Returns to current-locale Home. |
| Primary | Beranda | Home | Public. |
| Primary | Belanja | Shop | Public; non-purchasable state supported. |
| Primary | Perjalananmu | The Journey | Public philosophy/method page. |
| Primary | Analisis Aroma | Fragrance Analysis | Public, 18+ at consent/start. |
| Primary | Ritual | Rituals | Public editorial. |
| Primary | Komunitas | Community | Community Lite public landing. |
| Primary | Jurnal | Journal | Editorial inspiration only in R1. |
| Utility | Tentang | About | Public. |
| Utility | Bantuan | Support | Public. |
| Account | Masuk / Perjalananku | Sign in / My Journey | State-aware. |
| Locale | ID / EN | ID / EN | Switches to equivalent route and preserves safe task state. |

## 3. Locale and URL Baseline

- `/id/` is the Bahasa Indonesia site and default destination for a new visitor.
- `/en/` is the English site.
- `/` is a non-content locale resolver. It sends a new visitor to `/id/`; a returning visitor may be sent to the stored explicit preference.
- The locale in the URL is the source of truth for rendered content, sharing, analytics and testing.
- A language switch must navigate to the equivalent route. It must not silently send the user to Home when an equivalent page exists.
- If a required translation is missing in a production P0 record, publishing is blocked. A raw key is never shown.
- Exact HTTP redirect code and cache behavior are finalized in Gate D; the user-facing behavior above is locked.

## 4. Access States

| State | Meaning | Access boundary |
|---|---|---|
| Anonymous visitor | No stable account | Public pages, shop education, assessment and guest preview token. |
| Registered user | Verified stable account | Saved result, seven core result sections, My Journey, settings and order association. |
| Customer | Eligible paid order | Order records and approved post-purchase unlocks. |
| Community applicant/member | Registered, 18+, self-declaration and review status | Community status and active external channel instructions. |
| Staff | Named internal capability | Admin tools are outside the public sitemap and use least privilege. |
| Deferred role | Academy learner, mentor, advanced rewards | No R1 public route or misleading CTA. |

## 5. Canonical Sitemap

| Page ID | Page / template | Canonical route | Access | Priority | Type | Core modules | Dependency |
|---|---|---|---|---|---|---|---|
| GC-PG-001 | Locale entry | / | Public | P0 | System | Locale resolver: new visitor to /id/; returning preference may route to /id/ or /en/; root is not an indexable content page | GC-DEC-006/007; technical redirect code finalized at Gate D |
| GC-PG-002 | Home | /{locale}/ | Public | P0 | Page | Hero, value, analysis CTA, journey, products, rituals, community lite, trust | GTB candidate content status; asset rights |
| GC-PG-003 | The Journey | /{locale}/the-journey | Public | P0 | Page | Philosophy, framework, founder context, next step | Bilingual copy approval |
| GC-PG-004 | Shop | /{locale}/shop | Public | P0 | Commerce listing | Collection intro, filters, product cards, non-purchasable state | Product Master; Medusa |
| GC-PG-005 | Collection | /{locale}/shop/{collection-slug} | Public | P0 | Commerce listing | Collection story, products, education, analysis CTA | Product Master |
| GC-PG-006 | Product detail | /{locale}/product/{product-slug} | Public | P0 | Commerce detail | Gallery, fixed-formula facts, scent, Crystal, ritual, price/stock, CTA | Product Master; Gate B mapping; asset rights |
| GC-PG-007 | Search | /{locale}/search | Public | P0 | Search | Search input, suggestions, results, no-result recovery | Payload/Medusa search contract |
| GC-PG-008 | Cart | /{locale}/cart | Public/Session | P0 | Commerce | Items, quantity, totals, shipping note, proceed | Vendor/finance controls |
| GC-PG-009 | Checkout | /{locale}/checkout | Public/Session | P0 | Commerce | Contact, address, shipping, payment, consent, review | Vendor approval; Gate E |
| GC-PG-010 | Order confirmation | /{locale}/order/{order-id}/confirmation | Customer | P0 | Commerce | Order status, next steps, support, journey unlock status | Payment/vendor; entitlement |
| GC-PG-011 | Analysis landing | /{locale}/fragrance-analysis | Public 18+ | P0 | Journey | Purpose, boundaries, duration, consent, start | Gate B; Gate E wording |
| GC-PG-012 | Assessment question | /{locale}/fragrance-analysis/questions | Public 18+ | P0 | Interactive flow | Progress, one question, choices, back/save/recovery | Gate B question bank |
| GC-PG-013 | Assessment processing | /{locale}/fragrance-analysis/processing | Public/Session | P0 | System | Transparent processing, wait state, fallback path | Gate B rules/output contract |
| GC-PG-014 | Guest preview | /{locale}/fragrance-analysis/preview/{token} | Public token | P0 | Result preview | Archetype preview, 3 keywords, dominant energy, scent direction, save CTA | Gate B exact fields/copy |
| GC-PG-015 | Registration | /{locale}/register | Public | P0 | Auth | Email/account creation, age confirmation, terms, optional marketing consent | Gate E; identity contract |
| GC-PG-016 | Login | /{locale}/login | Public | P0 | Auth | Credentials, recovery, safe errors | Identity contract |
| GC-PG-017 | Password recovery request | /{locale}/forgot-password | Public | P0 | Auth | Email entry and privacy-safe confirmation | Transactional email vendor |
| GC-PG-018 | Password reset | /{locale}/reset-password/{token} | Public token | P0 | Auth | New password, token expiry/recovery | Identity contract |
| GC-PG-019 | Registered result | /{locale}/my-journey/results/{result-id} | Registered | P0 | Personal result | Seven result blocks, musk, alternatives, Crystal Trinity, ritual, product match | Gate B Approved Baseline |
| GC-PG-020 | My Journey dashboard | /{locale}/my-journey | Registered | P0 | Dashboard | Current result, recommended next step, orders, ritual/unlock summary | Entitlement contract; Gate B |
| GC-PG-021 | My orders | /{locale}/my-journey/orders | Customer | P0 | Dashboard | Order list and status | Medusa |
| GC-PG-022 | Order detail | /{locale}/my-journey/orders/{order-id} | Customer | P0 | Dashboard | Items, payment, shipping, support, unlock status | Medusa/vendor |
| GC-PG-023 | Profile & preferences | /{locale}/my-journey/settings | Registered | P0 | Account | Profile, locale, communication consent, privacy actions links | Gate E |
| GC-PG-024 | Community landing | /{locale}/community | Public | P0-Lite | Page | Purpose, audience, weekly experience, safety, join CTA | Community operations; copy approval |
| GC-PG-025 | Community join | /{locale}/community/join | Registered 18+ | P0-Lite | Form | Self-declaration, guidelines, consent, submission | Gate A eligibility; Gate E |
| GC-PG-026 | Community status | /{locale}/my-journey/community | Registered applicant/member | P0-Lite | Dashboard | Pending/approved/declined/appeal/contact | Manual workflow |
| GC-PG-027 | Journal landing | /{locale}/journal | Public | P0-Lite | Editorial listing | Articles and journal inspiration; no private journal | Content inventory |
| GC-PG-028 | Journal article | /{locale}/journal/{article-slug} | Public | P0-Lite | Editorial detail | Article, author/reviewer, related ritual, safe CTA | Content approval |
| GC-PG-029 | Rituals landing | /{locale}/rituals | Public | P0 | Editorial listing | Morning, Focus, Home, Sleep, Soul overview | Content approval |
| GC-PG-030 | Ritual detail | /{locale}/rituals/{ritual-slug} | Public/Registered | P0 | Editorial detail | Purpose, steps, product context, safety, next step | Gate B if personalized |
| GC-PG-031 | About | /{locale}/about | Public | P0 | Page | Brand story, commitments, parent/sub-brand architecture | Copy and asset rights |
| GC-PG-032 | Founder | /{locale}/about/founder | Public | P0 | Page | Founder story, approved biography, image | Davina approval; asset rights |
| GC-PG-033 | Support home | /{locale}/support | Public | P0 | Support | Topics, FAQ search, contact paths, order help | Saidah/operations |
| GC-PG-034 | FAQ | /{locale}/support/faq | Public | P0 | Support listing | Categorized bilingual FAQs | Content/support approval |
| GC-PG-035 | Contact support | /{locale}/support/contact | Public/Registered | P0 | Form | Category, order reference, message, privacy notice | Support workflow; Gate E |
| GC-PG-036 | Privacy notice | /{locale}/legal/privacy | Public | P0 | Legal | Approved privacy notice | Gate E blocker |
| GC-PG-037 | Terms of service | /{locale}/legal/terms | Public | P0 | Legal | Approved terms | Gate E blocker |
| GC-PG-038 | Shipping/returns/refunds | /{locale}/legal/shipping-returns | Public | P0 | Legal/commerce | Approved commercial policy | Finance/operations/legal |
| GC-PG-039 | Cookie & analytics preferences | /{locale}/preferences/privacy | Public/Registered | P0 | Consent | Preference center, purposes, update confirmation | Gate E; analytics provider |
| GC-PG-040 | AI & analysis disclosure | /{locale}/legal/ai-analysis-disclosure | Public | P0 | Legal/trust | Rule-engine/AI boundaries, non-diagnostic statement | Gate B + Gate E |
| GC-PG-041 | Accessibility statement | /{locale}/accessibility | Public | P0 | Trust | Commitment, known limitations, contact route | Audit evidence before claim |
| GC-PG-042 | 404 | System | Public | P0 | System | Not found, search, home/support recovery | Bilingual copy |
| GC-PG-043 | 500 | System | Public | P0 | System | Service error, retry, support, reference ID | Observability |
| GC-PG-044 | Offline/PWA | System | Public/Installed | P0 | System | Offline notice, cached safe actions, retry | PWA contract |
| GC-PG-045 | Shareable result card | /{locale}/my-journey/results/{id}/share | Registered | P1 | Personal result | User-controlled share card without sensitive detail | Gate B; privacy |
| GC-PG-046 | Wishlist | /{locale}/my-journey/wishlist | Registered | P1 | Commerce | Saved products | Medusa extension |
| GC-PG-047 | Ritual check-in | /{locale}/my-journey/rituals/{id} | Customer | P1 | Dashboard | Simple non-competitive ritual check-in | Privacy/analytics |
| GC-PG-048 | Academy | Future route | Deferred R2 | P2 | Future | Not designed as R1 requirement | Change Request required |
| GC-PG-049 | Open-ended AI Companion | Future route | Deferred R2/R3 | P2 | Future | Not designed as R1 requirement | New AI/privacy gate required |
| GC-PG-050 | Private digital journal | Future route | Deferred R2+ | P2 | Future | Not designed as R1 requirement | New privacy/security gate required |

## 6. Indexability

| Page group | Index policy | Reason |
|---|---|---|
| Home, Journey, Shop, approved products, public rituals, journal, About, Support/FAQ | Index when both locale content and publication approvals are complete | Public discovery. |
| Locale resolver `/` | Noindex / no standalone canonical content | Routing only. |
| Assessment questions, processing and guest preview token | Noindex | Session/personalized experience. |
| Login/register/recovery | Noindex | Utility pages. |
| My Journey, results, orders, community status, settings | Noindex and authenticated | Private account data. |
| Cart/checkout/order confirmation | Noindex | Transactional. |
| Draft/non-purchasable product | Noindex until publication criteria are met, or clearly controlled prelaunch policy | Prevents incomplete commercial indexing. |
| Legal documents | Index according to Gate E decision; always directly accessible | Legal transparency. |

## 7. Navigation and Recovery Rules

- Mobile navigation is a single controlled drawer with visible locale and account state.
- Search never returns private result/account records.
- Breadcrumb is used on deep collection, article, ritual, support and legal pages; not on the assessment question flow or checkout.
- An incomplete valid assessment can offer Resume and Restart; neither action silently submits.
- A logged-in user returning from a campaign is routed to the intended page, not always to dashboard.
- Deferred modules are not represented by dead navigation items.

## 8. Acceptance Criteria

- All 50 Page IDs have route, access, priority, template, dependency and index policy.
- `/id/` and `/en/` have equivalent P0 task coverage.
- `/` resolves new users to `/id/` without becoming duplicate indexable content.
- Private/token routes are excluded from public sitemap and search.
- Language switching retains the same task and safe state.
- No P0 page exists in frontend backlog without Page ID and planned Figma ID.



\newpage


# ITS FAISHA™
## Page & Template Inventory

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-02 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Gilang - UX/UI and Technical Architect |
| Approver | Faris and Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Mendefinisikan setiap page/template R1, scope, access, design reference, content, states, analytics and readiness conditions. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Inventory Rule

A Page ID is the common key across sitemap, Figma, GitHub ticket, acceptance criteria, analytics and QA. A page is not `Ready for Development` until its Figma ID and content/state dependencies are recorded.

## 2. Page Register

| Page ID | Page / template | Canonical route | Access | Priority | Type | Core modules | Dependency |
|---|---|---|---|---|---|---|---|
| GC-PG-001 | Locale entry | / | Public | P0 | System | Locale resolver: new visitor to /id/; returning preference may route to /id/ or /en/; root is not an indexable content page | GC-DEC-006/007; technical redirect code finalized at Gate D |
| GC-PG-002 | Home | /{locale}/ | Public | P0 | Page | Hero, value, analysis CTA, journey, products, rituals, community lite, trust | GTB candidate content status; asset rights |
| GC-PG-003 | The Journey | /{locale}/the-journey | Public | P0 | Page | Philosophy, framework, founder context, next step | Bilingual copy approval |
| GC-PG-004 | Shop | /{locale}/shop | Public | P0 | Commerce listing | Collection intro, filters, product cards, non-purchasable state | Product Master; Medusa |
| GC-PG-005 | Collection | /{locale}/shop/{collection-slug} | Public | P0 | Commerce listing | Collection story, products, education, analysis CTA | Product Master |
| GC-PG-006 | Product detail | /{locale}/product/{product-slug} | Public | P0 | Commerce detail | Gallery, fixed-formula facts, scent, Crystal, ritual, price/stock, CTA | Product Master; Gate B mapping; asset rights |
| GC-PG-007 | Search | /{locale}/search | Public | P0 | Search | Search input, suggestions, results, no-result recovery | Payload/Medusa search contract |
| GC-PG-008 | Cart | /{locale}/cart | Public/Session | P0 | Commerce | Items, quantity, totals, shipping note, proceed | Vendor/finance controls |
| GC-PG-009 | Checkout | /{locale}/checkout | Public/Session | P0 | Commerce | Contact, address, shipping, payment, consent, review | Vendor approval; Gate E |
| GC-PG-010 | Order confirmation | /{locale}/order/{order-id}/confirmation | Customer | P0 | Commerce | Order status, next steps, support, journey unlock status | Payment/vendor; entitlement |
| GC-PG-011 | Analysis landing | /{locale}/fragrance-analysis | Public 18+ | P0 | Journey | Purpose, boundaries, duration, consent, start | Gate B; Gate E wording |
| GC-PG-012 | Assessment question | /{locale}/fragrance-analysis/questions | Public 18+ | P0 | Interactive flow | Progress, one question, choices, back/save/recovery | Gate B question bank |
| GC-PG-013 | Assessment processing | /{locale}/fragrance-analysis/processing | Public/Session | P0 | System | Transparent processing, wait state, fallback path | Gate B rules/output contract |
| GC-PG-014 | Guest preview | /{locale}/fragrance-analysis/preview/{token} | Public token | P0 | Result preview | Archetype preview, 3 keywords, dominant energy, scent direction, save CTA | Gate B exact fields/copy |
| GC-PG-015 | Registration | /{locale}/register | Public | P0 | Auth | Email/account creation, age confirmation, terms, optional marketing consent | Gate E; identity contract |
| GC-PG-016 | Login | /{locale}/login | Public | P0 | Auth | Credentials, recovery, safe errors | Identity contract |
| GC-PG-017 | Password recovery request | /{locale}/forgot-password | Public | P0 | Auth | Email entry and privacy-safe confirmation | Transactional email vendor |
| GC-PG-018 | Password reset | /{locale}/reset-password/{token} | Public token | P0 | Auth | New password, token expiry/recovery | Identity contract |
| GC-PG-019 | Registered result | /{locale}/my-journey/results/{result-id} | Registered | P0 | Personal result | Seven result blocks, musk, alternatives, Crystal Trinity, ritual, product match | Gate B Approved Baseline |
| GC-PG-020 | My Journey dashboard | /{locale}/my-journey | Registered | P0 | Dashboard | Current result, recommended next step, orders, ritual/unlock summary | Entitlement contract; Gate B |
| GC-PG-021 | My orders | /{locale}/my-journey/orders | Customer | P0 | Dashboard | Order list and status | Medusa |
| GC-PG-022 | Order detail | /{locale}/my-journey/orders/{order-id} | Customer | P0 | Dashboard | Items, payment, shipping, support, unlock status | Medusa/vendor |
| GC-PG-023 | Profile & preferences | /{locale}/my-journey/settings | Registered | P0 | Account | Profile, locale, communication consent, privacy actions links | Gate E |
| GC-PG-024 | Community landing | /{locale}/community | Public | P0-Lite | Page | Purpose, audience, weekly experience, safety, join CTA | Community operations; copy approval |
| GC-PG-025 | Community join | /{locale}/community/join | Registered 18+ | P0-Lite | Form | Self-declaration, guidelines, consent, submission | Gate A eligibility; Gate E |
| GC-PG-026 | Community status | /{locale}/my-journey/community | Registered applicant/member | P0-Lite | Dashboard | Pending/approved/declined/appeal/contact | Manual workflow |
| GC-PG-027 | Journal landing | /{locale}/journal | Public | P0-Lite | Editorial listing | Articles and journal inspiration; no private journal | Content inventory |
| GC-PG-028 | Journal article | /{locale}/journal/{article-slug} | Public | P0-Lite | Editorial detail | Article, author/reviewer, related ritual, safe CTA | Content approval |
| GC-PG-029 | Rituals landing | /{locale}/rituals | Public | P0 | Editorial listing | Morning, Focus, Home, Sleep, Soul overview | Content approval |
| GC-PG-030 | Ritual detail | /{locale}/rituals/{ritual-slug} | Public/Registered | P0 | Editorial detail | Purpose, steps, product context, safety, next step | Gate B if personalized |
| GC-PG-031 | About | /{locale}/about | Public | P0 | Page | Brand story, commitments, parent/sub-brand architecture | Copy and asset rights |
| GC-PG-032 | Founder | /{locale}/about/founder | Public | P0 | Page | Founder story, approved biography, image | Davina approval; asset rights |
| GC-PG-033 | Support home | /{locale}/support | Public | P0 | Support | Topics, FAQ search, contact paths, order help | Saidah/operations |
| GC-PG-034 | FAQ | /{locale}/support/faq | Public | P0 | Support listing | Categorized bilingual FAQs | Content/support approval |
| GC-PG-035 | Contact support | /{locale}/support/contact | Public/Registered | P0 | Form | Category, order reference, message, privacy notice | Support workflow; Gate E |
| GC-PG-036 | Privacy notice | /{locale}/legal/privacy | Public | P0 | Legal | Approved privacy notice | Gate E blocker |
| GC-PG-037 | Terms of service | /{locale}/legal/terms | Public | P0 | Legal | Approved terms | Gate E blocker |
| GC-PG-038 | Shipping/returns/refunds | /{locale}/legal/shipping-returns | Public | P0 | Legal/commerce | Approved commercial policy | Finance/operations/legal |
| GC-PG-039 | Cookie & analytics preferences | /{locale}/preferences/privacy | Public/Registered | P0 | Consent | Preference center, purposes, update confirmation | Gate E; analytics provider |
| GC-PG-040 | AI & analysis disclosure | /{locale}/legal/ai-analysis-disclosure | Public | P0 | Legal/trust | Rule-engine/AI boundaries, non-diagnostic statement | Gate B + Gate E |
| GC-PG-041 | Accessibility statement | /{locale}/accessibility | Public | P0 | Trust | Commitment, known limitations, contact route | Audit evidence before claim |
| GC-PG-042 | 404 | System | Public | P0 | System | Not found, search, home/support recovery | Bilingual copy |
| GC-PG-043 | 500 | System | Public | P0 | System | Service error, retry, support, reference ID | Observability |
| GC-PG-044 | Offline/PWA | System | Public/Installed | P0 | System | Offline notice, cached safe actions, retry | PWA contract |
| GC-PG-045 | Shareable result card | /{locale}/my-journey/results/{id}/share | Registered | P1 | Personal result | User-controlled share card without sensitive detail | Gate B; privacy |
| GC-PG-046 | Wishlist | /{locale}/my-journey/wishlist | Registered | P1 | Commerce | Saved products | Medusa extension |
| GC-PG-047 | Ritual check-in | /{locale}/my-journey/rituals/{id} | Customer | P1 | Dashboard | Simple non-competitive ritual check-in | Privacy/analytics |
| GC-PG-048 | Academy | Future route | Deferred R2 | P2 | Future | Not designed as R1 requirement | Change Request required |
| GC-PG-049 | Open-ended AI Companion | Future route | Deferred R2/R3 | P2 | Future | Not designed as R1 requirement | New AI/privacy gate required |
| GC-PG-050 | Private digital journal | Future route | Deferred R2+ | P2 | Future | Not designed as R1 requirement | New privacy/security gate required |

## 3. Template Families

| Template family | Pages | Required shared elements |
|---|---|---|
| Public brand/editorial | Home, Journey, About, Founder | Global shell, localized SEO, modular Payload blocks, rights-cleared media, CTA and footer. |
| Commerce listing/detail | Shop, Collection, Product | Medusa truth, Payload editorial companion, available/non-purchasable/out-of-stock states. |
| Assessment | Landing, Question, Processing, Preview, Result | GTB version IDs, truthful progress, deterministic/fallback states, non-diagnostic copy. |
| Authentication/account | Register, Login, Recovery, My Journey, Settings | 18+ rule, consent separation, private noindex, session recovery. |
| Transactional commerce | Cart, Checkout, Confirmation, Orders | Medusa totals/status, payment/shipping adapter states, idempotent recovery. |
| Community Lite | Landing, Join, Status | Self-declaration, guidelines, manual review, appeal and support. |
| Editorial discovery | Journal, Article, Ritual listing/detail | Payload content, author/reviewer, related content and safe claims. |
| Support/legal/system | Support, FAQ, Contact, Legal, 404/500/offline | Plain-language recovery, version/effective date, tested contact route. |

## 4. Minimum Page Specification Fields

Each P0 page record must contain: Page ID, route ID, locale, user state, purpose, primary task, primary CTA, secondary action, template ID, Figma frame ID, component IDs, content keys, system states, analytics events, accessibility criteria, dependency/TBD IDs, Requirement ID, Ticket ID, Test ID, owner, reviewer and approval status.

## 5. Readiness Status Model

- `Draft`: structure exists but significant source/content/design work remains.
- `Design Spec Ready`: Gate C specification exists; native Figma not approved.
- `Figma In Review`: frames/components/prototype exist and are under review.
- `Ready for Development`: approved Figma reference + traceability + no page-level blocker.
- `Implemented`: code exists but QA evidence may be incomplete.
- `Ready for UAT`: implementation and test evidence meet entry criteria.
- `Published`: production criteria and owner approval complete.
- `Blocked`: one or more named dependencies prevent next state.
- `Deferred`: not part of R1 P0/P0-Lite.

## 6. Current Page-Level Rules

- Product, Cart and Checkout can be designed against stable placeholder IDs but remain non-purchasable until Product Master and vendor gates close.
- Assessment question and result pages use GTB-02/03 candidate v0.1 content with explicit candidate status in Figma review; production publication waits for the relevant approvals.
- Crystal selection UI can be designed only to the approved logic: base Trinity, exactly one optional swap, character choice, slot-specific approved pool, second-swap rejection and blocked configuration when no approved option exists.
- Journal R1 is editorial only; no private journal-entry template is created.
- R3 online Davina AI has no R1 chat page or navigation entry.

## 7. Acceptance Criteria

- Every P0/P0-Lite page has a stable Page ID and template family.
- Deferred features have no active public route or CTA.
- Page inventory matches the sitemap and Figma frame register.
- Page dependencies use exact Gate A/Gate B/Product Master/Gate E IDs.
- No page is marked Ready for Development while its Figma ID is blank.



\newpage


# ITS FAISHA™
## Design System & Component Specification

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-03 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Gilang - UX/UI |
| Approver | Faris and Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan foundations, component IDs, variants, responsive/accessibility behavior dan handoff contract sebelum native Figma dibuat. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Status and Limitation

This document is a **build-ready design specification**, not evidence that the Figma production library exists. Exact color values, font families, font licenses, shadows, radii and motion durations are not approved in available sources. They remain `BLOCK-GC-004` and must not be invented in production code.

The visual direction from Volume II is retained: feminine, soulful, calm, modern, premium and warm. Production implementation follows Gate A technology, not the WordPress handoff described in older design sources.

## 2. Experience Principles

1. Soul First: begin from user context and meaning, not a product grid.
2. Ritual Before Product: explain use and personal relevance before commerce pressure.
3. Calm, Clear, Guided: one primary focus and one clear next step.
4. Personal but Safe: personalization is consented, explainable and non-diagnostic.
5. Progressive Disclosure: reveal detail without hiding essential facts or consent.
6. Community at Heart: belonging is offered respectfully, not used as pressure.
7. Transformation Before Loyalty: do not turn wellbeing into a competitive score.
8. Mobile First: design begins at 360px with slow connection and touch input.

## 3. Foundation Token Names

| Category | Required canonical token names | Approved semantic use | Status |
|---|---|---|---|
| Brand color | color.brand.soulPlum; color.brand.deepEssence; color.brand.warmIvory; color.brand.ritualCream; color.brand.champagneGold | Primary action/selected; high-emphasis text; backgrounds; accent only | Names derived from Volume II; numeric values TBD |
| Semantic color | color.text.primary/secondary/inverse; color.surface.default/subtle/elevated; color.border.default/strong; color.action.primary/secondary; color.status.info/success/warning/error | Meaning-based use; no color-only status | Values and contrast evidence TBD |
| Typography | font.display; font.body; font.decorative; type.display; type.h1-h6; type.body; type.small; type.label; type.price | Display serif, modern sans, decorative script only for short quotes | Family/license TBD; body 16-18px source baseline |
| Spacing | space.0 through space.12; section.mobile; section.desktop; container.gutter | Consistent stack/cluster/grid rhythm | Numeric scale TBD; source range 48-72 mobile and 80-120 desktop for sections |
| Layout | grid.mobile.4; grid.tablet.8; grid.desktop.12; container.max | 4/8/12 column structure; max content width 1200-1280px source baseline | Final gutter values TBD |
| Shape | radius.control/card/pill/dialog; border.default/focus | Consistent interaction and grouping | Values TBD |
| Elevation | shadow.card/dialog/sticky | Use only where hierarchy requires | Values TBD |
| Motion | motion.fast/standard/slow; easing.standard | Meaningful, interruptible and reduced-motion safe | Values TBD |
| Focus | focus.ring; focus.offset | Visible on all interactive controls | Must pass contrast review |

## 4. Responsive Baseline

| Viewport | Figma frame | Grid intent | Required stress tests |
|---|---|---|---|
| 360px | Mobile baseline | 4 columns | Long ID/EN labels, 200% zoom, keyboard/screen reader order, no horizontal scroll. |
| 768px | Tablet | 8 columns | Orientation change, two-column decisions, touch targets. |
| 1024px | Small desktop/tablet landscape | 12-column transition | Navigation density, sticky elements, side-by-side forms. |
| 1440px | Desktop handoff | 12 columns, max container | Long-form readability and bounded whitespace. |

Additional source stress breakpoint references: 480 and 1280. These are implementation test points, not a substitute for the four mandatory Figma handoff frames.

## 5. Typography Rules

- One H1 per page; heading hierarchy must remain semantic even when visual size differs.
- Body text is never smaller than 16px on mobile; line length target is 45-75 characters for long-form content.
- Script/decorative font is limited to brief decorative quotations and is never used for controls, paragraphs, prices, instructions or legal copy.
- All-caps text is limited to short labels with appropriate tracking.
- Text must reflow at 200% zoom without loss of content or function.
- Fonts must be self-hosted only when licensing permits and must use an approved fallback with `font-display` behavior that limits layout shift.

## 6. Component Inventory

| Component ID | Component | Family | Required variants/states | Implementation owner | Dependency/status |
|---|---|---|---|---|---|
| GC-CMP-001 | Global header | Navigation | ID/EN, desktop/mobile, anonymous/authenticated | Next.js shell | Figma pending |
| GC-CMP-002 | Mobile navigation drawer | Navigation | closed/open/nested/focus trap | Next.js shell | Figma pending |
| GC-CMP-003 | Language switcher | Navigation | ID/EN/current/loading/error | Next.js i18n | Default /id/ and /id/, /en/ route model approved; Figma pending |
| GC-CMP-004 | Footer | Navigation | public/legal/support/sub-brand | Next.js shell + Payload | Copy pending |
| GC-CMP-005 | Breadcrumb | Navigation | default/current/overflow | Next.js | Deep pages only |
| GC-CMP-006 | Hero section | Content | image/text/split/compact | Payload block | Asset rights pending |
| GC-CMP-007 | Section wrapper | Layout | default/contrast/contained/full bleed | React layout | Token values pending |
| GC-CMP-008 | Card | Content | article/ritual/journey/community | React + Payload | All states required |
| GC-CMP-009 | Carousel/horizontal rail | Content | desktop grid/mobile snap/controls | React | Keyboard controls required |
| GC-CMP-010 | Accordion | Content | closed/open/disabled | React | Keyboard and ARIA required |
| GC-CMP-011 | Button/link | Core | primary/secondary/tertiary/icon/loading/disabled | React | One primary focus per viewport |
| GC-CMP-012 | Text field | Form | default/focus/error/success/disabled/autofill | React Hook Form adapter | Visible label required |
| GC-CMP-013 | Select/combobox | Form | closed/open/search/error/disabled | Accessible primitive | No custom inaccessible select |
| GC-CMP-014 | Choice card/radio | Form | default/selected/focus/error/disabled | React | Assessment dependency |
| GC-CMP-015 | Checkbox/consent | Form | unchecked/checked/indeterminate/error/disabled | React | Purpose-specific consent |
| GC-CMP-016 | Form alert/summary | Form | info/warning/error/success | React | Links to invalid fields |
| GC-CMP-017 | Product card | Commerce | available/non-purchasable/out-of-stock/recommended | Medusa adapter | Product Master pending |
| GC-CMP-018 | Product gallery | Commerce | image/video/thumbnail/zoom/error | Next Image/media | Rights and alt pending |
| GC-CMP-019 | Variant selector | Commerce | available/unavailable/selected/error | Medusa adapter | Seven variants pending |
| GC-CMP-020 | Add-to-cart panel | Commerce | ready/loading/added/non-purchasable/error | Medusa adapter | Live purchase blocked |
| GC-CMP-021 | Cart line item | Commerce | normal/updating/removing/error | Medusa adapter | Finance/vendor rules |
| GC-CMP-022 | Order summary | Commerce | cart/checkout/confirmation | Medusa adapter | Totals must be source-of-truth |
| GC-CMP-023 | Assessment progress | Assessment | step/current/completed/resume | Rules UI | GTB-02/03 candidate and controlled TBDs apply |
| GC-CMP-024 | Assessment question | Assessment | default/answered/error/restored | Rules UI | GTB-02/03 candidate and controlled TBDs apply |
| GC-CMP-025 | Processing status | Assessment | normal/slow/fallback/error | Rules/AI adapter | Transparent wording |
| GC-CMP-026 | Result preview card | Assessment | success/partial/expired/error | Result adapter | GTB-02/03 candidate and controlled TBDs apply |
| GC-CMP-027 | Full result section | Assessment | seven block types/loading/fallback | Result adapter | GTB-02/03 candidate and controlled TBDs apply |
| GC-CMP-028 | Product match explanation | Assessment/commerce | primary/alternative/unavailable | Rules adapter | No AI override |
| GC-CMP-029 | Authentication panel | Account | login/register/recovery/success/error | Identity adapter | 18+ and consent |
| GC-CMP-030 | Dashboard next-step card | Account | anonymous not used/registered/customer/member | React + API | Entitlement driven |
| GC-CMP-031 | Community status panel | Community | not joined/pending/approved/declined/appeal | React + API | Manual review |
| GC-CMP-032 | System state panel | System | loading/empty/error/offline/maintenance/locked | React | Bilingual recovery |
| GC-CMP-033 | Modal/dialog | System | open/closing/alert/consent | Accessible primitive | Focus return required |
| GC-CMP-034 | Toast/live notice | System | info/success/error | Accessible primitive | Not sole error channel |
| GC-CMP-035 | Skeleton | System | page/card/result/order | React | Announce loading separately |

## 7. Figma Production Structure

| Figma page | Required content |
|---|---|
| 00_Cover_Governance | Version, status, owners, source links, decision/blocker notice. |
| 01_Foundations | Color, typography, spacing, grid, radii, elevation, motion, icon and image rules. |
| 02_Components_Core | Buttons, links, forms, cards, alerts, dialogs, navigation and system states. |
| 03_Components_Commerce | Product, gallery, variant, cart, checkout and order components. |
| 04_Components_Assessment | Progress, question, processing, preview, result and product-match components. |
| 05_Templates_Public | Home, Journey, shop, editorial, about, support and legal. |
| 06_Templates_Commerce | PDP, cart, checkout, confirmation and order. |
| 07_Templates_Account | Auth, My Journey, result, orders, settings and community status. |
| 08_Prototype_P0 | End-to-end ID and EN critical flows with normal and recovery states. |
| 09_Archive | Superseded explorations clearly marked; never used as developer reference. |

**Naming:** `[PageID]_[Locale]_[Viewport]_[State]`, for example `GC-PG-011_ID_360_Default`. Component variants use `GC-CMP-###/property=value`. Every Ready ticket links the exact frame, not only a Figma project homepage.

## 8. Next.js / Payload / Medusa Mapping

- Foundations become typed design tokens and CSS variables generated from the approved source, never copied ad hoc from screenshots.
- Core components live in a shared React UI layer with documented props and states.
- Editorial blocks are modeled in Payload and rendered by an allow-listed block registry.
- Commerce components read price, stock, variant and order data from Medusa through server-side/application adapters.
- Assessment components receive stable field/result contracts from NestJS rules services based on Gate B. AI text is one validated field source, not the component decision engine.
- Visual references that mention Gutenberg or WooCommerce are mapped conceptually only; those implementation notes are superseded by Gate A.

## 9. Component Definition of Done

- Figma component has stable ID, variants, auto-layout, constraints and ID/EN stress content.
- 360/768/1024/1440 behavior is annotated.
- Default, hover where relevant, focus, active/selected, disabled, loading, error and success states exist.
- Keyboard order, accessible name, ARIA pattern and live announcement behavior are documented.
- No essential information depends only on color, motion, hover or an image.
- React implementation uses approved token references and has a Storybook/test equivalent or documented preview.
- Visual QA and accessibility acceptance references are linked to the component ID.



\newpage


# ITS FAISHA™
## Annotated Responsive Wireframe Specification

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-04 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Gilang - UX/UI |
| Approver | Faris and Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan urutan konten, responsive behavior, annotation dan frame matrix yang harus dibuat di Figma. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Deliverable Status

Native wireframes do not yet exist. The table below is the mandatory production brief. It does not claim visual approval and cannot be used as the final design reference until corresponding Figma frames receive stable IDs and approval.

## 2. Required Frame Matrix

Every P0 template must have these eight minimum production frames:

| Locale | 360 | 768 | 1024 | 1440 |
|---|---|---|---|---|
| Bahasa Indonesia | Required | Required | Required | Required |
| English | Required | Required | Required | Required |

For interactive templates, additional frames are required for all states in FAISHA-GC-06, not only the default screen.

## 3. Annotated Template Specifications

| Wireframe ID | Template | Desktop content order | Mobile behavior | Critical annotation |
|---|---|---|---|---|
| GC-WF-001 | Home | Header > Hero > value proof > analysis CTA > Journey > featured products > rituals > community lite > trust > footer | Hero copy/image stack; cards horizontal snap; CTA full-width when helpful | Keep one primary CTA per viewport; no rights-uncleared production image. |
| GC-WF-002 | The Journey | Header > breadcrumb > intro > framework > journey stages > founder context > next step > footer | Stages become vertical sequence; decorative layers reduced | Framework names must match approved baseline; no therapeutic claims. |
| GC-WF-003 | Shop/Collection | Header > intro > controls > product grid > education > analysis CTA > footer | Filters in accessible disclosure; 2-column cards at suitable width | Non-purchasable/out-of-stock states explicit. |
| GC-WF-004 | Product detail | Header > gallery > product facts/price/status > scent story > Crystal/ritual > fixed-formula disclosure > support > footer | Gallery before facts; sticky purchase panel only when purchasable; accordion detail | Product Master and Gate B mapping required. |
| GC-WF-005 | Cart | Header > items > totals > shipping/returns summary > checkout CTA > support | Single-column; totals remain visible near CTA | No hidden fees; source totals from Medusa. |
| GC-WF-006 | Checkout | Header minimal > progress > contact > address > shipping > payment > consent > order review > submit | Single-column sections; error summary above form; no decorative distraction | Vendor and Gate E approval required before live. |
| GC-WF-007 | Analysis landing | Header > purpose > what user receives > boundaries > 18+ confirmation/consent > start > FAQ | Short orientation; start CTA after essential explanation | Non-diagnostic and AI boundaries visible before start. |
| GC-WF-008 | Assessment question | Minimal header > progress > question > choices > back/continue > save/recovery note | One question per screen; touch targets >=44px; sticky action only if not obscuring content | Exact question/options only from Gate B. |
| GC-WF-009 | Processing | Minimal header > status heading > calm indicator > explanation > fallback/recovery region | Motion reduced/replaceable; stable layout | Do not imply AI is deciding identity. |
| GC-WF-010 | Guest preview | Minimal header > preview heading > archetype placeholder > three keywords > energy/scent summary > save CTA > privacy note | Stack cards; result token status handled | Exact result fields/copy from Gate B. |
| GC-WF-011 | Registration/Login | Brand mark > form > age/terms/consent > action > alternate path > support | Single-column, autofill-friendly, visible labels | Optional marketing consent separated. |
| GC-WF-012 | Registered result | Header > result identity > seven sections > primary/alternative musk > Crystal Trinity > ritual > product match > next step > disclosure | Sections stacked with optional accessible accordion; sticky section index only if tested | All substantive analysis fields blocked by Gate B. |
| GC-WF-013 | My Journey dashboard | Header > greeting/status > next-step card > saved result > order/unlock > ritual/community > support | One-column priority; secondary cards compact | Entitlement determines visibility; no empty dead end. |
| GC-WF-014 | Community landing/join | Header > purpose > eligibility > experience > safety/guidelines > join CTA/form > appeal/support | Eligibility and consent before submit; no gender inference UI | Self-declaration only; 18+. |
| GC-WF-015 | Journal/Ritual editorial | Header > article/ritual hero > summary > content > steps/prompts > related content > CTA > footer | Long-form typography; TOC optional; no private entry form in R1 | Journal is editorial only. |
| GC-WF-016 | Support/FAQ | Header > search/topics > FAQ > contact paths > response expectations > footer | Search and accordion keyboard accessible | No unsupported service-time promise. |
| GC-WF-017 | Legal/consent | Header > title/version/effective date > structured sections > preferences/action > contact > footer | Readable long form, anchor list, reflow at 200% | Final text owned by Gate E. |
| GC-WF-018 | System/error/offline | Minimal header > state icon/text > what happened > recovery action > support/ref ID | No decorative heavy assets; actions easy to reach | No technical detail or PII leakage. |

## 4. Annotation Standard

Each Figma frame must show:

- Page ID, locale, viewport and state.
- Content source: Payload collection/field, Medusa field, NestJS/API contract, static approved copy or Gate B field ID.
- Component ID for every reusable component.
- Access requirement and noindex/index behavior.
- Primary and secondary CTA, including disabled/locked conditions.
- Error, empty, loading, offline, permission and recovery links.
- Analytics event reference at meaningful action points.
- Keyboard order and live-region behavior where not obvious.
- Image ratio, crop focal point, alt-text source and rights status.
- Truncation/wrapping rule for long bilingual content.

## 5. Content Stress Cases

| Case | Required test |
|---|---|
| Long Indonesian heading | At least two lines on 360px without clipping or orphaned control. |
| Long English navigation label | No overlap with account/locale controls. |
| Missing optional image | Layout remains coherent and does not show broken placeholder. |
| Product non-purchasable | Education remains visible; no active purchase affordance. |
| Out-of-stock alternative | Identity/result stays unchanged; approved alternative appears separately. |
| AI fallback result | All deterministic result facts remain visible; fallback notice is calm and transparent. |
| Validation errors | Summary and inline errors retain user input and are keyboard reachable. |
| 200% zoom | No two-dimensional scrolling for normal content; controls remain operable. |
| Reduced motion | Processing and transitions remain understandable without animation. |
| Missing translation in non-production | Approved fallback language displays; raw key never reaches user. |

## 6. Wireframe Acceptance

- All P0 Page IDs have a default frame in both languages and four mandatory widths.
- Critical flows have connected prototypes for success and recovery paths.
- No Figma frame uses final assessment/archetype/Crystal wording without an exact Gate B reference.
- No frame presents a future capability as active R1 functionality.
- Design reviewers Faris and Davina approve the visual/brand reference; Gilang records technical feasibility; Revyna approves copy parity.



\newpage


# ITS FAISHA™
## User Flows & Screen-State Specification

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-05 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Gilang - UX/UI / Technical Ticket Owner |
| Approver | Faris and Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan langkah, success condition, recovery, access dan event untuk critical R1 journeys. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Flow Governance

- Flow IDs are stable and must appear in Figma prototype names, GitHub tickets, acceptance criteria and QA cases.
- A flow is incomplete if it documents only the happy path.
- A user must not lose completed assessment answers, cart intent or safe return context after a recoverable error.
- Idempotency and source-of-truth rules are technical responsibilities, but the user experience must explain the resulting state without duplicate action pressure.
- Gate B controls the assessment inputs and result meaning; this document controls only the experience sequence and recovery contract.

## 2. Critical Flow Register

| Flow ID | Flow | Actor | Primary path | Success condition | Required recovery | Minimum events |
|---|---|---|---|---|---|---|
| GC-FLOW-001 | Discover to analysis start | Guest 18+ | Home/campaign -> Analysis landing -> boundaries/consent -> Start | Start accepted and assessment session created | Age/consent not met -> no session; safe explanation | analysis_landing_view; assessment_start |
| GC-FLOW-002 | Complete assessment | Guest 18+ | Question 1..N -> validate -> save progress -> submit -> rules processing | Deterministic input payload accepted | Validation/network/session recovery; resume without duplicate submission | question_view; answer_selected; assessment_completed |
| GC-FLOW-003 | Preview to registration | Guest with valid result token | Processing -> preview -> save result CTA -> registration/login -> token claim | Result attached to stable account | Expired token, duplicate account, login recovery | preview_view; save_result_click; result_claimed |
| GC-FLOW-004 | Registered result and match | Registered | Result -> seven sections -> musk/Crystal/product explanation -> product detail | User understands result and next action | AI fallback; product unavailable; unapproved/candidate Gate B content remains fixture-only in non-production | result_view; result_section_view; product_match_click |
| GC-FLOW-005 | Purchase | Guest/registered | PDP -> cart -> checkout -> payment -> confirmation | Order confirmed once and status visible | Non-purchasable, stock change, payment pending/failed, duplicate callback | add_to_cart; checkout_start; payment_status; order_confirmed |
| GC-FLOW-006 | Bespoke unlock | Customer paid order | Order event -> entitlement evaluation -> unlock -> dashboard/result deep content | Eligible benefit granted once | Retry queue; manual support; refund revoke rule | entitlement_granted; unlock_view |
| GC-FLOW-007 | Return to My Journey | Registered/customer | Login -> dashboard -> prioritized next step -> result/order/ritual/community | No repeated completed step; next action available | Empty dashboard fallback; expired session | dashboard_view; next_step_click |
| GC-FLOW-008 | Community join | Registered 18+ | Landing -> join -> self-declaration/guidelines/consent -> submit -> status | Request recorded; manual review path | Not eligible, pending, declined, appeal, support | community_join_start; submitted; status_view |
| GC-FLOW-009 | Authentication recovery | Any account user | Login error -> recovery request -> email -> reset -> return intent | Password updated and safe return | Unknown email response remains privacy-safe; expired token | recovery_requested; reset_completed |
| GC-FLOW-010 | Language switch | Any | Current localized page -> switch -> equivalent route/content | Same task and state retained where safe | Missing translation -> approved fallback + internal log | language_changed; translation_fallback |
| GC-FLOW-011 | Support request | Any | Support -> category -> form -> submit -> confirmation/reference | Ticket recorded without duplicate | Validation/network error; attachment policy if later approved | support_start; support_submitted |
| GC-FLOW-012 | Consent update | Any/registered | Privacy preferences -> review purposes -> change -> save -> confirmation | New version/time recorded; downstream suppression applied | Save failure leaves previous state and explains retry | consent_view; consent_updated |

## 3. Detailed Flow Requirements

### 3.1 Discover -> Assess -> Preview -> Save

1. Visitor enters a localized public page.
2. The page explains what Personal Fragrance Analysis provides and what it does not provide.
3. Before assessment start, user confirms R1 age eligibility and sees required consent/purpose information.
4. System creates a non-identifying assessment session and presents one question per screen.
5. Answers are validated and saved using the Gate B version ID.
6. Submission is processed by the deterministic rules engine.
7. Guest preview displays only the Gate B-approved preview fields.
8. Save CTA leads to registration or login; no forced registration before the preview.
9. After successful account association, the registered result becomes available in My Journey.

**Blocked content:** question text/options, score contributions, archetype values, confidence/tie-breaker, Crystal mapping and AI templates cannot be finalized without Gate B GTB-00..05 v1.0.

### 3.2 Result -> Product -> Purchase -> Unlock

1. Registered result presents the seven approved result blocks.
2. Product match explanation separates identity/result facts from stock availability.
3. Product detail accurately explains that the perfume formula is fixed; personalization comes from analysis, selected profile, Crystal Trinity, ritual and narrative.
4. If Product Master is incomplete, the product remains non-purchasable and no live checkout path is shown.
5. A live purchase path activates only after Product Master, vendor, finance, privacy/security and acceptance dependencies are closed.
6. Confirmed paid order creates the applicable entitlement once.
7. Unpaid/pending/failed order does not display an unlocked benefit.
8. Refund/reversal follows the approved entitlement rule and shows a support path without exposing internal logic.

### 3.3 Community Lite

1. Public landing explains purpose, intended audience, weekly experience and safety expectations.
2. Join requires stable account, age eligibility and self-declaration.
3. No KTP-specific gate, biometric check, photo/name inference or AI gender classification is displayed or performed.
4. Submission enters a manual review/status flow.
5. Pending, approved, declined and appeal states use respectful bilingual copy.
6. Active community may use an external channel; private external conversation is not presented as imported platform data.

### 3.4 Locale Switching

- Equivalent Page ID is retained when a translation exists.
- Form/assessment state is preserved only when the content/version contract is equivalent and safe.
- A locale change never changes score, archetype, product match, consent choice or order data.
- Missing translation uses an approved fallback language and logs the missing key; raw content keys are never user-visible.

## 4. Flow Acceptance Matrix

| Requirement | Pass condition |
|---|---|
| No dead end | Every terminal screen has one safe next step. |
| No duplicate action | Payment, assessment submit, support submit and entitlement states prevent repeat writes or show the existing outcome. |
| Bilingual parity | ID and EN flows reach the same outcome and expose equivalent choices. |
| Access safety | Private result/order/community status cannot be reached by unauthorized user or public search. |
| Recovery | Network, server, session, token and validation failures preserve safe data and explain recovery. |
| Accessibility | Keyboard, screen-reader and reduced-motion users can complete each P0 flow. |
| Traceability | Every flow maps to page/component IDs, tickets, events and QA references. |



\newpage


# ITS FAISHA™
## UI State Catalogue

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-06 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Gilang - UX/UI / Frontend |
| Approver | Faris - QA/Test |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan states wajib, recovery, copy key dan telemetry agar setiap component/page tidak hanya mendesain happy path. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Global State Rules

- State names and IDs are shared by Figma, React implementation and QA.
- Every state keeps the user informed about what happened, what is safe, and what can be done next.
- Errors do not expose stack traces, provider names, tokens, private data or whether an unrelated account exists.
- Loading and processing wording does not imply that AI determines score, identity, archetype, Crystal Trinity or product match.
- Locked state states the actual eligibility or entitlement boundary; it does not use shame, false scarcity or urgency.
- Toasts are supplemental and never the only location of an error, consent change or important confirmation.
- All state copy exists in ID and EN with the same meaning.

## 2. State Register

| State ID | State | Trigger | Required UI behavior | Recovery | Telemetry |
|---|---|---|---|---|---|
| GC-STATE-001 | Initial loading | Data request started | Skeleton for stable layout; preserve heading/context | Retry only if request fails | page_load_start |
| GC-STATE-002 | Slow loading | Threshold exceeded | Explain delay without promising time; keep safe cancel/back | Retry/cancel | slow_request |
| GC-STATE-003 | Empty collection | Valid response has no items | Explain no item and provide relevant alternative | Browse analysis/support | empty_state_view |
| GC-STATE-004 | No search results | Search has zero matches | Echo safe query; suggestions and clear search | Edit/clear query | search_no_result |
| GC-STATE-005 | Inline field error | Field invalid | Specific message linked to field; retain input | Correct field | field_error |
| GC-STATE-006 | Form error summary | One or more invalid fields | Top summary with links; no data loss | Move to first error | form_validation_failed |
| GC-STATE-007 | Network error | Request cannot reach service | Neutral wording; do not expose internals | Retry; preserve safe draft | network_error |
| GC-STATE-008 | Server error | 5xx or unexpected response | Reference ID, retry, support path | Retry/support | server_error |
| GC-STATE-009 | Offline | Browser offline | Show cached-safe content only; block unsafe write | Retry when online | offline_view |
| GC-STATE-010 | Success confirmation | Write completed | State what happened and next step | Continue/view record | success_view |
| GC-STATE-011 | Permission denied | Authenticated user lacks access | Explain access boundary without data disclosure | Back/support | permission_denied |
| GC-STATE-012 | Locked benefit | Entitlement absent | Explain requirement accurately; no manipulation | View eligible path | locked_view |
| GC-STATE-013 | Deferred feature | Route/CTA is future scope | Do not expose unfinished interactive control | Return to current journey | deferred_feature_view |
| GC-STATE-014 | Product non-purchasable | Commercial master incomplete | Show product education; disable purchase clearly | Assessment/notify only if approved | product_non_purchasable |
| GC-STATE-015 | Out of stock | Stock master reports zero | Show status and approved alternatives only | View alternative/support | out_of_stock_view |
| GC-STATE-016 | Payment pending | Provider has not confirmed | No duplicate payment CTA without provider rule | Refresh/view order | payment_pending |
| GC-STATE-017 | Payment failed | Provider reports failure | Explain next safe action; keep order reference | Retry with approved path/support | payment_failed |
| GC-STATE-018 | Session expired | Auth/session token invalid | Preserve non-sensitive intent and return path | Login again | session_expired |
| GC-STATE-019 | Assessment resume | Saved incomplete assessment exists | Show saved progress and restart option | Resume/restart | assessment_resume_view |
| GC-STATE-020 | Assessment processing | Rules engine calculating | Explain deterministic analysis step | Wait/cancel only if safe | assessment_processing |
| GC-STATE-021 | AI narrative fallback | AI unavailable/invalid output | Render approved deterministic template; do not hide result | Continue with fallback | ai_fallback_used |
| GC-STATE-022 | Result token invalid/expired | Guest preview link invalid | No result data disclosure; offer restart/login | Restart/login/support | result_token_invalid |
| GC-STATE-023 | Consent required | Purpose needs consent | Purpose-specific choice; no pre-checked optional consent | Choose/continue without optional | consent_prompt |
| GC-STATE-024 | Community pending | Join request submitted | Explain review state and appeal/support route | View status | community_pending |
| GC-STATE-025 | Community declined | Request declined | Respectful wording; do not expose sensitive review notes | Appeal/support | community_declined |
| GC-STATE-026 | Community appeal | User starts appeal | Explain information requested and process | Submit/cancel | community_appeal_start |
| GC-STATE-027 | Maintenance | Planned service unavailability | Explain affected service and safe alternatives | Retry/support | maintenance_view |
| GC-STATE-028 | Missing translation | Localized value absent | Never display raw key; use approved fallback language and log | Continue/report internally | translation_fallback |
| GC-STATE-029 | PWA update available | New client bundle ready | Non-blocking update notice unless security critical | Refresh later/now | pwa_update_available |
| GC-STATE-030 | Duplicate submission prevented | Idempotency blocks repeat write | Confirm existing action status instead of error blame | View existing record | duplicate_prevented |

## 3. Copy-Key Convention

Use stable English canonical keys, for example:

```text
system.network_error.title
system.network_error.body
system.network_error.action_retry
assessment.ai_fallback.notice
commerce.product_non_purchasable.label
community.status.pending.body
```

The key is not the English user-facing copy. Both `id` and `en` values are stored and reviewed. A missing localized value triggers `GC-STATE-028` and cannot silently ship as a raw key.

## 4. State Coverage Requirement by Component

| Component family | Mandatory states |
|---|---|
| Navigation | default, current, open/closed, focus, authenticated, missing translation, offline-safe behavior |
| Forms | default, focus, filled, invalid, error summary, disabled, submitting, success, network/server failure |
| Commerce | available, non-purchasable, out of stock, updating, payment pending, failed, confirmed, duplicate prevented |
| Assessment | initial, saved/resume, answered, validation error, processing, slow, rules failure, AI fallback, token invalid |
| Account | anonymous, loading, authenticated, permission denied, session expired, empty, success |
| Community | not joined, pending, approved, declined, appeal, support escalation |
| Editorial | loading, empty, unpublished/missing, media unavailable, offline cached |
| System | 404, 500, maintenance, offline, update available |

## 5. QA Evidence

For each P0 Page ID, QA must record state test references for every applicable state. Screenshots alone are insufficient; evidence includes interaction result, keyboard behavior, announced message, preserved data and emitted event/reference ID.



\newpage


# ITS FAISHA™
## Accessibility Requirements & Acceptance Checklist

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-07 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Gilang - UX/UI / Frontend |
| Approver | Faris - QA/Test |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan accessibility baseline dan evidence wajib untuk seluruh P0 experience. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Commitment Boundary

ITS FAISHA targets WCAG 2.2 AA for R1. This document does not declare conformance. Public conformance wording may be published only after implementation evidence and accessibility review are complete.

## 2. Requirements

| Requirement ID | Area | Requirement | Evidence |
|---|---|---|---|
| GC-A11Y-001 | Standard | Target WCAG 2.2 Level AA for R1 public and authenticated P0 experience. | Audit report before Gate F/G; target is not a claim of certification. |
| GC-A11Y-002 | Semantic structure | One H1, logical H2-H3 hierarchy, landmarks and meaningful document titles. | Heading/landmark audit. |
| GC-A11Y-003 | Keyboard | Every interactive element works by keyboard; no trap except managed modal with escape/close and focus return. | Critical-flow keyboard test. |
| GC-A11Y-004 | Focus | Visible focus indicator with adequate contrast on every control and link. | Visual and automated contrast evidence. |
| GC-A11Y-005 | Skip navigation | Provide skip-to-main and, when needed, skip-to-assessment/form content. | Keyboard test. |
| GC-A11Y-006 | Touch target | Interactive target minimum 44x44 CSS pixels or equivalent spacing exception documented. | Responsive QA. |
| GC-A11Y-007 | Text size | Body minimum 16px on mobile; no essential copy baked into images. | Figma and implementation review. |
| GC-A11Y-008 | Zoom/reflow | Content and function remain usable at 200% zoom without horizontal scrolling for normal vertical content. | Browser test at required widths. |
| GC-A11Y-009 | Color | Text/control contrast meets AA; status never relies only on color. Champagne Gold is not used as small body text. | Token contrast matrix. |
| GC-A11Y-010 | Forms | Persistent labels, instructions before need, programmatic descriptions and clear required/optional state. | Form audit. |
| GC-A11Y-011 | Errors | Inline error linked to field plus error summary linked to invalid controls; input retained. | Negative-path test. |
| GC-A11Y-012 | Choice cards | Choice cards expose radio/checkbox semantics, selected state and keyboard operation. | Assessment component test. |
| GC-A11Y-013 | Live updates | Loading, processing, cart updates, form success and errors use appropriate live announcements without excessive interruption. | Screen-reader test. |
| GC-A11Y-014 | Images | Meaningful images have context-specific alt text; decorative images use empty alt; product image alt identifies actual product/variant. | Asset register review. |
| GC-A11Y-015 | Media | Video has captions/transcript where speech matters; no autoplay audio; poster and controls are accessible. | Media QA. |
| GC-A11Y-016 | Motion | Honor prefers-reduced-motion; no flashing; processing remains understandable without motion. | Reduced-motion test. |
| GC-A11Y-017 | Language | Page language and language changes are programmatically identified; ID/EN switch preserves meaning. | DOM and screen-reader test. |
| GC-A11Y-018 | Dialogs | Accessible name/description, focus management, escape behavior and focus return. | Dialog component test. |
| GC-A11Y-019 | Carousels | Controls have labels, pause/stop where auto movement exists, keyboard support and non-carousel fallback. | Carousel test. |
| GC-A11Y-020 | Authentication | Autofill/password-manager compatible; error wording does not reveal account existence. | Auth test. |
| GC-A11Y-021 | Checkout | Field purpose, error recovery, order review and final submit consequence are explicit. | Checkout critical-path test. |
| GC-A11Y-022 | Assessment/result | Progress, current question, result headings and AI fallback are understandable to screen-reader users. | End-to-end assistive test. |
| GC-A11Y-023 | Cognitive safety | Plain language, predictable navigation, no fake urgency, no shame and no time-limited assessment unless technically necessary and disclosed. | Content/UX review. |
| GC-A11Y-024 | Support | Accessibility contact route exists and does not require the inaccessible feature being reported. | Statement and support test. |

## 3. Critical Path Test Set

The following paths require manual keyboard and screen-reader testing in both languages:

1. Global navigation, language switch and search.
2. Analysis landing, age/consent, assessment questions, validation, processing, guest preview and save/register.
3. Login, password recovery and result retrieval.
4. Registered result, product match and product detail.
5. Cart, checkout, payment result and order confirmation.
6. My Journey dashboard and order detail.
7. Community join, pending, declined and appeal.
8. Privacy preference update and support submission.
9. 404, 500 and offline recovery.

## 4. Required Evidence

| Stage | Evidence |
|---|---|
| Figma readiness | Contrast samples, focus states, text stress, reading order, component annotations and 360/768/1024/1440 review. |
| Component implementation | Automated accessibility checks, semantic review and keyboard behavior. |
| Page integration | No duplicate H1/labels/IDs; meaningful titles; landmarks; responsive reflow. |
| Manual QA | Keyboard and at least one screen reader on critical flows; ID and EN. |
| Release evidence | Open issue list with severity, owner, accepted risk and remediation date; no P0/P1 accessibility defect. |

## 5. Acceptance Rule

A P0 page is not Ready for Development without accessibility criteria and is not Done without evidence for all applicable requirements. A public accessibility statement must list known limitations honestly and provide a tested contact route.



\newpage


# ITS FAISHA™
## Payload CMS Content Model & Taxonomy

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-08 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Gilang - Technical Architect / Revyna - Content Owner |
| Approver | Julian |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan content system of record, localization, workflow dan batas antara Payload, Medusa, NestJS serta Gate B. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. System-of-Record Boundary

| Domain | System of record | Gate C rule |
|---|---|---|
| Editorial content, navigation, localized copy, media and approved templates | Payload CMS | Versioned and reviewed; no commerce or scoring duplication. |
| Products, variants, price, stock, cart and order | Medusa Commerce | Payload may reference stable IDs for editorial display only. |
| Identity, consent record, assessment sessions/results, entitlements and community application state | NestJS/PostgreSQL domain services | Private records are not editable public CMS content. |
| Assessment rules, contribution vectors, tie-breaker, confidence, archetype/musk/Crystal/product mapping | Gate B GTB-00..05 v1.0 implemented by deterministic rules engine | Payload mirrors display content only by stable Gate B IDs. |
| AI narrative generation | Validated server-side adapter after deterministic result | Payload may hold approved templates/fallback; AI cannot change facts. |

## 2. Collection Register

| Collection | Purpose | System | Required fields | Boundary |
|---|---|---|---|---|
| pages | Localized modular public pages | Payload | slug, locale, title, SEO, blocks, status, approvals | No assessment logic or price/stock. |
| navigation | Localized menus and footer groups | Payload | key, locale, items, access hint, order | Routes validated against Page IDs. |
| product_editorial | Story/content companion to Medusa product ID | Payload + Medusa reference | medusaProductId, locale, story, notes, ritual refs, media | Price, stock, variant and order remain Medusa. |
| collections_editorial | Collection story | Payload + Medusa reference | medusaCollectionId, locale, intro, education, media | No duplicate commerce truth. |
| journey_pages | The Journey framework content | Payload | stable framework ID, locale, sections, CTA | Names must match approved baseline. |
| rituals | Public ritual content | Payload | ritualId, locale, purpose, steps, safety, product refs | Personalized ritual uses Gate B stable reference. |
| articles | Journal/editorial articles | Payload | articleId, locale, title, excerpt, body, author, reviewer, media, dates | R1 is editorial; no private entries. |
| article_categories | Journal categories | Payload | categoryId, locale labels, order | No sensitive inferred category. |
| faqs | Support FAQs | Payload | faqId, locale, category, question, answer, reviewer | Support owner approval. |
| support_topics | Support navigation and form categories | Payload | topicId, locale, routing key, instructions | Ticket storage outside public CMS. |
| legal_documents | Versioned legal copy | Payload controlled | documentType, locale, version, effectiveDate, body, approver | Gate E owned; immutable published version snapshot. |
| community_programs | Community Lite public information | Payload | programId, locale, schedule description, guidelines refs | Membership/application data outside CMS. |
| transformation_stories | Consent-controlled stories | Payload controlled | storyId, locale, approved text, attribution mode, consent record ref, expiry | Publish only when consent status valid. |
| media | Production media | Payload | assetId, file, locale-independent metadata, rights status, alt by context, focal point | Blocked if rights/consent unverified. |
| redirects | Approved redirects | Payload/edge config | source, target, locale, statusCode, reason, owner, effective dates | No redirect chain. |
| message_templates | Bilingual email/WhatsApp content | Payload controlled | templateKey, channel, locale, trigger, subject/body, version, approval | Delivery/consent logic remains backend/vendor. |
| assessment_copy | Localized UI instructions only | Payload with Gate B refs | GateBFieldId, locale, approved label/help | Question/scoring source remains Gate B/rules engine. |
| result_content_blocks | Localized narrative shell/fallback refs | Payload with Gate B refs | GateBResultFieldId, locale, template version, status | Cannot change deterministic facts. |
| archetype_mirror | Read-only editorial mirror keyed to Gate B ID | Payload generated/imported | GateBArchetypeId, locale, approved display fields | No authoring without Gate B change control. |
| musk_mirror | Read-only editorial mirror keyed to Gate B ID | Payload generated/imported | GateBMuskId, locale, approved display fields | No mapping logic. |
| crystal_mirror | Read-only editorial mirror keyed to Gate B ID | Payload generated/imported | GateBCrystalId, locale, approved display fields | Claims review required. |

## 3. Common Fields and Governance

Every localized editorial record requires:

- Stable content ID independent of slug and locale.
- Locale: `id` or `en`; translation group ID links equivalents.
- Content status: Draft, In Review, Approved, Scheduled, Published, Superseded, Archived.
- Owner, reviewer, approver, approval date and source references.
- Created/updated timestamps and version note.
- Page/Component/Content Key references where used.
- Rights/consent status for media and stories.
- SEO fields only for indexable public content.
- Preview date and published snapshot/version.

## 4. Localization Rules

- ID and EN are separate reviewed values linked by one translation group.
- Publication of a P0 page requires both languages unless a formally approved exception is recorded.
- Internal stable IDs, API enum values, content keys and route IDs remain English canonical code.
- A translation is not auto-approved because the source language is approved.
- Missing required translation blocks publish for that P0 record; non-production fallback is logged.

## 5. Block Registry

Allowed page blocks must be explicit, typed and previewable. Minimum R1 registry:

| Block ID | Block | Key controls |
|---|---|---|
| block.hero | Hero | heading, body, CTA, media ref, alignment, Page ID context |
| block.richText | Rich text | approved limited marks/headings; no arbitrary script/embed |
| block.journeySteps | Journey steps | stable stage IDs, locale content, order |
| block.cardGrid | Card grid | card type, item refs, layout variant |
| block.productRail | Product rail | Medusa IDs, display mode, non-purchasable state |
| block.ritualSteps | Ritual steps | ritual ID, ordered steps, safety note |
| block.faq | FAQ group | approved FAQ IDs |
| block.testimonial | Transformation story | consent-valid story IDs only |
| block.cta | CTA band | one primary action, destination Page ID |
| block.disclosure | Trust/disclosure | approved controlled copy, version |
| block.support | Support routes | topic IDs and safe fallback |

## 6. Taxonomy Rules

Taxonomies describe public content, not psychological or sensitive inferred status. Allowed taxonomies include content type, ritual theme, product collection, support topic and journey stage where approved. User-specific archetype, emotional need, order, entitlement and community eligibility remain private domain data, not public taxonomy terms.

## 7. Publishing and Audit

- Published legal, claims-sensitive, assessment and message-template records retain immutable version snapshots.
- Payload role permissions follow least privilege; editors cannot alter role/access or commerce truth.
- Deleting a referenced approved item requires impact analysis and redirect/replacement plan.
- Gate B mirror collections are imported/updated only through controlled change with Gate B version reference.



\newpage


# ITS FAISHA™
## Bilingual Master Copy Deck

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-09 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Revyna - Content/CRM |
| Approver | Davina; specialist review by content type |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menyediakan canonical content keys dan draft Bahasa Indonesia/English untuk P0 UI, assessment, result, system states, email dan WhatsApp. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Status Boundary

This copy deck is a working bilingual source, not publication approval. Bahasa Indonesia assessment wording is copied from GTB-02 candidate v0.1. English assessment and archetype prose in this document is a Gate C translation draft and requires semantic review. A translation change that alters meaning requires the relevant Gate B/content version process.

Gate E owns final legal/privacy/consent wording. Product Master owns product facts. No copy key may invent price, stock, notes, formula, Crystal ID, R&D evidence or product claim.

## 2. Copy Principles

- Meaning parity is required; word-for-word translation is not required.
- Both languages must state the same eligibility, price/status, consent, AI boundary and recovery consequence.
- Brand and trademark names remain in approved canonical form.
- No diagnosis, mind-reading, custom-liquid claim, guaranteed outcome, Crystal healing or false AI decision authority.
- Optional marketing consent is separate from required service/terms acknowledgement.
- No shame, false urgency, unsupported scarcity or manipulative countdown.

## 3. Core UI Copy Register

| Content key | Context | Bahasa Indonesia draft | English draft | Status/dependency |
|---|---|---|---|---|
| global.nav.home | Global navigation | Beranda | Home | Draft - Revyna |
| global.nav.shop | Global navigation | Belanja | Shop | Draft - Revyna |
| global.nav.journey | Global navigation | Perjalananmu | The Journey | Draft - Revyna |
| global.nav.analysis | Global navigation | Analisis Aroma | Fragrance Analysis | Draft - Revyna |
| global.nav.rituals | Global navigation | Ritual | Rituals | Draft - Revyna |
| global.nav.community | Global navigation | Komunitas | Community | Draft - Revyna |
| global.nav.journal | Global navigation | Jurnal | Journal | Draft - Revyna |
| global.nav.about | Global navigation | Tentang | About | Draft - Revyna |
| global.nav.support | Global navigation | Bantuan | Support | Draft - Revyna |
| global.account.signin | Account action | Masuk | Sign in | Draft - Revyna |
| global.account.journey | Account action | Perjalananku | My Journey | Draft - Revyna |
| home.hero.eyebrow | Home hero | ITS FAISHA™ - One Soul, One Journey, One Transformation | ITS FAISHA™ - One Soul, One Journey, One Transformation | Brand review |
| home.hero.title | Home hero | Temukan aroma yang terasa lebih dekat dengan dirimu. | Discover a fragrance that feels closer to who you are. | Draft - Revyna/Davina |
| home.hero.body | Home hero | Mulai dari refleksi singkat, pahami arah aromamu, lalu lanjutkan perjalanan yang sesuai dengan pilihanmu. | Begin with a short reflection, understand your fragrance direction, and continue with the journey that fits your choices. | Draft - Revyna |
| home.hero.primary | Home CTA | Mulai Analisis Aroma | Start Fragrance Analysis | Draft - Revyna |
| home.hero.secondary | Home CTA | Jelajahi Davina Signature™ | Explore Davina Signature™ | Draft - Revyna |
| journey.hero.title | Journey page | Satu perjalanan untuk mengenal, merawat, dan menumbuhkan dirimu. | One journey to know, care for, and grow into yourself. | Draft - Revyna/Davina |
| shop.hero.title | Shop | Davina Signature™ by ITS FAISHA™ | Davina Signature™ by ITS FAISHA™ | Brand baseline |
| shop.hero.body | Shop | Jelajahi koleksi aroma dengan informasi yang jelas tentang karakter, ritual, dan ketersediaannya. | Explore fragrance collections with clear information about character, ritual, and availability. | Draft - product review |
| commerce.non_purchasable.label | Product state | Belum tersedia untuk dibeli | Not yet available for purchase | Draft - operations |
| commerce.non_purchasable.body | Product state | Informasi produk ini masih dalam proses finalisasi. Tombol pembelian akan tersedia setelah data, harga, stok, aset, dan persetujuan produk lengkap. | This product information is still being finalized. Purchase will be enabled only after product data, price, stock, assets, and approvals are complete. | Aligned Gate A; review Faris |
| product.fixed_formula.disclosure | Product disclosure | Formula parfum tersedia dalam varian tetap. Pengalaman personal dibentuk melalui hasil analisis, pilihan profil aroma, Crystal Trinity, ritual, dan narasi yang relevan. | The fragrance formula is offered in fixed variants. The personalized experience is shaped through analysis results, scent-profile selection, Crystal Trinity, ritual, and relevant narrative. | Draft - product/claims review |
| analysis.hero.title | Analysis landing | Kenali arah aroma yang lebih selaras dengan perjalananmu. | Discover a fragrance direction that feels more aligned with your journey. | Draft - Gate B wording review |
| analysis.hero.body | Analysis landing | Jawab rangkaian pertanyaan reflektif untuk menerima hasil terstruktur dan rekomendasi yang dapat kamu pahami. | Answer a set of reflective questions to receive a structured result and an explainable recommendation. | Draft - Gate B |
| analysis.boundary.non_diagnostic | Analysis disclosure | Pengalaman ini bersifat reflektif dan bukan diagnosis medis atau psikologis. | This experience is reflective and is not a medical or psychological diagnosis. | Draft - Gate B/Gate E |
| analysis.boundary.ai | Analysis disclosure | Rules engine menentukan hasil terstruktur. AI hanya membantu menarasikan hasil tersebut dan tidak menentukan skor, archetype, Crystal Trinity, atau kecocokan produk. | The rules engine determines the structured result. AI only helps narrate that result and does not determine the score, archetype, Crystal Trinity, or product match. | Aligned Gate A; legal/content review |
| analysis.age.label | Analysis eligibility | Saya berusia 18 tahun atau lebih. | I am 18 years old or older. | Gate A; Gate E review |
| analysis.start | Analysis CTA | Mulai Analisis | Start Analysis | Draft - Revyna |
| assessment.progress | Assessment | Pertanyaan {{current}} dari {{total}} | Question {{current}} of {{total}} | Total from Gate B |
| assessment.question.prompt | Assessment | {{GTB_QUESTION.prompt_id}} | {{GTB_QUESTION.prompt_en_draft}} | GTB-02 ID candidate; EN semantic review required |
| assessment.question.option | Assessment | {{GTB_OPTION.label_id}} | {{GTB_OPTION.label_en_draft}} | GTB-02 ID candidate; EN semantic review required |
| assessment.processing.title | Processing | Kami sedang menyusun hasil terstrukturmu. | We are preparing your structured result. | Draft - Gate B |
| assessment.processing.body | Processing | Jawabanmu sedang diproses oleh aturan yang telah ditetapkan. Setelah itu, narasi akan ditampilkan menggunakan fakta hasil yang sama. | Your answers are being processed by predefined rules. The narrative will then be presented using the same result facts. | Draft - Gate B/content |
| preview.title | Guest preview | Sekilas tentang arah aromamu | A first look at your fragrance direction | Draft - Gate B |
| preview.archetype | Guest preview | {{GTB_ARCHETYPE.name_id}} | {{GTB_ARCHETYPE.name_en}} | GTB-03 candidate v0.1; TBD-B-01 |
| preview.keywords | Guest preview | {{GTB_ARCHETYPE.keywords_id}} | {{GTB_ARCHETYPE.keywords_en_draft}} | GTB-03 candidate v0.1; EN review required |
| preview.save | Guest preview CTA | Simpan dan lihat hasil lengkap | Save and view your full result | Draft - access model |
| auth.register.title | Registration | Simpan hasilmu di Perjalananku | Save your result in My Journey | Draft - Revyna |
| auth.register.age | Registration | R1 tersedia untuk pengguna berusia 18 tahun atau lebih. | R1 is available to users who are 18 years old or older. | Gate A; Gate E review |
| auth.marketing.optional | Registration consent | Saya ingin menerima inspirasi perjalanan dan informasi produk. Pilihan ini bersifat opsional dan dapat diubah kapan saja. | I would like to receive journey inspiration and product information. This choice is optional and can be changed at any time. | Draft - Gate E/CRM |
| result.title | Registered result | Hasil Personal Fragrance Analysis-mu | Your Personal Fragrance Analysis Result | Draft - Gate B |
| result.block.1 | Result section | Your Davina Aroma Archetype™ | Your Davina Aroma Archetype™ | GTB candidate / content approval pending |
| result.block.2 | Result section | The Soul Within You | The Soul Within You | GTB candidate / content approval pending |
| result.block.3 | Result section | Your Emotional Fragrance Need | Your Emotional Fragrance Need | GTB candidate / content approval pending |
| result.block.4 | Result section | Your Signature Scent Profile™ | Your Signature Scent Profile™ | GTB candidate / content approval pending |
| result.block.5 | Result section | Your Davina Signature Match | Your Davina Signature Match | GTB candidate / content approval pending/Product Master |
| result.block.6 | Result section | One Personal Ritual | One Personal Ritual | GTB candidate / content approval pending |
| result.block.7 | Result section | The Journey of You™ Closing | The Journey of You™ Closing | GTB candidate / content approval pending |
| result.ai_fallback.notice | Result fallback | Narasi personal sedang tidak tersedia. Hasil terstrukturmu tetap dapat dilihat menggunakan penjelasan yang telah disetujui. | The personal narrative is currently unavailable. Your structured result is still available using an approved explanation. | GTB-04 candidate / GTB candidate / content approval pending |
| result.product.explanation | Product match | Rekomendasi ini mengikuti hasil dan mapping yang telah ditetapkan. Ketersediaan stok ditampilkan secara terpisah dan tidak mengubah hasilmu. | This recommendation follows the approved result and mapping. Stock availability is shown separately and does not change your result. | Gate B + product review |
| dashboard.title | My Journey | Selamat datang di Perjalananku | Welcome to My Journey | Draft - Revyna |
| dashboard.next_step | My Journey | Langkah berikutnya untukmu | Your next step | Draft; rules/entitlement driven |
| community.hero.title | Community | Beautiful Soul Community™ by ITS FAISHA™ | Beautiful Soul Community™ by ITS FAISHA™ | Brand baseline |
| community.eligibility | Community | Komunitas ini ditujukan bagi pengguna berusia 18 tahun atau lebih yang mengidentifikasi diri sebagai perempuan. Verifikasi dilakukan melalui pernyataan diri, bukan identifikasi biometrik atau inferensi AI. | This community is intended for users aged 18 or older who identify as women. Eligibility uses self-declaration, not biometric identification or AI inference. | Gate A; Gate E review |
| community.join.declaration | Community join | Saya menyatakan bahwa saya berusia 18 tahun atau lebih, mengidentifikasi diri sebagai perempuan, dan setuju mengikuti panduan komunitas. | I declare that I am 18 or older, identify as a woman, and agree to follow the community guidelines. | Gate A; Gate E review |
| community.pending | Community status | Permintaanmu telah diterima dan sedang ditinjau. | Your request has been received and is being reviewed. | Draft - operations |
| community.declined | Community status | Kami belum dapat menyetujui permintaan ini. Kamu dapat melihat pilihan banding atau menghubungi tim dukungan. | We are not able to approve this request at this time. You can review the appeal option or contact support. | Draft - operations/legal |
| journal.hero.title | Journal Lite | Ruang untuk membaca, merefleksikan, dan melanjutkan perjalanan. | A space to read, reflect, and continue your journey. | Draft - Revyna |
| journal.scope.notice | Journal Lite | Pada R1, Jurnal berisi artikel dan inspirasi refleksi. Catatan pribadi digital belum tersedia. | In R1, Journal provides articles and reflection inspiration. A private digital journal is not yet available. | Scope disclosure |
| support.hero.title | Support | Bagaimana kami dapat membantu? | How can we help? | Draft - Saidah/Revyna |
| support.submit.success | Support | Pesanmu telah diterima. Simpan nomor referensi ini: {{reference_id}}. | Your message has been received. Keep this reference number: {{reference_id}}. | Draft - support |
| consent.save.success | Consent | Pilihan privasimu telah diperbarui. | Your privacy choices have been updated. | Draft - Gate E |
| system.network_error.title | System | Koneksi terputus | Connection lost | Draft - Revyna |
| system.network_error.body | System | Kami belum dapat menyelesaikan permintaanmu. Periksa koneksi dan coba lagi. Informasi yang aman akan tetap dipertahankan jika memungkinkan. | We could not complete your request. Check your connection and try again. Safe information will be retained where possible. | Draft - UX |
| system.server_error.title | System | Ada kendala pada layanan | There is a service issue | Draft - Revyna |
| system.server_error.body | System | Coba kembali atau hubungi Bantuan dengan nomor referensi {{reference_id}}. | Try again or contact Support with reference number {{reference_id}}. | Draft - support |
| system.offline.title | PWA offline | Kamu sedang offline | You are offline | Draft - Revyna |
| system.offline.body | PWA offline | Sebagian konten yang tersimpan masih dapat dibaca. Tindakan yang memerlukan koneksi akan tersedia setelah kamu online kembali. | Some saved content may still be available to read. Actions that require a connection will be available when you are online again. | Draft - UX |
| system.404.title | System | Halaman tidak ditemukan | Page not found | Draft - Revyna |

## 4. Assessment Question Register

| Question ID | Chapter | Layer | Interaction | Prompt ID | Prompt EN draft | Helper ID | Helper EN draft | Status |
|---|---|---|---|---|---|---|---|---|
| Q01 | Mengenali Dirimu | IDENTITY | Scenario cards | Saat memasuki ruang baru, cara mana yang paling dekat dengan dirimu hari ini? | When you enter a new space, which way of showing up feels closest to you today? | Pilih yang paling terasa alami, bukan yang menurutmu paling ideal. | Choose what feels most natural, not what you think is most ideal. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q02 | Mengenali Dirimu | IDENTITY | Paired statements | Dalam memilih sesuatu untuk dirimu, arah mana yang biasanya paling meyakinkan? | When choosing something for yourself, which direction usually feels most convincing? | Bayangkan pilihan sehari-hari, bukan hanya parfum. | Think about everyday choices, not only fragrance. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q03 | Mendengar Perasaanmu | EMOTION | Emotional direction cards | Akhir-akhir ini, kualitas apa yang ingin kamu rasakan lebih sering melalui ritual aroma? | Lately, which quality would you like to experience more often through a fragrance ritual? | Ini adalah arah pengalaman, bukan kondisi kesehatan atau diagnosis. | This is an experiential direction, not a health condition or diagnosis. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q04 | Mendengar Perasaanmu | EMOTION | Micro-ritual cards | Ketika hari terasa penuh, bentuk ruang kecil apa yang paling ingin kamu ciptakan? | When the day feels full, what kind of small space would you most like to create? | Pilih pengalaman yang paling kamu butuhkan saat ini. | Choose the experience you feel you need most right now. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q05 | Cara Kamu Melangkah | MINDSET | Situational choice | Saat menghadapi perubahan, pendekatan mana yang paling mendekati caramu? | When facing change, which approach feels closest to the way you move? | Tidak ada pendekatan yang lebih baik; pilih yang paling sering terjadi. | No approach is better; choose what happens most often. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q06 | Mengenali Ritmemu | ENERGY | Discrete visual spectrum | Energi mana yang paling menggambarkan ritmemu hari ini? | Which energy best describes your rhythm today? | Pilih satu posisi; hasil menggambarkan keadaan saat ini, bukan identitas permanen. | Choose one position; the result reflects your current state, not a permanent identity. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q07 | Ritual dan Kebiasaan | BEHAVIOR | Occasion cards | Kapan fragrance biasanya terasa paling berarti bagimu? | When does fragrance usually feel most meaningful to you? | Pilih konteks yang paling sering atau paling ingin kamu bangun. | Choose the context that happens most often or that you most want to build. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q08 | Ritual dan Kebiasaan | BEHAVIOR | Presence cards | Bagaimana kamu ingin aroma hadir di sekitarmu? | How would you like fragrance to be present around you? | Ini menggambarkan gaya kehadiran aroma, bukan tingkat kualitas produk. | This describes the style of fragrance presence, not product quality. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q09 | Menemukan Kebutuhan Aromamu | NEED | Intention cards | Peran utama apa yang kamu harapkan dari pengalaman aroma saat ini? | What primary role do you hope fragrance will play for you right now? | Pilih satu arah yang paling penting bagimu hari ini. | Choose the one direction that matters most to you today. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q10 | Menemukan Kebutuhan Aromamu | NEED | Scent-family discovery cards | Arah aroma mana yang paling membuatmu ingin mendekat? | Which fragrance direction makes you most want to come closer? | Deskripsi ini adalah arah pengalaman. Notes dan formula produk final mengikuti Product Master. | These descriptions express an experiential direction. Final notes and product formulas follow the Product Master. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q11 | Kesan yang Ingin Kamu Bawa | VISION | Desired-expression chips | Kesan apa yang paling ingin kamu tinggalkan ketika seseorang mengingat kehadiranmu? | What impression would you most like to leave when someone remembers your presence? | Pilih satu kualitas yang ingin kamu bawa, bukan label permanen. | Choose one quality you want to carry, not a permanent label. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q12 | Kesan yang Ingin Kamu Bawa | VISION | Closing statement cards | Kalimat mana yang paling menggambarkan langkah yang ingin kamu bawa setelah assessment ini? | Which statement best describes the step you want to carry forward after this assessment? | Jawabanmu membantu menentukan ritual dan cara hasil dijelaskan. | Your answer helps shape the ritual and the way the result is explained. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |

## 5. Assessment Option Register

| Option ID | Bahasa Indonesia candidate | English draft | Status |
|---|---|---|---|
| Q01-A | Aku mengamati lebih dulu, lalu terhubung saat sudah merasa nyaman. | I observe first, then connect once I feel comfortable. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q01-B | Aku membawa kehangatan agar orang lain merasa lebih mudah diterima. | I bring warmth so others can feel more easily welcomed. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q01-C | Aku hadir dengan jelas dan membantu suasana menemukan arah. | I show up with clarity and help the space find direction. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q01-D | Aku mengikuti rasa ingin tahu dan melihat apa yang bisa ditemukan. | I follow my curiosity and see what can be discovered. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q02-A | Sederhana, bermakna, dan terasa tepat untuk waktu yang lama. | Simple, meaningful, and right for a long time. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q02-B | Lembut, nyaman, dan membuatku merasa dekat dengan diri sendiri. | Soft, comfortable, and close to myself. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q02-C | Berkarakter, ekspresif, dan mempunyai kesan yang jelas. | Distinctive, expressive, and clearly memorable. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q02-D | Segar, fleksibel, dan mudah mengikuti suasana. | Fresh, flexible, and easy to adapt to the mood. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q03-A | Tenang dan mempunyai ruang untuk bernapas. | Calm, with room to breathe. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q03-B | Hangat dan terasa ditemani. | Warm and accompanied. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q03-C | Percaya diri dan hadir dengan jelas. | Confident and clearly present. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q03-D | Segar dan lebih jernih memulai kembali. | Fresh and clearer about beginning again. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q04-A | Jeda hening untuk kembali mendengar diriku. | A quiet pause to hear myself again. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q04-B | Rasa hangat seperti pelukan yang lembut. | Warmth like a gentle embrace. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q04-C | Reset yang bersih agar pikiranku terasa lebih lapang. | A clean reset that gives my mind more space. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q04-D | Percikan energi untuk kembali bergerak. | A spark of energy to get moving again. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q05-A | Menyusun langkah yang jelas dan bergerak secara stabil. | I set clear steps and move steadily. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q05-B | Mendengarkan intuisi lalu memberi waktu agar arah terasa utuh. | I listen to intuition and allow time for the direction to feel whole. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q05-C | Memutuskan dengan berani lalu menyesuaikan sambil berjalan. | I decide boldly, then adjust as I go. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q05-D | Mencoba beberapa kemungkinan sampai menemukan yang terasa hidup. | I try several possibilities until one feels alive. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q06-A | Pelan dan membumi. | Slow and grounded. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q06-B | Lembut dan mengalir. | Soft and flowing. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q06-C | Cerah dan aktif. | Bright and active. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q06-D | Fokus dan hadir. | Focused and present. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q07-A | Saat memulai pagi sebagai ritual pribadi. | When beginning the morning as a personal ritual. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q07-B | Saat menjalani pekerjaan dan aktivitas sehari-hari. | During work and everyday activities. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q07-C | Saat bertemu orang atau merayakan momen tertentu. | When meeting people or celebrating a special moment. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q07-D | Saat menikmati waktu tenang pada sore atau malam. | When enjoying a quiet afternoon or evening. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q08-A | Dekat dengan kulit dan terasa sangat personal. | Close to the skin and very personal. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q08-B | Hangat dan menyelimuti tanpa terasa berat. | Warm and enveloping without feeling heavy. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q08-C | Bersih, ringan, dan memberi ruang. | Clean, light, and spacious. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q08-D | Jelas, berkarakter, dan meninggalkan kesan. | Clear, distinctive, and memorable. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q09-A | Membantu ritualku terasa lebih membumi dan stabil. | To make my ritual feel more grounded and steady. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q09-B | Membawa rasa nyaman dan hangat. | To bring comfort and warmth. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q09-C | Mendukung ekspresi diri dan rasa hadir. | To support self-expression and a sense of presence. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q09-D | Membawa kesegaran dan kejernihan untuk memulai kembali. | To bring freshness and clarity for a new beginning. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q10-A | Amber Musk - hangat, bercahaya, dan mempunyai presence. | Amber Musk - warm, radiant, and present. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q10-B | Vanilla Musk - lembut, nyaman, dan terasa memeluk. | Vanilla Musk - soft, comforting, and embracing. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q10-C | Terra Musk - membumi, stabil, dan natural. | Terra Musk - grounded, steady, and natural. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q10-D | Cashmere Musk - halus, anggun, dan dekat dengan kulit. | Cashmere Musk - smooth, graceful, and close to the skin. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q10-E | Sea Salt Musk - segar, terbuka, dan ringan. | Sea Salt Musk - fresh, open, and light. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q10-F | Vetiver Musk - jernih, terarah, dan modern. | Vetiver Musk - clear, directed, and modern. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q11-A | Tenang dan menenangkan suasana. | Calm and able to soften the atmosphere. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q11-B | Hangat dan mudah didekati. | Warm and approachable. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q11-C | Anggun dan terarah. | Graceful and composed. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q11-D | Berani dan mudah diingat. | Bold and memorable. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q11-E | Segar dan membawa ruang baru. | Fresh and opening new space. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q11-F | Penuh ide dan mempunyai kedalaman. | Full of ideas and depth. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q12-A | Aku ingin menjaga ketenangan dan memilih dengan lebih sadar. | I want to protect my calm and choose more consciously. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q12-B | Aku ingin memberi ruang bagi kehangatan dan perhatian kepada diri sendiri. | I want to make room for warmth and care for myself. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q12-C | Aku ingin hadir lebih berani dan mengekspresikan pilihanku. | I want to show up more boldly and express my choices. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |
| Q12-D | Aku ingin bergerak dengan rasa ingin tahu dan membuka kemungkinan baru. | I want to move with curiosity and open new possibilities. | ID: GTB-02 candidate v0.1; EN: Gate C translation draft, semantic review required |

## 6. Archetype Display Register

| Code | English name | Indonesia descriptor | Keywords ID | Essence ID | Essence EN draft | Primary musk | Alternatives | Ritual ID | Ritual EN draft | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| ARC-01 | The Serene Muse | Inspirasi yang Tenang | tenang, reflektif, peka | Mencari ketenangan yang bermakna dan ruang untuk mendengar diri sendiri. | Seeks meaningful calm and space to listen inwardly. | Cashmere Musk | Sea Salt Musk; Vanilla Musk | Jeda tiga napas sebelum menggunakan fragrance; pilih satu niat sederhana untuk hari ini. | Take three breaths before applying fragrance, then choose one simple intention for today. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-02 | The Radiant Bloom | Pribadi yang Mekar dan Bercahaya | hangat, optimistis, ekspresif | Membawa kehangatan dan semangat hidup yang mudah dirasakan oleh lingkungan. | Carries warmth and a sense of vitality that others can readily feel. | Amber Musk | Vanilla Musk; Sea Salt Musk | Gunakan fragrance sebelum aktivitas yang ingin dijalani dengan rasa hadir dan terbuka. | Apply fragrance before an activity you want to approach with presence and openness. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-03 | The Grounded Guardian | Penjaga yang Membumi | stabil, dapat diandalkan, membumi | Mengutamakan kestabilan, kejelasan, dan rasa aman dalam pilihan sehari-hari. | Values steadiness, clarity, and a sense of security in everyday choices. | Terra Musk | Vetiver Musk; Amber Musk | Aplikasikan fragrance pada titik nadi sambil menyebut satu hal yang ingin dijaga hari ini. | Apply fragrance to pulse points while naming one thing you want to protect today. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-04 | The Velvet Dreamer | Pemimpi yang Lembut | imajinatif, lembut, intuitif | Menemukan makna melalui rasa, imajinasi, dan ruang personal yang lembut. | Finds meaning through feeling, imagination, and a gentle personal space. | Vanilla Musk | Cashmere Musk; Sea Salt Musk | Gunakan fragrance saat menulis satu kalimat tentang hal yang ingin diwujudkan. | Apply fragrance while writing one sentence about something you want to bring to life. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-05 | The Bold Flame | Nyala yang Berani | berani, tegas, penuh daya | Mengekspresikan pilihan dengan keberanian dan kehadiran yang jelas. | Expresses choices with courage and a clear sense of presence. | Amber Musk | Vetiver Musk; Cashmere Musk | Gunakan fragrance sebelum mengambil satu tindakan yang membutuhkan keberanian. | Apply fragrance before taking one action that calls for courage. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-06 | The Ocean Spirit | Jiwa yang Segar dan Mengalir | segar, adaptif, terbuka | Menyukai ruang, kejernihan, dan kemampuan bergerak mengikuti perubahan. | Values space, clarity, and the ability to move with change. | Sea Salt Musk | Vetiver Musk; Cashmere Musk | Gunakan fragrance setelah membersihkan ruang kecil atau memulai kembali aktivitas. | Apply fragrance after clearing a small space or restarting an activity. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-07 | The Golden Nurturer | Perawat yang Hangat | peduli, hangat, menguatkan | Menciptakan rasa nyaman melalui perhatian, kehadiran, dan kehangatan. | Creates comfort through care, presence, and warmth. | Vanilla Musk | Amber Musk; Terra Musk | Gunakan fragrance sebagai pengingat bahwa perhatian kepada diri sendiri juga penting. | Use fragrance as a reminder that caring for yourself also matters. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-08 | The Quiet Visionary | Visioner yang Hening | fokus, mendalam, berpandangan jauh | Menggabungkan ketenangan berpikir dengan arah yang jelas untuk langkah berikutnya. | Combines calm reflection with a clear direction for the next step. | Vetiver Musk | Cashmere Musk; Terra Musk | Gunakan fragrance sebelum menyusun satu prioritas utama hari ini. | Apply fragrance before setting one main priority for today. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-09 | The Free Wanderer | Penjelajah yang Bebas | ingin tahu, spontan, terbuka | Bertumbuh melalui pengalaman baru, pilihan yang fleksibel, dan rasa ingin tahu. | Grows through new experiences, flexible choices, and curiosity. | Sea Salt Musk | Terra Musk; Vetiver Musk | Gunakan fragrance sebelum mencoba satu hal kecil yang berbeda dari rutinitas. | Apply fragrance before trying one small thing outside your routine. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-10 | The Graceful Leader | Pemimpin yang Anggun | tenang, percaya diri, terarah | Memadukan kejelasan arah dengan kehadiran yang anggun dan tidak berlebihan. | Blends clarity of direction with a graceful, understated presence. | Cashmere Musk | Vetiver Musk; Amber Musk | Gunakan fragrance sebelum percakapan atau keputusan yang ingin dijalani dengan tenang. | Apply fragrance before a conversation or decision you want to approach calmly. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-11 | The Timeless Soul | Jiwa yang Teduh dan Berkelas | matang, selektif, konsisten | Menghargai kualitas, ketenangan, dan pilihan yang terasa bermakna dalam jangka panjang. | Values quality, calm, and choices that remain meaningful over time. | Terra Musk | Cashmere Musk; Amber Musk | Gunakan fragrance bersama satu benda atau kebiasaan yang mempunyai makna personal. | Use fragrance alongside an object or habit that holds personal meaning. | GTB-03 candidate v0.1; TBD-B-01 and English content review |
| ARC-12 | The Luminous Creator | Kreator yang Bercahaya | kreatif, dinamis, menghidupkan | Mengolah ide dan energi menjadi ekspresi yang segar, personal, dan penuh arah. | Shapes ideas and energy into expression that feels fresh, personal, and purposeful. | Vetiver Musk | Sea Salt Musk; Amber Musk | Gunakan fragrance saat memulai karya, rencana, atau percakapan yang ingin diberi energi baru. | Apply fragrance when beginning a creation, plan, or conversation you want to energize anew. | GTB-03 candidate v0.1; TBD-B-01 and English content review |

## 7. Seven Result Section Labels

| Order | Content key | Bahasa Indonesia draft | English canonical label | Dependency |
|---|---|---|---|---|
| 1 | result.section.archetype | Archetype Aroma Davina-mu™ | Your Davina Aroma Archetype™ | GTB-04 controlled composition; GTB-03 candidate content |
| 2 | result.section.soul | Jiwa di Dalam Dirimu | The Soul Within You | Approved phrase blocks pending content review |
| 3 | result.section.emotional_need | Kebutuhan Fragrance Emosionalmu | Your Emotional Fragrance Need | GTB-02 reason codes; non-diagnostic |
| 4 | result.section.scent_profile | Profil Aroma Signature-mu™ | Your Signature Scent Profile™ | GTB-03 six-musk conceptual mapping |
| 5 | result.section.product_match | Kecocokan Davina Signature-mu | Your Davina Signature Match | Product Master + mapping + availability |
| 6 | result.section.ritual | Satu Ritual Personal | One Personal Ritual | GTB-03 ritual candidate + product safety |
| 7 | result.section.closing | Penutup The Journey of You™ | The Journey of You™ Closing | Approved phrase library |

## 8. User-Facing Disclaimer Candidate

**Bahasa Indonesia - GTB-01 candidate**

> Beautiful Soul Assessment™ membantu menemukan arah pengalaman fragrance berdasarkan pilihan yang kamu berikan saat ini. Hasil ini bersifat reflektif dan personal, bukan diagnosis medis atau psikologis. Rekomendasi aroma, Crystal Trinity, dan ritual ditujukan sebagai pengalaman simbolik dan self-care. Kamu tetap mempunyai kendali atas pilihanmu dan dapat mengulang assessment sesuai kebijakan yang berlaku.

**English - Gate C translation draft**

> Beautiful Soul Assessment™ helps you discover a fragrance direction based on the choices you provide at this time. The result is reflective and personal, not a medical or psychological diagnosis. Fragrance, Crystal Trinity, and ritual recommendations are intended as symbolic and self-care experiences. You remain in control of your choices and may retake the assessment according to the applicable policy.

Status: Revyna, Davina and independent claims/legal review required before public use.

## 9. Email Template Register

| Template key | Trigger | Subject ID | Subject EN | Required body/constraint |
|---|---|---|---|---|
| email.assessment_completed | Assessment completed | Ringkasan hasil Analisis Aromamu | Your Fragrance Analysis summary | Result summary + secure result link; exact result fields from Gate B. |
| email.result_saved | Result saved | Selamat datang di Perjalananku | Welcome to My Journey | Account/result confirmation and next step. |
| email.result_not_opened | Result not opened | Hasilmu masih tersimpan | Your result is still saved | Gentle reminder; consent and suppression apply. |
| email.product_recommended | Product education | Pelajari rekomendasi aromamu | Explore your fragrance recommendation | No false scarcity; mapping from Gate B/Product Master. |
| email.purchase_completed | Order confirmation | Pesananmu telah diterima | We have received your order | Transactional order truth from Medusa. |
| email.order_paid_unlock | Paid/unlock | Perjalanan tambahanmu telah terbuka | Your additional journey is now available | Only after paid order and entitlement success. |
| email.product_received | Post-delivery | Mulai ritual bersama aromamu | Begin your ritual with your fragrance | Send only on approved delivery signal. |
| email.day7_reflection | Day 7 | Bagaimana ritualmu berjalan? | How is your ritual going? | No pressure; no reward for sensitive disclosure. |
| email.community_invite | Day 14-21 | Kenali Beautiful Soul Community™ | Discover Beautiful Soul Community™ | Invitation only; eligibility and consent explained. |

## 10. WhatsApp Template Register

| Template key | Use | Bahasa Indonesia draft | English draft | Control |
|---|---|---|---|---|
| wa.support.entry | Click-to-WA support | Halo, saya membutuhkan bantuan mengenai {{topic}}. Nomor pesanan (jika ada): {{order_id}}. | Hello, I need help with {{topic}}. Order number (if any): {{order_id}}. | User-initiated; do not prefill sensitive result. |
| wa.result.reminder | Controlled reminder | Hasil Analisis Aromamu masih tersimpan. Buka melalui tautan aman yang kami kirimkan. | Your Fragrance Analysis result is still saved. Open it using the secure link we sent. | Only with valid consent and approved secure link. |
| wa.order.update | Transactional update | Pembaruan pesanan {{order_id}}: {{approved_status_label}}. | Order {{order_id}} update: {{approved_status_label}}. | Transactional rules/vendor approval. |
| wa.ritual.guidance | Post-delivery guidance | Aromamu telah tiba. Berikut langkah awal ritual yang sesuai dengan produkmu: {{approved_ritual_link}}. | Your fragrance has arrived. Here is the first ritual step for your product: {{approved_ritual_link}}. | Product/ritual approved; no raw journal prompt. |

## 11. Copy Approval Evidence

Every P0 content key records: ID text, EN text, source, semantic-equivalence reviewer, claim class, owner, approver, approval date, version, Figma/Page/Email/WA usage locations and regression impact.



\newpage


# ITS FAISHA™
## Content Inventory, Ownership & Readiness

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-10 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Revyna - Content/CRM |
| Approver | Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan content family, locale, owner, reviewer, source, status, dependency dan release classification. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Content Readiness Rule

Content is Ready only when its source is authoritative, both languages are reviewed, product/claim facts are approved, media rights are valid, Figma locations are linked and the owner/approver are recorded. Text existence alone is not readiness.

## 2. Content Inventory

| Content ID | Content family | Primary surfaces | Locale | Owner | Reviewer/approver | Source/dependency | Current status | Release |
|---|---|---|---|---|---|---|---|---|
| GC-CONT-001 | Umbrella brand identity | Global header/footer/account/checkout/support | ID+EN | Davina | Revyna | Gate A/GC-DEC-004 | Draft | P0 |
| GC-CONT-002 | Home page master copy | Home | ID+EN | Revyna | Davina | Phase 1/Volume I | Draft | P0 |
| GC-CONT-003 | The Journey framework page | Journey | ID+EN | Revyna | Davina | Approved framework source required | In Review | P0 |
| GC-CONT-004 | Founder biography | About/Founder | ID+EN | Davina | Revyna | Owner-provided facts | TBD | P0 |
| GC-CONT-005 | Brand commitments | About | ID+EN | Davina | Revyna/Julian | Gate A + claims review | TBD | P0 |
| GC-CONT-006 | Shop/collection introductions | Commerce | ID+EN | Revyna | Faris/Davina | Product Master | Blocked | P0 |
| GC-CONT-007 | Seven product names and stable IDs | Commerce | Locale-neutral IDs + display names | Davina | Faris/Gusna | Gate A B-01 | Blocked until Product Master | P0 |
| GC-CONT-008 | Product facts, sizes, price and stock labels | PDP/cart/checkout | ID+EN | Davina/Faris | Gusna | Product Master/Medusa | Blocked | P0 |
| GC-CONT-009 | Product scent/story copy | PDP | ID+EN | Revyna | Davina/Faris | Product Master | Blocked | P0 |
| GC-CONT-010 | Fixed-formula personalization disclosure | PDP/result/support | ID+EN | Revyna | Davina/Julian | Phase 1 + claims | Draft | P0 |
| GC-CONT-011 | Analysis purpose and non-diagnostic explanation | Analysis landing | ID+EN | Revyna | Davina/Julian | Gate B + Gate E | Blocked in part | P0 |
| GC-CONT-012 | Assessment question bank/options | Assessment | ID candidate + EN draft | Davina / Gate B | Faris / Gilang / Revyna | GTB-02 | Candidate - validation/content review | P0 |
| GC-CONT-013 | Archetype display content | Preview/result | ID/EN name + ID candidate prose + EN draft | Davina | Ais / Faris / Revyna | GTB-03 | Candidate v0.1 - TBD-B-01 | P0 |
| GC-CONT-014 | Seven result-block content | Registered result | ID+EN | Davina / Revyna | Faris / Julian | GTB-02/04 | Controlled structure; phrase approval pending | P0 |
| GC-CONT-015 | Six musk display content | Result/PDP | ID+EN | Davina / Ais | Faris / Revyna | GTB-03 + Product Master | Conceptual mapping; Product Master pending | P0 |
| GC-CONT-016 | Crystal Trinity meaning and boundaries | Result/PDP/ritual | ID+EN | Davina / Ais | Faris / Julian / Revyna | GTB-03 + evidence | Logic approved; names/matrix/evidence pending | P0 |
| GC-CONT-017 | Product-match reasons/alternatives | Result/PDP | ID+EN | Davina / Faris | Ais / Revyna | GTB-03 + Product Master | Formula candidate; product data pending | P0 |
| GC-CONT-018 | AI approved narrative/fallback | Result | ID+EN | Davina / Revyna | Julian / Faris | GTB-04 | R1 controlled composition; phrase/fallback review pending | P0 |
| GC-CONT-019 | Public ritual overview | Rituals | ID+EN | Revyna | Davina | Phase 1/Volume II | Draft | P0 |
| GC-CONT-020 | Product-linked ritual content | Result/PDP/unlock | ID+EN | Davina/Revyna | Faris/Julian | Gate B + Product Master + claims | Blocked | P0 |
| GC-CONT-021 | Community landing | Community | ID+EN | Revyna | Davina/Saidah | Gate A eligibility | Draft | P0-Lite |
| GC-CONT-022 | Community guidelines/join/appeal | Community | ID+EN | Saidah/Revyna | Julian/Davina | Gate E + operations | Blocked in part | P0-Lite |
| GC-CONT-023 | Journal landing/category copy | Journal Lite | ID+EN | Revyna | Davina | R1 editorial scope | Draft | P0-Lite |
| GC-CONT-024 | Launch journal articles | Journal Lite | ID+EN | Revyna | Davina/subject reviewer | Content briefs | TBD | P0-Lite |
| GC-CONT-025 | FAQ master set | Support | ID+EN | Saidah/Revyna | Faris/Julian | Product/commerce/policy sources | TBD | P0 |
| GC-CONT-026 | Support form/categories/recovery copy | Support/System | ID+EN | Saidah/Revyna | Julian | Operations contract | Draft | P0 |
| GC-CONT-027 | Authentication and account copy | Auth/My Journey | ID+EN | Revyna | Julian | Identity/Gate E | Draft | P0 |
| GC-CONT-028 | Checkout and order copy | Commerce | ID+EN | Faris/Revyna | Gusna/Julian | Medusa/vendor/policies | Blocked in part | P0 |
| GC-CONT-029 | Privacy notice | Legal | ID+EN | Julian | Davina/qualified reviewer | Gate E | Missing/Blocked | P0 |
| GC-CONT-030 | Terms of service | Legal | ID+EN | Julian | Davina/qualified reviewer | Gate E | Missing/Blocked | P0 |
| GC-CONT-031 | Shipping/return/refund policy | Legal/commerce | ID+EN | Faris/Julian | Gusna/Davina | Finance/operations/Gate E | Missing/Blocked | P0 |
| GC-CONT-032 | Cookie/analytics preference copy | Consent | ID+EN | Julian/Revyna | Davina | Gate E/provider | Missing/Blocked | P0 |
| GC-CONT-033 | AI/analysis disclosure | Legal/trust | ID+EN | Julian/Revyna | Davina | Gate A + Gate B + Gate E | Blocked in part | P0 |
| GC-CONT-034 | Accessibility statement | Trust | ID+EN | Gilang/Revyna | Faris/Julian | Implementation audit evidence | TBD | P0 |
| GC-CONT-035 | Email templates | CRM/transactional | ID+EN | Revyna | Saidah/Faris/Julian | Trigger/consent/vendor | Draft/Blocked in part | P0 |
| GC-CONT-036 | WhatsApp templates | CRM/support | ID+EN | Revyna/Saidah | Julian | Consent/provider/operations | Draft/Blocked in part | P0 |
| GC-CONT-037 | SEO metadata | Public indexable pages | ID+EN | Revyna | Davina/Gilang | Approved page copy | TBD | P0 |
| GC-CONT-038 | Transformation stories/testimonials | Selected public pages | ID+EN | Revyna | Davina/Julian | Valid consent + claims review | Blocked | Optional P0 |
| GC-CONT-039 | Soul Petals copy | Future/restricted | ID+EN | TBD | Gusna/Davina | Gate A ledger-only | Do not publish benefit/tier | Deferred |

## 3. Content Status Definitions

| Status | Meaning | Allowed use |
|---|---|---|
| Draft | Initial authored content | Internal review only. |
| Candidate | Source permits development but validation/approval is pending | Figma/prototype and controlled non-production use with label. |
| In Review | Named reviewers are evaluating exact version | No public publish. |
| Approved | Owner/approver signed exact locale/version | May progress to publication checks. |
| Scheduled | Approved content has a controlled publish time | Publish workflow only. |
| Published | Approved version active | Monitored and auditable. |
| Blocked | Named dependency prevents next state | No workaround by invented content. |
| Superseded | Replaced by newer approved version | Retained for history/rollback. |
| Archived | No longer active | Not selectable for new publication. |

## 4. Required Content Evidence

Each P0 item requires: stable Content ID, translation group, source ID, claim class, owner, reviewers, approver, both locale values, version, status, effective date, Figma/Page/Component usage, media refs, SEO refs, test refs and change history.

## 5. Current Critical Content Path

1. Approve 12 archetype public content (TBD-B-01).
2. Finalize Product Master and product claims (TBD-B-02/03).
3. Finalize Crystal catalog/matrix/evidence/stock behavior (TBD-B-04/05/06).
4. Validate question/scoring candidate before closed beta (TBD-B-07).
5. Complete bilingual copy parity review.
6. Complete Gate E legal/privacy/claims text.
7. Clear or replace visual assets.

## 6. Acceptance Criteria

- Every P0 content family has stable ID, owner and source.
- ID/EN parity is measurable; no required locale is silently blank.
- Candidate Gate B content remains labeled candidate until its exact approval closes.
- Product/Crystal content cannot become Published without approved Product Master/evidence.
- Public content changes create version and impact references.



\newpage


# ITS FAISHA™
## Media Asset, Rights, Consent & Alt-Text Register

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-11 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Revyna - Content / Faris - Operations |
| Approver | Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Mengendalikan asset provenance, rights, release, usage scope, accessibility metadata dan production readiness. |
| Dependencies | Gate A v1.0; Gate B Approved Baseline; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Current Source Asset Status

The uploaded visual images are useful as mood and layout references. Their generation/source rights, subject releases, product accuracy, trademark use and public distribution permission are not evidenced in the available source set. They remain **reference-only**.

| Asset ID | Filename | Type | Rights/consent status | Allowed use | Blocker |
|---|---|---|---|---|---|
| GC-ASSET-REF-001 | ChatGPT Image Jul 23, 2026, 06_03_16 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-002 | ChatGPT Image Jul 23, 2026, 06_03_19 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-003 | ChatGPT Image Jul 23, 2026, 06_03_23 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-004 | ChatGPT Image Jul 23, 2026, 06_03_26 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-005 | ChatGPT Image Jul 23, 2026, 06_03_30 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-006 | ChatGPT Image Jul 23, 2026, 06_03_34 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-007 | ChatGPT Image Jul 23, 2026, 06_03_37 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-008 | ChatGPT Image Jul 23, 2026, 06_03_44 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-009 | ChatGPT Image Jul 23, 2026, 06_03_47 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-010 | ChatGPT Image Jul 23, 2026, 06_03_51 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-011 | ChatGPT Image Jul 23, 2026, 06_03_54 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-012 | ChatGPT Image Jul 23, 2026, 06_03_58 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-013 | ChatGPT Image Jul 23, 2026, 06_04_01 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-014 | ChatGPT Image Jul 23, 2026, 06_04_06 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-015 | ChatGPT Image Jul 23, 2026, 06_04_10 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-016 | ChatGPT Image Jul 23, 2026, 06_04_14 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-017 | ChatGPT Image Jul 23, 2026, 06_04_17 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-018 | ChatGPT Image Jul 23, 2026, 06_04_20 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-019 | ChatGPT Image Jul 23, 2026, 06_04_24 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-020 | ChatGPT Image Jul 23, 2026, 06_04_28 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-021 | ChatGPT Image Jul 23, 2026, 06_04_32 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-022 | ChatGPT Image Jul 23, 2026, 06_04_35 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-023 | ChatGPT Image Jul 23, 2026, 06_04_39 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-024 | ChatGPT Image Jul 23, 2026, 06_04_45 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-025 | ChatGPT Image Jul 23, 2026, 06_04_50 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-026 | ChatGPT Image Jul 23, 2026, 06_04_54 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-027 | ChatGPT Image Jul 23, 2026, 06_04_58 PM.png | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |
| GC-ASSET-REF-028 | WhatsApp Image 2026-07-25 at 15.00.10.jpeg | Concept/reference image | Unknown / not evidenced | Reference only; do not publish or use as production asset until cleared | BLOCK-GC-006 |

## 2. Required Production Assets

| Asset ID | Asset | Required format | Specification | Owner | Required evidence |
|---|---|---|---|---|---|
| GC-ASSET-001 | ITS FAISHA™ primary logo | SVG + PNG | Light/dark/compact; clear space; trademark status ™ | Davina | License/ownership record |
| GC-ASSET-002 | Davina Signature™ endorsed logo | SVG + PNG | By ITS FAISHA™ lockup | Davina | License/ownership record |
| GC-ASSET-003 | Beautiful Soul Community™ endorsed logo | SVG + PNG | By ITS FAISHA™ lockup | Davina | License/ownership record |
| GC-ASSET-004 | PWA/app icons | SVG source + required PNG sizes | Maskable and standard icons; no ® | Gilang/Davina | Brand approval |
| GC-ASSET-005 | Seven product hero packshots | High-res transparent/neutral | Actual packaging and variant accuracy | Davina/Faris | Product Master + photographer rights |
| GC-ASSET-006 | Seven product gallery sets | Web masters | Front/back/detail/scale/packaging as applicable | Davina/Faris | Product Master + rights |
| GC-ASSET-007 | Collection lifestyle imagery | Web masters | Warm, premium, diverse adult representation | Davina/Revyna | Model/property releases |
| GC-ASSET-008 | Founder portrait and story imagery | Web masters | Approved biography context | Davina | Subject consent/photographer rights |
| GC-ASSET-009 | Ritual imagery | Web masters | Morning/Focus/Home/Sleep/Soul without unsupported outcome claim | Revyna/Davina | Rights + claim review |
| GC-ASSET-010 | Crystal reference imagery | Web masters | Accurate stone naming; symbolic/ritual context only | Davina/Julian | Rights + claims evidence |
| GC-ASSET-011 | Community imagery | Web masters | Adult participants; safe context; diversity | Saidah/Davina | Explicit participant consent |
| GC-ASSET-012 | Journal/editorial imagery | Web masters | Article-specific; no sensitive inference | Revyna | Rights/source record |
| GC-ASSET-013 | UI icon set | SVG | Consistent stroke/fill; accessible use | Gilang | License and attribution terms |
| GC-ASSET-014 | Social share/Open Graph masters | 1200x630 and platform derivatives | No sensitive result by default | Revyna/Davina | Brand and privacy approval |
| GC-ASSET-015 | Email image masters | Responsive web images | Optional; email remains understandable without images | Revyna | Rights and delivery optimization |
| GC-ASSET-016 | Video/motion assets | MP4/WebM + poster + caption/transcript | Muted by default; reduced-motion fallback | Davina/Revyna | Music/talent/property rights |

## 3. Mandatory Asset Metadata

| Field | Requirement |
|---|---|
| Asset ID | Stable ID used by Payload, Figma, content inventory and QA. |
| Source/provenance | Photographer, creator, agency, licensed library or internal production source. |
| Rights holder | Legal person/entity granting use. |
| Usage grant | Web, email, social, paid campaign, print, territory, duration and modification rights. |
| Release/consent | Model, founder, community participant, property and testimonial consent where applicable. |
| Effective/expiry dates | Required where license or consent is time-limited. |
| Restrictions | Attribution, crop, edit, sensitive context, platform or geography limits. |
| Locale relevance | Whether image content or embedded marks/text differ by locale. |
| Alt text by context | Purpose-specific alt; not merely filename. |
| Focal point/crop | Approved responsive crop coordinates or art direction. |
| Approval | Owner, reviewer, approval date and linked Page/Component IDs. |
| Withdrawal status | Active, withdrawn, expired or replaced with effective date. |

## 4. Alt-Text Rules

- Describe the information or purpose the image contributes in its context.
- Product alt identifies actual product/variant and relevant view, not marketing emotion.
- Decorative imagery uses empty alt and is ignored by assistive technology.
- Do not infer age, ethnicity, disability, gender identity, emotional state or relationship not explicitly approved and relevant.
- Crystal imagery identifies the approved stone name only when verified; it does not state healing effects.
- Transformation-story images follow the exact attribution and anonymity consent.
- Text inside an image must also exist as real page text; essential information is never image-only.

## 5. Responsive Delivery

- Store one approved high-quality master and generated derivatives; do not manually upload unrelated crops without provenance.
- Use AVIF/WebP where supported with safe fallback.
- Provide width/height to prevent layout shift.
- Use responsive `srcset`/sizes and art-directed crop only when approved.
- Lazy-load below-the-fold media; do not lazy-load the primary LCP image without performance review.
- Public page must remain understandable when a non-essential image fails.

## 6. Publication Gate

An asset cannot be published when rights/consent is Unknown, Expired, Withdrawn or Restricted for the intended channel. Replacement must update Payload references, Figma frame, Page IDs, alt text and any derivative cache/CDN record.



\newpage


# ITS FAISHA™
## Voice, Tone & Sensitive-Language Guide

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-12 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Revyna - Content/CRM |
| Approver | Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan cara ITS FAISHA™ berbicara secara hangat, jelas, aman, bilingual dan konsisten lintas brand, assessment, commerce dan community. |
| Dependencies | Gate A v1.0; Gate B Approved Baseline; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Brand Voice

ITS FAISHA™ speaks with five consistent qualities:

| Quality | Meaning | Observable behavior |
|---|---|---|
| Warm | Human and welcoming without false intimacy. | Use direct, respectful language; avoid claiming to know unshared feelings. |
| Clear | Explains purpose, status and next step. | Use visible labels, short instructions and accurate consequences. |
| Reflective | Invites self-observation without diagnosis. | Use questions and possibilities, not deterministic personality labels. |
| Respectful | Protects choice, privacy and identity. | No shame, pressure, gender inference, emotional manipulation or forced disclosure. |
| Grounded | Separates meaning/ritual from clinical or scientific claims. | State source boundaries, fixed formula, rule-engine logic and AI role accurately. |

## 2. Tone by Context

| Context | Tone | Required behavior |
|---|---|---|
| Brand/Home | Hopeful and spacious | Lead with user value; one primary invitation. |
| Assessment | Calm, precise and neutral | Explain reflection, eligibility, data purpose and non-diagnostic boundary. |
| Result | Personal and explainable | Use Gate B facts; show reasons; avoid certainty beyond approved output. |
| Product | Sensory but factual | Distinguish fixed formula, variant, ritual and recommendation; show price/stock truth. |
| Checkout | Direct and reassuring | No poetic ambiguity around payment, shipping, consent or refund. |
| Community | Welcoming and safe | State eligibility and self-declaration respectfully; provide appeal/support. |
| Journal/Ritual | Gentle and non-competitive | No shame for missed practice; no reward for sensitive disclosure. |
| Support/Error | Calm and accountable | State what happened, preserve safe work, show recovery/reference. |
| Legal/Privacy | Plain and specific | Avoid decorative ambiguity; state controller, purpose, choice and contact. |

## 3. Bilingual Style

- Internal code keys and enum values remain English; user-facing text is separately approved in ID and EN.
- Preserve meaning, legal effect, claim strength, eligibility and user choice across languages.
- Bahasa Indonesia uses natural, respectful phrasing; avoid literal translation that sounds clinical or patronizing.
- English uses simple international English; avoid idioms that create unequal meaning.
- Brand names and protected framework names are not translated unless an approved localized label exists.
- Capitalization and punctuation remain consistent within each language; do not use English title case mechanically in Bahasa Indonesia.

## 4. Assessment and AI Guardrails

**Allowed framing:** reflective discovery, structured result, fragrance direction, approved archetype name, suggested/aligned/recommended, reason explanation, possibility and choice.

**Prohibited framing:** diagnosis, psychological test claim without approved evidence, trauma detection, mental-health treatment, energy reading as objective fact, AI understanding the soul/mind, guaranteed personality truth, or AI choosing score/archetype/Crystal/product.

| Do | Do not |
|---|---|
| "Hasil ini menunjukkan arah yang disarankan berdasarkan jawabanmu." | "Kami mengetahui siapa dirimu yang sebenarnya." |
| "Rules engine menentukan hasil terstruktur; AI membantu menarasikan." | "AI membaca jiwamu dan menentukan parfum yang tepat." |
| "Kamu dapat meninjau alasan rekomendasi dan pilihan alternatif." | "Rekomendasi ini pasti paling cocok untukmu." |
| "Pengalaman ini bukan diagnosis medis atau psikologis." | "Hasil ini menjelaskan kondisi emosional atau kesehatan mentalmu." |

## 5. Product and Crystal Guardrails

- Perfume formula is fixed by approved variant; never say each liquid formula is individually compounded unless that becomes verified product truth through a future approved change.
- Crystal can be described as a symbol, ritual anchor, meaning card, aesthetic element or personal intention when approved.
- Do not claim that a Crystal treats anxiety, depression, sleep disorder, hormonal condition, disease, pain or biological function.
- Do not imply that product purchase is necessary to understand basic self-worth or identity.
- Stock availability may change the available alternative, never the user's archetype or result identity.

| Preferred | Avoid |
|---|---|
| "Crystal ini digunakan sebagai simbol dan pengingat dalam ritualmu." | "Crystal ini menyembuhkan kecemasan." |
| "Varian ini direkomendasikan berdasarkan mapping hasil yang disetujui." | "Parfum ini dibuat khusus dengan formula unik untukmu." |
| "Belum tersedia untuk dibeli." | "Hanya tersisa beberapa untukmu" when stock truth does not support it. |

## 6. Community and Identity Guardrails

- Community eligibility uses self-declaration for adults identifying as women.
- Never ask the interface or AI to infer gender from name, face, voice, photo or behavior.
- Men may use account, assessment and commerce but are not eligible for the R1 community under Gate A.
- Decline and appeal wording does not shame, debate identity publicly or reveal sensitive reviewer notes.
- Avoid speaking for “all women” or portraying one age, body, skin tone, religion, profession or lifestyle as the default user.

## 7. Commerce and Reward Guardrails

- No false urgency, hidden fees, preselected optional add-ons or manipulative countdowns.
- No public Soul Petals tier, redemption, monetary value or promised numerical benefit in R1.
- Pricing, discount, reseller and affiliate language follows approved Finance data only.
- A disabled product or payment state explains the true cause and next safe action.

## 8. Sensitive Content Review Triggers

The following always require specialist review before publication:

- Medical, psychological, therapeutic, wellbeing or healing statement.
- Crystal effect or emotional-outcome statement.
- AI capability, data use, training or privacy statement.
- Community eligibility, identity, moderation, rejection or appeal statement.
- Price, discount, COGS, margin, income, commission, reward or performance claim.
- Testimonial that mentions health, transformation, trauma, diagnosis, income or guaranteed outcome.
- Legal, consent, privacy, cookie, retention, deletion, refund or shipping policy.
- Comparative or “best/first/only” market claim.

## 9. Editorial Checklist

Before approval, verify: audience, purpose, source, locale parity, claim level, privacy impact, product accuracy, brand/sub-brand name, one clear next step, no dark pattern, no unsupported promise, and correct owner/reviewer record.



\newpage


# ITS FAISHA™
## SEO, Metadata, Canonical, Hreflang & Redirect Specification

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-13 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Revyna - Content / Gilang - Technical |
| Approver | Davina and Julian |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan localized discovery, indexability, canonical URL, metadata, structured data and redirect controls for R1. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Locale SEO Baseline

- Bahasa Indonesia is the default new-visitor destination at `/id/`.
- English is available at `/en/`.
- Every indexable localized page has a self-referencing canonical and reciprocal `hreflang` for `id-ID` and `en`.
- Root `/` is a resolver, not duplicate content. It is excluded from the XML sitemap.
- `x-default` behavior is finalized with technical SEO review; recommended target during R1 is the default `/id/` experience, but this recommendation does not replace technical approval.
- Locale choice never depends only on a cookie; the URL states the active locale.

## 2. Metadata Requirements

Every indexable page requires: SEO ID, Page ID, locale, title, meta description, canonical URL, hreflang pair, Open Graph title/description/image, robots directive, sitemap eligibility, structured-data type, content owner, approver, publish version and last review date.

Title and description must be localized, factual and free from unsupported claims. Product metadata is generated only from approved Product Master/Medusa values plus approved editorial copy.

## 3. Indexability Register

| SEO ID | Page | ID route | EN route | Index policy | Canonical/hreflang | Metadata source | Structured-data boundary |
|---|---|---|---|---|---|---|---|
| SEO-001 | Home | /id/ | /en/ | Index after content/asset approval | Self canonical per locale; reciprocal hreflang | Home title/description ID+EN | Organization/WebSite only after data review |
| SEO-002 | The Journey | /id/the-journey | /en/the-journey | Index | Self canonical; reciprocal hreflang | Journey title/description | Breadcrumb where applicable |
| SEO-003 | Shop | /id/shop | /en/shop | Index when commercial content approved | Self canonical; reciprocal hreflang | Shop title/description | CollectionPage/ItemList after validation |
| SEO-004 | Collection | /id/shop/{collection-slug} | /en/shop/{collection-slug} | Index when active | Self canonical; reciprocal hreflang | Localized collection metadata | CollectionPage/ItemList |
| SEO-005 | Product | /id/product/{product-slug} | /en/product/{product-slug} | Index only when approved and purchasable/public | Self canonical; reciprocal hreflang | Product Master metadata | Product structured data only from Medusa/Product Master |
| SEO-006 | Analysis landing | /id/fragrance-analysis | /en/fragrance-analysis | Index | Self canonical; reciprocal hreflang | Non-diagnostic discovery metadata | WebPage; no fake scientific claims |
| SEO-007 | Assessment flow | questions/processing/preview token | same | Noindex | No public canonical content | No index metadata | None |
| SEO-008 | My Journey/account | private routes | same | Noindex, authenticated | No public canonical content | Utility title only | None |
| SEO-009 | Journal listing/article | /id/journal/... | /en/journal/... | Index after editorial approval | Self canonical; reciprocal hreflang | Localized article metadata | Article with approved author/date/image |
| SEO-010 | Ritual listing/detail | /id/rituals/... | /en/rituals/... | Index after claims review | Self canonical; reciprocal hreflang | Localized ritual metadata | Article/HowTo only when accurate and reviewed |
| SEO-011 | Community landing | /id/community | /en/community | Index | Self canonical; reciprocal hreflang | Eligibility accurately stated | WebPage |
| SEO-012 | Support/FAQ | /id/support/... | /en/support/... | Index as approved | Self canonical; reciprocal hreflang | Support metadata | FAQPage only when content is visible and eligible |
| SEO-013 | Legal | /id/legal/... | /en/legal/... | Per Gate E; directly accessible | Self canonical; reciprocal hreflang | Document type/version/effective date | WebPage |

## 4. Slug Rules

- Lowercase ASCII, hyphen separated, stable and readable.
- Same canonical slug pattern across locales for R1 unless an approved SEO change records redirects and parity mapping.
- Slug does not contain unapproved product name, medical claim, match percentage or temporary campaign wording.
- Changing a published slug requires redirect, link update, sitemap update and analytics annotation.

## 5. Redirect Controls

- Redirect register stores source, destination, status code, locale, reason, owner, effective date and expiry/review date.
- No redirect chains or loops.
- Deleted/superseded product routes redirect only to a genuinely equivalent active destination; otherwise return a useful 404/410 according to Gate D/SEO decision.
- Locale switch is not implemented as a redirect to unrelated content.
- Root `/` behavior is consistent for bots and users and does not create indexable duplicates.

## 6. Structured Data Guardrails

- Product schema uses actual price, currency, stock and product data only.
- No aggregate rating/review schema without visible, verified underlying reviews.
- No medical, psychological or therapeutic schema/claims for assessment or Crystal content.
- FAQPage is used only when questions/answers are visible and meet current platform eligibility.
- Article author, date and image must match the approved content record.

## 7. Robots and Sitemap

Exclude private, tokenized, transactional, assessment-question, processing, preview, cart, checkout and system routes. The sitemap includes only Published indexable records for both locales. A publication rollback removes affected URLs from sitemap and invalidates stale metadata cache.

## 8. Acceptance Criteria

- Every indexable P0 page has ID/EN metadata parity and self canonical.
- Reciprocal hreflang targets return valid localized content.
- No private/token route is indexable or listed in sitemap.
- Product structured data remains disabled until Product Master and availability are approved.
- Redirect register has no chains/loops and every redirect has an owner.



\newpage


# ITS FAISHA™
## Photography, Illustration & Responsive Image Specification

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-14 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Faris and Davina - Design Owners |
| Approver | Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan visual-production direction, representation, product accuracy, responsive delivery and rights requirements. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Visual Direction

The retained direction is warm, calm, intimate, premium and grounded: warm ivory and natural surfaces, soft daylight, tactile fragrance rituals, generous whitespace and human moments that support rather than overwhelm the task. Visuals must feel part of one ITS FAISHA™ ecosystem even when Davina Signature™ or Beautiful Soul Community™ is foregrounded.

This direction is not permission to use the uploaded concept images in production. Current concept images remain reference-only until provenance, rights, releases, product accuracy and approval are evidenced.

## 2. Representation Standard

Production imagery must represent adults 18+ with meaningful diversity across adult age, skin tone, body type, hijab/non-hijab, profession, household context and geography. It must not present one urban luxury lifestyle as the definition of every user. Avoid tokenism and avoid inferring identity, health or emotion in alt text or captions.

Community eligibility must never be visually or algorithmically inferred from appearance.

## 3. Required Shot List

| Asset family | Minimum shots | Use | Specific controls |
|---|---|---|---|
| Umbrella brand | 1 hero + 3 supporting lifestyle scenes | Home/About/Journey | No unapproved product packaging or false transformation symbolism. |
| Founder | Portrait + working/context image | Founder/About | Owner-approved biography context and signed release. |
| Each product variant | Front, back/label, side, scale, packaging, cap/sprayer, approved Crystal visibility where applicable | PDP, cards, cart, support | Must match exact Product Master/SKU and final packaging. |
| Collection | Group and contextual use | Shop/collection | No unavailable variant represented as purchasable. |
| Ritual | Step sequence and final context | Ritual/PDP/result | Safety/use instructions remain accurate; no healing implication. |
| Crystal system | Macro/detail and approved arrangement | PDP/result/support | Use verified Crystal IDs; no biological/healing visual claim. |
| Community | Facilitated, respectful adult group moments | Community | Documented participant consent; no private session content without scope-specific permission. |
| Editorial | Article-specific supporting imagery | Journal/Ritual | Source, creator, rights, context and alt text recorded. |
| System/empty states | Illustration or low-weight decorative assets | Error/empty/offline | Must not replace clear text or action. |

## 4. Product Accuracy

- The image asset is linked to stable Product/Variant ID and version.
- Packaging, label, color, fill, size and included Crystal configuration match the approved sellable item.
- Retouching may correct exposure/dust but cannot materially change color, size, contents, texture or claims.
- A placeholder is visibly non-purchasable and never used in Product structured data.
- If product presentation changes, affected page, email, social and cached derivatives are identified through the asset register.

## 5. Technical Delivery

- Keep a high-resolution master and generate responsive derivatives; do not use unrelated manual crops without approval.
- Preferred delivery: AVIF/WebP with safe fallback; width/height attributes are mandatory.
- Focal point and art-direction crop are recorded for 360, 768, 1024 and 1440 layouts.
- Primary LCP image is optimized and normally not lazy-loaded; below-the-fold images are lazy-loaded.
- Every required image has purpose-specific alt text in the active locale or empty alt when decorative.
- Essential information, instructions and product facts are real text, not embedded only in an image.

## 6. AI-Generated or Synthetic Visuals

Synthetic concept imagery may be used only when the owner approves its exact context, no real-person consent is falsely implied, the image does not misrepresent a sellable product, rights/use conditions are recorded and any required disclosure is applied. Synthetic visuals cannot replace verified product photography for details users rely on to purchase.

## 7. Photography Brief Template

Each brief records: Brief ID, Page/Component IDs, purpose, audience, locale relevance, shot list, Product/Variant IDs, visual direction, required diversity, prohibited portrayal, props, location, wardrobe, safety, rights scope, release type, crop requirements, alt-text intent, owner, photographer, review date and delivery folder.

## 8. Acceptance Criteria

- Every production asset has Asset ID, provenance, rights and required release.
- Every product image matches approved Product Master.
- Responsive crops are reviewed at all four mandatory frames.
- Alt text is localized and does not infer sensitive attributes.
- No rights-uncleared concept image is published.



\newpage


# ITS FAISHA™
## Content Approval, Localization & Publishing Workflow

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-15 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Revyna - Content/CRM |
| Approver | Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan authoring, review, bilingual parity, claims/legal gates, Payload publishing, rollback and emergency-change controls. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Workflow States

`Draft -> Internal Review -> Specialist Review -> Localization Review -> Approval -> Scheduled -> Published -> Superseded/Archived`

A record may move to `Blocked` at any stage when its source, Product Master, evidence, rights, legal review, translation or Figma usage is incomplete.

## 2. Standard Workflow

1. Create Content ID and brief with Page/Component/locale scope.
2. Link authoritative source and dependency IDs.
3. Classify claim/privacy/commerce sensitivity.
4. Draft Bahasa Indonesia and English values under one translation group.
5. Review semantic parity; neither language is automatically approved by approval of the other.
6. Route specialist review: product/Crystal, finance, support, privacy/legal, accessibility or technical as applicable.
7. Link rights-cleared media and alt text.
8. Preview in Figma/Payload at mandatory breakpoints and states.
9. Obtain named approval for exact version.
10. Schedule/publish through least-privilege role.
11. Run post-publish checks for route, metadata, locale, analytics, accessibility and cache.
12. Monitor complaints/errors; supersede or rollback through controlled version.

## 3. Review Routing

| Content class | Required reviewers before approval |
|---|---|
| Brand/IP and umbrella/sub-brand naming | Davina; content review by Revyna. |
| Assessment question/result/archetype | Gate B owner/review chain; Revyna for ID/EN copy; Faris/QA; Davina final. |
| Fragrance/product/Crystal | Davina, Ais, Faris; claims reviewer; Gusna where commercial. |
| Privacy, consent, cookie, AI data use | Julian interim plus qualified independent reviewer; Davina final. |
| Price, discount, reseller, affiliate, Soul Petals | Gusna and Davina. |
| Community eligibility/guidelines/appeal | Saidah, Julian, Revyna and Davina. |
| Support and operational promise | Saidah and Faris; Julian for policy implications. |
| Accessibility statement/interaction instruction | Gilang and Faris. |
| Testimonial/transformation story | Revyna, Julian/claims review and Davina; valid consent required. |

## 4. Gate B Import Rule

Gate B question, rule, taxonomy, mapping and phrase data are referenced by stable IDs/version. Payload may mirror approved display fields but does not become the source of scoring/mapping truth. Candidate GTB values must preserve their candidate status. A semantic copy change is not a silent CMS edit; it follows Gate B/change control and regression impact.

## 5. Bilingual Parity Control

Parity review verifies meaning, eligibility, consent, claim strength, price/status, recovery, CTA intent and legal effect. Missing required translation blocks publication. Fallback locale may be used only in controlled non-production tests or formally approved exceptional content; raw keys never appear.

## 6. Definition of Ready for Design

- Content ID, source and owner exist.
- Required content structure and candidate/approved status are known.
- Both locale fields are available or explicitly blocked.
- Prohibited claims and data boundaries are documented.
- Page and component usage is identified.

## 7. Definition of Ready for Development

- Approved Figma reference exists.
- Exact copy version and content keys are linked.
- Required state copy exists in both languages.
- No blocker prevents the story's intended environment.
- Acceptance criteria and test reference include localization/content behavior.

## 8. Publishing and Rollback

Published version snapshots retain content, locale, approver and effective date. Rollback restores a known approved version and records incident/change ID. Emergency changes require named authority and post-change review/regression within the approved window. Legal, claim or safety removal may bypass normal schedule but never bypass audit.

## 9. Acceptance Criteria

- No P0 record is Published without exact version approval and locale parity.
- Sensitive content follows the correct specialist route.
- Gate B semantic changes are versioned and regression-traced.
- Media rights/consent status is validated at publication time.
- Rollback can identify all pages/messages using the affected content key.



\newpage


# ITS FAISHA™
## Testimonial & Transformation Story Consent Standard

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-16 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Revyna - Content / Julian - Privacy |
| Approver | Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menetapkan consent, attribution, claims, storage, publication, withdrawal and audit requirements for user stories. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Scope

This standard covers testimonials, interviews, transformation stories, quotations, photographs, videos, audio and community/event stories used by ITS FAISHA™. It is a Gate C consent specification and register template; final legal wording requires Gate E/qualified review.

R1 does not collect stories from minors. A community or customer relationship is not automatic publication consent. Product purchase, community access, reward or support outcome must not be conditioned on giving a testimonial.

## 2. Consent Principles

- Consent is specific, informed, freely given, documented and revocable for future use.
- Text, image, video, audio, attribution and channels are separate choices.
- The participant can choose full name, first name, pseudonym or anonymous publication.
- Refusal or withdrawal does not reduce service, support, benefit or community standing.
- A story is not expanded to medical, psychological, spiritual, income or guaranteed transformation claims.
- Translation and editing preserve meaning and require the permission recorded in the consent.

## 3. Required Record Fields

| Field | Requirement |
|---|---|
| Story ID | Stable internal identifier. |
| Participant ID | Pseudonymous controlled identifier; not public by default. |
| Adult confirmation | R1 stories require participant age 18+. |
| Consent version | Exact signed text/version and date. |
| Attribution choice | Full name, first name, pseudonym or anonymous. |
| Media choice | Text, photo, video, audio, quotation; each granted separately. |
| Channels | Website, email, organic social, paid advertising, presentation, print; separately selected. |
| Territory/duration | Geography and expiry/review date. |
| Editing permission | Permitted edits, translation and excerpt rules. |
| Sensitive-topic scope | Exact approved topic; no expansion by inference. |
| Withdrawal route | Contact and effective process. |
| Source material | Original interview/transcript/media location. |
| Claims review | Outcome and prohibited/edited claims. |
| Owner/approver | Revyna/Julian/Davina as applicable. |
| Publication references | Payload record, Page IDs, asset IDs and campaign IDs. |

## 4. Prohibited or High-Risk Story Content

Do not publish unqualified claims that a fragrance or Crystal treats a condition, changes hormones/biology, cures anxiety/depression/insomnia, proves a psychological identity, guarantees income/status, or attributes transformation solely to product use. Sensitive disclosures about trauma, health, religion, family, sexuality or private community content require explicit scope and specialist review; omission is preferred where not necessary.

## 5. Interview and Approval Workflow

1. Explain purpose, channels, attribution choices and withdrawal process before recording.
2. Capture only necessary content and avoid prompting prohibited claims.
3. Prepare an edited draft and both locale versions where applicable.
4. Run claims/privacy review.
5. Send the participant the exact publication text/media context when the consent model requires final review.
6. Record approval/version and publish only to selected channels.
7. Reconfirm at expiry or when use changes materially.

## 6. Withdrawal

Withdrawal stops future publication/use within the documented operational window and triggers removal/replacement tasks for active web, Payload, email templates and future campaigns. It may not be possible to retrieve already distributed physical material or third-party copies; this limitation must be explained in the legal consent. Removal is logged without penalizing the participant.

## 7. Consent Form Content Requirements

The final form must state: controller identity, purpose, content/media types, attribution options, channels, territory/duration, editing/translation, voluntary nature, withdrawal contact, privacy notice, storage/access, effect of withdrawal, signature/approval method and date. No preselected optional channel.

## 8. Acceptance Criteria

- No transformation story publishes without valid unexpired consent and claims review.
- Payload publication validates consent status and channel permission.
- Attribution matches the selected option exactly.
- Withdrawal can locate all linked Page/Asset/Campaign IDs.
- Community/private information is not reused beyond the explicit scope.



\newpage


# ITS FAISHA™
## Gate C Readiness Checklist & Exit Decision

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-17 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Julian - Product / Program Lead |
| Approver | Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menilai evidence Gate C dan menetapkan apakah frontend dapat memasuki Ready for Development. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Current Decision

**Gate C Result: NOT PASSED.**

Reason: native Figma production and design approval evidence do not exist. Public copy, Product Master, Crystal evidence/matrix, asset rights and Gate E also contain named blockers. This decision does not stop Gate A-permitted backend/domain spikes and reversible foundation work.

## 2. Readiness Checklist

| Check ID | Domain | Criterion | Status | Evidence/blocker | Owner |
|---|---|---|---|---|---|
| GC-RDY-001 | Governance | Gate A source linked | PASS | FAISHA-GA-TBD-01 v1.0 | Julian |
| GC-RDY-002 | Governance | Gate B source linked with controlled status | PASS | GTB-00..05 v1.0 | Julian |
| GC-RDY-003 | Governance | Gate C decisions 001-007 recorded | PASS | FAISHA-GC-18 | Julian |
| GC-RDY-004 | Scope | R1 P0/P0-Lite/deferred boundary documented | PASS | GC-00/01/02 | Davina/Julian |
| GC-RDY-005 | IA | Canonical sitemap and access states complete | PASS | GC-01 + Page CSV | Gilang |
| GC-RDY-006 | Locale | Default /id/ and /id/, /en/ route model documented | PASS | GC-DEC-006/007 | Gilang |
| GC-RDY-007 | Pages | All P0 pages have stable Page IDs | PASS | GC-02 | Gilang |
| GC-RDY-008 | Design | Native Figma production file exists | BLOCKED | BLOCK-GC-001 | Gilang |
| GC-RDY-009 | Design | P0 frames 360/768/1024/1440 complete | BLOCKED | BLOCK-GC-001 | Gilang |
| GC-RDY-010 | Design | Core component variants and states approved | BLOCKED | BLOCK-GC-001/010 | Gilang/Faris/Davina |
| GC-RDY-011 | Design | Figma IDs mapped to Page/Component IDs | BLOCKED | BLOCK-GC-001 | Gilang/Julian |
| GC-RDY-012 | Wireframes | Critical responsive specifications documented | PASS | GC-04 | Gilang |
| GC-RDY-013 | Flows | Critical user flows and recovery paths documented | PASS | GC-05 | Gilang/Faris |
| GC-RDY-014 | States | Loading/empty/error/locked/success/consent states catalogued | PASS | GC-06 | Gilang/Faris |
| GC-RDY-015 | Accessibility | Design requirements and critical test set documented | PASS | GC-07 | Gilang/Faris |
| GC-RDY-016 | Accessibility | Figma contrast/focus/reading-order evidence complete | BLOCKED | Figma pending | Gilang/Faris |
| GC-RDY-017 | CMS | Payload models and boundaries documented | PASS | GC-08 | Gilang/Revyna |
| GC-RDY-018 | Copy | Core bilingual copy deck exists | CONDITIONAL | GC-09 draft | Revyna |
| GC-RDY-019 | Copy | All P0 ID/EN values approved | BLOCKED | BLOCK-GC-002 | Revyna |
| GC-RDY-020 | Assessment | 12-question UI source linked | CONDITIONAL | GTB-02 candidate | Davina/Faris/Gilang |
| GC-RDY-021 | Assessment | Question/scoring validation closed | BLOCKED | TBD-B-07 | QA cohort |
| GC-RDY-022 | Result | 12 archetype public content approved | BLOCKED | TBD-B-01 | Davina/Revyna/Ais/Faris |
| GC-RDY-023 | Result | Seven-section result shell specified | PASS | GTB-04 + GC-09 | Gilang/Revyna |
| GC-RDY-024 | Product | Product Master complete | BLOCKED | TBD-B-02 | Davina/Gusna/Faris |
| GC-RDY-025 | Product | Product notes/claims approved | BLOCKED | TBD-B-03 | Davina/Ais/Faris |
| GC-RDY-026 | Crystal | Catalog/matrix/swap pools approved | BLOCKED | TBD-B-04 | Davina/Ais/Faris |
| GC-RDY-027 | Crystal | R&D evidence reference approved | BLOCKED | TBD-B-05 | Davina/reviewer |
| GC-RDY-028 | Crystal | Stock fallback policy approved | BLOCKED | TBD-B-06 | Davina/Faris/Ais |
| GC-RDY-029 | Content | Content inventory and ownership complete | PASS | GC-10 | Revyna |
| GC-RDY-030 | Assets | Production rights and releases verified | BLOCKED | BLOCK-GC-008 | Davina/Revyna/Faris |
| GC-RDY-031 | Voice | Sensitive-language and claims guide complete | PASS | GC-12 | Revyna/Davina |
| GC-RDY-032 | SEO | Locale/canonical/indexability spec complete | PASS | GC-13 | Gilang/Revyna |
| GC-RDY-033 | Photography | Shot/asset technical specification complete | PASS | GC-14 | Faris/Davina |
| GC-RDY-034 | Workflow | Content approval/publishing workflow complete | PASS | GC-15 | Revyna/Julian |
| GC-RDY-035 | Consent | Testimonial consent standard drafted | CONDITIONAL | Gate E legal review pending | Julian/Davina |
| GC-RDY-036 | Legal | Production privacy/terms/cookie/claim copy approved | BLOCKED | BLOCK-GC-009 | Julian/Davina |
| GC-RDY-037 | Traceability | P0 RTM has Requirement, Page, Figma, Ticket, Test, Owner | BLOCKED | Figma/tickets not attached | Julian/Gilang/Faris |
| GC-RDY-038 | Approval | Design Owner approval recorded | BLOCKED | Figma pending | Faris/Davina |
| GC-RDY-039 | Approval | Content Owner approval recorded | BLOCKED | Copy review pending | Revyna |
| GC-RDY-040 | Approval | Founder/Product Owner Gate C sign-off recorded | BLOCKED | Pending review of v0.9 | Davina |

## 3. Status Meaning

- `PASS`: required artifact/evidence exists for this gate.
- `CONDITIONAL`: usable for design/development preparation, but named approval/validation is still required before the next specified gate.
- `BLOCKED`: required evidence is absent or a binding dependency prevents advancement.
- `N/A`: formally outside this release/gate with documented reason.

## 4. Frontend Entry Rule

No frontend story is Ready for Development until at minimum:

1. Page ID and Component IDs are known.
2. Approved Figma frame/component IDs exist.
3. ID/EN copy keys and states are linked.
4. Dependency/TBD impact is explicit.
5. Requirement ID, GitHub Ticket ID, acceptance criteria, Test ID and owner are recorded.
6. Accessibility behavior is included.
7. The intended environment is allowed; a production-blocked field is not represented as approved/live.

## 5. Closure Sequence

1. Gilang creates Figma foundations/components and critical P0 frames.
2. Revyna reviews bilingual copy and semantic parity.
3. Faris/Davina review visual/experience; Julian/Gilang verify feasibility and traceability.
4. Gate B TBD owners update candidate content/mapping as due.
5. Product/Crystal/asset/legal blockers close for affected pages.
6. Faris confirms test-reference coverage.
7. Davina records Gate C approval or Approved with Conditions decision.

## 6. Exit Evidence Package

The final Gate C approval record must link: Figma file URL, frame/component register, design review notes, bilingual copy approval, accessibility review, RTM export, closed/accepted blockers, version manifest and founder approval.



\newpage


# ITS FAISHA™
## Decision, Controlled TBD & Change Log

| Metadata | Nilai |
|---|---|
| Document ID | FAISHA-GC-18 |
| Version / Status | v0.9 / Approval Candidate - Controlled TBDs / Figma Production Pending |
| Date | 5 Agustus 2026 |
| Effective status | Belum berlaku sebagai Approved Baseline; menunggu persetujuan Gate C |
| Owner | Julian - Product / Program Lead |
| Approver | Davina |
| Custodian | Julian - Product / Program Lead |
| Purpose | Menyimpan keputusan, open items, blocker, changes, supersession and version history for Gate C. |
| Dependencies | Gate A v1.0; Gate B GTB-00..05 v1.0; Owner Gate C decisions |
| Classification | Confidential & Proprietary |

> **Living Document Control:** Dokumen ini adalah Approval Candidate. Gate A dan Gate B sudah tersedia sebagai authority. Nilai yang masih candidate, controlled TBD, belum tervalidasi, belum memiliki Product Master/evidence, belum memiliki Figma reference, atau belum memperoleh approval tidak boleh diperlakukan sebagai production-approved. Setiap perubahan memerlukan Change ID, alasan, impact, owner, reviewer, approver, effective date, regression evidence dan traceability yang diperbarui.

## 1. Decision Register

| Decision ID | Decision | Status | Implementation consequence |
|---|---|---|---|
| GC-DEC-001 | Gate C adalah Experience Readiness Gate. | Closed | Backend/domain spike dan reversible foundation work boleh berjalan; frontend story tidak boleh Ready for Development tanpa approved Figma design reference. |
| GC-DEC-002 | Figma production belum dibuat. | Closed | Gate C menghasilkan build-ready specification; native Figma tetap deliverable Gilang dengan review Faris dan Davina. |
| GC-DEC-003 | R1 bilingual penuh Bahasa Indonesia dan English. | Closed | Semua P0 user-facing screen, state, metadata, email dan approved WhatsApp template wajib memiliki parity. |
| GC-DEC-004 | ITS FAISHA™ adalah umbrella identity. | Closed | Global header, account, checkout, privacy, support dan footer memakai ITS FAISHA™; sub-brand memakai endorsed architecture. |
| GC-DEC-005 | Gate B Approved Development Baseline digunakan sebagai dependency resmi. | Closed | Gate B v1.0 diterima dengan controlled TBDs; status candidate/TBD tidak dinaikkan diam-diam menjadi approved public content. |
| GC-DEC-006 | Bahasa Indonesia adalah default bagi pengunjung baru. | Closed | Root locale resolver mengarahkan pengguna baru ke /id/; preference berikutnya disimpan secara terkontrol. |
| GC-DEC-007 | Locale URL memakai /id/ dan /en/. | Closed | Setiap locale memiliki URL eksplisit, canonical dan hreflang sendiri; route task tetap ekuivalen. |

## 2. Gate B Controlled TBD Register

| TBD ID | Open item | Owner | Due gate/date | Gate C effect |
|---|---|---|---|---|
| TBD-B-01 | Final names/content approval for 12 Aroma Archetypes | Davina / Revyna / Ais / Faris | Before public content lock | Blocks public result copy; does not block configurable engine or Figma structure. |
| TBD-B-02 | Full Commercial Product Master for seven variants | Davina; reviewers Gusna and Faris | 7 September 2026 | Products remain draft/non-purchasable. |
| TBD-B-03 | Actual product notes, intensity, use context and approved claims | Davina / Ais / Faris / claims reviewer | Before public content lock | Blocks final PDP and public product-match copy. |
| TBD-B-04 | Final Crystal catalog, IDs, character tags and slot-specific swap pools | Davina / Ais / Faris | Before product configuration UAT | Blocks final Crystal matrix and final choice cards. |
| TBD-B-05 | Controlled R&D evidence references for crystals inside bottle | Davina / independent claims-safety reviewer | Before public content lock / production readiness | Public safety/distribution claims and purchase activation remain blocked. |
| TBD-B-06 | Crystal stock fallback policy: approved equivalent versus configuration block | Davina / Faris / Ais | Before checkout UAT | Safe default: no silent substitution; block configuration when no approved option exists. |
| TBD-B-07 | Validate question wording, weights, thresholds and archetype distribution | Davina / Faris / Gilang / QA cohort | Before closed beta | Candidate scoring cannot be treated as final empirical truth. |
| TBD-B-08 | R3 provider contract, DPA, processing region, retention, security and availability | Julian / Gilang / Finance / Privacy reviewer | R3 vendor gate | Deferred; not an R1 Gate C blocker. |
| TBD-B-09 | R3 model and fallback provider selection | Davina / Gilang / Julian | R3 model evaluation gate | Deferred; current MiMo candidate may change. |
| TBD-B-10 | R3 training/personalization policy, raw journal policy and new DPIA | Davina / Privacy / Legal / Security | Gate A R3 + Gate E R3 | Deferred; R1 data cannot be repurposed automatically. |

## 3. Gate C Blocker Register

| Blocker ID | Severity | Condition | Owner | Closure evidence | Impact |
|---|---|---|---|---|---|
| BLOCK-GC-001 | Critical - Frontend | Native Figma production file, stable frame IDs, component variants and approved prototype do not yet exist. | Gilang; reviewers Faris and Davina | Create Figma pages/frames at 360, 768, 1024 and 1440; assign stable IDs; complete review and approval. | Blocks every frontend story from Ready for Development. |
| BLOCK-GC-002 | High | Bilingual P0 copy has not completed Revyna review and parity approval. | Revyna | Approve ID and EN values, claim classification, source and usage locations. | Blocks content lock and copy-dependent frontend acceptance. |
| BLOCK-GC-003 | High - Assessment | Gate B question wording, vectors, weights and confidence thresholds remain candidate until validation. | Davina / Faris / Gilang / QA cohort | Close TBD-B-07 with pilot validation and new approved version if changed. | Figma and engine foundation may proceed; closed beta and final public truth are blocked. |
| BLOCK-GC-004 | High - Result | Twelve archetype names/content remain candidate v0.1 pending content approval. | Davina / Revyna / Ais / Faris | Close TBD-B-01; version PFA-ARC; update copy and regression references. | Blocks public archetype/result copy. |
| BLOCK-GC-005 | High - Commerce | Full Commercial Product Master for seven variants is pending. | Davina; reviewers Gusna and Faris | Close TBD-B-02 and Gate A B-01 with IDs, SKU, sizes, price, stock, dimensions, content, assets and approvals. | Product pages can use clearly labeled non-purchasable placeholders only. |
| BLOCK-GC-006 | High - Claims | Product notes, intensity, use context and claims are not approved. | Davina / Ais / Faris / claims reviewer | Close TBD-B-03 and link claim evidence. | Blocks final PDP and product-match copy. |
| BLOCK-GC-007 | High - Crystal | Crystal IDs, swap pools, evidence references and stock fallback are not final. | Davina / Ais / Faris / reviewer | Close TBD-B-04/05/06 and attach compatibility/evidence register. | Blocks final Crystal UI, checkout configuration and public claims. |
| BLOCK-GC-008 | High - Assets | Rights, releases, consent and provenance for current visual references are not evidenced. | Davina / Revyna / Faris | Replace or clear assets; attach licenses/releases, Product Master match and approved alt text. | Blocks public publication of affected media. |
| BLOCK-GC-009 | High - Legal/Privacy | Gate E privacy, legal, cookie, claims and consent text are not production-approved. | Julian / Davina / qualified reviewer | Complete Gate E and link approved versions. | Draft layouts may proceed; closed beta/publication are blocked. |
| BLOCK-GC-010 | High - Design Foundation | Exact production fonts, licenses and numeric design-token values are not approved. | Gilang / Faris / Davina | Approve Figma foundations, licenses and contrast evidence. | Blocks final component baseline and production CSS token lock. |

## 4. Change Request Minimum Fields

| Field | Required content |
|---|---|
| Change ID | Stable identifier. |
| Requested by | Named person and role. |
| Date | Submission date. |
| Current version | Affected Gate C/document/content/design version. |
| Reason | Problem or opportunity; not only preferred solution. |
| Affected scope | Page, Component, Content, Asset, Gate B object, ticket and test IDs. |
| Impact | User, schedule, cost, privacy, security, accessibility, claims, SEO and operations. |
| Proposed decision | Exact change and alternatives considered. |
| Owner/reviewers/approver | Named authority according to Gate A/B. |
| Effective date | When the approved change becomes binding. |
| Migration/rollback | How old content/design/code/data is treated. |
| Regression evidence | Tests and review required before release. |
| Traceability update | RTM, Figma, GitHub, Payload and document references. |

## 5. Change Classification

- `Minor`: wording/layout correction with no semantic, accessibility, claim, data, scope or route effect; version v1.0 -> v1.1 after approval.
- `Major`: scope, locale, brand architecture, assessment meaning, recommendation logic, product/Crystal entitlement, user eligibility, data purpose, claims, vendor or main architecture; requires formal Change Request and version v2.0 or relevant object version.
- `Emergency`: safety, legal, privacy or critical defect; immediate controlled action with incident ID and required post-change review/regression.

## 6. Supersession Rules

Gate A and Gate B authority cannot be superseded by editing Gate C. Any conflict is resolved through their formal Change Request and a new linked baseline. Visual boards and old technical handoff are reference-only where they conflict with Gate A/B.

## 7. Version History

| Version | Date | Status | Summary |
|---|---|---|---|
| v0.1 | 5 Agustus 2026 | Draft | Initial Gate C structure from approved Gate A and project sources. |
| v0.2 | 5 Agustus 2026 | Internal Review | Prepared while Gate B source and locale decision were still unresolved. |
| v0.9 | 5 Agustus 2026 | Approval Candidate - Controlled TBDs | Gate B v1.0 attached; default /id/ and /id/, /en/ decisions integrated; complete 19-document package issued. |
