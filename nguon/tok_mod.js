/* ================= TOKEN: ví miễn phí mỗi ngày + tự kiếm thêm + nạp, tiêu token và chia 80/20 =================
   wallets/{uid}   { free (miễn phí, đặt lại lúc 0h giờ Việt Nam), bonus (tự kiếm thêm, giữ lại), paid (nạp, giữ lại), day, earnDay, earnToday,
                     items[], equip{skin,gun,knife}, ammo, useAmmo, xday, xmin, log[] }
   tokentx/{id}    phần chia cho người đăng câu hỏi (80%) và quản trị ("__admin", 20%); người nhận tự cộng vào ví khi mở ứng dụng
   topups/{id}     yêu cầu nạp bằng chuyển khoản, quản trị duyệt
   tcodes/{CODE}   mã nạp do quản trị tạo, dùng một lần
   Thứ tự tiêu: miễn phí → tự kiếm thêm → nạp. */
const TOK_FREE_T = 200, TOK_FREE_S = 100, TOK_EARN_CAP = 1000, TOK_VND = 10000, TOK_PER = 200, TOK_SHARE = 0.8, TOK_ROOM_MAX = 30;
const TOK_TIME_MAX = 2;   // mỗi ngày mua thêm giờ tối đa 2 lần (2 × 30 phút)
const TOK_PACKS = [10000, 20000, 50000, 100000, 200000];
const tokR1 = (x) => Math.round((+x || 0) * 10) / 10;
const tokFmt = (x) => tokR1(x).toLocaleString("vi-VN");
const TK = { uid: null, w: null, unsub: null, txUnsub: null, admUnsub: null, ready: null, readyRes: null, claiming: false, again: false, done: new Set(), admBusy: false, admAgain: false, adm: null, bank: null, mine: [], pend: [], codes: [] };
TK.ready = new Promise((r) => { TK.readyRes = r; });
function tokToday() { const d = new Date(Date.now() + 7 * 3600e3); return d.getUTCFullYear() * 10000 + (d.getUTCMonth() + 1) * 100 + d.getUTCDate(); }
const tokOn = () => !!(db && auth && auth.id && auth.role !== "guest" && auth.kind !== "offline" && !localMode);
const tokAdmin = () => { try { return amAdmin(); } catch (e) { return false; } };
const tokQuota = () => (isTeacher() ? TOK_FREE_T : TOK_FREE_S);
function tokNorm(w) {
  const t = tokToday(); w = { free: 0, bonus: 0, paid: 0, ...(w || {}) };
  if (w.day !== t) { w.day = t; w.free = tokQuota(); }
  return w;
}
const tokBal = (w) => tokR1((+w.free || 0) + (+w.bonus || 0) + (+w.paid || 0));
const tokLog = (w, d, why) => [{ t: Date.now(), d: tokR1(d), why: String(why || "").slice(0, 80) }, ...((w && w.log) || [])].slice(0, 40);
/* máy chủ từ chối ghi ví: thường do luật Firestore (firestore.rules) trên Firebase chưa được cập nhật bản mới */
function tokDenied() { if (TK.denied) return; TK.denied = true; TK.w = null; tokUi(); }
function tokDeniedMsg() {
  if (!FB) return "Tài khoản này chỉ có quyền xem trang nên chưa dùng được token.";
  return tokAdmin() || isTeacher() ? "Ví token chưa hoạt động: luật bảo mật Firestore trên Firebase chưa được cập nhật. Quản trị cần dán tệp firestore.rules mới vào Firebase Console → Firestore → Rules → Publish." : "Ví token chưa hoạt động. Em báo thầy cô quản trị cập nhật luật Firestore mới nhé.";
}
function tokPath() { return "wallets/" + auth.id; }
// bản công khai các vật phẩm đã mua: người khác (chủ phòng) đọc được, luật Firestore buộc khớp với ví
const tokInvOp = (w) => ({ path: "inv/" + auth.id, op: "set", data: { uid: auth.id, items: (w && w.items) || [], ammo: +(w && w.ammo) || 0 } });
async function tokInvSync() {
  if (TK.invOk || !TK.w || !tokOn()) return; TK.invOk = true;
  try { const d = await db.doc("inv/" + auth.id).get(), v = d.exists ? d.data() : null, w = TK.w;
    if (!v || JSON.stringify(v.items || []) !== JSON.stringify(w.items || []) || +v.ammo !== (+w.ammo || 0)) await writeMany([tokInvOp(w)]);
  } catch (e) { TK.invOk = false; }
}
async function tokWrite(patch, extraOps) {
  const ops = [{ path: tokPath(), op: "update", data: { ...patch, at: Date.now() } }, ...(extraOps || [])];
  if ("items" in patch || "ammo" in patch) { const nx = { ...TK.w, ...patch }; ops.push(tokInvOp(nx)); }
  await writeMany(ops);
  TK.w = { ...TK.w, ...patch }; tokUi();
}

