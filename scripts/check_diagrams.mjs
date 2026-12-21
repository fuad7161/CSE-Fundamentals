// Check every Mermaid diagram parses and every linked SVG figure exists and is well-formed.
// One-time setup (from the repo root):  npm install --prefix scripts --no-save mermaid@11.17.2 jsdom
// Usage:                                node scripts/check_diagrams.mjs [0-9]*/*.md
import { JSDOM } from 'jsdom';
import fs from 'node:fs';
import path from 'node:path';
const dom = new JSDOM('<!DOCTYPE html><body></body>', { pretendToBeVisual: true });
globalThis.window = dom.window; globalThis.document = dom.window.document;
for (const k of ['navigator', 'Element', 'HTMLElement', 'SVGElement', 'DOMParser', 'XMLSerializer', 'Node'])
  if (!(k in globalThis)) try { globalThis[k] = dom.window[k]; } catch {}
const mermaid = (await import('mermaid')).default;
mermaid.initialize({ startOnLoad: false });
let bad = 0, nDiag = 0, nSvg = 0;
const files = process.argv.slice(2);
for (const f of files) {
  const md = fs.readFileSync(f, 'utf8');
  const re = /```mermaid\n([\s\S]*?)```/g; let m;
  while ((m = re.exec(md))) {
    nDiag++;
    const line = md.slice(0, m.index).split('\n').length;
    try { await mermaid.parse(m[1]); }
    catch (e) { bad++; console.log(`FAIL ${f}:${line}  ${String(e.message || e).split('\n').slice(0, 3).join(' | ')}`); }
  }
  const im = /!\[[^\]]*\]\(([^)\s]+\.svg)\)/g;
  while ((m = im.exec(md))) {
    nSvg++;
    const p = path.join(path.dirname(f), decodeURI(m[1]));
    if (!fs.existsSync(p)) { bad++; console.log(`MISSING ${f} -> ${m[1]}`); continue; }
    const doc = new dom.window.DOMParser().parseFromString(fs.readFileSync(p, 'utf8'), 'image/svg+xml');
    if (doc.getElementsByTagName('parsererror').length || doc.documentElement.nodeName !== 'svg') { bad++; console.log(`BADSVG ${p}`); }
    else if (!doc.documentElement.getAttribute('viewBox')) { bad++; console.log(`NOVIEWBOX ${p}`); }
  }
}
console.log(`${files.length} files, ${nDiag} mermaid diagrams, ${nSvg} svg figures, ${bad} problems`);
process.exit(bad ? 1 : 0);
