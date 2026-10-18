# FAISHA — Group A Pilot Design System
## Global, Public & Trust Screens — Desktop 1440px — Bahasa Indonesia

---

## 1. Visual Theme & Atmosphere

**Atmosphere:** A restrained, gallery-airy interface with confident asymmetric layouts and fluid spring-physics motion. The mood is calm, intimate, nurturing, and contemplative — like a well-lit architecture studio crossed with a boutique wellness sanctuary.

**Density:** 4/10 (Daily App Balanced, leaning airy).  
**Variance:** 6/10 (Offset Asymmetric).  
**Motion:** 5/10 (Fluid CSS, subtle entry reveals and hover physics).  
**Signature material:** Warm ivory surfaces, deep plum accents, champagne-taupe hairlines, and soft editorial photography of women, candles, crystals, and botanicals.

The design language is **Restorative Minimalism** with **Tactile Modernism**: organic warmth, generous whitespace, editorial typography, and real dimensional depth. Every surface should feel like high-quality stationery or a soft linen journal — never flat, never generic SaaS.

---

## 2. Color Palette & Roles

All colors are warm, desaturated, and tonal. Pure black and neon accents are strictly banned.

| Token | Hex | Role |
|---|---|---|
| **Warm Ivory** | `#FAF3EE` | Primary page background, base canvas |
| **Surface Cream** | `#F7F1EE` | Card/container backgrounds, footer |
| **Surface Blush** | `#F2E9E5` | Hover/selection tints, subtle section bands |
| **Champagne Taupe** | `#BDA494` | Hairline borders, dividers, structural lines |
| **Deep Mauve** | `#5B4750` | Primary CTAs, active nav, brand emphasis |
| **Dark Cocoa** | `#47312E` | Primary text, headings, strong contrast |
| **Terracotta** | `#C39063` | Warm accent for highlights, price, small badges |
| **Soft Blush** | `#E6C9C7` | Decorative backgrounds, gentle highlights |
| **Dusty Rose** | `#A4778F` | Secondary accents, icons, progress indicators |
| **Error Earthy** | `#9E3B3B` | Error states and destructive actions |
| **Success Botanical** | `#3D6852` | Success/confirmation states |
| **Warning Honey** | `#B8860B` | Warning/caution states |
| **Light Text** | `#FFFFFF` | Text on Deep Mauve or Dark Cocoa backgrounds |

**Usage rules:**
- Backgrounds live in Warm Ivory / Surface Cream / Surface Blush.
- Text on light surfaces uses Dark Cocoa. Text on dark surfaces (Deep Mauve / Dark Cocoa) uses Warm Ivory or white.
- Borders are Champagne Taupe at 15–30% opacity — never harsh gray.
- Shadows are extremely diffused and tinted to the background hue (`rgba(91, 71, 80, 0.04)`).

---

## 3. Typography Rules

**Display / Headlines:** `Playfair Display` — editorial high-contrast serif, weight 600, used for page titles, section headlines, hero statements, and large numbers.

**Body / UI:** `Plus Jakarta Sans` — clean geometric sans-serif, weights 400/500/600/700, used for navigation, body copy, buttons, labels, and form text.

**Handwritten accent (optional):** A delicate script font for intimate affirmations or quotes — use sparingly, never for UI labels.

| Level | Font | Size | Weight | Line Height | Letter Spacing |
|---|---|---|---|---|---|
| Display Lg | Playfair Display | 48px | 600 | 56px | -0.02em |
| Headline Lg | Playfair Display | 32px | 600 | 40px | -0.01em |
| Headline Md | Playfair Display | 24px | 600 | 32px | -0.01em |
| Title Lg | Plus Jakarta Sans | 22px | 600 | 28px | 0 |
| Body Lg | Plus Jakarta Sans | 18px | 400 | 28px | 0 |
| Body Base | Plus Jakarta Sans | 16px | 400 | 24px | 0 |
| Body Bold | Plus Jakarta Sans | 16px | 600 | 24px | 0 |
| Label Lg | Plus Jakarta Sans | 14px | 600 | 20px | 0.01em |
| Label Caps | Plus Jakarta Sans | 12px | 700 | 16px | 0.06em (uppercase) |
| Label Sm | Plus Jakarta Sans | 11px | 500 | 16px | 0.04em |

