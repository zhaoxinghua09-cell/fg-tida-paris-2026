#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Minimal read-only MCP server for UC30 (stdlib only, newline-delimited JSON-RPC).

    python uc30/uc30_mcp.py --self-test
    python uc30/uc30_mcp.py --stdio

Tools (read-only, paths confined to UC30_ROOT):
  uc30_check          {record_path}
  uc30_verify_chain   {chain_dir?}
  uc30_export         {record_path, format: in-toto|dsse|csv|vc}
  uc30_fields         {record_path}

No network, no writes. This is a carrier, not an adoption claim.
"""
import argparse, base64, csv, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("UC30_ROOT") or (os.path.dirname(HERE) if os.path.basename(HERE) == "uc30" else HERE)
sys.path.insert(0, HERE)

try:
    from .check_uc30 import check, fields, STAGES  # noqa: E402
except ImportError:
    from check_uc30 import check, fields  # noqa: E402
try:
    from .verify_chain import verify  # noqa: E402
except ImportError:
    from verify_chain import verify  # noqa: E402
try:
    from .crosswalk_eval_result import statement  # noqa: E402
except ImportError:
    from crosswalk_eval_result import statement  # noqa: E402
try:
    from . import export_record  # noqa: E402
except ImportError:
    import export_record  # noqa: E402

TOOLS = [
    {"name": "uc30_check", "description": "Validate one UC30 record; returns verdict, reason, detail.",
     "inputSchema": {"type": "object", "properties": {"record_path": {"type": "string"}},
                     "required": ["record_path"]}},
    {"name": "uc30_verify_chain", "description": "Verify the full %d-stage chain and passport linkage." % len(STAGES),
     "inputSchema": {"type": "object", "properties": {"chain_dir": {"type": "string"}}}},
    {"name": "uc30_export", "description": "Export a record as in-toto statement, DSSE envelope, CSV or VC-shaped JSON.",
     "inputSchema": {"type": "object", "properties": {
         "record_path": {"type": "string"},
         "format": {"type": "string", "enum": ["in-toto", "dsse", "csv", "vc"]}},
         "required": ["record_path", "format"]}},
    {"name": "uc30_fields", "description": "Return the per-field check table for one record.",
     "inputSchema": {"type": "object", "properties": {"record_path": {"type": "string"}},
                     "required": ["record_path"]}},
]


def inside(path):
    p = os.path.realpath(os.path.join(ROOT, path) if not os.path.isabs(path) else path)
    if os.path.commonpath([p, os.path.realpath(ROOT)]) != os.path.realpath(ROOT):
        raise ValueError("path outside UC30_ROOT: %s" % path)
    return p


def load(path):
    with open(inside(path), encoding="utf-8") as f:
        return json.load(f)


def call(name, args):
    args = args or {}
    if name == "uc30_check":
        doc = load(args["record_path"])
        v, r, d = check(doc)
        return {"verdict": v, "reason": r, "detail": d}
    if name == "uc30_verify_chain":
        d = args.get("chain_dir") or os.path.join(HERE, "chains", "full")
        ok, msg, rows = verify(inside(d))
        return {"ok": ok, "root_or_message": msg, "stages": len(rows)}
    if name == "uc30_export":
        doc = load(args["record_path"])
        fmt = args["format"]
        if fmt == "in-toto":
            return statement(doc)
        if fmt == "dsse":
            return export_record.dsse(doc)
        if fmt == "vc":
            return export_record.vc(doc)
        buf = io.StringIO()
        rows = export_record.flat(doc)
        w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
        return {"csv": buf.getvalue()}
    if name == "uc30_fields":
        return fields(load(args["record_path"]))
    raise ValueError("unknown tool: %s" % name)


def reply(i, result=None, error=None):
    msg = {"jsonrpc": "2.0", "id": i}
    if error is not None:
        msg["error"] = error
    else:
        msg["result"] = result
    return msg


def handle(msg):
    method = msg.get("method")
    i = msg.get("id")
    if method == "initialize":
        return reply(i, {"protocolVersion": "2025-06-18",
                         "capabilities": {"tools": {}, "resources": {}},
                         "serverInfo": {"name": "uc30", "version": "1.0.0"}})
    if method in ("notifications/initialized", "notifications/cancelled"):
        return None
    if method == "ping":
        return reply(i, {})
    if method == "tools/list":
        return reply(i, {"tools": TOOLS})
    if method == "tools/call":
        params = msg.get("params") or {}
        try:
            out = call(params.get("name"), params.get("arguments"))
            return reply(i, {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}],
                             "isError": False})
        except Exception as e:
            return reply(i, {"content": [{"type": "text", "text": str(e)}], "isError": True})
    if method == "resources/list":
        return reply(i, {"resources": [
            {"uri": "uc30://chain/full", "name": "full %d-stage chain" % len(STAGES), "mimeType": "application/json"}]})
    if method == "resources/read":
        uri = (msg.get("params") or {}).get("uri")
        if uri == "uc30://chain/full":
            p = os.path.join(HERE, "chains", "full", "chain.json")
            return reply(i, {"contents": [{"uri": uri, "mimeType": "application/json",
                                           "text": open(p, encoding="utf-8").read()}]})
        return reply(i, error={"code": -32602, "message": "unknown resource"})
    return reply(i, error={"code": -32601, "message": "method not found: %s" % method})


def self_test():
    v = call("uc30_check", {"record_path": os.path.join("uc30", "fixtures", "fx_authorized.json")})
    assert v["verdict"] == "PASS", v
    fl = call("uc30_fields", {"record_path": os.path.join("uc30", "fixtures", "fx_authorized.json")})
    assert isinstance(fl, dict) and fl
    ok, msg, rows = verify(os.path.join(HERE, "chains", "full"))
    assert ok and len(rows) == len(STAGES), (ok, msg)
    st = call("uc30_export", {"record_path": os.path.join("uc30", "fixtures", "fx_authorized.json"),
                              "format": "in-toto"})
    assert st["predicateType"].endswith("eval-result/v0.1")
    print("mcp self-test: 4 tools ok; chain %d/%d" % (len(STAGES), len(STAGES)))
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stdio", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.stdio:
        print(__doc__)
        return 2
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
            out = handle(msg)
        except Exception as e:
            out = reply(None, error={"code": -32700, "message": str(e)})
        if out is not None:
            sys.stdout.write(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
