# v106: giáo viên lọc đề kiểm tra theo lớp
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "exClsFOk" in s: sys.exit("clsf: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("clsf: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)
rep('''<button type="button" data-f="dk" aria-checked="false">Định kỳ</button></div>
        </div>''', '''<button type="button" data-f="dk" aria-checked="false">Định kỳ</button></div>
          <label class="ex-clsf" id="exClsFWrap" hidden><span>Lớp</span><select id="exClsF" aria-label="Lọc đề theo lớp"></select></label>
        </div>
        <p class="hint" id="exClsFHint" hidden style="margin:-4px 0 10px"></p>''')
rep('''.seg { display: inline-flex;''', '''.ex-clsf { display: inline-flex; align-items: center; gap: 8px; font-weight: 600; }
.ex-clsf select { min-width: 170px; padding: 7px 10px; border-radius: 10px; border: 1px solid var(--line); background: var(--paper); color: inherit; font: inherit; }
.seg { display: inline-flex;''')
rep('''function exRenderList() {''', '''/* Lọc đề theo lớp (giáo viên): "6A" gồm đề giao cho 6A, cho cả khối 6 và đề giao mọi lớp; "6" gồm mọi đề có lớp thuộc khối 6 */
let exClsF = (() => { try { return localStorage.getItem("gq_exClsF") || ""; } catch (er) { return ""; } })();
function exClsFOk(e, v) {
  if (!v) return true;
  const cs = exClassesOf(e); if (!cs.length) return true;
  const g = exGradeOf(v);
  if (g) return cs.some((c) => exGradeOf(c) === g || exClsMatch(g, c));
  return cs.some((c) => exClsMatch(c, v));
}
function exClsFFill() {
  const wrap = $("exClsFWrap"), sel = $("exClsF"), hint = $("exClsFHint"); if (!wrap || !sel) return;
  const on = isTeacher() && !!auth.id; wrap.hidden = !on; if (!on) { hint.hidden = true; return; }
  const raw = [];
  try { for (const p of profilesAll.concat(accountsAll || [])) if (p && p.cls) raw.push(String(p.cls).trim().replace(/^lớp\\s*/i, "")); } catch (er) {}
  for (const e of exams) for (const c of exClassesOf(e)) raw.push(String(c).trim().replace(/^lớp\\s*/i, ""));
  if (exClsF) raw.push(exClsF);
  const cls = [], grades = new Set();
  for (const c of raw) { const k = exClsKey(c); if (!k) continue; const g = exGradeOf(c) || (k.match(/^(6|7|8|9|10|11|12)(?!\\d)/) || [])[1]; if (g) grades.add(g); if (!exGradeOf(c) && !cls.some((x) => exClsKey(x) === k)) cls.push(c); }
  cls.sort((a, b) => a.localeCompare(b, "vi", { numeric: true }));
  const gl = [...grades].sort((a, b) => a - b);
  sel.innerHTML = `<option value="">Tất cả các lớp</option>` + (gl.length ? `<optgroup label="Theo khối">${gl.map((g) => `<option value="${g}">Khối ${g} (mọi lớp ${g})</option>`).join("")}</optgroup>` : "")
    + (cls.length ? `<optgroup label="Theo lớp">${cls.map((c) => `<option value="${esc(c)}">Lớp ${esc(c)}</option>`).join("")}</optgroup>` : "");
  const opt = [...sel.options].find((o) => o.value && exClsKey(o.value) === exClsKey(exClsF));
  sel.value = opt ? opt.value : ""; if (!opt) exClsF = "";
}
function exRenderList() {''')
rep('''  if (exFilter !== "all") list = list.filter((e) => exFilter === "tx" ? exIsTx(e) : !exIsTx(e));
  if (!list.length) {''', '''  if (exFilter !== "all") list = list.filter((e) => exFilter === "tx" ? exIsTx(e) : !exIsTx(e));
  exClsFFill();
  const fh = $("exClsFHint");
  if (isTeacher() && exClsF) {
    list = list.filter((e) => exClsFOk(e, exClsF));
    const g = exGradeOf(exClsF);
    const kg = g || (exClsKey(exClsF).match(/^(6|7|8|9|10|11|12)(?!\\d)/) || [])[1] || "";
    fh.hidden = false; fh.textContent = g ? `${list.length} đề giao cho các lớp khối ${g} (tính cả đề giao cho mọi lớp).` : `${list.length} đề học sinh lớp ${exClsF} làm được (gồm đề giao riêng cho lớp${kg ? ", cho cả khối " + kg : ""} và cho mọi lớp).`;
    if (!list.length) { box.innerHTML = `<div class="empty"><b>Chưa có đề nào cho ${g ? "khối " + g : "lớp " + esc(exClsF)}</b>Chọn “Tất cả các lớp” để xem mọi đề, hoặc bấm “Tạo đề kiểm tra”.</div>`; return; }
  } else if (fh) fh.hidden = true;
  if (!list.length) {''')
rep('''document.querySelectorAll("#exTabs button").forEach((b) => b.addEventListener("click", () => {''', '''$("exClsF").addEventListener("change", () => { exClsF = $("exClsF").value; try { localStorage.setItem("gq_exClsF", exClsF); } catch (er) {} exRenderList(); });
document.querySelectorAll("#exTabs button").forEach((b) => b.addEventListener("click", () => {''')
open(P, "w", encoding="utf-8").write(s); print("clsf ok")
