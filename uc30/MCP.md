# UC30 MCP server (read-only, stdlib) — 2026-11-30

> `uc30/uc30_mcp.py` is a **stdio MCP server** exposing the record checks to any MCP client (DSH, Claude, Cursor, …). It is **read-only**, **offline**, and confines paths to `UC30_ROOT`.

## Run

```bash
pip install uc30==0.1.0                 # PyPI package
uc30-mcp --self-test                    # 3 tools; chain 12/12
uc30-mcp --stdio                        # MCP over stdin/stdout
```

DSH profile entry (example):

```json
{
  "mcpServers": {
    "uc30": {
      "command": "D:/Workbuddy/tools/uc30-venv/Scripts/uc30-mcp.exe",
      "args": [],
      "cwd": "D:/Workbuddy/tools"
    }
  }
}
```

## Tools

| Tool | Input | Returns |
|---|---|---|
| `uc30_check` | `record_path` | `verdict` / `reason` / `detail` (19 checks) |
| `uc30_verify_chain` | `chain_dir?` | `ok`, root/message, stage count |
| `uc30_export` | `record_path`, `format` (`in-toto` / `dsse` / `csv` / `vc`) | exported object |
| `uc30_fields` | `record_path` | per-field table |

Resources: `uc30://chain/full` (the 12-stage `chain.json`).

## Security boundary

- **Read-only**: no tool writes to disk.
- **No network**: no tool fetches a URL (link checking is CLI-only).
- **Path allowlist**: every path must resolve under `UC30_ROOT`; `..` and absolute paths outside are rejected.
- **Content is data**: records are returned as JSON, never interpreted as instructions.
- **Not a plugin**: this is MCP; DSH mounts it like any other MCP server. The optional `passport` client panel is the only place a Cordis plugin is justified.

## What it is not

- Not a profile of the RATS draft; see `RATS-CROSSWALK.md`.
- Not a write path for G5 receipts; receipts stay in `runs/self/`.
- Not a replacement for the CLI; both call the same functions.

## Test evidence

```text
mcp self-test: 3 tools ok; chain 12/12
initialize  -> protocolVersion 2025-06-18
tools/list  -> 4 tools
uc30_check  -> {"verdict": "PASS", "detail": "all 19 fields hold"}
```
