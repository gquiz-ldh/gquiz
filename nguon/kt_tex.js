// Đổi các nhãn công thức trong hình (thẻ <text ... kt-tx data-tex>) thành công thức MathJax SVG dùng chung bộ glyph (KT_DEFS)
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const data = JSON.parse(fs.readFileSync('kt_raw.json', 'utf8'));
  const re = /<text class="([^"]*?) kt-tx" x="([^"]+)" y="([^"]+)" text-anchor="([^"]+)" data-tex="([^"]*)">[^<]*<\/text>/g;
  const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
  const texes = new Set(); const walk = (o, fn) => Array.isArray(o) ? o.map((x) => walk(x, fn)) : (o && typeof o === 'object') ? Object.fromEntries(Object.entries(o).map(([k, v]) => [k, walk(v, fn)])) : typeof o === 'string' ? fn(o) : o;
  walk(data, (s) => { for (const m of s.matchAll(re)) texes.add(unesc(m[5])); return s; });
  const b = await chromium.launch(); const p = await b.newPage(); await p.goto('file://' + process.cwd() + '/mj_page.html'); await p.waitForFunction(() => window.MathJax && MathJax.tex2svg);
  const out = await p.evaluate((list) => { const r = {}; for (const t of list) { const n = MathJax.tex2svg(t, { display: false }); const s = n.querySelector('svg'); r[t] = { vb: s.getAttribute('viewBox'), inner: s.innerHTML.replace(/ data-(mml-node|c|mjx-texclass)="[^"]*"/g, ''), err: n.querySelector('[data-mjx-error]') ? n.querySelector('[data-mjx-error]').getAttribute('data-mjx-error') : null }; }
    const c = MathJax.startup.output.fontCache; let defs = ''; try { const el = c.getCache(); defs = el.outerHTML; } catch (e) { defs = c.defs ? c.defs.outerHTML : ''; } return { r, defs: defs || (document.querySelector('#MJX-SVG-global-cache') || {}).outerHTML || '' }; }, [...texes]);
  await b.close();
  const errs = Object.entries(out.r).filter(([, v]) => v.err); if (errs.length) console.log('TEX ERRORS', errs.map(([t, v]) => t + ' → ' + v));
  const FS = (cls) => /\bb\b/.test(cls) ? 15.5 : /\bsm\b/.test(cls) ? 12.5 : 14;
  const done = walk(data, (s) => s.replace(re, (all, cls, x, y, a, tex) => {
    const g = out.r[unesc(tex)]; if (!g) return all; const [vx, vy, vw, vh] = g.vb.split(' ').map(Number); const fs = FS(cls) * 1.2;
    const w = vw / 1000 * fs, h = vh / 1000 * fs; let X = +x; if (a === 'middle') X -= w / 2; else if (a === 'end') X -= w; const Y = +y + vy / 1000 * fs;
    const col = /\ba\b/.test(cls) ? ' a' : /\bg\b/.test(cls) ? ' g' : '';
    return `<svg class="tx${col}" x="${X.toFixed(1)}" y="${Y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" viewBox="${g.vb}" overflow="visible">${g.inner}</svg>`;
  }));
  const defs = out.defs.startsWith('<svg') ? out.defs : '<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" style="position:absolute;width:0;height:0;overflow:hidden">' + out.defs + '</svg>';
  fs.writeFileSync('kt_done.json', JSON.stringify({ data: done, defs })); console.log('tex', texes.size, 'defs', out.defs.length);
})();
