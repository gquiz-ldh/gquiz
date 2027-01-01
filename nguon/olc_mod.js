/* ===== Lớp online: dạy học trực tuyến + tin nhắn học sinh ↔ thầy cô =====
   olc/{sid}            buổi học (giáo viên ghi): lớp, tiêu đề, link phòng video, bảng chung, cho phép trò chuyện, kết quả khi kết thúc
   olcp/{sid}__{uid}    học sinh có mặt (nhịp 30 giây), giơ tay, câu trả lời (học sinh ghi của mình; giáo viên hạ tay)
   olcm/{id}            trò chuyện trong buổi học (ai trong lớp cũng thấy; giáo viên xoá được)
   dm/{uid}, dm/{uid}/m/{id}  tin nhắn riêng giữa một học sinh và thầy cô của trường
   ann/{id}             thông báo lớp (giáo viên ghi)
   Không có gọi video trong ứng dụng: giáo viên dán link Google Meet / Zoom / Jitsi, học sinh bấm để vào. */
const OL = { cu: "", linked: "", dmxMeta: [], seg: "live", key: "", subs: [], sessAll: [], past: [], pres: [], chat: [], sessSid: "", sessSubs: [], joined: "", hb: null, dmMeta: [], dmMsgs: [], dmOpen: "", dmSub: null, myMsgs: [], myMeta: null, ann: [], cls: "", built: "", pick: "", seenSess: {}, lastMsgAt: 0, tick: null };
try { OL.cls = localStorage.getItem("gquiz-ol-cls") || ""; } catch (e) {}
const olNow = () => Date.now();
const olT = (ms) => ms ? new Date(ms).toLocaleTimeString("vi-VN", { hour: "2-digit", minute: "2-digit" }) : "";
const olD = (ms) => ms ? new Date(ms).toLocaleDateString("vi-VN", { day: "2-digit", month: "2-digit" }) + " " + olT(ms) : "";
const olMyCls = () => String((auth.profile && auth.profile.cls) || "");
const olOk = () => !!(db && auth.id && auth.role !== "guest");
const olLocal = () => auth.kind === "local";
/* tài khoản lớp (chỉ có ở bản Claude): hộp thư nằm trong vùng riêng của tài khoản Claude đang dùng, tách theo tên đăng nhập;
   dmx/acc~<tên>~<mã tài khoản Claude> là mục lục để giáo viên thấy. Bản Claude không cho "ghi được mà không đọc được",
   nên mục lục chỉ có tên, lớp, thời điểm (không có nội dung tin), và đường tới hộp thư luôn lấy từ tên mục, không lấy từ dữ liệu trong mục */
