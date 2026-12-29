# v87: so khớp câu trả lời ngắn bỏ qua cách viết LaTeX/ký tự khác nhau nhưng hiển thị giống nhau
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
old = 'function normAns(s) { return String(s ?? "").replace(/\\$/g, "").replace(/\\\\[,;: ]/g, "")'
if s.count(old) != 1: sys.exit("ans_patch: normAns not found")
s = s.replace(old, 'function normAns(s) { return String(s ?? "").normalize("NFKC").replace(/[\\u200b-\\u200d\\u2060\\ufeff]/g, "").replace(/\\u037e/g, ";").replace(/\\\\(left|right|bigl|bigr|Bigl|Bigr|big|Big|displaystyle)(?![a-zA-Z])\\.?/g, "").replace(/\\\\([{}])/g, "$1").replace(/\\\\(dfrac|tfrac)/g, "\\\\frac").replace(/\\$/g, "").replace(/\\\\(?:[,;: !]|quad|qquad)/g, "")', 1)
old2 = '    if (normAns(c) === normAns(input)) return true;'
if s.count(old2) != 1: sys.exit("ans_patch: checkShort not found")
s = s.replace(old2, '    if (normAns(c) === normAns(input)) return true;\n    const nb = (x) => { const n = normAns(x); return n.includes("\\\\") ? n : n.replace(/[{}]/g, "").replace(/\\.$/, ""); };\n    if (nb(c) && nb(c) === nb(input)) return true;', 1)
# giáo viên mở app: chấm lại bài đã nộp của đề mình tạo nếu điểm lưu khác điểm tính lại (vd. sau khi sửa cách so khớp)
old3 = 'exFinalizeMine(); exRender(); }, () => {});'
if s.count(old3) != 1: sys.exit("ans_patch: attempts snapshot not found")
s = s.replace(old3, 'exFinalizeMine(); exRegrade(); exRender(); }, () => {});', 1)
old4 = 'const exFinalized = new Set();'
s = s.replace(old4, old4 + """
const exRegraded = new Map();
let exRegradeN = 0, exRegradeT = 0;
function exRegrade() {
  if (!db || !auth.id || typeof isTeacher !== "function" || !isTeacher() || !attempts.length || !exams.length) return;
  const have = new Set(bank.map((q) => q.id));
  for (const a of attempts) {
    if (a.status !== "done" || a.preview || typeof a.score !== "number") continue;
    const e = exams.find((x) => x.id === a.examId); if (!e) continue;
    const ids = (a.order && a.order.length ? a.order : e.qids) || [];
    if (!ids.length || !ids.every((id) => have.has(id))) continue; // chưa tải đủ câu hỏi → chưa chấm lại
    let g; try { g = exGrade(e, a); } catch (er) { continue; }
    if (g.total !== ids.length || Math.abs(g.score - a.score) < 1e-6) continue;
    const sig = g.score + "|" + a.score; if (exRegraded.get(a.id) === sig) continue; exRegraded.set(a.id, sig);
    db.doc("attempts/" + a.id).update({ score: g.score, points: g.points, maxPoints: g.maxPoints, correct: g.correct, total: g.total, pending: g.pending || 0, regradedAt: Date.now(), regradedFrom: a.score }).then(() => {
      exRegradeN++; clearTimeout(exRegradeT);
      exRegradeT = setTimeout(() => { toast("✅ Đã tự chấm lại " + exRegradeN + " bài thi bị chấm sai trước đây"); exRegradeN = 0; }, 1500);
    }, () => exRegraded.delete(a.id));
  }
}""", 1)

old5 = 'function exRender() {'
if s.count(old5) != 1: sys.exit("ans_patch: exRender not found")
s = s.replace(old5, 'function exRender() {\n  try { exRegrade(); } catch (er) {}', 1)

open(P, "w", encoding="utf-8").write(s); print("ans_patch ok")
