/* ---------- Thách đấu bạn bè: đấu 5 câu với bạn cùng lớp, không cần chơi cùng lúc ---------- */
const CH_N = 5, CH_TTL = 24 * 3600e3, CH_MAX_DAY = 10, CH_WIN = 3, CH_DRAW = 1, CH_SEC = 30;
const CH = { uid: null, subs: [], inc: [], out: [], roster: [], off: false, key: "", done: new Set(), seen: null, tStats: null, tKey: "", tOff: false };
const chOn = () => { try { return tokOn(); } catch (e) { return false; } };
const chClsNorm = (c) => fold(c || "").replace(/^lop/, "").toUpperCase();
function chKeyOf(p) { p = p || {}; const c = chClsNorm(p.cls); return c ? String(p.schoolKey || schKey(p.school || "")) + "|" + c : ""; }
const chCfgId = (k) => "c_" + String(k).replace(/[^A-Za-z0-9|_-]/g, "_").replace(/\|/g, "__");
const chLeft = (d) => Math.max(0, (d.exp || 0) - Date.now());
const chExpired = (d) => d.status === "open" && chLeft(d) <= 0;
const chSec = (ms) => (Math.round((+ms || 0) / 100) / 10).toString().replace(".", ",") + " giây";
function chHours(ms) { const h = Math.floor(ms / 3600e3), m = Math.ceil((ms % 3600e3) / 60e3); return h ? `${h} giờ` : `${Math.max(1, m)} phút`; }
function chStop() { CH.subs.forEach((u) => { try { u && u(); } catch (e) {} }); CH.subs = []; CH.inc = []; CH.out = []; CH.roster = []; CH.off = false; CH.key = ""; CH.uid = null; CH.seen = null; }
function chInit() {
  if (CH.uid === auth.id && CH.subs.length && CH.key === chKeyOf(auth.profile)) { chRender(); return; }
  chStop(); CH.uid = auth.id;
  if (!chOn() || isTeacher()) { chRender(); return; }
  const me = auth.id; CH.key = chKeyOf(auth.profile);
  if (CH.key) db.doc("roster/" + me).set({ uid: me, name: String(auth.name || "").slice(0, 40), cls: String((auth.profile || {}).cls || "").slice(0, 20), key: CH.key, at: Date.now() }).catch(() => {});
  const map = (s) => s.docs.map((d) => ({ id: d.id, ...d.data() }));
  CH.subs.push(db.collection("chal").where("to", "==", me).onSnapshot((s) => { if (CH.uid !== me) return; CH.inc = map(s); chNotify(); chRender(); }, () => {}));
  CH.subs.push(db.collection("chal").where("from", "==", me).onSnapshot((s) => { if (CH.uid !== me) return; CH.out = map(s); chClaim(); chRender(); }, () => {}));
  if (CH.key) {
    CH.subs.push(db.collection("roster").where("key", "==", CH.key).onSnapshot((s) => { if (CH.uid !== me) return; CH.roster = s.docs.map((d) => d.data()).filter((r) => r && r.uid && r.uid !== me); chRender(); }, () => {}));
    CH.subs.push(db.doc("chalcfg/" + chCfgId(CH.key)).onSnapshot((s) => { if (CH.uid !== me) return; CH.off = !!(s.exists && (s.data() || {}).off); chRender(); }, () => {}));
  }
  chRender();
}
function chWaiting() { return CH.inc.filter((d) => d.status === "open" && !chExpired(d)); }
function chNotify() {
  const w = chWaiting(), b = $("chalBadge");
  if (b) { b.hidden = !w.length || CH.off; b.textContent = "⚔️" + w.length; }
  if (CH.off) return;
  if (!CH.seen) { CH.seen = new Set(w.map((d) => d.id)); if (w.length) setTimeout(() => toast(`⚔️ Em có ${w.length} lời thách đấu đang chờ ở tab Luyện nhanh`), 1500); return; }
  for (const d of w) if (!CH.seen.has(d.id)) { CH.seen.add(d.id); toast(`⚔️ ${d.fromName || "Một bạn"} thách đấu em${d.topic ? " · " + d.topic : ""}. Vào Luyện nhanh để nhận đấu!`); }
}
// so kết quả: chỉ tính những câu cả hai cùng có (câu bị xoá khỏi ngân hàng thì bỏ qua)
function chCmp(d) {
  const A = d.a || {}, B = d.b || {}; let sa = 0, sb = 0, ta = 0, tb = 0, n = 0;
  (d.qids || []).forEach((_, i) => {
    const bo = (B.ok || [])[i]; if (bo === null || bo === undefined) return; n++;
    if ((A.ok || [])[i]) sa++; if (bo) sb++;
    ta += +(A.t || [])[i] || 0; tb += +(B.t || [])[i] || 0;
  });
  const w = sa !== sb ? (sa > sb ? "a" : "b") : Math.abs(ta - tb) < 2000 ? "d" : ta < tb ? "a" : "b";
  return { sa, sb, ta, tb, n, w };
}
function chOutcome(d, side) { const r = chCmp(d); return { ...r, mine: side === "a" ? r.sa : r.sb, theirs: side === "a" ? r.sb : r.sa, tm: side === "a" ? r.ta : r.tb, tt: side === "a" ? r.tb : r.ta, res: r.w === "d" ? "draw" : r.w === side ? "win" : "lose" }; }
const CH_RES = { win: "🏆 Thắng", lose: "Thua", draw: "🤝 Hoà" };
async function chPrize(res) { if (res === "win") return tokEarn(CH_WIN, "Thắng thách đấu"); if (res === "draw") return tokEarn(CH_DRAW, "Hoà thách đấu"); return 0; }
// người gửi: khi bạn làm xong thì tự nhận thưởng một lần
function chClaim() {
  for (const d of CH.out) {
    if (d.status !== "done" || d.aClaimed || CH.done.has(d.id)) continue;
    CH.done.add(d.id);
    db.doc("chal/" + d.id).update({ aClaimed: true }).then(() => {
      const o = chOutcome(d, "a");
      toast(`⚔️ ${d.toName || "Bạn"} đã làm xong thách đấu: ${CH_RES[o.res]} ${o.mine}–${o.theirs}`);
      chPrize(o.res);
    }).catch(() => {});
  }
}
function chSentToday() { const t = tokToday(); return CH.out.filter((d) => d.day === t).length; }
function chPool(topic) {
  const sg = studentGrade();
  return playVis().filter((b) => b.id && gradeOk(b, sg) && (!topic || (b.topic || "Chung") === topic) && qType(b) !== "essay");
}
function chStart(c, qs) {
  mathReady().catch(() => {});
  const items = qs.map((x) => ({ q: x.q, idx: x.idx, order: qType(x.q) === "mc" ? choiceOrder(x.q) : null, info: null, ok: false, ms: 0 }));
  game = { items, i: 0, score: 0, limit: CH_SEC, chal: c };
  show("play");
  $("playSetup").hidden = true; $("playDone").hidden = true; $("playRun").hidden = false;
  renderQ();
}
function chCreate() {
  if (CH.off) return toast("Thầy cô đã tắt Thách đấu cho lớp em.");
  if (chSentToday() >= CH_MAX_DAY) return toast(`Mỗi ngày gửi tối đa ${CH_MAX_DAY} lời thách đấu. Mai thách tiếp nhé!`);
  const to = $("chTo").value, topic = $("chTopic").value;
  const r = CH.roster.find((x) => x.uid === to); if (!r) return toast("Hãy chọn một bạn trong lớp.");
  if (CH.out.some((d) => d.to === to && d.status === "open" && !chExpired(d))) return toast(`Em đang có một lời thách đấu chờ ${r.name} làm. Đợi bạn làm xong nhé!`);
  const p = chPool(topic); if (p.length < 3) return toast("Chủ đề này chưa đủ câu hỏi để thách đấu. Chọn chủ đề khác nhé.");
  const qs = shuffle(p).slice(0, CH_N).map((q, idx) => ({ q, idx }));
  chStart({ side: "a", to, toName: r.name || "Bạn", topic, qids: qs.map((x) => x.q.id) }, qs);
}
function chAccept(id) {
  const d = CH.inc.find((x) => x.id === id); if (!d) return;
  if (d.status !== "open" || chExpired(d)) return toast("Lời thách đấu này đã hết hạn.");
  if (CH.off) return toast("Thầy cô đã tắt Thách đấu cho lớp em.");
  const qs = (d.qids || []).map((qid, idx) => ({ q: bank.find((b) => b.id === qid), idx })).filter((x) => x.q);
  if (!qs.length) return toast("Không tải được câu hỏi của lời thách đấu này. Thử tải lại trang nhé.");
  askConfirm(`Nhận thách đấu của ${d.fromName || "bạn"}? ${qs.length} câu, mỗi câu ${CH_SEC} giây. Đã bắt đầu thì phải làm đến hết, thoát giữa chừng các câu còn lại tính là sai.`, "Bắt đầu").then((ok) => {
    if (ok) chStart({ side: "b", doc: d, qids: d.qids, toName: d.fromName || "Bạn", topic: d.topic }, qs);
  });
}
// thoát giữa trận: người gửi thì huỷ (chưa gửi gì), người nhận thì nộp luôn
function chQuit() {
  const c = game && game.chal; if (!c || game.done) return false;
  if (c.side === "a") askConfirm("Huỷ lời thách đấu này? Chưa có gì được gửi đi.", "Huỷ thách đấu").then((ok) => { if (ok) { clearInterval(tick); game = null; $("playRun").hidden = true; $("playSetup").hidden = false; chRender(); } });
  else askConfirm("Thoát bây giờ thì các câu chưa làm tính là sai và kết quả được gửi luôn. Thoát?", "Nộp và thoát").then((ok) => { if (ok && game && game.chal === c) { clearInterval(tick); c.quit = true; finish(); } });
  return true;
}
function chBack() { $("playDone").hidden = true; $("playSetup").hidden = false; $("againBtn").textContent = "Chơi lại"; game = null; chRender(); const b = $("chalBox"); if (b && b.scrollIntoView) b.scrollIntoView({ block: "start", behavior: "smooth" }); }
async function chFinish() {
  const g = game, c = g.chal; if (c.saved) return; c.saved = true;
  const ok = c.qids.map(() => null), t = c.qids.map(() => 0);
  g.items.forEach((it, k) => { ok[it.idx] = !!it.ok && (!c.quit || k < g.i || !!it.info); t[it.idx] = Math.min(CH_SEC * 1000, it.ms || CH_SEC * 1000); });
  const score = ok.filter((x) => x === true).length, ms = t.reduce((s, x) => s + x, 0);
  $("againBtn").textContent = "⚔️ Về Thách đấu";
  const box = document.createElement("div"); box.className = "notice chal-res section-gap"; $("reviewList").before(box);
  if (c.side === "a") {
    $("scoreMsg").textContent = "Đang gửi lời thách đấu…";
    const now = Date.now(), id = String(auth.id).replace(/[^A-Za-z0-9]/g, "").slice(0, 10) + "_" + now.toString(36) + Math.random().toString(36).slice(2, 5);
    const doc = { from: auth.id, fromName: String(auth.name || "Bạn").slice(0, 40), to: c.to, toName: String(c.toName).slice(0, 40), key: CH.key, topic: c.topic || "", subject: typeof curSubject !== "undefined" ? curSubject : "", qids: c.qids, a: { ok: ok.map((x) => x === true), t, score, ms }, b: null, status: "open", at: now, exp: now + CH_TTL, day: tokToday(), aClaimed: false, bClaimed: false };
    try {
      await db.doc("chal/" + id).set(doc);
      $("scoreMsg").textContent = "Đã gửi lời thách đấu!";
      box.textContent = `Em đúng ${score}/${c.qids.length} câu trong ${chSec(ms)}. ${c.toName} có 24 giờ để làm cùng ${c.qids.length} câu này. Có kết quả, app sẽ báo em.`;
    } catch (e) { $("scoreMsg").textContent = "Chưa gửi được lời thách đấu"; box.className += " bad"; box.textContent = "Kiểm tra mạng rồi thử lại sau nhé."; }
    $("scoreSub").textContent = "";
    return;
  }
  const d = c.doc, b = { ok, t, score, ms };
  const o = chOutcome({ ...d, b }, "b");
  try {
    await db.doc("chal/" + d.id).update({ b, status: "done", bClaimed: true, doneAt: Date.now() });
    $("scoreMsg").textContent = `${CH_RES[o.res]}!`;
    box.innerHTML = `<b>Em ${o.mine} – ${o.theirs} ${esc(c.toName)}</b><br>Thời gian: em ${chSec(o.tm)}, bạn ${chSec(o.tt)}. ${o.mine === o.theirs ? (o.res === "draw" ? "Bằng điểm và gần như bằng thời gian nên hoà." : "Bằng điểm nên ai nhanh hơn thắng.") : ""}`;
    chPrize(o.res);
  } catch (e) {
    $("scoreMsg").textContent = "Chưa gửi được kết quả"; box.className += " bad";
    box.textContent = permErr(e) ? "Lời thách đấu đã hết hạn hoặc đã được làm rồi." : "Kiểm tra mạng rồi thử lại sau nhé.";
  }
  $("scoreSub").textContent = "Câu có nhãn \"Cả hai cùng sai\" là câu nên xem kỹ lời giải.";
  const A = d.a || {};
  [...$("reviewList").children].forEach((el, k) => {
    const it = g.items[k]; if (!it) return; const ao = (A.ok || [])[it.idx];
    const tag = document.createElement("div"); tag.className = "chal-tag";
    tag.innerHTML = !it.ok && !ao ? `<span class="chip bad">Cả hai cùng sai</span>` : `<span class="hint">${esc(c.toName)}: ${ao ? "✓ đúng" : "✗ sai"}</span>`;
    (el.lastElementChild || el).appendChild(tag);
  });
}
// danh sách câu cả hai cùng sai, xem lại lời giải
function chWrongHtml(d) {
  const A = d.a || {}, B = d.b || {}, out = [];
  (d.qids || []).forEach((qid, i) => { if ((B.ok || [])[i] === false && (A.ok || [])[i] === false) { const q = bank.find((b) => b.id === qid); if (q) out.push(q); } });
  return out;
}
function chRow(d, side) {
  const other = side === "a" ? d.toName : d.fromName, when = new Date(d.at || 0).toLocaleDateString("vi-VN", { day: "2-digit", month: "2-digit" });
  let st;
  if (d.status === "done") { const o = chOutcome(d, side); st = `<b class="chal-${o.res}">${CH_RES[o.res]} ${o.mine}–${o.theirs}</b>`; }
  else if (chExpired(d)) st = `<span class="hint">Hết hạn</span>`;
  else st = side === "a" ? `<span class="hint">Chờ bạn làm · còn ${chHours(chLeft(d))}</span>` : `<span class="hint">Chờ em làm</span>`;
  const wrong = d.status === "done" ? chWrongHtml(d).length : 0;
  return `<li class="chal-row"><div><b>${side === "a" ? "Em → " : ""}${esc(other || "Bạn")}${side === "b" ? " → em" : ""}</b><div class="hint">${esc(d.topic || "Nhiều chủ đề")} · ${when}</div></div><div class="chal-st">${st}${wrong ? ` <button class="btn small" data-chw="${esc(d.id)}">${wrong} câu cùng sai</button>` : ""}</div></li>`;
}
function chStreak(all) {
  const done = all.filter((x) => x.d.status === "done").sort((x, y) => (y.d.doneAt || y.d.at) - (x.d.doneAt || x.d.at));
  let n = 0; for (const x of done) { if (chOutcome(x.d, x.side).res === "win") n++; else break; }
  return n;
}
function chRender() {
  const box = $("chalBox"); if (!box) return;
  if (!chOn()) { box.hidden = true; return; }
  box.hidden = false;
  if (isTeacher()) return chRenderTeacher(box);
  const head = `<h3 class="chal-h">⚔️ Thách đấu bạn bè</h3><p class="hint">Đấu ${CH_N} câu với bạn cùng lớp, không cần chơi cùng lúc: em làm trước, bạn có 24 giờ để làm cùng bộ câu đó. Ai đúng nhiều hơn thắng, bằng điểm thì ai nhanh hơn thắng. Thắng +${CH_WIN} token, hoà +${CH_DRAW} token.</p>`;
  if (!CH.key) { box.innerHTML = head + `<div class="notice">Hãy ghi lớp của em trong <b>Hồ sơ</b> để tìm bạn cùng lớp.</div>`; return; }
  if (CH.off) { box.innerHTML = head + `<div class="notice">Thầy cô đã tạm tắt Thách đấu cho lớp em.</div>`; chNotify(); return; }
  const keepTo = $("chTo") ? $("chTo").value : "", keepTopic = $("chTopic") ? $("chTopic").value : "";
  const wait = chWaiting().sort((a, b) => a.exp - b.exp);
  const left = Math.max(0, CH_MAX_DAY - chSentToday());
  const mates = CH.roster.slice().sort((a, b) => String(a.name).localeCompare(String(b.name), "vi"));
  const topics = topicsFor(studentGrade(), chPool(""));
  const all = CH.out.map((d) => ({ d, side: "a" })).concat(CH.inc.filter((d) => !(d.status === "open" && !chExpired(d))).map((d) => ({ d, side: "b" })));
  all.sort((x, y) => (y.d.doneAt || y.d.at || 0) - (x.d.doneAt || x.d.at || 0));
  const streak = chStreak(all);
  const cnt = new Map(); all.forEach((x) => { const id = x.side === "a" ? x.d.to : x.d.from, nm = x.side === "a" ? x.d.toName : x.d.fromName; const v = cnt.get(id) || { nm, n: 0 }; v.n++; cnt.set(id, v); });
  const fav = [...cnt.values()].sort((a, b) => b.n - a.n).slice(0, 3);
  box.innerHTML = head
    + (wait.length ? `<h4>Đang chờ em nhận đấu</h4><ul class="chal-list">${wait.map((d) => `<li class="chal-row inc"><div><b>${esc(d.fromName || "Bạn")}</b> thách đấu em<div class="hint">${esc(d.topic || "Nhiều chủ đề")} · ${(d.qids || []).length} câu · còn ${chHours(chLeft(d))}</div></div><button class="btn primary small" data-cha="${esc(d.id)}">Nhận đấu</button></li>`).join("")}</ul>` : "")
    + `<h4>Thách đấu một bạn</h4>`
    + (mates.length ? `<div class="grid chal-form"><div class="field"><label class="label" for="chTo">Bạn cùng lớp</label><select id="chTo">${mates.map((m) => `<option value="${esc(m.uid)}">${esc(m.name || "Bạn")}</option>`).join("")}</select></div><div class="field"><label class="label" for="chTopic">Chủ đề</label><select id="chTopic"><option value="">Tất cả chủ đề</option>${topics.map((t) => `<option value="${esc(t)}">${esc(t)}</option>`).join("")}</select></div></div><div class="row section-gap"><button class="btn primary" id="chGo"${left ? "" : " disabled"}>⚔️ Thách đấu ${CH_N} câu</button><span class="stat">Hôm nay còn ${left}/${CH_MAX_DAY} lượt gửi</span></div>`
      : `<div class="notice">Chưa thấy bạn nào cùng lớp ${esc((auth.profile || {}).cls || "")}. Bạn cùng lớp chỉ hiện ở đây sau khi bạn ấy đăng nhập GQUIZ.</div>`)
    + (streak >= 2 || fav.length ? `<div class="row chal-badges">${streak >= 2 ? `<span class="chip">🔥 Chuỗi ${streak} trận thắng</span>` : ""}${fav.length ? `<span class="hint">Đối thủ quen thuộc: ${fav.map((f) => `${esc(f.nm || "Bạn")} (${f.n})`).join(", ")}</span>` : ""}</div>` : "")
    + (all.length ? `<h4>Các trận gần đây</h4><ul class="chal-list">${all.slice(0, 10).map((x) => chRow(x.d, x.side)).join("")}</ul><div id="chWrong"></div>` : "");
  if ($("chTo") && keepTo && mates.some((m) => m.uid === keepTo)) $("chTo").value = keepTo;
  if ($("chTopic") && keepTopic && topics.includes(keepTopic)) $("chTopic").value = keepTopic;
  chNotify();
}
function chShowWrong(id) {
  const d = CH.out.concat(CH.inc).find((x) => x.id === id), host = $("chWrong"); if (!d || !host) return;
  const qs = chWrongHtml(d); host.innerHTML = `<h4>Câu cả hai cùng sai</h4>`; const ol = document.createElement("div"); ol.className = "review";
  qs.forEach((q, k) => { const el = document.createElement("div"); el.className = "review-item"; el.innerHTML = `<span class="mark no">✗</span><div><div class="qt"></div><div class="a1" style="margin-top:6px"></div><div class="ex" style="color:var(--muted);font-size:14px;margin-top:4px"></div></div>`; rich(el.querySelector(".qt"), `${k + 1}. ${q.q}`, q.qImg, "sm"); rich(el.querySelector(".a1"), "Đáp án: " + answerText(q)); if (q.explain) rich(el.querySelector(".ex"), q.explain); ol.appendChild(el); });
  host.appendChild(ol); if (host.scrollIntoView) host.scrollIntoView({ block: "nearest", behavior: "smooth" });
}
/* ---- giáo viên: thống kê theo lớp, bật/tắt cho từng lớp ---- */
function chTeacherClasses() {
  const m = new Map();
  (typeof profilesAll !== "undefined" ? profilesAll : []).forEach((p) => { if (!p || p.role === "teacher") return; const k = chKeyOf(p); if (k && !m.has(k)) m.set(k, String(p.cls || "").trim() + (p.school ? " · " + String(p.school).trim() : "")); });
  return [...m.entries()].sort((a, b) => a[1].localeCompare(b[1], "vi", { numeric: true }));
}
function chRenderTeacher(box) {
  const cls = chTeacherClasses(), keep = $("chCls") ? $("chCls").value : CH.tKey;
  box.innerHTML = `<h3 class="chal-h">⚔️ Thách đấu bạn bè · thống kê lớp</h3><p class="hint">Học sinh thách đấu nhau ${CH_N} câu, bạn được thách có 24 giờ để làm. Mỗi em gửi tối đa ${CH_MAX_DAY} lời mỗi ngày.</p>`
    + (cls.length ? `<div class="row"><select id="chCls" aria-label="Chọn lớp">${cls.map(([k, n]) => `<option value="${esc(k)}">${esc(n)}</option>`).join("")}</select><label class="row chal-sw"><input type="checkbox" id="chOn"${CH.tOff ? "" : " checked"}> Cho phép thách đấu ở lớp này</label></div><div id="chStats" class="section-gap"></div>` : `<div class="notice">Chưa có học sinh nào ghi lớp trong hồ sơ.</div>`);
  if (!cls.length) return;
  if (keep && cls.some(([k]) => k === keep)) $("chCls").value = keep;
  if (CH.tKey !== $("chCls").value || !CH.tStats) chTeacherLoad(); else chTeacherStats();
}
async function chTeacherLoad() {
  const key = $("chCls") && $("chCls").value; if (!key) return;
  CH.tKey = key; CH.tStats = null; if ($("chStats")) $("chStats").innerHTML = `<p class="hint">Đang tải…</p>`;
  try {
    const [s, c] = await Promise.all([withTimeout(db.collection("chal").where("key", "==", key).get(), 12000), withTimeout(db.doc("chalcfg/" + chCfgId(key)).get(), 12000).catch(() => null)]);
    if (CH.tKey !== key) return;
    CH.tStats = s.docs.map((d) => ({ id: d.id, ...d.data() })); CH.tOff = !!(c && c.exists && (c.data() || {}).off);
    if ($("chOn")) $("chOn").checked = !CH.tOff;
  } catch (e) { CH.tStats = []; if ($("chStats")) { $("chStats").innerHTML = `<p class="hint">Chưa tải được dữ liệu thách đấu.</p>`; return; } }
  chTeacherStats();
}
function chTeacherStats() {
  const host = $("chStats"); if (!host || !CH.tStats) return;
  const since = Date.now() - 7 * 864e5, list = CH.tStats.filter((d) => (d.at || 0) >= since);
  if (!list.length) { host.innerHTML = `<p class="hint">7 ngày qua lớp này chưa có trận thách đấu nào.</p>`; return; }
  const st = new Map(), tp = new Map();
  const S = (id, nm) => { if (!st.has(id)) st.set(id, { nm: nm || "?", sent: 0, got: 0, played: 0, win: 0 }); return st.get(id); };
  for (const d of list) {
    S(d.from, d.fromName).sent++; S(d.to, d.toName).got++;
    const t = tp.get(d.topic || "Nhiều chủ đề") || { n: 0, right: 0, tot: 0 }; t.n++;
    const add = (x) => { if (!x) return; (x.ok || []).forEach((v) => { if (v === true || v === false) { t.tot++; if (v) t.right++; } }); };
    add(d.a); if (d.status === "done") {
      add(d.b); const r = chCmp(d); S(d.from).played++; S(d.to).played++;
      if (r.w === "a") S(d.from).win++; else if (r.w === "b") S(d.to).win++;
    }
    tp.set(d.topic || "Nhiều chủ đề", t);
  }
  const done = list.filter((d) => d.status === "done").length;
  const rows = [...st.values()].sort((a, b) => b.sent + b.played - (a.sent + a.played));
  const tps = [...tp.entries()].sort((a, b) => b[1].n - a[1].n);
  host.innerHTML = `<p><b>${list.length}</b> lời thách đấu trong 7 ngày, <b>${done}</b> trận đã đấu xong.</p>`
    + `<div class="tablewrap"><table class="chal-tab"><thead><tr><th>Học sinh</th><th>Gửi</th><th>Được mời</th><th>Đã đấu</th><th>Thắng</th></tr></thead><tbody>${rows.map((r) => `<tr><td>${esc(r.nm)}</td><td>${r.sent}</td><td>${r.got}</td><td>${r.played}</td><td>${r.win}</td></tr>`).join("")}</tbody></table></div>`
    + `<h4>Chủ đề được chọn</h4><div class="tablewrap"><table class="chal-tab"><thead><tr><th>Chủ đề</th><th>Số trận</th><th>Tỉ lệ đúng</th></tr></thead><tbody>${tps.map(([k, t]) => { const p = t.tot ? Math.round(t.right / t.tot * 100) : 0; return `<tr><td>${esc(k)}</td><td>${t.n}</td><td${t.tot && p < 50 ? ' class="chal-low"' : ""}>${t.tot ? p + "%" : "—"}</td></tr>`; }).join("")}</tbody></table></div><p class="hint">Tỉ lệ đúng dưới 50% được tô đỏ: chủ đề cả lớp còn yếu.</p>`;
}
async function chToggle(on) {
  const key = CH.tKey; if (!key) return;
  try { await db.doc("chalcfg/" + chCfgId(key)).set({ key, off: !on, by: auth.id, at: Date.now() }); CH.tOff = !on; toast(on ? "Đã bật Thách đấu cho lớp này" : "Đã tắt Thách đấu cho lớp này"); }
  catch (e) { toast("Chưa lưu được thiết lập."); if ($("chOn")) $("chOn").checked = !CH.tOff; }
}
document.addEventListener("click", (e) => {
  const t = e.target; if (!t || !t.closest) return;
  if (t.closest("#chGo")) { chCreate(); return; }
  const a = t.closest("[data-cha]"); if (a) { chAccept(a.dataset.cha); return; }
  const w = t.closest("[data-chw]"); if (w) { chShowWrong(w.dataset.chw); return; }
});
document.addEventListener("change", (e) => {
  if (e.target && e.target.id === "chCls") chTeacherLoad();
  if (e.target && e.target.id === "chOn") chToggle(e.target.checked);
});
setInterval(() => { if (CH.uid && !$("view-play").hidden && (!game || game.done)) chRender(); }, 60e3);
