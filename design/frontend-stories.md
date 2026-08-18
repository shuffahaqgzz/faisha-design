# ITS FAISHA™ — Frontend Stories Gate C

**Versi / Status:** v0.9 / DEVELOPMENT BASELINE SPECIFICATION — DESIGN REFERENCES PENDING  
**Tanggal:** 18 Agustus 2026  
**Scope:** R1/P0 + R1/P0-CONDITIONAL + R1/LITE  
**Catatan:** Ticket ID dan Test ID tidak dibuat secara fiktif; field tetap `PENDING_GITHUB` dan `PENDING_QA` sampai dibuat pada sistem resmi.

## FE-R1-001 — Global shell, navigation, locale dan brand umbrella

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-001`, `FAI-SCR-002`, `FAI-SCR-003`, `FAI-SCR-019`
- **Visual/source references:** `R01`, `R14`, `R17`, `R18`, `R22`
- **Owner:** Gilang
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Canonical sitemap; logo master; locale routing

### Acceptance Criteria

- [ ] Header/nav usable by keyboard
- [ ] ID/EN route parity
- [ ] ITS FAISHA™ used; no ®
- [ ] Mobile drawer at 360/768
- [ ] Active route and cart/account status exposed textually

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-002 — Beranda guest dan returning user

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-001`, `FAI-SCR-002`
- **Visual/source references:** `R01`, `R21`, `R22`, `R25`
- **Owner:** Gilang
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Brand approval; consented personalization; Product Master placeholders

### Acceptance Criteria

- [ ] Value proposition clear above fold
- [ ] Guest CTA to assessment/shop
- [ ] Returning CTA to Continue/My Journey
- [ ] Hero has poster/reduced-motion fallback
- [ ] No unapproved product claim or price

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-003 — The Journey of You dan Self-Alignment Pyramid

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-003`, `FAI-SCR-004`
- **Visual/source references:** `R17`, `R18`
- **Owner:** Gilang
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Owner/IP copy; claim review

### Acceptance Criteria

- [ ] R18/Visual B controls production direction
- [ ] Pyramid becomes accessible vertical stepper on small screens
- [ ] Expanded/collapsed/focus states exist
- [ ] Non-clinical language
- [ ] One primary CTA per section

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-004 — About, founder dan trust evidence

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-005`, `FAI-SCR-006`
- **Visual/source references:** `R19`
- **Owner:** Gilang
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Legal identity; asset rights; claim evidence

### Acceptance Criteria

- [ ] Founder/brand content has owner and evidence
- [ ] No unsupported social proof
- [ ] Images have rights and alt ownership
- [ ] Returning CTA may vary without changing page purpose

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-005 — Contact, support, FAQ dan ticket confirmation

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-007`, `FAI-SCR-008`, `FAI-SCR-009`, `FAI-SCR-010`
- **Visual/source references:** `R20`
- **Owner:** Gilang/Saidah
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Support taxonomy; SLA copy; ticket integration

### Acceptance Criteria

- [ ] Contact type routes to named owner
- [ ] Error preserves valid message
- [ ] Success shows reference and next step
- [ ] FAQ no-result has recovery
- [ ] Order data requested only after verified context

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-006 — Search, discovery dan zero-result recovery

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-014`, `FAI-SCR-015`, `FAI-SCR-019`, `FAI-SCR-020`
- **Visual/source references:** `R11`, `R14`
- **Owner:** Gilang
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Search index; taxonomy; Product Master

### Acceptance Criteria

- [ ] Filter chips removable
- [ ] Mobile filter as accessible bottom sheet
- [ ] Result count/Apply visible
- [ ] Zero result gives typo/category recovery
- [ ] Recommendation does not silently reorder identity result

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-007 — Privacy, terms, consent dan preference baseline

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-016`, `FAI-SCR-017`, `FAI-SCR-080`, `FAI-SCR-081`
- **Visual/source references:** Specification-only / approved written sources
- **Owner:** Gilang/Julian
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Gate E legal/privacy approval

### Acceptance Criteria

- [ ] Reject as easy as accept
- [ ] No prechecked marketing
- [ ] Purpose/version/effective date visible
- [ ] Export/delete uses verification
- [ ] Email and WhatsApp consent independent

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-008 — Community Lite dan join eligibility

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/LITE`
- **Base screen references:** `FAI-SCR-011`, `FAI-SCR-084`, `FAI-SCR-085`
- **Visual/source references:** `R15`, `R25`
- **Owner:** Gilang/Saidah
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Guidelines; moderation readiness; active destination

