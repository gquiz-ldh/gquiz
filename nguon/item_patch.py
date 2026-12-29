# v101: Phân tích câu hỏi sau bài kiểm tra (giáo viên)
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "exItemAnalysis" in s: sys.exit("item: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("item: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

# 1) thay danh sách đơn giản bằng phân tích đầy đủ
a = s.index("  /* tỉ lệ làm đúng từng câu (giáo viên) */\n  if (t) {\n    const qs = exQs(e), bests")
b = s.index("  mathReady().catch(() => {});\n}", a)
s = s[:a] + "  if (t) exItemAnalysis(e, rows.map((r) => r.best), box);\n" + s[b:]

JS = r'''
/* ---------- Phân tích câu hỏi (giáo viên): % đúng, phương án nhiễu, câu nghi sai đáp án ---------- */
let exIaSort = "order";
function exItemStats(e, bests) {
  const n = bests.length, scores = bests.map((a) => +a.score || 0);
  const srt = bests.map((a, i) => [scores[i], i]).sort((x, y) => x[0] - y[0]), g = Math.max(1, Math.round(n * 0.27));
  const lo = new Set(srt.slice(0, g).map((x) => x[1])), hi = new Set(srt.slice(n - g).map((x) => x[1]));
  return exQs(e).map((q, idx) => {
    const t = qType(q), st = { q, idx, t, n, f: 0, hiF: 0, loF: 0, blank: 0, pick: [], stm: [], wrong: {}, pend: 0 };
    if (t === "mc") st.pick = q.choices.map(() => 0);
    if (t === "tf") st.stm = q.choices.map(() => 0);
    bests.forEach((a, i) => {
      const ans = (a.answers || {})[q.id], p = exPoints(e, q, ans, a);
      let f;
      if (t === "mc") { f = p.full ? 1 : 0; if (ans === undefined || ans === null || ans === "") st.blank++; else if (st.pick[+ans] !== undefined) st.pick[+ans]++; }
      else if (t === "tf") { const m = q.choices.length || 1; f = (p.k || 0) / m; if (!Array.isArray(ans) || !ans.some((v) => v === true || v === false)) st.blank++; q.truth.forEach((v, j) => { if (Array.isArray(ans) && ans[j] === v) st.stm[j]++; }); }
      else if (t === "short") { f = p.full ? 1 : 0; const v = typeof ans === "string" ? ans.trim() : ""; if (!v) st.blank++; else if (!p.full) st.wrong[v] = (st.wrong[v] || 0) + 1; }
      else { if (p.pending) { st.pend++; return; } if (p.blank) st.blank++; f = p.max ? p.pts / p.max : 0; }
      st.f += f; if (hi.has(i)) st.hiF += f; if (lo.has(i)) st.loF += f;
    });
    const den = n - st.pend; st.pct = den > 0 ? Math.round(st.f / den * 100) : null;
    st.disc = n >= 6 ? (st.hiF - st.loF) / g : null;
    st.lure = -1; if (t === "mc") st.pick.forEach((v, j) => { if (j !== q.answer && v > (st.pick[q.answer] || 0) && v >= 2 && (st.lure < 0 || v > st.pick[st.lure])) st.lure = j; });
    st.flag = t !== "essay" && st.disc !== null && st.disc <= -0.1;
    st.hard = st.pct !== null && st.pct < 40; st.easy = st.pct !== null && st.pct >= 70;
    return st;
  });
}
function exItemAnalysis(e, bests, box) {
  const h = document.createElement("div"); h.className = "row section-gap ia-head"; h.style.flexWrap = "wrap"; h.style.gap = "8px";
  h.innerHTML = `<h3 style="margin:0">Phân tích câu hỏi</h3><span class="spacer"></span>`;
  box.appendChild(h);
  if (!bests.length) return;
  const stats = exItemStats(e, bests);
  const sel = document.createElement("select"); sel.className = "ia-sort";
  sel.innerHTML = `<option value="order">Theo thứ tự câu</option><option value="hard">Câu sai nhiều trước</option><option value="flag">Câu cần xem lại trước</option>`; sel.value = exIaSort;
  sel.onchange = () => { exIaSort = sel.value; draw(); }; h.appendChild(sel);
  const mk = document.createElement("button"); mk.className = "btn small primary ia-mk"; mk.textContent = "Tạo đề ôn từ câu sai nhiều"; mk.onclick = () => exMakeReview(e, stats, mk); h.appendChild(mk);
  const nH = stats.filter((x) => x.hard).length, nE = stats.filter((x) => x.easy).length, nF = stats.filter((x) => x.flag).length;
  const sum = document.createElement("div"); sum.className = "hint ia-sum";
  sum.innerHTML = `<span class="ia-dot ia-e"></span> Dễ (≥ 70% đúng): <b>${nE}</b> · <span class="ia-dot ia-m"></span> Vừa: <b>${stats.filter((x) => x.pct !== null).length - nE - nH}</b> · <span class="ia-dot ia-h"></span> Khó (&lt; 40%): <b>${nH}</b>` + (nF ? ` · ⚠️ Nghi sai đáp án: <b>${nF}</b>` : "") + ` · tính trên lần làm cao nhất của ${bests.length} học sinh` + (bests.length < 6 ? " (cần từ 6 bài để phát hiện câu nghi sai đáp án)" : "");
  box.appendChild(sum);
  const list = document.createElement("div"); list.className = "ia-list"; box.appendChild(list);
  function draw() {
    list.innerHTML = "";
    const arr = stats.slice();
    const pv = (x) => x.pct === null ? 101 : x.pct;
    if (exIaSort === "hard") arr.sort((x, y) => pv(x) - pv(y) || x.idx - y.idx);
    if (exIaSort === "flag") arr.sort((x, y) => (y.flag - x.flag) || ((y.lure >= 0) - (x.lure >= 0)) || pv(x) - pv(y) || x.idx - y.idx);
    for (const st of arr) list.appendChild(exItemRow(e, st));
    mathReady().catch(() => {});
  }
  draw();
}
function exItemRow(e, st) {
  const q = st.q, lv = st.pct === null ? "ia-x" : st.easy ? "ia-e" : st.hard ? "ia-h" : "ia-m";
  const d = document.createElement("details"); d.className = "ia-row " + lv;
  const tags = [];
  if (st.flag) tags.push(`<span class="chip warn" title="Học sinh điểm cao làm sai câu này nhiều hơn học sinh điểm thấp">⚠️ Nghi sai đáp án</span>`);
  if (st.lure >= 0) tags.push(`<span class="chip warn">Nhiều em chọn ${LETTERS[st.lure]}</span>`);
  if (st.pend) tags.push(`<span class="chip pend">⏳ ${st.pend} bài chờ chấm</span>`);
  d.innerHTML = `<summary><span class="ia-n">Câu ${st.idx + 1}</span><span class="ia-t">${{ mc: "TN", tf: "Đ/S", short: "TLN", essay: "TL" }[st.t]}</span><span class="ct"></span><span class="ex-bar"><i style="width:${st.pct || 0}%"></i></span><b class="ia-p">${st.pct === null ? "—" : st.pct + "%"}</b><span class="ia-tags">${tags.join("")}</span></summary><div class="ia-body"></div>`;
  rich(d.querySelector(".ct"), q.q || "(hình)");
  const body = d.querySelector(".ia-body"), n = st.n || 1;
  const bar = (label, cnt, good, txt) => { const p = Math.round(cnt / n * 100); const r = document.createElement("div"); r.className = "ia-opt" + (good ? " ok" : ""); r.innerHTML = `<span class="ia-l">${label}</span><span class="ct"></span><span class="ex-bar"><i style="width:${p}%"></i></span><span class="ia-c">${cnt} em · ${p}%</span>`; if (txt !== undefined) rich(r.querySelector(".ct"), txt); return r; };
  if (st.t === "mc") {
    q.choices.forEach((c, j) => body.appendChild(bar(LETTERS[j] + (j === q.answer ? " ✓" : ""), st.pick[j], j === q.answer, c || "(hình)")));
    if (st.blank) body.appendChild(bar("Bỏ trống", st.blank, false, ""));
  } else if (st.t === "tf") {
    body.insertAdjacentHTML("beforeend", `<div class="hint">Số em xác định đúng từng ý:</div>`);
    q.choices.forEach((c, j) => body.appendChild(bar("abcdef"[j] + ") " + (q.truth[j] ? "Đ" : "S"), st.stm[j], st.stm[j] / n >= 0.5, c)));
  } else if (st.t === "short") {
    const w = Object.entries(st.wrong).sort((x, y) => y[1] - x[1]).slice(0, 4);
    body.insertAdjacentHTML("beforeend", `<div class="hint">Đáp án đúng: <b class="ia-ans"></b></div>`); body.querySelector(".ia-ans").textContent = String(q.answer);
    if (w.length) { body.insertAdjacentHTML("beforeend", `<div class="hint">Các câu trả lời sai hay gặp:</div>`); w.forEach(([v, c]) => body.appendChild(bar("✗", c, false, v))); }
    if (st.blank) body.appendChild(bar("Bỏ trống", st.blank, false, ""));
  } else {
    body.insertAdjacentHTML("beforeend", (st.pct === null ? `<div class="hint">Chưa chấm bài nào cho câu này.</div>` : `<div class="hint">Điểm trung bình đạt ${st.pct}% số điểm của câu (tính trên ${st.n - st.pend} bài đã chấm)${st.blank ? " · " + st.blank + " em bỏ trống" : ""}.</div>`) + (st.pend ? `<div class="hint">Còn ${st.pend} bài chưa chấm câu này.</div>` : ""));
  }
  if (st.disc !== null && st.t !== "essay") body.insertAdjacentHTML("beforeend", `<div class="hint ia-disc">Nhóm điểm cao làm đúng ${Math.round(st.hiF / Math.max(1, Math.round(st.n * 0.27)) * 100)}% · nhóm điểm thấp ${Math.round(st.loF / Math.max(1, Math.round(st.n * 0.27)) * 100)}%${st.flag ? " → nhóm giỏi lại sai nhiều hơn, thầy cô nên kiểm tra lại đáp án." : ""}</div>`);
  const can = !q.common || !q.by || q.by === auth.id || amAdmin();
  if (can) { const eb = document.createElement("button"); eb.className = "btn small ia-edit"; eb.textContent = "Sửa câu hỏi / đáp án"; eb.onclick = () => openEditor(q, async (draft) => { await updateQuestion(q.id, draft); toast("Đã lưu. Các bài đã nộp sẽ được chấm lại theo đáp án mới."); setTimeout(() => { try { exRegrade(); exRenderDetail(); } catch (er) {} }, 800); }, "Sửa câu hỏi"); body.appendChild(eb); }
  return d;
}
async function exMakeReview(e, stats, btn) {
  const pick = stats.filter((x) => x.t !== "essay" && x.pct !== null && x.pct < 70).sort((x, y) => x.pct - y.pct).slice(0, 10);
  if (!pick.length) return toast("Không có câu nào dưới 70% đúng, chưa cần đề ôn.");
  if (!btn.dataset.c) { btn.dataset.c = "1"; btn.textContent = `Tạo đề ôn ${pick.length} câu?`; setTimeout(() => { if (btn.isConnected) { delete btn.dataset.c; btn.textContent = "Tạo đề ôn từ câu sai nhiều"; } }, 4000); return; }
  btn.disabled = true;
  const rank = { mc: 0, tf: 1, short: 2 }, qids = pick.slice().sort((x, y) => rank[x.t] - rank[y.t] || x.idx - y.idx).map((x) => x.q.id);
  const title = "Ôn tập: " + (e.title || "Đề kiểm tra").replace(/^Ôn tập:\s*/, ""), now = Date.now();
  const doc = { title, kind: "tx", subject: e.subject || curSubject, cls: e.cls || "", classes: (e.classes || []).slice(), proctor: false, proctorMax: 0, proctorFull: false, school: e.school || teacherKey(), schoolName: e.schoolName || mySchoolName(), duration: Math.max(10, Math.min(45, qids.length * 3)), maxAttempts: 0, openAt: 0, closeAt: 0, scoring: e.scoring || "2025", review: "full", essayMode: "teacher", shuffle: true, showRank: false, qids, open: false, by: auth.id, byName: auth.name, createdAt: now, updatedAt: now, paidQ: (e.paidQ || []).filter((id) => qids.includes(id)) };
  try { await db.collection("exams").add(doc); toast(`Đã tạo nháp "${title}" (${qids.length} câu). Thầy cô xem lại rồi bấm Mở đề.`); exShowPane("list"); exRenderList(); }
  catch (er) { toast("Không tạo được đề ôn (" + (er?.code || "lỗi") + ")"); btn.disabled = false; }
}
'''
rep("function exOpenDetail(id) {", JS.strip("\n") + "\nfunction exOpenDetail(id) {")

CSS = '''.ia-sum { margin: 6px 0 10px; line-height: 1.9; } .ia-dot { display: inline-block; width: 10px; height: 10px; border-radius: 50%; vertical-align: -1px; }
.ia-dot.ia-e, .ia-row.ia-e .ex-bar i { background: var(--good); } .ia-dot.ia-m, .ia-row.ia-m .ex-bar i { background: #f2b200; } .ia-dot.ia-h, .ia-row.ia-h .ex-bar i { background: var(--bad); }
.ia-list { display: grid; gap: 6px; } .ia-row { border: 1px solid var(--line); border-radius: 12px; background: var(--card); border-left: 5px solid #f2b200; } .ia-row.ia-e { border-left-color: var(--good); } .ia-row.ia-h { border-left-color: var(--bad); } .ia-row.ia-x { border-left-color: var(--line); }
.ia-row summary { display: grid; grid-template-columns: 58px 40px minmax(0, 1fr) 110px 46px; gap: 8px; align-items: center; padding: 8px 10px; cursor: pointer; list-style: none; font-size: 14px; } .ia-row summary::-webkit-details-marker { display: none; }
.ia-row summary .ct { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; } .ia-t { font-size: 11px; font-weight: 700; color: var(--muted); } .ia-p { text-align: right; }
.ia-tags { grid-column: 1 / -1; display: flex; gap: 6px; flex-wrap: wrap; } .ia-tags:empty { display: none; }
.ia-body { padding: 4px 12px 12px; display: grid; gap: 6px; } .ia-opt { display: grid; grid-template-columns: 70px minmax(0, 1fr) 110px 92px; gap: 8px; align-items: center; font-size: 13px; } .ia-opt .ct { overflow: hidden; }
.ia-opt .ex-bar i { background: var(--bad) !important; opacity: .55; } .ia-opt.ok .ex-bar i { background: var(--good) !important; opacity: 1; } .ia-opt.ok .ia-l { color: var(--good); font-weight: 800; } .ia-c { font-size: 12px; color: var(--muted); text-align: right; }
.ia-edit { justify-self: start; margin-top: 4px; } .ia-head .ia-sort { width: auto; flex: 0 1 230px; }
@media (max-width: 560px) { .ia-row summary { grid-template-columns: 50px 34px minmax(0, 1fr) 42px; } .ia-row summary .ex-bar { display: none; } .ia-opt { grid-template-columns: 54px minmax(0, 1fr) 80px; } .ia-opt .ex-bar { display: none; } }
'''
rep(".ex-qstats { display: grid; gap: 6px; }", CSS + ".ex-qstats { display: grid; gap: 6px; }")
rep('`<option value="${esc(c)}">Lớp ${esc(c)}</option>`).join(""); sel.value = exDetailCls;', '`<option value="${esc(c)}">${esc(exClsName(c))}</option>`).join(""); sel.value = exDetailCls;')
open(P, "w", encoding="utf-8").write(s); print("item ok")
