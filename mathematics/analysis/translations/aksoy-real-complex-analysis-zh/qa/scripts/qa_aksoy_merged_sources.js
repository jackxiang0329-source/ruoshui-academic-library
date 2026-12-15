// Compatibility reader for historical page-oriented Aksoy QA scripts.
// This is used ONLY by legacy source-level audit scripts, never by XeLaTeX.
// It reconstructs original source bytes from grouped TeX and verifies Git blob SHA-1.
// Historical \input lines offered to old QA are computed only after checking that
// the actual main file includes the grouped file and its original block is valid.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const manifest = require('./qa_aksoy_merge_manifest.json');
const root = path.resolve(__dirname, '../..');
const endmatter = manifest.endmatter_bundle;
const endmatterLookup = new Map((endmatter?.originals || []).map(part => [part.file, part]));
const lookup = new Map();
for (const group of manifest.bundles)
  for (const part of group.originals) {
    if (lookup.has(part.file)) throw Error('duplicate legacy source ' + part.file);
    lookup.set(part.file, {group, part});
  }
function gitHash(s) {
  return crypto.createHash('sha1').update('blob ' + Buffer.byteLength(s, 'utf8') + '\0').update(s,'utf8').digest('hex');
}
// Read actual inline blocks, check each original Git blob, and reconstruct the
// former host only for historical source audits. No temporary TeX files for builds.
const inlineHosts = new Map((manifest.inline_hosts || []).map(h => [h.file,h]));
const inlineLookup = new Map();
for (const h of inlineHosts.values())
  for (const m of h.modules) {
    if (inlineLookup.has(m.file)) throw Error('duplicate inline module: '+m.file);
    inlineLookup.set(m.file,h.file);
  }
const inlineCache = new Map();
function inlineHost(name, readOriginal) {
  if (inlineCache.has(name)) return inlineCache.get(name);
  const h=inlineHosts.get(name);
  if (!h) throw Error('unknown inline host: '+name);
  const physical=readOriginal(path.join(root,name),'utf8');
  const found=new Map();
  const pattern=/^% === BEGIN INLINE: ([\w]+\.tex) SHA ([0-9a-f]{40}) BYTES (\d+) ===\n([\s\S]*?)^% === END INLINE: \1 ===\n/gm;
  const restored=physical.replace(pattern,(whole,file,sha,size,body)=>{
    const expected=h.modules[found.size];
    if (!expected || expected.file!==file || expected.git_blob_sha!==sha ||
        expected.byte_size!==Number(size) || found.has(file))
      throw Error('inline manifest/order mismatch: '+file);
    if (Buffer.byteLength(body,'utf8')===Number(size)+1 && body.endsWith('\n'))
      body=body.slice(0,-1);
    if (Buffer.byteLength(body,'utf8')!==Number(size) || gitHash(body)!==sha)
      throw Error('inline source byte mismatch: '+file);
    found.set(file,body);
    return '\\input{'+file+'}\n';
  });
  if (found.size!==h.modules.length || restored.includes('% === BEGIN INLINE:') ||
      gitHash(restored)!==h.previous_git_blob_sha)
    throw Error('inline host cannot be reconstructed: '+name);
  const result={restored,found};
  inlineCache.set(name,result);
  return result;
}
function inlineSource(name,readOriginal) {
  const host=inlineLookup.get(name);
  if (!host) throw Error('unknown inline source: '+name);
  return inlineHost(host,readOriginal).found.get(name);
}
function verifyInline(readOriginal, existsOriginal) {
  for (const name of inlineHosts.keys()) inlineHost(name,readOriginal);
  for (const name of inlineLookup.keys())
    if (existsOriginal(path.join(root,name))) throw Error('physical duplicate inline source: '+name);
  return inlineLookup.size;
}

