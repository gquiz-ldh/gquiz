# v116: bản Firebase – mọi thao tác token đi qua máy chủ riêng (Cloud Functions "tok"); máy người dùng chỉ đọc ví
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "TOK_SRV" in s and "tokCall" in s: sys.exit("tok4: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("tok4: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

JS = r'''/* ---- v116: token chạy trên máy chủ riêng (Cloud Functions) – chỉ ở bản Firebase ---- */
const TOK_SRV = !!window.GQUIZ_FIREBASE;
const TOK_URL = "https://asia-southeast1-gquiz-167d4.cloudfunctions.net/tok";
async function tokCall(action, data) {
  const payload = { ...(data || {}), action, name: String(auth.name || "").slice(0, 60) };
  let r;
  if (typeof window.GQ_TOKFN === "function") r = await window.GQ_TOKFN(payload);
  else {
    const u = window.gqFb && gqFb.auth && gqFb.auth.currentUser;
    if (!u) throw Object.assign(new Error("auth"), { code: "unauthenticated", user: "Bạn cần đăng nhập lại" });
    const idt = await u.getIdToken();
    const res = await withTimeout(fetch(TOK_URL, { method: "POST", headers: { "Content-Type": "application/json", Authorization: "Bearer " + idt }, body: JSON.stringify({ data: payload }) }), 25000);
    let j = {}; try { j = await res.json(); } catch (e) {}
    if (j.error) throw Object.assign(new Error(j.error.message || "error"), { code: String(j.error.status || "").toLowerCase().replace(/_/g, "-"), user: j.error.message });
    if (!res.ok) throw Object.assign(new Error("http " + res.status), { code: "unavailable" });
    r = j.result;
  }
  if (r && r.w && TK.uid === auth.id) { TK.w = r.w; tokUi(); }
  return r || {};
}
const tokErrMsg = (e) => (e && e.user) || (e && e.code === "timeout" ? "Máy chủ token phản hồi chậm, thử lại sau ít giây" : "Chưa kết nối được máy chủ token, kiểm tra mạng rồi thử lại");
if (TOK_SRV) {
  tokInit = async function () {
    tokUi();
    if (!tokOn()) return;
    if (TK.uid === auth.id && TK.unsub) return;
    tokStop(); TK.uid = auth.id;
    let synced = false;
    const sync = () => tokCall("sync").then((r) => { if (r.got > 0) toast(`+${tokFmt(r.got)} token: giáo viên khác đã dùng câu hỏi bạn đăng lên ngân hàng chung`); })
      .catch((e) => { if (!TK.w) toast(tokErrMsg(e)); }).finally(() => TK.readyRes());
    TK.unsub = db.doc(tokPath()).onSnapshot((snap) => {
      if (TK.uid !== auth.id) return;
      if (snap.exists) { TK.w = snap.data() || {}; tokUi(); TK.readyRes(); }
      if (!synced) { synced = true; sync(); }
      else if (TK.w && TK.w.day !== tokToday() && !TK.daySync) { TK.daySync = true; tokCall("sync").catch(() => {}).finally(() => { TK.daySync = false; }); }
    }, (e) => { if (permErr(e)) tokDenied(); TK.readyRes(); });
    setTimeout(tokAdminWatch, 1500);
    db.doc("meta/bank").onSnapshot((x) => { TK.bank = x.exists ? x.data() : null; if (!$("tokModal").hidden) tokModalRender(); }, () => {});
  };
  tokClaim = async function () {};
  if (typeof lxClaim === "function") lxClaim = async function () { return (await tokCall("lixi")).add; };
  tokSpend = async function () { return false; };  // mọi khoản trừ đều qua tokCall ở máy chủ
  tokInvSync = async function () {};
  // quản trị: 20% do máy chủ cộng thẳng vào wallets/__admin; ở đây chỉ đọc để hiển thị
  tokAdminClaim = async function () { try { const a = await db.doc("wallets/__admin").get(); TK.adm = a.exists ? a.data() : { bonus: 0 }; } catch (e) {} tokUi(); if (!$("tokModal").hidden) tokModalRender(); };
  tokWrite = async function (patch) {
    if (patch && Object.keys(patch).length === 1 && "useAmmo" in patch) return tokCall("useammo", { on: !!patch.useAmmo });
    throw new Error("Ví token chỉ do máy chủ ghi");
  };
  tokEarn = async function (n, why) {
    n = Math.floor(+n || 0);
    if (!(n > 0) || !tokOn() || isTeacher() || tokAdmin()) return 0;
    await Promise.race([TK.ready, new Promise((r) => setTimeout(r, 6000))]);
    try {
      const r = await tokCall("earn", { n, why: String(why || "").slice(0, 80) });
      if (r.add > 0) setTimeout(() => toast(`🪙 +${r.add} token thưởng · ${why}`), 900);
      else if (r.cap && !tokEarn.capMsg) { tokEarn.capMsg = 1; toast(`Hôm nay em đã nhận đủ ${TOK_EARN_CAP} token thưởng, mai nhận tiếp nhé`); }
      return r.add || 0;
    } catch (e) { return 0; }
  };
  tokPayQs = async function (qs, why) {
    if (!isTeacher() || !tokOn()) return true;
    const list = (qs || []).filter(tokChargeable);
    if (!list.length || tokAdmin()) return true;
    const n = list.reduce((x, q) => x + tokCostOf(q), 0);
    await Promise.race([TK.ready, new Promise((r) => setTimeout(r, 6000))]);
    const bal = TK.w ? tokBal(tokNorm(TK.w)) : 0;
    if (bal < n) { tokNeed(n, why); return false; }
    const ess = list.filter((q) => qType(q) === "essay").length;
    const ok = await askConfirm(`${why}: có ${list.length} câu hỏi của giáo viên khác trên ngân hàng chung${ess ? ` (${ess} câu tự luận)` : ""}, cần ${tokFmt(n)} token (trắc nghiệm 1 token/câu, tự luận 2 token/câu). 80% chuyển cho giáo viên đã đăng câu hỏi. Bạn còn ${tokFmt(bal)} token. Tiếp tục?`, `Dùng ${tokFmt(n)} token`);
    if (!ok) return false;
    try { await tokCall("payqs", { qids: list.map((q) => q.id).slice(0, 300), why: String(why || "").slice(0, 80) }); return true; }
    catch (e) { if (e && e.code === "failed-precondition") tokNeed(n, why); else toast(tokErrMsg(e)); return false; }
  };
  tokBuy = async function (kind, id) {
    if (!tokOn()) { toast("Hãy đăng nhập để dùng token"); return; }
    if (TK.denied) { toast(tokDeniedMsg()); return; }
    const w = TK.w; if (!w) { toast("Đang tải ví token…"); return; }
    let price, label;
    if (kind === "ammo") { price = F_SHOP.ammo.price; label = "mua gói đạn"; }
    else if (kind === "time") {
      if (fNoLimit()) { toast("Giáo viên không bị giới hạn giờ chơi"); return; }
      const cur = w.xday === tokToday() ? +w.xmin || 0 : 0;
      if (cur >= TOK_TIME_MAX * F_SHOP.time.min) { toast(`Mỗi ngày chỉ mua thêm giờ tối đa ${TOK_TIME_MAX} lần. Hôm nay bạn đã mua đủ, mai mua tiếp nhé!`); return; }
      price = F_SHOP.time.price; label = "thêm giờ chơi";
    } else {
      const it = fShopItem(kind, id); if (!it) return;
      if (tokHas(id)) { await tokEquip(kind, id); return; }
      price = it.price; label = "mua " + it.name;
      if (!tokAdmin() && tokBal(tokNorm(w)) >= price && !(await askConfirm(`Mua “${it.name}” với ${it.price} token?`, `Mua ${it.price} token`))) return;
    }
    if (!tokAdmin() && tokBal(tokNorm(w)) < price) { tokNeed(price, label); return; }
    try {
      await tokCall("buy", { kind, id: id || "" });
      toast(kind === "ammo" ? "Đã mua 1 gói đạn, tự dùng ở trận tới" : kind === "time" ? "Đã thêm 30 phút chơi hôm nay" : `Đã mua ${fShopItem(kind, id).name} và trang bị ngay`);
      if (kind === "time") fLobbyUi();
    } catch (e) { toast(tokErrMsg(e)); }
    tokShopRender();
  };
  tokEquip = async function (kind, id) { try { await tokCall("equip", { kind, id }); } catch (e) { toast(tokErrMsg(e)); } tokShopRender(); };
  tokMatchStart = function () {
    const w = TK.w; if (!w || !w.useAmmo || !(+w.ammo > 0)) return;
    tokCall("matchstart").then((r) => { if (r.used) fToastLater("🎒 Đã dùng 1 gói đạn: +" + F_SHOP.ammo.n + " viên dự trữ"); }).catch(() => {});
  };
  tokRedeem = async function () {
    const code = String($("tokCode").value || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
    if (code.length !== 8) { toast("Mã nạp gồm 8 ký tự, ví dụ AB7K-29QX"); return; }
    try { const r = await tokCall("redeem", { code }); $("tokCode").value = ""; toast(`Đã nạp ${r.value} token vào ô Đã nạp`); }
    catch (e) { toast(tokErrMsg(e)); }
  };
  tokDecide = async function (id, ok) {
    const x = TK.pend.find((p) => p.id === id); if (!x) return;
    if (ok && !(await askConfirm(`Duyệt ${x.ref}: cộng ${x.tokens} token cho ${x.name || "người dùng"}? Hãy chắc chắn đã nhận ${(+x.vnd).toLocaleString("vi-VN")} đ.`, "Duyệt"))) return;
    try { const r = await tokCall("decide", { id, ok: !!ok }); toast(ok ? `Đã duyệt, cộng ${r.tokens} token cho ${x.name || "người dùng"}` : "Đã từ chối yêu cầu " + x.ref); }
    catch (e) { toast(tokErrMsg(e)); }
  };
  // đã có máy chủ riêng: không cần cảnh báo "nên chuyển lên máy chủ" nữa
  tokServerCheck = async function () { TK.srv = { at: Date.now(), reasons: [], ok: true, srv: true }; return TK.srv; };
  tokSrvHtml = function () { return `<div class="notice good tok-srv"><b>✅ Token đang chạy trên máy chủ riêng (Cloud Functions).</b> Mọi thao tác cộng, trừ, mua, nạp, duyệt nạp đều do máy chủ kiểm tra; máy người dùng chỉ đọc số dư nên không sửa được ví.</div>`; };
}
'''
rep('$("tokPill").addEventListener("click", () => tokOpen());', JS + '$("tokPill").addEventListener("click", () => tokOpen());')
open(P, "w", encoding="utf-8").write(s); print("tok4 ok")
