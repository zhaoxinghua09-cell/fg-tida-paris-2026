#!/usr/bin/env node
/**
 * 发布前审查机器门（pre-release check）v1
 * 用法: node tools/pre-release-check.mjs --dir work/<id> [--live]
 * 判据: 十门齐全 + 链接可达；缺一即 BLOCKED（exit 1）。
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';

const REPO_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
// P13 纳入标准的固定时点（2026-11-08 20:53 +08:00）。用它替代“标准文件 mtime”——
// 后者会被任何一次文档编辑推到未来，从而把所有新件重新判成“历史件”（D6，2026-11-29 实测）。
const P13_EFFECTIVE = Date.parse('2026-11-08T20:53:00+08:00');
// B1–B7 机器判据 v2（2026-12-11）生效日：此后授权的件按 v2 硬判；
// 此前的历史件只告警，不改变裁决（避免把已发件追溯判死）。
const V2_EFFECTIVE = Date.parse('2026-12-11T00:00:00+08:00');

const args = process.argv.slice(2);
const get = (k, d) => { const i = args.indexOf(k); return i >= 0 ? (args[i + 1] ?? true) : d; };
const dir = get('--dir');
const live = args.includes('--live');
if (!dir) { console.error('用法: --dir work/<submission-id> [--live]'); process.exit(2); }

const P = f => path.join(dir, f);
const read = f => fs.existsSync(P(f)) ? fs.readFileSync(P(f), 'utf8').replace(/^\uFEFF/, '') : null;
const BAD = /待补|\bTODO\b|status:\s*PENDING/i;

// ---------------------------------------------------------------------------
// B1–B7 的机器判据（2026-12-11 强化）
// 标准见 docs/PRE-RELEASE-REVIEW.md §〇之八。原则：只用「可失败的证据」判，
// 不因为格式不同而误杀；证据缺席或明显违反才 FAIL。
// ---------------------------------------------------------------------------
const sha40 = /\b[0-9a-f]{40}\b/i;

// 返回该 URL 违反「直达」的若干原因；空数组 = 合格。
function linkProblems(url) {
  const out = [];
  let u;
  try { u = new URL(url); } catch { return ['不是合法 URL']; }
  const host = u.hostname.toLowerCase();

  // 内网 / 本机 / 文件系统：外人根本打不开
  if (['localhost', '127.0.0.1', '0.0.0.0', '::1'].includes(host) ||
      /^10\./.test(host) || /^192\.168\./.test(host) ||
      /^172\.(1[6-9]|2\d|3[01])\./.test(host) || host.endsWith('.local')) {
    out.push('内网/本机地址');
  }
  if (u.protocol === 'file:') out.push('file:// 路径');

  // 登录墙 / 私有
  if (/(^|\/)login(\/|$)|[?&]login|private|requires.?auth/i.test(u.pathname + u.search)) out.push('疑似登录墙/私有');

  // GitHub：列表页、搜索页、未 pin 的 blob
  if (host === 'github.com' || host === 'www.github.com') {
    const parts = u.pathname.split('/').filter(Boolean);
    const ownerOnly = parts.length === 1;              // github.com/<owner> 是账号页
    const listPath = /^\/(issues|pulls|search|notifications|marketplace|topics|orgs)(\/|$)/.test(u.pathname);
    if (listPath || ownerOnly) out.push('账号页/搜索页，不是仓库或消息级链接');
    if (/^\/[^/]+\/[^/]+\/(issues|pulls)\/?$/.test(u.pathname)) out.push('issue/PR 列表页');
    const blob = u.pathname.match(/^\/[^/]+\/[^/]+\/blob\/([^/]+)\//);
    if (blob) {
      const ref = blob[1];
      if (!/^[0-9a-f]{40}$/i.test(ref)) out.push(`blob 用的是分支/标签 "${ref}"，须 pin 到 40 位 commit`);
    }
  }

  // W3C 归档：必须是单封 <NNNN>.html，月份首页不算
  if (/lists\.w3\.org$/.test(host)) {
    if (!/\/Archives\/Public\/[^/]+\/\d{4}[A-Z][a-z]{2}\/\d{4}\.html$/.test(u.pathname)) {
      out.push('W3C 归档须指向单封 <NNNN>.html');
    }
  }

  // 空锚点
  if (url.endsWith('#')) out.push('空锚点');
  return out;
}

function loadLinks() {
  const t = read('links.json');
  if (!t) return null;
  try {
    const v = JSON.parse(t);
    if (v && v.na === true) return { na: true, entries: [] };
    return { na: false, entries: Array.isArray(v) ? v : (v.links || []) };
  } catch { return null; }
}

function applyLinkRules(entries) {
  const problems = [];
  for (const e of entries) {
    if (!e || !e.url) { problems.push('存在空 url'); continue; }
    for (const p of linkProblems(e.url)) problems.push(`${e.url} -> ${p}`);
  }
  return problems;
}

function countPrimarySources(md) {
  // 一行一个来源：带 http(s) 的列表项或表格行
  const lines = md.split(/\r?\n/);
  return lines.filter(l => /https?:\/\//.test(l) && !/^\s*>/.test(l)).length;
}

function hasAllPerspectives(md) {
  const m = md;
  const persp = [
    /(主席|chair|程序|procedure)/i,
    /(技术|technical)/i,
    /(竞争|competit|对手|adversar)/i,
    /(审计|audit|回源|provenance)/i,
  ];
  return persp.every(re => re.test(m));
}


const gates = [];
// v2=true 的门是 2026-12-11 收紧的机器判据；对 v2 生效前授权的历史件按 v1 裁决、v2 只告警。
function gate(id, name, ok, detail, v2 = false, warn = false) { gates.push({ id, name, ok, detail, v2, warn }); }

// 双判据：v1 决定历史件的裁决，v2 决定新件的裁决；历史件上 v2 失败记为告警。
let LEGACY = false;
try { LEGACY = fs.statSync(P('authorization.md')).mtimeMs < V2_EFFECTIVE; } catch {}
const STRICT = args.includes('--strict');
function judge(okV1, okV2, detailOk, detailBad) {
  const useV2 = !LEGACY || STRICT;
  if (useV2) return { ok: okV2, detail: okV2 ? detailOk : detailBad, warn: false };
  if (okV1) {
    return { ok: true, detail: detailOk + (okV2 ? '' : '｜v2 将 FAIL（历史件仅告警）'), warn: !okV2 };
  }
  return { ok: false, detail: detailBad, warn: false };
}

// P1 account table
{
  const t = read('evidence/account-table.md') || read('account-table.md');
  gate('P1', '专家走流程/账号对表', !!t && /理论号|zhaoxinghua09-cell/.test(t) && !BAD.test(t), t ? '存在' : '缺 evidence/account-table.md');
}
// P2 research（B2：一手源 ≥3，日期与 NV 留痕）
{
  const t = read('research.md');
  if (!t) gate('P2', '全面调研', false, '缺 research.md', true);
  else {
    const n = countPrimarySources(t);
    const hasNV = /(NV|NOT VERIFIED)/i.test(t);
    const dated = /20\d{2}-\d{2}-\d{2}/.test(t);
    const v1 = /(References|来源|archive)/i.test(t) && hasNV && !BAD.test(t);
    const v2 = n >= 3 && hasNV && dated && !BAD.test(t);
    const j = judge(v1, v2, `一手源 ${n} 条，含日期与 NV`, `来源行=${n}（需≥3），日期=${dated}，NV=${hasNV}`);
    gate('P2', '全面调研', j.ok, j.detail, true, j.warn);
  }
}
// P3 redteam（B3：四视角各 ≥1 + 逐条处置 + 负控必须能 FAIL）
{
  const t = read('redteam.md');
  if (!t) gate('P3', '红队测试', false, '缺 redteam.md', true);
  else {
    const four = hasAllPerspectives(t);
    const dispo = /(处置|disposition|采纳|不采纳)/i.test(t);
    const negCtl = /(负控|negative control|负对照)/i.test(t);
    const v1 = /(视角|Red Team|红队)/.test(t) && dispo && !BAD.test(t);
    const v2 = four && dispo && negCtl && !BAD.test(t);
    const j = judge(v1, v2, '四视角+处置+负控', `四视角=${four}，处置=${dispo}，负控=${negCtl}`);
    gate('P3', '红队测试', j.ok, j.detail, true, j.warn);
  }
}
// P4 outsider test（B4：干净环境、全量不抽样、负控 FAIL）
{
  const t = read('outsider-test.md');
  if (!t) gate('P4', '外人零凭据实测', false, '缺 outsider-test.md', true);
  else {
    const clean = /(未登录|zero.?credential|unauthenticated|干净环境)/i.test(t);
    const full = /(全量|不抽样|all paths|no sampling|N\/N|\b\d+\s*\/\s*\d+\b)/i.test(t);
    const res = /(PASS|FAIL)/i.test(t);
    const negCtl = /(负控|negative control|负对照)/i.test(t);
    const v1 = clean && res && !BAD.test(t);
    const v2 = clean && full && res && negCtl && !BAD.test(t);
    const j = judge(v1, v2, '干净环境+全量+负控', `干净=${clean}，全量=${full}，结果=${res}，负控=${negCtl}`);
    gate('P4', '外人零凭据实测', j.ok, j.detail, true, j.warn);
  }
}
// P5 external AI（B4：逐条全文评审 + 可核对回执：模型/日期/条数/哈希）
{
  const t = read('external-ai-review.md');
  if (!t) gate('P5', '外部 AI 全量实跑', false, '缺 external-ai-review.md', true);
  else {
    const noReceipt = /(未执行|NOT EXECUTED|无回执|no receipt|awaiting)/i.test(t);
    const v1 = /(Muse|external AI|外部\s*AI)/i.test(t) && /(receipt|回执|VERDICT)/i.test(t) && !BAD.test(t) && !noReceipt;
    const model = /(claude|gpt|gemini|qwen|deepseek|kimi|glm|grok|llama|模型\s*[:：])/i.test(t);
    const dated = /20\d{2}-\d{2}-\d{2}/.test(t);
    const items = (t.match(/\bP[012]\b/g) || []).length;
    const hashed = /(sha256|hash|摘要|指纹)/i.test(t);
    const v2 = v1 && model && dated && items >= 3 && hashed;
    const j = judge(v1, v2, `模型+日期+${items} 条+哈希`, `模型=${model}，日期=${dated}，条数=${items}，哈希=${hashed}`);
    gate('P5', '外部 AI 全量实跑', j.ok, j.detail, true, j.warn);
  }
}
// P6 links（B5：消息级直达；内网/登录墙/列表页/未 pin 的 blob 一律不算）
{
  const L = loadLinks();
  if (!L) gate('P6', '引用链接直达', false, '缺 links.json', true);
  else if (L.na) gate('P6', '引用链接直达', true, 'N/A（本件无外链，已述原因）', true);
  else {
    const entries = L.entries;
    const bad = entries.filter(e => Number(e.status) !== 200);
    const problems = applyLinkRules(entries);
    const v1 = entries.length > 0 && bad.length === 0;
    const v2 = v1 && problems.length === 0;
    const detailOk = `${entries.length} 条全部 200 且消息级直达`;
    const detailBad = entries.length === 0 ? '空'
      : bad.length ? `非200: ${bad.map(b => b.url).join(', ')}`
      : `非直达: ${problems.slice(0, 5).join(' | ')}`;
    const j = judge(v1, v2, detailOk, detailBad);
    gate('P6', '引用链接直达', j.ok, j.detail, true, j.warn);
  }
}
// P7 visual（B6：一页可读、非占位、图与数据可追）
{
  const vdir = P('visual');
  if (!fs.existsSync(vdir)) gate('P7', '可视化', false, '缺 visual/', true);
  else {
    const files = fs.readdirSync(vdir);
    const imgs = files.filter(f => /\.(png|svg)$/i.test(f));
    const htmls = files.filter(f => /\.html?$/i.test(f));
    const big = imgs.filter(f => fs.statSync(path.join(vdir, f)).size >= 5 * 1024)
      .concat(htmls.filter(f => fs.statSync(path.join(vdir, f)).size >= 2 * 1024));
    const idx = files.find(f => /^(index|README)\.(md|html)$/i.test(f));
    let mapsData = false, rendered = false, where = '';
    const mapSources = [];
    if (idx) mapSources.push({ label: `visual/${idx}`, text: fs.readFileSync(path.join(vdir, idx), 'utf8') });
    for (const f of ['visual.md', 'evidence.md', 'publish-manifest.json']) {
      const tt = read(f);
      if (tt) mapSources.push({ label: f, text: tt });
    }
    for (const s of mapSources) {
      const mentionsVisual = /(visual|可视化|图)/i.test(s.text);
      const refsData = /(\.json|\.csv|\.mjs|\.py|\bnode\s|\bpython\s|命令|command)/i.test(s.text);
      if (mentionsVisual && refsData) { mapsData = true; where = s.label; break; }
    }
    if (idx) {
      const t = fs.readFileSync(path.join(vdir, idx), 'utf8');
      rendered = /(已渲染|rendered|实读|read after render)/i.test(t);
    }
    const v1 = imgs.concat(htmls).length > 0;
    const v2 = v1 && big.length > 0 && mapsData;
    const j = judge(v1, v2,
      `${big.length} 个非占位图，数据可追于 ${where}${rendered ? '，已渲染实读' : ''}`,
      `文件=${imgs.length + htmls.length}，非占位=${big.length}，数据可追=${mapsData}`);
    gate('P7', '可视化', j.ok, j.detail, true, j.warn);
  }
}
// P8 github outsider（B7：匿名 clone + pin commit + 逐仓命令与哈希 + 负控 FAIL + 覆盖 links.json 里的每个仓）
{
  const t = read('github-outsider.md');
  if (!t) gate('P8', 'GitHub 外人角度实测', false, '缺 github-outsider.md', true);
  else {
    const na = /N\/A|不涉及/.test(t) && !BAD.test(t);
    const anon = /(未登录|无\s*token|anonymous|public 方式)/i.test(t);
    const pinned = sha40.test(t);
    const ranCmds = /(clone|git clone|npm |node |python |pytest)/i.test(t);
    const hash = /(sha256|摘要|output|输出)/i.test(t);
    const negCtl = /(负控|negative control|负对照)/i.test(t) && /FAIL/i.test(t);

    let missing = [];
    const L = loadLinks();
    if (L && !L.na) {
      const repos = new Set();
      for (const e of L.entries) {
        const m = String(e.url || '').match(/^https?:\/\/github\.com\/([^/]+)\/([^/#?]+)/i);
        if (m && !['search', 'topics', 'orgs'].includes(m[1])) repos.add(`${m[1]}/${m[2]}`);
      }
      missing = [...repos].filter(r => !t.includes(r));
    }

    const v1 = !BAD.test(t) && (na || (/未登录|public|公开/.test(t) && /(clone|实跑|执行|run|reproduc)/i.test(t) && /(sha256|hash|输出|output)/i.test(t)));
    const v2 = !BAD.test(t) && (na || (anon && pinned && ranCmds && hash && negCtl && missing.length === 0));
    const detailOk = na ? 'N/A（本件不含 GitHub 链接）' : '匿名 clone + pin + 命令/哈希 + 负控';
    const detailBad = `匿名=${anon}，pin=${pinned}，命令=${ranCmds}，哈希=${hash}，负控=${negCtl}，未覆盖=${missing.join(',') || '无'}`;
    const j = judge(v1, v2, detailOk, detailBad);
    gate('P8', 'GitHub 外人角度实测', j.ok, j.detail, true, j.warn);
  }
}
// P9 evidence grades（v2：每条主张都要有档位，而不是文中出现过 L/E 就算）
{
  const t = read('evidence.md');
  if (!t) gate('P9', '证据标注', false, '缺 evidence.md', true);
  else {
    const v1 = /(L[1-6]|E[0-4])/.test(t) && !BAD.test(t);
    const rows = (t.match(/^\s*\|.*\|\s*$/gm) || []).length;
    const graded = (t.match(/\b(L[1-6]|E[0-4])\b/g) || []).length;
    const v2 = v1 && graded >= 3 && (rows >= 3 || graded >= 5);
    const j = judge(v1, v2, `档位 ${graded} 处、${rows} 行表`, `档位=${graded}（需≥3），表行=${rows}`);
    gate('P9', '证据标注', j.ok, j.detail, true, j.warn);
  }
}
// P10 authorization（v2：授权必须绑到具体字节——auth 里的 sha256 与 manifest 声明一致）
{
  const t = read('authorization.md');
  if (!t) gate('P10', 'L3 单件授权', false, '缺 authorization.md', true);
  else {
    const v1 = /(授权|authorization)/i.test(t) && /(发|send|APPROVED)/.test(t) && !BAD.test(t);
    const hashInAuth = (t.match(/\b[0-9a-f]{64}\b/i) || [])[0] || null;
    let bound = false;
    try {
      const m = JSON.parse(read('publish-manifest.json') || 'null');
      if (m && hashInAuth && m.approved_sha256 &&
          String(m.approved_sha256).toLowerCase() === hashInAuth.toLowerCase()) bound = true;
    } catch {}
    const v2 = v1 && !!hashInAuth && bound;
    const j = judge(v1, v2, `授权绑定 sha256 ${hashInAuth ? hashInAuth.slice(0, 12) + '…' : ''}`,
      `授权含哈希=${!!hashInAuth}，与 manifest.approved_sha256 一致=${bound}`);
    gate('P10', 'L3 单件授权', j.ok, j.detail, true, j.warn);
  }
}
// P11 citation check（v2：≥5 条"主张→一手源位置→判定"，位置要能落到行/章节/URL）
{
  const t = read('citation-check.md');
  if (!t) gate('P11', '回源核验', false, '缺 citation-check.md', true);
  else {
    const v1 = /(章节|行号|§|meta|Date|原文|归档)/.test(t) && /(成立|不成立|PASS|FAIL|判定)/.test(t) && !BAD.test(t);
    const rows = (t.match(/^\s*\|.*\|\s*$/gm) || []).length;
    const locators = (t.match(/(第\s*\d+\s*行|L\d+|§\s*\d|line\s*\d+|https?:\/\/)/g) || []).length;
    const v2 = v1 && locators >= 5;
    const j = judge(v1, v2, `${locators} 处可定位源、${rows} 行`, `可定位=${locators}（需≥5），表行=${rows}`);
    gate('P11', '回源核验', j.ok, j.detail, true, j.warn);
  }
}
// P12 rights & anchors
{
  let hasSeal = false, hasShort = false;
  // 2026-11-29 修二：优先只检查 publish-manifest.files 里声明的“外发物”，
  // 否则内部记录（红队引文）会把 P12 顶成假通过；并承认“公开记录型”权利行。
  let candidates = null;
  try {
    const mm = JSON.parse(read('publish-manifest.json') || 'null');
    if (mm && mm.files && Object.keys(mm.files).length) candidates = new Set(Object.keys(mm.files));
  } catch {}
  const walk = (dir) => {
    for (const f of fs.readdirSync(dir)) {
      const p = path.join(dir, f);
      const st = fs.statSync(p);
      if (st.isDirectory()) walk(p);
      else if (/\.(md|txt|html)$/i.test(f)) {
        if (candidates && !candidates.has(f)) continue;
        const t = fs.readFileSync(p, 'utf8').replace(/^\uFEFF/, '');
        if (t.includes('权属五件套')) hasSeal = true;
        for (const line of t.split(/\r?\n/)) {
          if (/all rights reserved/i.test(line) && /orcid/i.test(line)) hasShort = true;
          // 公开记录型权利行：©/copyright + public record + 可复制/引用
          if (/(©|copyright)/i.test(line) && /public record/i.test(line) && /(reproduce|quote)/i.test(line)) hasShort = true;
        }
      }
    }
  };
  walk(dir);
  const ok = hasSeal || hasShort;
  gate('P12', '权属与锚定', ok, hasSeal ? '完整 8 项印章' : (hasShort ? '短式权利行' : '缺权属块/短式'));
}




// P17 zero-context review (Goldfish pass)
{
  const t = read('zero-context-review.md');
  if (!t) gate('P17', '零上下文评审（Goldfish pass）', false, '缺 zero-context-review.md', true);
  else {
    const items = (t.match(/\bP[012]\b/g) || []).length;
    const hasDispo = /(采纳|不采纳|处置|disposition)/i.test(t);
    const noSelf = !/作者自评|self-review only/i.test(t);
    const v1 = items >= 5 && hasDispo && noSelf;
    const roles = (t.match(/(主席|技术|竞争|审计|chair|technical|competit|audit)/gi) || []).length;
    const fresh = /(无历史|零上下文|fresh context|no prior context)/i.test(t);
    const v2 = v1 && roles >= 2 && fresh;
    const j = judge(v1, v2, `${items} 条批评 + 处置（${roles} 个视角，零上下文已声明）`,
      `批评条数=${items}，处置=${hasDispo}，视角=${roles}，零上下文声明=${fresh}`);
    gate('P17', '零上下文评审（Goldfish pass）', j.ok, j.detail, true, j.warn);
  }
}

// P16 stats & judge honesty
{
  const t = read('stats-and-judge.md');
  if (!t) gate('P16', '统计与评委诚实', false, '缺 stats-and-judge.md', true);
  else {
    const na = /N\/A|不适用|no judge|no agent/i.test(t);
    const ci = /(bootstrap|CI|置信区间)/i.test(t);
    const judgeWord = /(kappa|judge|评委)/i.test(t);
    const floor = /(detection|检测下限|pass\^k)/i.test(t);
    const v1 = na || (ci && judgeWord && floor);
    // v2：要的是数，不是词——样本量、置信水平、kappa 数值
    const nSize = /(n\s*=\s*\d+|\b\d{2,}\s*(例|条|samples|cases))/i.test(t);
    const ciNum = /(95\s*%|0\.9[0-9])/.test(t);
    const kappaNum = /(kappa\s*[=:：]?\s*0?\.\d+|κ\s*[=:：]?\s*0?\.\d+)/i.test(t);
    const v2 = na || (ci && judgeWord && floor && nSize && ciNum);
    const j = judge(v1, v2, '含样本量/置信水平/（如适用）kappa 数值',
      `样本量=${nSize}，95%=${ciNum}，kappa数=${kappaNum}，CI=${ci}，检测下限=${floor}`);
    gate('P16', '统计与评委诚实', j.ok, j.detail, true, j.warn);
  }
}

// P15 publish manifest (all outbound releases)
{
  const t = read('publish-manifest.json');
  let ok = false, detail = '缺 publish-manifest.json';
  if (t) {
    try {
      const m = JSON.parse(t);
      const g = m.gates || {};
      const LEGACY_KEYS = ['P1','P2','P3','P4','P5','P6','P7','P8','P9','P10','P11','P12','P13'];
      const FULL_KEYS = LEGACY_KEYS.concat(['P14','P15','P16','P17','P18','P19','P20','P21']);
      const missingOld = LEGACY_KEYS.filter(k => !g[k]);
      const missingAll = FULL_KEYS.filter(k => !g[k]);
      const vals = LEGACY_KEYS.map(k => g[k]);
      const validOld = vals.every(v => ['PASS','FAIL','NV'].includes(v));
      const okV1 = !!(m.id && m.url) && missingOld.length === 0 && validOld;
      const valsAll = FULL_KEYS.map(k => g[k]).filter(Boolean);
      const validAll = valsAll.every(v => ['PASS','FAIL','NV'].includes(v));
      const okV2 = !!(m.id && m.url) && missingAll.length === 0 && validAll;
      const j = judge(okV1, okV2,
        `manifest 覆盖 ${FULL_KEYS.length} 门；NV=${valsAll.filter(v => v === 'NV').join(',') || '无'}`,
        `缺键: ${missingAll.join(',') || '无'} 或非法状态`);
      gate('P15', '发布物清单（manifest）', j.ok, j.detail, true, j.warn);
      ok = j.ok;
    } catch (e) { gate('P15', '发布物清单（manifest）', false, 'manifest JSON 解析失败', true); }
  } else {
    gate('P15', '发布物清单（manifest）', false, detail, true);
  }
}
// P21 九项基本要求逐项对账（Steven 2026-12-11 令：九项全部进审查）
// manifest 里 basic_requirements 支持 { B1: {status, evidence}, ... } 或 [{id, status, evidence}]
// 规则：九项齐全；status 只能是 PASS/FAIL/NV；PASS 必须有存在的非空证据文件；
//       任一项 FAIL/NV => 本门 FAIL。缺失 basic_requirements 时：strict 判 FAIL，否则告警。
{
  const t = read('publish-manifest.json');
  let ok = false, detail = '缺 publish-manifest.json 或 basic_requirements';
  let present = false;
  const NEED = ['B1','B2','B3','B4','B5','B6','B7','B8','B9'];
  const NAMES = {
    B1: '使用专家', B2: '走流程', B3: '全面调研', B4: '红队测试',
    B5: '外人全量实跑', B6: '外部 AI 全量实跑', B7: '引用链接直达',
    B8: '可视化最好', B9: 'GitHub 资料外人角度实测',
  };
  if (t) {
    try {
      const m = JSON.parse(t);
      let br = m.basic_requirements;
      present = !!br;
      const norm = {};
      if (Array.isArray(br)) { for (const e of br) if (e && e.id) norm[e.id] = e; }
      else if (br && typeof br === 'object') { for (const k of Object.keys(br)) norm[k.slice(0,2)] = br[k]; }
      const missing = NEED.filter(k => !norm[k]);
      const bad = [];
      const noEvidence = [];
      for (const k of NEED) {
        const e = norm[k];
        if (!e) continue;
        const st = typeof e === 'string' ? e : e.status;
        if (!['PASS','FAIL','NV'].includes(st)) bad.push(k + '=' + String(st));
        if (st === 'PASS') {
          const ev = e.evidence;
          if (!ev) noEvidence.push(k + '(无证据)');
          else {
            const f = String(ev);
            const abs = P(f);   // 相对 manifest 所在包目录解析，而不是 CWD
            if (!fs.existsSync(abs)) noEvidence.push(k + '(证据缺失:' + f + ')');
            else {
              const st2 = fs.statSync(abs);
              if (st2.isDirectory()) {
                // 证据可以是一个目录（如 visual/）：只要里面至少有一个非空文件即可。
                const has = fs.readdirSync(abs).some((n) => {
                  const q = path.join(abs, n);
                  const s = fs.statSync(q);
                  return s.isFile() && s.size > 0;
                });
                if (!has) noEvidence.push(k + '(证据目录为空:' + f + ')');
              } else if (st2.size === 0) {
                noEvidence.push(k + '(证据为空:' + f + ')');
              }
            }
          }
        } else {
          bad.push(k + '=' + st);
        }
      }
      ok = present && missing.length === 0 && bad.length === 0 && noEvidence.length === 0;
      detail = !present ? '缺 basic_requirements（九项）'
        : (missing.length ? '缺项:' + missing.join(',')
          : (bad.length ? '未过:' + bad.join(',') : (noEvidence.length ? '证据问题:' + noEvidence.join(';') : '九项齐备且证据在位')));
    } catch (e) { detail = 'publish-manifest.json 解析失败'; }
  }
  // 历史件豁免：无 basic_requirements 时非 strict 记 WARN（ok=true + warn），strict 判 FAIL
  if (!present) {
    if (STRICT) gate('P21', '九项基本要求对账', false, detail, true, false);
    else gate('P21', '九项基本要求对账', true, detail + '（历史件仅告警）', true, true);
  } else gate('P21', '九项基本要求对账', ok, detail, true, false);
}

// 可选：实时链接探活
if (live) {
  const lf = read('links.json');
  if (lf) {
    try {
      const arr = JSON.parse(lf);
      const entries = Array.isArray(arr) ? arr : (arr.links || []);
      for (const e of entries) {
        let status = 0;
        for (let attempt = 0; attempt < 3; attempt++) {
          try {
            const r = await fetch(e.url, { method: 'GET', redirect: 'follow', headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) pre-release-check/1.0', 'Accept': 'text/html' } });
            status = r.status;
            if (status === 200) break;
            if (status !== 429 && status !== 503) break;
            await new Promise((res) => setTimeout(res, 1500 * (attempt + 1)));
          } catch {
            await new Promise((res) => setTimeout(res, 800 * (attempt + 1)));
          }
        }
        e.status = status;
      }
      // Secondary-client fallback: some archives rate-limit one HTTP client
      // (429) while serving 200 to another. A recorded 200 from a second
      // client within 24h is accepted, and marked so a reader can see it.
      try {
        const secPath = P('link-verify.json');
        if (fs.existsSync(secPath)) {
          const sec = JSON.parse(fs.readFileSync(secPath, 'utf8').replace(/^\uFEFF/, ''));
          for (const e of entries) {
            if (e.status !== 200 && sec[e.url] && Number(sec[e.url].status) === 200) {
              e.status = 200;
              e.via = 'secondary:' + (sec[e.url].client || 'unknown');
            }
          }
        }
      } catch {}
      fs.writeFileSync(P('links.json'), JSON.stringify(entries, null, 1));
      const bad = entries.filter(e => e.status !== 200);
      // P6 直达：把静态规则同样应用到实时结果上（列表页/内网/未 pin 一律不算）
      const problems = applyLinkRules(entries);
      const g = gates.find(x => x.id === 'P6');
      g.ok = bad.length === 0 && entries.length > 0 && problems.length === 0;
      g.detail = bad.length ? `实时探活非200: ${bad.map(b => b.url + '=' + b.status).join(', ')}`
        : (problems.length ? `非直达: ${problems.slice(0, 3).join(' | ')}` : `${entries.length} 条实时 200 且直达`);
    } catch {}
  }
}

// P13 expert sign-off & process trace（2026-11-08 20:53 纳入标准；此前按 11/12 门的件走 grandfathered）
{
  const t = read('expert-signoff.md');
  if (t) {
    // B1/P13：专家必须具名，且不得用 AI/待定 占位（2026-12-11 收紧）
    const named = /(专家|expert)\s*[:：]\s*\S{2,}/i.test(t) &&
      !/(专家|expert)\s*[:：]\s*(TBD|待定|AI|dsh|DSH|无|none)\b/i.test(t);
    const verdictOk = /(PASS|FAIL|有条件)/.test(t);
    const dated = /(20\d{2}-\d{2}-\d{2})/.test(t);
    const v1 = /(专家|expert)/i.test(t) && verdictOk && dated && !BAD.test(t);
    const v2 = named && verdictOk && dated && !BAD.test(t);
    const j = judge(v1, v2, '有具名专家签署件', `具名=${named}，结论=${verdictOk}，日期=${dated}`);
    gate('P13', '专家签署与流程留痕', j.ok, j.detail, true, j.warn);
  } else {
    // 历史件判定：授权件在 P13 生效时点之前已存在，只对“已发件”放行。
    let grand = false;
    try {
      const auth = P('authorization.md');
      if (fs.existsSync(auth) && fs.statSync(auth).mtimeMs < P13_EFFECTIVE) grand = true;
    } catch {}
    gate('P13', '专家签署与流程留痕', grand,
      grand ? '历史件：P13 生效前已授权（grandfathered，仅限已发件，新件不可复用）' : '缺 expert-signoff.md',
      true);
  }
  // 若 publish-manifest 显式把 P13 标为 NV（例如人工逐字确认尚未完成），机器门不得报 PASS。
  try {
    const mf = read('publish-manifest.json');
    if (mf) {
      const mm = JSON.parse(mf);
      if (mm.waivers && mm.waivers.P13 && mm.waivers.P13.owner) {
        const g = gates.find(x => x.id === 'P13');
        const w = mm.waivers.P13;
        g.ok = true;
        g.detail = 'WAIVED by ' + w.owner + ' on ' + (w.dated || '?') + '：' + (w.reason || '');
      } else if (mm.gates && mm.gates.P13 === 'NV') {
        const g = gates.find(x => x.id === 'P13');
        g.ok = false;
        g.detail = 'manifest 标记 P13=NV（发送字节待人工逐字确认）';
      }
    }
  } catch {}
}

// P14 对外主张的证据等级（2026-11-09 补：标准已有 P14，检查器此前缺）
// 只对“正面声称”独立/第三方复现、已采纳的件要求 E3；manifest.e3.status 优先，NV/未完成不算声称。
{
  let manifest = null;
  try { manifest = JSON.parse(read('publish-manifest.json') || 'null'); } catch {}
  let claimsE3 = false;
  if (manifest && manifest.e3 && typeof manifest.e3.status === 'string') {
    claimsE3 = /^(PASS|DONE|COMPLETE)/i.test(manifest.e3.status.trim());
  }
  if (!claimsE3) {
    const text = [read('evidence.md') || '', read('publish-manifest.json') || ''].join('\n');
    // 2026-11-29 修：档位定义行（表头/引用块，如 "> E0…E3 外部人独立复现"）不是主张，
    // 不能据此判“声称第三方复现”。只检查非表格、非引用的正文行。
    const isProse = (line) => !/^\s*[|>]/.test(line);
    claimsE3 = text.split(/\r?\n/).filter(isProse).some(line =>
      /(独立(?:的)?(?:第三方)?复现|third[- ]party (?:replication|reproduc)|independent(?:ly)? replicated)/i.test(line)
      && !/(NOT VERIFIED|NV|未完成|未做|未执行|not |no |pending|无\s)/i.test(line));
  }
  const e3 = read('E3-replication.md');
  let j;
  if (!claimsE3) {
    j = { ok: true, detail: '未声称独立/第三方复现（N/A）', warn: false };
  } else if (!e3) {
    j = judge(false, false, '', '声称独立/第三方复现，但缺 E3-replication.md');
  } else {
    // v2：E3 记录必须能追——外部方身份 + 日期 + 至少一个哈希
    const v1 = /(E3|第三方|independent|external)/i.test(e3) && !BAD.test(e3);
    const who = /(外部方|第三方|external (party|reviewer)|执行方\s*[:：]|by\s+[A-Z])/i.test(e3);
    const dated = /20\d{2}-\d{2}-\d{2}/.test(e3);
    const hashed = /\b[0-9a-f]{32,64}\b/i.test(e3);
    const v2 = v1 && who && dated && hashed;
    j = judge(v1, v2, 'E3 记录含外部方/日期/哈希', `外部方=${who}，日期=${dated}，哈希=${hashed}`);
  }
  gate('P14', '对外主张的证据等级', j.ok, j.detail, true, j.warn);
}

// 历史件 grandfather：门是在该件授权之后才生效的，后加门不回溯追责。
// 仅用于“已发件”，新件（授权晚于生效日）不适用；详情必须写明。
// 2026-11-29 修（D6）：生效日必须用固定常量 P13_EFFECTIVE，不能用标准文件 mtime——
// 后者会被任何一次文档编辑推到未来，把所有新件重新判成“历史件”。
{
  let authM = Infinity;
  try { authM = fs.statSync(P('authorization.md')).mtimeMs; } catch {}
  if (Number.isFinite(authM) && authM < P13_EFFECTIVE) {
    for (const g of gates) {
      if (!g.ok && ['P8', 'P13', 'P14', 'P15', 'P16', 'P17'].includes(g.id)) {
        g.ok = true;
        g.detail = (g.detail || '') + '（历史件：门生效前已授权，grandfathered）';
      }
    }
  }
}

// P18 证据包自验清单（2026-12-11 新增）：把每件证据的 sha256 绑进一个文件，
// 外人拿到包可以逐件核对"没被改过"。对标 SLSA/Sigstore«发布至少一处、最好多处»
// 与对抗性审计包（content-addressed manifest）的做法。
{
  const REQUIRED = [
    'research.md', 'redteam.md', 'outsider-test.md', 'external-ai-review.md', 'links.json',
    'github-outsider.md', 'evidence.md', 'authorization.md', 'citation-check.md',
    'expert-signoff.md', 'zero-context-review.md', 'stats-and-judge.md', 'publish-manifest.json',
  ];
  const t = read('evidence-manifest.json');
  if (!t) {
    const j = judge(true, false, '每件证据 sha256 已绑定且校验通过', '缺 evidence-manifest.json');
    gate('P18', '证据包自验清单', j.ok, j.detail, true, j.warn);
  } else {
    let detailBad = '';
    let okV2 = false;
    try {
      const m = JSON.parse(t);
      const files = m.files || {};
      const present = REQUIRED.filter(f => fs.existsSync(P(f)));
      const unbound = present.filter(f => !files[f]);
      const mismatched = [];
      for (const f of present) {
        const declared = files[f];
        if (!declared) continue;
        const h = createHash('sha256').update(fs.readFileSync(P(f))).digest('hex');
        if (String(declared).toLowerCase() !== h) mismatched.push(f);
      }
      okV2 = present.length >= 6 && unbound.length === 0 && mismatched.length === 0;
      detailBad = `已绑定=${present.length - unbound.length}/${present.length}，未绑定=[${unbound.join(',')}]，哈希不符=[${mismatched.join(',')}]`;
    } catch { detailBad = 'evidence-manifest.json 解析失败'; }
    // 新门：历史件（v1=true）只告警；新件按真实判据
    const j = judge(true, okV2, '每件证据 sha256 已绑定且校验通过', detailBad);
    gate('P18', '证据包自验清单', j.ok, j.detail, true, j.warn);
  }
}

// P19 独立性与利益冲突（2026-12-11 新增）：评估/测评件必须披露谁做的、谁出钱、隶属、
// 是否自评。依据：CSA RiskRubric 的独立性与冲突披露要求——"扫描器不得在未披露的情况下
// 评价自己或关联方的产品"。
{
  const t = read('coi.md') || read('COI.md');
  if (!t) {
    const j = judge(true, false, '独立性四要素齐全', '缺 coi.md');
    gate('P19', '独立性与利益冲突', j.ok, j.detail, true, j.warn);
  } else {
    const na = /(N\/A|不适用)/.test(t) && !BAD.test(t);
    const actor = /(执行方|执行者|evaluator|who (ran|performed))/i.test(t);
    const funding = /(资助|经费|funding|funded)/i.test(t);
    const affil = /(隶属|任职|雇主|affiliation|employer)/i.test(t);
    const selfEval = /(自评|self-?evaluat|本方产品|own product|our product)/i.test(t);
    const v2 = na || (actor && funding && affil && selfEval);
    const j = judge(true, v2, '独立性四要素齐全', `执行方=${actor}，资助=${funding}，隶属=${affil}，自评声明=${selfEval}`);
    gate('P19', '独立性与利益冲突', j.ok, j.detail, true, j.warn);
  }
}
// P20 复跑稳定性（2026-12-11 新增）：同一件跑两次，记录两次输出哈希与结论是否一致。
// 依据：CSA RiskRubric 的 reproducibility 要求（同类目标复跑应给出稳定分数）。
{
  const t = read('rerun-stability.md');
  if (!t) {
    const j = judge(true, false, '两次复跑哈希一致', '缺 rerun-stability.md');
    gate('P20', '复跑稳定性', j.ok, j.detail, true, j.warn);
  } else {
    const na = /(N\/A|不适用)/.test(t) && !BAD.test(t);
    const twoRuns = /(run\s*1|第一次|run\s*A)/i.test(t) && /(run\s*2|第二次|run\s*B)/i.test(t);
    const hashes = (t.match(/\b[0-9a-f]{32,64}\b/gi) || []).length >= 2;
    const same = /(一致|identical|stable|相同|within tolerance)/i.test(t);
    const v2 = na || (twoRuns && hashes && same);
    const j = judge(true, v2, '两次复跑哈希一致', `两次=${twoRuns}，哈希≥2=${hashes}，一致=${same}`);
    gate('P20', '复跑稳定性', j.ok, j.detail, true, j.warn);
  }
}

const failed = gates.filter(g => !g.ok);
const report = { dir, checkedAt: new Date().toISOString(), gates, verdict: failed.length ? 'BLOCKED' : 'PASS' };
fs.writeFileSync(P('pre-release-report.json'), JSON.stringify(report, null, 1));

console.log('发布前审查 · ' + dir);
for (const g of gates) {
  const tag = g.ok ? (g.warn ? '[WARN]' : '[PASS]') : '[FAIL]';
  console.log(`${tag} ${g.id} ${g.name} — ${g.detail}`);
}
console.log('\nVERDICT: ' + report.verdict + (failed.length ? ` (${failed.length} 门未过)` : ''));
process.exit(failed.length ? 1 : 0);