**Rules:**
- Headlines are left-aligned or asymmetrically placed; centered heroes are allowed only for minimal trust pages.
- Max line length for body text: 65–75 characters.
- Label Caps used for eyebrow tags, nav links, category names, and small metadata.
- No generic system fonts. No Inter. No Times New Roman or Georgia.

---

## 4. Component Stylings

### Header (Shared)
- Sticky top header, height `80px`, background `Warm Ivory` at 85% opacity with `backdrop-blur-md`.
- Bottom border: 1px `Champagne Taupe` at 20% opacity.
- Left: serif wordmark "FAISHA" in Dark Cocoa, `font-serif text-2xl tracking-wider`.
- Center: hidden on mobile, desktop horizontal nav with uppercase `label-caps` links in Deep Mauve: **Beranda, Shop, Rituals, The Journey, Journal**.
- Right: icon-only Profile and Cart (profile left, cart right), no text CTAs.

### Footer (Shared)
- Background `Surface Cream`, text `Dark Cocoa`, generous padding (`py-16 px-8`).
- Top border: 1px `Champagne Taupe` at 20% opacity.
- 4-column layout on desktop: Shop, Sanctuary, Bantuan, Legal.
- Bottom row: brand wordmark + copyright.

### Buttons
- **Primary:** Solid `Deep Mauve` fill, `Warm Ivory` text, height `48px`, padding `px-6`, uppercase `label-caps` text. Hover: slight lift (`-translate-y-0.5`) and deeper shadow. Active: scale `0.98`.
- **Secondary:** Transparent with 1.5px `Champagne Taupe` border, `Dark Cocoa` text.
- **Ghost:** No border, `Deep Mauve` text, used for low-priority actions.
- All buttons: fully rounded (`rounded-full`) is optional for pills; default use `rounded-lg` (8px) for UI actions.

### Cards
- Background `Surface Cream` or white.
- Border: 1px `Champagne Taupe` at 20% opacity.
- Corner radius: `16px` for large containers, `8px` for small cards.
- Shadow: diffused, low-opacity, tinted to background (`rgba(91, 71, 80, 0.04)`).
- Generous internal padding (`p-6` to `p-8`).

### Inputs / Forms
- Height `48px`, white background, 1px `Champagne Taupe` border, `rounded-lg`.
- Label above input in `Label Lg`.
- Helper text below optional; error text below in `Error Earthy`.
- Focus: border transitions to `Deep Mauve`.

### Navigation Links (Desktop)
- Uppercase, 12px, tracking 0.06em, color `Deep Mauve`.
- Hover: opacity 70% or subtle underline.

---

## 5. Layout Principles

- **Container:** max-width `1200px`, centered, with `px-8` desktop gutters and `px-4` mobile gutters.
- **Grid:** 12-column fluid grid on desktop, 4-column on tablet, single-column below 768px.
- **Whitespace:** Major sections separated by `80px–120px` vertical padding. Let the design breathe.
- **Hero:** large left-aligned editorial copy paired with immersive photography on the right, or full-width cinematic image with overlaid text. Asymmetric layouts preferred.
- **Cards:** avoid generic 3-equal-column feature rows. Use 2-column zig-zag, asymmetric bento grids, or horizontal scroll where appropriate.
- **No overlapping elements:** every element occupies its own clean spatial zone.
- **Responsive:** single-column collapse below 768px. No horizontal scroll on mobile.

---

## 6. Motion & Interaction

- **Easing:** custom cubic-bezier `cubic-bezier(0.32, 0.72, 0, 1)` for reveals and hovers.
- **Entry animations:** elements fade up from `translate-y-8 opacity-0` to `translate-y-0 opacity-100` over 600–800ms as they enter viewport.
- **Hover:** buttons lift slightly; cards get a subtle shadow increase.
- **Focus:** visible focus rings in `Deep Mauve` for accessibility.
- **Reduced motion:** all motion respects `prefers-reduced-motion`.
- **Performance:** animate only `transform` and `opacity`. No layout-triggering animations.

