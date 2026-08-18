# ITS FAISHA™ — DESIGN.md
## Gate C Penpot Production Design, Frontend Contract & Governance Package

| Metadata | Value |
|---|---|
| Document ID | FAISHA-GC-DESIGN-01 |
| Version / Status | v0.9 / APPROVAL CANDIDATE — CHANGE REQUEST REQUIRED — NATIVE PENPOT BUILD PENDING |
| Prepared Date | 18 Agustus 2026 |
| Intended repository location | `/DESIGN.md` in `shuffahaqgzz/faisha-digital-ecosystem` |
| Controlled approval store | Project Folder GDrive |
| Target production design source | Penpot — CANDIDATE AUTHORITATIVE after CR approval |
| Existing Gate A design source | Figma Project FAISHA — APPROVED until superseded |
| Scope | R1/P0 + R1/P0-CONDITIONAL + R1/LITE |
| Base screens / frames | 88 / 704 |
| Languages | Bahasa Indonesia and English |
| Breakpoints | 360, 768, 1024, 1440 |
| Owner / Final Approver | Davina |
| Custodian | Julian |
| Technical / UX execution | Gilang |
| Design review | Davina and Faris |
| QA | Faris |
| Content / localization | Revyna |
| Classification | Confidential & Proprietary |

> **Gate verdict:** `NOT PASSED — FRONTEND NOT READY FOR DEVELOPMENT`. This document defines the production contract and registries. It does not claim that the fresh native Penpot file, 704 frames, 171 components or native prototype interactions already exist.

## 1. Purpose

`DESIGN.md` is the combined engineering and Gate C governance contract for the ITS FAISHA™ R1 frontend. It translates approved product, assessment, commerce, safety, privacy and visual sources into:

1. Frontend stories and acceptance criteria.
2. Exact scope and source-reference rules.
3. Production component, state and responsive contracts.
4. Prototype flow specifications.
5. Stable ID and native UUID governance.
6. Machine-readable registries for frames, components, flows, tokens and evidence.
7. Gate C blockers, approval and change control.

This package does not replace Gate A, Gate B, Gate E–G, Product Master, controlled Finance records or native Penpot execution evidence.

## 2. Confirmed task directions and governance status

| Decision | Selected direction | Package treatment | Governance status |
|---|---|---|---|
| Design source | Penpot authoritative; Figma reference | Draft `CR-GC-DESIGN-001`; no silent supersession | CANDIDATE until approval |
| Scope | R1/P0 + R1/P0-CONDITIONAL + R1/LITE | 88 base screens / 704 frames | DEVELOPMENT BASELINE INPUT |
| Document function | Engineering contract + Gate C governance | Single `DESIGN.md` plus registries | CANDIDATE PACKAGE |
| Visual parity | Pixel parity at source viewport; responsive parity elsewhere | Source SHA registry and reflow rules | DEVELOPMENT BASELINE |
| IDs | External registries canonical | Stable IDs retained; native UUID pending | CONTROLLED |
| Existing Wave 0 | Rebuild from scratch | Previous native artifacts proposed SUPERSEDED | CR REQUIRED |
| Output | DESIGN.md plus supporting files | Package created in this archive | COMPLETE AS SPECIFICATION |

## 3. Facts

- Gate A v1.0 approves the R1 full-custom stack: Next.js/React/TypeScript, NestJS modular monolith, managed PostgreSQL with production data in Indonesia, Payload CMS, Medusa Commerce and PWA.
- Gate A currently names Figma Project FAISHA as design source; therefore Penpot cannot be declared approved without a formal Change Request.
- Gate B requires deterministic, versioned assessment behavior, controlled product/Crystal fields, one approved Crystal swap maximum, and R1 fallback without external generative AI.
- The approved planning inventory contains 103 base screens and 824 planned bilingual/breakpoint frames. Filtering `R1/P0`, `R1/P0-CONDITIONAL` and `R1/LITE` yields 88 base screens and 704 frames.
- Twenty-seven original PNGs are available as exact visual references. Their bytes, dimensions and SHA256 hashes are packaged under `/reference`.
- Final fonts, some semantic tokens, icons, bilingual production copy, Product Master, product/Crystal evidence and providers remain unresolved.

