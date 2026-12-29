# v91: Tab "Ôn tập": Bản đồ năng lực theo chủ đề (HS + GV) và Kiến thức Toán 6–12 theo chương có hình minh hoạ
# chạy sau xmas_patch.py; cần kt_mod.js (python3 kt_build.py) và kt_fig.css
import sys, re
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if 'id="view-learn"' in s: sys.exit("learn: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("learn: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

kt_js = open("kt_mod.js", encoding="utf-8").read()
fig_css = open("kt_fig.css", encoding="utf-8").read()
fig_css = re.sub(r"\.kt-ch\{.*?\}\n", "", fig_css)

# ---- tab + khung ----
rep('<button class="tab" role="tab" id="tab-play" data-view="play" aria-selected="false">Luyện nhanh<span class="chal-badge" id="chalBadge" hidden></span></button>',
    '<button class="tab" role="tab" id="tab-play" data-view="play" aria-selected="false">Luyện nhanh<span class="chal-badge" id="chalBadge" hidden></span></button>\n    <button class="tab" role="tab" id="tab-learn" data-view="learn" aria-selected="false">Ôn tập</button>')
rep('const VIEWS = ["game", "fun", "rank", "play", "exam",', 'const VIEWS = ["game", "fun", "rank", "play", "learn", "exam",')
rep('  if (view === "fun") { try { fLobbyUi(); tokShopRender(); } catch (e) {} }\n', '  if (view === "fun") { try { fLobbyUi(); tokShopRender(); } catch (e) {} }\n  if (view === "learn") { try { lnRender(); } catch (e) {} }\n')
VIEW = '''
    <section id="view-learn" role="tabpanel" aria-labelledby="tab-learn" hidden>
      <div class="ln-head"><div><h2>Ôn tập</h2><p class="lead" id="lnLead" style="margin:0">Xem chủ đề nào đã vững, chủ đề nào cần ôn, và tra cứu kiến thức trọng tâm theo từng chương.</p></div></div>
      <div class="seg section-gap" id="lnSeg" role="radiogroup" aria-label="Mục ôn tập"><button type="button" data-s="map" class="on" aria-checked="true">📊 Bản đồ năng lực</button><button type="button" data-s="kt" aria-checked="false">📘 Kiến thức theo chương</button></div>
      <div id="lnMap" class="section-gap"></div>
      <div id="lnKt" class="section-gap" hidden>
        <div class="kt-tools"><div class="kt-grades" id="ktGrades" role="radiogroup" aria-label="Chọn lớp"></div><input id="ktSearch" type="search" placeholder="Tìm trong sổ tay, ví dụ: Pythagore, đạo hàm…" aria-label="Tìm kiến thức"><button type="button" class="btn small" id="ktOpenAll">Mở tất cả</button></div>
        <div id="ktList"></div>
      </div>
    </section>
'''
rep('    <section id="view-exam" role="tabpanel" aria-labelledby="tab-exam" hidden>', VIEW + '    <section id="view-exam" role="tabpanel" aria-labelledby="tab-exam" hidden>')

CSS = fig_css + r'''
#tab-learn[aria-selected="true"] { background: #1f9d8a; }
.ln-head { display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; align-items: flex-end; }
.sk-legend { display: flex; flex-wrap: wrap; gap: 6px 14px; font-size: 13px; color: var(--muted); margin: 2px 0 12px; }
.sk-legend i { display: inline-block; width: 12px; height: 12px; border-radius: 4px; vertical-align: -1px; margin-right: 5px; }
.sk-l0 { background: color-mix(in srgb, var(--muted) 14%, var(--card)); } .sk-l1 { background: #ffd9dd; } .sk-l2 { background: #ffefbf; } .sk-l3 { background: #cdf3dc; }
:root[data-gq="dark"] .sk-l1 { background: #5a2430; } :root[data-gq="dark"] .sk-l2 { background: #5a4a1c; } :root[data-gq="dark"] .sk-l3 { background: #1c4b33; }
.sk-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(170px, 1fr)); gap: 10px; }
.sk-tile { text-align: left; border: 2px solid var(--line); border-radius: 14px; padding: 10px 12px; cursor: pointer; color: var(--ink); font: 600 14px var(--f-body); display: flex; flex-direction: column; gap: 4px; min-height: 86px; transition: transform .12s; }
.sk-tile:hover { transform: translateY(-2px); }
.sk-tile b { font-size: 14.5px; line-height: 1.25; overflow-wrap: anywhere; }
.sk-tile .pct { font: 800 22px var(--f-display); line-height: 1; }
.sk-tile .sub { font-size: 12px; color: var(--muted); font-weight: 600; }
.sk-bar { height: 6px; border-radius: 3px; background: rgba(127,127,127,.18); overflow: hidden; } .sk-bar i { display: block; height: 100%; background: currentColor; opacity: .55; }
.sk-l1 .pct { color: #c42b3f; } .sk-l2 .pct { color: #a86400; } .sk-l3 .pct { color: #15804e; }
:root[data-gq="dark"] .sk-l1 .pct { color: #ff8b9a; } :root[data-gq="dark"] .sk-l2 .pct { color: #ffd166; } :root[data-gq="dark"] .sk-l3 .pct { color: #63e6a0; }
.sk-ctl { display: flex; flex-wrap: wrap; gap: 10px; align-items: flex-end; margin-bottom: 12px; }
.sk-ctl .field { min-width: 150px; }
.sk-weak { border: 2px dashed var(--line); border-radius: 14px; padding: 10px 12px; margin-bottom: 12px; }
.sk-weak ol { margin: 6px 0 0; padding-left: 22px; } .sk-weak li { margin: 5px 0; } .sk-weak li .btn { margin-left: 8px; }
.sk-tbl-wrap { overflow: auto; max-height: 70vh; border: 1px solid var(--line); border-radius: 12px; }
table.sk-tbl { border-collapse: separate; border-spacing: 0; font-size: 13px; min-width: 100%; }
.sk-tbl th, .sk-tbl td { padding: 6px 8px; border-bottom: 1px solid var(--line); text-align: center; white-space: nowrap; }
.sk-tbl thead th { position: sticky; top: 0; background: var(--card); z-index: 2; font-weight: 700; max-width: 120px; overflow: hidden; text-overflow: ellipsis; vertical-align: bottom; }
.sk-tbl th.nm, .sk-tbl td.nm { position: sticky; left: 0; background: var(--card); z-index: 1; text-align: left; font-weight: 700; }
.sk-tbl thead th.nm { z-index: 3; }
.sk-tbl td.c { font-weight: 800; min-width: 54px; } .sk-tbl td.c small { display: block; font-weight: 600; font-size: 10.5px; color: var(--muted); }
.sk-tbl tr.avg td { border-top: 2px solid var(--line); font-weight: 800; }
.kt-tools { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 12px; }
.kt-tools input[type=search] { flex: 1 1 220px; min-width: 0; }
.kt-grades { display: flex; flex-wrap: wrap; gap: 6px; }
.kt-grades button { border: 2px solid var(--line); background: var(--card); color: var(--muted); border-radius: 999px; padding: 6px 13px; font: 700 14px var(--f-body); cursor: pointer; }
.kt-grades button.on { background: var(--accent); border-color: var(--accent); color: var(--on-accent); }
details.kt-ch { border: 2px solid var(--line); border-radius: 16px; margin: 10px 0; background: var(--card); overflow: hidden; }
details.kt-ch > summary { cursor: pointer; padding: 12px 16px; font: 800 16px var(--f-display); list-style: none; display: flex; gap: 10px; align-items: center; }
details.kt-ch > summary::-webkit-details-marker { display: none; }
details.kt-ch > summary::before { content: "▸"; color: var(--accent); transition: transform .15s; }
details.kt-ch[open] > summary::before { transform: rotate(90deg); }
details.kt-ch > .kt-body { padding: 0 16px 14px; }
.kt-body li { line-height: 1.6; } .kt-body li b { color: var(--accent-deep); } :root[data-gq="dark"] .kt-body li b { color: var(--accent); }
.kt-figbox figcaption { text-align: center; font-size: 12px; color: var(--muted); margin-top: 4px; }
.kt-empty { padding: 14px; color: var(--muted); }
'''
rep('</style>\n\n<canvas id="xmas-snow"', CSS + '</style>\n\n<canvas id="xmas-snow"')

# ---- ghi đúng/sai: mọi câu trả lời qua answerUI + bài kiểm tra ----
rep('  const finish = (ok, info) => { if (ctl.done) return; ctl.done = true; o.onAnswer && o.onAnswer(ok, info); };',
    '  const finish = (ok, info) => { if (ctl.done) return; ctl.done = true; if (!ctl.isAuto && !o.noSk) skRecord(q, ok); o.onAnswer && o.onAnswer(ok, info); };')
rep('    ctl.auto = (correct) => { const others = order.map((_, i) => i).filter((i) => i !== correctK); ctl.pick(correct ? correctK : others[Math.floor(Math.random() * others.length)]); };',
    '    ctl.auto = (correct) => { ctl.isAuto = true; const others = order.map((_, i) => i).filter((i) => i !== correctK); ctl.pick(correct ? correctK : others[Math.floor(Math.random() * others.length)]); };')
rep('  clearInterval(c.timer); if (c.procStop) c.procStop(); exRunCtx = null;\n',
    '  clearInterval(c.timer); if (c.procStop) c.procStop(); exRunCtx = null;\n  if (!c.att.preview) try { for (const q of exQs(c.e, c.att.order)) { const r = exPoints(c.e, q, (c.answers || {})[q.id], c.att); if (!r.pending && qType(q) !== "essay") skRecord(q, !!r.full); } } catch (er) {}\n')

JS = r'''
/* ===== Bản đồ năng lực theo chủ đề =====
   Mỗi câu trả lời (trò chơi, luyện nhanh, bài kiểm tra) cộng vào skills/<uid>: t[môn|chủ đề] = {r đúng, c đã làm, w theo tuần}.
   Mốc: dưới 50% đỏ, 50–79% vàng, từ 80% xanh; cần ít nhất 5 câu mới tô màu. Học sinh chỉ xem của mình. */
const SK_MIN = 5, SK_RED = 0.5, SK_GREEN = 0.8, SK_WEEKS = 6, SK_BONUS = 20, SK_MAXT = 250;
const skWeek = (t = Date.now()) => Math.floor((t / 864e5 + 3) / 7);
const SK = { uid: null, d: null, t: 0, all: [], sub: null, cls: "", per: "all" };
const skLevel = (r, c) => c < SK_MIN ? 0 : r / c < SK_RED ? 1 : r / c < SK_GREEN ? 2 : 3;
function skLocalKey() { return "gquiz-sk-" + (auth.id || "guest"); }
function skSaveLocal() { try { localStorage.setItem(skLocalKey(), JSON.stringify(SK.d)); } catch (e) {} }
function skEnsure() {
  if (SK.d && SK.uid === auth.id) return SK.d;
  SK.uid = auth.id; let d = null; try { d = JSON.parse(localStorage.getItem(skLocalKey()) || "null"); } catch (e) {}
  SK.d = d && d.t && typeof d.t === "object" ? d : { t: {}, updatedAt: 0 };
  const uid = auth.id;
  if (uid && db && auth.kind !== "local" && auth.role !== "guest") db.doc("skills/" + uid).get().then((sn) => {
    if (!sn.exists || SK.uid !== uid) return; const v = sn.data() || {};
    if ((+v.updatedAt || 0) > (+SK.d.updatedAt || 0) && v.t && typeof v.t === "object") { SK.d = { t: v.t, updatedAt: +v.updatedAt }; skSaveLocal(); if (!$("view-learn").hidden) lnRender(); }
  }).catch(() => {});
  return SK.d;
}
function skRecord(q, ok) {
  try {
    if (!q || !auth.id || auth.role === "guest") return;
    const d = skEnsure(), sj = subjOf(q), n = String(q.topic || "Chung").replace(/\s+/g, " ").trim().slice(0, 80) || "Chung", k = (sj + "|" + n).slice(0, 120);
    const e = d.t[k] || (d.t[k] = { s: sj, n, r: 0, c: 0, w: {} });
    const was = skLevel(e.r, e.c);
    e.c++; if (ok) e.r++; e.at = Date.now();
    const wk = skWeek(), ww = e.w[wk] || (e.w[wk] = [0, 0]); ww[1]++; if (ok) ww[0]++;
    for (const x of Object.keys(e.w)) if (+x <= wk - SK_WEEKS) delete e.w[x];
    const keys = Object.keys(d.t); if (keys.length > SK_MAXT) keys.sort((a, b) => (d.t[a].at || 0) - (d.t[b].at || 0)).slice(0, keys.length - SK_MAXT).forEach((x) => delete d.t[x]);
    d.updatedAt = Date.now();
    if (was !== 3 && skLevel(e.r, e.c) === 3 && !e.gr && auth.role === "student") {
      e.gr = 1; setTimeout(() => toast("🟢 Em đã thành thạo chủ đề “" + n + "”!"), 1600);
      try { Promise.resolve(tokEarn(SK_BONUS, "thành thạo chủ đề " + n)).catch(() => {}); } catch (er) {}
    }
    skSaveLocal(); clearTimeout(SK.t); SK.t = setTimeout(skFlush, 8000);
  } catch (er) {}
}
async function skFlush() {
  clearTimeout(SK.t);
  if (!SK.d || !auth.id || SK.uid !== auth.id || auth.kind === "local" || auth.role === "guest" || !db) return;
  const p = auth.profile || {};
  try { await db.doc("skills/" + auth.id).set({ uid: auth.id, name: String(auth.name || p.name || "").slice(0, 40), cls: String(p.cls || "").slice(0, 20), schoolKey: String(p.schoolKey || (p.school && typeof schKey === "function" ? schKey(p.school) : "") || ""), t: SK.d.t, updatedAt: +SK.d.updatedAt || Date.now() }); } catch (e) {}
}
document.addEventListener("visibilitychange", () => { if (document.hidden && SK.d) skFlush(); });
function skStat(e, per) {
  if (per !== "4w") return [e.r || 0, e.c || 0];
  const w0 = skWeek() - 4; let r = 0, c = 0; for (const [k, v] of Object.entries(e.w || {})) if (+k > w0) { r += v[0] || 0; c += v[1] || 0; } return [r, c];
}
const skPct = (r, c) => c ? Math.round(r / c * 100) : 0;
function skPractice(t) {
  location.hash = "play"; show("play");
  const sel = $("pTopic"); if (!sel || ![...sel.options].some((o) => o.value === t)) { toast("Chủ đề “" + t + "” chưa có câu hỏi trong ngân hàng em đang dùng"); return; }
  sel.value = t; if ($("pCount")) $("pCount").value = 10; try { updatePool(); } catch (e) {}
  if (!$("startBtn").disabled) $("startBtn").click();
}
function skAssign(t, cls) {
  location.hash = "exam"; show("exam"); exOpenForm(null);
  $("exTitle").value = "Ôn tập: " + t + (cls ? " – lớp " + cls : "");
  if (cls) { exClsSel = [cls]; exClsRender(); }
  const ft = $("exFTopic"); if ([...ft.options].some((o) => o.value === t)) ft.value = t;
  exRenderPick(); $("exRMc").value = 10; $("exRand").click();
  toast("Đã chọn sẵn 10 câu chủ đề “" + t + "”. Thầy cô kiểm tra lại rồi bấm Lưu và mở đề.");
}
function skLegend() { return `<div class="sk-legend"><span><i class="sk-l1"></i>Dưới 50%: chưa vững</span><span><i class="sk-l2"></i>50–79%: đang tiến bộ</span><span><i class="sk-l3"></i>Từ 80%: thành thạo</span><span><i class="sk-l0"></i>Chưa đủ ${SK_MIN} câu</span></div>`; }
function skRenderMine(box) {
  const d = skEnsure(), per = SK.per;
  const mine = Object.values(d.t).filter((e) => e.s === curSubject).map((e) => { const [r, c] = skStat(e, per); return { n: e.n, r, c }; }).filter((x) => per !== "4w" || x.c);
  const have = new Set(mine.map((x) => x.n));
  let extra = []; try { extra = topicsFor(studentGrade()).filter((t) => !have.has(t)).map((n) => ({ n, r: 0, c: 0 })); } catch (e) {}
  const all = mine.concat(extra).sort((a, b) => { const la = skLevel(a.r, a.c), lb = skLevel(b.r, b.c), oa = la === 0 ? 9 : la, ob = lb === 0 ? 9 : lb; return oa - ob || (a.c ? a.r / a.c : 1) - (b.c ? b.r / b.c : 1) || a.n.localeCompare(b.n, "vi"); });
  const green = mine.filter((x) => skLevel(x.r, x.c) === 3).length, red = mine.filter((x) => skLevel(x.r, x.c) === 1).length;
  box.innerHTML = `<div class="sk-ctl"><div class="field"><label class="label" for="skPer">Thời gian</label><select id="skPer"><option value="all">Từ trước đến nay</option><option value="4w">4 tuần gần đây</option></select></div><div class="hint" style="flex:1 1 240px">Môn <b>${esc(curSubject)}</b> · ${mine.length} chủ đề đã làm · <b style="color:#15804e">${green}</b> thành thạo · <b style="color:#c42b3f">${red}</b> cần ôn. Bấm vào một ô để luyện ngay 10 câu của chủ đề đó. Mỗi chủ đề lên xanh lần đầu được thưởng ${SK_BONUS} token.</div></div>` + skLegend() +
    (all.length ? `<div class="sk-grid"></div>` : `<div class="empty"><b>Chưa có dữ liệu</b>Em hãy chơi trò chơi, luyện nhanh hoặc làm bài kiểm tra, bản đồ sẽ tự tô màu theo từng chủ đề.</div>`);
  $("skPer").value = per; $("skPer").onchange = () => { SK.per = $("skPer").value; lnRender(); };
  const grid = box.querySelector(".sk-grid"); if (!grid) return;
  for (const x of all) {
    const lv = skLevel(x.r, x.c), b = document.createElement("button"); b.type = "button"; b.className = "sk-tile sk-l" + lv;
    b.innerHTML = `<b></b><span class="pct">${x.c ? skPct(x.r, x.c) + "%" : "—"}</span><span class="sk-bar"><i style="width:${x.c ? skPct(x.r, x.c) : 0}%"></i></span><span class="sub">${x.c ? `${x.r}/${x.c} câu đúng` : "Chưa làm câu nào"}${lv === 0 && x.c ? ` · cần thêm ${SK_MIN - x.c} câu` : ""}</span>`;
    b.querySelector("b").textContent = x.n; b.title = "Luyện 10 câu: " + x.n; b.onclick = () => skPractice(x.n); grid.appendChild(b);
  }
}
function skSubscribe() {
  if (SK.sub || !db || !isTeacher()) return;
  try { SK.sub = db.collection("skills").onSnapshot((snap) => { SK.all = snap.docs.map((x) => ({ id: x.id, ...(x.data() || {}) })); if (!$("view-learn").hidden) lnRender(); }, () => {}); } catch (e) {}
}
function skRenderTeacher(box) {
  skSubscribe();
  const ppl = new Map(); (typeof profilesAll !== "undefined" ? profilesAll : []).concat(typeof accountsAll !== "undefined" ? accountsAll : []).forEach((p) => p && ppl.set(p.id, p));
  const mySk = FB && auth.profile ? String(auth.profile.schoolKey || "") : "";
  const rows = SK.all.filter((d) => d && d.t && typeof d.t === "object" && (!FB || !mySk || !d.schoolKey || d.schoolKey === mySk)).map((d) => {
    const p = ppl.get(d.id) || {}; if (p.role === "teacher" || p.role === "pending") return null;
    return { id: d.id, name: p.name || d.name || "Học sinh", cls: p.cls || d.cls || "", t: d.t };
  }).filter(Boolean);
  const classes = [...new Set(rows.map((r) => r.cls).filter(Boolean))].sort((a, b) => a.localeCompare(b, "vi", { numeric: true }));
  if (SK.cls && !classes.includes(SK.cls)) SK.cls = "";
  const per = SK.per, list = rows.filter((r) => !SK.cls || r.cls === SK.cls).sort((a, b) => a.name.localeCompare(b.name, "vi"));
  const agg = new Map();
  const cell = (r, n) => { const e = Object.values(r.t).find((x) => x.s === curSubject && x.n === n); return e ? skStat(e, per) : [0, 0]; };
  list.forEach((r) => Object.values(r.t).forEach((e) => { if (e.s !== curSubject) return; const [a, c] = skStat(e, per); if (!c) return; const g = agg.get(e.n) || [0, 0, 0]; g[0] += a; g[1] += c; g[2]++; agg.set(e.n, g); }));
  const topics = [...agg.keys()].sort((a, b) => { const A = agg.get(a), B = agg.get(b), ea = A[1] < SK_MIN, eb = B[1] < SK_MIN; return (ea - eb) || A[0] / A[1] - B[0] / B[1] || a.localeCompare(b, "vi"); });
  const weak = topics.filter((t) => agg.get(t)[1] >= SK_MIN && agg.get(t)[0] / agg.get(t)[1] < SK_GREEN).slice(0, 3);
  box.innerHTML = `<div class="sk-ctl"><div class="field"><label class="label" for="skCls">Lớp</label><select id="skCls"></select></div><div class="field"><label class="label" for="skPer">Thời gian</label><select id="skPer"><option value="all">Từ trước đến nay</option><option value="4w">4 tuần gần đây</option></select></div><div class="hint" style="flex:1 1 240px">Môn <b>${esc(curSubject)}</b> · ${list.length} học sinh có dữ liệu · ${topics.length} chủ đề. Số liệu tự gom từ trò chơi, luyện nhanh và bài kiểm tra.</div></div>` +
    (weak.length ? `<div class="sk-weak"><b>⚠️ ${weak.length} chủ đề ${SK.cls ? "lớp " + esc(SK.cls) : "cả lớp"} cần ôn nhất</b><ol></ol></div>` : "") + skLegend() +
    (list.length && topics.length ? `<div class="sk-tbl-wrap"><table class="sk-tbl"><thead><tr><th class="nm">Học sinh</th></tr></thead><tbody></tbody></table></div>` : `<div class="empty"><b>Chưa có dữ liệu</b>Khi học sinh chơi trò chơi, luyện nhanh hoặc làm bài kiểm tra, bảng sẽ tự cập nhật theo từng chủ đề.</div>`);
  fillSelect($("skCls"), classes, "Tất cả các lớp", (c) => "Lớp " + c); $("skCls").value = SK.cls; $("skPer").value = per;
  $("skCls").onchange = () => { SK.cls = $("skCls").value; lnRender(); }; $("skPer").onchange = () => { SK.per = $("skPer").value; lnRender(); };
  const ol = box.querySelector(".sk-weak ol");
  if (ol) weak.forEach((t) => { const g = agg.get(t), li = document.createElement("li"); li.innerHTML = `<b></b> · ${skPct(g[0], g[1])}% đúng (${g[0]}/${g[1]} câu, ${g[2]} em) `; li.querySelector("b").textContent = t;
    const b = document.createElement("button"); b.type = "button"; b.className = "btn small primary"; b.textContent = "📝 Giao bài ôn chủ đề này"; b.onclick = () => skAssign(t, SK.cls); li.appendChild(b); ol.appendChild(li); });
  const tb = box.querySelector(".sk-tbl"); if (!tb) return;
  const hr = tb.querySelector("thead tr");
  topics.forEach((t) => { const th = document.createElement("th"); th.textContent = t.length > 18 ? t.slice(0, 17) + "…" : t; th.title = t; hr.appendChild(th); });
  const body = tb.querySelector("tbody");
  const td = (a, c, tip) => { const x = document.createElement("td"); x.className = "c sk-l" + skLevel(a, c); x.title = tip; x.innerHTML = c ? `${skPct(a, c)}%<small>${a}/${c}</small>` : "·"; return x; };
  list.forEach((r) => { const tr = document.createElement("tr"), nm = document.createElement("td"); nm.className = "nm"; nm.textContent = r.name + (r.cls && !SK.cls ? " · " + r.cls : ""); tr.appendChild(nm);
    topics.forEach((t) => { const [a, c] = cell(r, t); tr.appendChild(td(a, c, `${r.name} · ${t}: ${a}/${c} câu đúng`)); }); body.appendChild(tr); });
  const av = document.createElement("tr"); av.className = "avg"; const an = document.createElement("td"); an.className = "nm"; an.textContent = SK.cls ? "Cả lớp " + SK.cls : "Tất cả"; av.appendChild(an);
  topics.forEach((t) => { const g = agg.get(t); av.appendChild(td(g[0], g[1], `${t}: ${g[0]}/${g[1]} câu đúng, ${g[2]} em`)); }); body.appendChild(av);
}

/* ===== Kiến thức theo chương (Toán 6–12, KNTT) ===== */
''' + kt_js + r'''
const LN = { s: "map", g: "", q: "" };
function ktGradeDefault() { const sg = studentGrade(); if (sg && KT_TOAN[sg]) return sg; try { const v = localStorage.getItem("gquiz-kt-g"); if (v && KT_TOAN[v]) return v; } catch (e) {} return "9"; }
const ktStrip = (h) => h.replace(/<[^>]+>/g, " ").replace(/\\[a-zA-Z]+/g, " ").replace(/[${}^_]/g, " ").toLowerCase();
const ktNorm = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d").toLowerCase();
function ktRender() {
  const box = $("ktList"), gb = $("ktGrades");
  if (curSubject !== "Toán") { gb.innerHTML = ""; box.innerHTML = `<div class="empty"><b>Sổ tay hiện có sẵn cho môn Toán lớp 6–12</b>Chọn môn Toán ở nút “Môn” phía trên để xem kiến thức theo chương.</div>`; return; }
  if (!LN.g) LN.g = ktGradeDefault();
  gb.innerHTML = Object.keys(KT_TOAN).map((g) => `<button type="button" data-g="${g}" class="${g === LN.g ? "on" : ""}" aria-checked="${g === LN.g}">Lớp ${g}</button>`).join("");
  gb.querySelectorAll("button").forEach((b) => b.onclick = () => { LN.g = b.dataset.g; try { localStorage.setItem("gquiz-kt-g", LN.g); } catch (e) {} ktRender(); });
  const q = ktNorm(LN.q.trim());
  const chs = (KT_TOAN[LN.g] || []).filter((c) => !q || ktNorm(c.t + " " + ktStrip(c.k.join(" "))).includes(q));
  box.innerHTML = chs.length ? "" : `<div class="kt-empty">Không tìm thấy nội dung phù hợp trong sổ tay lớp ${esc(LN.g)}.</div>`;
  chs.forEach((c, i) => {
    const d = document.createElement("details"); d.className = "kt-ch"; if (q || (i === 0 && !box.dataset.touched)) d.open = true;
    d.innerHTML = `<summary></summary><div class="kt-body"><ul>${c.k.map((x) => "<li>" + x + "</li>").join("")}</ul><figure class="kt-figbox" style="margin:0">${c.f}<figcaption></figcaption></figure></div>`;
    d.querySelector("summary").textContent = c.t; const svg = d.querySelector("svg"); d.querySelector("figcaption").textContent = svg ? svg.getAttribute("aria-label") || "" : "";
    const ts = () => { if (!d.__ts) { d.__ts = 1; typeset(d.querySelector("ul")); } };
    d.addEventListener("toggle", () => { box.dataset.touched = "1"; if (d.open) ts(); });
    box.appendChild(d); if (d.open) ts();
  });
}
$("ktSearch").addEventListener("input", () => { LN.q = $("ktSearch").value; ktRender(); });
$("ktOpenAll").addEventListener("click", () => { const all = [...$("ktList").querySelectorAll("details")], open = !all.every((d) => d.open); all.forEach((d) => d.open = open); $("ktOpenAll").textContent = open ? "Thu gọn tất cả" : "Mở tất cả"; });
$("lnSeg").querySelectorAll("button").forEach((b) => b.onclick = () => { LN.s = b.dataset.s; lnRender(); });
function lnRender() {
  $("lnSeg").querySelectorAll("button").forEach((b) => { const on = b.dataset.s === LN.s; b.classList.toggle("on", on); b.setAttribute("aria-checked", String(on)); });
  $("lnMap").hidden = LN.s !== "map"; $("lnKt").hidden = LN.s !== "kt";
  if (LN.s === "kt") return ktRender();
  const box = $("lnMap");
  if (!auth.id || auth.role === "guest") { box.innerHTML = `<div class="empty"><b>Đăng nhập để xem bản đồ năng lực</b>Bản đồ ghi lại tỉ lệ làm đúng của em theo từng chủ đề.</div>`; return; }
  if (isTeacher()) skRenderTeacher(box); else skRenderMine(box);
}
if (!$("view-learn").hidden) setTimeout(lnRender, 0);
window.__sk = { record: skRecord, flush: skFlush };
'''
rep('  applyRole(); authShow(null); tokInit();', '  setTimeout(() => { try { if (!$("view-learn").hidden) lnRender(); } catch (e) {} }, 400);\n  applyRole(); authShow(null); tokInit();')
rep('try { setXmas(localStorage.getItem("gquiz-xmas") !== "0"); } catch (e) { setXmas(true); }\n',
    'try { setXmas(localStorage.getItem("gquiz-xmas") !== "0"); } catch (e) { setXmas(true); }\n' + JS)
open(P, "w", encoding="utf-8").write(s); print("learn ok")