### Acceptance Criteria

- [ ] Landing explains Lite scope
- [ ] Self-declaration only
- [ ] No KTP/biometric/AI gender inference
- [ ] Appeal path visible
- [ ] Join terms explicitly accepted

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-009 — Shop All dan ritual discovery

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-019`, `FAI-SCR-021`, `FAI-SCR-022`, `FAI-SCR-023`, `FAI-SCR-024`, `FAI-SCR-025`, `FAI-SCR-026`, `FAI-SCR-027`
- **Visual/source references:** `R02`, `R03`, `R06`, `R07`, `R08`, `R09`, `R10`, `R11`, `R12`
- **Owner:** Gilang
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Product Master; ritual taxonomy; claims

### Acceptance Criteria

- [ ] Unavailable/coming-soon states clear
- [ ] Product cards use placeholders when gated
- [ ] Ritual content non-treatment
- [ ] Crystal content symbolic
- [ ] No product CTA enabled without approved data

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-010 — PDP simple, variant, recommended, preorder dan out-of-stock

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0-CONDITIONAL`
- **Base screen references:** `FAI-SCR-028`, `FAI-SCR-029`, `FAI-SCR-030`, `FAI-SCR-031`, `FAI-SCR-032`
- **Visual/source references:** `R04`, `R09`, `R13`
- **Owner:** Gilang/Faris
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Full Product Master; stock master; mapping; claims

### Acceptance Criteria

- [ ] Add-to-cart disabled until options valid
- [ ] Generic PDP complete without personalization
- [ ] Recommendation reason explainable
- [ ] Preorder timeline acknowledged
- [ ] Out-of-stock alternative follows approved order only

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-011 — Cart, empty cart dan price/state integrity

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0-CONDITIONAL`
- **Base screen references:** `FAI-SCR-034`, `FAI-SCR-035`
- **Visual/source references:** Specification-only / approved written sources
- **Owner:** Gilang/Faris
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Medusa cart contract; Product Master; Finance

### Acceptance Criteria

- [ ] Price/quantity/stock consistent
- [ ] Empty cart has recovery
- [ ] Unavailable item cannot proceed
- [ ] No Soul Petals cash value or redemption CTA
- [ ] Cart preserved across recoverable failure

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-012 — Checkout contact, shipping, payment dan review

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0-CONDITIONAL`
- **Base screen references:** `FAI-SCR-036`, `FAI-SCR-037`, `FAI-SCR-038`
- **Visual/source references:** Specification-only / approved written sources
- **Owner:** Gilang/Faris
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Payment/shipping vendor approval; privacy; Finance

### Acceptance Criteria

- [ ] Single-column mobile checkout
- [ ] No hidden fees
- [ ] Marketing consent separate
- [ ] Total reconciles with cart
- [ ] Provider status not color-only
- [ ] Valid input preserved on error

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-013 — Payment processing, failure dan idempotent recovery

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0-CONDITIONAL`
- **Base screen references:** `FAI-SCR-039`, `FAI-SCR-040`
- **Visual/source references:** Specification-only / approved written sources
- **Owner:** Gilang/Faris
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Gateway callback contract; retry/idempotency

### Acceptance Criteria

- [ ] Duplicate submission prevented
- [ ] Pending state does not fake success
- [ ] Failure offers retry/alternate/support
- [ ] No double purchase event
- [ ] Cart/order state preserved

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-014 — Thank-you, tracking dan post-purchase ritual

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-041`, `FAI-SCR-042`, `FAI-SCR-043`
- **Visual/source references:** Specification-only / approved written sources
- **Owner:** Gilang/Faris/Saidah
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Order/tracking/entitlement contracts

