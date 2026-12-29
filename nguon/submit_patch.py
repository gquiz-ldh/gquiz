# v102: sửa lỗi không nộp được / không vào được bài kiểm tra
# - Học sinh chỉ theo dõi bài làm của chính mình (trước đây theo dõi bài làm của mọi người, kể cả ảnh,
#   làm cạn hạn mức đọc miễn phí của Firebase và làm máy chậm). Xếp hạng tải một lần khi mở.
# - Tự lưu bài thưa hơn (20 giây/lần, lưu ngay khi rời màn hình) để giảm số lần ghi.
# - Bắt đầu làm bài: chờ tải đủ câu hỏi và danh sách bài của mình; không trùng mã lượt làm.
# - Nộp bài: thử lại có giãn cách, báo lỗi rõ ràng, nhận biết bài đã được nộp từ trước.
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "exAttMineReady" in s: sys.exit("submit: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("submit: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

# 1) ensureQs: các lần gọi đồng thời chờ cùng một lượt tải
rep('''async function ensureQs(ids) {
  if (!col || localMode) return;
  const have = new Set(bank.map((q) => q.id)), miss = [...new Set(ids)].filter((id) => id && !have.has(id) && !qExtra.has(id));
  if (!miss.length) return;''', '''const qLoading = new Map();
async function ensureQs(ids) {
  if (!col || localMode) return;
  const have = new Set(bank.map((q) => q.id)), want = [...new Set(ids)].filter((id) => id && !have.has(id));
  const wait = want.filter((id) => qLoading.has(id)).map((id) => qLoading.get(id));
  const miss = want.filter((id) => !qExtra.has(id) && !qLoading.has(id));
  if (!miss.length) { if (wait.length) await Promise.all(wait); return; }
  let done; const pr = new Promise((r) => { done = r; }); miss.forEach((id) => qLoading.set(id, pr));
  try { await ensureQsLoad(miss); } finally { miss.forEach((id) => qLoading.delete(id)); done(); }
  if (wait.length) await Promise.all(wait);
}
async function ensureQsLoad(miss) {''')

# 2) chỉ theo dõi bài làm của mình (giáo viên: tất cả)
rep('''  db.collection("attempts").onSnapshot((s) => { attempts = s.docs.map((d) => ({ id: d.id, ...d.data() })).filter((a) => a && a.examId && a.uid); exFinalizeMine(); exRegrade(); exRender(); }, () => {});''',
'''  exAttSub();''')
rep('''const exFinalized = new Set();''', '''/* Bài làm: học sinh chỉ theo dõi bài của mình; giáo viên theo dõi tất cả. Bài của bạn khác (để xếp hạng) tải một lần khi cần. */
let exAttMine = [], exAttAll = null, exAttMineReady = false, exAttAllUnsub = null, exAttMineUnsub = null, exAttMineUid = "";
const exOthers = new Map();
function exAttMerge() {
  const src = exAttAll || exAttMine, ids = new Set(src.map((a) => a.id)), extra = [];
  if (!exAttAll) for (const [, v] of exOthers) for (const a of v.list) if (!ids.has(a.id)) { ids.add(a.id); extra.push(a); }
  attempts = src.concat(extra);
}
function exAttSub() {
  if (!db || !auth.id) return;
  if (exAttMineUid !== auth.id) {
    if (exAttMineUnsub) try { exAttMineUnsub(); } catch (er) {}
    exAttMineUid = auth.id; exAttMineReady = false; exAttMine = []; exOthers.clear();
    const me = auth.id;
    exAttMineUnsub = db.collection("attempts").where("uid", "==", auth.id).onSnapshot((s) => { if (exAttMineUid !== me) return; exAttMine = s.docs.map((d) => ({ id: d.id, ...d.data() })).filter((a) => a && a.examId && a.uid); exAttMineReady = true; exAttMerge(); exFinalizeMine(); exRegrade(); exRender(); }, () => { exAttMineReady = true; });
  }
  const tch = typeof isTeacher === "function" && isTeacher();
  if (exAttAllUnsub && !tch) { try { exAttAllUnsub(); } catch (er) {} exAttAllUnsub = null; exAttAll = null; exAttMerge(); }
  if (!exAttAllUnsub && tch) {
    exAttAllUnsub = db.collection("attempts").onSnapshot((s) => { exAttAll = s.docs.map((d) => ({ id: d.id, ...d.data() })).filter((a) => a && a.examId && a.uid); exAttMerge(); exFinalizeMine(); exRegrade(); exRender(); }, () => {});
  }
}
async function exLoadOthers(e, force) {
  if (!db || exAttAll || !e || e.showRank === false) return false;
  const c = exOthers.get(e.id); if (!force && c && Date.now() - c.at < 60000) return false;
  try { const s = await db.collection("attempts").where("examId", "==", e.id).get(); exOthers.set(e.id, { at: Date.now(), list: s.docs.map((d) => ({ id: d.id, ...d.data() })).filter((a) => a && a.uid && a.status === "done") }); exAttMerge(); return true; }
  catch (er) { return false; }
}
const exFinalized = new Set();''')
# giáo viên: khi biết là giáo viên thì đăng ký theo dõi tất cả
rep('''function exRender() {
  try { exRegrade(); } catch (er) {}''', '''function exRender() {
  try { exAttSub(); } catch (er) {}
  try { exRegrade(); } catch (er) {}''')
# xếp hạng của học sinh: tải khi mở
rep('''function exOpenDetail(id) { exDetailId = id; exDetailCls = ""; exShowPane("detail"); location.hash = "exam"; show("exam"); exRenderDetail(); }''',
'''function exOpenDetail(id) { exDetailId = id; exDetailCls = ""; exShowPane("detail"); location.hash = "exam"; show("exam"); exRenderDetail(); const e = exams.find((x) => x.id === id); exLoadOthers(e).then((ch) => { if (ch && exMode === "detail" && exDetailId === id) exRenderDetail(); }); }''')

# 3) bắt đầu làm bài
rep('''async function exStart(e, preview = false) {
  const qids = (e.qids || []).filter((id) => bank.some((q) => q.id === id));''', '''async function exStart(e, preview = false) {
  if (exStarting) return;
  if ((e.qids || []).some((id) => !bank.some((q) => q.id === id))) {
    exStarting = true; toast("Đang tải đề…");
    try { await ensureQs(e.qids || []); } catch (er) {} finally { exStarting = false; }
    if ((e.qids || []).some((id) => !bank.some((q) => q.id === id))) { try { await ensureQs(e.qids || []); } catch (er) {} }
    if (!preview && (e.qids || []).some((id) => !bank.some((q) => q.id === id))) { toast("Chưa tải được đủ câu hỏi của đề. Kiểm tra mạng rồi bấm Làm bài lại."); return; }
  }
  if (!preview && !exAttMineReady && db && auth.kind !== "offline") { for (let i = 0; i < 40 && !exAttMineReady; i++) await new Promise((r) => setTimeout(r, 250)); }
  const qids = (e.qids || []).filter((id) => bank.some((q) => q.id === id));''')
rep('''  const id = e.id + "__" + exUidPart(auth.id) + "__" + n, att = { ...base, n };
  try { await db.doc("attempts/" + id).set(att); }
  catch (er) { toast(permErr(er) ? "Không bắt đầu được: đề đã đóng hoặc bạn đã hết lượt." : "Không bắt đầu được, kiểm tra mạng rồi thử lại."); return; }''',
'''  let id = e.id + "__" + exUidPart(auth.id) + "__" + n, att = { ...base, n };
  exStarting = true;
  try {
    for (let k = 0; ; k++) {
      try { await db.doc("attempts/" + id).set(att); break; }
      catch (er) {
        /* mã lượt làm đã có (danh sách bài chưa kịp tải) → thử lượt tiếp theo */
        let ex = null; try { ex = await db.doc("attempts/" + id).get(); } catch (e2) {}
        if (ex && ex.exists && k < 5) {
          const d = { id, ...ex.data() }; if (!exAttMine.some((x) => x.id === id)) { exAttMine.push(d); exAttMerge(); }
          if (d.status === "doing") { exReqFull(e); exRun(e, exView(e, d)); return; }
          n++; if (max && n > max) { toast("Bạn đã hết lượt làm bài này"); exRender(); return; }
          id = e.id + "__" + exUidPart(auth.id) + "__" + n; att = { ...base, n }; continue;
        }
        toast(exNetMsg(er, "Không bắt đầu được")); return;
      }
    }
  } finally { exStarting = false; }''')
rep('''const exUidPart = (id) => String(id || "").replace(/[^A-Za-z0-9_-]/g, "-");''',
'''const exUidPart = (id) => String(id || "").replace(/[^A-Za-z0-9_-]/g, "-");
let exStarting = false;
function exNetMsg(er, what) {
  const c = String(er?.code || "");
  if (/resource-exhausted/.test(c)) return what + ": máy chủ GQUIZ đã hết hạn mức miễn phí trong hôm nay. Báo thầy cô; bài làm vẫn được giữ trên máy em.";
  if (permErr(er)) return what + ": đề đã đóng, đã hết giờ hoặc em đã hết lượt.";
  if (/unavailable|deadline|network/.test(c) || !navigator.onLine) return what + ": mất kết nối mạng. GQUIZ sẽ tự thử lại.";
  return what + " (" + (c || er?.message || "lỗi") + "). GQUIZ sẽ tự thử lại.";
}''')

# 4) tự lưu thưa hơn: tối đa 20 giây/lần, lưu ngay khi ẩn trang
rep('''    clearTimeout(ctx.saveT); ctx.saveT = setTimeout(() => db.doc("attempts/" + att.id).update({ answers: ctx.answers, savedAt: Date.now() }).catch(() => {}), 1200);
  };''', '''    ctx.dirty = true; if (!ctx.saveT) ctx.saveT = setTimeout(ctx.flush, Math.max(3000, 20000 - (Date.now() - (ctx.lastSave || 0))));
  };
  ctx.flush = () => { clearTimeout(ctx.saveT); ctx.saveT = null; if (att.preview || ctx.done || !ctx.dirty) return; ctx.dirty = false; ctx.lastSave = Date.now(); db.doc("attempts/" + att.id).update({ answers: ctx.answers, savedAt: Date.now() }).catch(() => { ctx.dirty = true; }); };
  if (!exFlushHooked) { exFlushHooked = true; const fl = () => { try { if (exRunCtx && exRunCtx.flush && document.visibilityState === "hidden") exRunCtx.flush(); } catch (er) {} }; document.addEventListener("visibilitychange", fl); window.addEventListener("pagehide", () => { try { exRunCtx?.flush?.(); } catch (er) {} }); }''')
rep('''let exStarting = false;''', '''let exStarting = false, exFlushHooked = false;''')

# 5) nộp bài: thử lại giãn cách, nhận biết bài đã nộp
rep('''    try { await db.doc("attempts/" + c.att.id).update(fin); }
    catch (er) { c.done = false; toast("Chưa nộp được bài. Kiểm tra mạng, trang sẽ tự thử lại."); setTimeout(() => exSubmit(auto, reason), 5000); return; }''',
'''    try { localStorage.setItem("gquiz-exam-" + c.att.id, JSON.stringify(c.answers)); } catch (er) {}
    exSubBusy(true);
    try { await db.doc("attempts/" + c.att.id).update(fin); }
    catch (er) {
      /* bài có thể đã được nộp (máy khác, hoặc tự nộp khi hết giờ) */
      let cur = null; try { cur = await db.doc("attempts/" + c.att.id).get({ source: "server" }); } catch (e2) {}
      if (cur && cur.exists && cur.data().status === "done") { Object.assign(fin, cur.data()); }
      else {
        c.done = false; c.subTry = (c.subTry || 0) + 1; exSubBusy(false, c.subTry);
        const wait = Math.min(30000, 3000 * c.subTry);
        if (c.subTry === 1 || c.subTry % 3 === 0) toast(exNetMsg(er, "Chưa nộp được bài"));
        clearTimeout(c.subT); c.subT = setTimeout(() => { if (exRunCtx === c && !c.done) exSubmit(auto, reason); }, wait); return;
      }
    }
    exSubBusy(false);''')
rep('''async function exSubmit(auto, reason) {
  const c = exRunCtx; if (!c || c.done) return;
  c.done = true; clearTimeout(c.saveT);''', '''function exSubBusy(on, tries) {
  document.querySelectorAll("#exRun .ex-runbar .btn.primary, #exRun .ex-sub2").forEach((b) => { b.disabled = !!on; if (on) b.textContent = "Đang nộp…"; else if (tries) b.textContent = "Nộp lại"; });
  let n = document.getElementById("exSubNote");
  if (tries && !on) { if (!n) { n = document.createElement("div"); n.id = "exSubNote"; n.className = "ex-subnote"; document.querySelector("#exRun .ex-runbar")?.after(n); } if (n) n.textContent = `Chưa nộp được (lần thử ${tries}). Bài làm vẫn được giữ trên máy, GQUIZ đang tự thử lại. Không tải lại trang.`; }
  else if (n && !tries) n.remove();
}
async function exSubmit(auto, reason) {
  const c = exRunCtx; if (!c || c.done) return;
  c.done = true; clearTimeout(c.saveT); clearTimeout(c.subT);''')
rep('''  const sub2 = document.createElement("button"); sub2.className = "btn primary"; sub2.textContent = "Nộp bài";''',
'''  const sub2 = document.createElement("button"); sub2.className = "btn primary ex-sub2"; sub2.textContent = "Nộp bài";''')
rep('''.ex-qstats { display: grid; gap: 6px; }''', '''.ex-subnote { margin: 8px 0; padding: 8px 12px; border-radius: 10px; background: #fff3e0; color: #b45309; font-weight: 700; font-size: 13px; }
.ex-qstats { display: grid; gap: 6px; }''')
open(P, "w", encoding="utf-8").write(s); print("submit ok")