/* ---- khởi động sau đăng nhập ---- */
async function tokInit() {
  tokUi();
  if (!tokOn()) return;
  if (TK.uid === auth.id && TK.unsub) return;
  tokStop(); TK.uid = auth.id;
  const ref = db.doc(tokPath());
  let first = true;
  TK.unsub = ref.onSnapshot((s) => {
    if (TK.uid !== auth.id) return;
    if (!s.exists) {
      if (!first) return; first = false;
      const t = tokToday(), w = { uid: auth.id, name: auth.name || "", role: isTeacher() ? "teacher" : "student", day: t, free: tokQuota(), bonus: 0, paid: 0, earnDay: t, earnToday: 0, items: [], equip: {}, ammo: 0, useAmmo: false, xday: 0, xmin: 0, log: [], createdAt: Date.now(), at: Date.now() };
      TK.w = w; tokUi(); TK.readyRes();
      ref.set(w).then(() => tokInvSync()).catch((e) => { if (permErr(e)) tokDenied(); });
      return;
    }
    first = false;
    TK.w = s.data() || {};
    if (TK.w.day !== tokToday()) { const n = tokNorm(TK.w); TK.w = n; ref.update({ day: n.day, free: n.free, at: Date.now() }).catch(() => {}); }
    tokUi(); TK.readyRes(); tokInvSync();
  }, (e) => { if (permErr(e)) tokDenied(); TK.readyRes(); });
  // phần token được chia khi giáo viên khác dùng câu hỏi của mình: tự cộng vào ô "tự kiếm thêm"
  TK.txUnsub = db.collection("tokentx").where("to", "==", auth.id).onSnapshot((snap) => { tokClaim(snap.docs.map((d) => ({ id: d.id, ...d.data() }))); }, () => {});
  setTimeout(tokAdminWatch, 1500);
  db.doc("meta/bank").onSnapshot((s) => { TK.bank = s.exists ? s.data() : null; if (!$("tokModal").hidden) tokModalRender(); }, () => {});
}
function tokStop() {
  TK.invOk = false; TK.denied = false;
  [TK.unsub, TK.txUnsub, TK.admUnsub, TK.mineUnsub, TK.pendUnsub, TK.codeUnsub].forEach((u) => { try { u && u(); } catch (e) {} });
  TK.unsub = TK.txUnsub = TK.admUnsub = TK.mineUnsub = TK.pendUnsub = TK.codeUnsub = null; TK.w = null; TK.uid = null;
}
// quản trị: 20% của mọi lần tiêu tự động cộng vào ví quản trị (wallets/__admin)
function tokAdminWatch() {
  if (!tokOn() || !tokAdmin() || TK.admUnsub) return;
  setTimeout(() => tokServerCheck(), 3000);
  TK.admUnsub = db.collection("tokentx").where("to", "==", "__admin").onSnapshot((snap) => tokAdminClaim(snap.docs.map((d) => ({ id: d.id, ...d.data() }))), () => {});
}
async function tokAdminClaim(all) {
  if (TK.admBusy) { TK.admAgain = all; return; }
  TK.admBusy = true;
  try {
    const list = all.filter((x) => !x.claimed && +x.amount > 0 && !TK.done.has(x.id));
    try { const a = await db.doc("wallets/__admin").get(); TK.adm = a.exists ? a.data() : { bonus: 0 }; } catch (e) { TK.adm = TK.adm || { bonus: 0 }; }
    if (list.length) {
      const sum = tokR1(list.reduce((s, x) => s + (+x.amount || 0), 0)), now = Date.now();
      const next = { uid: "__admin", name: "Quản trị", bonus: tokR1((+TK.adm.bonus || 0) + sum), total: tokR1((+TK.adm.total || 0) + sum), at: now, log: tokLog(TK.adm, sum, `Nhận 20% từ ${list.length} lần dùng câu hỏi`) };
      const use = list.slice(0, 300); if (use.length < list.length) { const s2 = tokR1(use.reduce((s, x) => s + (+x.amount || 0), 0)); next.bonus = tokR1((+TK.adm.bonus || 0) + s2); next.total = tokR1((+TK.adm.total || 0) + s2); }
      try { await writeMany([...use.map((x) => ({ path: "tokentx/" + x.id, op: "update", data: { claimed: true, claimedAt: now } })), { path: "wallets/__admin", op: "set", data: { ...TK.adm, ...next } }]); use.forEach((x) => TK.done.add(x.id)); TK.adm = { ...TK.adm, ...next }; } catch (e) {}
    }
    tokUi(); if (!$("tokModal").hidden) tokModalRender();
  } finally {
    TK.admBusy = false;
    if (TK.admAgain) { const l = TK.admAgain; TK.admAgain = false; tokAdminClaim(l); }
  }
}
async function tokClaim(list) {
  list = list.filter((x) => !x.claimed && +x.amount > 0 && !TK.done.has(x.id));
  if (!list.length) return;
  if (TK.claiming) { TK.again = list; return; }
  TK.claiming = true;
  try {
    await TK.ready;
    let got = 0;
    for (const x of list.slice(0, 60)) {
      if (TK.done.has(x.id)) continue;
      const w = tokNorm(TK.w), amt = tokR1(x.amount);
      try {
        await tokWrite({ day: w.day, free: w.free, bonus: tokR1((+w.bonus || 0) + amt), lastTx: x.id, earned: tokR1((+w.earned || 0) + amt), log: tokLog(w, amt, `${x.fromName || "Giáo viên"} dùng ${x.n || ""} token câu hỏi của bạn (80%)`) },
          [{ path: "tokentx/" + x.id, op: "update", data: { claimed: true, claimedAt: Date.now() } }]);
        TK.done.add(x.id); got = tokR1(got + amt);
      } catch (e) { break; }
    }
    if (got > 0) toast(`+${tokFmt(got)} token: giáo viên khác đã dùng câu hỏi bạn đăng lên ngân hàng chung`);
  } finally {
    TK.claiming = false;
    if (TK.again) { const l = TK.again; TK.again = false; tokClaim(l); }
  }
}

