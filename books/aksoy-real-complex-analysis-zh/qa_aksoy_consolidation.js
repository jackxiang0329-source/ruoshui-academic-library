#!/usr/bin/env node
// Source-level regression gate. Does not replace an actual XeLaTeX build or PDF review.
'use strict';
const fs=require('node:fs'), path=require('node:path');
const manifest=require('./qa_aksoy_merge_manifest.json');
const {extract,gitHash}=require('./qa_aksoy_merged_sources.js');
const root=__dirname, main=fs.readFileSync(path.join(root,'aksoy_main.tex'),'utf8');
let files=0, bytes=0, nested=0;
const groups=manifest.bundles.map(x=>x.file);
const originals=manifest.bundles.flatMap(x=>x.originals.map(y=>y.file));
if (groups.length!==9 || originals.length!==59 || new Set(originals).size!==59)
  throw Error('Unexpected grouping manifest dimensions');
for (const group of manifest.bundles) {
  if (main.split('\\input{' + group.file + '}').length!==2)
    throw Error('Main must include group exactly once: '+group.file);
  const full=fs.readFileSync(path.join(root,group.file),'utf8');
  if (/\\begin\{document\}|\\documentclass/.test(full))
    throw Error('Standalone document inserted into fragment group');
  let last=-1;
  for (const entry of group.originals) {
    const at=full.indexOf('% === BEGIN ORIGINAL: '+entry.file+' ===');
    if (at<=last) throw Error('Old fragments out of order: '+entry.file);
    last=at;
    if (fs.existsSync(path.join(root,entry.file))) throw Error('Old TeX file not removed: '+entry.file);
    if (main.includes('\\input{'+entry.file+'}')) throw Error('Main still refers to removed path: '+entry.file);
    const src=extract(entry.file,fs.readFileSync.bind(fs));
    if (gitHash(src)!==entry.git_blob_sha) throw Error('Git blob differs: '+entry.file);
    files++; bytes+=Buffer.byteLength(src,'utf8');
  }
  // Check nested relative \input references in the compiled bundle.
  const activeTeX=full.split(/\r?\n/).map(line=>line.trimStart().startsWith('%')?'':line).join('\n');
  for(const match of activeTeX.matchAll(/\\input\{([^{}]+)\}/g)){
    const target=match[1];
    if (target.includes('#') || target.includes('\\')) continue;
    if (!fs.existsSync(path.join(root,target)) &&
        !fs.existsSync(path.join(root,target+'.tex')))
      throw Error('Missing nested TeX input '+target+' in '+group.file);
    nested++;
  }
}
console.log(JSON.stringify({pass:true,originalFragments:files,groupedFiles:groups.length,
  sourceBytesPreserved:bytes,nestedInputsChecked:nested,
  originalMainCommit:manifest.original_main_commit},null,2));
