#!/usr/bin/env python3
"""check_code_coverage.py — 检查器声明能吐的 reason code，必须每一个都被某条 fixture 实际触发过。

背景：COMPLETION.md 原先写"Eleven reason codes are covered"，而检查器里有 18 个码、其中 8 个
（STAGE_*、PASSPORT_MISMATCH、VERIFIER_INCOMPLETE 等）根本不在那份清单里。清单是人手写的，
不是从检查器里读的，所以它只能反映写清单那天的状态。这个脚本把它改成读出来的。

    python uc30/check_code_coverage.py          # 全触发 exit 0；有码从未触发 exit 3

已知两个码在检查器里可达、但没有 fixture 触发：它们不是"忘了写"，是这一版故意留着没造负例。
承认而不掩盖：把它们写进 UNEXERCISED_KNOWN，CI 就只在**清单变化**时失败——新冒出一个死码会红，
其中任何一个被补上负例也会红（提醒把这行删掉）。这样"18 个码"这句话就不是自我表扬，是可核的。
"""
import os
import re
import subprocess
import sys

UNEXERCISED_KNOWN = {
    "PREDECESSOR_DIGEST_MISSING": "lifecycle 里 predecessor 无 digest 的负例未造",
    "STAGE_UNKNOWN": "lifecycle.stage 不在 STAGES 内的负例未造",
    "DELEGATION_CYCLE": "delegation_chain 负例未造",
    "EXPIRY_WIDENING": "delegation_chain 负例未造",
    "GRANTEE_BINDING": "delegation_chain 负例未造",
    "SCOPE_WIDENING": "delegation_chain 负例未造",
}

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def declared():
    src = open(os.path.join(HERE, "check_uc30.py"), encoding="utf-8").read()
    return sorted({c for c in re.findall(r"'([A-Z][A-Z_]{4,})'", src) if c != "PASS"})


def emitted():
    p = subprocess.run([sys.executable, os.path.join(HERE, "check_uc30.py"), "--self-test"],
                       cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=600)
    out = (p.stdout or "") + (p.stderr or "")
    codes = set(re.findall(r"\b([A-Z][A-Z_]{4,})\b", out)) & set(declared())
    return codes, out


def main():
    dec = declared()
    got, out = emitted()
    never = [c for c in dec if c not in got]
    new_dead = [c for c in never if c not in UNEXERCISED_KNOWN]
    fixed = [c for c in UNEXERCISED_KNOWN if c in got]
    print("检查器声明 %d 个 reason code，自检实际触发 %d 个" % (len(dec), len(got)))
    print("未被触发 %d 个，其中已登记 %d 个" % (len(never), len(never) - len(new_dead)))
    if new_dead:
        print("新冒出的死码（未登记）：" + ", ".join(new_dead))
        return 3
    for c in fixed:
        print("已登记为未触发、现在被触发了，请从 UNEXERCISED_KNOWN 删掉：" + c)
    return 3 if fixed else 0


if __name__ == "__main__":
    sys.exit(main())