/* ---- tiêu token ---- */
function tokNeed(n, why) {
  const bal = TK.w ? tokBal(tokNorm(TK.w)) : 0;
  askConfirm(`Không đủ token để ${why}: cần ${tokFmt(n)} token, bạn còn ${tokFmt(bal)} token. Token miễn phí sẽ được cấp lại sau 0 giờ. Mở ví để nạp thêm?`, "Mở ví token", "Để sau").then((ok) => { if (ok) tokOpen("topup"); });
}
/* trừ n token theo thứ tự miễn phí → tự kiếm thêm → nạp; shares = Map(uid → {n, name}) để chia 80% cho người đăng, 20% cho quản trị */
const TOK_MAX_AUTH = 6;   // mỗi lần trừ chia cho tối đa 6 người đăng (giới hạn số lần đọc của luật Firestore)
async function tokSpend(n, why, shares, extra) {
  n = tokR1(n);
  if (!(n > 0)) return true;
  if (!tokOn()) return true;
  if (TK.denied) { toast(tokDeniedMsg()); return false; }
  if (tokAdmin()) { if (extra) await tokWrite({ ...extra }); return true; }
  await Promise.race([TK.ready, new Promise((r) => setTimeout(r, 6000))]);
  if (!TK.w) { toast("Chưa tải được ví token, kiểm tra mạng rồi thử lại"); return false; }
  if (tokBal(tokNorm(TK.w)) < n) { tokNeed(n, why); return false; }
  if (!shares || shares.size <= TOK_MAX_AUTH) return tokSpendOnce(n, why, shares, extra);
  // nhiều người đăng: trừ thành nhiều lần, mỗi lần tối đa 6 người
  const list = [...shares];
  for (let i = 0; i < list.length; i += TOK_MAX_AUTH) {
    const part = new Map(list.slice(i, i + TOK_MAX_AUTH)), pn = [...part.values()].reduce((s, x) => s + x.n, 0);
    if (!(await tokSpendOnce(pn, why + (i ? " (tiếp)" : ""), part, i ? null : extra))) return false;
  }
  return true;
}
async function tokSpendOnce(n, why, shares, extra) {
  const w = tokNorm(TK.w);
  if (tokBal(w) < n) { tokNeed(n, why); return false; }
  let left = n; const take = (k) => { const t = Math.min(+w[k] || 0, left); w[k] = tokR1((+w[k] || 0) - t); left = tokR1(left - t); };
  take("free"); take("bonus"); take("paid");
  const sid = Date.now().toString(36) + Math.random().toString(36).slice(2, 8), ops = [], now = Date.now(), wy = String(why).slice(0, 80);
  if (shares && shares.size) {
    // bản ghi gốc: ai nhận bao nhiêu, mỗi người kèm 1 câu hỏi chung do chính họ đăng để luật kiểm tra
    const m = { sid, from: auth.id, fromName: auth.name || "", n, why: wy, at: now, k: shares.size };
    let given = 0, i = 0;
    for (const [uid, sh] of shares) { const amt = tokR1(sh.n * TOK_SHARE); given = tokR1(given + amt); m["to" + i] = uid; m["amt" + i] = amt; m["q" + i] = sh.q; m["nm" + i] = sh.name || ""; i++; }
    m.adm = tokR1(n - given);
    ops.push({ path: "tokspend/" + sid, op: "set", data: m });
    for (let j = 0; j < i; j++) if (m["amt" + j] > 0) ops.push({ path: `tokentx/${sid}_${j}`, op: "set", data: { sid, k: j, to: m["to" + j], toName: m["nm" + j], from: auth.id, fromName: auth.name || "", n: shares.get(m["to" + j]).n, amount: m["amt" + j], why: wy, claimed: false, at: now } });
    if (m.adm > 0) ops.push({ path: `tokentx/${sid}_m`, op: "set", data: { sid, k: "m", to: "__admin", from: auth.id, fromName: auth.name || "", n, amount: m.adm, why: wy, claimed: false, at: now } });
  }
  try {
    await tokWrite({ day: w.day, free: w.free, bonus: w.bonus, paid: w.paid, lastSpend: sid, lastSpendAmt: n, spent: tokR1((+w.spent || 0) + n), log: tokLog(w, -n, why), ...(extra || {}) }, ops);
  } catch (e) { if (permErr(e)) { tokDenied(); toast(tokDeniedMsg()); } else toast("Không trừ được token, kiểm tra mạng rồi thử lại"); return false; }
  return true;
}
/* ---- giáo viên dùng câu hỏi của giáo viên khác trên ngân hàng chung ---- */
const tokChargeable = (q) => !!(q && q.common && q.by && q.by !== auth.id);
const tokCostOf = (q) => (qType(q) === "essay" ? 2 : 1);
function tokSharesOf(list) {
  const m = new Map();
  for (const q of list) { const s = m.get(q.by) || { n: 0, name: q.byName || "", q: q.id }; s.n += tokCostOf(q); m.set(q.by, s); }
  return m;
}
async function tokPayQs(qs, why) {
  if (!isTeacher() || !tokOn()) return true;
  const list = (qs || []).filter(tokChargeable);
  if (!list.length) return true;
  const n = list.reduce((s, q) => s + tokCostOf(q), 0);
  if (tokAdmin()) return true;
  await Promise.race([TK.ready, new Promise((r) => setTimeout(r, 6000))]);
  // ví chưa hoạt động (luật Firestore cũ): không chặn việc dạy học, tạm không tính token
  if (TK.denied) { if (!tokPayQs.warned) { tokPayQs.warned = 1; toast(tokDeniedMsg() + " Tạm thời chưa tính token."); } return true; }
  const bal = TK.w ? tokBal(tokNorm(TK.w)) : 0;
  if (bal < n) { tokNeed(n, why); return false; }
  const ess = list.filter((q) => qType(q) === "essay").length;
  const ok = await askConfirm(`${why}: có ${list.length} câu hỏi của giáo viên khác trên ngân hàng chung${ess ? ` (${ess} câu tự luận)` : ""}, cần ${tokFmt(n)} token (trắc nghiệm 1 token/câu, tự luận 2 token/câu). 80% chuyển cho giáo viên đã đăng câu hỏi. Bạn còn ${tokFmt(bal)} token. Tiếp tục?`, `Dùng ${tokFmt(n)} token`);
  if (!ok) return false;
  return tokSpend(n, why, tokSharesOf(list));
}
// phòng chơi / thi đấu trực tiếp từ ngân hàng chung: tối đa 30 câu của giáo viên khác mỗi phòng, câu đã trả trong ngày không tính lại
const tokPaidKey = () => "gquiz-tokpaid:" + auth.id + ":" + tokToday();
function tokPaidToday() { try { return new Set(JSON.parse(localStorage.getItem(tokPaidKey()) || "[]")); } catch (e) { return new Set(); } }
function tokMarkPaid(ids) { try { const s = tokPaidToday(); ids.forEach((id) => s.add(id)); localStorage.setItem(tokPaidKey(), JSON.stringify([...s].slice(-3000))); } catch (e) {} }
async function tokRoomQids(pool, max, why) {
  const sh = shuffle(pool.slice());
  if (!isTeacher() || !tokOn() || tokAdmin()) return sh.slice(0, max).map((q) => q.id);
  const paid = tokPaidToday();
  const free = sh.filter((q) => !tokChargeable(q) || paid.has(q.id)), cost = sh.filter((q) => tokChargeable(q) && !paid.has(q.id));
  const pick = cost.slice(0, Math.min(TOK_ROOM_MAX, Math.max(0, max - free.length)));   // ưu tiên câu không tốn token, chỉ bù thêm khi thiếu
  const ids = shuffle(free.slice(0, max - pick.length).concat(pick)).map((q) => q.id);
  if (!pick.length) return ids;
  if (!(await tokPayQs(pick, why))) return null;
  tokMarkPaid(pick.map((q) => q.id));
  return ids;
}

/* ---- học sinh kiếm thêm token (giữ lại, không bị đặt lại mỗi ngày) ---- */
async function tokEarn(n, why) {
  n = Math.floor(+n || 0);
  if (!(n > 0) || !tokOn() || isTeacher() || tokAdmin()) return 0;
  await Promise.race([TK.ready, new Promise((r) => setTimeout(r, 6000))]);
  if (!TK.w) return 0;
  const w = tokNorm(TK.w), t = tokToday(), today = w.earnDay === t ? +w.earnToday || 0 : 0;
  const add = Math.min(n, TOK_EARN_CAP - today);
  if (add <= 0) { if (!tokEarn.capMsg) { tokEarn.capMsg = 1; toast(`Hôm nay em đã nhận đủ ${TOK_EARN_CAP} token thưởng, mai nhận tiếp nhé`); } return 0; }
  try { await tokWrite({ day: w.day, free: w.free, bonus: tokR1((+w.bonus || 0) + add), earnDay: t, earnToday: today + add, earned: tokR1((+w.earned || 0) + add), log: tokLog(w, add, why) }); }
  catch (e) { return 0; }
  setTimeout(() => toast(`🪙 +${add} token thưởng · ${why}`), 900);
  return add;
}