### Acceptance Criteria

- [ ] Reference selectable and readable
- [ ] Unlock pending/success distinguished
- [ ] Tracking exception has support path
- [ ] Next ritual shown only when mapped content exists
- [ ] Refund/revoke state represented

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-015 — Assessment landing, how-it-works, privacy dan resume

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-044`, `FAI-SCR-045`, `FAI-SCR-046`
- **Visual/source references:** `R05`
- **Owner:** Gilang
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Gate B copy; Gate E privacy; session contract

### Acceptance Criteria

- [ ] No account required to start
- [ ] 18+ confirmation before stored answers
- [ ] Purpose/non-diagnostic/training boundary visible
- [ ] Resume/expired/conflict/no-session states
- [ ] No heavy hero video on mobile

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-016 — 12-question structured assessment

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-047..FAI-SCR-054`
- **Visual/source references:** Specification-only / approved written sources
- **Owner:** Gilang/Faris
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Question bank; answer matrix; versioning

### Acceptance Criteria

- [ ] Exactly 12 structured questions
- [ ] One question per viewport
- [ ] Progress text and bar
- [ ] Back does not lose answer
- [ ] Continue only after valid answer
- [ ] No free text
- [ ] Autosave status announced

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-017 — Deterministic processing dan guest preview

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-055`
- **Visual/source references:** `R13`
- **Owner:** Gilang/Faris
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Result schema; phrase blocks; fallback

### Acceptance Criteria

- [ ] No fake typing or intentional delay
- [ ] Result shown immediately when ready
- [ ] Timeout/error uses deterministic fallback
- [ ] No random match percentage
- [ ] Preview shown before registration

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-018 — Registration, login, verification dan account merge

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-065`, `FAI-SCR-066`, `FAI-SCR-067`, `FAI-SCR-068`, `FAI-SCR-069`, `FAI-SCR-070`
- **Visual/source references:** Specification-only / approved written sources
- **Owner:** Gilang
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Identity/auth contract; email delivery; merge SOP

### Acceptance Criteria

- [ ] Result token preserved
- [ ] Duplicate account never silently merged
- [ ] Ownership verified
- [ ] Errors do not disclose account existence
- [ ] Recovery/support available

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-019 — Registered core result dan confidence language

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-056`, `FAI-SCR-057`, `FAI-SCR-058`, `FAI-SCR-059`, `FAI-SCR-060`, `FAI-SCR-061`, `FAI-SCR-063`
- **Visual/source references:** `R13`
- **Owner:** Gilang/Faris/Revyna
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** 12 archetype handbook; phrase approval; reason codes

### Acceptance Criteria

- [ ] Seven core result sections in approved order
- [ ] Low confidence uses exploratory language
- [ ] No permanent identity/diagnosis claim
- [ ] Reason explanation excludes raw private answers
- [ ] Historical/version status visible where relevant

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-020 — Product recommendation, no-match dan alternatives

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0-CONDITIONAL`
- **Base screen references:** `FAI-SCR-062`
- **Visual/source references:** `R13`
- **Owner:** Gilang/Faris
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Product Master; mapping; stock state

### Acceptance Criteria

- [ ] One primary and max two alternatives
- [ ] Explicit safe preference overrides inference
- [ ] Stock never changes archetype
- [ ] No active product returns controlled no-match and internal alert
- [ ] DRAFT_NON_PURCHASABLE state supported

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-021 — Crystal Trinity base, one-swap dan locked configuration

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0-CONDITIONAL`
- **Base screen references:** `result/PDP/configuration states`
- **Visual/source references:** `R09`, `R13`
- **Owner:** Gilang/Faris/Ais
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Approved matrix; R&D/QC evidence; inventory

### Acceptance Criteria

- [ ] Three approved roles shown
- [ ] Symbolic wording only
- [ ] Exactly one approved swap accepted
- [ ] Second swap rejected
- [ ] No silent substitution
- [ ] Final configuration auditable

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-022 — Dashboard Lite dan next best action

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-071`
- **Visual/source references:** `R21`, `R25`
- **Owner:** Gilang
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Result/order/entitlement contracts

