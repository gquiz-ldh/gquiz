// Kiểm tra phía giáo viên: tiến độ lớp, cảnh báo bài yếu, giao bài. Dùng: node tktp3.js
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1100, height: 1100 } });
  await ctx.route('https://cdnjs.cloudflare.com/**', r => { const u = r.request().url(); const path = u.includes('/mathjax/') ? 'libs/mj/package/' + u.split('/mathjax/3.2.2/')[1] : null; if (!path) return r.abort(); r.fulfill({ path, contentType: 'application/javascript' }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  p.on('dialog', d => d.accept(d.message().includes('lớp nào') ? '8A' : '5'));
  await p.addInitScript(`window.__MOCK={id:"u_t",name:"Cô Mai",canEdit:true,owner:true};` + fs.readFileSync('mock_live.js', 'utf8'));
  await p.goto('file://' + process.cwd() + '/math-quiz.html'); await p.waitForTimeout(1500);
  if (await p.isVisible('#regName')) { await p.fill('#regName', 'Cô Mai'); await p.fill('#regClass', '8A').catch(() => {}); if (await p.isVisible('#regSchool')) await p.fill('#regSchool', 'THCS'); await p.click('#regSave'); await p.waitForTimeout(800); }
  if (await p.isVisible('#subjModal')) { await p.click('.subj-pick:has-text("Toán")'); await p.waitForTimeout(300); }
  await ctx.route('https://cdn.jsdelivr.net/**', r => r.abort()).catch(()=>{}); await p.evaluate(() => { location.hash = 'learn'; }); await p.waitForSelector('#lnSeg button[data-s="kt"]', { state: 'visible', timeout: 15000 }).catch(async () => { await p.evaluate(() => { location.hash = ''; location.hash = 'learn'; }); await p.waitForTimeout(1500); });
  await p.click('#lnSeg button[data-s="kt"]'); await p.waitForTimeout(600);
  await p.evaluate(() => {
    const k = "Toán|8|8:1:1", k2 = "Toán|8|8:0:0";
    const mk = (id, name, cls, ok) => ({ id, name, cls, t: {}, kt: { [k]: { ok: ok ? 1 : 0, weak: ok ? 0 : 1, last: [ok ? 5 : 2, 5] }, [k2]: { ok: 1, last: [2, 2] } } });
    window.__ktp.skAll([mk("a", "An", "8A", 1), mk("b", "Bình", "8A", 0), mk("c", "Chi", "8A", 0), mk("d", "Dũng", "8A", 0), mk("e", "Hà", "8B", 1)]);
  });
  await p.click('#ktGrades button[data-g="8"]'); await p.waitForTimeout(800);
  const r = {};
  r.top = await p.$eval('.ktp-top', e => e.textContent.replace(/\s+/g, ' ').slice(0, 300)).catch(() => 'none');
  r.badges = await p.$$eval('details.kt-unit .ktp-cls', es => es.map(e => e.textContent));
  await p.selectOption('#ktpCls', '8A'); await p.waitForTimeout(600);
  r.badges8A = await p.$$eval('details.kt-unit .ktp-cls', es => es.map(e => e.textContent));
  const u = (await p.$$('details.kt-unit'))[4];
  await u.evaluate(d => { d.closest('details.kt-ch').open = true; d.open = true; }); await p.waitForTimeout(700);
  r.info = await p.$eval('details.kt-unit[open] .ktp-cls-info', e => e.textContent).catch(() => 'none');
  await p.click('details.kt-unit[open] button[data-a="asg"]'); await p.waitForTimeout(1500);
  await p.evaluate(() => { const k = "Toán|8|8:1:1"; window.__ktp.skAll([{ id: "a", name: "An", cls: "8A", kt: { [k]: { ok: 1 } } }, { id: "b", name: "Bình", cls: "8A", kt: {} }]); }); await p.selectOption('#ktpCls', '8A'); await p.waitForTimeout(600);
  r.asg = await p.$eval('.ktp-asg', e => e.textContent.replace(/\s+/g, ' ')).catch(() => 'none');
  await p.screenshot({ path: 'xp_out/ktp_t.png' });
  r.errs = errs; console.log(JSON.stringify(r, null, 1)); await b.close();
})();
