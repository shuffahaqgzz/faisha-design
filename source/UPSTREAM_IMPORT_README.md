# Controlled Upstream Registry Import

The package references two exact controlled registries that were not available as local bytes in the current execution environment:

1. `FAISHA_Penpot_Frame_Inventory_v1.0.json`
   - File Library ID: `file_000000008f0481fda7ca58d653a4305a`
   - SHA256: `b84f486d8a90fdec461770dccc63ff72a973617fc927a09786c599a247efc401`

2. `FAISHA_Penpot_Component_Inventory_v1.0.json`
   - File Library ID: `file_00000000c41082118e14d73e915e0e3d`
   - Exact bytes must be obtained from the controlled source.

Do not reconstruct either registry manually. Place the frame registry under `source/upstream/` and run the materializer. The tool refuses an incorrect frame hash or an output other than 88 base screens / 704 frames.
