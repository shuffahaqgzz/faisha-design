# Controlled Source Registry Import

## Frame inventory

The exact user-supplied workbook is now included:

- `source/Complete Frame Inventory v1.0.xlsx`
- SHA256: `7d057e028a2c820eaa27da2749077d2a3e0acf143c100d6e0e2a64b503776001`
- Sheet/range: `Sheet1!A1:N104`
- Records: 103 base screens
- Planned frame variants: 824
- Current R1 build envelope: 88 base screens / 704 frames

Normalized, source-derived copies are included as JSON and CSV. They do not reinterpret or change source fields.

The deterministic materializer reads `source/complete-frame-inventory-v1.0.json` and refuses any result other than 103/824 master and 88/704 R1 counts.

## Component inventory

The exact `FAISHA_Penpot_Component_Inventory_v1.0.json` source bytes are **not included** in this package. The declared 171-component count remains a planning claim and `BLOCK-GC-DES-004` remains open. Do not reconstruct component records from memory or screenshots.