const olCanDm = () => olOk() && (!olLocal() || olCuOk(OL.cu));
const olAccU = () => safeId(auth.user || String(auth.id || "").replace(/^acc:/, ""));
const olCuOk = (cu) => /^[A-Za-z0-9_\-]{1,120}$/.test(String(cu || ""));
const olAccId = (u, cu) => "acc~" + u + "~" + cu;
const olParseAcc = (id) => { const m = /^acc~([a-z0-9._]{1,40})~([A-Za-z0-9_\-]{1,120})$/.exec(String(id || "")); return m ? { u: m[1], cu: m[2] } : null; };
const olThOf = (m) => { const a = olParseAcc(m && m.id); return a ? { id: m.id, rec: "dmx/" + m.id, base: "dm/" + a.cu + "/a/" + a.u, cu: a.cu, u: a.u } : { id: m.id, rec: "dm/" + m.id, base: "dm/" + m.id }; };
const olMyTh = () => olLocal() ? (olCuOk(OL.cu) ? olThOf({ id: olAccId(olAccU(), OL.cu) }) : null) : olThOf({ id: auth.id });
const olInbox = () => OL.dmMeta.concat(OL.dmxMeta).sort((a, b) => (b.lastAt || 0) - (a.lastAt || 0));
const OL_URL = (sid) => APP_URL + "#lop=" + sid;
/* hộp thư để giáo viên nhắn: học sinh tài khoản riêng → mã của em; tài khoản lớp → máy em đã dùng (từ điểm danh hoặc từ tin em đã gửi) */
const olPDm = (p) => { const id = String(p && p.uid || ""); if (!id) return ""; if (!id.startsWith("acc:")) return id; const u = safeId(id.slice(4)); return olCuOk(p.cu) && olParseAcc(olAccId(u, p.cu)) ? olAccId(u, p.cu) : ""; };
const olRosterDm = (rid) => { rid = String(rid || ""); if (!rid.startsWith("acc:")) return rid; const u = safeId(rid.slice(4)); const m = olInbox().find((x) => x.u === u && olParseAcc(x.id)); return m ? m.id : ""; };
const olId = () => olNow().toString(36) + Math.random().toString(36).slice(2, 7);
const olSkOk = (d) => { const sk = ktSk(); return !FB || !sk || !d.sk || d.sk === sk; };
const olOnline = (p) => p && p.at && olNow() - p.at < 75000;
const olLink = (u) => /^https:\/\/[^\s"'<>]+$/i.test(String(u || "").trim()) ? String(u).trim() : "";
const olTxt = (t) => esc(String(t || "")).replace(/\n/g, "<br>");
const olSess = () => OL.sessAll.filter(olSkOk);
const olMine = () => olSess().find((s) => s.by === auth.id) || null;
const olForMe = () => olSess().filter((s) => !s.cls || exClsMatch(s.cls, olMyCls()) || s.id === OL.linked);
const olCur = () => isTeacher() ? olMine() : (olSess().find((s) => s.id === OL.joined) || null);
/* ---- đăng ký nhận dữ liệu ---- */
function olUnsub() {
  OL.subs.forEach((f) => { try { f(); } catch (e) {} }); OL.subs = [];
  if (OL.dmSub) { try { OL.dmSub(); } catch (e) {} OL.dmSub = null; }
  olSessWatch(""); olLeave(true);
  Object.assign(OL, { sessAll: [], past: [], dmMeta: [], dmxMeta: [], dmMsgs: [], dmOpen: "", myMsgs: [], myMeta: null, ann: [], built: "" });
}
function olSubscribe() {
  const key = olOk() ? auth.id + "|" + auth.role : "";
  if (key === OL.key) return; OL.key = key; olUnsub(); olBadge();
  if (!key) return;
  const sub = (q, fn) => { try { OL.subs.push(q.onSnapshot(fn, () => {})); } catch (e) {} };
  sub(db.collection("olc").where("on", "==", true), (snap) => { OL.sessAll = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) })); olAfterSess(); });
  sub(db.collection("ann"), (snap) => { OL.ann = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) })).filter(olSkOk).sort((a, b) => (b.at || 0) - (a.at || 0)).slice(0, 40); olChanged("msg"); });
  if (isTeacher()) {
    sub(db.collection("olc").where("by", "==", auth.id), (snap) => { OL.past = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) })).filter((s) => !s.on).sort((a, b) => (b.startAt || 0) - (a.startAt || 0)).slice(0, 15); olChanged("live"); });
    sub(db.collection("dm"), (snap) => { OL.dmMeta = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) })).filter(olSkOk); olChanged("msg"); });
    if (!FB) sub(db.collection("dmx"), (snap) => { OL.dmxMeta = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) })).filter((m) => olParseAcc(m.id) && olSkOk(m)).map((m) => ({ ...m, u: olParseAcc(m.id).u, lastT: m.lastBy === "t" ? "Thầy cô đã trả lời" : "Tin nhắn mới – bấm để xem" })); olChanged("msg"); });
  } else if (olLocal()) {
    if (!FB) (async () => { let me = null; try { me = userCap && userCap.me ? await withTimeout(userCap.me(), 10000) : null; } catch (e) {} if (!me || !me.id || OL.key !== key) return; OL.cu = String(me.id); olStuDmSub(sub); olChanged("msg"); olChanged("live"); if (OL.joined) olPresUpd({ cu: OL.cu }, true); })();
  } else olStuDmSub(sub);
  if (!OL.tick) OL.tick = setInterval(() => { if (olViewing("live") && olCur()) olUpdate(); }, 15000);
}
function olStuDmSub(sub) {
  const th = olMyTh(); if (!th) return;
  {
    sub(db.doc(th.base), (sn) => { OL.myMeta = sn && sn.exists ? sn.data() : null; olChanged("msg"); });
    sub(db.collection(th.base + "/m").orderBy("at", "desc").limit(100), (snap) => {
      const prev = OL.lastMsgAt; OL.myMsgs = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) })).sort((a, b) => (a.at || 0) - (b.at || 0));
      const lastT = OL.myMsgs.filter((m) => m.by === "t").pop();
      if (lastT && prev && lastT.at > prev && !olViewing("msg")) toast("💬 " + (lastT.name || "Thầy cô") + " vừa nhắn: " + String(lastT.t || "").slice(0, 60));
      OL.lastMsgAt = Math.max(prev || 0, lastT ? lastT.at : 0) || olNow();
      olChanged("msg");
    });
  }
}
const olViewing = (seg) => !$("view-online").hidden && (!seg || OL.seg === seg);
function olAfterSess() {
  if (!isTeacher()) {
    olForMe().forEach((s) => { if (!OL.seenSess[s.id]) { OL.seenSess[s.id] = 1; if (!olViewing("live")) toast("🔴 " + (s.cls ? "Lớp " + s.cls : "Lớp em") + " đang học trực tuyến: " + (s.title || "") + " – mở mục Lớp online để vào lớp"); } });
    if (OL.joined && !olForMe().some((s) => s.id === OL.joined)) { olLeave(); toast("Buổi học trực tuyến đã kết thúc"); }
    if (OL.linked && !OL.joined && olSess().some((s) => s.id === OL.linked)) { const sid = OL.linked; try { localStorage.removeItem("gquiz-ol-link"); } catch (e) {} setTimeout(() => olJoin(sid), 0); }
  }
  const cur = olCur(); olSessWatch(cur ? cur.id : "");
  olChanged("live");
}
function olSessWatch(sid) {
  if (sid === OL.sessSid) return;
  OL.sessSubs.forEach((f) => { try { f(); } catch (e) {} }); OL.sessSubs = []; OL.sessSid = sid; OL.pres = []; OL.chat = [];
  if (!sid || !db) return;
  try { OL.sessSubs.push(db.collection("olcp").where("sid", "==", sid).onSnapshot((snap) => { OL.pres = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) })); olChanged("live"); }, () => {})); } catch (e) {}
  try { OL.sessSubs.push(db.collection("olcm").where("sid", "==", sid).onSnapshot((snap) => { OL.chat = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) })).sort((a, b) => (a.at || 0) - (b.at || 0)).slice(-150); olChanged("live"); }, () => {})); } catch (e) {}
}
function olChanged(seg) { olBadge(); if (olViewing(seg)) olUpdate(); }
/* ---- số trên tab ---- */
function olUnread() {
  if (isTeacher()) return olInbox().filter((m) => m.lastBy === "s" && (m.lastAt || 0) > (m.seenT || 0)).length;
  const seen = (OL.myMeta && OL.myMeta.seenS) || 0;
  let annSeen = 0; try { annSeen = +localStorage.getItem("gquiz-ol-ann-" + auth.id) || 0; } catch (e) {}
  return OL.myMsgs.filter((m) => m.by === "t" && m.at > seen).length + olAnnMine().filter((a) => a.at > annSeen).length;
}
const olAnnMine = () => isTeacher() ? OL.ann : OL.ann.filter((a) => !a.cls || exClsMatch(a.cls, olMyCls()));
function olBadge() {
  const b = $("olBadge"); if (!b) return;
  const n = olOk() ? olUnread() : 0, live = olOk() && (isTeacher() ? !!olMine() : olForMe().length > 0);
  b.hidden = !n && !live; b.textContent = n ? String(n) : "LIVE"; b.classList.toggle("ol-live", !n && live);
}
/* ---- khung trang ---- */
function olRender() { OL.built = ""; olUpdate(); }
function olUpdate() {
  const box = $("olBody"); if (!box) return;
  $("olSeg").querySelectorAll("button").forEach((b) => { const on = b.dataset.s === OL.seg; b.classList.toggle("on", on); b.setAttribute("aria-checked", String(on)); });
  if (!olOk()) { box.innerHTML = `<div class="notice">Thầy cô và học sinh cần đăng nhập để dùng lớp học trực tuyến và tin nhắn.</div>`; OL.built = ""; return; }
  if (OL.seg === "msg") return olMsgUpdate(box);
  return isTeacher() ? olTeachLive(box) : olStuLive(box);
}
/* ================= BUỔI HỌC: GIÁO VIÊN ================= */
function olTeachLive(box) {
  const s = olMine();
  if (!s) {
    if (OL.built !== "t-idle") {
      OL.built = "t-idle";
      box.innerHTML = `<div class="card ol-card"><h3>🔴 Mở buổi học trực tuyến</h3>
        <div class="ol-form"><label>Lớp <input id="olFCls" placeholder="VD: 8A (gõ 8 = cả khối 8)" maxlength="20"></label>
        <label>Tiêu đề buổi học <input id="olFTitle" placeholder="VD: Ôn tập chương I – Đa thức" maxlength="120"></label>
        <label>Link phòng video (không bắt buộc) <span class="row" style="gap:6px"><input id="olFLink" placeholder="https://meet.google.com/… hoặc Zoom, Jitsi" maxlength="300" style="flex:1"><button type="button" class="btn small" id="olJitsi" title="Tạo một phòng video Jitsi riêng cho buổi học">🎥 Tạo phòng riêng</button></span></label></div>
        <p class="hint">Bấm <b>🎥 Tạo phòng riêng</b> để có ngay một phòng video Jitsi miễn phí, tên phòng ngẫu nhiên khó đoán (thầy cô vào phòng trước, Jitsi có thể yêu cầu đăng nhập Google một lần để làm chủ phòng; học sinh vào sau không cần tài khoản). Sau khi bắt đầu, bấm <b>🔗 Link vào lớp</b> để gửi link hoặc mã QR cho học sinh qua Zalo: bấm là vào thẳng buổi học. GQUIZ không tự gọi video. Thầy cô tạo phòng trên Google Meet, Zoom hoặc Jitsi rồi dán link vào đây, học sinh bấm một nút là vào phòng. Trong GQUIZ thầy cô đưa nội dung lên bảng chung, hỏi cả lớp và xem ngay kết quả, điểm danh, xem ai giơ tay, trò chuyện với lớp.</p>
        <button type="button" class="btn primary" id="olStart">Bắt đầu buổi học</button></div>
        <div class="card ol-card"><h3>📚 Buổi học đã dạy</h3><div id="olPast"></div></div>`;
      $("olFCls").value = OL.cls;
      $("olStart").onclick = olStart;
      $("olJitsi").onclick = () => { const cls = ($("olFCls").value.trim() || "Lop").replace(/[^A-Za-z0-9]/g, ""); const r = Array.from(crypto.getRandomValues(new Uint8Array(8)), (x) => "abcdefghjkmnpqrstuvwxyz23456789"[x % 31]).join(""); $("olFLink").value = "https://meet.jit.si/GQUIZ-" + cls + "-" + r; };
    }
    olPastRender();
    return;
  }
  if (OL.built !== "t-on-" + s.id) {
    OL.built = "t-on-" + s.id;
    box.innerHTML = `<div class="card ol-card ol-headcard"><div class="row" style="gap:8px;flex-wrap:wrap;align-items:center"><span class="ol-dot"></span><b id="olHT"></b><span class="hint" id="olHS"></span><span class="spacer"></span><span id="olVid"></span><button type="button" class="btn small" id="olLinkB">🔗 Link vào lớp</button><button type="button" class="btn small" id="olChatTg"></button><button type="button" class="btn small danger" id="olEnd">Kết thúc buổi học</button></div>
      <div id="olLinkBox" class="ol-linkbox" hidden><canvas id="olQr" width="200" height="200"></canvas><div style="flex:1;min-width:220px"><b>Link vào lớp của buổi học này</b><div class="row" style="gap:6px;margin:6px 0"><input id="olLinkIn" readonly style="flex:1"><button type="button" class="btn small primary" id="olLinkCopy">Sao chép</button></div><p class="hint">Gửi link qua Zalo / Messenger hoặc chiếu mã QR lên màn hình. Học sinh bấm link là mở thẳng buổi học (cần đăng nhập GQUIZ; em ở lớp khác vẫn vào được nếu có link). Link hết tác dụng khi thầy cô kết thúc buổi học.</p></div></div></div>
      <div class="ol-grid"><div>
        <div class="card ol-card"><h3>🧑‍🏫 Bảng chung</h3><div id="olBoard" class="ol-board"></div><div id="olStats"></div>
          <div class="ol-tools"><textarea id="olTxt" rows="3" placeholder="Gõ nội dung, đề bài, lời dặn… (dùng $…$ cho công thức)"></textarea>
          <div class="row" style="gap:6px;flex-wrap:wrap"><button type="button" class="btn primary small" id="olPutTxt">Đưa lên bảng</button><button type="button" class="btn small" id="olPoll">Hỏi nhanh A/B/C/D</button><select id="olPollAns" aria-label="Đáp án đúng của câu hỏi nhanh"><option value="">(chưa đặt đáp án)</option><option value="0">Đáp án A</option><option value="1">Đáp án B</option><option value="2">Đáp án C</option><option value="3">Đáp án D</option></select><button type="button" class="btn small" id="olClear">Xoá bảng</button></div>
          <div class="ol-pick"><input id="olQSearch" type="search" placeholder="Tìm câu hỏi trong ngân hàng để hỏi cả lớp…"><div id="olQList"></div></div></div></div>
      </div><div>
        <div class="card ol-card"><h3>👥 Học sinh <span class="hint" id="olPCount"></span></h3><div id="olPeople"></div></div>
        <div class="card ol-card"><h3>💬 Trò chuyện của lớp</h3><div id="olChat" class="ol-chat"></div><div class="row ol-send"><input id="olChatIn" maxlength="500" placeholder="Nhắn cho cả lớp…"><button type="button" class="btn primary small" id="olChatSend">Gửi</button></div></div>
      </div></div>`;
    $("olEnd").onclick = olEnd;
    $("olLinkIn").value = OL_URL(s.id);
    $("olLinkB").onclick = () => { const b = $("olLinkBox"); b.hidden = !b.hidden; if (!b.hidden) liveQr($("olQr"), OL_URL(s.id)).catch(() => {}); };
    $("olLinkCopy").onclick = () => { const inp = $("olLinkIn"); try { navigator.clipboard.writeText(inp.value).then(() => toast("Đã sao chép link vào lớp"), () => { inp.select(); toast("Nhấn Ctrl+C để sao chép"); }); } catch (e) { inp.select(); toast("Nhấn Ctrl+C để sao chép"); } };
    $("olChatTg").onclick = () => olSessUpd({ chat: !olMine().chat });
    $("olPutTxt").onclick = () => { const t = $("olTxt").value.trim(); if (!t) return toast("Gõ nội dung trước đã"); olBoardSet({ t: "text", text: t.slice(0, 3000) }); };
    $("olPoll").onclick = () => { const a = $("olPollAns").value; olBoardSet({ t: "poll", text: $("olTxt").value.trim().slice(0, 1000), ans: a === "" ? -1 : +a }); };
    $("olClear").onclick = () => olBoardSet(null);
    $("olQSearch").oninput = olQPick; olQPick();
    olChatWire();
    $("olPeople").onclick = (ev) => { const b = ev.target.closest("button[data-low]"); if (b) db.doc("olcp/" + b.dataset.low).update({ hand: 0 }).catch(() => {}); const m = ev.target.closest("button[data-dm]"); if (m) { OL.seg = "msg"; olDmOpen(m.dataset.dm, m.dataset.name, m.dataset.cls); olRender(); } };
  }
  $("olHT").textContent = (s.title || "Buổi học") + (s.cls ? " · Lớp " + s.cls : "");
  $("olHS").textContent = `bắt đầu ${olT(s.startAt)} · đã ${Math.max(1, Math.round((olNow() - s.startAt) / 60000))} phút`;
  const lk = olLink(s.link); $("olVid").innerHTML = lk ? `<a class="btn small primary" href="${esc(lk)}" target="_blank" rel="noopener">🎥 Vào phòng video</a>` : "";
  $("olChatTg").textContent = s.chat ? "🔇 Tắt trò chuyện của HS" : "💬 Cho HS trò chuyện";
  olBoardRender($("olBoard"), s, true); olStatsRender(s); olPeopleRender(s); olChatRender(s);
}
async function olStart() {
  const cls = $("olFCls").value.trim().replace(/^lớp\s*/i, ""), title = $("olFTitle").value.trim(), link = $("olFLink").value.trim();
  if (!cls) return toast("Nhập lớp học trực tuyến (VD: 8A)");
  if (link && !olLink(link)) return toast("Link phòng video phải bắt đầu bằng https://");
  OL.cls = cls; try { localStorage.setItem("gquiz-ol-cls", cls); } catch (e) {}
  const sid = "s" + olId(), doc = { on: true, cls, subj: curSubject, title: title || "Buổi học " + curSubject, link: olLink(link), by: auth.id, byName: String(auth.name || "Giáo viên").slice(0, 60), sk: ktSk(), startAt: olNow(), board: null, chat: true, res: [] };
  try { await db.doc("olc/" + sid).set(doc); } catch (e) { return toast("Không mở được buổi học: " + (e && e.message || e)); }
  OL.sessAll = OL.sessAll.filter((x) => x.id !== sid).concat([{ id: sid, ...doc }]); olAfterSess(); toast("Đã mở buổi học. Học sinh lớp " + cls + " sẽ thấy nút Vào lớp.");
}
async function olSessUpd(patch) { const s = olMine(); if (!s) return; Object.assign(s, patch); try { await db.doc("olc/" + s.id).update(patch); } catch (e) { toast("Không cập nhật được: " + (e && e.message || e)); } olUpdate(); }
/* kết quả câu hỏi đang trên bảng (để lưu lại khi đổi bảng / kết thúc) */
function olResult(s) {
  const b = s && s.board; if (!b || b.t === "text") return null;
  const ans = OL.pres.filter((p) => p.ans && p.ans.qid === b.qid);
  const ok = ans.filter((p) => p.ans.ok === true).length;
  return { q: String(b.t === "poll" ? (b.text || "Câu hỏi nhanh A/B/C/D") : ktPlain(b.q && b.q.q || "")).slice(0, 160), n: ans.length, ok: b.t === "poll" && b.ans < 0 ? -1 : ok, at: b.at || 0 };
}
async function olBoardSet(board) {
  const s = olMine(); if (!s) return;
  const r = olResult(s), res = (s.res || []).slice(-40); if (r && r.n) res.push(r);
  const nb = board ? { ...board, qid: olId(), at: olNow(), reveal: false } : null;
  await olSessUpd({ board: nb, res });
  if (board && board.t === "text") $("olTxt").value = "";
}
function olQPick() {
  const box = $("olQList"); if (!box) return;
  const q = ktNorm($("olQSearch").value.trim());
  let pool = []; try { pool = vis().concat(visCommon()).filter((x) => x.type !== "essay"); } catch (e) {}
  const hit = q ? pool.filter((x) => ktNorm(ktPlain(x.q || "") + " " + (x.topic || "")).includes(q)) : [];
  box.innerHTML = !q ? `<p class="hint">Gõ vài chữ của đề bài hoặc chủ đề để tìm câu hỏi môn ${esc(curSubject)}.</p>` : hit.length ? "" : `<p class="hint">Không tìm thấy câu phù hợp.</p>`;
  hit.slice(0, 8).forEach((x) => {
    const r = document.createElement("div"); r.className = "ol-qrow";
    const t = document.createElement("span"); t.className = "ol-qt"; rich(t, x.q, null, "sm");
    const b = document.createElement("button"); b.type = "button"; b.className = "btn small primary"; b.textContent = "Hỏi cả lớp";
    b.onclick = () => { const qq = { q: x.q, type: qType(x), choices: x.choices || [], answer: x.answer ?? null, truth: x.truth || null, alts: x.alts || null, explain: x.explain || "", topic: x.topic || "" }; if (x.qImg && String(x.qImg).length < 300000) qq.qImg = x.qImg; if (x.choiceImgs && JSON.stringify(x.choiceImgs).length < 300000) qq.choiceImgs = x.choiceImgs; olBoardSet({ t: "q", q: JSON.parse(JSON.stringify(qq)) }); };
    r.append(t, b); box.appendChild(r);
  });
  typeset(box);
}
function olStatsRender(s) {
  const box = $("olStats"), b = s.board; if (!box) return;
  if (!b || b.t === "text") { box.innerHTML = ""; return; }
  const here = OL.pres.filter(olOnline).length, ans = OL.pres.filter((p) => p.ans && p.ans.qid === b.qid);
  const type = b.t === "poll" ? "poll" : b.q.type;
  let bars = "";
  if (type === "mc" || type === "poll") {
    const n = type === "poll" ? 4 : (b.q.choices || []).length, cnt = Array(n).fill(0); ans.forEach((p) => { if (cnt[p.ans.v] !== undefined) cnt[p.ans.v]++; });
    const right = type === "poll" ? b.ans : b.q.answer;
    bars = cnt.map((c, i) => `<div class="ol-bar${i === right ? " ok" : ""}"><span>${LETTERS[i]}</span><i style="width:${ans.length ? Math.round(c / ans.length * 100) : 0}%"></i><b>${c}</b></div>`).join("");
  } else if (type === "short") {
    const m = {}; ans.forEach((p) => { const k = String(p.ans.v || "").trim().slice(0, 40); m[k] = (m[k] || 0) + 1; });
    bars = Object.entries(m).sort((a, b) => b[1] - a[1]).slice(0, 8).map(([k, c]) => `<span class="chip">${esc(k)} · ${c}</span>`).join(" ");
  }
  const ok = ans.filter((p) => p.ans.ok === true).length, hasKey = !(type === "poll" && b.ans < 0);
  box.innerHTML = `<div class="ol-stat"><b>${ans.length}</b>/${here} em đã trả lời${hasKey && ans.length ? ` · <b>${ok}</b> em đúng (${Math.round(ok / ans.length * 100)}%)` : ""}${b.reveal ? " · đã hiện đáp án" : ` <button type="button" class="btn small" id="olReveal">Hiện đáp án cho lớp</button>`}</div><div class="ol-bars">${bars}</div>`;
  const rv = $("olReveal"); if (rv) rv.onclick = () => olSessUpd({ board: { ...b, reveal: true } });
}
function olRoster(cls) {
  const sk = ktSk(), seen = new Set(), out = [];
  (profilesAll || []).concat(accountsAll || []).forEach((p) => {
    if (!p || seen.has(p.id) || p.role === "teacher" || p.role === "pending" || p.disabled) return;
    if (cls && !exClsMatch(cls, p.cls || "")) return;
    if (FB && sk && p.schoolKey && p.schoolKey !== sk) return;
    seen.add(p.id); out.push({ id: p.id, name: p.name || "Học sinh", cls: p.cls || "" });
  });
  return out.sort((a, b) => a.name.localeCompare(b.name, "vi"));
}
function olPeopleRender(s) {
  const box = $("olPeople"); if (!box) return;
  const on = OL.pres.filter(olOnline), hands = on.filter((p) => p.hand).sort((a, b) => a.hand - b.hand), joined = new Set(OL.pres.map((p) => p.uid));
  const absent = olRoster(s.cls).filter((r) => !joined.has(r.id));
  $("olPCount").textContent = `· ${on.length} em đang trong lớp`;
  const chip = (p) => `<span class="chip ol-p${olOnline(p) ? " on" : ""}" title="${olOnline(p) ? "Đang trong lớp" : "Đã rời lớp"}">${esc(p.name || "HS")}${p.cls ? ` <small>${esc(p.cls)}</small>` : ""}${olPDm(p) ? ` <button type="button" class="ol-x" data-dm="${esc(olPDm(p))}" data-name="${esc(p.name || "")}" data-cls="${esc(p.cls || "")}" title="Nhắn riêng">✉️</button>` : ""}</span>`;
  box.innerHTML = (hands.length ? `<div class="ol-hands"><b>✋ Đang giơ tay:</b> ${hands.map((p) => `<span class="chip ol-hand">${esc(p.name)} <small>${olT(p.hand)}</small> <button type="button" class="btn small" data-low="${esc(p.id)}">Hạ tay</button></span>`).join(" ")}</div>` : "")
    + `<div class="ol-plist">${OL.pres.length ? OL.pres.slice().sort((a, b) => (a.name || "").localeCompare(b.name || "", "vi")).map(chip).join(" ") : `<span class="hint">Chưa có học sinh nào vào lớp.</span>`}</div>`
    + (absent.length ? `<details class="ol-abs"><summary>Chưa vào lớp (${absent.length})</summary>${absent.map((r) => `<span class="chip">${esc(r.name)}</span>`).join(" ")}</details>` : "");
}
async function olEnd() {
  const s = olMine(); if (!s || !confirm("Kết thúc buổi học? Học sinh sẽ rời lớp, điểm danh và kết quả được lưu lại.")) return;
  const r = olResult(s), res = (s.res || []).slice(-40); if (r && r.n) res.push(r);
  const att = OL.pres.map((p) => ({ uid: String(p.uid || ""), name: String(p.name || "").slice(0, 60), cls: String(p.cls || ""), min: Math.max(1, Math.round(((p.at || p.join || 0) - (p.join || p.at || 0)) / 60000)) }));
  try { await db.doc("olc/" + s.id).update({ on: false, endAt: olNow(), board: null, res, att }); } catch (e) { return toast("Không kết thúc được: " + (e && e.message || e)); }
  OL.sessAll = OL.sessAll.filter((x) => x.id !== s.id); olAfterSess(); toast("Đã kết thúc buổi học và lưu điểm danh");
}
function olPastRender() {
  const box = $("olPast"); if (!box) return;
  if (!OL.past.length) { box.innerHTML = `<p class="hint">Chưa có buổi học nào.</p>`; return; }
  box.innerHTML = OL.past.map((s) => {
    const att = s.att || [], res = s.res || [];
    return `<details class="ol-pastrow"><summary><b>${esc(s.title || "Buổi học")}</b> · Lớp ${esc(s.cls || "")} · ${olD(s.startAt)} · ${att.length} em tham gia</summary>
      <p><b>Điểm danh:</b> ${att.length ? att.map((a) => `${esc(a.name)} (${a.min}′)`).join(", ") : "không có"}</p>
      ${res.length ? `<p><b>Câu hỏi đã hỏi:</b></p><ol>${res.map((r) => `<li>${ktTxt(r.q)} – ${r.n} em trả lời${r.ok >= 0 ? `, ${r.ok} em đúng` : ""}</li>`).join("")}</ol>` : ""}
      <button type="button" class="btn small" data-del="${esc(s.id)}">Xoá buổi học này</button></details>`;
  }).join("");
  typeset(box);
  box.onclick = async (ev) => { const b = ev.target.closest("button[data-del]"); if (!b || !confirm("Xoá buổi học này khỏi danh sách?")) return; try { await db.doc("olc/" + b.dataset.del).delete(); OL.past = OL.past.filter((x) => x.id !== b.dataset.del); olPastRender(); } catch (e) { toast("Không xoá được"); } };
}
/* ================= BẢNG CHUNG (dùng chung GV/HS) ================= */
function olBoardRender(box, s, teacher) {
  const b = s.board, k = b ? b.qid + (b.reveal ? "r" : "") : "none";
  const me = !teacher ? OL.pres.find((p) => p.uid === auth.id) : null, myAns = me && me.ans && b && me.ans.qid === b.qid ? me.ans : null;
  const kk = k + (myAns ? "a" : "");
  if (box.dataset.k === kk) return; box.dataset.k = kk; box.innerHTML = "";
  if (!b) { box.innerHTML = `<p class="hint">${teacher ? "Bảng đang trống. Gõ nội dung hoặc chọn câu hỏi bên dưới để đưa lên bảng." : "Thầy cô chưa đưa nội dung lên bảng."}</p>`; return; }
  if (b.t === "text") { const d = document.createElement("div"); d.className = "ol-btext"; d.innerHTML = ktTxt(b.text); box.appendChild(d); typeset(d); return; }
  const wrap = document.createElement("div");
  if (b.t === "poll") {
    wrap.innerHTML = `<div class="hint">⚡ Câu hỏi nhanh</div>` + (b.text ? `<div class="ol-btext">${ktTxt(b.text)}</div>` : `<p>Nghe thầy cô đọc câu hỏi rồi chọn đáp án.</p>`);
    const row = document.createElement("div"); row.className = "ol-pollrow";
    for (let i = 0; i < 4; i++) { const bt = document.createElement("button"); bt.type = "button"; bt.className = "ktp-opt ol-poll"; bt.textContent = LETTERS[i]; if (teacher || myAns || b.reveal) bt.disabled = true; if (myAns && myAns.v === i) bt.classList.add("pick"); if (b.reveal && b.ans === i) bt.classList.add("good"); bt.onclick = () => olAnswer(b, i, b.ans < 0 ? null : i === b.ans); row.appendChild(bt); }
    wrap.appendChild(row);
  } else {
    const q = b.q, qt = document.createElement("div"); qt.className = "ktp-qt"; rich(qt, q.q, q.qImg); wrap.appendChild(qt);
    if (q.type === "mc") {
      const grid = document.createElement("div"); grid.className = "ktp-ch";
      (q.choices || []).forEach((c, i) => { const bt = document.createElement("button"); bt.type = "button"; bt.className = "ktp-opt"; const l = document.createElement("b"); l.textContent = LETTERS[i] + ". "; const sp = document.createElement("span"); rich(sp, c, (q.choiceImgs || [])[i], "sm"); bt.append(l, sp); if (teacher || myAns || b.reveal) bt.disabled = true; if (myAns && myAns.v === i) bt.classList.add("pick"); if (b.reveal && i === q.answer) bt.classList.add("good"); bt.onclick = () => olAnswer(b, i, i === q.answer); grid.appendChild(bt); });
      wrap.appendChild(grid);
    } else if (q.type === "tf") {
      const pick = (q.choices || []).map((_, i) => myAns && Array.isArray(myAns.v) ? myAns.v[i] : null), list = document.createElement("div"); list.className = "ktp-tf";
      const chk = document.createElement("button"); chk.type = "button"; chk.className = "btn primary small"; chk.textContent = "Gửi câu trả lời"; chk.disabled = true;
      (q.choices || []).forEach((c, i) => { const r = document.createElement("div"); r.className = "ktp-tfr" + (b.reveal && q.truth ? (pick[i] === q.truth[i] ? " good" : pick[i] === null ? "" : " bad") : ""); const tx = document.createElement("span"); rich(tx, "abcdefgh"[i] + ") " + c); r.appendChild(tx);
        [[true, "Đúng"], [false, "Sai"]].forEach(([v, l]) => { const bt = document.createElement("button"); bt.type = "button"; bt.className = "btn small" + (pick[i] === v ? " primary" : ""); bt.textContent = l + (b.reveal && q.truth && q.truth[i] === v ? " ✓" : ""); bt.disabled = !!(teacher || myAns || b.reveal); bt.onclick = () => { pick[i] = v; r.querySelectorAll("button").forEach((x) => x.classList.toggle("primary", x === bt)); chk.disabled = pick.some((x) => x === null); }; r.appendChild(bt); });
        list.appendChild(r); });
      chk.onclick = () => olAnswer(b, pick.slice(), !!q.truth && q.truth.every((v, i) => pick[i] === v));
      wrap.appendChild(list); if (!teacher && !myAns && !b.reveal) wrap.appendChild(chk);
    } else {
      if (!teacher && !myAns && !b.reveal) { const row = document.createElement("div"); row.className = "row"; row.style.gap = "8px"; const inp = document.createElement("input"); inp.placeholder = "Nhập đáp án"; inp.style.flex = "1 1 200px"; const bt = document.createElement("button"); bt.type = "button"; bt.className = "btn primary small"; bt.textContent = "Gửi"; const go = () => { if (!inp.value.trim()) return; olAnswer(b, inp.value.trim().slice(0, 100), (() => { try { return checkShort(q, inp.value); } catch (e) { return false; } })()); }; bt.onclick = go; inp.onkeydown = (e) => { if (e.key === "Enter") go(); }; row.append(inp, bt); wrap.appendChild(row); }
      else if (myAns) { const p = document.createElement("p"); p.innerHTML = `Em đã trả lời: <b>${esc(myAns.v)}</b>`; wrap.appendChild(p); }
      if (b.reveal || teacher) { const p = document.createElement("p"); p.innerHTML = `Đáp án: <b>${esc(q.answer)}</b>`; wrap.appendChild(p); }
    }
    if ((b.reveal || teacher) && q.explain) { const ex = document.createElement("div"); ex.className = "hint ol-exp"; rich(ex, "💡 " + q.explain); wrap.appendChild(ex); }
  }
  if (!teacher) { const st = document.createElement("div"); st.className = "ol-mystat"; st.innerHTML = b.reveal ? (myAns ? (myAns.ok === true ? `<div class="notice good">✅ Em trả lời đúng!</div>` : myAns.ok === false ? `<div class="notice bad">Chưa đúng, xem lại đáp án nhé.</div>` : "") : `<div class="notice">Em chưa trả lời câu này.</div>`) : myAns ? `<div class="notice">Đã gửi câu trả lời. Chờ thầy cô hiện đáp án…</div>` : ""; wrap.appendChild(st); }
  box.appendChild(wrap); typeset(wrap);
}
/* ================= BUỔI HỌC: HỌC SINH ================= */
function olStuLive(box) {
  const list = olForMe(), s = olCur();
  if (!s) {
    if (OL.built !== "s-idle-" + list.map((x) => x.id).join(",")) {
      OL.built = "s-idle-" + list.map((x) => x.id).join(",");
      box.innerHTML = list.length ? list.map((x) => `<div class="card ol-card ol-invite"><span class="ol-dot"></span><div><b>${esc(x.title || "Buổi học")}</b><div class="hint">${x.cls ? "Lớp " + esc(x.cls) + " · " : ""}${esc(x.byName || "Thầy cô")} · bắt đầu ${olT(x.startAt)}</div></div><span class="spacer"></span><button type="button" class="btn primary" data-join="${esc(x.id)}">Vào lớp</button></div>`).join("")
        : `<div class="card ol-card"><h3>🔴 Học trực tuyến</h3><p>Hiện chưa có buổi học trực tuyến nào của lớp ${esc(olMyCls() || "em")}. Khi thầy cô mở lớp, em sẽ thấy nút <b>Vào lớp</b> ở đây (tab Lớp online có chữ LIVE).</p>${olMyCls() ? "" : `<p class="hint">Hồ sơ của em chưa ghi lớp, nên có thể không thấy buổi học của lớp mình.</p>`}</div>`;
      box.onclick = (ev) => { const b = ev.target.closest("button[data-join]"); if (b) olJoin(b.dataset.join); };
    }
    return;
  }
  if (OL.built !== "s-on-" + s.id) {
    OL.built = "s-on-" + s.id;
    box.onclick = null;
    box.innerHTML = `<div class="card ol-card ol-headcard"><div class="row" style="gap:8px;flex-wrap:wrap;align-items:center"><span class="ol-dot"></span><b id="olHT"></b><span class="hint" id="olHS"></span><span class="spacer"></span><span id="olVid"></span><button type="button" class="btn small" id="olHand">✋ Giơ tay</button><button type="button" class="btn small" id="olLeaveB">Rời lớp</button></div></div>
      <div class="ol-grid"><div><div class="card ol-card"><h3>🧑‍🏫 Bảng chung</h3><div id="olBoard" class="ol-board"></div></div></div>
      <div><div class="card ol-card"><h3>💬 Trò chuyện của lớp</h3><div id="olChat" class="ol-chat"></div><div class="row ol-send" id="olSendRow"><input id="olChatIn" maxlength="500" placeholder="Nhắn cho cả lớp…"><button type="button" class="btn primary small" id="olChatSend">Gửi</button></div><p class="hint" id="olChatOff" hidden>Thầy cô đang tắt trò chuyện. Em có thể giơ tay hoặc nhắn riêng.</p>
      <button type="button" class="btn small" id="olToDm" style="margin-top:8px">✉️ Nhắn riêng thầy cô</button></div></div></div>`;
    $("olLeaveB").onclick = () => { olLeave(); olRender(); };
    $("olHand").onclick = () => { const me = OL.pres.find((p) => p.uid === auth.id); olPresUpd({ hand: me && me.hand ? 0 : olNow() }); };
    $("olToDm").onclick = () => { OL.seg = "msg"; olRender(); };
    olChatWire();
  }
  const me = OL.pres.find((p) => p.uid === auth.id);
  $("olHT").textContent = (s.title || "Buổi học") + (s.cls ? " · Lớp " + s.cls : "");
  $("olHS").textContent = (s.byName || "Thầy cô") + " · bắt đầu " + olT(s.startAt);
  const lk = olLink(s.link); $("olVid").innerHTML = lk ? `<a class="btn small primary" href="${esc(lk)}" target="_blank" rel="noopener">🎥 Vào phòng video</a>` : "";
  $("olHand").textContent = me && me.hand ? "🙌 Hạ tay" : "✋ Giơ tay"; $("olHand").classList.toggle("primary", !!(me && me.hand));
  $("olSendRow").hidden = !s.chat; $("olChatOff").hidden = !!s.chat;
  $("olToDm").hidden = !olCanDm();
  olBoardRender($("olBoard"), s, false); olChatRender(s);
}
const olPresId = (sid) => sid + "__" + safeId(auth.id);
async function olJoin(sid) {
  const s = olSess().find((x) => x.id === sid); if (!s) return;
  OL.joined = sid; olSessWatch(sid);
  const old = OL.pres.find((p) => p.uid === auth.id);
  const doc = { sid, uid: auth.id, cu: olLocal() ? OL.cu : "", name: String(auth.name || (auth.profile && auth.profile.name) || "Học sinh").slice(0, 60), cls: olMyCls().slice(0, 20), at: olNow(), join: (old && old.join) || olNow(), hand: 0, ans: (old && old.ans) || null };
  try { await db.doc("olcp/" + olPresId(sid)).set(doc); } catch (e) { toast("Không vào được lớp: " + (e && e.message || e)); OL.joined = ""; return; }
  clearInterval(OL.hb); OL.hb = setInterval(() => { if (OL.joined) olPresUpd({ at: olNow() }, true); }, 30000);
  olRender();
}
async function olPresUpd(patch, quiet) { if (!OL.joined) return; try { await db.doc("olcp/" + olPresId(OL.joined)).update(patch); } catch (e) { if (!quiet) toast("Không gửi được: " + (e && e.message || e)); } }
function olLeave(silent) {
  clearInterval(OL.hb); OL.hb = null;
  const sid = OL.joined; OL.joined = "";
  if (sid && db && !silent) db.doc("olcp/" + olPresId(sid)).update({ at: 0, hand: 0 }).catch(() => {});
  if (!isTeacher()) olSessWatch("");
}
function olAnswer(b, v, ok) { olPresUpd({ ans: { qid: b.qid, v, ok: ok === null || ok === undefined ? null : !!ok, at: olNow() } }); }
/* ---- trò chuyện trong buổi học ---- */
function olChatWire() {
  const send = async () => {
    const s = olCur(), inp = $("olChatIn"); if (!s || !inp) return; const t = inp.value.trim(); if (!t) return;
    if (!isTeacher() && !s.chat) return toast("Thầy cô đang tắt trò chuyện");
    inp.value = "";
    try { await db.doc("olcm/" + olId()).set({ sid: s.id, uid: auth.id, name: String(auth.name || "").slice(0, 60), t: t.slice(0, 500), at: olNow(), tch: isTeacher() }); } catch (e) { toast("Không gửi được: " + (e && e.message || e)); inp.value = t; }
  };
  $("olChatSend").onclick = send; $("olChatIn").onkeydown = (e) => { if (e.key === "Enter") send(); };
  $("olChat").onclick = (ev) => { const b = ev.target.closest("button[data-delm]"); if (b && isTeacher()) db.doc("olcm/" + b.dataset.delm).delete().catch(() => {}); };
}
function olChatRender() {
  const box = $("olChat"); if (!box) return;
  const k = OL.chat.map((m) => m.id).join(","); if (box.dataset.k === k) return; box.dataset.k = k;
  const atEnd = box.scrollHeight - box.scrollTop - box.clientHeight < 40;
  box.innerHTML = OL.chat.length ? OL.chat.map((m) => `<div class="ol-msg${m.tch ? " tch" : ""}${m.uid === auth.id ? " me" : ""}"><b>${esc(m.name || "")}${m.tch ? " 🧑‍🏫" : ""}</b> <small>${olT(m.at)}</small>${isTeacher() ? ` <button type="button" class="ol-x" data-delm="${esc(m.id)}" title="Xoá tin này">×</button>` : ""}<div>${olTxt(m.t)}</div></div>`).join("") : `<p class="hint">Chưa có tin nhắn.</p>`;
  if (atEnd || box.dataset.first !== "1") { box.scrollTop = box.scrollHeight; box.dataset.first = "1"; }
}
/* ================= TIN NHẮN ================= */
async function olMetaP(path, patch, init) { const ref = db.doc(path); try { await ref.update(patch); } catch (e) { try { await ref.set({ ...(init || {}), ...patch }); } catch (er) {} } }
async function olDmSend(th, text, nw) {
  const t = String(text || "").trim().slice(0, 1000); if (!t || !th) return false;
  const at = olNow(), by = isTeacher() ? "t" : "s", name = String(auth.name || (isTeacher() ? "Thầy cô" : "Học sinh")).slice(0, 60);
  try { await db.doc(th.base + "/m/" + olId()).set({ by, uid: auth.id, name, t, at }); } catch (e) { toast("Không gửi được: " + (e && e.message || e)); return false; }
  const last = { lastT: t.slice(0, 80), lastAt: at, lastBy: by };
  if (by === "s") {
    const who = { name, cls: olMyCls().slice(0, 20), sk: ktSk() };
    await olMetaP(th.base, { ...last, ...who, seenS: at }, { uid: auth.id });
    if (th.rec !== th.base) await olMetaP(th.rec, { lastAt: at, lastBy: by, ...who }, { uid: auth.id });
  } else {
    const info = nw ? { name: nw.name || "Học sinh", cls: nw.cls || "", sk: ktSk() } : {};
    if (th.rec !== th.base) { await olMetaP(th.base, { ...last, tName: name }, { uid: "acc:" + th.u }); await olMetaP(th.rec, { lastAt: at, lastBy: by, seenT: at, ...info }, { uid: "acc:" + th.u }); }
    else await olMetaP(th.rec, { ...last, seenT: at, tName: name, ...info }, { uid: th.id });
  }
  return true;
}
function olThOpen() { const m = olInbox().find((x) => x.id === OL.dmOpen); return m ? olThOf(m) : OL.dmNew ? OL.dmNew.th : null; }
function olDmOpen(id, name, cls) {
  if (OL.dmSub) { try { OL.dmSub(); } catch (e) {} OL.dmSub = null; }
  OL.dmOpen = id || ""; OL.dmMsgs = [];
  const m = olInbox().find((x) => x.id === id);
  OL.dmNew = id && !m ? { name, cls, th: olThOf({ id }) } : null;
  const th = olThOpen(); if (!th) return;
  try { OL.dmSub = db.collection(th.base + "/m").orderBy("at", "desc").limit(100).onSnapshot((snap) => { OL.dmMsgs = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) })).sort((a, b) => (a.at || 0) - (b.at || 0)); olChanged("msg"); }, () => {}); } catch (e) {}
}
function olBubbles(msgs, mineBy) {
  return msgs.length ? msgs.map((m) => `<div class="ol-bub${m.by === mineBy ? " me" : ""}"><div class="ol-bubm">${olTxt(m.t)}</div><small>${esc(m.name || "")} · ${olD(m.at)}</small></div>`).join("") : `<p class="hint">Chưa có tin nhắn nào.</p>`;
}
function olMsgUpdate(box) {
  return isTeacher() ? olTeachMsg(box) : olStuMsg(box);
}
function olAnnHtml(list, del) {
  return list.length ? list.slice(0, 8).map((a) => `<div class="ol-ann"><b>📢 ${a.cls ? "Lớp " + esc(a.cls) : "Tất cả các lớp"}</b> <small>${esc(a.byName || "")} · ${olD(a.at)}</small>${del ? ` <button type="button" class="ol-x" data-dela="${esc(a.id)}" title="Xoá thông báo">×</button>` : ""}<div>${olTxt(a.t)}</div></div>`).join("") : `<p class="hint">Chưa có thông báo.</p>`;
}
function olStuMsg(box) {
  if (OL.built !== "s-msg") {
    OL.built = "s-msg";
    box.innerHTML = `<div class="card ol-card"><h3>📢 Thông báo của lớp</h3><div id="olAnn"></div></div>
      <div class="card ol-card"><h3>💬 Trao đổi với thầy cô</h3>${olCanDm() ? `${olLocal() ? `<p class="hint">Em đang dùng tài khoản lớp <b>${esc(olAccU())}</b>. Tin nhắn gắn với tài khoản này trên máy đang dùng (tài khoản Claude này).</p>` : ""}<div id="olThread" class="ol-thread"></div><div class="ol-compose"><textarea id="olDmIn" rows="2" maxlength="1000" placeholder="Hỏi bài, xin phép, báo vắng… (thầy cô của trường sẽ đọc và trả lời)"></textarea><button type="button" class="btn primary" id="olDmSend">Gửi</button></div><p class="hint">Tin nhắn chỉ em và thầy cô của trường xem được. Hãy viết lịch sự, không gửi mật khẩu hay thông tin riêng tư.</p>` : (FB ? `<p class="hint">Tài khoản lớp chưa nhắn tin riêng được trên trang này. Hãy mở GQUIZ trên claude.ai để nhắn, hoặc đăng nhập bằng tài khoản của chính em.</p>` : `<p class="hint">Đang kết nối hộp thư…</p>`)}</div>`;
    if (olCanDm()) { const go = async () => { const inp = $("olDmIn"), t = inp.value; if (!t.trim()) return; inp.value = ""; if (!(await olDmSend(olMyTh(), t))) inp.value = t; }; $("olDmSend").onclick = go; $("olDmIn").onkeydown = (e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); go(); } }; }
  }
  const ann = olAnnMine(), ab = $("olAnn"); ab.innerHTML = olAnnHtml(ann, false);
  if (ann.length) try { localStorage.setItem("gquiz-ol-ann-" + auth.id, String(ann[0].at || 0)); } catch (e) {}
  const th = $("olThread");
  if (th) { const k = OL.myMsgs.map((m) => m.id).join(","); if (th.dataset.k !== k) { th.dataset.k = k; th.innerHTML = olBubbles(OL.myMsgs, "s"); th.scrollTop = th.scrollHeight; } }
  const lastT = OL.myMsgs.filter((m) => m.by === "t").pop();
  if (lastT && (!OL.myMeta || (OL.myMeta.seenS || 0) < lastT.at) && olMyTh()) { OL.myMeta = { ...(OL.myMeta || {}), seenS: olNow() }; olMetaP(olMyTh().base, { seenS: olNow() }, { uid: auth.id }); }
  olBadge();
}
function olTeachMsg(box) {
  if (OL.built !== "t-msg") {
    OL.built = "t-msg";
    box.innerHTML = `<div class="card ol-card"><h3>📢 Gửi thông báo cho lớp</h3><div class="row" style="gap:8px;flex-wrap:wrap"><input id="olAnnCls" placeholder="Lớp (VD: 8A; 8 = cả khối; trống = mọi lớp)" maxlength="20" style="flex:0 1 240px"><textarea id="olAnnTxt" rows="2" maxlength="1000" placeholder="Nội dung thông báo (lịch học online, bài tập về nhà…)" style="flex:1 1 300px"></textarea><button type="button" class="btn primary" id="olAnnSend">Gửi thông báo</button></div><div id="olAnn" style="margin-top:8px"></div></div>
      <div class="ol-inbox card ol-card"><div class="ol-inl"><div class="row" style="gap:6px;flex-wrap:wrap"><select id="olInCls" aria-label="Lọc theo lớp"></select><select id="olNewTo" aria-label="Nhắn học sinh mới"></select></div><div id="olThreads"></div></div>
      <div class="ol-inr"><div id="olThHead" class="hint">Chọn một học sinh bên trái để xem và trả lời tin nhắn.</div><div id="olThread" class="ol-thread"></div><div class="ol-compose" id="olCompose" hidden><textarea id="olDmIn" rows="2" maxlength="1000" placeholder="Trả lời học sinh…"></textarea><button type="button" class="btn primary" id="olDmSend">Gửi</button></div></div></div>`;
    $("olAnnCls").value = OL.cls;
    $("olAnnSend").onclick = async () => { const t = $("olAnnTxt").value.trim(), cls = $("olAnnCls").value.trim().replace(/^lớp\s*/i, ""); if (!t) return toast("Nhập nội dung thông báo"); try { await db.doc("ann/" + olId()).set({ cls, t: t.slice(0, 1000), by: auth.id, byName: String(auth.name || "").slice(0, 60), sk: ktSk(), at: olNow() }); $("olAnnTxt").value = ""; toast("Đã gửi thông báo"); } catch (e) { toast("Không gửi được: " + (e && e.message || e)); } };
    $("olAnn").onclick = async (ev) => { const b = ev.target.closest("button[data-dela]"); if (b && confirm("Xoá thông báo này?")) db.doc("ann/" + b.dataset.dela).delete().catch(() => toast("Không xoá được")); };
    $("olInCls").onchange = () => { OL.cls = $("olInCls").value; OL.built = ""; olUpdate(); };
    $("olNewTo").onchange = () => { const v = $("olNewTo").value; if (!v) return; const r = olRoster("").find((x) => olRosterDm(x.id) === v); olDmOpen(v, r && r.name, r && r.cls); $("olNewTo").value = ""; olUpdate(); };
    $("olThreads").onclick = (ev) => { const r = ev.target.closest("[data-th]"); if (r) { olDmOpen(r.dataset.th); olUpdate(); } };
    const go = async () => { const inp = $("olDmIn"), t = inp.value; if (!t.trim() || !OL.dmOpen) return; inp.value = ""; const nw = OL.dmNew; if (!(await olDmSend(olThOpen(), t, nw))) inp.value = t; else OL.dmNew = null; };
    $("olDmSend").onclick = go; $("olDmIn").onkeydown = (e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); go(); } };
  }
  $("olAnn").innerHTML = olAnnHtml(OL.ann.filter((a) => a.by === auth.id || isTeacher()), true);
  const roster = olRoster(""), classes = [...new Set(roster.map((r) => r.cls).concat(olInbox().map((m) => m.cls)).filter(Boolean))].sort((a, b) => a.localeCompare(b, "vi", { numeric: true }));
  const cs = $("olInCls"); cs.innerHTML = `<option value="">Tất cả lớp</option>` + classes.map((c) => `<option value="${esc(c)}">Lớp ${esc(c)}</option>`).join(""); cs.value = classes.includes(OL.cls) ? OL.cls : "";
  const inCls = (c) => !cs.value || exClsMatch(cs.value, c || "");
  const nt = $("olNewTo"); nt.innerHTML = `<option value="">✉️ Nhắn học sinh…</option>` + roster.filter((r) => inCls(r.cls) && olRosterDm(r.id)).map((r) => `<option value="${esc(olRosterDm(r.id))}">${esc(r.name)}${r.cls ? " – " + esc(r.cls) : ""}</option>`).join("");
  const th = olInbox().filter((m) => inCls(m.cls));
  $("olThreads").innerHTML = th.length ? th.map((m) => { const un = m.lastBy === "s" && (m.lastAt || 0) > (m.seenT || 0); return `<div class="ol-th${m.id === OL.dmOpen ? " on" : ""}${un ? " un" : ""}" data-th="${esc(m.id)}" role="button" tabindex="0"><b>${esc(m.name || "Học sinh")}</b>${m.cls ? ` <small>${esc(m.cls)}</small>` : ""}${olParseAcc(m.id) ? ` <small title="Tài khoản lớp">👤 ${esc(m.u)}</small>` : ""}${un ? ` <span class="chal-badge">mới</span>` : ""}<div class="hint">${m.lastBy === "t" ? "Thầy cô: " : ""}${esc(m.lastT || "")} · ${olD(m.lastAt)}</div></div>`; }).join("") : `<p class="hint">Chưa có tin nhắn của học sinh.</p>`;
  const meta = olInbox().find((m) => m.id === OL.dmOpen), nw = OL.dmNew;
  $("olCompose").hidden = !OL.dmOpen;
  $("olThHead").innerHTML = OL.dmOpen ? `<b>${esc((meta && meta.name) || (nw && nw.name) || "Học sinh")}</b>${(meta && meta.cls) || (nw && nw.cls) ? " · Lớp " + esc((meta && meta.cls) || nw.cls) : ""}` : "Chọn một học sinh bên trái để xem và trả lời tin nhắn.";
  const tb = $("olThread"), k = OL.dmOpen + ":" + OL.dmMsgs.map((m) => m.id).join(",");
  if (tb.dataset.k !== k) { tb.dataset.k = k; tb.innerHTML = OL.dmOpen ? olBubbles(OL.dmMsgs, "t") : ""; tb.scrollTop = tb.scrollHeight; }
  if (meta && meta.lastBy === "s" && (meta.lastAt || 0) > (meta.seenT || 0)) { meta.seenT = olNow(); olMetaP(olThOf(meta).rec, { seenT: meta.seenT }); }
  olBadge();
}
/* ---- link vào lớp: #lop=<mã buổi học> ---- */
function olGrabHash() {
  const m = location.hash.match(/^#lop=(s[a-z0-9]{4,20})$/); if (!m) return;
  OL.linked = m[1]; try { localStorage.setItem("gquiz-ol-link", m[1]); } catch (e) {}
  try { history.replaceState(null, "", location.pathname + location.search); } catch (e) {}
  OL.seg = "live"; OL.goLink = true; olGoLink();
}
/* chỉ chuyển sang tab Lớp online khi đã đăng nhập xong, để không chen vào lúc trang đang khởi động */
function olGoLink() { if (!OL.goLink || !olOk()) return; OL.goLink = false; location.hash = "online"; show("online"); }
try { OL.linked = localStorage.getItem("gquiz-ol-link") || ""; } catch (e) {}
olGrabHash(); window.addEventListener("hashchange", olGrabHash);
/* ---- khởi động: theo dõi đăng nhập ---- */
$("olSeg").querySelectorAll("button").forEach((b) => b.onclick = () => { OL.seg = b.dataset.s; olRender(); });
setInterval(() => { try { olSubscribe(); olGoLink(); } catch (e) {} }, 2000);
setTimeout(() => { try { olSubscribe(); olGoLink(); } catch (e) {} }, 300);
window.addEventListener("beforeunload", () => { if (OL.joined && db) try { db.doc("olcp/" + olPresId(OL.joined)).update({ at: 0, hand: 0 }); } catch (e) {} });
if (window.__MOCK) window.__ol = { OL, sub: olSubscribe, url: OL_URL };
