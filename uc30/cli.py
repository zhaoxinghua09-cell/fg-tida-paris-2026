# -*- coding: utf-8 -*-
"""`uc30` command line: check / report / chain / export / mcp.

    uc30 check  uc30/fixtures/fx_authorized.json
    uc30 report
    uc30 chain
    uc30 export uc30/fixtures/fx_authorized.json --format in-toto
    uc30 mcp
"""
import argparse, json, os, sys


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(prog="uc30")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("check", help="check one record")
    p.add_argument("record")
    p.add_argument("--root", default=None,
                   help="directory the record may be read from (default: current directory)")
    # 2026-12-09：记录自洽 ≠ 记录是当前的。两个可选参数把"现在"与"我见过的最低版本"
    # 从外面传进来；不给就与从前完全一样（这是重点：不给就不多一层保护）。
    p.add_argument("--not-before", help="reject a snapshot committed before this instant")
    p.add_argument("--min-state-version", help="reject a record whose lowest psv-NNN is below this")

    sub.add_parser("report", help="write uc30_report.json")
    sub.add_parser("self-test", help="run the fixture self-test")

    p = sub.add_parser("chain", help="verify the full chain")
    p.add_argument("chain_dir", nargs="?")
    p.add_argument("--root", default=None,
                   help="directory the chain may be read from (default: current directory)")

    p = sub.add_parser("export", help="export one record")
    p.add_argument("record")
    p.add_argument("--root", default=None,
                   help="directory the record may be read from (default: current directory)")
    p.add_argument("--format", default="in-toto", choices=["in-toto", "dsse", "csv", "vc"])

    sub.add_parser("mcp", help="run the MCP server on stdio")

    a = ap.parse_args(argv)
    if a.cmd == "mcp":
        from . import uc30_mcp
        return uc30_mcp.main()
    if a.cmd == "self-test":
        from .check_uc30 import self_test
        return self_test()
    if a.cmd == "report":
        from .check_uc30 import report
        return report()
    if a.cmd == "check":
        from .check_uc30 import one
        from . import safepath
        try:
            target = safepath.resolve(a.record, a.root or os.getcwd())
        except safepath.OutsideRoot as e:
            print(e, file=sys.stderr)
            return 2
        v, r = one(target, root=a.root or os.getcwd())
        if a.not_before or a.min_state_version:
            from .freshness import assess
            # 走 safepath.load_json，与 check 同一条边界；不在这里自己 open()。
            fv, fc, fd = assess(safepath.load_json(target), not_before=a.not_before,
                                min_state_version=a.min_state_version)
            print('%-8s %-16s %s' % (fv, fc or '-', fd))
            if fv == 'PASS':
                return 0 if v == "PASS" else 2
            return 3
        return 0 if v == "PASS" else 2
    if a.cmd == "chain":
        from .verify_chain import verify
        from . import safepath
        try:
            if a.chain_dir:
                target = safepath.resolve(a.chain_dir, a.root or os.getcwd())
            else:
                target = safepath.resolve(os.path.join(os.path.dirname(__file__), "chains", "full"))
        except safepath.OutsideRoot as e:
            print(e, file=sys.stderr)
            return 2
        ok, msg, rows = verify(target)
        print("chain: %d stages, %s" % (len(rows), msg))
        return 0 if ok else 1
    if a.cmd == "export":
        from . import export_record, safepath
        try:
            doc = safepath.load_json(a.record, a.root or os.getcwd())
        except safepath.OutsideRoot as e:
            print(e, file=sys.stderr)
            return 2
        if a.format == "in-toto":
            print(json.dumps(export_record.statement(doc), ensure_ascii=False, indent=1))
        elif a.format == "dsse":
            print(json.dumps(export_record.dsse(doc), ensure_ascii=False, indent=1))
        elif a.format == "vc":
            print(json.dumps(export_record.vc(doc), ensure_ascii=False, indent=1))
        else:
            rows = export_record.flat(doc)
            import csv
            w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
