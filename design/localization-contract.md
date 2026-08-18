# ITS FAISHA™ — Bilingual Localization Contract

## Canonical rule

- Bahasa Indonesia (`ID`) and English (`EN`) are separate production frames.
- English canonical codes, IDs, fields, events, route parameters and API names remain unchanged.
- Components remain shared unless the approved anatomy genuinely differs.

## Required parity

For every included base screen:

- same route purpose;
- same state coverage;
- same access/consent meaning;
- same product/Crystal safety boundary;
- same CTA intent;
- equivalent error and recovery;
- equivalent metadata and legal meaning.

## Text stress

- Do not lock component height to one language.
- Validate heading wrap, button labels, form errors, badges, tables and legal content at all four breakpoints.
- Truncation is prohibited for price, stock, access, consent, error and safety-critical copy.
- Copy not approved by Revyna is marked `DRAFT_COPY`.

## Fallback

Missing translation never falls back to fabricated copy. Use a controlled missing-content state and internal alert; do not mix languages silently on production frames.