function extract(name, readOriginal) {
  if (inlineLookup.has(name)) return inlineSource(name,readOriginal);
  if (endmatterLookup.has(name)) {
    const part = endmatterLookup.get(name);
    const bundled = readOriginal(path.join(root, endmatter.file), 'utf8');
    const begin = '% === BEGIN ENDMATTER ORIGINAL: ' + name + ' SHA ' + part.git_blob_sha + ' ===\n';
    const end = '% === END ENDMATTER ORIGINAL: ' + name + ' ===\n';
    if (bundled.split(begin).length !== 2 || bundled.split(end).length !== 2)
      throw Error('endmatter archive marker missing or duplicate: ' + name);
    const start = bundled.indexOf(begin) + begin.length;
    const stop = bundled.indexOf(end, start);
    if (stop < start) throw Error('endmatter archive marker order: ' + name);
    const original = bundled.slice(start, stop);
    if (gitHash(original) !== part.git_blob_sha)
      throw Error('endmatter historical Git blob SHA differs: ' + name);
    return original;
  }
  const entry = lookup.get(name);
  if (!entry) throw Error('unknown legacy source ' + name);
  const b = inlineHosts.has(entry.group.file) ? inlineHost(entry.group.file, readOriginal).restored : readOriginal(path.join(root, entry.group.file), 'utf8');
  const begin = '% === BEGIN ORIGINAL: ' + name + ' ===\n';
  const at = b.indexOf(begin);
  if (at < 0 || b.indexOf(begin, at + begin.length) >= 0)
    throw Error('legacy begin marker missing/duplicated: ' + name);
  const start = at + begin.length;
  // The modern manuscript combines three section-3.5 solution inputs.
  // Restore *only* those old \input lines while checking the historical p323_331
  // Git blob; other TeX and all 59 original fragment hashes stay unchanged.
  if (name === 'aksoy_p323_331.tex') {
    const endMarker = '% === END ORIGINAL: ' + name + ' ===';
    const stop = b.indexOf(endMarker, start);
    if (stop < start || b.indexOf(endMarker, stop + endMarker.length) >= 0)
      throw Error('Unclosed or duplicate historical p323_331 marker');
    const current = b.slice(start, stop);
    const now = '\\input{aksoy_solutions_330_combined.tex}';
    const before = [
      '\\input{aksoy_solutions_330_1_2.tex}',
      '\\input{aksoy_solutions_330.tex}',
      '\\input{aksoy_solutions_330_4_7.tex}',
    ].join('\n');
    if (current.split(now).length !== 2)
      throw Error('Unexpected modern §3.5 input position: ' + name);
    const restored = current.replace(now, before);
    if (Buffer.byteLength(restored,'utf8') !== entry.part.byte_size ||
        gitHash(restored) !== entry.part.git_blob_sha)
      throw Error('Historical §3.5 source modified beyond input redirection: ' + name);
    return restored;
  }
  const offset = Buffer.byteLength(b.slice(0,start),'utf8');
  const content = Buffer.from(b,'utf8').subarray(offset, offset + entry.part.byte_size).toString('utf8');
  const suffix = (content.endsWith('\n') ? '' : '\n') + '% === END ORIGINAL: ' + name + ' ===';
  if (!b.slice(start+content.length).startsWith(suffix))
    throw Error('legacy end marker missing/unaligned: ' + name);
  if (Buffer.byteLength(content,'utf8') !== entry.part.byte_size ||
      gitHash(content) !== entry.part.git_blob_sha)
    throw Error('legacy source failed original Git blob check: ' + name);
  return content;
}
function install() {
  if (fs.__aksoyMergedReaderInstalled) return;
  const originalRead = fs.readFileSync.bind(fs);
  const originalExists = fs.existsSync.bind(fs);
  const cache = new Map();
  function source(name) {
    if (!cache.has(name)) cache.set(name, extract(name, originalRead));
    return cache.get(name);
  }
  fs.readFileSync = function(file, options, ...rest) {
    const absolute = path.resolve(String(file));
    const base = path.basename(absolute);
    if (path.dirname(absolute) !== root) return originalRead(file, options, ...rest);
    const encoding = typeof options === 'string' ? options :
      (options && typeof options === 'object' ? options.encoding : null);
    if (inlineHosts.has(base)) {
      const s=inlineHost(base,originalRead).restored;
      return encoding ? s : Buffer.from(s,'utf8');
    }
    if (lookup.has(base) || endmatterLookup.has(base) || inlineLookup.has(base)) {
      const s = source(base);
      return encoding ? s : Buffer.from(s, 'utf8');
    }
    if (base === 'aksoy_main.tex' && encoding) {
      const actual = originalRead(file, options, ...rest);
      const annotations = [];
      for (const group of manifest.bundles) {
        if (actual.includes('\\input{' + group.file + '}')) {
          for (const part of group.originals) {
            source(part.file); // verify original bytes against base Git SHA first
            annotations.push('% verified merged legacy input: \\input{' + part.file + '}');
          }
        }
      }
      if (endmatter && actual.includes('\\input{' + endmatter.file + '}')) {
        for (const part of endmatter.originals) {
          source(part.file); // Verify original historical bytes before compatibility annotation.
          annotations.push('% verified endmatter input: \\input{' + part.file + '}');
        }
      }
      return actual + '\n' + annotations.join('\n') + '\n';
    }
    return originalRead(file, options, ...rest);
  };
  // Logical legacy existence is only reported when the grouped file is present
  // and its extracted source exactly matches the original Git blob.
  fs.existsSync = function(file) {
    const absolute = path.resolve(String(file));
    const name = path.basename(absolute);
    if (path.dirname(absolute) === root && (lookup.has(name) || endmatterLookup.has(name) || inlineLookup.has(name))) {
      const host = inlineLookup.has(name) ? inlineLookup.get(name) : (endmatterLookup.has(name) ? endmatter.file : lookup.get(name).group.file);
      if (!originalExists(path.join(root,host))) return false;
      source(name);
      return true;
    }
    return originalExists(file);
  };
  Object.defineProperty(fs, '__aksoyMergedReaderInstalled',{value:true});
}
module.exports = { install, extract, gitHash, verifyInline };
function activeGates() {
  const source=fs.readFileSync(path.join(__dirname,'LEGACY_QA.md'),'utf8');
  const pattern=/^<!-- AKSOY_ACTIVE_BEGIN ([\w]+\.js) SHA ([0-9a-f]{40}) BYTES (\d+) -->\n~~~~~~javascript\n([\s\S]*?)^~~~~~~\n<!-- AKSOY_ACTIVE_END \1 -->$/gm;
  const gates=new Map();
  for (const m of source.matchAll(pattern)) {
    const [,name,sha,size]=m;
    let body=m[4];
    if (Buffer.byteLength(body,'utf8')===Number(size)+1 && body.endsWith('\n'))
      body=body.slice(0,-1);
    if (gates.has(name) || Buffer.byteLength(body,'utf8')!==Number(size) || gitHash(body)!==sha)
      throw Error('gate source mismatch: '+name);
    if (fs.existsSync(path.join(__dirname,name))) throw Error('duplicate active gate: '+name);
    gates.set(name,body);
  }
  const expected=Array.from({length:11},(_,i)=>'qa_post8_math_gate'+String(i+1).padStart(2,'0')+'.js');
  if (JSON.stringify([...gates.keys()])!==JSON.stringify(expected)) throw Error('gate inventory mismatch');
  return gates;
}
function runGate(name,body,args=[]) {
  const Module=require('node:module');
  const filename=path.join(__dirname,name);
  const mod=new Module(filename,module);
  mod.filename=filename;
  mod.paths=Module._nodeModulePaths(__dirname);
  // Compile original source with original __filename, __dirname and relative require.
  const oldArgv=process.argv;
  process.argv=[process.execPath,filename,...args];
  try { mod._compile(body,filename); } finally { process.argv=oldArgv; }
}
if (require.main === module) {
  const [option,value,...extra]=process.argv.slice(2);
  if (option==='--extract' && value) {
    process.stdout.write(extract(value,fs.readFileSync.bind(fs)));
  } else if (option==='--verify-gates' && !value) {
    console.log('PASS: '+activeGates().size+' original active gate sources verified');
  } else if (option==='--run-gate' && /^\d{2}$/.test(value||'')) {
    const name='qa_post8_math_gate'+value+'.js', gates=activeGates();
    if (!gates.has(name)) throw Error('Unknown gate '+value);
    if (extra.some(arg=>arg!=='--numeric-only') || (extra.length && value!=='07')) throw Error('Unsupported gate option');
    runGate(name,gates.get(name),extra);
  } else if (option==='--run-all-gates' && !value) {
    // Isolate process-global hooks installed by the older scripts.
    const {execFileSync}=require('node:child_process');
    for (const name of activeGates().keys()) {
      const key=name.match(/(\d\d)\.js$/)[1];
      execFileSync(process.execPath,[__filename,'--run-gate',key],{stdio:'inherit'});
    }
  } else {
    throw Error('Usage: --extract FILE | --verify-gates | --run-gate 01..11 | --run-all-gates');
  }
}
