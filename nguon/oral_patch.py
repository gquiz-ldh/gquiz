# v110: Kiểm tra miệng đầu giờ – vòng quay gọi tên, bốc câu hỏi, lưu điểm miệng
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "oralSpin" in s: sys.exit("oral: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("oral: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

rep('''placeholder="Tên học sinh…"></div>
      </div>''', '''placeholder="Tên học sinh…"></div>
      </div>
      <div class="oral-card section-gap" id="oralCard">
        <div class="row"><div style="flex:1;min-width:220px"><h3 style="margin:0">🎤 Kiểm tra miệng</h3><p class="hint" style="margin:4px 0 0">Quay tên ngẫu nhiên, bốc câu hỏi trong ngân hàng theo bài vừa học, chấm điểm miệng và lưu lại. Ưu tiên em lâu chưa được gọi. Nên chiếu lên màn hình lớp.</p></div><button class="btn primary" id="oralOpen" type="button">Bắt đầu kiểm tra miệng</button></div>
        <div id="oralSum"></div>
      </div>''')

rep('''<div class="modal" id="tokModal" hidden>''', '''<div class="modal oral-modal" id="oralModal" hidden>
  <div class="modal-card oral-box" role="dialog" aria-modal="true" aria-labelledby="oralTitle">
    <div class="row"><h2 id="oralTitle" style="margin:0">🎤 Kiểm tra miệng</h2><span class="spacer"></span><button class="btn small" id="oralFull" type="button">Toàn màn hình</button><button class="btn small" id="oralClose" type="button">Kết thúc</button></div>
    <div class="grid section-gap">
      <div class="field"><label class="label" for="oralCls">Lớp</label><select id="oralCls"></select></div>
      <div class="field"><label class="label" for="oralTopic">Chủ đề câu hỏi</label><select id="oralTopic"></select></div>
      <div class="field"><label class="label" for="oralN">Số câu mỗi em</label><select id="oralN"><option value="1">1 câu</option><option value="2" selected>2 câu</option><option value="3">3 câu</option></select></div>
    </div>
    <details class="oral-att section-gap" id="oralAttBox"><summary id="oralAttSum">Điểm danh</summary><p class="hint" style="margin:6px 0">Bấm vào tên để đánh dấu vắng mặt; em vắng không có trên vòng quay.</p><div class="oral-chips" id="oralAtt"></div></details>
    <div class="oral-main section-gap">
      <div class="oral-wheel-wrap"><div class="oral-ptr" aria-hidden="true">▼</div><canvas id="oralWheel" width="440" height="440" aria-label="Vòng quay tên học sinh"></canvas><button class="btn primary oral-spin" id="oralSpin" type="button">🎯 Quay tên</button></div>
      <div class="oral-stage" id="oralStage"></div>
    </div>
    <div class="oral-side section-gap" id="oralSide"></div>
  </div>
</div>
<div class="modal" id="tokModal" hidden>''')

rep('''<p class="hint" id="exClsFHint" hidden style="margin:-4px 0 10px"></p>''', '''<p class="hint" id="exClsFHint" hidden style="margin:-4px 0 10px"></p>
        <details class="oral-mine" id="oralMine" hidden></details>''')

rep('''.seg { display: inline-flex;''', '''.oral-card { border: 2px solid var(--line); border-radius: 16px; padding: 14px 16px; background: var(--paper); }
.oral-sum { margin-top: 10px; } .oral-sum > summary { cursor: pointer; font-weight: 600; }
.oral-tbl { display: grid; gap: 6px; margin-top: 8px; }
.oral-row { display: flex; flex-wrap: wrap; gap: 6px 10px; align-items: center; padding: 6px 8px; border-bottom: 1px dashed var(--line); }
.oral-row b { min-width: 180px; } .oral-row .hint { min-width: 60px; }
.oral-pill { display: inline-flex; align-items: center; gap: 4px; padding: 2px 8px; border-radius: 999px; background: var(--card); border: 1px solid var(--line); font-size: 13px; }
.oral-pill button { border: 0; background: none; color: inherit; cursor: pointer; padding: 0 2px; font-size: 13px; opacity: .6; }
.oral-pill button:hover { opacity: 1; }
.oral-box { max-width: 1180px; }
.oral-modal:fullscreen { padding: 18px; } .oral-modal:fullscreen .oral-box { max-width: none; min-height: 100%; }
.oral-chips { display: flex; flex-wrap: wrap; gap: 6px; }
.oral-chips button { border: 1px solid var(--line); background: var(--card); color: inherit; border-radius: 999px; padding: 4px 10px; cursor: pointer; font: inherit; font-size: 14px; }
.oral-chips button[aria-pressed="true"] { text-decoration: line-through; opacity: .5; }
.oral-main { display: grid; grid-template-columns: minmax(260px, 440px) 1fr; gap: 18px; align-items: start; }
@media (max-width: 820px) { .oral-main { grid-template-columns: 1fr; } }
.oral-wheel-wrap { position: relative; display: flex; flex-direction: column; align-items: center; gap: 12px; }
.oral-wheel-wrap canvas { width: 100%; max-width: 440px; height: auto; aspect-ratio: 1; }
.oral-ptr { position: absolute; top: -10px; left: 50%; transform: translateX(-50%); font-size: 34px; color: #d62f3c; z-index: 2; text-shadow: 0 2px 0 #fff; }
.oral-spin { font-size: 18px; padding: 10px 26px; }
.oral-name { font-size: clamp(28px, 4.5vw, 52px); font-weight: 800; line-height: 1.15; }
.oral-q { border: 2px solid var(--line); border-radius: 14px; padding: 12px 14px; margin-top: 12px; font-size: clamp(16px, 1.6vw, 22px); background: var(--card); }
.oral-q ol { margin: 8px 0 0; padding-left: 0; list-style: none; display: grid; gap: 4px; }
.oral-ans { margin-top: 8px; padding: 8px 10px; border-radius: 10px; background: #e6f4e8; color: #1d5c2a; }
.oral-mark { display: flex; gap: 6px; flex-wrap: wrap; margin-top: 8px; }
.oral-mark button[aria-pressed="true"].ok { background: #2f9e55; color: #fff; border-color: #2f9e55; }
.oral-mark button[aria-pressed="true"].no { background: #d62f3c; color: #fff; border-color: #d62f3c; }
.oral-score { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px; }
.oral-score button { min-width: 44px; font-size: 18px; font-weight: 700; }
.oral-score button.sug { outline: 3px dashed #f0a500; }
.oral-score button[aria-pressed="true"] { background: var(--accent, #d62f3c); color: #fff; }
.oral-mine { border: 2px solid var(--line); border-radius: 14px; padding: 10px 14px; margin: 0 0 12px; background: var(--paper); }
.oral-mine > summary { cursor: pointer; font-weight: 700; }
.oral-mine-item { padding: 8px 0; border-bottom: 1px dashed var(--line); }
.oral-mine-item:last-child { border-bottom: 0; }
.seg { display: inline-flex;''')

rep('''function renderClass() {
  if (!isTeacher()) return;''', '''function renderClass() {
  if (!isTeacher()) return;
  try { oralSub(); oralSumRender(); } catch (er) {}''')
rep('''function exRender() {
  try { exAttSub(); } catch (er) {}''', '''function exRender() {
  try { exAttSub(); } catch (er) {}
  try { oralSub(); oralMineRender(); } catch (er) {}''')

JS = r'''/* ---------- Kiểm tra miệng (v110) ---------- */
let oralAll = [], oralUnsub = null, oralKey = "", oralS = null, oralSumOpen = false, oralMineOpen = false;
const ORAL_DAYS = 150, ORAL_COLORS = ["#ffd6e0", "#dbe9d4", "#fff1c1", "#d6e6ff", "#f1dcff", "#ffe2c6"];
const oralDate = (ms) => { const d = new Date(ms || 0); return d.getDate() + "/" + (d.getMonth() + 1) + "/" + d.getFullYear(); };
const oralFirst = (n) => String(n || "?").trim().split(/\s+/).pop();
const oralGradeOf = (c) => (String(c || "").match(/^(?:lớp\s*)?(\d{1,2})/i) || [])[1] || "";
function oralSub() {
  if (!db || !auth.id || auth.kind === "offline" || auth.role === "guest") return;
  const t = isTeacher(), key = auth.id + "|" + (t ? "t" : "s");
  if (key === oralKey) return;
  if (oralUnsub) try { oralUnsub(); } catch (er) {}
  oralKey = key; oralAll = [];
  const q = t ? db.collection("oral") : db.collection("oral").where("uid", "==", auth.id);
  oralUnsub = q.onSnapshot((s) => { if (oralKey !== key) return; oralAll = s.docs.map((d) => ({ id: d.id, ...d.data() })).filter((o) => o && o.uid && typeof o.score === "number"); try { oralSumRender(); oralMineRender(); if (oralS) oralSide(); } catch (er) {} }, () => {});
}
function oralPeople() {
  const people = profilesAll.concat(accountsAll || []);
  const tk = teacherKey(), memOf = (p) => membersAll.find((m) => m.key === tk && m.uid === p.id);
  const mine = (p) => amAdmin() || (mySchoolName() && schKey(p.school) === tk) || !!memOf(p) || (p.src && p.src === tk) || (p.by && p.by === auth.id);
  const seen = new Set();
  return people.filter((p) => p.role === "student" && p.cls && mine(p) && !seen.has(p.id) && seen.add(p.id)).sort((a, b) => a.name.localeCompare(b.name, "vi"));
}
const oralRecs = () => oralAll.filter((o) => (o.subject || "Toán") === curSubject);
const oralAvg = (l) => l.length ? l.reduce((x, o) => x + (+o.score || 0), 0) / l.length : null;
function oralSumRender() {
  const box = $("oralSum"); if (!box) return;
  if (!isTeacher()) { box.innerHTML = ""; return; }
  const f = $("clsFilter").value, studs = oralPeople().filter((p) => !f || p.cls === f);
  if (!studs.length) { box.innerHTML = ""; return; }
  const by = new Map(); for (const o of oralRecs()) { if (!by.has(o.uid)) by.set(o.uid, []); by.get(o.uid).push(o); }
  const has = studs.filter((p) => by.has(p.id)), all = has.flatMap((p) => by.get(p.id)), avg = oralAvg(all);
  box.innerHTML = `<details class="oral-sum"${oralSumOpen ? " open" : ""}><summary></summary><div class="oral-tbl"></div><div class="row section-gap"><button class="btn small" type="button" data-x>Xuất Excel điểm miệng</button></div></details>`;
  const d = box.querySelector("details"); d.addEventListener("toggle", () => { oralSumOpen = d.open; });
  d.querySelector("summary").textContent = `Điểm miệng môn ${curSubject}${f ? " · lớp " + f : ""}: ${has.length}/${studs.length} em đã có điểm` + (studs.length - has.length ? ` · ${studs.length - has.length} em chưa được kiểm tra` : "") + (avg != null ? ` · điểm TB ${exNum(avg)}` : "");
  const tbl = d.querySelector(".oral-tbl");
  const sorted = studs.slice().sort((a, b) => a.cls.localeCompare(b.cls, "vi", { numeric: true }) || a.name.localeCompare(b.name, "vi"));
  for (const p of sorted) {
    const recs = (by.get(p.id) || []).sort((a, b) => (b.at || 0) - (a.at || 0));
    const row = document.createElement("div"); row.className = "oral-row";
    const b = document.createElement("b"); b.textContent = p.name; row.appendChild(b);
    const h = document.createElement("span"); h.className = "hint"; h.textContent = "Lớp " + p.cls + (recs.length ? " · TB " + exNum(oralAvg(recs)) : " · chưa có điểm"); row.appendChild(h);
    for (const o of recs) {
      const pill = document.createElement("span"); pill.className = "oral-pill"; pill.title = (o.topic ? o.topic + " · " : "") + (o.total ? `${o.ok || 0}/${o.total} câu đúng` : "");
      pill.append(`${exNum(o.score)} (${oralDate(o.at)})`);
      const x = document.createElement("button"); x.type = "button"; x.textContent = "✕"; x.setAttribute("aria-label", "Xoá điểm miệng " + exNum(o.score) + " ngày " + oralDate(o.at) + " của " + p.name);
      x.onclick = async () => {
        if (!x.dataset.c) { x.dataset.c = "1"; x.textContent = "Xoá?"; setTimeout(() => { if (x.isConnected) { delete x.dataset.c; x.textContent = "✕"; } }, 3000); return; }
        try { await db.doc("oral/" + o.id).delete(); toast("Đã xoá điểm miệng"); } catch (er) { toast("Không xoá được (" + (er?.code || "lỗi") + ")"); }
      };
      pill.appendChild(x); row.appendChild(pill);
    }
    tbl.appendChild(row);
  }
  d.querySelector("[data-x]").onclick = () => oralExport(sorted, by, f);
}
async function oralExport(studs, by, f) {
  const data = [["Họ tên", "Lớp", "Ngày", "Môn", "Chủ đề", "Điểm", "Số câu đúng", "Số câu hỏi", "Điểm TB miệng"]];
  for (const p of studs) {
    const recs = (by.get(p.id) || []).sort((a, b) => (a.at || 0) - (b.at || 0)), avg = oralAvg(recs);
    if (!recs.length) data.push([p.name, p.cls, "", curSubject, "", "", "", "", ""]);
    recs.forEach((o, i) => data.push([p.name, p.cls, oralDate(o.at), o.subject || curSubject, o.topic || "", o.score, o.ok || 0, o.total || 0, i === recs.length - 1 ? Math.round(avg * 100) / 100 : ""]));
  }
  try {
    await loadScript(LIB.xlsx);
    const ws = window.XLSX.utils.aoa_to_sheet(data); ws["!cols"] = [{ wch: 28 }, { wch: 8 }, { wch: 12 }, { wch: 12 }, { wch: 28 }, { wch: 8 }, { wch: 12 }, { wch: 12 }, { wch: 14 }];
    const wb = window.XLSX.utils.book_new(); window.XLSX.utils.book_append_sheet(wb, ws, "Điểm miệng");
    const out = window.XLSX.write(wb, { type: "array", bookType: "xlsx" });
    await saveFile("diem-mieng-" + (f ? "lop-" + f.replace(/[^A-Za-z0-9]+/g, "") + "-" : "") + new Date().toISOString().slice(0, 10) + ".xlsx", new Blob([out], { type: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" }));
  } catch (er) { if (er?.code !== "cancelled" && er?.code !== "declined") toast("Không xuất được tệp"); }
}
function oralMineRender() {
  const box = $("oralMine"); if (!box) return;
  if (!auth.id || isTeacher()) { box.hidden = true; return; }
  const list = oralAll.filter((o) => o.uid === auth.id).sort((a, b) => (b.at || 0) - (a.at || 0));
  if (!list.length) { box.hidden = true; box.innerHTML = ""; return; }
  box.hidden = false; box.open = oralMineOpen;
  box.innerHTML = `<summary></summary><div></div>`;
  box.querySelector("summary").textContent = `🎤 Điểm miệng của em: ${list.length} lần · trung bình ${exNum(oralAvg(list))}`;
  if (!box.dataset.h) { box.dataset.h = "1"; box.addEventListener("toggle", () => { oralMineOpen = box.open; if (box.open) flushMath(); }); }
  const host = box.querySelector("div");
  for (const o of list) {
    const it = document.createElement("div"); it.className = "oral-mine-item";
    const head = document.createElement("div"); head.innerHTML = `<b></b> <span class="hint"></span>`;
    head.querySelector("b").textContent = exNum(o.score) + " điểm";
    head.querySelector(".hint").textContent = [oralDate(o.at), o.subject, o.topic, o.byName ? "GV " + o.byName : "", o.total ? `${o.ok || 0}/${o.total} câu đúng` : ""].filter(Boolean).join(" · ");
    it.appendChild(head);
    for (const q of (o.qs || []).slice(0, 3)) { const l = document.createElement("div"); l.className = "hint"; const m = document.createElement("span"); m.textContent = q.ok ? "✓ " : "✗ "; l.appendChild(m); const r = document.createElement("span"); rich(r, q.t || ""); l.appendChild(r); it.appendChild(l); }
    host.appendChild(it);
  }
}
/* --- màn hình kiểm tra miệng (giáo viên) --- */
function oralQPool(topic, all) {
  const g = oralGradeOf(oralS.cls);
  return vis().filter((b) => b.q && (!g || !b.grade || String(b.grade).match(/\d{1,2}/)?.[0] === g) && (!topic || (b.topic || "Chung") === topic) && (all || !oralS.used.has(b.id)));
}
function oralTopics() {
  const sel = $("oralTopic"), cur = sel.value;
  const g = oralGradeOf(oralS.cls);
  const tps = [...new Set(vis().filter((b) => b.q && (!g || !b.grade || String(b.grade).match(/\d{1,2}/)?.[0] === g)).map((b) => b.topic || "Chung"))].sort((a, b) => a.localeCompare(b, "vi"));
  sel.innerHTML = `<option value="">Mọi chủ đề (${curSubject}${g ? " lớp " + g : ""})</option>` + tps.map((t) => `<option value="${esc(t)}">${esc(t)}</option>`).join("");
  if (tps.includes(cur)) sel.value = cur;
}
const oralPresent = () => oralPeople().filter((p) => p.cls === oralS.cls && !oralS.absent.has(p.id));
function oralAtt() {
  const studs = oralPeople().filter((p) => p.cls === oralS.cls), box = $("oralAtt"); box.innerHTML = "";
  for (const p of studs) {
    const b = document.createElement("button"); b.type = "button"; b.textContent = p.name; b.setAttribute("aria-pressed", String(oralS.absent.has(p.id)));
    b.onclick = () => { if (oralS.absent.has(p.id)) oralS.absent.delete(p.id); else oralS.absent.add(p.id); oralAtt(); oralDraw(); };
    box.appendChild(b);
  }
  $("oralAttSum").textContent = `Điểm danh: ${studs.length - oralS.absent.size}/${studs.length} em có mặt` + (oralS.absent.size ? ` (vắng ${oralS.absent.size})` : "");
}
function oralDraw() {
  const cv = $("oralWheel"), ctx = cv.getContext("2d"), W = cv.width, R = W / 2 - 8, cx = W / 2, cy = W / 2;
  const list = oralPresent(); oralS.list = list;
  ctx.clearRect(0, 0, W, W);
  if (!list.length) { ctx.fillStyle = "#888"; ctx.font = "18px sans-serif"; ctx.textAlign = "center"; ctx.fillText("Chưa có học sinh", cx, cy); return; }
  const n = list.length, seg = Math.PI * 2 / n, fs = Math.max(10, Math.min(20, Math.floor(260 / n) + 8));
  const done = new Set(oralS.picked.map((x) => x.uid));
  for (let i = 0; i < n; i++) {
    const a0 = oralS.rot + i * seg - Math.PI / 2;
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, R, a0, a0 + seg); ctx.closePath();
    ctx.fillStyle = done.has(list[i].id) ? "#e9e9e9" : ORAL_COLORS[i % ORAL_COLORS.length]; ctx.fill();
    ctx.strokeStyle = "rgba(0,0,0,.25)"; ctx.lineWidth = 1; ctx.stroke();
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(a0 + seg / 2); ctx.textAlign = "right"; ctx.textBaseline = "middle";
    ctx.fillStyle = "#222"; ctx.font = `600 ${fs}px sans-serif`; ctx.fillText(oralFirst(list[i].name).slice(0, 12), R - 10, 0); ctx.restore();
  }
  ctx.beginPath(); ctx.arc(cx, cy, 26, 0, Math.PI * 2); ctx.fillStyle = "#fff"; ctx.fill(); ctx.strokeStyle = "#d62f3c"; ctx.lineWidth = 4; ctx.stroke();
  ctx.fillStyle = "#d62f3c"; ctx.font = "bold 16px sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText("GQ", cx, cy);
}
function oralChoose(list) {
  const since = Date.now() - ORAL_DAYS * 864e5, cnt = new Map();
  for (const o of oralRecs()) if ((o.at || 0) >= since) cnt.set(o.uid, (cnt.get(o.uid) || 0) + 1);
  for (const x of oralS.picked) cnt.set(x.uid, (cnt.get(x.uid) || 0) + 1);
  const c = (p) => cnt.get(p.id) || 0, min = Math.min(...list.map(c)), pool = list.filter((p) => c(p) === min);
  return pool[Math.floor(Math.random() * pool.length)];
}
function oralSpin() {
  if (!oralS || oralS.spinning) return;
  const list = oralPresent(); if (!list.length) { toast("Lớp chưa có học sinh có mặt"); return; }
  const p = oralChoose(list), i = list.indexOf(p), n = list.length, seg = Math.PI * 2 / n, T = Math.PI * 2;
  const want = -((i + 0.5) * seg) + (Math.random() - 0.5) * seg * 0.6;
  const delta = (((want - oralS.rot) % T) + T) % T, from = oralS.rot, to = from + T * 6 + delta;
  const dur = matchMedia("(prefers-reduced-motion: reduce)").matches ? 500 : 4200, t0 = performance.now();
  oralS.spinning = true; $("oralSpin").disabled = true;
  $("oralStage").innerHTML = `<div class="empty"><b>Đang quay…</b>Chúc may mắn!</div>`;
  const step = (now) => {
    if (!oralS) return;
    const k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3);
    oralS.rot = from + (to - from) * e; oralDraw();
    if (k < 1) requestAnimationFrame(step);
    else { oralS.rot = to % T; oralS.spinning = false; $("oralSpin").disabled = false; oralShow(p); }
  };
  requestAnimationFrame(step);
}
function oralShow(p) {
  const n = +$("oralN").value || 1, topic = $("oralTopic").value;
  let pool = oralQPool(topic, false); if (pool.length < n) pool = oralQPool(topic, true);
  const qs = []; const copy = pool.slice(); while (qs.length < n && copy.length) qs.push(copy.splice(Math.floor(Math.random() * copy.length), 1)[0]);
  qs.forEach((q) => oralS.used.add(q.id));
  oralS.cur = { p, qs, marks: qs.map(() => null), score: null };
  oralStage();
}
function oralStage() {
  const st = $("oralStage"), c = oralS.cur; st.innerHTML = "";
  if (!c) { st.innerHTML = `<div class="empty"><b>Bấm “Quay tên” để chọn học sinh</b>GQUIZ ưu tiên những em chưa được kiểm tra miệng gần đây.</div>`; return; }
  const nm = document.createElement("div"); nm.className = "oral-name"; nm.textContent = "🎉 " + c.p.name; st.appendChild(nm);
  const sub = document.createElement("div"); sub.className = "hint"; sub.textContent = "Lớp " + c.p.cls + " · " + curSubject; st.appendChild(sub);
  if (!c.qs.length) { const e = document.createElement("div"); e.className = "notice section-gap"; e.textContent = "Ngân hàng chưa có câu hỏi phù hợp cho lớp/chủ đề này. Thầy cô vẫn có thể hỏi miệng và chấm điểm bên dưới."; st.appendChild(e); }
  c.qs.forEach((q, i) => {
    const box = document.createElement("div"); box.className = "oral-q";
    const h = document.createElement("b"); h.textContent = (c.qs.length > 1 ? `Câu ${i + 1}. ` : "Câu hỏi. "); box.appendChild(h);
    const qt = document.createElement("span"); rich(qt, q.q, q.qImg); box.appendChild(qt);
    const t = qType(q);
    if (t === "mc" && Array.isArray(q.choices)) { const ol = document.createElement("ol"); q.choices.forEach((ch, k) => { const li = document.createElement("li"); const L = document.createElement("b"); L.textContent = "ABCDEFGH"[k] + ". "; li.appendChild(L); const sp = document.createElement("span"); rich(sp, ch); li.appendChild(sp); ol.appendChild(li); }); box.appendChild(ol); }
    if (t === "tf" && Array.isArray(q.statements)) { const ol = document.createElement("ol"); q.statements.forEach((ch, k) => { const li = document.createElement("li"); const L = document.createElement("b"); L.textContent = TF_LABELS[k] + ") "; li.appendChild(L); const sp = document.createElement("span"); rich(sp, ch); li.appendChild(sp); ol.appendChild(li); }); box.appendChild(ol); }
    const mk = document.createElement("div"); mk.className = "oral-mark";
    const ans = document.createElement("div"); ans.className = "oral-ans"; ans.hidden = true;
    const showB = document.createElement("button"); showB.type = "button"; showB.className = "btn small"; showB.textContent = "Hiện đáp án";
    showB.onclick = () => { ans.hidden = !ans.hidden; showB.textContent = ans.hidden ? "Hiện đáp án" : "Ẩn đáp án"; if (!ans.hidden && !ans.dataset.r) { ans.dataset.r = "1"; const lab = document.createElement("b"); lab.textContent = "Đáp án: "; ans.appendChild(lab); const sp = document.createElement("span"); rich(sp, answerText(q)); ans.appendChild(sp); } };
    const okB = document.createElement("button"); okB.type = "button"; okB.className = "btn small ok"; okB.textContent = "✓ Trả lời đúng";
    const noB = document.createElement("button"); noB.type = "button"; noB.className = "btn small no"; noB.textContent = "✗ Chưa đúng";
    const sync = () => { okB.setAttribute("aria-pressed", String(c.marks[i] === true)); noB.setAttribute("aria-pressed", String(c.marks[i] === false)); };
    okB.onclick = () => { c.marks[i] = c.marks[i] === true ? null : true; sync(); oralScoreRow(); };
    noB.onclick = () => { c.marks[i] = c.marks[i] === false ? null : false; sync(); oralScoreRow(); };
    sync(); mk.append(showB, okB, noB); box.append(mk, ans); st.appendChild(box);
  });
  const sc = document.createElement("div"); sc.id = "oralScoreBox"; sc.className = "section-gap"; st.appendChild(sc);
  oralScoreRow();
}
function oralScoreRow() {
  const box = $("oralScoreBox"), c = oralS && oralS.cur; if (!box || !c) return;
  const marked = c.marks.filter((m) => m !== null), sug = c.qs.length && marked.length === c.qs.length ? Math.round(10 * marked.filter(Boolean).length / c.qs.length) : null;
  box.innerHTML = `<b>Điểm miệng</b> <span class="hint"></span><div class="oral-score"></div><div class="row section-gap"><button class="btn primary" type="button" data-save>Lưu điểm</button><button class="btn" type="button" data-skip>Bỏ qua, không lưu</button></div>`;
  box.querySelector(".hint").textContent = sug != null ? `gợi ý ${sug} điểm theo số câu đúng (viền vàng) – thầy cô chọn điểm cuối cùng` : "chọn điểm từ 0 đến 10";
  const row = box.querySelector(".oral-score");
  for (let v = 10; v >= 0; v--) {
    const b = document.createElement("button"); b.type = "button"; b.className = "btn small" + (v === sug ? " sug" : ""); b.textContent = String(v); b.setAttribute("aria-pressed", String(c.score === v));
    b.onclick = () => { c.score = v; oralScoreRow(); }; row.appendChild(b);
  }
  const save = box.querySelector("[data-save]"); save.disabled = c.score == null;
  save.onclick = async () => {
    if (c.score == null || save.dataset.busy) return; save.dataset.busy = "1"; save.textContent = "Đang lưu…";
    const doc = { uid: c.p.id, name: String(c.p.name || "").slice(0, 60), cls: String(c.p.cls || "").slice(0, 20), by: auth.id, byName: String(auth.name || "").slice(0, 60), subject: curSubject, topic: String($("oralTopic").value || "").slice(0, 80),
      score: c.score, ok: c.marks.filter((m) => m === true).length, total: c.qs.length, qs: c.qs.map((q, i) => ({ t: String(q.q || "").slice(0, 300), ok: c.marks[i] === true })), at: Date.now() };
    try { await db.collection("oral").add(doc); oralS.picked.push({ uid: c.p.id, name: c.p.name, score: c.score }); oralS.cur = null; oralSide(); oralDraw(); toast(`Đã lưu ${c.score} điểm miệng cho ${c.p.name}`);
      $("oralStage").innerHTML = `<div class="empty"><b></b>Bấm “Quay tên” để gọi bạn tiếp theo.</div>`; $("oralStage").querySelector("b").textContent = `✅ Đã lưu ${c.score} điểm cho ${c.p.name}`; }
    catch (er) { delete save.dataset.busy; save.textContent = "Lưu điểm"; toast("Không lưu được (" + (er?.code || "lỗi") + ")"); }
  };
  box.querySelector("[data-skip]").onclick = () => { oralS.cur = null; oralStage(); };
}
function oralSide() {
  const box = $("oralSide"); if (!box || !oralS) return;
  if (!oralS.picked.length) { box.innerHTML = ""; return; }
  box.innerHTML = `<b></b><div class="oral-chips" style="margin-top:6px"></div>`;
  const avg = oralS.picked.reduce((x, y) => x + y.score, 0) / oralS.picked.length;
  box.querySelector("b").textContent = `Đã kiểm tra trong buổi: ${oralS.picked.length} em · điểm TB ${exNum(avg)}`;
  const host = box.querySelector("div");
  for (const x of oralS.picked) { const sp = document.createElement("span"); sp.className = "oral-pill"; sp.textContent = `${x.name}: ${x.score}`; host.appendChild(sp); }
}
function oralOpen() {
  if (!isTeacher()) return;
  oralSub();
  const studs = oralPeople(), classes = [...new Set(studs.map((p) => p.cls))].sort((a, b) => a.localeCompare(b, "vi", { numeric: true }));
  if (!classes.length) { toast("Chưa có học sinh nào có lớp. Tạo tài khoản học sinh trước nhé."); return; }
  const want = $("clsFilter").value;
  oralS = { cls: classes.includes(want) ? want : classes[0], absent: new Set(), picked: [], cur: null, rot: 0, spinning: false, used: new Set(), list: [] };
  $("oralCls").innerHTML = classes.map((c) => `<option value="${esc(c)}">Lớp ${esc(c)}</option>`).join(""); $("oralCls").value = oralS.cls;
  $("oralTitle").textContent = "🎤 Kiểm tra miệng · " + curSubject;
  oralTopics(); oralAtt(); oralDraw(); oralStage(); oralSide();
  $("oralModal").hidden = false; $("oralSpin").focus();
}
function oralClose() {
  if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
  $("oralModal").hidden = true; oralS = null;
}
$("oralOpen").addEventListener("click", oralOpen);
$("oralClose").addEventListener("click", oralClose);
$("oralSpin").addEventListener("click", oralSpin);
$("oralFull").addEventListener("click", () => { const m = $("oralModal"); if (document.fullscreenElement) document.exitFullscreen().catch(() => {}); else if (m.requestFullscreen) m.requestFullscreen().catch(() => toast("Trình duyệt không cho toàn màn hình")); });
$("oralCls").addEventListener("change", () => { if (!oralS || oralS.spinning) return; oralS.cls = $("oralCls").value; oralS.absent.clear(); oralS.cur = null; oralTopics(); oralAtt(); oralDraw(); oralStage(); });
$("oralModal").addEventListener("keydown", (ev) => { if (ev.key === "Escape" && !document.fullscreenElement) oralClose(); });

'''
rep('''/* ---------- Mã giáo viên, tham gia lớp, chọn nguồn câu hỏi ---------- */''', JS + '''/* ---------- Mã giáo viên, tham gia lớp, chọn nguồn câu hỏi ---------- */''')
open(P, "w", encoding="utf-8").write(s); print("oral ok")
