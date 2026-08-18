# ITS FAISHA™ Gate C DESIGN Package v0.9

This archive contains the combined `DESIGN.md` engineering/governance contract, machine-readable registries, frontend stories, change-control draft, validation tools and the 27 exact visual reference PNG files.

## Current verdict

`NOT PASSED — FRONTEND NOT READY FOR DEVELOPMENT`

The package does not contain a native Penpot file because this environment has no Penpot canvas connection. All native Penpot file/page/frame/component/interaction UUIDs remain `PENDING_NATIVE_CREATION`.

## Start here

1. Read `DESIGN.md`.
2. Review `design/change-control/CR-GC-DESIGN-001.md`.
3. Approve/reject the source migration before creating the fresh Penpot file.
4. Obtain the exact upstream frame/component JSON bytes from the controlled File Library.
5. Run the materialization/import tools.
6. Create native Penpot objects and record their UUIDs.
7. Complete RTM, QA and approval evidence.

## Validation

```bash
python tools/validate_package.py
```

The package validator checks internal files, JSON syntax, visual-reference SHA values and required package structure. It does not claim native Penpot completion.
