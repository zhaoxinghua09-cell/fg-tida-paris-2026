#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_page_commands.py — 页面说"命令见 README 那节"，那就得真能跑。

背景：2026-12-08 之前，五个页面（共 9 处）的页脚写着

    "… and is reproducible with the command shown."

而 `grep '<pre' pages/overview.html` 是 0，页面里一条命令都没有。这句话是假的，
不是"缺个出处"——读者按它去找命令，找不到。

现在页脚改成指向 README.md 的 "Run it yourself" 段，本脚本断言这条指引不落空：

1. 每个这样写的页面，指名的段在 README.md 里真实存在；
2. 那一段里有 ``` 代码块，且块里至少一条 `python ` 调用；
3. 全仓不再出现旧的假说法 "with the command shown"。

    python uc30/check_page_commands.py            # 断言 + 打印读数
    python uc30/check_page_commands.py --quiet

exit 0：指引都落到了真命令上；exit 1：有页面指了空处。
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

POINTER = re.compile(r'reproducible with the commands in README\.md', re.I)
STALE = re.compile(r'reproducible with the command shown', re.I)
SECTION = '## Run it yourself'


def readme_section():
    """README 里那段的正文；找不到返回 None。"""
    path = os.path.join(ROOT, 'README.md')
    if not os.path.exists(path):
        return None
    text = open(path, encoding='utf-8', errors='replace').read()
    i = text.find(SECTION)
    if i < 0:
        return None
    j = text.find('\n## ', i + len(SECTION))
    return text[i:j if j > 0 else len(text)]


# 2026-12-08：HTML 页脚改了，但配套的五份 PDF 是 2026-11-28 在 Windows 上用
# HeadlessChrome 出的。在别的机器上重出会换字体、页码会变（overview 从 5 页变 6 页，
# 而那页标题就叫 "Eleven contributions, one page"），所以不在这里重出：
# 这五份登记为"待重出"，必须在原机器上出。新出现的陈旧 PDF 仍然判红。
PDF_STALE_KNOWN = {
    'pages/mapping.pdf', 'pages/overview.pdf',
    'pages/wg-sheet-wg0.pdf', 'pages/wg-sheet-wg1.pdf', 'pages/wg-sheet-wg2.pdf',
}


def stale_pdfs():
    """用 pdftotext 抽正文；没有这个工具就返回 None（不假装检查过）。"""
    import shutil
    import subprocess
    if not shutil.which('pdftotext'):
        return None
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, 'pages', '*.pdf'))):
        rel = os.path.relpath(p, ROOT).replace('\\', '/')
        try:
            t = subprocess.run(['pdftotext', p, '-'], capture_output=True, text=True, timeout=120)
            txt = (t.stdout or '') + (t.stderr or '')
        except Exception:
            continue
        if 'command shown' in txt:
            out[rel] = True
    return out


def main():
    quiet = '--quiet' in sys.argv
    sec = readme_section()
    if sec is None:
        print('[FAIL] README.md 里找不到 "%s" 这一段' % SECTION)
        return 1
    blocks = re.findall(r'```[a-zA-Z]*\n(.*?)```', sec, re.S)
    py_lines = [l.strip() for b in blocks for l in b.splitlines() if re.search(r'\bpython3?\s', l)]
    if not py_lines:
        print('[FAIL] "%s" 段里没有 python 命令' % SECTION)
        return 1

    pages = sorted(glob.glob(os.path.join(ROOT, 'pages', '*.html')))
    index = os.path.join(ROOT, 'index.html')
    if os.path.exists(index):
        pages.append(index)

    declared, stale, missing = 0, [], []
    for p in pages:
        html = open(p, encoding='utf-8', errors='replace').read()
        rel = os.path.relpath(p, ROOT).replace('\\', '/')
        if STALE.search(html):
            stale.append(rel)
        declared += len(POINTER.findall(html))
        if POINTER.search(html) and not blocks:
            missing.append(rel)

    if not quiet:
        print('README "%s" 段：%d 个代码块，%d 条 python 命令' % (SECTION, len(blocks), len(py_lines)))
        print('页面里指向该段的页脚：%d 处' % declared)
        for l in py_lines[:4]:
            print('  ' + l)

    if stale:
        print('[FAIL] 仍在用旧说法 "with the command shown"：')
        for rel in stale:
            print('  ' + rel)
        return 1
    if missing:
        print('[FAIL] 指了 README 那一段，但那段没有代码块：')
        for rel in missing:
            print('  ' + rel)
        return 1
    stale_pdf = stale_pdfs()
    if stale_pdf is None:
        print('[SKIP] 没有 pdftotext，PDF 未检查（不当作通过）')
    else:
        unexpected = sorted(set(stale_pdf) - PDF_STALE_KNOWN)
        known = sorted(set(stale_pdf) & PDF_STALE_KNOWN)
        if not quiet:
            print('PDF 里仍是旧说法：%d 份（登记待重出 %d 份）' % (len(stale_pdf), len(known)))
            for rel in known:
                print('  待重出 ' + rel)
        if unexpected:
            print('[FAIL] 有未登记的陈旧 PDF（HTML 改了、PDF 没跟着改）：')
            for rel in unexpected:
                print('  ' + rel)
            return 1
        if not quiet and known:
            print('  注：这五份是 2026-11-28 Windows/HeadlessChrome 出的，需在原机器重出，'
                  '换机器重出会改字体与页码。')

    print('结论：%d 处页脚指引都落到了 README "%s" 的真命令上。' % (declared, SECTION))
    return 0


if __name__ == '__main__':
    sys.exit(main())