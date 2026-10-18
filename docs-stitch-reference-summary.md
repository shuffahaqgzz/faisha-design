# Stitch MCP & Skills Reference — Summary

Extracted from:
- https://stitch.withgoogle.com/docs/mcp/reference
- https://stitch.withgoogle.com/docs/skills/reference/

## Stitch MCP Tools (14 tools)

| # | Tool | Category | Read-Only |
|---|------|----------|-----------|
| 1 | `create_project` | Project Management | false |
| 2 | `get_project` | Project Management | true |
| 3 | `list_projects` | Project Management | true |
| 4 | `list_screens` | Screen Management | true |
| 5 | `get_screen` | Screen Management | true |
| 6 | `generate_screen_from_text` | AI Generation | false |
| 7 | `edit_screens` | AI Generation | false |
| 8 | `generate_variants` | AI Generation | false |
| 9 | `create_design_system` | Design Systems | false |
| 10 | `update_design_system` | Design Systems | false |
| 11 | `list_design_systems` | Design Systems | true |
| 12 | `apply_design_system` | Design Systems | false |
| 13 | `upload_design_md` | Design Systems | false |
| 14 | `create_design_system_from_design_md` | Design Systems | false |

**Important: There is NO `delete_screen` tool in the Stitch MCP reference.**

## Key Tool Behaviors

- `generate_screen_from_text`, `edit_screens`, `generate_variants` normally take **a few minutes**.
- **Avoid retrying on connection errors.** Connection errors do not necessarily mean failure; use `get_screen` after a few minutes.
- `generate_screen_from_text` is `destructiveHint: true` and `idempotentHint: false` — each call creates a new screen; retrying on timeout can create duplicates.
- `GEMINI_3_PRO` is deprecated; use `GEMINI_3_1_PRO` or `GEMINI_3_FLASH`.

## `generate_screen_from_text` Input

```json
{
  "projectId": "string",
  "prompt": "string",
  "deviceType": "DEVICE_TYPE_UNSPECIFIED | MOBILE | DESKTOP | TABLET | AGNOSTIC",
  "modelId": "MODEL_ID_UNSPECIFIED | GEMINI_3_PRO | GEMINI_3_FLASH | GEMINI_3_1_PRO"
}
```

## `get_screen` Input

```json
{
  "name": "projects/{project}/screens/{screen}",
  "projectId": "string",
  "screenId": "string"
}
```

`projectId` and `screenId` are deprecated but still required.

## `upload_design_md` → `create_design_system_from_design_md` Workflow

1. `upload_design_md` with `projectId` + `designMdBase64`.
2. Response contains screen instance `id` and `sourceScreen`.
3. Pass those to `create_design_system_from_design_md` to create the design system.
4. Use `list_design_systems` to get the `assetId`.
5. Use `apply_design_system` with `selectedScreenInstances` from `get_project` to apply tokens to screens.

## Stitch Skills Reference

### Plugin: `stitch-design`

| Skill | Purpose | MCP Tools Used |
|-------|---------|----------------|
| `stitch::generate-design` | Generate, edit, and variant screens. | `generate_screen_from_text`, `edit_screens`, `generate_variants`, `list_projects`, `create_project`, `list_design_systems` |
| `stitch::manage-design-system` | Upload DESIGN.md, create/apply design systems. | `create_design_system_from_design_md`, `apply_design_system`, `list_design_systems`, `upload_design_md` |
| `stitch::extract-design-md` | Reverse-engineer DESIGN.md from frontend source. | — |
| `stitch::extract-static-html` | Capture self-contained HTML snapshots. | — |
| `stitch::upload-to-stitch` | Upload local assets bypassing token limits. | — |
| `stitch::code-to-design` | Full import pipeline from code to Stitch design. | `extract-static-html`, `extract-design-md`, `upload-to-stitch` |

### Plugin: `stitch-build`

| Skill | Purpose |
|-------|---------|
| `stitch::react-components` | Convert Stitch screens to React components. |
| `stitch::remotion` | Generate walkthrough videos. |
| `shadcn-ui` | shadcn/ui integration guidance. |

### Plugin: `stitch-utilities`

| Skill | Purpose |
|-------|---------|
| `design-md` | Analyze existing Stitch project and synthesize DESIGN.md. |
| `enhance-prompt` | Transform vague prompts into generation-ready prompts. |
| `stitch-loop` | Autonomous multi-page site generation. |
| `taste-design` | Premium DESIGN.md generation. |

## Implications for This Project

- To regenerate the Group A pilot cleanly, the only available destructive operations are `generate_screen_from_text` (creates new screens) and `edit_screens` / `apply_design_system` (modifies existing ones).
- There is **no MCP tool to delete screens**. If a clean slate is required, the only path is to delete the entire project via `stitch_delete_project` and recreate it.
