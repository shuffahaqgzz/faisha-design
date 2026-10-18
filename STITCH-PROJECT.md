# ITS FAISHA™ — Stitch Project Handoff

> **Purpose of this document**: full context for any future session that revises,
> extends, or exports the Stitch implementation of the Faisha-Design system.
> Read this BEFORE doing any Stitch work. It contains every identifier, the
> working API recipe, all known API quirks, and the complete screen inventory.

**Status**: ⚠️ **103/103 base screens GENERATED, but only 38 are attached to the
project canvas.** The other 67 are "orphaned" (66 original + 1 new orphan from
Pilot-1 test, seq 020 `bf8c5ad467b14df3b551493a0846f5c6`): they exist as API
screen resources (`get_screen` returns full `htmlCode` + `screenshot`) but are
absent from `get_project.screenInstances`, so they are INVISIBLE in the Stitch
web UI and in `list_screens`. Pilot-1 attachment tested and failed (60-min
polling timeout, 0 attachment to `screenInstances`). `edit_screens` tested and
blocked by upstream persistence failure (returns `dom_operations` but `htmlCode`
remains unchanged; upstream issue `google-labs-code/stitch-sdk#361`). See §10.
**Latest verification**: 2026-08-26 — API still reachable; `get_project`
reports **71 `screenInstances`** (was 63), but UI screens on canvas remain
**38** (same seqs as 2026-08-24). The extra 8 instances are hidden/image/DESIGN.md
assets. All 104 generated screen resources are still accessible via `get_screen`.
**Last updated**: 2026-08-27 (session: Group A Pilot — new project, all MCP tools).

---

## 0. Group A Pilot — New Project (2026-08-27)

### Project Identifiers

| Item | Value |
|---|---|
| Stitch project ID | `133378226945263845` |
| Project resource | `projects/133378226945263845` |
| Project name | FAISHA — Group A — Public & Trust |
| Design system asset | `b50ffc5648f24bde8b081f7ad0c99cea` ("Restorative Tactile Minimalism") |
| DESIGN.md screen instance | `1992536477249269245` |
| Generation model | `GEMINI_3_1_PRO` |
| Device type | `DESKTOP` (1440px) |
| DESIGN.md source | `design/DESIGN-GroupA-FAISHA-compact.md` |

### Generation Results (18/18 attempted)

All 18 Group A screens were generated sequentially via `stitch_generate_screen_from_text` MCP tool with `GEMINI_3_1_PRO` and `DESKTOP` device type. No curl/script was used.

| # | Screen | Screen ID | Tool Result | Attached to Canvas |
|---|---|---|---|---|
| A.01 | Beranda Utama | `08f170a9c5a44762a38ae3f89cef9079` | Timeout, appeared after ~3 min | ✅ Yes |
| A.02 | Beranda Pengguna Kembali | `79fd2f666d804bc1a38d850a41bf6f0d` | Timeout, appeared after ~6 min | ✅ Yes |
| A.03 | The Journey of You | `0cda930f5eb242b2864c54f14546c7c2` | Timeout, appeared after ~3 min | ✅ Yes |
| A.04 | Piramida Self-Alignment | `7060f8afdff44d6d9dda9468db80cf0c` | Timeout, appeared after ~3 min | ✅ Yes |
| A.05 | Tentang FAISHA | `71f447fb4f574b2a960fd4ffa1e7aad3` | Timeout, appeared after ~3 min | ✅ Yes |
| A.06 | Kisah Founder | `5bb7a3f35273411a93c2aa97b54bcaee` | Tool returned COMPLETE | ❌ Orphaned |
| A.07 | Hubungi & Dukungan | — | Timeout 3×, never appeared | ❌ Not generated |
| A.08 | Form Kontak & Partnership | `06aee20eddd24ee3b1b079f109aa4114` | Tool returned COMPLETE | ❌ Orphaned |
| A.09 | Konfirmasi Tiket | — | Timeout, never appeared | ❌ Not generated |
| A.10 | Pertanyaan Umum | — | Timeout, never appeared | ❌ Not generated |
| A.11 | Beautiful Soul Community | — | Timeout, never appeared | ❌ Not generated |
| A.12 | Beautiful Soul Journal | — | Timeout, never appeared | ❌ Not generated |
| A.13 | Artikel Journal | — | Timeout, never appeared | ❌ Not generated |
| A.14 | Hasil Pencarian | — | Timeout, never appeared | ❌ Not generated |
| A.15 | Pencarian Tanpa Hasil | — | Timeout, never appeared | ❌ Not generated |
| A.16 | Privasi & Preferensi | `6356252a54604478adc402a03121e6f3` | Tool returned COMPLETE | ❌ Orphaned |
| A.17 | Syarat & Ketentuan | — | Timeout, never appeared | ❌ Not generated |
| A.18 | Pengiriman, Retur & Refund | — | Timeout, never appeared | ❌ Not generated |

### Summary

- **5/18 screens attached to canvas** (A.01–A.05)
- **3/18 screens generated COMPLETE but orphaned** (A.06, A.08, A.16) — accessible via `get_screen` but not in `screenInstances`
- **10/18 screens timed out and never appeared** in `list_screens` or `get_project` after 30+ minutes of polling

### Key Technical Findings

