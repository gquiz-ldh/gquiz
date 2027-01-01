// Kiểm tra "đọc xong luyện ngay" trong Sổ tay. Dùng: node tktp.js
const { chromium } = require('playwright'); const fs = require('fs');
async function page(b, who) {
  const ctx = await b.newContext({ viewport: { width: 1100, height: 1000 } });
  await ctx.route('https://cdnjs.cloudflare.com/**', r => { const u = r.request().url(); const path = u.includes('/mathjax/') ? __dirname + '/libs/mj/package/' + u.split('/mathjax/3.2.2/')[1] : null; if (!path) return r.abort(); r.fulfill({ path, contentType: 'application/javascript' }); });
  await ctx.route('https://cdn.jsdelivr.net/**', r => r.abort());
  const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message));
  await p.addInitScript(who + fs.readFileSync(__dirname + '/kiem-thu/mock-claude.js', 'utf8'));
  await p.goto('file://' + process.cwd() + '/math-quiz.html'); await p.waitForTimeout(1500);
  if (await p.isVisible('#regName')) { await p.fill('#regName', 'Minh Anh'); await p.fill('#regClass', '8A').catch(() => {}); if (await p.isVisible('#regSchool')) await p.fill('#regSchool', 'THCS'); await p.click('#regSave'); await p.waitForTimeout(800); }
  if (await p.isVisible('#subjModal')) { await p.click('.subj-pick:has-text("Toán")'); await p.waitForTimeout(300); }
  await p.evaluate(() => { location.hash = 'learn'; }); await p.waitForTimeout(500); await p.click('#lnSeg button[data-s="kt"]'); await p.waitForTimeout(600);
  await p.click('#ktGrades button[data-g="' + (process.env.G||'8') + '"]'); await p.waitForTimeout(600);
  return p;
}
(async () => {
  const b = await chromium.launch(); const out = {};
  // ---- học sinh ----
  const s = await page(b, `window.__MOCK={id:"u_hs",name:"Minh Anh",canEdit:false,owner:false};`);
  const u1 = (await s.$$('details.kt-unit'))[+process.env.NTH||0]; await u1.evaluate(d => { d.closest('details.kt-ch').open = true; d.open = true; }); await s.waitForTimeout(800);
  out.bar = await s.$eval('details.kt-unit[open] .ktp-bar', e => e.textContent).catch(() => 'NO BAR');
  out.bankMatch = await s.evaluate(() => { const H = window.__ktp; return H ? 'hook' : 'nohook'; });
  await s.click('details.kt-unit[open] .ktp-bar button[data-a="go"]'); await s.waitForTimeout(800);
  let n = 0; out.kinds = []; out.hintBtn = 0; out.wrongCheck = null;
  for (; n < 6; n++) {
    if (await s.isVisible('.ktp-res')) break;
    const it = await s.evaluate(() => { const R = window.__ktp.KTP.run, x = R.items[R.i]; return { cz: !!x.cz, num: x.num ? x.num.shown : null, ans: x.ans || null }; });
    out.kinds.push(it.cz ? 'cz' : it.num ? 'num' : 'ess');
    if (await s.isVisible('#ktpBody button:has-text("Gợi ý")')) out.hintBtn++;
    for (let h = 0; h < 3; h++) if (await s.isVisible('#ktpBody button:has-text("Gợi ý")')) { await s.click('#ktpBody button:has-text("Gợi ý")'); await s.waitForTimeout(200); }
    await s.screenshot({ path: (process.env.OUT || '/tmp') + '/ktp_hint' + n + '.png' });
    if (it.cz) { const typed = n === 0 ? 'xxxx' : it.ans.normalize('NFD').replace(/[\u0300-\u036f]/g, ''); await s.fill('#ktpBody input', typed); await s.click('#ktpBody button:has-text("Kiểm tra")'); if (n === 0) out.wrongCheck = await s.$eval('.ktp-fb', e => e.textContent.slice(0, 80)); }
    else if (it.num) { await s.fill('#ktpBody input', it.num); await s.click('#ktpBody button:has-text("Kiểm tra")'); }
    else { await s.click('#ktpBody button:has-text("Xem lời giải")'); await s.waitForTimeout(200); await s.click('#ktpBody button:has-text("Em làm đúng")'); }
    await s.waitForTimeout(400); await s.screenshot({ path: (process.env.OUT || '/tmp') + '/ktp_q' + n + '.png' });
    await s.click('#ktpNext'); await s.waitForTimeout(500);
  }
  out.result = await s.$eval('.ktp-res', e => e.textContent).catch(() => 'NO RESULT');
  await s.screenshot({ path: (process.env.OUT || '/tmp') + '/ktp_res.png' });
  await s.click('#ktpDone'); await s.waitForTimeout(800);
  out.badge = await s.$$eval('details.kt-unit .kt-badge.ktp-ok', es => es.length).then(x=>x).catch(()=>0); // , e => e.textContent).catch(() => 'no badge');
  out.chBadge = await s.$$eval('details.kt-ch > summary .ktp-ok', es => es.map(e => e.textContent)).catch(() => []);
  out.stored = await s.evaluate(() => JSON.stringify(window.__ktp.mine()).slice(0, 300));
  // ghép câu ngân hàng: thử mọi bài lớp 8 Toán
  out.items = await s.evaluate(() => window.__ktp.KTP.run ? 'run' : 'closed');
  await s.screenshot({ path: (process.env.OUT || '/tmp') + '/ktp_after.png' });
  out.errsS = s.errs;
  // ---- giáo viên ----
  const t = await page(b, `window.__MOCK={id:"u_t",name:"Cô Mai",canEdit:true,owner:true};`);
  out.top = await t.$eval('.ktp-top', e => e.textContent.slice(0, 200)).catch(() => 'NO TOP');
  const tu = await t.$('details.kt-unit'); await tu.evaluate(d => { d.closest('details.kt-ch').open = true; d.open = true; }); await t.waitForTimeout(800);
  out.tbar = await t.$eval('details.kt-unit .ktp-bar', e => e.textContent).catch(() => 'NO BAR');
  await t.screenshot({ path: (process.env.OUT || '/tmp') + '/ktp_teacher.png' });
  out.errsT = t.errs;
  console.log(JSON.stringify(out, null, 1)); await b.close();
})();
