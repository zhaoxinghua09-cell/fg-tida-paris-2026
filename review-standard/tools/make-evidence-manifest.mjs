#!/usr/bin/env node
/**
 * make-evidence-manifest.mjs - bind every evidence file of a package to its sha256.
 *
 * Produces evidence-manifest.json so an outsider can verify the package was not
 * changed after review (P18). Mirrors SLSA/Sigstore "publish attestations in at
 * least one place" and content-addressed evidence bundles.
 *
 * Usage: node tools/make-evidence-manifest.mjs --dir work/<id> [--write]
 */
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';

const argv = process.argv.slice(2);
const arg = (n, d = null) => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : d; };
const dir = arg('--dir');
const write = argv.includes('--write');
if (!dir) { console.error('用法: --dir work/<id> [--write]'); process.exit(2); }

const REQUIRED = [
  'research.md', 'redteam.md', 'outsider-test.md', 'external-ai-review.md', 'links.json',
  'github-outsider.md', 'evidence.md', 'authorization.md', 'citation-check.md',
  'expert-signoff.md', 'zero-context-review.md', 'stats-and-judge.md', 'publish-manifest.json',
];

const files = {};
for (const f of REQUIRED) {
  const p = path.join(dir, f);
  if (!fs.existsSync(p)) continue;
  files[f] = createHash('sha256').update(fs.readFileSync(p)).digest('hex');
}

const vdir = path.join(dir, 'visual');
if (fs.existsSync(vdir)) {
  for (const f of fs.readdirSync(vdir)) {
    const p = path.join(vdir, f);
    if (!fs.statSync(p).isFile()) continue;
    files[`visual/${f}`] = createHash('sha256').update(fs.readFileSync(p)).digest('hex');
  }
}

const manifest = {
  schema: 'dsh-evidence-manifest/1',
  id: path.basename(path.resolve(dir)),
  generated_at: new Date().toISOString(),
  algorithm: 'sha256',
  note: '每件证据的摘要；外人可逐件核对，任何改动都会使哈希不符（P18）。',
  files,
};

const out = path.join(dir, 'evidence-manifest.json');
if (write) {
  fs.writeFileSync(out, JSON.stringify(manifest, null, 2), 'utf8');
  console.log(`WROTE ${out} (${Object.keys(files).length} files)`);
} else {
  console.log(JSON.stringify(manifest, null, 2));
  console.log(`DRY (${Object.keys(files).length} files); add --write to save`);
}