/* ---- cửa hàng Đấu súng 3D ---- */
const tokHas = (id) => !!(TK.w && (TK.w.items || []).includes(id));
function tokCos() {
  const w = TK.w; if (!w) return null;
  const e = w.equip || {}, o = {};
  if (e.skin && tokHas(e.skin)) o.skin = e.skin;
  if (e.gun && tokHas(e.gun)) o.gun = e.gun;
  if (e.knife && tokHas(e.knife)) o.knife = e.knife;
  if (w.useAmmo && (+w.ammo || 0) > 0) o.ammo = true;
  return o;
}
function tokExtraMs() { const w = TK.w; return w && w.xday === tokToday() ? (+w.xmin || 0) * 60000 : 0; }
function tokMatchStart() { const w = TK.w; if (!w || !w.useAmmo || !(+w.ammo > 0)) return; tokWrite({ ammo: (+w.ammo || 0) - 1, useAmmo: (+w.ammo || 0) - 1 > 0 }).catch(() => {}); fToastLater("🎒 Đã dùng 1 gói đạn: +" + F_SHOP.ammo.n + " viên dự trữ"); }
function fToastLater(t) { setTimeout(() => { try { fToast(t); } catch (e) {} }, 2500); }
async function tokBuy(kind, id) {
  if (!tokOn()) { toast("Hãy đăng nhập để dùng token"); return; }
  if (TK.denied) { toast(tokDeniedMsg()); return; }
  const w = TK.w; if (!w) { toast("Đang tải ví token…"); return; }
  if (kind === "ammo") {
    const it = F_SHOP.ammo;
    if (await tokSpend(it.price, "Mua " + it.name.toLowerCase(), null, { ammo: (+w.ammo || 0) + 1, useAmmo: true })) toast("Đã mua 1 gói đạn, tự dùng ở trận tới");
  } else if (kind === "time") {
    if (fNoLimit()) { toast("Giáo viên không bị giới hạn giờ chơi"); return; }
    const it = F_SHOP.time, t = tokToday(), cur = w.xday === t ? +w.xmin || 0 : 0;
    if (cur >= TOK_TIME_MAX * it.min) { toast(`Mỗi ngày chỉ mua thêm giờ tối đa ${TOK_TIME_MAX} lần. Hôm nay bạn đã mua đủ, mai mua tiếp nhé!`); return; }
    if (await tokSpend(it.price, "Thêm 30 phút chơi Đấu súng 3D", null, { xday: t, xmin: cur + it.min })) { toast("Đã thêm 30 phút chơi hôm nay"); fLobbyUi(); }
  } else {
    const it = fShopItem(kind, id); if (!it) return;
    if (tokHas(id)) { await tokEquip(kind, id); return; }
    const ok = await askConfirm(`Mua “${it.name}” với ${it.price} token?`, `Mua ${it.price} token`); if (!ok) return;
    if (await tokSpend(it.price, "Mua " + it.name, null, { items: [...(w.items || []), id], equip: { ...(w.equip || {}), [kind]: id } })) toast(`Đã mua ${it.name} và trang bị ngay`);
  }
  tokShopRender();
}
async function tokEquip(kind, id) {
  const w = TK.w; if (!w) return;
  const e = { ...(w.equip || {}) }; if (e[kind] === id) delete e[kind]; else e[kind] = id;
  try { await tokWrite({ equip: e }); } catch (er) { toast("Không lưu được, kiểm tra mạng"); }
  tokShopRender();
}
const tokHex = (n) => "#" + (+n).toString(16).padStart(6, "0");
function tokShopRender() {
  const box = $("tokShop"); if (!box) return;
  if (tokOn() && TK.denied) { box.innerHTML = `<div class="notice warn">⚠️ ${esc(tokDeniedMsg())}</div>`; return; }
  if (!tokOn()) { box.innerHTML = `<div class="notice">🪙 Đăng nhập để nhận token miễn phí mỗi ngày và mua trang phục, màu súng, gói đạn trong Cửa hàng.</div>`; return; }
  const w = TK.w ? tokNorm(TK.w) : null, eq = (w && w.equip) || {}, t = tokToday();
  const card = (kind, it, sw) => {
    const own = tokHas(it.id), on = eq[kind] === it.id;
    return `<div class="tok-item${on ? " on" : ""}"><span class="tok-sw" style="${sw}"></span><b>${esc(it.name)}</b><span class="hint">${own ? (on ? "Đang dùng" : "Đã có") : it.price + " token"}</span><button class="btn small${own ? "" : " primary"}" data-buy="${kind}:${it.id}">${own ? (on ? "Bỏ dùng" : "Dùng") : "Mua"}</button></div>`;
  };
  const xm = w && w.xday === t ? +w.xmin || 0 : 0;
  box.innerHTML = `<div class="tok-shop">
    <div class="row tok-shop-h"><h3 style="margin:0">🛒 Cửa hàng</h3><span class="spacer"></span><span class="tok-chip">🪙 ${w ? (tokAdmin() ? "Quản trị · không giới hạn" : tokFmt(tokBal(w)) + " token") : "…"}</span><button class="btn small" data-tok="open">Ví token</button></div>
    <p class="hint">Mua bằng token: miễn phí mỗi ngày, tự kiếm thêm khi làm bài kiểm tra, luyện nhanh, chơi Đấu trường, hoặc nạp thêm. Vật phẩm đã mua giữ mãi, bạn bè trong phòng cũng thấy.</p>
    <div class="label">Trang phục nhân vật · 150 token</div>
    <div class="tok-grid">${F_SHOP.skin.map((it) => card("skin", it, `background:linear-gradient(135deg, ${tokHex(it.c.light)}, ${tokHex(it.c.body)} 55%, ${tokHex(it.c.cape)})`)).join("")}</div>
    <div class="label section-gap">Skin súng · 120–200 token · áp dụng cho mọi loại súng</div>
    <div class="tok-grid">${F_SHOP.gun.map((it) => card("gun", it, `background:${it.bg || it.c}`)).join("")}</div>
    <div class="label section-gap">Màu dao · 120 token</div>
    <div class="tok-grid">${F_SHOP.knife.map((it) => card("knife", it, `background:linear-gradient(90deg, #3b2618 30%, ${it.c} 30%)`)).join("")}</div>
    <div class="label section-gap">Dùng trong ngày</div>
    <div class="tok-grid">
      <div class="tok-item"><span class="tok-sw tok-ic">🎒</span><b>${esc(F_SHOP.ammo.name)}</b><span class="hint">+${F_SHOP.ammo.n} viên dự trữ khi vào trận · ${F_SHOP.ammo.price} token · đang có ${w ? +w.ammo || 0 : 0} gói</span>
        <label class="check" style="font-size:.85em"><input type="checkbox" id="tokUseAmmo" ${w && w.useAmmo && +w.ammo > 0 ? "checked" : ""} ${w && +w.ammo > 0 ? "" : "disabled"}> Dùng ở trận tới</label>
        <button class="btn small primary" data-buy="ammo:">Mua 1 gói</button></div>
      ${fNoLimit() ? "" : `<div class="tok-item"><span class="tok-sw tok-ic">⏱️</span><b>Thêm 30 phút chơi</b><span class="hint">${F_SHOP.time.price} token / 30 phút · chỉ trong hôm nay · tối đa ${TOK_TIME_MAX} lần/ngày · đã mua ${Math.round(xm / F_SHOP.time.min)}/${TOK_TIME_MAX}</span><button class="btn small primary" data-buy="time:" ${xm >= TOK_TIME_MAX * F_SHOP.time.min ? "disabled" : ""}>${xm >= TOK_TIME_MAX * F_SHOP.time.min ? "Đã mua đủ hôm nay" : "Mua 30 phút"}</button></div>`}
    </div>
  </div>`;
  box.querySelectorAll("[data-buy]").forEach((b) => b.addEventListener("click", async () => { const [k, id] = b.dataset.buy.split(":"); b.disabled = true; try { await tokBuy(k, id); } finally { b.disabled = false; } }));
  const ua = $("tokUseAmmo"); if (ua) ua.addEventListener("change", () => tokWrite({ useAmmo: ua.checked }).catch(() => {}));
  box.querySelector('[data-tok="open"]').addEventListener("click", () => tokOpen());
}

/* ---- hiển thị số dư trên thanh trên cùng ---- */
function tokUi() {
  const p = $("tokPill"); if (!p) return;
  p.hidden = !tokOn();
  if (!p.hidden && TK.denied) { $("tokBal").textContent = "⚠️"; p.title = tokDeniedMsg(); if (!$("tokModal").hidden) tokModalRender(); if (!$("view-fun").hidden) tokShopRender(); return; }
  if (!p.hidden) $("tokBal").textContent = tokAdmin() ? "∞" + (TK.srv && TK.srv.reasons.length ? " ⚠️" : "") : TK.w ? tokFmt(tokBal(tokNorm(TK.w))) : "…";
  p.title = tokAdmin() && TK.srv && TK.srv.reasons.length ? "Có dấu hiệu nên chuyển token lên máy chủ riêng" : "Ví token";
  if (!$("view-fun").hidden) tokShopRender();
  if (!$("tokModal").hidden) tokModalRender();
}

/* ---- quản trị: tự kiểm tra khi nào nên chuyển token lên máy chủ riêng (Cloud Functions) ---- */
const TOK_SRV_SCHOOLS = 2, TOK_SRV_USERS = 300;
// tài khoản quản trị: lấy từ danh sách giáo viên do quản trị duyệt (Firebase) hoặc chủ artifact; không dựa vào trường role trong ví vì người dùng tự ghi được
function tokIsAdminId(id) {
  if (!id) return false;
  if (FB) return typeof fbAdminIds !== "undefined" && fbAdminIds.has(id);
  return id === auth.id && tokAdmin();
}
async function tokServerCheck(force) {
  if (!tokOn() || !tokAdmin()) return null;
  if (!force && TK.srv && Date.now() - TK.srv.at < 10 * 60e3) return TK.srv;
  const get = async (q) => { try { return (await withTimeout(q.get(), 12000)).docs.map((d) => ({ id: d.id, ...d.data() })); } catch (e) { return null; } };
  const [tops, wals, codes] = await Promise.all([get(db.collection("topups").where("status", "==", "ok")), get(db.collection("wallets")), get(db.collection("tcodes"))]);
  const reasons = [], odd = [];
  // 1. đã nhận tiền thật
  if (tops && tops.length) { const vnd = tops.reduce((s, t) => s + (+t.vnd || 0), 0); reasons.push({ k: "money", t: `Đã duyệt ${tops.length} lần nạp bằng chuyển khoản (tổng ${vnd.toLocaleString("vi-VN")} đ): token đã có giá trị bằng tiền thật.` }); }
  const used = (codes || []).filter((c) => c.usedBy);
  if (used.length) reasons.push({ k: "codes", t: `${used.length} mã nạp đã được sử dụng. Nếu mã được bán lấy tiền thì token đã có giá trị thật.` });
  // 2. ví bất thường: số token không khớp với nguồn hợp lệ
  if (wals) {
    const paidSrc = new Map();
    for (const t of tops || []) paidSrc.set(t.uid, (paidSrc.get(t.uid) || 0) + (+t.tokens || 0));
    for (const c of used) paidSrc.set(c.usedBy, (paidSrc.get(c.usedBy) || 0) + (+c.value || 0));
    for (const w of wals) {
      if (w.id === "__admin" || tokIsAdminId(w.id)) continue; // quản trị dùng không giới hạn, không rà soát
      const why = [];
      if ((+w.bonus || 0) > (+w.earned || 0) + 0.5) why.push(`token tự kiếm (${tokFmt(w.bonus)}) nhiều hơn tổng đã thật sự nhận (${tokFmt(w.earned || 0)})`);
      if ((+w.paid || 0) > (paidSrc.get(w.id) || 0) + 0.5) why.push(`token nạp (${tokFmt(w.paid)}) nhiều hơn số đã duyệt và mã đã dùng (${tokFmt(paidSrc.get(w.id) || 0)})`);
      if ((+w.earnToday || 0) > TOK_EARN_CAP) why.push(`nhận thưởng ${w.earnToday} token trong một ngày (giới hạn ${TOK_EARN_CAP})`);
      const itemCost = (w.items || []).reduce((s, id) => s + ((fShopItem("skin", id) || fShopItem("gun", id) || fShopItem("knife", id) || {}).price || 0), 0);
      if (itemCost > (+w.spent || 0) + 0.5) why.push(`có vật phẩm trị giá ${itemCost} token nhưng chỉ tiêu ${tokFmt(w.spent || 0)} token`);
      if ((+w.xmin || 0) > 60) why.push(`thêm ${w.xmin} phút chơi trong một ngày (tối đa 60)`);
      if ((w.free || 0) > TOK_FREE_T) why.push(`token miễn phí ${tokFmt(w.free)} vượt mức ${TOK_FREE_T}`);
      if (why.length) odd.push({ name: w.name || w.id, why });
    }
    if (odd.length) reasons.push({ k: "odd", t: `${odd.length} ví có số token không khớp với nguồn hợp lệ: có thể có người sửa ứng dụng để gian lận.`, list: odd.slice(0, 8) });
  }
  // 3. mở rộng ra ngoài trường
  const pf = typeof profilesAll !== "undefined" ? profilesAll : [];
  const schools = new Set(pf.map((x) => (x.schoolKey || x.school || "").toString().trim().toLowerCase()).filter(Boolean));
  if (schools.size >= TOK_SRV_SCHOOLS) reasons.push({ k: "schools", t: `Đã có ${schools.size} trường dùng chung GQUIZ.` });
  const users = Math.max(pf.length, (wals || []).length - 1);
  if (users >= TOK_SRV_USERS) reasons.push({ k: "users", t: `Đã có khoảng ${users} tài khoản dùng token.` });
  TK.srv = { at: Date.now(), reasons, ok: !!(tops && wals), users, schools: schools.size };
  tokUi();
  if (reasons.length) { let k = ""; try { k = "gquiz-srvwarn:" + auth.id + ":" + tokToday(); if (!localStorage.getItem(k)) { localStorage.setItem(k, "1"); setTimeout(() => toast("⚠️ Có dấu hiệu nên chuyển token lên máy chủ riêng. Xem trong Ví token → Quản trị."), 2500); } } catch (e) {} }
  return TK.srv;
}
function tokSrvHtml() {
  const v = TK.srv;
  if (!v) return `<div class="notice tok-srv">Đang kiểm tra khi nào cần máy chủ riêng…</div>`;
  if (!v.reasons.length) return `<div class="notice good tok-srv"><b>✅ Chưa cần máy chủ riêng.</b> Chưa có nạp tiền thật, chưa thấy ví bất thường, GQUIZ đang dùng trong ${v.schools || 1} trường. GQUIZ sẽ tự cảnh báo ở đây khi cần.${v.ok ? "" : " (Chưa đọc được đủ dữ liệu để kiểm tra.)"} <button class="btn small" data-srv="re">Kiểm tra lại</button></div>`;
  return `<div class="notice warn tok-srv"><b>⚠️ Nên chuyển token lên máy chủ riêng (Cloud Functions của Firebase)</b>
    <ul>${v.reasons.map((r) => `<li>${esc(r.t)}${r.list ? `<ul>${r.list.map((o) => `<li><b>${esc(o.name)}</b>: ${esc(o.why.join("; "))}</li>`).join("")}</ul>` : ""}</li>`).join("")}</ul>
    <p>Hiện token do máy người dùng tự cộng trừ, luật Firestore chỉ kiểm tra lại nên vẫn còn kẽ hở nhỏ (ví dụ giữ gói đạn dùng mãi). Với máy chủ riêng, mọi thao tác token do máy chủ làm, người dùng chỉ xem số dư. Cần nâng cấp Firebase lên gói Blaze (có hạn mức miễn phí) rồi nhờ Claude viết và cài Cloud Functions.</p>
    <button class="btn small" data-srv="re">Kiểm tra lại</button></div>`;
}
/* ---- ví token: số dư, nạp, mã nạp, lịch sử; quản trị duyệt nạp và tạo mã ---- */
let tokTab = "wallet";
function tokOpen(tab) {
  if (!tokOn()) { toast("Hãy đăng nhập để dùng token"); return; }
  tokTab = tab || "wallet"; $("tokModal").hidden = false;
  if (!TK.mineUnsub) TK.mineUnsub = db.collection("topups").where("uid", "==", auth.id).onSnapshot((s) => { TK.mine = s.docs.map((d) => ({ id: d.id, ...d.data() })).sort((a, b) => (b.at || 0) - (a.at || 0)); if (!$("tokModal").hidden) tokModalRender(); }, () => {});
  if (tokAdmin()) {
    if (!TK.pendUnsub) TK.pendUnsub = db.collection("topups").where("status", "==", "pending").onSnapshot((s) => { TK.pend = s.docs.map((d) => ({ id: d.id, ...d.data() })).sort((a, b) => (a.at || 0) - (b.at || 0)); if (!$("tokModal").hidden) tokModalRender(); }, () => {});
    if (!TK.codeUnsub) TK.codeUnsub = db.collection("tcodes").where("by", "==", auth.id).onSnapshot((s) => { TK.codes = s.docs.map((d) => ({ id: d.id, ...d.data() })).sort((a, b) => (b.at || 0) - (a.at || 0)); if (!$("tokModal").hidden) tokModalRender(); }, () => {});
    tokAdminWatch();
  }
  tokModalRender();
}
function tokModalRender() {
  const box = $("tokBody"); if (!box) return;
  if (TK.denied) { box.innerHTML = `<div class="notice warn section-gap">⚠️ ${esc(tokDeniedMsg())}</div>`; return; }
  const w = TK.w ? tokNorm(TK.w) : { free: 0, bonus: 0, paid: 0 }, adm = tokAdmin(), q = tokQuota(), t = tokToday();
  const tabs = [["wallet", "Số dư"], ["topup", "Nạp token"], ["log", "Lịch sử"], ...(adm ? [["admin", "Quản trị" + (TK.srv && TK.srv.reasons.length ? " ⚠️" : "")]] : [])];
  const head = `<div class="tok-tabs">${tabs.map(([k, l]) => `<button class="btn small" data-tt="${k}" aria-pressed="${tokTab === k}">${l}${k === "admin" && TK.pend.length ? ` (${TK.pend.length})` : ""}</button>`).join("")}</div>`;
  let body = "";
  if (tokTab === "wallet") {
    const et = w.earnDay === t ? +w.earnToday || 0 : 0;
    body = adm ? `<div class="notice good">Tài khoản quản trị dùng token không giới hạn, không cần nạp.</div>
      <div class="tok-bals"><div class="tok-bal"><span>Token quản trị (tự động cộng 20%)</span><b>${tokFmt(TK.adm ? TK.adm.bonus : 0)}</b><small>Cộng tự động mỗi khi giáo viên dùng câu hỏi của giáo viên khác</small></div>
      <div class="tok-bal"><span>Tự kiếm thêm (80% câu hỏi của bạn)</span><b>${tokFmt(w.bonus)}</b><small>Giữ lại, không bị đặt lại</small></div></div>`
    : `<div class="tok-bals">
        <div class="tok-bal"><span>① Miễn phí hôm nay</span><b>${tokFmt(w.free)}<small> / ${q}</small></b><small>Cấp lại ${q} token sau 0 giờ mỗi ngày</small></div>
        <div class="tok-bal"><span>② Tự kiếm thêm</span><b>${tokFmt(w.bonus)}</b><small>Được giữ lại, không bị đặt lại${isTeacher() ? "" : ` · hôm nay đã nhận ${et}/${TOK_EARN_CAP}`}</small></div>
        <div class="tok-bal"><span>③ Đã nạp</span><b>${tokFmt(w.paid)}</b><small>Được giữ lại, không bị đặt lại</small></div>
      </div>
      <p class="hint" style="margin-top:10px"><b>Tổng: ${tokFmt(tokBal(w))} token.</b> Khi dùng, token được trừ theo thứ tự: miễn phí → tự kiếm thêm → đã nạp.</p>`;
    body += isTeacher()
      ? `<ul class="tok-rules"><li>Dùng câu hỏi <b>của giáo viên khác</b> trên ngân hàng chung: <b>1 token</b>/câu trắc nghiệm (TN, Đ/S, trả lời ngắn), <b>2 token</b>/câu tự luận — khi đưa vào đề kiểm tra, lấy về ngân hàng trường hoặc mở phòng chơi/thi đấu.</li><li>80% số token chuyển cho giáo viên đã đăng câu hỏi (vào ô Tự kiếm thêm của họ), 20% cho quản trị.</li><li>Câu hỏi bạn tự đăng hoặc câu trong ngân hàng trường: không tốn token.</li><li>Phòng chơi/thi đấu: mỗi phòng tối đa ${TOK_ROOM_MAX} câu của giáo viên khác; câu đã trả trong ngày không tính lại.</li></ul>`
      : `<ul class="tok-rules"><li>Kiếm thêm: nộp bài kiểm tra +10 (điểm từ 8 trở lên +5 nữa), Luyện nhanh và các trò Đấu trường: cứ 2 câu đúng +1 token (tối đa 20 mỗi lượt). Mỗi ngày nhận tối đa ${TOK_EARN_CAP} token thưởng.</li><li>Dùng token mua trang phục, màu súng, màu dao, gói đạn và thêm giờ chơi ở tab <a href="#fun">Giải trí</a>.</li></ul>`;
  } else if (tokTab === "topup") {
    const b = TK.bank || {}, hasBank = !!(b.bank && b.acct);
    body = `<h3>Nạp bằng chuyển khoản</h3><p class="hint">Mỗi ${TOK_VND.toLocaleString("vi-VN")} đ = ${TOK_PER} token. Token nạp nằm ở ô riêng và không bị đặt lại.</p>
      ${hasBank ? `<div class="tok-bank"><div>Ngân hàng: <b>${esc(b.bank)}</b></div><div>Số tài khoản: <b>${esc(b.acct)}</b></div>${b.holder ? `<div>Chủ tài khoản: <b>${esc(b.holder)}</b></div>` : ""}${b.note ? `<div class="hint">${esc(b.note)}</div>` : ""}</div>` : `<div class="notice warn">Quản trị chưa nhập thông tin chuyển khoản. Bạn có thể dùng mã nạp do quản trị cấp ở bên dưới.</div>`}
      <div class="row section-gap" style="gap:8px;flex-wrap:wrap"><select id="tokPack">${TOK_PACKS.map((v) => `<option value="${v}">${v.toLocaleString("vi-VN")} đ → ${(v / TOK_VND) * TOK_PER} token</option>`).join("")}</select><button class="btn primary" id="tokReq" ${hasBank ? "" : "disabled"}>Tạo yêu cầu nạp</button></div>
      <p class="hint">Sau khi tạo yêu cầu, chuyển khoản đúng số tiền và ghi <b>nội dung chuyển khoản là mã yêu cầu</b> (ví dụ GQ7K2M9P). Quản trị kiểm tra rồi duyệt, token tự cộng vào ô Đã nạp.</p>
      ${TK.mine.length ? `<div class="tok-list">${TK.mine.slice(0, 10).map((x) => `<div class="tok-row"><b>${esc(x.ref)}</b><span>${(+x.vnd).toLocaleString("vi-VN")} đ → ${x.tokens} token</span><span class="tok-st ${x.status}">${x.status === "ok" ? "Đã duyệt" : x.status === "no" ? "Từ chối" : "Chờ duyệt"}</span></div>`).join("")}</div>` : ""}
      <h3 class="section-gap">Nhập mã nạp</h3>
      <div class="row" style="gap:8px;flex-wrap:nowrap"><input id="tokCode" type="text" maxlength="14" placeholder="VD: AB7K-29QX" autocapitalize="characters" autocomplete="off" spellcheck="false"><button class="btn primary" id="tokRedeem">Nạp mã</button></div>`;
  } else if (tokTab === "log") {
    const lg = (adm && TK.adm ? (TK.adm.log || []).map((x) => ({ ...x, why: "Quản trị · " + x.why })) : []).concat(w.log || []).sort((a, b) => b.t - a.t);
    body = lg.length ? `<div class="tok-list">${lg.slice(0, 40).map((x) => `<div class="tok-row"><span class="hint">${new Date(x.t).toLocaleString("vi-VN")}</span><span>${esc(x.why)}</span><b class="${x.d >= 0 ? "tok-plus" : "tok-minus"}">${x.d >= 0 ? "+" : ""}${tokFmt(x.d)}</b></div>`).join("")}</div>` : `<div class="empty"><b>Chưa có giao dịch</b></div>`;
  } else if (tokTab === "admin" && adm) {
    const b = TK.bank || {};
    if (!TK.srv) tokServerCheck();
    body = tokSrvHtml() + `<h3 class="section-gap">Yêu cầu nạp chờ duyệt</h3>
      ${TK.pend.length ? `<div class="tok-list">${TK.pend.map((x) => `<div class="tok-row"><b>${esc(x.ref)}</b><span>${esc(x.name || "")} · ${(+x.vnd).toLocaleString("vi-VN")} đ → ${x.tokens} token<br><small class="hint">${new Date(x.at || 0).toLocaleString("vi-VN")}</small></span><span class="row" style="gap:6px;flex-wrap:nowrap"><button class="btn small primary" data-ok="${esc(x.id)}">Duyệt</button><button class="btn small" data-no="${esc(x.id)}">Từ chối</button></span></div>`).join("")}</div>` : `<p class="hint">Không có yêu cầu nào.</p>`}
      <p class="hint">Chỉ bấm Duyệt sau khi đã thấy tiền về tài khoản với nội dung đúng mã yêu cầu.</p>
      <h3 class="section-gap">Tạo mã nạp</h3>
      <div class="row" style="gap:8px;flex-wrap:wrap"><label>Giá trị <select id="tokCVal">${[200, 400, 1000, 2000, 4000].map((v) => `<option value="${v}">${v} token (${((v / TOK_PER) * TOK_VND).toLocaleString("vi-VN")} đ)</option>`).join("")}</select></label><label>Số mã <input id="tokCNum" type="number" min="1" max="50" value="5" style="width:70px"></label><button class="btn primary" id="tokCGen">Tạo mã</button></div>
      ${TK.codes.length ? `<div class="tok-list">${TK.codes.slice(0, 60).map((c) => `<div class="tok-row"><b class="tok-code">${esc(c.id)}</b><span>${c.value} token</span><span class="tok-st ${c.usedBy ? "ok" : "pending"}">${c.usedBy ? "Đã dùng · " + esc(c.usedName || "") : "Chưa dùng"}</span></div>`).join("")}</div><button class="btn small section-gap" id="tokCCopy">Chép các mã chưa dùng</button>` : ""}
      <h3 class="section-gap">Thông tin chuyển khoản</h3>
      <div class="grid"><div class="field"><label class="label" for="tokBk">Ngân hàng</label><input id="tokBk" maxlength="60" value="${esc(b.bank || "")}"></div><div class="field"><label class="label" for="tokAc">Số tài khoản</label><input id="tokAc" maxlength="30" value="${esc(b.acct || "")}"></div><div class="field"><label class="label" for="tokHo">Chủ tài khoản</label><input id="tokHo" maxlength="60" value="${esc(b.holder || "")}"></div><div class="field"><label class="label" for="tokNo">Ghi chú</label><input id="tokNo" maxlength="160" value="${esc(b.note || "")}"></div></div>
      <div class="row"><button class="btn primary" id="tokBkSave">Lưu thông tin</button></div>`;
  }
  box.innerHTML = head + `<div class="tok-pane">${body}</div>`;
  box.querySelectorAll("[data-tt]").forEach((x) => x.addEventListener("click", () => { tokTab = x.dataset.tt; tokModalRender(); }));
  const on = (id, fn) => { const el = $(id); if (el) el.addEventListener("click", async () => { el.disabled = true; try { await fn(); } catch (e) { toast(e?.message || "Không thực hiện được"); } finally { el.disabled = false; } }); };
  box.querySelectorAll('[data-srv="re"]').forEach((x) => x.addEventListener("click", async () => { x.disabled = true; x.textContent = "Đang kiểm tra…"; await tokServerCheck(true); tokModalRender(); }));
  on("tokReq", tokRequest); on("tokRedeem", tokRedeem); on("tokCGen", tokGenCodes); on("tokBkSave", tokSaveBank);
  on("tokCCopy", async () => { const t = TK.codes.filter((c) => !c.usedBy).map((c) => `${c.id} (${c.value} token)`).join("\n"); try { await navigator.clipboard.writeText(t); toast("Đã chép"); } catch (e) { toast("Không chép được"); } });
  box.querySelectorAll("[data-ok]").forEach((x) => x.addEventListener("click", () => tokDecide(x.dataset.ok, true)));
  box.querySelectorAll("[data-no]").forEach((x) => x.addEventListener("click", () => tokDecide(x.dataset.no, false)));
  const ci = $("tokCode"); if (ci) ci.addEventListener("keydown", (e) => { if (e.key === "Enter") $("tokRedeem").click(); });
}
const TOK_ABC = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
const tokRand = (n) => { const a = new Uint32Array(n); crypto.getRandomValues(a); return [...a].map((x) => TOK_ABC[x % TOK_ABC.length]).join(""); };
async function tokRequest() {
  const vnd = +$("tokPack").value; if (!TOK_PACKS.includes(vnd)) return;
  if (TK.mine.filter((x) => x.status === "pending").length >= 3) { toast("Bạn đang có 3 yêu cầu chờ duyệt, đợi quản trị duyệt nhé"); return; }
  const ref = "GQ" + tokRand(6);
  await db.collection("topups").add({ uid: auth.id, name: auth.name || "", vnd, tokens: (vnd / TOK_VND) * TOK_PER, ref, status: "pending", at: Date.now() });
  toast(`Đã tạo yêu cầu ${ref}. Chuyển khoản ${vnd.toLocaleString("vi-VN")} đ với nội dung ${ref}`);
}
async function tokRedeem() {
  const code = String($("tokCode").value || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
  if (code.length !== 8) { toast("Mã nạp gồm 8 ký tự, ví dụ AB7K-29QX"); return; }
  const id = code.slice(0, 4) + "-" + code.slice(4);
  let s; try { s = await withTimeout(db.doc("tcodes/" + id).get(), 8000); } catch (e) { toast("Chưa kiểm tra được mã, kiểm tra mạng"); return; }
  if (!s.exists) { toast("Mã nạp không đúng"); return; }
  const c = s.data() || {};
  if (c.usedBy) { toast("Mã này đã được dùng"); return; }
  await TK.ready; const w = tokNorm(TK.w), v = +c.value || 0;
  try {
    await tokWrite({ day: w.day, free: w.free, paid: tokR1((+w.paid || 0) + v), lastCode: id, log: tokLog(w, v, "Nạp mã " + id) }, [{ path: "tcodes/" + id, op: "update", data: { usedBy: auth.id, usedName: auth.name || "", usedAt: Date.now() } }]);
  } catch (e) { toast("Không nạp được mã này"); return; }
  $("tokCode").value = ""; toast(`Đã nạp ${v} token vào ô Đã nạp`);
}
async function tokGenCodes() {
  const v = +$("tokCVal").value, n = Math.max(1, Math.min(50, Math.round(+$("tokCNum").value || 1)));
  const ops = []; for (let i = 0; i < n; i++) { const c = tokRand(8); ops.push({ path: "tcodes/" + c.slice(0, 4) + "-" + c.slice(4), op: "set", data: { value: v, by: auth.id, at: Date.now() + i, usedBy: "" } }); }
  await writeMany(ops); toast(`Đã tạo ${n} mã nạp ${v} token`);
}
async function tokSaveBank() {
  await db.doc("meta/bank").set({ bank: $("tokBk").value.trim(), acct: $("tokAc").value.trim(), holder: $("tokHo").value.trim(), note: $("tokNo").value.trim(), by: auth.id, at: Date.now() });
  toast("Đã lưu thông tin chuyển khoản");
}
async function tokDecide(id, ok) {
  const x = TK.pend.find((p) => p.id === id); if (!x) return;
  if (!ok) { await db.doc("topups/" + id).update({ status: "no", doneBy: auth.id, doneAt: Date.now() }); toast("Đã từ chối yêu cầu " + x.ref); return; }
  if (!(await askConfirm(`Duyệt ${x.ref}: cộng ${x.tokens} token cho ${x.name || "người dùng"}? Hãy chắc chắn đã nhận ${(+x.vnd).toLocaleString("vi-VN")} đ.`, "Duyệt"))) return;
  try {
    const s = await db.doc("wallets/" + x.uid).get(), w = s.exists ? s.data() : { uid: x.uid, name: x.name || "", day: 0, free: 0, bonus: 0, paid: 0, log: [] };
    const tk = +x.tokens || 0;
    await writeMany([{ path: "topups/" + id, op: "update", data: { status: "ok", doneBy: auth.id, doneAt: Date.now() } },
      { path: "wallets/" + x.uid, op: "set", data: { ...w, paid: tokR1((+w.paid || 0) + tk), lastTopup: id, log: tokLog(w, tk, `Nạp ${(+x.vnd).toLocaleString("vi-VN")} đ (${x.ref})`), at: Date.now() } }]);
    toast(`Đã duyệt, cộng ${tk} token cho ${x.name || "người dùng"}`); setTimeout(() => tokServerCheck(true), 1500);
  } catch (e) { toast("Không duyệt được: " + (e?.code || e?.message || "lỗi")); }
}
$("tokPill").addEventListener("click", () => tokOpen());
$("tokClose").addEventListener("click", () => { $("tokModal").hidden = true; });
$("tokModal").addEventListener("click", (e) => { if (e.target === $("tokModal")) $("tokModal").hidden = true; });
document.addEventListener("click", (e) => { const a = e.target.closest && e.target.closest('#tokBody a[href="#fun"]'); if (a) $("tokModal").hidden = true; });
