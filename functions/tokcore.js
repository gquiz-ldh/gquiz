/* GQUIZ – lõi xử lý token chạy trên máy chủ (Cloud Functions). Dùng chung cho bản thử nghiệm cục bộ.
   io: { get(path) -> data|null, set(path, data), update(path, data), now() }  – mọi lần đọc phải xong trước khi ghi. */
"use strict";
const FREE_T = 1000, FREE_S = 100, EARN_CAP = 1000, EARN_MAX = 20, SHARE = 0.8, TIME_MAX = 2, MAX_QS = 300;
const SHOP = {
  skin: { gold: 150, ice: 150, fire: 150, ninja: 150, candy: 150, forest: 150 },
  gun: { "g-gold": 120, "g-red": 120, "g-jade": 120, "g-pink": 120, "g-white": 120, "g-camo": 150, "g-tiger": 150, "g-galaxy": 180, "g-neon": 180, "g-rainbow": 200, "g-diamond": 200 },
  knife: { "k-gold": 120, "k-fire": 120, "k-ice": 120, "k-purple": 120 },
};
const NAMES = { gold: "Hoàng kim", ice: "Băng giá", fire: "Rồng lửa", ninja: "Ninja đêm", candy: "Kẹo ngọt", forest: "Rừng xanh", "g-gold": "Súng vàng", "g-red": "Súng đỏ thẫm", "g-jade": "Súng ngọc", "g-pink": "Súng hồng", "g-white": "Súng trắng tuyết", "g-camo": "Rằn ri", "g-tiger": "Hổ vằn", "g-galaxy": "Thiên hà", "g-neon": "Neon", "g-rainbow": "Cầu vồng", "g-diamond": "Kim cương", "k-gold": "Dao vàng", "k-fire": "Dao lửa", "k-ice": "Dao băng", "k-purple": "Dao tím" };
const AMMO = { price: 10 }, TIME = { price: 30, min: 30 };
const r1 = (x) => Math.round((+x || 0) * 10) / 10;
const fail = (code, msg) => Object.assign(new Error(msg), { code, user: msg });
const vnDay = (ms) => { const d = new Date(ms + 7 * 3600e3); return d.getUTCFullYear() * 10000 + (d.getUTCMonth() + 1) * 100 + d.getUTCDate(); };
const str = (v, n) => String(v == null ? "" : v).slice(0, n);
const logOf = (w, d, why, now) => [{ t: now, d: r1(d), why: str(why, 80) }, ...((w && w.log) || [])].slice(0, 40);
const bal = (w) => r1((+w.free || 0) + (+w.bonus || 0) + (+w.paid || 0));

async function who(uid, io) {
  const t = await io.get("teachers/" + uid);
  return { teacher: !!t, admin: !!t && !("by" in t) };
}
function fresh(uid, name, me, now) {
  const t = vnDay(now);
  return { uid, name: str(name, 60), role: me.teacher ? "teacher" : "student", day: t, free: me.teacher ? FREE_T : FREE_S, bonus: 0, paid: 0, earnDay: t, earnToday: 0, earned: 0, spent: 0, items: [], equip: {}, ammo: 0, useAmmo: false, xday: 0, xmin: 0, log: [], createdAt: now, at: now };
}
function daily(w, me, now) {
  const t = vnDay(now);
  if (w.day !== t) { w.day = t; w.free = me.teacher ? FREE_T : FREE_S; }
  if (me.teacher && (+w.qv || 0) < 2) { w.free = Math.max(+w.free || 0, FREE_T); w.qv = 2; }
  return w;
}
/* lì xì Tết: cùng công thức với trang web và firestore.rules (SHA-256 của uid:ngày) */
const LX_FROM = 20261229, LX_TO = 20270215, LX_TIERS = [[5, 1434], [10, 2458], [20, 3072], [30, 3482], [50, 3768], [80, 3932], [100, 4034], [150, 4075], [200, 4096]];
function lxAmount(uid, day) { const h = require("crypto").createHash("sha256").update(uid + ":" + day + ":gquiz-lixi").digest("hex"); const r = parseInt(h.slice(0, 3), 16); return LX_TIERS.find(([, c]) => r < c)[0]; }
function take(w, n) {
  let left = n; const k3 = ["free", "bonus", "paid"];
  for (const k of k3) { const t = Math.min(+w[k] || 0, left); w[k] = r1((+w[k] || 0) - t); left = r1(left - t); }
  w.spent = r1((+w.spent || 0) + n);
}
const invOf = (uid, w) => ({ uid, items: w.items || [], ammo: +w.ammo || 0 });
const qCost = (q) => (q && q.type === "essay" ? 2 : 1);

