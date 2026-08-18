# ITS FAISHA™ — Complete Frame Inventory Scope Matrix

**Version / Status:** v0.9.1 / MATERIALIZED SOURCE REGISTER  
**Tanggal:** 2026-08-18  
**Source:** `source/Complete Frame Inventory v1.0.xlsx`  
**Source SHA256:** `7d057e028a2c820eaa27da2749077d2a3e0acf143c100d6e0e2a64b503776001`

## Complete inventory

| Scope | Base screens | ID/EN × four breakpoints | Current package treatment |
|---|---:|---:|---|
| `R1/P0` | 69 | 552 | R1 build commitment |
| `R1/P0-CONDITIONAL` | 15 | 120 | Included in design; activation blocked by named dependency |
| `R1/LITE` | 4 | 32 | R1 Lite build commitment |
| `R1/EXTENDED` | 6 | 48 | Excluded from current build |
| `R1/P1` | 3 | 24 | Excluded from current build |
| `R1/P1-CONDITIONAL` | 2 | 16 | Excluded from current build |
| `FUTURE/REFERENCE` | 4 | 32 | Reference only |
| **Total** | **103** | **824** | **88 / 704 included; 15 / 120 excluded or reference** |

## Canonical files

- Complete 103-screen register: `design/base-screen-registry.json` and `design/base-screen-registry.csv`.
- Complete 824-frame planning register: `design/planned-frame-registry-all.json` and `.csv`.
- Current 88-screen / 704-frame R1 registry: `design/frame-registry.json` and `.csv`.
- Controlled 15-screen exclusion/reference register: `design/excluded-reference-screen-register.json` and `.md`.
- Exact source workbook and normalized derivative: `/source`.

## Conditional meaning

`R1/P0-CONDITIONAL` is included in the design package but cannot be activated until the row-specific dependency in `Gate` is closed. Product, Crystal, checkout, payment, shipping, privacy/legal and provider dependencies remain fail-safe blocked where applicable.

## Count control

The current count is a faithful materialization of the supplied Complete Frame Inventory v1.0. It does **not** resolve product-level conflicts that may require an inventory revision, including the approved 12-question assessment requirement versus seven question-layer rows in this inventory.
