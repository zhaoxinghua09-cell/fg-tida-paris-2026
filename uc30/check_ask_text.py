#!/usr/bin/env python3
"""check_ask_text.py — 对外请求文本里的数字，必须等于本机实测数字。

背景：2026-11-29 外部回执（Abisheak P，public-agentprotocol/2026Nov/0096）按我们贴出的公告跑，
拿到 `self-test 50/50`，而当时仓里已经是 52/52。那次只是数字变大，没害人；方向反过来，
公告就成了对外错报。公告里的数字会随仓一起漂，所以不许写死，必须每次对着实测读数核。

用法：
    python uc30/check_ask_text.py            # 核对：全符 exit 0；有漂移 exit 3；句式找不到 exit 4
    python uc30/check_ask_text.py --fix      # 只把漂掉的数字改成实测值（统一改用阿拉伯数字），不碰措辞
"""
import argparse
import json
import os
import re
import subprocess
import tempfile
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASK = os.path.join(HERE, "ASK_RUN.txt")
COMPLETION = os.path.join(HERE, "COMPLETION.md")

WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
    "fifteen sixteen seventeen eighteen nineteen twenty".split())}
WORD_RE = "|".join(sorted(WORDS, key=len, reverse=True))
NUM = r"(\d+|%s)" % WORD_RE


def num(s):
    return int(s) if s.isdigit() else WORDS[s.lower()]


def live_reading():
    """跑真实检查取实测读数：不读常量、不读历史报告。"""
    def run(args, pat):
        p = subprocess.run([sys.executable, os.path.join(HERE, "check_uc30.py")] + args,
                           cwd=ROOT, capture_output=True, text=True, timeout=600)
        m = re.search(pat, p.stdout + p.stderr)
        if not m:
            raise SystemExit("读数失败：%s 没有匹配到 %s" % (args, pat))
        return m

    st = run(["--self-test"], r"self-test (\d+)/(\d+)")
    # 落到临时文件：读一次读数不该改写 2026-11-29 那份日期记录。
    tmp = os.path.join(tempfile.mkdtemp(prefix="uc30_reading_"), "uc30_report.json")
    rp = run(["--report-to", tmp], r"report (\d+) records, (\d+) field slots")
    records, slots = int(rp.group(1)), int(rp.group(2))
    if records == 0 or slots % records:
        raise SystemExit("读数不自洽：%d 条记录 / %d 个字段位" % (records, slots))

    codes = set()
    # 从检查器读，不从 COMPLETION.md 的散文读。
    # 第一版就是去读散文的 "reason codes are covered:" 那句，结果散文一改写守卫当场红——
    # 守卫不能依赖它要守卫的东西的措辞。
    src = open(os.path.join(HERE, "check_uc30.py"), encoding="utf-8").read()
    codes = {c for c in re.findall(r"'([A-Z][A-Z_]{4,})'", src) if c != "PASS"}
    if not codes:
        raise SystemExit("读数失败：check_uc30.py 里没有可解析的 reason code")

    return {"self_test": "%d/%d" % (int(st.group(1)), int(st.group(2))),
            "records": records,
            "fields": slots // records,
            "codes": len(codes)}


CLAIMS = [
    ("self_test", r"self-test\s+(\d+)/(\d+)\s+as\s+expected", None),
    ("records",   r"%s\s+synthetic\s+records" % NUM, None),
    ("fields",    r"%s\s+field\s+checks?" % NUM, None),
    ("codes",     r"%s\s+reason\s+codes?" % NUM, None),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", action="store_true")
    a = ap.parse_args()

    r = live_reading()
    text = open(ASK, encoding="utf-8").read()
    print("实测：" + json.dumps(r, ensure_ascii=False))

    bad, unfound = [], []
    for name, pat, _ in CLAIMS:
        m = re.search(pat, text)
        if not m:
            unfound.append(name)
            continue
        if name == "self_test":
            got = "%d/%d" % (int(m.group(1)), int(m.group(2)))
            want = r[name]
        else:
            got = num(m.group(1))
            want = r[name]
        ok = str(got) == str(want)
        print("%-9s 文中 %-8s 实测 %-8s %s" % (name, got, want, "OK" if ok else "DRIFT"))
        if not ok:
            bad.append((name, m.group(0), got, want))

    if unfound:
        print("无法核对（句式中没找到）：" + ", ".join(unfound))
        return 4
    if not bad:
        print("结论：公告数字与实测一致。")
        return 0
    if not a.fix:
        print("结论：%d 处漂移，对外文本已陈旧。" % len(bad))
        return 3

    for name, old, got, want in bad:
        if name == "self_test":
            new = "self-test %s as expected" % want
        else:
            new = re.sub(r"^[^\s]+", str(want), old, count=1)
        text = text.replace(old, new, 1)
        print("fix %-9s %s -> %s" % (name, old, new))
    open(ASK, "w", encoding="utf-8", newline="\n").write(text)
    print("已重写 " + ASK)
    return 0


if __name__ == "__main__":
    sys.exit(main())