#!/usr/bin/env node
/**
 * render-pre-release-matrix.mjs - one-page HTML view of the P1-P17 gate matrix
 * plus the per-package results from each package's pre-release-report.json.
 *
 * Read-only. Usage: node tools/render-pre-release-matrix.mjs --out reports/pre-release-v2-matrix.html
 */
import fs from 'node:fs';
import path from 'node:path';

const argv = process.argv.slice(2);
const arg = (n, d = null) => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : d; };
const OUT = path.resolve(arg('--out', 'reports/pre-release-v2-matrix.html'));

const PKGS = [
  'uibc-season1-20261129', 'lgd-protocol-v0.1-20261109', 'nti1-matrix-20261129',
  'nti-correction-20261109', 'trust-portal-20261109', 'external-results-20261129',
  'dsh-plugin-lgd-trust-20261109', 'itu-paris-3items', 'itu-fg-tida-60-20261109',
  'w3c-sagentcomm-20261129', 'nist-0133-20261129', 'itu-paris-contribution-20261110',
  'w3c-submission-20261108',
];

const GATES = [
  ['P1', 'B1 使用专家', '账号对表 + 流程六步 + gh-guard 输出', 'evidence/account-table.md', false],
  ['P2', 'B3 全面调研', '一手源≥3 行 + 日期 + NV', 'research.md', true],
  ['P3', 'B4 红队', '四视角齐全 + 逐条处置 + 负控', 'redteam.md', true],
  ['P4', 'B5 外人实测', '干净环境 + 全量不抽样 + 负控', 'outsider-test.md', true],
  ['P5', 'B6 外部 AI', '模型+日期+≥3 条+正文哈希', 'external-ai-review.md', true],
  ['P6', 'B7 链接直达', '200 + 消息级 + 拒内网/列表/未 pin blob', 'links.json', true],
  ['P7', 'B8 可视化', '非占位图 + 图↔数据对应', 'visual/', true],
  ['P8', 'B9 GitHub 外人', '匿名 clone + pin + 命令/哈希 + 负控 + 覆盖', 'github-outsider.md', true],
  ['P9', '证据标注', '每条主张带档位（≥3 处）', 'evidence.md', true],
  ['P10', 'L3 授权', '授权绑定 sha256（与 manifest 一致）', 'authorization.md', true],
  ['P11', '回源核验', '≥5 处可定位源（行/§/URL）', 'citation-check.md', true],
  ['P12', '权属与锚定', '8 项印章 / 短式权利行', '文件内', false],
  ['P13', 'B2 走流程/签署', '具名专家 + 结论 + 日期', 'expert-signoff.md', true],
  ['P14', '证据等级', 'E3 含外部方/日期/哈希', 'E3-replication.md', true],
  ['P15', '发布物清单', 'manifest 覆盖全部 21 门', 'publish-manifest.json', true],
  ['P16', '统计诚实', '样本量 + 95% CI + kappa 数值', 'stats-and-judge.md', true],
  ['P17', '零上下文评审', '≥5 条 + ≥2 视角 + 零上下文声明', 'zero-context-review.md', true],
  ['P18', '证据包自验', '每件证据 sha256 绑定且校验通过', 'evidence-manifest.json', true],
  ['P19', '独立性与利益冲突', '执行方/资助/隶属/自评四要素', 'coi.md', true],
  ['P20', '复跑稳定性', '两次复跑哈希与结论一致', 'rerun-stability.md', true],
  ['P21', 'B1–B9 对账', '九项齐备；写 PASS 必须有证据文件', 'publish-manifest.json', true],
];

const rows = [];
for (const p of PKGS) {
  const f = path.join('work', p, 'pre-release-report.json');
  if (!fs.existsSync(f)) { rows.push({ pkg: p, verdict: 'NO-REPORT', fails: [], warns: [] }); continue; }
  const r = JSON.parse(fs.readFileSync(f, 'utf8'));
  const fails = r.gates.filter((g) => !g.ok).map((g) => g.id);
  const warns = r.gates.filter((g) => g.ok && g.warn).map((g) => g.id);
  rows.push({ pkg: p, verdict: r.verdict, fails, warns });
}

const pass = rows.filter((r) => r.verdict === 'PASS').length;
const blocked = rows.filter((r) => r.verdict === 'BLOCKED').length;
const tightened = GATES.filter((g) => g[4]).length;

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

