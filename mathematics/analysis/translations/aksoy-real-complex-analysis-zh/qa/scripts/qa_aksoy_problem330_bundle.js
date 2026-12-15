#!/usr/bin/env node
// Exact Git-blob byte audit for Aksoy §3.5's three contiguous solution modules.
// This is source provenance, not mathematical or printed-PDF acceptance.
'use strict';
require('./qa_aksoy_merged_sources.js').install(); // verify and expose embedded historical sources
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const ROOT = path.resolve(__dirname, '../..');
const output = path.join(ROOT, 'aksoy_solutions_330_combined.tex');
const components = [
  {name:'aksoy_solutions_330_1_2.tex', sha:'bfafc61f60a5bad9f02aa326951bd6776292461f', bytes:2294},
  {name:'aksoy_solutions_330.tex', sha:'fa40095cd1f82197233712244784dad512e0a00b', bytes:2005},
  {name:'aksoy_solutions_330_4_7.tex', sha:'4d400f4f5ff475020decbb39a8ed0b038f0f8508', bytes:1543},
];
const body = fs.readFileSync(output);
const expectedHeader = Buffer.from('% Lossless Aksoy section 3.5 solution-source bundle; original TeX bytes are preserved.\n');
if (!body.subarray(0, expectedHeader.length).equals(expectedHeader)) throw Error('Unexpected archive header');
let cursor = expectedHeader.length;
for (const old of components) {
  if (fs.existsSync(path.join(ROOT, old.name))) throw Error('Obsolete TeX source still present: '+old.name);
  const begin = Buffer.from('% === BEGIN ARCHIVED SOURCE '+old.name+' SHA '+old.sha+' BYTES '+old.bytes+' ===\n');
  const end = Buffer.from('% === END ARCHIVED SOURCE '+old.name+' ===\n');
  if (!body.subarray(cursor, cursor+begin.length).equals(begin))
    throw Error('Missing, duplicated or misordered archive marker: '+old.name);
  cursor += begin.length;
  const bytes = body.subarray(cursor, cursor+old.bytes);
  if (bytes.length !== old.bytes) throw Error('Truncated archived source: '+old.name);
  const actual = crypto.createHash('sha1').update(Buffer.from('blob '+old.bytes+'\0')).update(bytes).digest('hex');
  if (actual !== old.sha) throw Error('Git blob SHA-1 mismatch: '+old.name+': '+actual);
  cursor += old.bytes;
  if (!body.subarray(cursor, cursor+end.length).equals(end)) throw Error('Missing archive END: '+old.name);
  cursor += end.length;
}
if (cursor !== body.length) throw Error('Unexpected extra TeX after last original');
const mainBody = fs.readFileSync(path.join(ROOT, 'aksoy_body_pp303_348.tex'), 'utf8');
const bundled = '\\input{aksoy_solutions_330_combined.tex}';
if (mainBody.split(bundled).length !== 2) throw Error('Missing or repeated bundled solutions input');
for (const old of components) {
  if (mainBody.includes('\\input{'+old.name+'}'))
    throw Error('Legacy TeX input remains in main body: '+old.name);
}
if (mainBody.indexOf(bundled) > mainBody.indexOf('\\input{aksoy_solutions_331_10_13.tex}'))
  throw Error('Original exercise-order changed');
console.log('PASS: Aksoy §3.5 solutions: 3/3 original Git blobs byte-exact, ordered and uniquely input.');
console.log('LIMIT: static provenance; XeLaTeX/PDF and mathematical correctness are separate checks.');
