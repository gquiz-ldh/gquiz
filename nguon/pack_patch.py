# v97: nhập "gói đề" (.json có questions + exams): đưa câu hỏi vào ngân hàng và tạo sẵn các đề kiểm tra (nháp)
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "packImport" in s: sys.exit("pack: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("pack: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

rep('''      try { const j = JSON.parse(text); found = (Array.isArray(j) ? j : j.questions || []).map((r) => normalize(r, { source: "file" })).filter(Boolean); } catch (e) {}''',
'''      let j = null; try { j = JSON.parse(text); } catch (e) {}
      if (j && j.gquizPack && Array.isArray(j.exams) && Array.isArray(j.questions)) { packPreview(j, file.name); return; }
      try { found = (Array.isArray(j) ? j : (j && j.questions) || []).map((r) => normalize(r, { source: "file" })).filter(Boolean); } catch (e) {}''')

rep('''const drop = $("drop");
$("fileInput")''', '''/* ---------- Gói đề: câu hỏi + đề kiểm tra trong một tệp .json ---------- */
const PACK_KIND = { ck1: "ck1", gk1: "gk1", ck2: "ck2", gk2: "gk2", tx: "tx" };
function packPreview(j, name) {
  const box = $("filePreview"); box.innerHTML = "";
  const qn = j.questions.length, en = j.exams.length;
  const anyOpen = j.exams.some((e) => e.open && Array.isArray(e.classes) && e.classes.length);
  setFileStatus(`<b>${esc(name)}</b> là gói đề: <b>${qn}</b> câu hỏi, <b>${en}</b> đề kiểm tra.` + (isTeacher() ? (anyOpen ? " Bấm nút bên dưới để đưa câu hỏi vào ngân hàng, tạo các đề và mở đề cho các lớp ghi bên dưới." : " Bấm nút bên dưới để đưa câu hỏi vào ngân hàng và tạo sẵn các đề (lưu nháp, chưa giao lớp).") : " Chỉ giáo viên mới nhập được gói đề."), isTeacher() ? "" : "bad");
  const ul = document.createElement("ul"); ul.className = "pack-list";
  const TN = { mc: "TN", tf: "Đ/S", short: "TLN", essay: "TL" }, byKey = new Map(j.questions.map((q) => [q.key, q]));
  for (const e of j.exams) {
    const cnt = {}; (e.qkeys || []).forEach((k) => { const t = qType(byKey.get(k) || {}); cnt[t] = (cnt[t] || 0) + 1; });
    const li = document.createElement("li");
    li.textContent = `${e.title} · ${e.duration || 90} phút · ` + Object.keys(TN).filter((t) => cnt[t]).map((t) => `${cnt[t]} ${TN[t]}`).join(", ")
      + (Array.isArray(e.classes) && e.classes.length ? ` · lớp ${e.classes.join(", ")}` : "") + (+e.maxAttempts === 0 && "maxAttempts" in e ? " · không giới hạn lượt" : "") + (e.open && e.classes?.length ? " · mở đề ngay" : "");
    ul.appendChild(li);
  }
  box.appendChild(ul);
  if (!isTeacher()) return;
  const b = document.createElement("button"); b.className = "btn primary"; b.id = "packGo";
  b.textContent = `Nhập ${qn} câu và tạo ${en} đề kiểm tra`;
  b.addEventListener("click", () => packImport(j, b));
  box.appendChild(b);
}
async function packImport(j, btn) {
  if (!isTeacher()) return toast("Chỉ giáo viên mới nhập được gói đề");
  btn.disabled = true; const old = btn.textContent; btn.textContent = "Đang nhập…";
  try {
    const now = Date.now(), keyMap = new Map(), have = new Map();
    bank.filter((b) => inMine(b)).forEach((b) => have.set(qKey(b), b.id));
    const ops = []; let added = 0, reused = 0, bad = 0;
    for (let i = 0; i < j.questions.length; i++) {
      const r = j.questions[i], n = normalize(r, { source: "file" });
      if (!n) { bad++; continue; }
      const k = qKey(n);
      if (have.has(k)) { keyMap.set(r.key, have.get(k)); reused++; continue; }
      const id = localMode || !col ? "l" + Math.random().toString(36).slice(2) : newId();
      const doc = { subject: curSubject, ...(await persistQuestion(stripScope(n))), common: false, school: teacherKey(), schoolName: mySchoolName(), by: auth.id || "", byName: auth.name || "", createdAt: now + i };
      ops.push({ id, doc }); keyMap.set(r.key, id); have.set(k, id); added++;
    }
    if (localMode || !col) { ops.forEach((o) => bank.push({ id: o.id, ...o.doc })); saveLocal(); refreshAll(); }
    else for (let i = 0; i < ops.length; i += 200) await writeMany(ops.slice(i, i + 200).map((o) => ({ path: "questions/" + o.id, op: "set", data: o.doc })));
    let made = 0, skipped = 0, opened = 0;
    if (db && !localMode) {
      for (let i = 0; i < j.exams.length; i++) {
        const e = j.exams[i], title = String(e.title || "").trim().slice(0, 120);
        const qids = (e.qkeys || []).map((k) => keyMap.get(k)).filter(Boolean);
        if (!title || !qids.length) continue;
        if (exams.some((x) => x.title === title && x.by === auth.id)) { skipped++; continue; }
        const cl = (Array.isArray(e.classes) ? e.classes : []).map((c) => String(c).trim().slice(0, 40)).filter(Boolean).slice(0, 30);
        const doc = { title, kind: PACK_KIND[e.kind] || "ck1", subject: e.subject || curSubject, cls: cl.join(", "), classes: cl, proctor: true, proctorMax: 0, proctorFull: false,
          school: teacherKey(), schoolName: mySchoolName(), duration: Math.min(240, Math.max(1, Math.round(+e.duration || 90))), maxAttempts: [0, 1, 2, 3, 5].includes(+e.maxAttempts) ? +e.maxAttempts : 1, openAt: null, closeAt: null,
          scoring: "2025", review: "full", essayMode: "teacher", shuffle: true, showRank: true, qids, open: !!e.open && cl.length > 0, by: auth.id, byName: auth.name, createdAt: now + i, updatedAt: now + i, paidQ: [] };
        await db.collection("exams").add(doc); made++; if (doc.open) opened++;
      }
    }
    const msg = `Đã thêm ${added} câu vào ngân hàng` + (reused ? ` (${reused} câu đã có sẵn, dùng lại)` : "") + (bad ? `, ${bad} câu lỗi bị bỏ qua` : "") + `; tạo ${made} đề kiểm tra` + (opened ? ` (${opened} đề đã mở cho lớp)` : "") + (skipped ? ` (${skipped} đề trùng tên đã có, bỏ qua)` : "") + (made > opened ? ". Vào mục Đề kiểm tra để giao lớp và mở các đề nháp." : ".");
    setFileStatus(esc(msg), "good"); toast(`Đã nhập gói đề: ${added + reused} câu, ${made} đề`);
    btn.textContent = "Đã nhập xong";
  } catch (e) {
    setFileStatus("Không nhập được gói đề: " + esc(permErr(e) ? "bạn không có quyền ghi dữ liệu." : e?.message || e?.code || "lỗi"), "bad");
    btn.disabled = false; btn.textContent = old;
  }
}
const drop = $("drop");
$("fileInput")''')

rep('''.rich { white-space: pre-wrap; }''', '''.rich { white-space: pre-wrap; }
.pack-list { margin: 8px 0 12px; padding-left: 20px; line-height: 1.7; }''')
open(P, "w", encoding="utf-8").write(s); print("pack ok")
