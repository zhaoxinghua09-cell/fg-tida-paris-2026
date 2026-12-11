#!/usr/bin/env node
/**
 * make-review-packet.mjs - turn a review package into ONE self-contained HTML file.
 *
 * The point is a reviewer who receives a single file: verdict, every gate with its
 * evidence, every link with its recorded status, the full text of every evidence file,
 * and a sha256 per file so the packet can prove it was not edited. No external assets.
 *
 * Usage: node tools/make-review-packet.mjs --dir work/<id> [--out packet.html]
 */
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';

const argv = process.argv.slice(2);
const arg = (n, d = null) => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : d; };
const DIR = arg('--dir');
if (!DIR) { console.error('用法: --dir work/<id> [--out packet.html]'); process.exit(2); }
const OUT = arg('--out', path.join(DIR, 'review-packet.html'));

const FILES = [
  'README.md', 'research.md', 'redteam.md', 'outsider-test.md', 'external-ai-review.md',
  'github-outsider.md', 'evidence.md', 'citation-check.md', 'expert-signoff.md',
  'coi.md', 'rerun-stability.md', 'zero-context-review.md', 'stats-and-judge.md',
  'authorization.md', 'publish-manifest.json', 'links.json', 'evidence-manifest.json',
];

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

const read = (f) => {
  const p = path.join(DIR, f);
  return fs.existsSync(p) ? fs.readFileSync(p, 'utf8') : null;
};
const sha = (f) => createHash('sha256').update(fs.readFileSync(path.join(DIR, f))).digest('hex');

// gate report produced by pre-release-check.mjs
let report = null;
try { report = JSON.parse(read('pre-release-report.json') || 'null'); } catch {}

// links
let links = [];
try {
  const l = JSON.parse(read('links.json') || 'null');
  links = Array.isArray(l) ? l : (l && l.links) || [];
} catch {}

const present = FILES.filter((f) => fs.existsSync(path.join(DIR, f)));

// optional visual
const vdir = path.join(DIR, 'visual');
let visuals = [];
if (fs.existsSync(vdir)) {
  visuals = fs.readdirSync(vdir).filter((f) => /\.(png|svg|html)$/i.test(f)).map((f) => {
    const p = path.join(vdir, f);
    if (/\.svg$/i.test(f)) return { name: f, kind: 'svg', data: fs.readFileSync(p, 'utf8') };
    if (/\.html$/i.test(f)) return { name: f, kind: 'html', data: fs.readFileSync(p, 'utf8') };
    return { name: f, kind: 'img', data: 'data:image/png;base64,' + fs.readFileSync(p).toString('base64') };
  });
}

const chips = (report ? report.gates : []).map((g) => {
  const cls = g.ok ? (g.warn ? 'warn' : 'ok') : 'bad';
  const tag = g.ok ? (g.warn ? 'WARN' : 'PASS') : 'FAIL';
  return `<tr><td><b>${esc(g.id)}</b></td><td><span class="chip ${cls}">${tag}</span></td><td>${esc(g.name)}</td><td class="det">${esc(g.detail || '')}</td></tr>`;
}).join('');

const linkRows = links.map((l) => `<tr><td><a href="${esc(l.url)}">${esc(l.url)}</a></td><td>${esc(l.status)}</td><td>${esc(l.via || '')}</td></tr>`).join('');

const fileBlocks = present.map((f) => {
  const body = read(f) || '';
  const h = sha(f);
  return `<details><summary><b>${esc(f)}</b> <span class="dim">${body.length} B · sha256 ${h.slice(0, 16)}…</span></summary><pre>${esc(body.slice(0, 60000))}</pre></details>`;
}).join('\n');

const manifestRows = present.map((f) => `<tr><td>${esc(f)}</td><td><code>${sha(f)}</code></td></tr>`).join('');

const visualBlock = visuals.map((v) => {
  if (v.kind === 'img') return `<figure><img src="${v.data}" alt="${esc(v.name)}"><figcaption>${esc(v.name)}</figcaption></figure>`;
  if (v.kind === 'svg') return `<figure>${v.data}<figcaption>${esc(v.name)}</figcaption></figure>`;
  return `<details><summary>${esc(v.name)}</summary><iframe srcdoc="${esc(v.data)}" style="width:100%;height:520px;border:0"></iframe></details>`;
}).join('\n');

