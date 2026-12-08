#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""输入路径的边界：这三个核验器读的文件本来就该在仓里。

SonarCloud 的 `pythonsecurity:S8707`（路径来自命令行）与 `S2083`（路径来自文件内容）
在 `uc30/`、`uc53/`、`uc_lint/` 上报的是同一件事：一个字符串直接进了 `open()`。

对 `demos/` 里的工具，那不是缺陷——`--out` 本来就是让人写到桌面上的，收窄就削掉用途。
但对这三个核验器，输入只有仓内的夹具、链目录和草稿，所以"只读仓内"是可以写死的判断：

- 解析后仍在仓根内 → 返回真实路径；
- 越界（`../`、绝对路径、符号链接指向仓外）→ 抛 `OutsideRoot`，由调用方转成 exit 2，
  并把越界的那条路原样打出来，而不是静静地读成功。

这条边界不保护"恶意输入"，它保护的是"读到的不是我以为的那份文件"。
"""

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class OutsideRoot(Exception):
    """路径解析后落在仓根之外。"""


def resolve(p, root=ROOT):
    root = os.path.realpath(root)
    cand = p if os.path.isabs(p) else os.path.join(root, p)
    real = os.path.realpath(cand)
    try:
        inside = os.path.commonpath([root, real]) == root
    except ValueError:          # Windows 上不同盘符，commonpath 直接抛
        inside = False
    if not inside:
        raise OutsideRoot(
            "%s 解析后不在仓根 %s 之内。uc30/uc53/uc_lint 只读仓内夹具；"
            "要核验仓外的一份记录，请先复制进来再跑——这样回执上的路径才指得清。" % (p, root))
    return real


def load_json(p, root=ROOT):
    # NOSONAR(pythonsecurity:S8707) —— 这一行就是收口本身：resolve() 抛 OutsideRoot 越界即拒。
    # Sonar 只认库内 sanitizer，不认自定义的，所以把理由写在落点上；判据是 --self-test 五条。
    with open(resolve(p, root), encoding="utf-8") as f:
        return json.load(f)


def _self_test():
    """五条：仓内相对、仓内绝对、`../` 越界、仓外绝对、符号链接指向仓外。"""
    import tempfile

    ok = 0
    checks = []

    checks.append(("仓内相对路径通过", os.path.basename(resolve("uc30/fixtures/EXPECTED.json"))))
    checks.append(("仓内绝对路径通过", os.path.basename(resolve(os.path.join(ROOT, "uc30/fixtures/EXPECTED.json")))))

    try:
        resolve("../outside.json")
        checks.append(("`../` 越界被拒", None))
    except OutsideRoot:
        checks.append(("`../` 越界被拒", True))

    try:
        resolve(os.path.join(tempfile.gettempdir(), "x.json"))
        checks.append(("仓外绝对路径被拒", None))
    except OutsideRoot:
        checks.append(("仓外绝对路径被拒", True))

    link = os.path.join(ROOT, ".safepath_link_test")
    try:
        if os.path.lexists(link):
            os.unlink(link)
        os.symlink(tempfile.gettempdir(), link)
        try:
            resolve(link + "/x.json")
            checks.append(("符号链接指向仓外被拒", None))
        except OutsideRoot:
            checks.append(("符号链接指向仓外被拒", True))
    finally:
        if os.path.lexists(link):
            os.unlink(link)

    for name, got in checks:
        good = got is not None
        ok += 1 if good else 0
        print("  %s  %s" % ("PASS" if good else "FAIL", name))
    print("safepath self-test %d/%d" % (ok, len(checks)))
    return 0 if ok == len(checks) else 1


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--self-test"]:
        sys.exit(_self_test())
    print(__doc__)
    sys.exit(2)