---

## 7. Anti-Patterns (Banned)

- No `ITS FAISHA™`, no `™`, no `®`, no trademark symbols anywhere.
- No pure black (`#000000`).
- No neon/outer glow shadows.
- No purple/blue neon gradients.
- No emojis anywhere in UI.
- No generic system fonts (Inter, Roboto, Arial).
- No generic serif fonts (Times New Roman, Georgia, Garamond).
- No 3-column equal card layouts without asymmetry.
- No centered hero sections unless minimal/trust page.
- No filler UI text: "Scroll to explore", "Swipe down", bouncing chevrons.
- No fake data ("John Doe", "99.99%").
- No AI copywriting clichés: "Elevate", "Seamless", "Unleash", "Next-Gen".
- No overlapping text on images.
- No broken image links.

---

## 8. Photography & Imagery Direction

- **Style:** soft, luminous, dreamlike editorial photography. Warm backlighting, golden-hour light, diffused window light, creamy haze, shallow depth of field.
- **Subjects:** women in flowing ivory/beige clothing journaling, meditating, or connecting; luxury candles, reed diffusers, perfume bottles, essential oils; amethyst and rose quartz crystals; white daisies, baby's breath, delicate botanicals; cream linen, pale wood, translucent glass.
- **Mood:** calm, intimate, premium, spiritually suggestive but not overtly mystical.
- **Product still lifes:** polished and aspirational, framed like precious objects with flowers and crystals.
- **Line illustrations:** fine monochrome botanical/ritual icons (lotus, heart, leaf, star, bottle, calendar) used sparingly as decorative accents.

---

## 9. Group A Screen Specifications

Generate each screen as a **desktop (1440px)** page. Language: **Bahasa Indonesia**. Brand wordmark: **FAISHA** (no ITS, no ™).

### Shared chrome for every page
- Sticky frosted-glass header with FAISHA wordmark, desktop nav (Beranda, Shop, Rituals, The Journey, Journal), and icon-only profile/cart.
- Footer with 4 columns (Shop, Sanctuary, Bantuan, Legal) + brand/copyright row.

### A.01 Beranda Utama (Home Landing)
- **Route:** /
- **States to render:** guest (default), loading skeleton, reduced-motion.
- **Sections:** hero with left-aligned serif headline and single primary CTA; featured ritual/product row; The Journey teaser; Beautiful Soul Journal latest articles; community invitation; trust signals; closing CTA band.
- **Sample data:** user name "Nadia Prameswari" only in returning state; for guest state use generic welcome.
- **Notes:** one primary CTA per section. Hero poster fallback allowed.

### A.02 Beranda Pengguna Kembali (Returning User Home)
- **Route:** /
- **States to render:** authenticated, incomplete-assessment, saved-result, order-state.
- **Sections:** personalized welcome "Selamat datang kembali, Nadia"; continue assessment or My Journey CTA; saved result/archetype summary; recent order state; recommended ritual/products.
- **Notes:** login state replaces generic CTA with Continue/My Journey.

### A.03 The Journey of You
- **Route:** /the-journey
- **States to render:** default, expanded, reduced-motion.
- **Sections:** editorial hero with large serif headline and cinematic imagery; brand story narrative; Self-Alignment Pyramid preview; chapter/process diagram; invitation to assessment.
- **Notes:** use Board 14 / Visual B direction from references; asymmetric editorial split.

### A.04 Detail Self-Alignment Pyramid
- **Route:** /the-journey#pyramid
- **States to render:** collapsed, expanded, focus, selected.
- **Sections:** pyramid diagram (5 levels) on desktop collapsing to vertical stepper on mobile; explanatory cards for each level; CTA to start assessment.
- **Notes:** desktop pyramid becomes vertical stepper on small screens.

### A.05 Tentang FAISHA (About Brand)
- **Route:** /about
- **States to render:** default, returning-cta.
- **Sections:** hero with brand manifesto; origin story; values; founder teaser; trust/press strip; CTA to shop or assessment.
- **Notes:** wordmark is "FAISHA"; no trademark symbols.

