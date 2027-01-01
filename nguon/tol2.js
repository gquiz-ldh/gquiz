// Kiểm tra v125: học sinh tài khoản lớp nhắn tin + link vào lớp (#lop=…). Dùng (trong nguon/): node tol2.js
const { chromium } = require('playwright'); const fs = require('fs'); const crypto = require('crypto');
const FILE = process.argv[2] || (__dirname + '/math-quiz.html'), OUT = process.env.OUT || '/tmp';
// chạy qua http://127.0.0.1 (localStorage của file:// giữa hai trang đôi khi không đồng bộ)
const srv = require('http').createServer((q, res) => { res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' }); fs.createReadStream(FILE).pipe(res); });
const W = (p, ms = 600) => p.waitForTimeout(ms);
(async () => {
  await new Promise(ok => srv.listen(0, '127.0.0.1', ok)); const URL0 = 'http://127.0.0.1:' + srv.address().port + '/';
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1200, height: 1000 } });
  await ctx.route('https://cdnjs.cloudflare.com/**', r => { const u = r.request().url(); const path = u.includes('/mathjax/') ? __dirname + '/libs/mj/package/' + u.split('/mathjax/3.2.2/')[1] : null; if (!path) return r.abort(); r.fulfill({ path, contentType: 'application/javascript' }); });
  await ctx.route('https://cdn.jsdelivr.net/**', r => r.request().url().includes('qrcode-generator') ? r.fulfill({ path: __dirname + '/libs/qr/package/qrcode.js', contentType: 'application/javascript' }) : r.abort());
  const mock = fs.readFileSync(__dirname + '/kiem-thu/mock-claude.js', 'utf8'), errs = [], r = {};
  async function open(who, name, cls, hash = '', pre = '') { const noReg = !!pre;
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message)); p.__log = [];  p.on('console', m => p.__log.push(m.type() + ':' + m.text().slice(0, 150))); p.on('dialog', d => d.accept());
    await p.addInitScript(pre + who + mock); await p.goto(URL0 + hash); await W(p, 1800);
    if (!noReg && await p.isVisible('#regName')) { await p.fill('#regName', name); await p.fill('#regClass', cls).catch(() => {}); if (await p.isVisible('#regSchool')) await p.fill('#regSchool', 'THCS Thuận Bắc'); await p.click('#regSave'); await W(p, 800); }
    if (await p.isVisible('#subjModal')) { await p.click('.subj-pick:has-text("Toán")'); await W(p, 300); }
    return p;
  }
  const t = await open(`window.__MOCK={id:"u_t",name:"Cô Mai",canEdit:true,owner:true};`, 'Cô Mai', '');
  await t.click('#tab-online'); await W(t, 800);
  // GV tạo tài khoản lớp hs8a (mật khẩu 1234) trực tiếp trong dữ liệu giả
  const salt = crypto.randomBytes(16).toString('hex'), hash = crypto.pbkdf2Sync('1234', Buffer.from(salt, 'hex'), 150000, 32, 'sha256').toString('hex');
  await t.evaluate(async ([salt, hash]) => { const d = await window.claude.use('db'); await d.doc('accounts/hs8a').set({ name: 'Trần Bảo', cls: '8A', school: 'THCS Thuận Bắc', salt, hash }); }, [salt, hash]);
  // GV mở buổi học, tạo phòng video riêng, lấy link vào lớp
  await t.fill('#olFCls', '8A'); await t.fill('#olFTitle', 'Hằng đẳng thức'); await t.click('#olJitsi'); r.jitsi = await t.inputValue('#olFLink');
  await t.click('#olStart'); await W(t, 1200);
  await t.click('#olLinkB'); await W(t, 800); r.link = await t.inputValue('#olLinkIn'); r.qrDrawn = await t.evaluate(() => { const c = document.getElementById('olQr'); const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let dark = 0, white = 0; for (let i = 0; i < d.length; i += 4) { if (d[i + 3] > 200 && d[i] < 60) dark++; if (d[i] > 240) white++; } return dark + ' đen / ' + white + ' trắng'; });
  await t.screenshot({ path: OUT + '/ol2_t_link.png' });
  const sid = r.link.split('#lop=')[1];
  // HS tài khoản lớp mở link (máy dùng tài khoản Claude u_dev, chưa đăng ký hồ sơ)
  const snapDb = await t.evaluate(() => localStorage.getItem('__mockdb'));
  const s = await open(`window.__MOCK={id:"u_dev",name:"Máy lớp",canEdit:false,owner:false};`, 'x', '', '#lop=' + sid, `localStorage.setItem("gquiz-local-session","hs8a"); if (!localStorage.getItem("__mockdb")) localStorage.setItem("__mockdb", ${JSON.stringify(snapDb)});`);
  await W(s, 2500);
  r.sView = await s.evaluate(() => !document.getElementById('view-online').hidden);
  r.sHash = await s.evaluate(() => location.hash);
  r.sJoined = await s.textContent('#olHT').catch(() => 'not joined');
  await W(t, 1800); r.tPeople = await t.textContent('#olPeople').then(x => x.replace(/\s+/g, ' ').slice(0, 80));
  // HS tài khoản lớp nhắn riêng
  try { await s.waitForSelector('#olToDm', { state: 'visible', timeout: 60000 }); } catch (e) { console.log('LOG', JSON.stringify(s.__log.filter(x => !x.includes('ERR_FAILED')).slice(0, 30))); console.log('DBG', await s.evaluate(() => JSON.stringify({ la: localStorage.getItem('gquiz-local-session'), role: (document.getElementById('acctRole')||{}).textContent, la2: !document.getElementById('localAuth').hidden, auth: (document.getElementById('authTitle')||{}).textContent, cu: window.__ol && __ol.OL.cu, seg: __ol && __ol.OL.seg, joined: __ol && __ol.OL.joined, has: !!document.getElementById('olToDm'), body: document.getElementById('olBody').textContent.slice(0, 200) }))); }
  await s.click('#olToDm'); await W(s, 1500);
  r.sDmNote = await s.textContent('#olBody').then(x => x.includes('tài khoản lớp'));
  await s.fill('#olDmIn', 'Em là Bảo, em xin nghỉ buổi chiều ạ'); await s.click('#olDmSend'); await W(t, 2000);
  r.tBadge = await t.textContent('#olBadge');
  await t.click('#olSeg button[data-s="msg"]'); await W(t, 900); r.tThreads = await t.textContent('#olThreads').then(x => x.replace(/\s+/g, ' ').slice(0, 100));
  await t.click('#olThreads [data-th]'); await W(t, 800); await t.fill('#olDmIn', 'Cô đồng ý, em nhớ xem lại bài nhé'); await t.click('#olDmSend'); await W(s, 2000);
  r.sThread = await s.textContent('#olThread').then(x => x.replace(/\s+/g, ' ').slice(0, 140));
  r.tUnreadAfter = await t.textContent('#olBadge');
  // bảo mật: HS tài khoản lớp không đọc được mục lục dmx và hộp thư người khác
  r.sec = await s.evaluate(async () => { const d = await window.claude.use('db'); const a = await d.collection('dmx').get(); const leak = a.docs.some(x => JSON.stringify(x.data()).includes('nghỉ')); let other = 'chặn'; try { await d.doc('dm/u_t').get(); other = 'đọc được'; } catch (e) {} return { dmx: a.size, dmxLeak: leak, other }; });
  // GV nhắn trước cho HS tài khoản lớp từ danh sách điểm danh
  await t.click('#olSeg button[data-s="live"]'); await W(t, 900);
  r.tEnvelope = await t.$$eval('#olPeople button[data-dm]', e => e.map(x => x.dataset.dm + '|' + x.dataset.cu));
  await t.screenshot({ path: OUT + '/ol2_t_msg.png' }); await s.click('#olSeg button[data-s="msg"]'); await W(s, 800); await s.screenshot({ path: OUT + '/ol2_s_msg.png' });
  r.errs = errs; console.log(JSON.stringify(r, null, 1)); await b.close(); srv.close();
})();
