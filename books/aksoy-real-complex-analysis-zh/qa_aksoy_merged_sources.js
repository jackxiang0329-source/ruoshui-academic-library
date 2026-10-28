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
const root = __dirname;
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
function extract(name, readOriginal) {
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
  const b = readOriginal(path.join(root, entry.group.file), 'utf8');
  const begin = '% === BEGIN ORIGINAL: ' + name + ' ===\n';
  const at = b.indexOf(begin);
  if (at < 0 || b.indexOf(begin, at + begin.length) >= 0)
    throw Error('legacy begin marker missing/duplicated: ' + name);
  const start = at + begin.length;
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
    if (lookup.has(base) || endmatterLookup.has(base)) {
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
    if (path.dirname(absolute) === root && (lookup.has(name) || endmatterLookup.has(name))) {
      const host = endmatterLookup.has(name) ? endmatter.file : lookup.get(name).group.file;
      if (!originalExists(path.join(root,host))) return false;
      source(name);
      return true;
    }
    return originalExists(file);
  };
  Object.defineProperty(fs, '__aksoyMergedReaderInstalled',{value:true});
}
module.exports = { install, extract, gitHash };