### A.06 Kisah Founder (Founder Story)
- **Route:** /about/founder
- **States to render:** summary, expanded, media-error.
- **Sections:** founder portrait and quote; timeline; brand philosophy; expandable long-form story; media error fallback.
- **Notes:** portrait/quote/timeline require alt text.

### A.07 Hubungi & Dukungan (Contact & Support Landing)
- **Route:** /contact
- **States to render:** default, authenticated-prefill, loading.
- **Sections:** hero with support channels (WhatsApp, email, FAQ); quick topic shortcuts; response expectation; contact CTA.
- **Notes:** channel shortcuts, FAQ, response expectation.

### A.08 Form Kontak & Partnership
- **Route:** /contact/form
- **States to render:** default, conditional-fields, validation-error, submitting.
- **Sections:** topic selector (General, Order, Partnership); conditional fields; full form with name, email, order ID (only if topic=Order and authenticated), message; validation errors; submit button.
- **Notes:** Order support asks order ID only after authenticated/verified context.

### A.09 Konfirmasi Tiket Dukungan
- **Route:** /contact/success
- **States to render:** success, email-pending, recovery.
- **Sections:** success illustration/messaging; ticket/reference number; next steps; recovery path if email pending.
- **Notes:** display ticket/reference and next step.

### A.10 Pertanyaan Umum (FAQ)
- **Route:** /faq
- **States to render:** default, search, accordion-open, no-result.
- **Sections:** search bar; category tabs (Product, Shipping, Assessment, Account); accordion Q&A list; no-result state with recovery.
- **Notes:** separate product, shipping, assessment, account categories.

### A.11 Beautiful Soul Community Lite
- **Route:** /community
- **States to render:** visitor, returning-member, event-empty.
- **Sections:** community hero; upcoming events list; member benefits; join/Register CTA; event-empty state.
- **Notes:** R1 landing only; full internal feed remains future scope.

### A.12 Beautiful Soul Journal (Journal Landing)
- **Route:** /journal
- **States to render:** default, category-filtered, empty.
- **Sections:** journal hero; category filter (Ritual, Wellness, Story); article grid; empty state.
- **Notes:** public editorial content; clearly separate from private journal.

### A.13 Artikel Journal
- **Route:** /journal/[slug]
- **States to render:** default, long-form, related-content-empty.
- **Sections:** hero image; article title; author/date; long-form body with pull quote; related articles; empty related state.
- **Notes:** readable 65–75 character line length.

### A.14 Hasil Pencarian (Search Results)
- **Route:** /search
- **States to render:** default, loading, filters-applied, partial-result.
- **Sections:** search bar with query; filter chips; mixed results (products + content) grid; transparent active filters; loading skeleton.
- **Notes:** return relevant products and content with transparent filters.

### A.15 Pencarian Tanpa Hasil (Search No Results)
- **Route:** /search
- **States to render:** zero-result, typo-suggestion, category-recovery.
- **Sections:** empathetic messaging; typo suggestions; category shortcuts; popular products/articles.
- **Notes:** always provide recovery paths.

### A.16 Privasi, Consent & Preference
- **Route:** /privacy
- **States to render:** default, consent-accept, consent-reject, preference-saved.
- **Sections:** privacy overview; granular consent toggles; marketing preference; save confirmation; reject path.
- **Notes:** reject must be as easy as accept; no prechecked marketing.

### A.17 Syarat & Ketentuan
- **Route:** /terms
- **States to render:** default, updated-version.
- **Sections:** effective date/version; terms body in readable sections; acceptance CTA.
- **Notes:** version/effective date visible.

### A.18 Pengiriman, Retur & Refund
- **Route:** /shipping-returns
- **States to render:** default, policy-updated, unavailable-region.
- **Sections:** shipping options; return policy; refund timeline; unavailable-region notice.
- **Notes:** do not publish unsupported estimates.

---

## 10. Governance Note

This document is a **pilot adaptation** for Group A screen generation in a fresh Stitch project. It supersedes the master `DESIGN.md` brand voice only for this pilot: the brand is **FAISHA** without trademark. All other design tokens, accessibility requirements, privacy rules, and commerce truthfulness rules from the master `DESIGN.md` v0.9.1 remain in effect.
