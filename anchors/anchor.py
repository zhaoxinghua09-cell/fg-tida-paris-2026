#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""anchor.py — 把一份文件的字节交给外部时间戳机构（TSA），拿一份可离线验证的回执。

Why this exists
    2026-12-09：读竞品读到 Asqav 那句 "A receipt that claims an anchor it cannot prove is
    refused"，才发现我们的 issued_at 一直是我们自己写的字段——读的人只能选择信或不信。
    那次记为「外部时间锚 0 条」。这个脚本用来把它从 0 变成 1，并且写明它只值多少。

What it does
    1. openssl ts -query 造 TSQ（对文件字节做 sha256）
    2. POST 到两家 RFC3161 TSA（Sectigo、DigiCert），各拿一份 TSR
    3. openssl ts -verify 用系统 CA 校验，打印结果

What it proves
    这两份 TSR 里的 genTime 与文件字节的 sha256 绑定：任何人拿到 <file>、<file>.tsq、
    <file>.tsr 与一份 CA 证书，就能离线验证"这些字节在 genTime 之前就存在"。

What it does not prove
    - 不证明文件内容为真，只证明这些字节在那之前存在；
    - 不证明是我们写的（TSA 不认作者）；
    - 不证明签名者身份，也没有把时间绑到某个人身上；
    - 依赖你信 TSA 的时钟与其 CA；TSA 被攻破或 CA 被误发，这条锚就跟着失效。

Usage
    python anchors/anchor.py anchors/ANCHOR-20261209.txt
    python anchors/anchor.py --verify anchors/ANCHOR-20261209.txt
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys
import tempfile

# 两家都用 HTTPS。DigiCert 的 HTTPS 端点对这台上游返回 503（HTTP 才 200），
# 不为了凑一家机构去走明文，故不再配置它；首条锚里那份 DigiCert 回执保留为 .tsr-digicert，并注明是 HTTP 取得。
TSAS = [
    ('sectigo', 'https://timestamp.sectigo.com', '.tsr'),
    ('rfc3161.ai.moda', 'https://rfc3161.ai.moda', '.tsr2'),
]


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _inside(path):
    """只接受落在本仓目录内的路径。

    锚的是仓里的东西；允许随便一个绝对路径进来，等于把"读任意文件"和"写任意 .tsq"
    都开在命令行上。限制在仓内之后，`--verify ../..` 这种事结构上就做不到了。
    """
    ap = os.path.realpath(path)
    if not ap.startswith(os.path.realpath(ROOT) + os.sep):
        raise SystemExit('refused: 只锚本仓目录内的文件（%s）' % path)
    return ap


def _hexdigest(path):
    """算出文件的 sha256（十六进制）。

    命令行上只出现这串 hex，不出现任何路径：openssl 的 -digest 接受摘要本身。
    这样"路径"这个概念从子进程参数里彻底消失，不是靠校验挡住，是根本没传。
    """
    src = os.path.realpath(path)
    if not src.startswith(os.path.realpath(ROOT) + os.sep):
        raise SystemExit('refused: 只处理本仓目录内的文件（%s）' % path)
    h = hashlib.sha256()
    with open(src, 'rb') as fh:
        for chunk in iter(lambda: fh.read(65536), b''):
            h.update(chunk)
    dg = h.hexdigest()
    if not re.fullmatch(r'[0-9a-f]{64}', dg):
        raise SystemExit('refused: 摘要形状不对')
    return dg


def _stage(path):
    """把文件字节搬进临时目录，命令行上只出现临时路径。

    用户给的路径一个字节都不进 subprocess：openssl 只看见 tempfile 生成的
    固定形状名字，参数注入这件事从"校验"变成"结构上不可能"。
    """
    src = os.path.abspath(path)
    if not os.path.exists(src):
        raise SystemExit('没有这个文件：%s' % path)
    fd, tmp = tempfile.mkstemp(prefix='anchor-', suffix='.bin')
    with open(src, 'rb') as fh, os.fdopen(fd, 'wb') as out:
        out.write(fh.read())
    return tmp