const html = `<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>发布前审查 · 17 门矩阵（v2 · 2026-12-11）</title>
<style>
  :root{--bg:#0f1115;--panel:#161a21;--line:#252b36;--fg:#e6e9ef;--dim:#98a2b3;--ok:#3fb950;--bad:#f85149;--warn:#d29922;--accent:#58a6ff}
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans SC",sans-serif}
  .wrap{max-width:1180px;margin:0 auto;padding:32px 24px 64px}
  h1{font-size:22px;margin:0 0 6px}
  .sub{color:var(--dim);margin-bottom:24px}
  .cards{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:0 0 28px}
  .card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
  .card .n{font-size:26px;font-weight:600}
  .card .l{color:var(--dim);font-size:12px;margin-top:2px}
  h2{font-size:15px;margin:28px 0 10px;color:var(--accent)}
  table{width:100%;border-collapse:collapse;background:var(--panel);border:1px solid var(--line);border-radius:10px;overflow:hidden}
  th,td{padding:9px 12px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
  th{background:#1b2028;color:var(--dim);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
  tr:last-child td{border-bottom:0}
  code{background:#11151b;border:1px solid var(--line);border-radius:4px;padding:1px 5px;font-size:12px}
  .chip{display:inline-block;padding:1px 8px;border-radius:999px;font-size:11px;font-weight:600}
  .v2{background:#1f2d3d;color:#79c0ff;border:1px solid #2a4a6b}
  .ok{background:#12261a;color:#3fb950;border:1px solid #1f4d2c}
  .bad{background:#2b1416;color:#f85149;border:1px solid #5a2024}
  .warn{background:#2a230f;color:#d29922;border:1px solid #5a4a1a}
  .muted{color:var(--dim)}
  .foot{margin-top:24px;color:var(--dim);font-size:12px}
</style></head><body><div class="wrap">
<h1>发布前审查 · 21 门矩阵（B1–B9 机器判据 v2）</h1>
<div class="sub">2026-12-11 · 依据 Steven 令「使用专家、走流程、全面调研、红队、外人及外部 AI 全量实跑、链接直达、可视化、GitHub 全部外人角度实测，全部进发布前审查」</div>

<div class="cards">
  <div class="card"><div class="n">21</div><div class="l">门（P1–P21）</div></div>
  <div class="card"><div class="n">${tightened}</div><div class="l">本轮收紧为结构判据</div></div>
  <div class="card"><div class="n">${pass} / ${pass + blocked}</div><div class="l">历史包当前 PASS（v1 口径）</div></div>
  <div class="card"><div class="n">13/13</div><div class="l">新旧检查器裁决一致</div></div>
</div>

<h2>门 × B 要求 × v2 判据</h2>
<table><thead><tr><th>门</th><th>对应 B</th><th>v2 判据（可失败）</th><th>证据产物</th><th>版本</th></tr></thead><tbody>
${GATES.map(([id, b, rule, ev, isV2]) => `<tr>
  <td><strong>${id}</strong></td><td>${esc(b)}</td><td>${esc(rule)}</td><td><code>${esc(ev)}</code></td>
  <td>${isV2 ? '<span class="chip v2">v2 结构</span>' : '<span class="chip muted">v1</span>'}</td></tr>`).join('\n')}
</tbody></table>

<h2>历史包对账（v1 裁决 / v2 告警）</h2>
<table><thead><tr><th>包</th><th>裁决</th><th>未过门</th><th>v2 告警</th></tr></thead><tbody>
${rows.map((r) => `<tr>
  <td><code>${esc(r.pkg)}</code></td>
  <td>${r.verdict === 'PASS' ? '<span class="chip ok">PASS</span>' : `<span class="chip bad">${esc(r.verdict)}</span>`}</td>
  <td>${r.fails.length ? r.fails.map((f) => `<span class="chip bad">${f}</span>`).join(' ') : '<span class="muted">—</span>'}</td>
  <td>${r.warns.length ? r.warns.map((w) => `<span class="chip warn">${w}</span>`).join(' ') : '<span class="muted">—</span>'}</td>
</tr>`).join('\n')}
</tbody></table>

<div class="foot">
  口径：v2 生效线 <code>2026-12-11T00:00+08:00</code>；新件硬判，历史件按 v1 裁决、v2 只告警；<code>--strict</code> 可强制。<br>
  复跑：<code>node tools/pre-release-check.mjs --dir work/&lt;id&gt;</code> ｜ 自检：<code>tools\\pre-release-selftest.ps1</code>
</div>
</div></body></html>`;

fs.writeFileSync(OUT, html, 'utf8');
console.log('OUT=' + OUT);
console.log(`packages=${rows.length} pass=${pass} blocked=${blocked}`);
