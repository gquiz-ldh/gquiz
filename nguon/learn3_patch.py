# v94: Sổ tay kiến thức theo từng môn (KT_ALL[môn][lớp]); chỉ thấy sổ tay của môn đang chọn.
# Bài GV soạn (ktx) gắn với môn (trường subj; bài cũ không có subj = Toán). Chạy sau learn2_patch.py
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "function ktGrades()" in s: sys.exit("learn3: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("learn3: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

rep('function ktGradeDefault() { const sg = studentGrade(); if (sg && KT_TOAN[sg]) return sg; try { const v = localStorage.getItem("gquiz-kt-g"); if (v && KT_TOAN[v]) return v; } catch (e) {} return "9"; }',
r'''/* Khối lớp của từng môn (THCS 6–9, THPT 10–12) */
const KT_RANGE = { "Khoa học tự nhiên": [6, 9], "Lịch sử và Địa lí": [6, 9], "Vật lí": [10, 12], "Hoá học": [10, 12], "Sinh học": [10, 12], "Lịch sử": [10, 12], "Địa lí": [10, 12] };
const KT_SKIP = new Set(["Tiếng Việt", "Khoa học", "Tự nhiên và Xã hội"]);
const KTS = () => (typeof KT_ALL !== "undefined" && KT_ALL[curSubject]) || {};
const ktSubjOf = (d) => String((d && d.subj) || "Toán");
/** Các lớp hiện nút: GV thấy mọi lớp của môn; HS chỉ thấy lớp đã có nội dung. */
function ktGrades(all) {
  if (KT_SKIP.has(curSubject)) return [];
  const [a, b] = KT_RANGE[curSubject] || [6, 12], out = [];
  for (let g = a; g <= b; g++) { const k = String(g); if (all || (KTS()[k] || []).length || ktxMine().some((d) => String(d.g) === k && !d.hide)) out.push(k); }
  return out;
}
function ktGradeDefault(list) { const sg = studentGrade(); if (sg && list.includes(String(sg))) return String(sg); try { const v = localStorage.getItem("gquiz-kt-g"); if (v && list.includes(v)) return v; } catch (e) {} return list.includes("9") ? "9" : list[0] || ""; }''')
rep('  return KTX.all.filter((d) => d && d.g && (!FB || !sk || !d.sk || d.sk === sk));',
    '  return KTX.all.filter((d) => d && d.g && ktSubjOf(d) === curSubject && (!FB || !sk || !d.sk || d.sk === sk));')
rep('  const chs = (KT_TOAN[g] || []).map((c, ci) => ({', '  const chs = (KTS()[g] || []).map((c, ci) => ({')
rep('''  $("ktNew").hidden = !T || curSubject !== "Toán"; $("ktTeachHint").hidden = $("ktNew").hidden;
  if (curSubject !== "Toán") { gb.innerHTML = ""; box.innerHTML = `<div class="empty"><b>Sổ tay hiện có sẵn cho môn Toán lớp 6–12</b>Chọn môn Toán ở nút “Môn” phía trên để xem sổ tay kiến thức.</div>`; return; }''',
r'''  ktxSubscribe();
  const grades = ktGrades(T);
  $("ktNew").hidden = !T || !grades.length; $("ktTeachHint").hidden = $("ktNew").hidden;
  if (!grades.length) { gb.innerHTML = ""; box.innerHTML = KT_SKIP.has(curSubject) ? `<div class="empty"><b>Sổ tay kiến thức dành cho lớp 6–12</b>Môn ${esc(curSubject)} thuộc cấp Tiểu học nên chưa có sổ tay. Chọn môn khác ở nút “Môn” phía trên.</div>` : `<div class="empty"><b>Sổ tay môn ${esc(curSubject)} đang được biên soạn</b>Mỗi ngày sổ tay được bổ sung thêm cho từng môn, từng lớp. Em hãy quay lại sau nhé!</div>`; return; }
  if (!grades.includes(LN.g)) LN.g = "";''')
rep('''  if (!LN.g) LN.g = ktGradeDefault();
  gb.innerHTML = Object.keys(KT_TOAN).map((g) =>''', '''  if (!LN.g) LN.g = ktGradeDefault(grades);
  gb.innerHTML = grades.map((g) =>''')
rep('''  const chs = KT_TOAN[g] || [], extra =''', '''  const chs = KTS()[g] || [], extra =''')
rep('''$("ktxG").innerHTML = Object.keys(KT_TOAN).map((g) => `<option value="${g}">Lớp ${g}</option>`).join("");''',
    '''const ktxGradeOpts = () => { $("ktxG").innerHTML = ktGrades(true).map((g) => `<option value="${g}">Lớp ${g}</option>`).join(""); };''')
rep('const ktOvId = (base) => "b-" + base.replace(/:/g, "-") + "-" + ktHash(ktSk() || "all");',
    'const ktOvId = (base) => "b-" + base.replace(/:/g, "-") + "-" + ktHash(ktSk() || "all") + (curSubject === "Toán" ? "" : "-" + ktHash(curSubject));')
rep('    const doc = { ...(E.doc || {}), ...r, img, g: String($("ktxG").value) };',
    '    const doc = { ...(E.doc || {}), ...r, img, g: String($("ktxG").value), subj: E.doc ? ktSubjOf(E.doc) : curSubject };')
rep('function ktDocFor(u, c) { return u.doc ? { ...u.doc } : { g: String(LN.g), ch: c.ci,',
    'function ktDocFor(u, c) { return u.doc ? { ...u.doc } : { subj: curSubject, g: String(LN.g), ch: c.ci,')
# trình soạn: danh sách lớp theo môn, tiêu đề ghi môn
rep('  const g = doc.g || LN.g || "9"; $("ktxG").value = g;', '  ktxGradeOpts(); const g = doc.g || LN.g || $("ktxG").value; $("ktxG").value = g;')
rep('''  $("ktxTitle").textContent = !u ? "Soạn bài mới" : E.base ? "Sửa bài trong sổ tay" : "Sửa bài của giáo viên";''',
    '''  $("ktxTitle").textContent = (!u ? "Soạn bài mới" : E.base ? "Sửa bài trong sổ tay" : "Sửa bài của giáo viên") + " · " + curSubject;''')
# đổi môn → vẽ lại sổ tay
rep('''  refreshAll(); renderRank(); updateLobby();
  toast("Đang học môn " + curSubject);''', '''  refreshAll(); renderRank(); updateLobby();
  try { LN.g = ""; if (!$("view-learn").hidden) lnRender(); } catch (e) {}
  toast("Đang học môn " + curSubject);''')
rep('  box.innerHTML = chs.length ? "" : `<div class="kt-empty">Không tìm thấy nội dung phù hợp trong sổ tay lớp ${esc(LN.g)}.</div>`;',
    '  box.innerHTML = chs.length ? "" : q ? `<div class="kt-empty">Không tìm thấy nội dung phù hợp trong sổ tay lớp ${esc(LN.g)}.</div>` : `<div class="kt-empty">Sổ tay môn ${esc(curSubject)} lớp ${esc(LN.g)} đang được biên soạn — mỗi ngày được bổ sung thêm.${T ? " Thầy cô có thể bấm “Soạn bài mới” để tự thêm bài cho học sinh." : ""}</div>`;')
rep('placeholder="Tìm trong sổ tay, ví dụ: Pythagore, đạo hàm…"', 'placeholder="Tìm trong sổ tay của môn đang chọn…"')
open(P, "w", encoding="utf-8").write(s); print("learn3 ok")