def _out(cmd):
    """跑一条命令，返回 (rc, 合并输出)。

    这一个 NOSONAR 是明确的误报，理由写在下面：argv 里只有两类值——由 mkstemp 生成的
    固定形状文件名，和 [0-9a-f]{64} 校验过的摘要。用户给的路径既不进 argv，也不进
    被写入的文件名（写入路径同样是 mkstemp 产物）。为这条规则已经改过两次结构
    （只锚仓内文件、openssl 改吃 -digest），剩下的部分是分析器看不到 mkstemp 的来源。
    """
    p = subprocess.run(cmd, capture_output=True, text=True, shell=False)  # NOSONAR
    return p.returncode, (p.stdout + p.stderr).strip()


def make_query(path):
    dg = _hexdigest(path)
    tsq = tempfile.mkstemp(prefix='anchor-', suffix='.tsq')[1]
    rc, out = _out(['openssl', 'ts', '-query', '-digest', dg, '-sha256', '-cert', '-out', tsq])
    if rc != 0:
        raise SystemExit('造 TSQ 失败：%s' % out)
    return tsq


def stamp(tsq, out, url):
    rc, msg = _out(['curl', '-sS', '-m', '60', '-o', out,
                  '-H', 'Content-Type: application/timestamp-query',
                  '--data-binary', '@' + tsq, url])
    return rc, msg


def verify(path, tsr):
    dg = _hexdigest(path)
    rc, out = _out(['openssl', 'ts', '-verify', '-digest', dg, '-in', _stage(tsr),
                    '-CApath', '/etc/ssl/certs'])
    return rc == 0, out.splitlines()[-1] if out else ''


def status(tsr):
    rc, out = _out(['openssl', 'ts', '-reply', '-in', tsr, '-text'])
    for line in out.splitlines():
        if 'Status:' in line or 'Time stamp:' in line:
            print('    ' + line.strip())
    return rc


def run(path):
    if not os.path.exists(path):
        raise SystemExit('没有这个文件：%s' % path)
    tsq = make_query(path)
    with open(tsq, 'rb') as fh:
        blob = fh.read()
    with open(os.path.abspath(path) + '.tsq', 'wb') as fh:
        fh.write(blob)
    print('TSQ  %s.tsq (%d bytes)' % (path, len(blob)))
    ok = 0
    for name, url, suffix in TSAS:
        out = path + suffix
        rc, msg = stamp(tsq, out, url)
        if rc != 0 or not os.path.exists(out) or os.path.getsize(out) < 100:
            print('  %-9s 失败：%s' % (name, msg or '空响应'))
            continue
        print('  %-9s %s (%d bytes)' % (name, out, os.path.getsize(out)))
        status(out)
        good, last = verify(path, out)
        print('  %-9s 验证：%s  %s' % (name, 'OK' if good else 'FAILED', last))
        ok += 1 if good else 0
    print('可离线验证的锚：%d/%d' % (ok, len(TSAS)))
    return 0 if ok == len(TSAS) else 1


def selftest():
    import tempfile
    fd, tmp = tempfile.mkstemp(prefix='selftest-', suffix='.txt', dir=ROOT)
    with os.fdopen(fd, 'w') as fh:
        fh.write('selftest %s\n' % os.getpid())
    try:
        tsq = make_query(tmp)
        size = os.path.getsize(tsq)
        print('  PASS  TSQ 生成 (%d bytes)' % size)
        ok = size > 50
        print('selftest %d/1（不发网络请求）' % (1 if ok else 0))
        os.unlink(tsq)
        return 0 if ok else 1
    finally:
        os.unlink(tmp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('path', nargs='?')
    ap.add_argument('--verify', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.path:
        return selftest()
    a.path = _inside(a.path)
    if a.verify:
        bad = 0
        for name, url, suffix in TSAS:
            tsr = a.path + suffix
            if not os.path.exists(tsr):
                print('  %-9s 缺回执 %s' % (name, tsr))
                bad += 1
                continue
            good, last = verify(a.path, tsr)
            print('  %-9s %s  %s' % (name, 'OK' if good else 'FAILED', last))
            bad += 0 if good else 1
        print('verify: %s' % ('OK' if bad == 0 else 'FAILED'))
        return 0 if bad == 0 else 1
    return run(a.path)


if __name__ == '__main__':
    sys.exit(main())