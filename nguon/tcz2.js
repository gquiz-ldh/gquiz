// Thống kê số câu luyện mỗi bài (mọi môn/lớp) + mẫu câu. Dùng: node tcz2.js
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext();
  await ctx.route('https://cdnjs.cloudflare.com/**', r => r.abort()); await ctx.route('https://cdn.jsdelivr.net/**', r => r.abort());
  const p = await ctx.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
  await p.addInitScript(`window.__MOCK={id:"u_t",name:"Cô Mai",canEdit:true,owner:true};` + fs.readFileSync('mock_live.js', 'utf8'));
  await p.goto('file://' + process.cwd() + '/math-quiz.html'); await p.waitForTimeout(1500);
  const r = await p.evaluate(() => {
    const H = window.__ktp, out = [], hist = [0, 0, 0, 0, 0, 0], kinds = { cz: 0, num: 0, ess: 0 }; let units = 0;
    for (const s of ["Toán", "Vật lí", "Hoá học", "Sinh học", "Tiếng Anh", "Lịch sử", "Ngữ văn", "Khoa học tự nhiên", "Địa lí", "Giáo dục công dân", "Tin học", "Công nghệ", "Lịch sử và Địa lí"]) {
      H.set(s); const all = H.kts();
      for (const g of Object.keys(all)) for (const c0 of all[g]) { const c = { ...c0, units: c0.u || [] }; for (const u of c.units) { units++; const it = H.items(u, c); hist[Math.min(5, it.length)]++; it.forEach((x) => x.cz ? kinds.cz++ : x.num ? kinds.num++ : kinds.ess++);
        const z = it.find((x) => x.cz), n = it.find((x) => x.num);
        if (z && Math.random() < 0.01) out.push("CZ " + s + " " + g + " | " + z.stem.replace(/<[^>]+>/g, "").slice(0, 120) + " => " + z.ans);
        if (n && Math.random() < 0.04) out.push("NUM " + s + " " + g + " | " + n.num.stem.replace(/<[^>]+>/g, "").slice(0, 100) + " => " + n.num.shown); } }
    }
    return { units, hist, kinds, out };
  });
  console.log(r.units, JSON.stringify(r.hist), JSON.stringify(r.kinds)); r.out.slice(0, 26).forEach((x) => console.log(x)); await b.close();
})();
