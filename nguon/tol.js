// Kiểm tra Lớp online: 1 giáo viên + 1 học sinh trên cùng dữ liệu giả. Dùng: node tol.js [file.html]
const { chromium } = require('playwright'); const fs = require('fs');
const FILE = process.argv[2] || (process.cwd() + '/math-quiz.html');
const W = (p, ms = 600) => p.waitForTimeout(ms);
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1200, height: 1000 } });
  await ctx.route('https://cdnjs.cloudflare.com/**', r => { const u = r.request().url(); const path = u.includes('/mathjax/') ? __dirname + '/libs/mj/package/' + u.split('/mathjax/3.2.2/')[1] : null; if (!path) return r.abort(); r.fulfill({ path, contentType: 'application/javascript' }); });
  await ctx.route('https://cdn.jsdelivr.net/**', r => r.abort());
  const mock = fs.readFileSync(__dirname + '/kiem-thu/mock-claude.js', 'utf8'), errs = [];
  async function open(who, name, cls) {
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message)); p.on('dialog', d => d.accept());
    await p.addInitScript(who + mock); await p.goto('file://' + FILE); await W(p, 1500);
    if (await p.isVisible('#regName')) { await p.fill('#regName', name); await p.fill('#regClass', cls).catch(() => {}); if (await p.isVisible('#regSchool')) await p.fill('#regSchool', 'THCS Thuận Bắc'); await p.click('#regSave'); await W(p, 800); }
    if (await p.isVisible('#subjModal')) { await p.click('.subj-pick:has-text("Toán")'); await W(p, 300); }
    await p.click('#tab-online'); await W(p, 800);
    return p;
  }
  const r = {};
  const t = await open(`window.__MOCK={id:"u_t",name:"Cô Mai",canEdit:true,owner:true};`, 'Cô Mai', '');
  const s = await open(`window.__MOCK={id:"u_hs",name:"Minh Anh",canEdit:false,owner:false};`, 'Minh Anh', '8A');
  r.sIdle = (await s.textContent('#olBody')).slice(0, 90);
  // GV mở buổi học
  await t.bringToFront(); await t.fill('#olFCls', '8A'); await t.fill('#olFTitle', 'Ôn tập đa thức'); await t.fill('#olFLink', 'https://meet.google.com/abc-defg-hij'); await t.click('#olStart'); await W(t, 1200);
  r.tHead = await t.textContent('#olHT');
  await W(s, 2500); r.sBadge = await s.textContent('#olBadge');
  r.sInvite = await s.textContent('#olBody').then(x => x.slice(0, 120));
  await s.click('button[data-join]'); await W(s, 1500);
  r.sVideo = await s.getAttribute('#olVid a', 'href').catch(() => null);
  await W(t, 1500); r.tPeople = await t.textContent('#olPCount');
  // bảng chung: văn bản có công thức
  await t.fill('#olTxt', 'Phân tích $x^2-4$ thành nhân tử'); await t.click('#olPutTxt'); await W(s, 1800);
  r.sBoard = await s.textContent('#olBoard').then(x => x.slice(0, 80));
  // câu hỏi nhanh, đáp án B
  await t.selectOption('#olPollAns', '1'); await t.fill('#olTxt', '$x^2-4=?$ A. (x-2)^2  B. (x-2)(x+2)'); await t.click('#olPoll'); await W(s, 1800);
  await s.click('.ol-poll >> nth=1'); await W(t, 1800);
  r.tStats = await t.textContent('#olStats').then(x => x.replace(/\s+/g, ' ').slice(0, 90));
  await t.click('#olReveal'); await W(s, 1800); r.sReveal = await s.textContent('.ol-mystat');
  // câu trong ngân hàng
  await t.evaluate(async () => { const d = await window.claude.use('db'); await d.doc('questions/olq1').set({ q: 'Kết quả phân tích $x^2-9$ là', choices: ['$(x-3)^2$', '$(x-3)(x+3)$', '$x(x-9)$', '$(x+9)(x-1)$'], answer: 1, subject: 'Toán', topic: 'Hằng đẳng thức', grade: 8, type: 'mc', common: true, explain: 'Hiệu hai bình phương.' }); }); await W(t, 1500);
  await t.fill('#olQSearch', 'phan tich'); await W(t, 500); r.bankHits = await t.$$eval('#olQList .ol-qrow', e => e.length);
  if (r.bankHits) { await t.click('#olQList .ol-qrow >> nth=0 >> button'); await W(s, 1800); r.sQ = await s.$$eval('#olBoard button, #olBoard input', e => e.length); await s.click('#olBoard .ktp-opt >> nth=1'); await W(t, 1800); r.tStatsQ = await t.textContent('#olStats').then(x => x.replace(/\s+/g, ' ').slice(0, 90)); }
  // giơ tay
  await s.click('#olHand'); await W(t, 1800); r.tHands = await t.textContent('.ol-hands').catch(() => 'none');
  await t.click('.ol-hands button[data-low]'); await W(s, 1800); r.sHandAfter = await s.textContent('#olHand');
  // trò chuyện
  await s.fill('#olChatIn', 'Em chào cô ạ'); await s.click('#olChatSend'); await W(t, 1800); r.tChat = await t.textContent('#olChat').then(x => x.slice(0, 60));
  await t.click('#olChatTg'); await W(s, 1800); r.sChatOff = await s.isVisible('#olChatOff');
  await t.screenshot({ path: (process.env.OUT || '/tmp') + '/ol_t_live.png' }); await s.screenshot({ path: (process.env.OUT || '/tmp') + '/ol_s_live.png' });
  // tin nhắn riêng
  await s.click('#olToDm'); await W(s, 800); await s.fill('#olDmIn', 'Thưa cô, bài 3 em chưa hiểu ạ'); await s.click('#olDmSend'); await W(t, 2000);
  r.tBadge = await t.textContent('#olBadge');
  await t.click('#olSeg button[data-s="msg"]'); await W(t, 800); r.tThreads = await t.textContent('#olThreads').then(x => x.slice(0, 80));
  await t.click('#olThreads [data-th]'); await W(t, 800); await t.fill('#olDmIn', 'Em xem lại ví dụ 2 trong sổ tay nhé'); await t.click('#olDmSend'); await W(t, 800);
  await t.fill('#olAnnTxt', 'Thứ Bảy học online lúc 8 giờ'); await t.click('#olAnnSend'); await W(s, 2000);
  r.sThread = await s.textContent('#olThread').then(x => x.slice(0, 120)); r.sAnn = await s.textContent('#olAnn').then(x => x.slice(0, 80));
  await t.screenshot({ path: (process.env.OUT || '/tmp') + '/ol_t_msg.png' }); await s.screenshot({ path: (process.env.OUT || '/tmp') + '/ol_s_msg.png' });
  // kết thúc
  await t.click('#olSeg button[data-s="live"]'); await W(t, 600); await t.click('#olEnd'); await W(t, 1500);
  r.tPast = await t.textContent('#olPast').then(x => x.slice(0, 120));
  await s.click('#olSeg button[data-s="live"]'); await W(s, 1500); r.sAfter = await s.textContent('#olBody').then(x => x.slice(0, 80));
  r.errs = errs; console.log(JSON.stringify(r, null, 1)); await b.close();
})();
