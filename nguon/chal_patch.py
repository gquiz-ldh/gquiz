import sys, pathlib
SP = pathlib.Path(__file__).parent
F = SP / "math-quiz.html"
s = F.read_text()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < 1: sys.exit("NOT FOUND: " + old[:90])
    if count == 1 and n != 1: sys.exit(f"AMBIGUOUS ({n}): " + old[:90])
    s = s.replace(old, new)

CSS = r"""
.chal-box { margin-top: 28px; padding: 18px; border: 2px solid var(--line); border-radius: 20px; background: var(--card); }
.chal-box h3.chal-h { margin: 0 0 6px; } .chal-box h4 { margin: 18px 0 8px; }
.chal-list { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 8px; }
.chal-row { display: flex; align-items: center; justify-content: space-between; gap: 10px; padding: 10px 12px; border: 1.5px solid var(--line); border-radius: 14px; flex-wrap: wrap; }
.chal-row.inc { border-color: var(--accent); background: var(--accent-soft); }
.chal-st { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.chal-win { color: var(--good, #1a9b5b); } .chal-lose { color: var(--bad, #d64545); } .chal-draw { color: var(--accent); }
.chal-badges { gap: 10px; margin-top: 12px; flex-wrap: wrap; }
.chal-tag { margin-top: 6px; } .chip.bad { background: #ffe1e1; color: #c62828; }
.chal-res { margin-top: 14px; }
.chal-sw { gap: 6px; font-weight: 600; }
.chal-tab { width: 100%; border-collapse: collapse; font-size: 14px; } .chal-tab th, .chal-tab td { padding: 6px 8px; border-bottom: 1px solid var(--line); text-align: left; } .chal-tab td.chal-low { color: #c62828; font-weight: 700; }
.chal-badge { margin-left: 6px; font-size: 12px; padding: 1px 7px; border-radius: 999px; background: #ff5a5a; color: #fff; font-weight: 800; }
.bt-edit { gap: 10px; align-items: flex-end; flex-wrap: wrap; padding: 12px 14px; border: 1.5px dashed var(--line); border-radius: 14px; }
.bt-edit .field { margin: 0; min-width: 130px; }
"""
rep(".fun-head { display: flex;", CSS.strip() + "\n.fun-head { display: flex;")

# khung thách đấu trong tab Luyện nhanh (nằm trong playSetup nên ẩn khi đang chơi)
rep('''          Vào <a href="#ai">Thêm bằng Claude</a> để tạo câu hỏi, hoặc <a href="#import">Nhập từ tệp</a> PDF, Word, Excel.
        </div>
      </div>''', '''          Vào <a href="#ai">Thêm bằng Claude</a> để tạo câu hỏi, hoặc <a href="#import">Nhập từ tệp</a> PDF, Word, Excel.
        </div>
        <div id="chalBox" class="chal-box" hidden></div>
      </div>''')
rep('<button class="tab" role="tab" id="tab-play" data-view="play" aria-selected="false">Luyện nhanh</button>',
    '<button class="tab" role="tab" id="tab-play" data-view="play" aria-selected="false">Luyện nhanh<span class="chal-badge" id="chalBadge" hidden></span></button>')

# trận thách đấu dùng lại màn chơi Luyện nhanh
rep('''function renderQ() {
  const it = game.items[game.i], q = it.q;''', '''function renderQ() {
  const it = game.items[game.i], q = it.q; it.t0 = performance.now();''')
rep('''function answer(ok, info) {
  const it = game.items[game.i], q = it.q;''', '''function answer(ok, info) {
  const it = game.items[game.i], q = it.q; it.ms = Math.round(performance.now() - (it.t0 || performance.now()));''')
rep('''  if (n >= 4) tokEarn(Math.min(20, Math.floor(s / 2)), "Luyện nhanh");''', '''  $("againBtn").textContent = "Chơi lại";
  if (n >= 4 && !game.chal) tokEarn(Math.min(20, Math.floor(s / 2)), "Luyện nhanh");''')
rep('''  game.done = true;
}
$("startBtn").addEventListener("click", startGame);''', '''  game.done = true;
  if (game.chal) chFinish();
}
$("startBtn").addEventListener("click", startGame);''')
rep('''$("quitBtn").addEventListener("click", () => { clearInterval(tick);''', '''$("quitBtn").addEventListener("click", () => { if (chQuit()) return; clearInterval(tick);''')
rep('''$("againBtn").addEventListener("click", startGame);''', '''$("againBtn").addEventListener("click", () => { if (game && game.chal) { chBack(); return; } startGame(); });''')
rep('''$("setupBtn").addEventListener("click", () => { $("playDone").hidden = true; $("playSetup").hidden = false; });''', '''$("setupBtn").addEventListener("click", () => { if (game && game.chal) { chBack(); return; } $("playDone").hidden = true; $("playSetup").hidden = false; });''')
rep('''  updatePool();
  renderBank();
  try { updateLobby(); } catch (e) {}''', '''  updatePool();
  renderBank();
  try { updateLobby(); } catch (e) {}
  try { chRender(); } catch (e) {}''')

