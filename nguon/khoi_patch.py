# v99: lớp "8" (hoặc "Khối 8") trong đề kiểm tra = tất cả các lớp 8
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "exClsMatch" in s: sys.exit("khoi: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("khoi: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)
rep('''const exClsKey = (c) => String(c || "").toLowerCase().replace(/\\s+/g, "").replace(/^lớp/, "");''',
'''const exClsKey = (c) => String(c || "").toLowerCase().replace(/\\s+/g, "").replace(/^(lớp|khối)/, "");
/* "8" hoặc "Khối 8" = cả khối: khớp mọi lớp 8 (8, 8A, 8C8…), không khớp 18 hay 80 */
const exGradeOf = (c) => { const m = exClsKey(c).match(/^(6|7|8|9|10|11|12)$/); return m ? m[1] : ""; };
function exClsMatch(want, cls) {
  const w = exClsKey(want), k = exClsKey(cls); if (!w || !k) return false; if (w === k) return true;
  const g = exGradeOf(want); return !!g && k.startsWith(g) && !/\\d/.test(k.charAt(g.length));
}
const exClsName = (c) => exGradeOf(c) ? "Tất cả lớp " + exGradeOf(c) : "Lớp " + String(c).trim().replace(/^lớp\\s*/i, "");''')
rep('''const exClsLabel = (e) => { const c = exClassesOf(e); return c.length ? "Lớp " + c.join(", ") : "Mọi lớp"; };''',
'''const exClsLabel = (e) => { const c = exClassesOf(e); if (!c.length) return "Mọi lớp"; const t = c.map((x) => exGradeOf(x) ? "tất cả lớp " + exGradeOf(x) : x).join(", "); return /^tất cả/.test(t) ? t.charAt(0).toUpperCase() + t.slice(1) : "Lớp " + t; };''')
rep('''aria-pressed="${sel.has(exClsKey(c))}">${sel.has(exClsKey(c)) ? "✓ " : ""}Lớp ${esc(c)}</button>`''',
'''aria-pressed="${sel.has(exClsKey(c))}">${sel.has(exClsKey(c)) ? "✓ " : ""}${esc(exClsName(c))}</button>`''')
rep('''`Giao cho ${exClsSel.length} lớp: ${exClsSel.join(", ")}. Học sinh các lớp khác không thấy đề này.`''',
'''`Giao cho: ${exClsSel.map((c) => exGradeOf(c) ? "tất cả lớp " + exGradeOf(c) : c).join(", ")}. Học sinh các lớp khác không thấy đề này. Gõ số khối (ví dụ 8) để giao cho tất cả các lớp của khối đó.`''')
rep('''  return !want.length || want.some((c) => exClsKey(c) === mine);''', '''  return !want.length || want.some((c) => exClsMatch(c, mine));''')
rep('''if (cls && exClsKey(a.cls) !== exClsKey(cls)) continue;''', '''if (cls && !exClsMatch(cls, a.cls)) continue;''')
rep('''p.role !== "teacher" && exClsKey(p.cls) === exClsKey(c))''', '''p.role !== "teacher" && exClsMatch(c, p.cls))''')
rep('''const sc = all.filter((r) => exClsKey(r.cls) === exClsKey(c)).map''', '''const sc = all.filter((r) => exClsMatch(c, r.cls)).map''')
rep('''data-c="${esc(c)}">Lớp ${esc(c)}</button></td>''', '''data-c="${esc(c)}">${esc(exClsName(c))}</button></td>''')
rep('''` · lớp ${e.classes.join(", ")}`''', '''` · ${e.classes.map((c) => exGradeOf(c) ? "tất cả lớp " + exGradeOf(c) : "lớp " + c).join(", ")}`''')
rep('''  all.sort((a, b) => a.localeCompare(b, "vi", { numeric: true }));
  box.innerHTML = all.map((c) => `<button type="button" class="ex-cls-chip"''', '''  for (const c of all.slice()) { const g = (exClsKey(c).match(/^(6|7|8|9|10|11|12)(?!\\d)/) || [])[1]; if (g && !all.some((x) => exClsKey(x) === g)) all.push(g); }
  all.sort((a, b) => a.localeCompare(b, "vi", { numeric: true }));
  box.innerHTML = all.map((c) => `<button type="button" class="ex-cls-chip"''')
open(P, "w", encoding="utf-8").write(s); print("khoi ok")