1. **MCP tool 120s timeout**: `stitch_generate_screen_from_text` has a 120-second timeout. When generation completes within 120s, the tool returns with full HTML+screenshot data. When it takes longer, the tool returns `MCP error -32001: Request timed out`.
2. **Timeout ≠ failure (sometimes)**: A.01–A.05 all timed out but eventually appeared in `list_screens` after 3–6 minutes. However, A.07–A.15, A.17–A.18 also timed out and **never appeared** even after 30+ minutes of polling.
3. **Tool success ≠ attachment**: A.06, A.08, A.16 were generated successfully (tool returned COMPLETE with full HTML+screenshot) but were **NOT automatically attached** to `screenInstances`. They are orphaned — accessible via `get_screen` but invisible in `list_screens` and `get_project.screenInstances`.
4. **Short prompts help**: Screens generated with short prompts (~25–30 words) were more likely to complete within the 120s timeout window (A.06, A.08, A.16 succeeded; A.07, A.09–A.15, A.17–A.18 timed out).
5. **No delete tool**: There is no `delete_screen` MCP tool. Screens cannot be removed via MCP once generated.
6. **`stitch_delete_project` exists** but is irreversible — use with caution.

### Docs & Skills Reference

- MCP reference: `docs-stitch-reference-summary.md` (extracted from https://stitch.withgoogle.com/docs/mcp/reference)
- Skills reference: https://stitch.withgoogle.com/docs/skills/reference
- Key docs guidance: "Avoid retrying even when you encounter connection errors. Connection errors don't necessarily mean failure, try using `get_screen` after a few minutes."

---

## 1. Project Identifiers (canonical) — Old Project

| Item | Value |
|---|---|
| Stitch project ID | `8726518110753796516` (use WITHOUT `projects/` prefix in tool args) |
| Project resource | `projects/8726518110753796516` |
| Project name | ITS FAISHA™ — R1 Design System |
| Design system asset | `4dcb075099a44549a53700ea2dc3c460` ("Soulful Sanctuary") |
| DESIGN.md screen instance | `projects/8726518110753796516/screens/17459662067230514776` |
| Generation model | `GEMINI_3_1_PRO` |
| Device type | `DESKTOP` (1440px) |
| Old project (deleted) | `7793905318668747055` — do not use |

Design tokens (from custom DESIGN.md uploaded to Stitch):
`#FAF3EE` warm cream bg · `#5B4750` deep mauve · `#BDA494` terracotta · `#47312E` dark cocoa
Typography: Playfair Display (headlines) + Plus Jakarta Sans (body).
Source file: `/tmp/opencode/faisha-stitch-design.md` (base64 upload source — ephemeral,
regenerate from `DESIGN.md` if lost).

## 2. Source of Truth (local repo)

| File | Role |
|---|---|
| `design/base-screen-registry.json` | 103 base screens, groups A–F, routes, states, notes — THE registry |
| `DESIGN.md` | master governance contract (v0.9.1, Gate C) |
| `design/design-token-status.json` | breakpoints (360/768/1024/1440), layout rules |
| `design/component-registry.json` | 171 components, 10 categories (NOT yet generated in Stitch) |
| `design/frontend-stories.md` | 30 grouped stories + acceptance criteria |
| `design/prototype-registry.json` | 8 flows (e.g. FAI-FLOW-R1-DISCOVER-ASSESS-001) |
| `reference/` | 27 visual reference PNGs (R01–R27) + contact sheet |

Brand rules: wordmark always **ITS FAISHA™** (never ®). Languages: ID primary, EN planned.
R1 build scope = 88 screens per registry `included_in_r1_build`; all 103 base screens were generated anyway.

## 3. Stitch MCP — Working Recipe

No OpenCode skill exposes Stitch — call it via raw JSON-RPC over curl:

```bash
ENDPOINT="https://stitch.googleapis.com/mcp"
KEY="${STITCH_API_KEY:?set STITCH_API_KEY}"   # key removed from the repository
curl -sS --max-time 900 -X POST "$ENDPOINT" \
  -H "Content-Type: application/json" -H "X-Goog-Api-Key: $KEY" \
  -d '{
    "jsonrpc":"2.0","id":1,"method":"tools/call",
    "params":{"name":"generate_screen_from_text","arguments":{
      "projectId":"8726518110753796516",
      "prompt":"<PROMPT>",
      "deviceType":"DESKTOP",
      "modelId":"GEMINI_3_1_PRO",
      "designSystem":"4dcb075099a44549a53700ea2dc3c460"
    }}}'
```

Available tools (from `tools/list`): `generate_screen_from_text`, `get_screen`,
`list_screens`, `list_projects`, `create_project`, `create_design_system`,
`get_project`, `edit_screen` (check `tools/list` again for exact arg schemas before
editing — see §6 for quirks).

Response structure (IMPORTANT — parse path):
`result.structuredContent.outputComponents[]` → component with `design` key →
`design.screens[]` → each screen has `title`, `name` (resource ID),
`screenMetadata.status` ("COMPLETE"), `screenshot.downloadUrl`, `htmlCode`.
A single generation may return MULTIPLE screens: the UI page plus auto-generated
image assets (their `title` is the image prompt text, not "ITS FAISHA…").

Helper scripts used (still in `/tmp/opencode/` if machine unchanged, else recreate):
`stitch-call.sh "<prompt>" <label>` — fires one generation, saves `resp-<label>.json`.

## 4. Known API Quirks (learned the hard way)

1. **Prompt length ceiling ≈ 1550 chars.** Prompts at 1561/1564 chars failed with
   generic `isError: "Request contains an invalid argument."` Keep prompts ≤ ~1500.
2. **Content-triggered "invalid argument"** also occurs under the ceiling — observed
   on: account-deletion wording ("DANGER ZONE", "Hapus Permanen"), masked email with
   asterisks (`n***a@email.com`), and one admin table spec. Fix: reword neutrally,
   retry once. All retries succeeded on first attempt.
3. **`generate_screen_from_text` warns "DO NOT RETRY"** — but a *transient*
   `"The service is currently unavailable."` error IS safe to retry once (proven).
4. **`list_screens` returns only what is ON THE CANVAS**, not every screen resource
   in the project. It is NOT truncated and NOT capped at 25 (it returns 61 here).
   Screens generated but never attached to the canvas are simply absent from it.
   To enumerate every screen resource, use the `name` IDs captured in generation
   responses (§5) with `get_screen`. To see what is actually VISIBLE in the web UI,
   use `get_project` → `screenInstances`. The two differ — see §10.
5. **`get_screen` occasionally returns empty `structuredContent`** on first read —
   transient; wait ~3s and retry. Screen data (`title`, `deviceType`, `htmlCode`,
   `screenshot.downloadUrl`) then returns fine.
6. Generations take **1–4 minutes each**. 5–6 parallel curl calls per batch worked
   reliably (25+ batches, no rate-limit hits). Each call = one `curl --max-time 900`.
7. Stitch **auto-generates image asset screens** (product photography etc.) inside
   the same response — ~30 total across the project. Filter them out by checking
   `title` starts with "ITS FAISHA" when counting UI screens.
8. Occasionally Stitch splits one prompt into 2 UI variants (happened once:
   forgot-password → "Lupa Kata Sandi" + "Tautan Terkirim"). Bonus, not an error.

## 5. Complete Screen Inventory

Mapping: registry `base_id` → Stitch title → screen resource ID
(project prefix `projects/8726518110753796516/screens/` omitted; all DESKTOP).

### Group A — Global, Public & Trust (18)

| FAI-SCR | Stitch title | Screen ID |
|---|---|---|
| 001 HOME/LANDING | Beranda Utama | `53a40b9717a94535a45ea3315e40a4d2` |
| 002 HOME/RETURNING | Beranda Pengguna Kembali | `617d361199134000983cb5ba64db9e99` |
| 003 JOURNEY/LANDING | The Journey of You | `09ed1463c80349c3b998f9432ea19cbd` |
| 004 JOURNEY/PYRAMID | Self-Alignment Pyramid | `5bdda33fe63e4ef08825772dc73a3978` |
| 005 ABOUT/BRAND | About Our Sanctuary | `e9903423c8c54e39bfd4965c7e6ce768` |
| 006 ABOUT/FOUNDER | The Founder Story | `4c4ca8e72110430296fb2ed2e910e3a9` |
| 007 SUPPORT/LANDING | Hubungi & Dukungan | `afb4148af1444d60b6fd975aada4300e` |
| 008 SUPPORT/FORM | Contact Form | `f150f692993c45b08e5ac624737a131e` |
| 009 SUPPORT/SUCCESS | Confirmation Success | `81b93ad7da7f4b2e9c06678f1e84930a` |
| 010 FAQ/LANDING | FAQ Sanctuary | `c6fde3242488456ca2423c624d03b10c` |
| 011 COMMUNITY/LITE | Beautiful Soul Community | `bfc6fb8cb7ad4efd933515024b6e07e6` |
| 012 JOURNAL/LANDING | Beautiful Soul Journal | `0c449f7d9b9e45b1a40edafd81a91051` |
| 013 JOURNAL/ARTICLE | The Quiet Power of Scented Rituals | `76019423951a473798d6c42b5b93cbf9` |
| 014 SEARCH/RESULTS | Search Results | `36b2fa4697f341cb9e7335d79126cd39` |
| 015 SEARCH/NORESULT | Search No Results | `707773acd6be471f8f1273d1e98fe4ef` |
| 016 LEGAL/PRIVACY | Privasi, Consent & Preferensi | `c0da906198a842cdb68afa013b9ad848` |
| 017 LEGAL/TERMS | Syarat & Ketentuan | `9be496af15974c1090fe3cdddc45da70` |
| 018 LEGAL/SHIPPING | Pengiriman, Retur & Refund | `fac2b66594cc4caba95769333a360884` |

### Group B — Commerce & Rituals (25)

| FAI-SCR | Stitch title | Screen ID |
|---|---|---|
| 019 SHOP/ALL | Semua Produk | `57a20863d54d4c0eb9d9a77a46b1115e` |
| 020 SHOP/FILTER | Filter & Urutkan | `aa66d4e2c6294d00a2772ba2fef03b4e` |
| 021 RITUAL/OVERVIEW | Semua Ritual | `2e140795fa3e44be83d8df8735a5de82` |
| 022 RITUAL/MORNING | Morning Ritual | `d2884ae4593e45d9992d4961684f5810` |
| 023 RITUAL/FOCUS | Focus Ritual Sanctuary | `a04be9a34fd54db188837c8a058ab631` |
| 024 RITUAL/HOME | Home Ritual Sanctuary | `a1a5dbe95be04904bad11553b4feff8a` |
| 025 RITUAL/SLEEP | Sleep Ritual Sanctuary | `13f7cb7da6c04bc590038311946500d3` |
| 026 RITUAL/SOUL | Soul Ritual Sanctuary | `cfe8d124c2294fe6abfa44fd92f502fa` |
| 027 SIGNATURE/COLLECTION | Davina Signature Collection | `37f9c5229c834e7e85aa3149bc751299` |
| 028 PDP/SIMPLE | Calm Morning Candle Detail | `2e1a7024c4694fb39cf224b25c3d15e2` |
| 029 PDP/VARIANT | Serenity Reed Diffuser Detail | `f3fa5b4e29e142d3ac978244a30aacc1` |
| 030 PDP/RECOMMENDED | Recommended: Cashmere Embrace Candle | `188cd1972b354981aef1baecc28dd95e` |
| 031 PDP/PREORDER | Moonlight Serenity Candle (Pre-Order) | `6286afa3bdfe405fb330e69d8b5039ab` |
| 032 PDP/OUTOFSTOCK | Amber Glow Candle (Stok Habis) | `b453a244fd674764ba56501f4e3db17d` |
| 033 BUNDLE/COMPOSER | Penyusun Ritual Set | `2cd16d67a3514bfcb915c27e268f86d4` |
| 034 CART/DEFAULT | Keranjang Belanjamu | `cdb8baf2783f461089902af138838ec5` |
| 035 CART/EMPTY | Keranjang Kosong | `14f6374135874e10810596d1d01d3b24` |
| 036 CHECKOUT/SHIPPING | Checkout - Kontak & Pengiriman | `db8212f7da6b40fea04780d738fbbb72` |
| 037 CHECKOUT/PAYMENT | Checkout - Pembayaran | `20b22615fa604fb5909c8b11406a91da` |
| 038 CHECKOUT/REVIEW | Checkout - Tinjau Pesanan | `aec684e9d09e464e93b77b4a73b5ef31` |
| 039 PAYMENT/PROCESSING | Pembayaran Diproses | `85aef821620d46cebe3653b7fb0e6fd4` |
| 040 PAYMENT/FAILURE | Pembayaran Belum Berhasil | `d7dcb22061de4935ae996e216ef924eb` |
| 041 ORDER/THANKYOU | Terima Kasih, Beautiful Soul | `c2c896c738f340879fd3565f078c0ee6` |
| 042 ORDER/TRACKING | Lacak Pesanan FAI-2026-030841 | `f200b56a05724351bccc0f97622da86c` |
| 043 ORDER/NEXTRITUAL | Ritual Setelah Pembelian | `a4d9e83571dd4ee69515a122e93f9858` |

### Group C — Assessment & Result (21)

| FAI-SCR | Stitch title | Screen ID |
|---|---|---|
| 044 ASSESS/LANDING | Personal Fragrance Analysis | `b63ea4499a834253880cda6c9aa72b7d` |
| 045 ASSESS/HOWITWORKS | Cara Kerja Assessment | `3971608dd0654c139071a7ac6b2279f2` |
| 046 ASSESS/RESUME | Lanjutkan Assessment | `2163f4092c354f788c99d751bce26c28` |
| 047 ASSESS/Q1 | Pertanyaan 1 - Identitas | `03303b0f17804004a93802e617cb5b07` |
| 048 ASSESS/Q2 | Assessment - Emosi | `5238faa23ccf4afea06f629ac19c271d` |
| 049 ASSESS/Q3 | Assessment - Pola Pikir | `f67d44790df949749799d55cc9c8ef80` |
| 050 ASSESS/Q4 | Pertanyaan 4 - Energi | `9df5060656fe41a28c4703e8e92061b7` |
| 051 ASSESS/Q5 | Pertanyaan 5 - Perilaku | `ef8f5c6b922048008687002da73c7fb5` |
| 052 ASSESS/Q6 | Pertanyaan 6 - Kebutuhan | `c4f1e574422749249b7a884e2bf76487` |
| 053 ASSESS/Q7 | Pertanyaan 7 - Visi | `acf9517c96344a8aac03105fad25415b` |
| 054 ASSESS/PROCESSING | Memproses Profil Aromamu | `0e126e8a55e846e0b8368f32968d0b02` |
| 055 RESULT/SHORT | Hasil Singkat: THE NURTURER | `3f4975af885e4472a6023444cb445ebd` |
| 056 RESULT/SAVE | Simpan Hasil Analisis Aromamu | `a3a6f7d127eb4e13a4b9355ae7679bdd` |
| 057 RESULT/SUMMARY | Ringkasan Hasil Lengkap | `7cc4bb4698dc459a9e57d245f1795475` |
| 058 RESULT/ARCHETYPE | Detail Aroma Archetype: THE NURTURER | `ee141d234cab4646b9320d0b0c29d5ee` |
| 059 RESULT/SCENTPROFILE | Personal Scent Profile: THE NURTURER | `c106b7c56a204546b62ce602c3d24555` |
| 060 RESULT/CRYSTAL | Crystal Trinity Results | `782e2e38ec7b464fa986f415ca995efb` |
| 061 RESULT/RITUAL | Personal Ritual Result - The Nurturer | `7e38d30051d54dd7a99d64848bf75eed` |
| 062 RESULT/PRODUCT | Rekomendasi Produk: THE NURTURER | `2fab765e480e4a0fa67db968e1d887dc` |
| 063 RESULT/WHY | Mengapa Ini Direkomendasikan | `06f640f65c8a44999c2fd576271542d5` |
| 064 RESULT/SHARE | Pratinjau Bagikan Hasil | `91e1b4a738c54735a61968bc495f0dfc` |

### Group D — Identity & Dashboard (26 + 1 bonus)

| FAI-SCR | Stitch title | Screen ID |
|---|---|---|
| 065 AUTH/LOGIN | Masuk | `ddd5861461e84a9f81a1df42e5c35e73` |
| 066 AUTH/REGISTER | Daftar Akun | `b3d0480628f6495382b624054f8447f6` |
| 067 AUTH/FORGOT | Lupa Kata Sandi | `72c176eb9fb64c97a4a4522a8d7e7be0` |
| 067 bonus | Tautan Terkirim (Stitch split variant) | `00704317a8ce40a68633ea12419b70fb` |
| 068 AUTH/RESET | Atur Ulang Kata Sandi | `bbe5586d7dd2450586a668c3d8fdc827` |
| 069 AUTH/VERIFY | Verifikasi Email | `536556abf2dc4f1b8c20be385d9fdc26` |
| 070 AUTH/MERGE | Gabungkan Akun | `476b2e7de5d2401fb1c1922e65d79387` |
| 071 DASH/HOME | My Journey Dashboard | `2c1725b450a04d47a8f729733334072b` |
| 072 DASH/RESULT | Hasil Saya | `42df2d38168645618476d51e7144339b` |
| 073 DASH/RITUAL | Ritual Saya Dashboard | `7a1016323f4c4067bb9a520acecb3700` |
| 074 ACCOUNT/ORDERS | Pesanan Saya | `771fedf1266a406ca94dc37a0d663292` |
| 075 ACCOUNT/ORDERDETAIL | Detail Pesanan | `947e12f1f0a74c2289ce9e7e6b8c64c2` |
| 076 REWARDS/LEDGER | Ledger Soul Petals | `802a6aa33c7b437f8b5c9937eadea8cb` |
| 077 REWARDS/STORY | Beautiful Soul Rewards | `6c06d9145bb24edba4469814b716300e` |
| 078 ACCOUNT/WISHLIST | Wishlist-ku | `9eb2ba316bc64966a3ab65f290d1fe43` |
| 079 ACCOUNT/PROFILE | Profil & Alamat | `b536d4b440b64403b2cf4179d34c0bc1` |
| 080 ACCOUNT/NOTIFICATIONS | Preferensi Notifikasi | `7a2dbc90f3714a71af3e412bf1ecdb2d` |
| 081 ACCOUNT/PRIVACY | Privasi & Data | `f490d78f6c25472a888aff50caac568c` |
| 082 ACCOUNT/SECURITY | Keamanan & Perangkat | `6f4ae063b5b341dc9848b784be3766f3` |
| 083 COMMUNITY/MEMBERHOME | Beranda Komunitas | `b857108291d342a2a0068850aad78c1c` |
| 084 COMMUNITY/EVENT | Detail Event: Melepas dengan Kelembutan | `61090231bba141b8bb3025a5bbb87de2` |
| 085 COMMUNITY/REGISTER | Daftar Community | `31afa14a016449e789e48586b4a0c74e` |
| 086 ACADEMY/LANDING | Kursus Gratis Beautiful Soul | `4bc4d3f047fe4e0b8214ae751dd076ad` |
| 087 ACADEMY/MODULE | Detail Modul Kursus | `91368980159d4c368aa25e95d60ec283` |
| 088 JOURNAL/PRIVATEHOME | Jurnal Pribadi - Beranda | `57c3105579144eaf8cf61cccc3e96fd3` |
| 089 JOURNAL/EDITOR | Tulis Refleksi Jurnal | `2e568096ee854fe49b97f1578419ac82` |
| 090 JOURNAL/HISTORY | Riwayat & Insight Jurnal | `f90b16ddfe7c453db9ecea6e5e209520` |

### Group E — Admin (4)

| FAI-SCR | Stitch title | Screen ID |
|---|---|---|
| 091 ADMIN/RESULTLIST | Admin: Daftar Hasil Assessment | `09df335c86d44b02b1eb03a5e9e25666` |
| 092 ADMIN/RESULTDETAIL | Admin: Detail Hasil Assessment FAI-RES-8841 | `8075208a6c9c42379d419603a52fc6bd` |
| 093 ADMIN/ORDERLIST | Admin: Daftar Pesanan | `5044e47777564a3a9e08fc0f9c58a36e` |
| 094 ADMIN/ORDERDETAIL | Admin - Detail Pesanan & Unlock | `5731b9463d1746c2bb758ce0305c26fe` |

### Group F — System States (9)

| FAI-SCR | Stitch title | Screen ID |
|---|---|---|
| 095 STATE/LOADING | Library Loading & Skeleton | `1bbbfe811ff74978ba2842b5c454f210` |
| 096 STATE/EMPTY | Empty States Library | `5526c417a4cf49d7ab30f729ded94f60` |
| 097 STATE/ERROR | Error & Recovery | `cd26622e3aee4712a862602184a03104` |
| 098 STATE/SUCCESS | Library Success State | `d7907e98de01481a87661803c69ebfca` |
| 099 STATE/LOCKED | Library Locked & Gated | `7255b4895f96415da55fea289a216e89` |
| 100 STATE/CONSENT | Library Consent State | `7ea93944067141498e0b4be985b591d9` |
| 101 UTILITY/MODALDRAWER | Library Modal, Drawer & Bottom Sheet | `109ee5b410f44f5d91d201f0ae6bc08d` |
| 102 SYSTEM/NOTFOUND | Library 404 & Route Recovery | `5492b38bb2bf4f7484db1c2830d77056` |
| 103 SYSTEM/OFFLINE | Library Offline & Maintenance | `5b9488b7cf6244c5be2e7a93d6a42787` |

## 6. Governance Rules Embedded in Prompts

When revising screens, preserve these registry-mandated behaviors (they were
deliberately baked into each prompt — do not regress them):

- **Privacy**: no raw sensitive answers in admin lists; masked emails; raw answers
  behind owner-approval; journal private by default, NO AI processing of raw text
  (insights from metadata only); share defaults to archetype + approved descriptors.
- **Commerce truthfulness**: out-of-stock never shown as ready; pre-order timeline
  acknowledgement gates CTA; totals reconcile cart→checkout→review; duplicate-payment
  protection; marketing opt-in always separate from transactional consent.
- **Non-diagnostic language**: archetype/crystal content is symbolic, disclaimers
  present; sleep ritual uses non-medical language.
- **No dark patterns**: consent reject as prominent as accept; withdraw one-click;
  locked states explain requirements without shaming; every empty/error/404 state
  has a recovery path (no dead ends); user input preserved on errors.
- **Rewards**: Soul Petals R1 = ledger only (no redemption/value/tier); rewards
  overview page is future-reference with disabled CTA.
- **Admin**: manual unlock/refund requires actor + reason + timestamp; full audit log.
- **Accessibility**: skeletons match content shape, reduced-motion behavior,
  ESC closes overlays + focus returns, screen-reader announcements documented.

## 7. Prompt Anatomy (for revisions / new screens)

Every generation prompt followed this structure (keep it):

```
Design a desktop (1440px) page for ITS FAISHA(TM), an Indonesian premium wellness
& self-care ritual brand. Aesthetic: Soulful Sanctuary - warm, calm, editorial,
premium. Language: Bahasa Indonesia for all UI copy. Brand wordmark: ITS FAISHA(TM).
[layout chrome: storefront header/footer | dashboard sidebar | admin console |
assessment minimal | design-system library grid]
Page: '<title>' at route <route>. <sections, content, REALISTIC sample data in ID:
names (Nadia Prameswari), prices (Rp 189.000), order IDs (FAI-2026-030841)>.
<explicit STATES to render: selected, error, disabled, locked, empty, loading...>
<registry notes as rules: "note: ...">
```

Consistent sample data used across screens (keep for continuity in revisions):
customer `Nadia Prameswari`, `nadia@email.com`, order `FAI-2026-030841` (Rp 685.600,
BCA VA, JNE 882910034551), archetype `THE NURTURER`, products (Calm Morning Candle
Rp 189.000, Lavender Dream Pillow Mist Rp 149.000, Gratitude Journal Rp 149.000,
Cashmere Embrace Candle Rp 219.000), admin `Rani - Support Lead`, result `FAI-RES-8841`.

### Canonical Navigation & Footer (SPEC-NAV Tokens)

Use these exact tokens when generating or revising any storefront screen that
includes the shared header/footer chrome:

```
Header: <header class="sticky top-0 z-50 bg-[#FAF3EE]/85 backdrop-blur-md border-b border-[#BDA494]/20 h-20 px-8 flex items-center justify-between">
Wordmark KIRI: <span class="font-serif text-2xl tracking-wider text-[#47312E]">ITS FAISHA™</span>
Nav TENGAH: <nav class="hidden md:flex gap-8 uppercase text-xs tracking-widest text-[#5B4750]"> link urut: Beranda, Shop, Rituals, The Journey, Journal
KANAN: <div class="flex items-center gap-4"> [icon Profile] [icon Cart] — profile KIRI, cart KANAN (OD-2). TANPA tombol teks Shop Now/Begin Assessment (OD-1).
CTA primer: class="h-12 bg-[#5B4750] text-[#FAF3EE] px-6 font-medium text-sm flex items-center justify-center" — tidak ada CTA tanpa background.
Footer: <footer class="bg-[#F7F1EE] text-[#47312E] py-16 px-8 border-t border-[#BDA494]/20"> 4 kolom (Shop, Sanctuary, Bantuan, Legal) + baris brand & copyright.
```

## 8. Remaining Work / Next-Session Options

- [ ] **CANVAS GAP (blocker)** — 66 of 104 screens are orphaned (§10). The
      `screenInstances` count has grown from 63 to 71, but UI screens on canvas
      remain 38 (same set as 2026-08-24). No MCP tool attaches an existing screen
      to the canvas. Requires regeneration or a Stitch-side fix. Do this before
      any responsive/EN work.
- [ ] **Mobile variants** — 360px per screen (registry defines 8 frames per screen
      across breakpoints; only 1440px exists). Reuse same prompts with
      `deviceType: "MOBILE"` (check enum via tools/list first).
- [ ] **EN language variants** — all screens currently Bahasa Indonesia.
- [ ] **Component library** — 171 components in `design/component-registry.json`
      not yet generated as Stitch components.
- [x] **Revisions** — tool is `edit_screens` (plural; args `projectId`,
      `selectedScreenIds[]`, `prompt`, optional `deviceType`/`modelId`). VERIFIED
      WORKING, and it works on orphaned screens too (edit persists in `htmlCode`),
      but it does NOT attach the screen to the canvas.
- [x] **Export** — done. `/tmp/opencode/faisha-gallery/` holds all 104 screens as
      HTML + PNG with a browsable `index.html` and `review-103.csv`.
- [ ] **Prototype flows** — 8 flows in `design/prototype-registry.json` could be
      wired in Stitch if the tool supports it (unexplored).

## 9. Session History (for archaeology)

- Phase 0: tested MCP via curl; old project `7793905318668747055` deleted (user-confirmed).
- Phase 1–3: new project + custom DESIGN.md uploaded + design system created.
- Group A: 18 screens (2026-08-24, pre-compaction session).
- Group B: 25, C: 21, D: 26+1, E: 4, F: 9 (this session chain).
- Failures encountered & fixed: scr014 parse-bug scare (A), scr038 transient
  unavailable (B), scr059/060 prompt-length ceiling (C), scr081 deletion-wording
  content trigger (D), scr091 masked-email content trigger (E). All resolved with
  ONE retry each. Zero unresolved failures.

## 10. CANVAS GAP — Orphaned Screens (verified 2026-08-26)

### The finding

A screen can exist as an API resource yet NOT be attached to the project canvas.
Only canvas-attached screens are visible in the Stitch web UI. This project has:

| | Count |
|---|---|
| Screen resources reachable via `get_screen` (all have real `htmlCode` + `screenshot`) | 104 |
| UI screens attached to the canvas (visible in `list_screens` and web UI) | **38** |
| Hidden/extra `screenInstances` (3 hidden UI/test screens + design-system/image/DESIGN.md entries) | **33** |
| Total `screenInstances` reported by `get_project` | **71** (was 63 on 2026-08-24) |
| **Orphaned** (exist as resources, invisible in web UI and `list_screens`) | **66** (51 are R1-build screens) |

Canvas now holds 71 `screenInstances` total: 38 visible UI screens, 3 hidden
UI/admin/test screens, and 30 non-UI asset/system entries (27 image assets +
1 DESIGN.md + ~2 design-system-level instances).

### How to check (authoritative commands)

```bash
# what EXISTS as a resource   -> per ID from §5
get_screen  name=projects/8726518110753796516/screens/{id}
# what is VISIBLE on canvas   -> the only source of truth for the web UI
get_project name=projects/8726518110753796516   # → structuredContent.screenInstances[].id
```

`list_screens` agrees with the canvas (38 UI), so it was never "truncated" —
the earlier §4 note claiming a 25-result cap was wrong and has been corrected.

### Which screens are on the canvas

Group A is 18/18 complete. Everything after it is mostly orphaned:

| Group | Planned | Generated | On canvas | Orphaned | In R1 build |
|---|---|---|---|---|---|
| A — Global, Public & Trust | 18 | 18 | 18 | 0 | 18 |
| B — Commerce & Rituals | 25 | 25 | 5 | 20 | 21 |
| C — Assessment & Result | 21 | 21 | 5 | 16 | 20 |
| D — Identity & Dashboard (26 + 1 bonus) | 27 | 27 | 6 | 21 | 16 |
| E — Admin | 4 | 4 | 2 | 2 | 4 |
| F — System States | 9 | 9 | 2 | 7 | 9 |
| **Total** | **103 + 1 bonus** | **104** | **38** | **66** | **88** |

Canvas seqs (unchanged since 2026-08-24): 1–19, 29, 31, 38, 43, 46, 53, 59, 61, 62, 65, 71, 80, 81, 82, 90, 91, 92, 96, 100.
Pattern: Group A (generated in the earlier, pre-compaction session) attached
correctly; the later batched sessions mostly did not. Root cause is Stitch-side,
not a prompt problem — the generation responses all reported `status: COMPLETE`.

### Attach attempts — ALL FAILED (do not repeat these)

There is **no MCP tool that attaches an existing screen to the canvas.** Tested
against orphan `aa66d4e2c6294d00a2772ba2fef03b4e` (020 SHOP/FILTER):

| Attempt | Result |
|---|---|
| `edit_screens` (prompt: add Beranda nav item) | Edit SUCCEEDED and persisted in `htmlCode` (`>Beranda<` present, DOM op `prepend_child` logged). Canvas unchanged: 63 → 63. |
| `apply_design_system` with `selectedScreenInstances=[{id: <orphanId>, sourceScreen: ...}]` | Returned a NEW screen `711400f7c5e14c2abed57d68ec388a48`. That new screen is ALSO not on the canvas. 63 → 63. |
| `generate_screen_from_text` (fresh screen, "Tes Kanvas") | Created `b2d9c389fd944c719f3e58c0a6cab6c3`, `status: COMPLETE`. NOT on canvas, NOT in `list_screens`. 63 → 63. |

The third result is the important one: **new generations no longer land on the
canvas either.** So regeneration is NOT a workaround in the current state — the
canvas appears frozen (last real growth 2026-08-24T15:06Z; later writes bump
`updateTime` without adding instances). Untested options: Stitch web UI manual
add, or a support/quota issue on canvas size (canvas bottom is already y≈88381).

Note `apply_design_system`/`create_design_system_from_design_md` take a
**screen INSTANCE id**, not a source screen id — for orphans no instance id
exists, which is why they cannot target them properly.

### Orphaned screens — full list

| FAI-SCR | Title | Scope | In R1 build |
|---|---|---|---|
| 020 SHOP/FILTER | Filter & Urutkan | R1/P0 | yes |
| 021 RITUAL/OVERVIEW | Semua Ritual | R1/P0 | yes |
| 022 RITUAL/MORNING | Morning Ritual | R1/P0 | yes |
| 023 RITUAL/FOCUS | Focus Ritual Sanctuary | R1/P0-CONDITIONAL | yes |
| 024 RITUAL/HOME | Home Ritual Sanctuary | R1/EXTENDED | no |
| 025 RITUAL/SLEEP | Sleep Ritual Sanctuary | R1/EXTENDED | no |
| 026 RITUAL/SOUL | Soul Ritual Sanctuary | R1/EXTENDED | no |
| 027 SIGNATURE/COLLECTION | Davina Signature Collection | R1/P0 | yes |
| 028 PDP/SIMPLE | Calm Morning Candle Detail | R1/P0-CONDITIONAL | yes |
| 030 PDP/RECOMMENDED | Recommended: Cashmere Embrace Candle | R1/P0-CONDITIONAL | yes |
| 032 PDP/OUTOFSTOCK | Amber Glow Candle (Stok Habis) | R1/P0 | yes |
| 033 BUNDLE/COMPOSER | Penyusun Ritual Set | R1/EXTENDED | no |
| 034 CART/DEFAULT | Keranjang Belanjamu | R1/P0-CONDITIONAL | yes |
| 035 CART/EMPTY | Keranjang Kosong | R1/P0 | yes |
| 036 CHECKOUT/SHIPPING | Checkout - Kontak & Pengiriman | R1/P0-CONDITIONAL | yes |
| 037 CHECKOUT/PAYMENT | Checkout - Pembayaran | R1/P0-CONDITIONAL | yes |
| 039 PAYMENT/PROCESSING | Pembayaran Diproses | R1/P0-CONDITIONAL | yes |
| 040 PAYMENT/FAILURE | Pembayaran Belum Berhasil | R1/P0-CONDITIONAL | yes |
| 041 ORDER/THANKYOU | Terima Kasih, Beautiful Soul | R1/P0-CONDITIONAL | yes |
| 042 ORDER/TRACKING | Lacak Pesanan FAI-2026-030841 | R1/P0-CONDITIONAL | yes |
| 044 ASSESS/LANDING | Personal Fragrance Analysis | R1/P0 | yes |
| 045 ASSESS/HOWITWORKS | Cara Kerja Assessment | R1/P0 | yes |
| 047 ASSESS/Q1 | Pertanyaan 1 - Identitas | R1/P0 | yes |
| 048 ASSESS/Q2 | Assessment - Emosi | R1/P0 | yes |
| 049 ASSESS/Q3 | Assessment - Pola Pikir | R1/P0 | yes |
| 050 ASSESS/Q4 | Pertanyaan 4 - Energi | R1/P0 | yes |
| 051 ASSESS/Q5 | Pertanyaan 5 - Perilaku | R1/P0 | yes |
| 052 ASSESS/Q6 | Pertanyaan 6 - Kebutuhan | R1/P0 | yes |
| 054 ASSESS/PROCESSING | Memproses Profil Aromamu | R1/P0 | yes |
| 055 RESULT/SHORT | Hasil Singkat: THE NURTURER | R1/P0 | yes |
| 056 RESULT/SAVE | Simpan Hasil Analisis Aromamu | R1/P0 | yes |
| 057 RESULT/SUMMARY | Ringkasan Hasil Lengkap | R1/P0 | yes |
| 058 RESULT/ARCHETYPE | Detail Aroma Archetype: THE NURTURER | R1/P0 | yes |
| 060 RESULT/CRYSTAL | Crystal Trinity Results | R1/P0 | yes |
| 063 RESULT/WHY | Mengapa Ini Direkomendasikan | R1/P0 | yes |
| 064 RESULT/SHARE | Pratinjau Bagikan Hasil | R1/EXTENDED | no |
| 066 AUTH/REGISTER | Daftar Akun | R1/P0 | yes |
| 067 AUTH/FORGOT | Lupa Kata Sandi | R1/P0 | yes |
| 067 bonus | Tautan Terkirim (Stitch split variant) | R1/P0 | yes |
| 068 AUTH/RESET | Atur Ulang Kata Sandi | R1/P0 | yes |
| 069 AUTH/VERIFY | Verifikasi Email | R1/P0 | yes |
| 070 AUTH/MERGE | Gabungkan Akun | R1/P0 | yes |
| 072 DASH/RESULT | Hasil Saya | R1/P0 | yes |
| 073 DASH/RITUAL | Ritual Saya Dashboard | R1/P0 | yes |
| 074 ACCOUNT/ORDERS | Pesanan Saya | R1/P0 | yes |
| 075 ACCOUNT/ORDERDETAIL | Detail Pesanan | R1/P0 | yes |
| 076 REWARDS/LEDGER | Ledger Soul Petals | R1/EXTENDED | no |
| 077 REWARDS/STORY | Beautiful Soul Rewards | FUTURE/REFERENCE | no |
| 078 ACCOUNT/WISHLIST | Wishlist-ku | R1/P1 | no |
| 079 ACCOUNT/PROFILE | Profil & Alamat | R1/P0 | yes |
| 083 COMMUNITY/MEMBERHOME | Beranda Komunitas | FUTURE/REFERENCE | no |
| 084 COMMUNITY/EVENT | Detail Event: Melepas dengan Kelembutan | R1/P1 | no |
| 085 COMMUNITY/REGISTER | Daftar Community | R1/LITE | yes |
| 086 ACADEMY/LANDING | Kursus Gratis Beautiful Soul | R1/P1 | no |
| 087 ACADEMY/MODULE | Detail Modul Kursus | FUTURE/REFERENCE | no |
| 088 JOURNAL/PRIVATEHOME | Jurnal Pribadi - Beranda | R1/P1-CONDITIONAL | no |
| 089 JOURNAL/EDITOR | Tulis Refleksi Jurnal | R1/P1-CONDITIONAL | no |
| 093 ADMIN/ORDERLIST | Admin: Daftar Pesanan | R1/P0 | yes |
| 094 ADMIN/ORDERDETAIL | Admin - Detail Pesanan & Unlock | R1/P0 | yes |
| 095 STATE/LOADING | Library Loading & Skeleton | R1/P0 | yes |
| 097 STATE/ERROR | Error & Recovery | R1/P0 | yes |
| 098 STATE/SUCCESS | Library Success State | R1/P0 | yes |
| 099 STATE/LOCKED | Library Locked & Gated | R1/P0 | yes |
| 101 UTILITY/MODALDRAWER | Library Modal, Drawer & Bottom Sheet | R1/P0 | yes |
| 102 SYSTEM/NOTFOUND | Library 404 & Route Recovery | R1/P0 | yes |
| 103 SYSTEM/OFFLINE | Library Offline & Maintenance | R1/P0 | yes |

### Empirical Attachment Test (2026-08-25)

Two tests were run to verify canvas attachment and edit persistence:

**Pilot-1 attachment test.** Generated seq 020 `bf8c5ad467b14df3b551493a0846f5c6`
(`COMPLETE`). Polled `get_project` for 60 minutes (>100 polls, log at
`/tmp/opencode/qa/attach-latency.log`). Result: 0 match in `screenInstances`.
Canvas stayed at 64 instances (38 UI screens). The new screen exists as a
resource (`get_screen` returns full `htmlCode`) but was never attached to the
canvas, confirming the orphan problem is not limited to the original batch.

**Edit persistence test.** Called `edit_screens` on seq 001–006 with the SPEC-NAV
prompt. Result: API returned `dom_operations` successfully (e.g. `prepend_child`),
but subsequent `get_screen` reads returned unchanged `htmlCode` and identical
SHA256 hashes. This matches upstream issue `google-labs-code/stitch-sdk#361`:
`edit_screens` acknowledges the edit but does not persist it. The edit tool is
effectively non-functional until the upstream fix lands.

### Interim mitigation (done)

All 104 screens exported locally for review, so the team is not blocked:

```
/tmp/opencode/faisha-gallery/
├── index.html          browsable gallery, grouped A–F, filter "Orphaned only",
│                       each card shows canvas status + the team's review notes
├── review-103.csv      seq, title, screen ID, on_canvas, scope, asset paths, team notes
├── html/  (104 files)  full HTML per screen
└── png/   (104 files)  screenshot per screen
```

Screenshot `downloadUrl`s are signed Google URLs and may expire — the local PNG
copies are the durable artifact.