### Acceptance Criteria

- [ ] Density=Lite
- [ ] One high-value next action above fold
- [ ] New/saved/customer/locked/loading states
- [ ] No private data in public cache
- [ ] Locked state explains requirement without shaming

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-023 — My Result dan retake history

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-072`
- **Visual/source references:** `R13`, `R21`
- **Owner:** Gilang/Faris
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Saved-result access control; retake policy

### Acceptance Criteria

- [ ] Available/locked/expired/retake-eligible states
- [ ] Retake only after 7×24h
- [ ] New result does not overwrite history
- [ ] Old order/configuration unchanged
- [ ] No public cache

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-024 — My Ritual

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-073`
- **Visual/source references:** `R21`, `R25`
- **Owner:** Gilang/Revyna
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Ritual mapping/content

### Acceptance Criteria

- [ ] Ritual optional and ≤ about 5 minutes
- [ ] Today/saved/completed/unavailable states
- [ ] Completion can be undone where applicable
- [ ] No guilt/dependency language
- [ ] Product safety respected

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-025 — Orders list dan order detail

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-074`, `FAI-SCR-075`
- **Visual/source references:** `R21`
- **Owner:** Gilang/Faris/Saidah
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Order/payment/shipping/entitlement API

### Acceptance Criteria

- [ ] Loading/empty/active/completed/failed/refunded states
- [ ] Private order data protected
- [ ] Status and support actions explicit
- [ ] Entitlement impact shown where relevant

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-026 — Profile, notifications, privacy dan security

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-079`, `FAI-SCR-080`, `FAI-SCR-081`, `FAI-SCR-082`
- **Visual/source references:** `R21`, `R25`
- **Owner:** Gilang/Julian
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Identity/profile; consent; session/device security

### Acceptance Criteria

- [ ] Email primary ID; phone separate
- [ ] Preferences persist
- [ ] Export/delete confirmation and re-auth
- [ ] Session revoke support
- [ ] MFA may be future for customer but admin MFA remains controlled elsewhere

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-027 — Admin result, order dan unlock exception

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-091`, `FAI-SCR-092`, `FAI-SCR-093`, `FAI-SCR-094`
- **Visual/source references:** Specification-only / approved written sources
- **Owner:** Gilang/Faris/Julian
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** RBAC; audit; support/incident SOP

### Acceptance Criteria

- [ ] Least privilege
- [ ] No unnecessary raw answers in list
- [ ] Override includes reason/evidence/approver
- [ ] No bypass of product/Crystal evidence
- [ ] Access-denied and complaint states

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.

## FE-R1-028 — Shared loading, empty, error, success, locked, consent dan offline libraries

- **Status:** `DRAFT_FRONTEND_STORY — NOT READY FOR DEVELOPMENT`
- **Scope:** `R1/P0`
- **Base screen references:** `FAI-SCR-095`, `FAI-SCR-096`, `FAI-SCR-097`, `FAI-SCR-098`, `FAI-SCR-099`, `FAI-SCR-100`, `FAI-SCR-101`, `FAI-SCR-102`, `FAI-SCR-103`
- **Visual/source references:** Specification-only / approved written sources
- **Owner:** Gilang/Faris
- **GitHub Ticket:** `PENDING_GITHUB`
- **Test Reference:** `PENDING_QA`
- **Dependencies:** Component library; approved microcopy; PWA/offline strategy

### Acceptance Criteria

- [ ] Every state has explanation and recovery
- [ ] Loading minimizes CLS and supports reduced motion
- [ ] Critical errors are not toast-only
- [ ] 404/offline have no dead end
- [ ] Locked state not manipulative
- [ ] Consent no dark pattern

### Definition of Ready

- [ ] Exact Penpot frame Stable ID and native UUID recorded.
- [ ] Design Owner approval recorded.
- [ ] Critical ID/EN copy approved or formal fallback accepted.
- [ ] Accessibility and responsive annotations complete.
- [ ] Conditional dependencies closed for the specific story.
- [ ] GitHub ticket and QA test reference created.