const verdict = report ? report.verdict : 'NO-REPORT';
const vClass = verdict === 'PASS' ? 'ok' : 'bad';

const html = `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<title>Review packet · ${esc(path.basename(path.resolve(DIR)))}</title>
<style>
:root{--bg:#0f1115;--panel:#161a21;--line:#252b36;--fg:#e6e9ef;--dim:#98a2b3;--ok:#3fb950;--bad:#f85149;--warn:#d29922;--accent:#58a6ff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans SC",sans-serif}
.wrap{max-width:1080px;margin:0 auto;padding:32px 24px 64px}
h1{font-size:20px;margin:0 0 4px}h2{font-size:15px;margin:28px 0 10px;color:var(--accent)}
.sub{color:var(--dim);margin-bottom:20px}
.chip{display:inline-block;padding:1px 8px;border-radius:999px;font-size:11px;font-weight:700}
.ok{background:#12261a;color:#3fb950;border:1px solid #1f4d2c}.bad{background:#2b1416;color:#f85149;border:1px solid #5a2024}
.warn{background:#2a230f;color:#d29922;border:1px solid #5a4a1a}
table{width:100%;border-collapse:collapse;background:var(--panel);border:1px solid var(--line);border-radius:10px;overflow:hidden}
th,td{padding:8px 12px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
th{background:#1b2028;color:var(--dim);font-size:12px;text-transform:uppercase;letter-spacing:.04em}
tr:last-child td{border-bottom:0}.det{color:var(--dim);font-size:12px}
code,pre{font-family:ui-monospace,Consolas,monospace;font-size:12px}
pre{background:#0b0e13;border:1px solid var(--line);border-radius:8px;padding:12px;overflow:auto;max-height:420px;white-space:pre-wrap}
details{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:8px 0}
summary{cursor:pointer}.dim{color:var(--dim);font-size:12px;font-weight:400}
.verdict{display:inline-block;padding:6px 14px;border-radius:8px;font-weight:700;font-size:16px}
figure{margin:12px 0}img{max-width:100%;border:1px solid var(--line);border-radius:8px}
figcaption{color:var(--dim);font-size:12px;margin-top:6px}
a{color:var(--accent)}
</style></head><body><div class="wrap">
<h1>Review packet · ${esc(path.basename(path.resolve(DIR)))}</h1>
<div class="sub">生成 ${new Date().toISOString()} · 共 ${present.length} 件证据 · 每件附 sha256 · 单文件自包含，无外部依赖</div>

<div class="verdict ${vClass}">${verdict}${report ? ` · ${report.gates.filter(g=>!g.ok).length} 门未过` : ''}</div>

<h2>门禁</h2>
<table><thead><tr><th>门</th><th>结果</th><th>名称</th><th>说明</th></tr></thead><tbody>${chips || '<tr><td colspan="4">无 pre-release-report.json</td></tr>'}</tbody></table>

<h2>链接（记录状态，未实时探活）</h2>
<table><thead><tr><th>URL</th><th>status</th><th>via</th></tr></thead><tbody>${linkRows || '<tr><td colspan="3">无链接</td></tr>'}</tbody></table>

${visualBlock ? `<h2>可视化</h2>${visualBlock}` : ''}

<h2>证据文件</h2>
${fileBlocks || '<p class="dim">无</p>'}

<h2>完整性清单（sha256）</h2>
<table><thead><tr><th>文件</th><th>sha256</th></tr></thead><tbody>${manifestRows || '<tr><td colspan="2">无</td></tr>'}</tbody></table>

<div class="sub" style="margin-top:24px">核验：对任意文件重算 sha256，与上表比对；不一致即包被改动。</div>
</div></body></html>`;

fs.writeFileSync(OUT, html, 'utf8');
console.log(`packet: ${OUT}  (${(fs.statSync(OUT).size / 1024).toFixed(1)} KB, ${present.length} files, verdict=${verdict})`);