## 4. Controlled TBDs

- Formal approval and effective date of `CR-GC-DESIGN-001`.
- Fresh Penpot file ID, page UUIDs, component UUIDs, frame UUIDs and interaction IDs.
- Exact materialized 704-record registry from the controlled upstream JSON.
- Final font families and licenses.
- Final semantic state colors, radius, shadow and icon library.
- Approved ID/EN copy and legal text.
- Full Product Master, mapping, stock, claims and media rights.
- Crystal catalog/matrix/R&D-QC/compatibility/stock evidence.
- Payment, shipping, transactional email and observability providers.
- Ticket IDs, test IDs and final Design Owner approval.

## 5. Scope boundary

### 5.1 Included

- Global shell, public/trust pages and search.
- Home and returning-home state.
- The Journey of You and Self-Alignment Pyramid.
- Community Lite.
- Shop, ritual collection and Davina Signature discovery.
- PDP, cart and conditional checkout/payment states.
- 12-question Beautiful Soul Assessment™ / Personal Fragrance Analysis R1 flow.
- Guest preview, registration, core result, recommendation and controlled Crystal configuration.
- Purchase, entitlement/unlock, Dashboard Lite, result, ritual and orders.
- Profile, consent, privacy, data rights and security states.
- Internal admin assessment/order/unlock exception screens.
- Shared loading, empty, error, success, locked, consent, modal, 404 and offline states.

### 5.2 Excluded from this commitment

- Custom community feed.
- Full Academy/mentor platform.
- Private journal and raw-journal AI processing.
- Advanced Soul Petals, redemption, rupiah value and public tiers.
- Open-ended Davina AI.
- Marketplace and native mobile app.
- Any `R1/P1`, `R1/P1-CONDITIONAL`, `R1/EXTENDED` or `FUTURE/REFERENCE` frame.

## 6. Source hierarchy

See [`source/source-hierarchy.md`](source/source-hierarchy.md). The controlling rule is: approved written scope/logic overrides screenshots; screenshots control visual direction only. Any evidence not available remains `CONTROLLED_TBD` or produces a fail-safe blocked UI.

## 7. Fresh Penpot production file architecture

The fresh production file must be created after `CR-GC-DESIGN-001` is approved. Proposed page architecture:

| Order | Page | Purpose | Initial status |
|---:|---|---|---|
| 00 | `00_PACKAGE_CONTROL` | Version, approval, change, source hierarchy, release snapshot | PLANNED |
| 01 | `01_SOURCE_REFERENCE` | R01–R27 exact references, crop/focal notes, deviation log | PLANNED |
| 02 | `02_FOUNDATIONS` | Color/type/layout/motion/icon foundations and token states | PLANNED |
| 03 | `03_COMPONENT_LIBRARY` | 171 native components, variant sets and documentation | PLANNED |
| 04 | `04_R1_PUBLIC_TRUST` | Public, legal, search, support and Community Lite | PLANNED |
| 05 | `05_R1_COMMERCE_RITUAL` | Shop, ritual, PDP, cart, checkout and order states | PLANNED |
| 06 | `06_R1_ASSESSMENT_RESULT` | 12-question flow, preview, result, recommendation and Crystal | PLANNED |
| 07 | `07_R1_IDENTITY_DASHBOARD` | Auth, Dashboard Lite, result, ritual, orders, profile/privacy | PLANNED |
| 08 | `08_R1_ADMIN_STATES` | Admin exception and shared state libraries | PLANNED |
| 09 | `09_PROTOTYPE` | Eight entry flows and recovery paths | PLANNED |
| 10 | `10_HANDOFF_QA` | Registries, RTM, QA results, approvals and release evidence | PLANNED |

No native page ID is stated until the page exists.

## 8. Frame registry and production matrix

The canonical filtered registry is [`design/frame-registry.json`](design/frame-registry.json).

- Included scope: `R1/P0`, `R1/P0-CONDITIONAL`, `R1/LITE`.
- Expected base screens: **88**.
- Expected frames: **704**.
- Stable IDs are imported from the hashed approved planning inventory.
- Previous Wave 0 native IDs are not imported.
- Every new frame starts with `native_frame_uuid = PENDING_NATIVE_CREATION`.