# ---- Ngân hàng: sửa lớp, mức độ cho cả một chủ đề ----
rep('''      <div class="qlist" id="bankList"></div>''', '''      <div class="row section-gap bt-edit" id="bTopicEdit" hidden></div>
      <div class="qlist" id="bankList"></div>''')
rep('''  const todo = list.filter((q) => !other.has(qKey(q)));
  const bulk = $("bBulk");''', '''  const todo = list.filter((q) => !other.has(qKey(q)));
  try { bTopicEditRender(common ? [] : list, t); } catch (e) {}
  const bulk = $("bBulk");''')
BT = r'''
/* sửa lớp, mức độ cho mọi câu của một chủ đề (đang hiển thị theo bộ lọc) */
const bCanEdit = (q) => !q.common && (amAdmin() || q.by === auth.id || !q.school || q.school === teacherKey());
function bTopicEditRender(list, topic) {
  const box = $("bTopicEdit"); if (!box) return;
  const qs = topic ? list.filter(bCanEdit) : [];
  if (!isTeacher() || !topic || !qs.length) { box.hidden = true; box.innerHTML = ""; return; }
  const keepG = $("btG") ? $("btG").value : "", keepL = $("btL") ? $("btL").value : "";
  const gs = [...new Set(qs.map((q) => q.grade || "—"))], ls = [...new Set(qs.map((q) => q.level || "—"))];
  box.hidden = false;
  box.innerHTML = `<div style="flex:1 1 220px"><b>Sửa cả chủ đề «${esc(topic)}»</b><div class="hint">${qs.length} câu đang hiển thị · lớp hiện tại: ${gs.map((g) => g === "—" ? "chưa đặt" : g).map(esc).join(", ")} · mức độ: ${ls.map((l) => l === "—" ? "chưa đặt" : l).map(esc).join(", ")}</div></div>`
    + `<div class="field"><label class="label" for="btG">Đổi lớp thành</label><select id="btG"><option value="">Giữ nguyên</option>${GRADES.map((g) => `<option value="${g}">Lớp ${g}</option>`).join("")}</select></div>`
    + `<div class="field"><label class="label" for="btL">Đổi mức độ thành</label><select id="btL"><option value="">Giữ nguyên</option><option>Dễ</option><option>Trung bình</option><option>Khó</option></select></div>`
    + `<button class="btn small primary" id="btApply">Áp dụng</button>`;
  if (keepG) $("btG").value = keepG; if (keepL) $("btL").value = keepL;
  $("btApply").onclick = async () => {
    const g = $("btG").value, l = $("btL").value;
    if (!g && !l) return toast("Chọn lớp hoặc mức độ mới trước đã.");
    const patch = {}; if (g) patch.grade = g; if (l) patch.level = l;
    const todo = qs.filter((q) => (g && q.grade !== g) || (l && q.level !== l));
    if (!todo.length) return toast("Các câu này đã đúng lớp và mức độ đó rồi.");
    const what = [g ? "lớp " + g : "", l ? "mức độ " + l : ""].filter(Boolean).join(" và ");
    if (!(await askConfirm(`Đổi ${todo.length} câu của chủ đề «${topic}» sang ${what}?`, "Đổi"))) return;
    const b = $("btApply"); b.disabled = true; b.innerHTML = `<span class="spin"></span> Đang lưu…`;
    try {
      patch.updatedAt = Date.now();
      for (let i = 0; i < todo.length; i += 400) await patchQuestions(todo.slice(i, i + 400), patch);
      todo.forEach((q) => { const x = bank.find((y) => y.id === q.id); if (x) Object.assign(x, patch); });
      toast(`Đã đổi ${todo.length} câu sang ${what}`);
      if ($("btG")) $("btG").value = ""; if ($("btL")) $("btL").value = "";
    } catch (e) { toast(permErr(e) ? "Có câu không thuộc ngân hàng của bạn nên không sửa được." : "Chưa lưu được, thử lại sau nhé."); }
    finally { refreshAll(); }
  };
}
'''
JS = (SP / "chal_mod.js").read_text()
rep("function enterApp() {\n", JS + BT + "\nfunction enterApp() {\n")
rep("applyRole(); authShow(null); tokInit();", "applyRole(); authShow(null); tokInit(); try { chInit(); } catch (e) {}")
rep("tok: { TK: () => TK,", "chal: { CH: () => CH, render: () => chRender(), cmp: (d) => chCmp(d) }, tok: { TK: () => TK,")
F.write_text(s)
print("chal ok", len(s))
