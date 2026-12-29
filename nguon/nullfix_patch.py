# v103: đề nhập từ gói lưu openAt/closeAt = null → luật Firestore từ chối tạo bài làm. Sửa thành 0 và tự sửa đề cũ.
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "exFixNullTimes" in s: sys.exit("nullfix: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("nullfix: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)
rep("openAt: null, closeAt: null,", "openAt: 0, closeAt: 0,")
rep('''function exAttMerge() {''', '''/* đề cũ (nhập từ gói trước v103) có openAt/closeAt = null: luật Firestore không cho học sinh bắt đầu → giáo viên tự sửa về 0 */
const exNullFixed = new Set();
function exFixNullTimes() {
  if (!db || !auth.id || typeof isTeacher !== "function" || !isTeacher()) return;
  for (const e of exams) {
    if (exNullFixed.has(e.id) || (e.by && e.by !== auth.id && !amAdmin())) continue;
    const bad = {}; for (const k of ["openAt", "closeAt"]) if (k in e && typeof e[k] !== "number") bad[k] = 0;
    if (!Object.keys(bad).length) continue;
    exNullFixed.add(e.id); db.doc("exams/" + e.id).update(bad).catch(() => exNullFixed.delete(e.id));
  }
}
function exAttMerge() {''')
rep('''function exRender() {
  try { exAttSub(); } catch (er) {}''', '''function exRender() {
  try { exAttSub(); } catch (er) {}
  try { exFixNullTimes(); } catch (er) {}''')
# học sinh gặp đề lỗi: báo rõ thay vì "đề đã đóng"
rep('''  if (exStatus(e) !== "open") { toast("Đề chưa mở hoặc đã đóng"); return; }''', '''  if (exStatus(e) !== "open") { toast("Đề chưa mở hoặc đã đóng"); return; }
  if (["openAt", "closeAt"].some((k) => k in e && typeof e[k] !== "number")) { toast("Đề này cần thầy cô mở GQUIZ bằng tài khoản giáo viên một lần để cập nhật. Em thử lại sau ít phút."); return; }''')
open(P, "w", encoding="utf-8").write(s); print("nullfix ok")