The package includes [`tools/materialize_filtered_frame_registry.py`](tools/materialize_filtered_frame_registry.py), which validates the upstream SHA256 and refuses output unless the result is exactly 88 base screens and 704 frames.

## 9. Visual-reference contract

See [`design/source-reference-registry.json`](design/source-reference-registry.json) and `/reference`.

### 9.1 Exactness

- Original image bytes are preserved and hashed.
- Pixel parity is evaluated at each source image's viewport.
- Responsive views preserve hierarchy, module order, visual atmosphere, focal points and component intent through documented reflow.
- A screenshot cannot authorize business data or feature activation.

### 9.2 Mandatory deviation record

Every material deviation records:

`frame/component → source reference → observed source behavior → approved scope behavior → deviation → reason → owner → approval requirement`

### 9.3 Direction priority

- R18 / The Journey B is the master production direction for The Journey.
- R21/R25 dashboard references are reduced to Dashboard Lite for R1.
- R15 is Community Lite; full feed remains excluded.
- R23/R24 rewards are future/ledger-only references; no public value/tier/redemption.
- R26 Academy and R27 Private Journal are excluded from this 704-frame commitment.

## 10. Responsive contract

See [`design/responsive-parity-rules.md`](design/responsive-parity-rules.md).

All included frames must exist at 360, 768, 1024 and 1440. Required checks include no horizontal overflow, no text overlap, logical reading/focus order, 44px targets, 200% text scaling, reduced-motion alternatives, responsive images and safe sticky controls.

## 11. Bilingual contract

See [`design/localization-contract.md`](design/localization-contract.md).

- ID and EN are separate frames.
- Shared components are language-flexible by default.
- English canonical IDs, fields, events and API names do not change.
- Missing approved copy is shown as a controlled design dependency, not fabricated or silently mixed.

## 12. Component library contract

The canonical component import/rebuild contract is [`design/component-registry.json`](design/component-registry.json).

### 12.1 Required coverage

- 171 approved planning Stable IDs imported.
- 10 categories represented.
- Every multi-variant component uses native Penpot variants.
- Required states are explicit and deduplicated.
- No arbitrary detached instance.
- Every object has source, used-by, analytics, accessibility, language, responsive and dependency metadata.

### 12.2 Universal states

Where applicable:

`default → hover/pointer equivalent → pressed → focus → disabled → loading → success → error`

Domain states are additive: selected, locked, out-of-stock, preorder, no-match, fallback, permission-denied, consent-rejected, refund, unlock-pending and similar states.

### 12.3 Accessibility

- Visible focus and logical order.
- Programmatic label/name/role/state.
- Status not color-only.
- Form label always visible.
- Error associated with field and announced.
- Overlay Escape/focus restoration.
- Reduced-motion fallback.
- No critical error delivered only through toast.

## 13. Assessment and result design boundary

- R1 contains 12 structured-choice questions across Identity, Emotion, Mindset, Energy, Behavior, Need and Vision.
- No free-text assessment input.
- Processing does not imitate AI and is never intentionally delayed.
- Guest receives preview.
- Registered user receives core result and saved history.
- Same inputs and versions produce the same core result.
- Low confidence uses exploratory language; no fake precision.
- Retake only after 7×24 hours; history is retained.
- AI does not calculate score, change archetype, change product/Crystal or perform transaction.

## 14. Product, Crystal and commerce fail-safe

Until Full Commercial Product Master and evidence are approved:

- Use `PRODUCT-R1-01`–`PRODUCT-R1-07` only.
- Status is `DRAFT_NON_PURCHASABLE`.
- Do not invent public name, SKU, price, stock, notes, performance or claim.
- Product recommendation may be blocked or no-match.
- Crystal names/IDs are not invented.
- No silent Crystal substitution.
- One approved swap maximum; second swap rejected.
- Final configuration is locked and auditable.
- Checkout/payment activation remains conditional on vendor and Gate E–G evidence.

