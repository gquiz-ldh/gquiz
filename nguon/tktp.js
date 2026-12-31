// Kiểm tra "đọc xong luyện ngay" trong Sổ tay. Dùng: node tktp.js
const { chromium } = require('playwright'); const fs = require('fs');
async function page(b, who) {
  const ctx = await b.newContext({ viewport: { width: 1100, height: 1000 } });
  await ctx.route('https://cdnjs.cloudflare.com/**', r => { const u = r.request().url(); const path = u.includes('/mathjax/') ? 'libs/mj/package/' + u.split('/mathjax/3.2.2/')[1] : null; if (!path) return r.abort(); r.fulfill({ path, contentType: 'application/javascript' }); });
  await ctx.route('https://cdn.jsdelivr.net/**', r => r.abort());
  const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message));
  await p.addInitScript(who + fs.readFileSync('mock_live.js', 'utf8'));
  await p.goto('file://' + process.cwd() + '/math-quiz.html'); await p.waitForTimeout(1500);
  if (await p.isVisible('#regName')) { await p.fill('#regName', 'Minh Anh'); await p.fill('#regClass', '8A').catch(() => {}); if (await p.isVisible('#regSchool')) await p.fill('#regSchool', 'THCS'); await p.click('#regSave'); await p.waitForTimeout(800); }
  if (await p.isVisible('#subjModal')) { await p.click('.subj-pick:has-text("Toán")'); await p.waitForTimeout(300); }
  await p.evaluate(() => { location.hash = 'learn'; }); await p.waitForTimeout(500); await p.click('#lnSeg button[data-s="kt"]'); await p.waitForTimeout(600);
  await p.click('#ktGrades button[data-g="8"]'); await p.waitForTimeout(600);
  return p;
}
(async () => {
  const b = await chromium.launch(); const out = {};
  // ---- học sinh ----
  const s = await page(b, `window.__MOCK={id:"u_hs",name:"Minh Anh",canEdit:false,owner:false};`);
  const u1 = await s.$('details.kt-unit'); await u1.evaluate(d => { d.closest('details.kt-ch').open = true; d.open = true; }); await s.waitForTimeout(800);
  out.bar = await s.$eval('details.kt-unit .ktp-bar', e => e.textContent).catch(() => 'NO BAR');
  out.bankMatch = await s.evaluate(() => { const H = window.__ktp; return H ? 'hook' : 'nohook'; });
  await s.click('details.kt-unit .ktp-bar button[data-a="go"]'); await s.waitForTimeout(800);
  let n = 0;
  for (; n < 6; n++) {
    if (await s.isVisible('.ktp-res')) break;
    if (await s.isVisible('#ktpBody button:has-text("Xem lời giải")')) { await s.click('#ktpBody button:has-text("Xem lời giải")'); await s.waitForTimeout(200); await s.click('#ktpBody button:has-text("Em làm đúng")'); }
    else if (await s.evaluate(() => !!window.__ktp.KTP.run.items[window.__ktp.KTP.run.i].cz)) { const k = await s.evaluate(() => window.__ktp.KTP.run.items[window.__ktp.KTP.run.i].ans); await s.click(`.ktp-opt >> nth=${k}`); }
    else if (await s.isVisible('.ktp-opt')) { await s.evaluate(() => { const R = window.__ktp.KTP.run, q = R.items[R.i].q, ord = [...document.querySelectorAll('.ktp-opt')]; /* chọn đúng */ ord.forEach(()=>{}); }); const idx = await s.evaluate(() => { const R = window.__ktp.KTP.run, q = R.items[R.i].q; return [...document.querySelectorAll('.ktp-opt')].findIndex(b => b.querySelector('span').textContent.replace(/\s/g,'') === (q.choices[q.answer]||'').replace(/\$/g,'').replace(/\s/g,'')); }); await s.click(`.ktp-opt >> nth=${Math.max(0, idx)}`); }
    else if (await s.isVisible('.ktp-tfr')) { const t = await s.evaluate(() => window.__ktp.KTP.run.items[window.__ktp.KTP.run.i].q.truth); for (let i = 0; i < t.length; i++) await s.click(`.ktp-tfr >> nth=${i} >> button:has-text("${t[i] ? 'Đúng' : 'Sai'}")`); await s.click('#ktpBody button:has-text("Kiểm tra")'); }
    else if (await s.isVisible('#ktpBody input')) { const a = await s.evaluate(() => window.__ktp.KTP.run.items[window.__ktp.KTP.run.i].q.answer); await s.fill('#ktpBody input', a); await s.click('#ktpBody button:has-text("Kiểm tra")'); }
    await s.waitForTimeout(400); await s.screenshot({ path: 'xp_out/ktp_q' + n + '.png' });
    await s.click('#ktpNext'); await s.waitForTimeout(500);
  }
  out.result = await s.$eval('.ktp-res', e => e.textContent).catch(() => 'NO RESULT');
  await s.screenshot({ path: 'xp_out/ktp_res.png' });
  await s.click('#ktpDone'); await s.waitForTimeout(800);
  out.badge = await s.$eval('details.kt-unit .kt-badge.ktp-ok', e => e.textContent).catch(() => 'no badge');
  out.chBadge = await s.$$eval('details.kt-ch > summary .ktp-ok', es => es.map(e => e.textContent)).catch(() => []);
  out.stored = await s.evaluate(() => JSON.stringify(window.__ktp.mine()).slice(0, 300));
  // ghép câu ngân hàng: thử mọi bài lớp 8 Toán
  out.items = await s.evaluate(() => window.__ktp.KTP.run ? 'run' : 'closed');
  await s.screenshot({ path: 'xp_out/ktp_after.png' });
  out.errsS = s.errs;
  // ---- giáo viên ----
  const t = await page(b, `window.__MOCK={id:"u_t",name:"Cô Mai",canEdit:true,owner:true};`);
  out.top = await t.$eval('.ktp-top', e => e.textContent.slice(0, 200)).catch(() => 'NO TOP');
  const tu = await t.$('details.kt-unit'); await tu.evaluate(d => { d.closest('details.kt-ch').open = true; d.open = true; }); await t.waitForTimeout(800);
  out.tbar = await t.$eval('details.kt-unit .ktp-bar', e => e.textContent).catch(() => 'NO BAR');
  await t.screenshot({ path: 'xp_out/ktp_teacher.png' });
  out.errsT = t.errs;
  console.log(JSON.stringify(out, null, 1)); await b.close();
})();
