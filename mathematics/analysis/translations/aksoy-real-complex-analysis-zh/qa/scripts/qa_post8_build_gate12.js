#!/usr/bin/env node
'use strict';
// Aksoy M12: recursive, non-mutating manuscript preflight (NOT a PDF build).
// Run in the Aksoy source directory: node qa_post8_build_gate12.js
const fs = require('node:fs');
const path = require('node:path');
const root = process.argv[2] ? path.resolve(process.argv[2]) : path.resolve(__dirname, '../..');
const main = 'aksoy_main.tex';
const failures = [], warnings = [], edges = new Map(), sources = new Map();
function fail(type, file, detail) { failures.push({ type, file, detail }); }
function walk(dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.isDirectory() && !['build', '.git', 'node_modules', 'dist'].includes(e.name))
      out.push(...walk(path.join(dir, e.name)));
    else if (e.isFile() && e.name.endsWith('.tex')) out.push(path.join(dir, e.name));
  }
  return out;
}
function uncomment(s) {
  return s.split('\n').map(line => {
    let slash = 0, out = '';
    for (const c of line) {
      if (c === '%' && slash % 2 === 0) break;
      out += c;
      slash = c === '\\' ? slash + 1 : 0;
    }
    return out;
  }).join('\n');
}
function resolveInput(parent, target) {
  const filename = target.endsWith('.tex') ? target : target + '.tex';
  const candidates = [path.resolve(root, filename), path.resolve(path.dirname(parent), filename)];
  return candidates.find(p => fs.existsSync(p) && fs.statSync(p).isFile()) || candidates[0];
}
if (!fs.existsSync(path.join(root, main))) fail('missing-main', main, 'main TeX source is absent');
const files = fs.existsSync(root) ? walk(root) : [];
for (const abs of files) {
  const rel = path.relative(root, abs).split(path.sep).join('/');
  const content = uncomment(fs.readFileSync(abs, 'utf8'));
  sources.set(rel, content);
  const dependencies = [];
  for (const m of content.matchAll(/\\(?:input|include)\s*\{([^{}]+)\}/g)) {
    const input = m[1].trim(), candidate = resolveInput(abs, input);
    const relative = path.relative(root, candidate).split(path.sep).join('/');
    dependencies.push(relative);
    if (!fs.existsSync(candidate)) fail('missing-input', rel, input);
  }
  edges.set(rel, dependencies);
  const stack = [];
  for (const m of content.matchAll(/\\(begin|end)\s*\{([A-Za-z*]+)\}/g)) {
    if (m[1] === 'begin') stack.push(m[2]);
    else if (stack.pop() !== m[2]) fail('environment-mismatch', rel, m[2]);
  }
  if (stack.length) fail('unclosed-environment', rel, stack.join(' > '));
  for (const m of content.matchAll(/\\includegraphics(?:\s*\[[^\]]*\])?\s*\{([^{}]+)\}/g)) {
    const image = m[1];
    if (/\\/.test(image)) { warnings.push('dynamic image: ' + rel + ': ' + image); continue; }
    const variants = path.extname(image) ? [image] : ['.pdf', '.png', '.jpg', '.jpeg', '.eps'].map(e => image + e);
    if (!variants.some(v => fs.existsSync(path.resolve(root, v)) || fs.existsSync(path.resolve(path.dirname(abs), v))))
      fail('missing-graphic', rel, image);
  }
}
const active = new Set(), visited = new Set();
function visit(rel, route) {
  if (active.has(rel)) { fail('input-cycle', rel, route.concat(rel).join(' -> ')); return; }
  if (visited.has(rel) || !sources.has(rel)) return;
  active.add(rel); visited.add(rel);
  for (const x of edges.get(rel) || []) visit(x, route.concat(rel));
  active.delete(rel);
}
visit(main, []);
const report = {
  ok: failures.length === 0,
  texFiles: sources.size,
  allInputEdges: [...edges.values()].reduce((n, a) => n + a.length, 0),
  reachableFromMain: visited.size,
  orphanTex: [...sources.keys()].filter(x => !visited.has(x)),
  graphicsReferences: [...sources.values()].reduce((n,s) => n + [...s.matchAll(/\\includegraphics\b/g)].length, 0),
  failures, warnings,
  gate: 'M12 source-only preflight; XeLaTeX/visual/translation checks are separate'
};
console.log(JSON.stringify(report, null, 2));
if (failures.length) process.exitCode = 1;