## 15. Frontend architecture mapping

| Design domain | Next.js / React | NestJS | Payload CMS | Medusa |
|---|---|---|---|---|
| Global/public content | App Router pages and server components | Content/API orchestration as needed | Approved localized blocks/content | Product slots only when approved |
| Assessment | Client interaction shell + server actions/API client | Rules, versioning, result and audit modules | Approved phrase/content blocks | Product availability adapter only |
| Result | Accessible result modules | Result/reason-code API | Approved archetype/musk/ritual copy | Product lookup without changing archetype |
| Commerce | Product/cart/checkout UI | Provider adapters, entitlement orchestration | Product-story content | Product, stock, cart and order source |
| Dashboard | Authenticated no-public-cache views | Profile/result/order/entitlement aggregation | Ritual/content slots | Order/product data |
| Admin | Role-restricted internal UI | Audit, exception, override and incident modules | Content review where applicable | Order/stock control through adapters |

Business logic remains server-side, auditable, configuration-driven, versioned and tested.

## 16. Prototype contract

See [`design/prototype-registry.json`](design/prototype-registry.json).

Eight flows are specified: Discover/Assessment, Save Result, Recommendation/Crystal, Commerce, Unlock/Return, Community Lite, Trust/Recovery and Admin Exception. They are `RUNNABLE_SPECIFICATION`; native Penpot interactions remain pending.

A native flow passes only if it supports normal and recovery paths, keyboard/focus behavior, reduced-motion, conditional gates and analytics annotations without encoding authoritative business logic only in the prototype.

## 17. Frontend stories

See [`design/frontend-stories.md`](design/frontend-stories.md) and [`design/acceptance-matrix.json`](design/acceptance-matrix.json).

There are 28 grouped frontend stories covering the 88-screen launch envelope. Ticket and Test IDs remain pending rather than being fabricated. Every P0 requirement must eventually map to exact Requirement ID, screen/frame Stable ID, native UUID, source, GitHub ticket, acceptance criteria, Test ID, owner and dependency.

## 18. Token and foundation status

See [`design/design-token-status.json`](design/design-token-status.json).

- Breakpoints are required.
- Body 16px, 44px targets, WCAG 2.2 AA and reduced-motion are development baseline requirements.
- Source-derived color values are only `VISUAL_REFERENCE_CANDIDATE`.
- Final typography, semantic colors, icons, radius and shadows remain `CONTROLLED_TBD`.
- The previous Golos Text placeholder is `SUPERSEDED_REFERENCE_ONLY` for the fresh build.

## 19. Performance and media

- Use responsive image `srcset/sizes`, focal points and modern formats where approved.
- Do not block LCP with decorative hero video.
- Poster and reduced-motion alternatives are mandatory.
- Product color must not be misleading.
- Asset rights, consent, provenance and alt/decorative classification are required before public use.
- Performance budget values remain Gate D/NFR dependencies; no unsupported threshold is invented here.

## 20. Analytics

Minimum design hooks include:

`nav_click`, `mobile_menu_open`, `header_cta_click`, `assessment_landing_view`, `assessment_start`, `question_view`, `answer_select`, `assessment_complete`, `short_result_view`, `register_start`, `register_complete`, `product_click`, `view_item`, `select_variant`, `add_to_cart`, `begin_checkout`, `add_payment_info`, `payment_error`, `purchase`, `dashboard_view`, `next_action_click`, `error_recovery`.

Never place raw assessment answers, private journal text, payment data or unnecessary PII in analytics metadata.

## 21. Definition of Ready for Development

A frame/story is Ready for Development only when all are true:

1. Exact Stable ID and native Penpot UUID exist.
2. Source and deviation traceability complete.
3. All required states and four breakpoints exist in ID and EN.
4. Relevant final copy/claims/legal dependencies are approved.
5. Product/Crystal/provider condition is closed or the story is explicitly a disabled/fail-safe state.
6. Accessibility and responsive QA pass.
7. GitHub ticket, Requirement ID and Test ID are recorded.
8. Design Owner approval is recorded.
9. No Critical blocker or relevant High blocker remains.

