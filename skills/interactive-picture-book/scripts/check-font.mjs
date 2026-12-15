#!/usr/bin/env node
// node check-font.mjs <font.woff2> <file>... : list CJK characters shown in the files that the font subset lacks.
// Comments starting with // are skipped in .js and .mjs files. Exits 1 when a character is missing.
import fs from 'node:fs';
import zlib from 'node:zlib';

const [fontPath, ...files] = process.argv.slice(2);
if (!fontPath || files.length === 0) {
  console.error('usage: node check-font.mjs <font.woff2> <file>...');
  process.exit(2);
}

const font = charset(fs.readFileSync(fontPath));
const text = files.map((f) => {
  const s = fs.readFileSync(f, 'utf8');
  return /\.m?js$/.test(f) ? s.replace(/\/\/.*$/gm, '') : s;
}).join('');
const missing = [...new Set(text.match(/[　-ヿ一-鿿＀-￯]/g) ?? [])]
  .filter((c) => !font.has(c.codePointAt(0)));

if (missing.length) {
  console.log(`missing ${missing.length}: ${missing.join('')}`);
  process.exit(1);
}
console.log(`font covers every shown character (${font.size} code points in the subset)`);

/** The code points a WOFF2 font covers (cmap format 4 and 12). */
function charset(buf) {
  if (buf.toString('latin1', 0, 4) !== 'wOF2') throw new Error(`${fontPath} is not a WOFF2 font`);
  const tags = ['cmap', 'head', 'hhea', 'hmtx', 'maxp', 'name', 'OS/2', 'post', 'cvt ', 'fpgm', 'glyf', 'loca', 'prep', 'CFF ', 'VORG', 'EBDT', 'EBLC', 'gasp', 'hdmx', 'kern', 'LTSH', 'PCLT', 'VDMX', 'vhea', 'vmtx', 'BASE', 'GDEF', 'GPOS', 'GSUB'];
  let p = 48; let at = 0; let cmap = null;
  const base128 = () => { let v = 0; for (;;) { const b = buf[p++]; v = v * 128 + (b & 127); if (!(b & 128)) return v; } };
  for (let i = 0; i < buf.readUInt16BE(12); i++) {
    const flag = buf[p++]; let tag = tags[flag & 63];
    if ((flag & 63) === 63) { tag = buf.subarray(p, p + 4).toString(); p += 4; }
    let len = base128(); const version = flag >> 6;
    if ((tag === 'glyf' || tag === 'loca') ? version !== 3 : version !== 0) len = base128();
    if (tag === 'cmap') cmap = [at, len];
    at += len;
  }
  const c = zlib.brotliDecompressSync(buf.subarray(p, p + buf.readUInt32BE(20))).subarray(cmap[0], cmap[0] + cmap[1]);
  const out = new Set();
  for (let i = 0; i < c.readUInt16BE(2); i++) {
    const t = c.subarray(c.readUInt32BE(4 + i * 8 + 4)); const format = t.readUInt16BE(0);
    if (format === 4) {
      const n = t.readUInt16BE(6) / 2;
      for (let k = 0; k < n; k++) for (let u = t.readUInt16BE(16 + n * 2 + k * 2); u <= t.readUInt16BE(14 + k * 2) && u < 0xffff; u++) out.add(u);
    } else if (format === 12) {
      for (let k = 0; k < t.readUInt32BE(12); k++) for (let u = t.readUInt32BE(16 + k * 12); u <= t.readUInt32BE(20 + k * 12); u++) out.add(u);
    }
  }
  return out;
}