/* Mỗi lệnh trả về { w } (ví sau khi xử lý) cộng thêm dữ liệu riêng */
async function handle(uid, name, action, data, io) {
  if (!uid) throw fail("unauthenticated", "Bạn cần đăng nhập");
  data = data || {};
  const now = io.now(), today = vnDay(now);
  const me = await who(uid, io);
  const wPath = "wallets/" + uid;
  const cur = await io.get(wPath);
  const w = daily(cur ? { ...cur } : fresh(uid, name, me, now), me, now);
  if (name && !w.name) w.name = str(name, 60);
  const out = {};
  const save = (extraInv) => { w.at = now; io.set(wPath, w); if (extraInv || !cur) io.set("inv/" + uid, invOf(uid, w)); };

  switch (action) {
    case "sync": {
      // nhận các phần token chia từ trước khi có máy chủ (tokentx chưa nhận)
      const pend = (await io.query("tokentx", "to", "==", uid)).filter((x) => x.data.claimed === false && +x.data.amount > 0).slice(0, 100);
      let got = 0;
      for (const x of pend) { got = r1(got + (+x.data.amount)); io.update("tokentx/" + x.id, { claimed: true, claimedAt: now }); }
      if (got > 0) { w.bonus = r1((+w.bonus || 0) + got); w.earned = r1((+w.earned || 0) + got); w.log = logOf(w, got, "Nhận phần chia từ câu hỏi của bạn (80%)", now); out.got = got; }
      if (me.admin) {
        const ap = (await io.query("tokentx", "to", "==", "__admin")).filter((x) => x.data.claimed === false && +x.data.amount > 0).slice(0, 300);
        if (ap.length) {
          const a = (await io.get("wallets/__admin")) || { uid: "__admin", name: "Quản trị", bonus: 0, total: 0, log: [] };
          const s = r1(ap.reduce((t, x) => t + (+x.data.amount || 0), 0));
          for (const x of ap) io.update("tokentx/" + x.id, { claimed: true, claimedAt: now });
          io.set("wallets/__admin", { ...a, bonus: r1((+a.bonus || 0) + s), total: r1((+a.total || 0) + s), at: now, log: logOf(a, s, `Nhận 20% từ ${ap.length} lần dùng câu hỏi`, now) });
        }
      }
      save(true); break;
    }
    case "lixi": {
      if (me.teacher) throw fail("permission-denied", "Lì xì dành cho học sinh");
      if (today < LX_FROM || today > LX_TO) throw fail("failed-precondition", "Đã hết mùa lì xì Tết");
      if (w.lxDay === today) throw fail("already-exists", "Hôm nay em đã mở lì xì rồi, mai quay lại nhé");
      const n = lxAmount(uid, today);
      w.bonus = r1((+w.bonus || 0) + n); w.earned = r1((+w.earned || 0) + n); w.lxDay = today; w.lxLast = n; w.log = logOf(w, n, "🧧 Lì xì Tết", now); out.add = n;
      save(); break;
    }
    case "earn": {
      if (me.teacher) throw fail("permission-denied", "Chỉ học sinh mới nhận token thưởng");
      let n = Math.floor(+data.n || 0); if (!(n > 0)) throw fail("invalid-argument", "Số token không hợp lệ");
      n = Math.min(n, EARN_MAX);
      // chống gọi dồn: tối đa 8 lần thưởng mỗi phút
      const recent = (w.earnTimes || []).filter((t) => now - t < 60e3);
      if (recent.length >= 8) throw fail("resource-exhausted", "Nhận thưởng quá nhanh, thử lại sau ít phút");
      const prev = w.earnDay === today ? +w.earnToday || 0 : 0, add = Math.min(n, EARN_CAP - prev);
      out.add = Math.max(0, add);
      if (add > 0) { w.bonus = r1((+w.bonus || 0) + add); w.earnDay = today; w.earnToday = prev + add; w.earned = r1((+w.earned || 0) + add); w.earnTimes = [...recent, now]; w.log = logOf(w, add, data.why, now); }
      else out.cap = true;
      save(); break;
    }
    case "payqs": {
      // giáo viên dùng câu hỏi của giáo viên khác trên ngân hàng chung: 1 token/câu, tự luận 2; 80% cho người đăng, 20% quản trị
      if (!me.teacher) throw fail("permission-denied", "Chỉ giáo viên mới dùng câu hỏi ngân hàng chung");
      const ids = [...new Set((Array.isArray(data.qids) ? data.qids : []).map((x) => str(x, 120)).filter(Boolean))].slice(0, MAX_QS);
      const qs = await io.getMany(ids.map((id) => "questions/" + id));
      const by = new Map(); let n = 0;
      qs.forEach((q, i) => { if (!q || q.common !== true || !q.by || q.by === uid) return; const c = qCost(q); n += c; const s = by.get(q.by) || { n: 0, name: q.byName || "" }; s.n += c; by.set(q.by, s); });
      out.n = n;
      if (!n || me.admin) { save(); break; }
      if (bal(w) < n) throw fail("failed-precondition", `Không đủ token: cần ${n}, còn ${bal(w)}`);
      const rec = [];
      for (const [to, s] of by) rec.push({ to, s, w: await io.get("wallets/" + to) });
      const admW = (await io.get("wallets/__admin")) || { uid: "__admin", name: "Quản trị", bonus: 0, total: 0, log: [] };
      take(w, n); w.log = logOf(w, -n, data.why, now);
      const sid = now.toString(36) + Math.random().toString(36).slice(2, 8), why = str(data.why, 80);
      let given = 0; const sp = { sid, from: uid, fromName: str(name, 60), n, why, at: now, k: rec.length, srv: true };
      rec.forEach((r, i) => {
        const amt = r1(r.s.n * SHARE); given = r1(given + amt);
        sp["to" + i] = r.to; sp["amt" + i] = amt; sp["nm" + i] = str(r.s.name, 60);
        if (amt > 0) {
          const rw = r.w ? { ...r.w } : { uid: r.to, name: r.s.name || "", day: 0, free: 0, bonus: 0, paid: 0, earned: 0, log: [] };
          rw.bonus = r1((+rw.bonus || 0) + amt); rw.earned = r1((+rw.earned || 0) + amt); rw.at = now;
          rw.log = logOf(rw, amt, `${name || "Giáo viên"} dùng ${r.s.n} token câu hỏi của bạn (80%)`, now);
          io.set("wallets/" + r.to, rw);
          io.set(`tokentx/${sid}_${i}`, { sid, k: i, to: r.to, toName: str(r.s.name, 60), from: uid, fromName: str(name, 60), n: r.s.n, amount: amt, why, claimed: true, claimedAt: now, at: now });
        }
      });
      sp.adm = r1(n - given);
      if (sp.adm > 0) {
        io.set("wallets/__admin", { ...admW, bonus: r1((+admW.bonus || 0) + sp.adm), total: r1((+admW.total || 0) + sp.adm), at: now, log: logOf(admW, sp.adm, `20% từ ${name || "giáo viên"}: ${why}`, now) });
        io.set(`tokentx/${sid}_m`, { sid, k: "m", to: "__admin", from: uid, fromName: str(name, 60), n, amount: sp.adm, why, claimed: true, claimedAt: now, at: now });
      }
      io.set("tokspend/" + sid, sp);
      w.lastSpend = sid; w.lastSpendAmt = n;
      save(); break;
    }
    case "buy": {
      const kind = str(data.kind, 10), id = str(data.id, 30);
      let price, apply;
      if (kind === "ammo") { price = AMMO.price; apply = () => { w.ammo = (+w.ammo || 0) + 1; w.useAmmo = true; }; }
      else if (kind === "time") {
        if (me.teacher) throw fail("failed-precondition", "Giáo viên không bị giới hạn giờ chơi");
        const x = w.xday === today ? +w.xmin || 0 : 0;
        if (x >= TIME_MAX * TIME.min) throw fail("failed-precondition", `Mỗi ngày chỉ mua thêm giờ tối đa ${TIME_MAX} lần`);
        price = TIME.price; apply = () => { w.xday = today; w.xmin = x + TIME.min; };
      } else {
        price = SHOP[kind] && SHOP[kind][id]; if (!price) throw fail("invalid-argument", "Vật phẩm không có trong cửa hàng");
        if ((w.items || []).includes(id)) throw fail("already-exists", "Bạn đã có vật phẩm này");
        apply = () => { w.items = [...(w.items || []), id]; w.equip = { ...(w.equip || {}), [kind]: id }; };
      }
      if (!me.admin) {
        if (bal(w) < price) throw fail("failed-precondition", `Không đủ token: cần ${price}, còn ${bal(w)}`);
        take(w, price);
        w.log = logOf(w, -price, kind === "ammo" ? "Mua gói đạn đầu trận" : kind === "time" ? "Thêm 30 phút chơi Đấu súng 3D" : "Mua " + (NAMES[id] || id), now);
      }
      apply(); save(true); break;
    }
    case "equip": {
      const kind = str(data.kind, 10), id = str(data.id, 30);
      if (!SHOP[kind]) throw fail("invalid-argument", "Loại vật phẩm không hợp lệ");
      const e = { ...(w.equip || {}) };
      if (!id || e[kind] === id) delete e[kind];
      else { if (!(w.items || []).includes(id)) throw fail("failed-precondition", "Bạn chưa có vật phẩm này"); e[kind] = id; }
      w.equip = e; save(); break;
    }
    case "useammo": { w.useAmmo = !!data.on && (+w.ammo || 0) > 0; save(); break; }
    case "matchstart": {
      if (w.useAmmo && (+w.ammo || 0) > 0) { w.ammo = (+w.ammo || 0) - 1; w.useAmmo = w.ammo > 0; out.used = true; }
      save(true); break;
    }
    case "redeem": {
      const code = str(data.code, 20).toUpperCase().replace(/[^A-Z0-9]/g, "");
      if (code.length !== 8) throw fail("invalid-argument", "Mã nạp gồm 8 ký tự");
      const cid = code.slice(0, 4) + "-" + code.slice(4), c = await io.get("tcodes/" + cid);
      if (!c) throw fail("not-found", "Mã nạp không đúng");
      if (c.usedBy) throw fail("already-exists", "Mã này đã được dùng");
      const v = +c.value || 0;
      io.update("tcodes/" + cid, { usedBy: uid, usedName: str(name, 60), usedAt: now });
      w.paid = r1((+w.paid || 0) + v); w.lastCode = cid; w.log = logOf(w, v, "Nạp mã " + cid, now); out.value = v;
      save(); break;
    }
    case "decide": {
      if (!me.admin) throw fail("permission-denied", "Chỉ quản trị mới duyệt nạp");
      const tid = str(data.id, 60), t = await io.get("topups/" + tid);
      if (!t) throw fail("not-found", "Không tìm thấy yêu cầu nạp");
      if (t.status !== "pending") throw fail("failed-precondition", "Yêu cầu này đã được xử lý");
      if (!data.ok) { io.update("topups/" + tid, { status: "no", doneBy: uid, doneAt: now }); save(); break; }
      const tw = t.uid === uid ? w : await io.get("wallets/" + t.uid);
      const x = t.uid === uid ? w : (tw ? { ...tw } : { uid: t.uid, name: t.name || "", day: 0, free: 0, bonus: 0, paid: 0, log: [] });
      const tk = +t.tokens || 0;
      x.paid = r1((+x.paid || 0) + tk); x.lastTopup = tid; x.at = now; x.log = logOf(x, tk, `Nạp ${(+t.vnd || 0).toLocaleString("vi-VN")} đ (${t.ref || ""})`, now);
      io.update("topups/" + tid, { status: "ok", doneBy: uid, doneAt: now });
      if (t.uid !== uid) io.set("wallets/" + t.uid, x);
      out.tokens = tk; save(); break;
    }
    default: throw fail("invalid-argument", "Lệnh không hợp lệ");
  }
  out.w = w;
  return out;
}
if (typeof module !== "undefined") module.exports = { handle, vnDay, SHOP };
if (typeof window !== "undefined") window.GQ_TOKCORE = { handle, vnDay };