Until then use `PLANNED`, `BLOCKED`, `READY_FOR_DESIGN_REVIEW` or `READY_FOR_GOLDEN_PATH_REVIEW`, never `READY_FOR_DEVELOPMENT`.

## 22. Gate C blockers

See [`design/gate-c-blockers.md`](design/gate-c-blockers.md). The most immediate blockers are:

- approval of the Figma-to-Penpot Change Request;
- fresh native Penpot file and UUIDs;
- materialization of the exact 704-frame filtered registry;
- rebuild of 171 components;
- final foundations and bilingual copy;
- Product Master/Crystal/provider/Gate E closures;
- native prototype and complete RTM;
- Design Owner approval.

## 23. Risks

| Risk | Status | Control |
|---|---|---|
| Dual design source / drift | HIGH | CR establishes one authority; Figma becomes reference only after effective date. |
| Rebuild destroys traceability | HIGH | Retain custom Stable IDs; remint only native UUIDs. |
| Screenshots become business rules | HIGH | Written scope overrides; source registry has prohibited-inference field. |
| 704-frame duplication drifts | HIGH | Deterministic materialization from hashed registry; component instances only. |
| Conditional commerce looks active | HIGH | Explicit `DRAFT_NON_PURCHASABLE`, disabled CTA and dependency labels. |
| Assessment appears clinical | HIGH | Reflective language, disclaimer, reason codes, no fake precision. |
| Crystal claims overreach | HIGH | Symbolic wording, evidence gates, no healing/supernatural certainty. |
| Bilingual overflow | HIGH | Separate frames, shared flexible components, text stress at four breakpoints. |
| Private data leakage | HIGH | No public cache; data minimization; no raw answers in analytics/admin list. |
| Visual accessibility regression | HIGH | WCAG 2.2 AA target, focus/contrast/reflow/reduced-motion QA. |

## 24. Recommendations

These are recommendations, not approved decisions:

1. Approve or reject `CR-GC-DESIGN-001` before any fresh native build.
2. Import exact hashed planning registries rather than manually recreating IDs.
3. Build foundations and reusable components before mass frame production.
4. Produce a small fresh Golden Path verification in the new file, then scale to 704 frames; do not reuse old Wave 0 native objects.
5. Freeze source/image SHA and reference crop rules in the Penpot file.
6. Link the package into GitHub and GDrive with the same version and manifest hash.
7. Do not activate conditional product/Crystal/checkout frames until dependencies close.

## 25. Next gate

**Next Gate:** `Gate C Native Penpot Rebuild — Foundation & Fresh Golden Path Verification`.

Entry criteria:

- `CR-GC-DESIGN-001` approved;
- exact upstream registries available as bytes;
- fresh Penpot file created;
- source references imported and SHA-verified;
- initial foundations marked TEMP or approved;
- owners and review cadence confirmed.

Exit criteria:

- custom Stable IDs imported without change;
- fresh native component/frame UUIDs recorded;
- no old Wave 0 native object is authoritative;
- first fresh Golden Path passes parity, bilingual, responsive, state and accessibility QA;
- decision to proceed with full 704-frame production is recorded.

## 26. Package contents

- `DESIGN.md`
- `design/frame-registry.json`
- `design/component-registry.json`
- `design/prototype-registry.json`
- `design/source-reference-registry.json`
- `design/design-token-status.json`
- `design/gate-c-blockers.md`
- `design/frontend-stories.md`
- `design/acceptance-matrix.json`
- `design/traceability-template.csv`
- `design/change-control/CR-GC-DESIGN-001.md`
- `design/change-control/supersession-register.json`
- source, localization, responsive, ID and schema controls
- validation and materialization tools
- 27 exact PNG references plus contact sheet

## 27. Approval

| Authority | Decision | Evidence |
|---|---|---|
| Davina — Business/brand/final | PENDING | |
| Julian — Program/change | PENDING | |
| Gilang — Technical/UX execution | PENDING | |
| Faris — Design/QA | PENDING | |
| Revyna — ID/EN content | PENDING | |

**This package is not a Go-Live approval.** Gate E, F, G and Founder/Product Owner Go-Live Sign-Off remain mandatory.
