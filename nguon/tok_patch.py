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
/* ===== Token ===== */
.tok-pill { font-weight: 800; white-space: nowrap; }
.tok-pill b { font-variant-numeric: tabular-nums; }
.tok-card { max-width: 760px; }
.tok-tabs { display: flex; gap: 6px; flex-wrap: wrap; margin: 12px 0; }
.tok-tabs .btn[aria-pressed="true"] { background: var(--accent); color: var(--on-accent, #fff); border-color: var(--accent); }
.tok-bals { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 10px; }
.tok-bal { border: 2px solid var(--line); border-radius: 16px; padding: 12px 14px; display: flex; flex-direction: column; gap: 4px; background: var(--card); }
.tok-bal > span { font-weight: 700; color: var(--muted); font-size: .9em; }
.tok-bal > b { font-size: 1.7em; font-variant-numeric: tabular-nums; }
.tok-bal > b small { font-size: .5em; color: var(--muted); }
.tok-bal > small { color: var(--muted); font-size: .8em; }
.tok-rules { margin: 10px 0 0; padding-left: 20px; color: var(--muted); font-size: .92em; }
.tok-rules li { margin: 4px 0; }
.tok-bank { border: 2px dashed var(--line); border-radius: 14px; padding: 10px 14px; display: grid; gap: 4px; }
.tok-list { display: grid; gap: 6px; margin-top: 10px; max-height: 340px; overflow: auto; }
.tok-row { display: grid; grid-template-columns: auto 1fr auto; gap: 10px; align-items: center; border: 1px solid var(--line); border-radius: 12px; padding: 8px 10px; font-size: .92em; }
.tok-st { font-size: .82em; font-weight: 700; padding: 2px 8px; border-radius: 99px; background: var(--line); white-space: nowrap; }
.tok-st.ok { background: var(--good-soft, #dff6ec); color: var(--good); }
.tok-st.no { background: var(--bad-soft, #fde3e8); color: var(--bad); }
.tok-st.pending { background: var(--warn-soft, #fff1d6); color: var(--warn); }
.tok-plus { color: var(--good); font-variant-numeric: tabular-nums; }
.tok-minus { color: var(--bad); font-variant-numeric: tabular-nums; }
.tok-code { font-family: ui-monospace, monospace; letter-spacing: .06em; }
#tokCode { text-transform: uppercase; font-family: ui-monospace, monospace; letter-spacing: .06em; min-width: 0; flex: 1; }
.tok-shop { border: 2px solid var(--line); border-radius: 18px; padding: 14px; }
.tok-shop-h { gap: 8px; flex-wrap: wrap; align-items: center; }
.tok-chip { font-weight: 800; background: var(--warn-soft, #fff1d6); color: var(--warn); padding: 4px 10px; border-radius: 99px; }
.tok-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 8px; margin-top: 6px; }
.tok-item { border: 2px solid var(--line); border-radius: 14px; padding: 10px; display: flex; flex-direction: column; gap: 5px; align-items: flex-start; background: var(--card); }
.tok-item.on { border-color: var(--accent); box-shadow: 0 0 0 2px var(--accent) inset; }
.tok-item .hint { font-size: .8em; margin: 0; }
.tok-sw { width: 100%; height: 34px; border-radius: 10px; border: 1px solid rgba(0,0,0,.12); }
.tok-srv ul { margin: 6px 0; padding-left: 20px; }
.tok-srv p { margin: 6px 0; font-size: .92em; }
.tok-srv .btn { margin-top: 4px; }
.tok-sw.tok-ic { display: grid; place-items: center; font-size: 22px; background: var(--paper); }
@media (max-width: 520px) { .tok-row { grid-template-columns: 1fr; } .tok-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
"""
rep(".fun-head { display: flex;", CSS.strip() + "\n.fun-head { display: flex;")

# --- HTML: số dư trên thanh trên cùng + hộp ví ---
rep('        <button class="btn small" id="acctEdit">Hồ sơ</button>', '        <button class="btn small tok-pill" id="tokPill" type="button" hidden title="Ví token">🪙 <b id="tokBal">0</b></button>\n        <button class="btn small" id="acctEdit">Hồ sơ</button>')
rep('<div class="modal" id="pinModal" hidden>', '''<div class="modal" id="tokModal" hidden>
  <div class="modal-card tok-card" role="dialog" aria-modal="true" aria-labelledby="tokTitle">
    <div class="row"><h2 id="tokTitle" style="margin:0">🪙 Ví token</h2><span class="spacer"></span><button class="btn small" id="tokClose" type="button">Đóng</button></div>
    <div id="tokBody"></div>
  </div>
</div>
<div class="modal" id="pinModal" hidden>''')

# --- mã ---
JS = (SP / "tok_mod.js").read_text()
rep("function enterApp() {\n", JS + "\nfunction enterApp() {\n")
rep("  applyRole(); authShow(null);\n  exSubscribe();", "  applyRole(); authShow(null); tokInit(); setTimeout(tokAdminWatch, 5000);\n  exSubscribe();")
rep('  $("acctLogout").hidden = auth.role === "guest";\n', '  $("acctLogout").hidden = auth.role === "guest";\n  try { tokUi(); } catch (e) {}\n')
rep('  if (view === "rank" && typeof rwLoad === "function") rwLoad(true).catch(() => {});', '  if (view === "rank" && typeof rwLoad === "function") rwLoad(true).catch(() => {});\n  if (view === "fun") { try { fLobbyUi(); tokShopRender(); } catch (e) {} }')

# giáo viên: lấy câu của giáo viên khác về ngân hàng trường
rep('extra.push(["Lấy về trường", async () => { const n = await addQuestions([q]);', 'extra.push(["Lấy về trường", async () => { if (!(await tokPayQs([q], "Lấy câu hỏi về ngân hàng trường"))) return; const n = await addQuestions([q]);')
rep('    try { const n = await addQuestions(todo, { common: !common });', '    try { if (common && !(await tokPayQs(todo, `Lấy ${todo.length} câu về ngân hàng trường`))) return; const n = await addQuestions(todo, { common: !common });')

# đề kiểm tra: chọn câu từ ngân hàng chung, trừ token một lần cho mỗi câu trong đề
rep('          <div class="field"><label class="label" for="exFTopic">Chủ đề</label><select id="exFTopic"></select></div>', '          <div class="field"><label class="label" for="exFSrc">Nguồn câu hỏi</label><select id="exFSrc"><option value="">Ngân hàng trường</option><option value="common">Ngân hàng chung (câu của GV khác tốn token)</option></select></div>\n          <div class="field"><label class="label" for="exFTopic">Chủ đề</label><select id="exFTopic"></select></div>')
rep('  return vis().filter((q) => (!t || (q.topic || "Chung") === t)', '  return (($("exFSrc") || {}).value === "common" ? visCommon() : vis()).filter((q) => (!t || (q.topic || "Chung") === t)')
rep('["exFTopic", "exFGrade", "exFType", "exFLevel"].forEach((id) => $(id).addEventListener("change", exRenderPick));', '["exFTopic", "exFGrade", "exFType", "exFLevel"].forEach((id) => $(id).addEventListener("change", exRenderPick));\n$("exFSrc").addEventListener("change", () => { fillSelect($("exFTopic"), topicsFor("", $("exFSrc").value === "common" ? visCommon() : vis()), "Mọi chủ đề"); exRenderPick(); });')
rep('  fillSelect($("exFTopic"), topicsFor("", vis()), "Mọi chủ đề"); fillSelect($("exFGrade"), grades(), "Mọi lớp", (g) => "Lớp " + g);', '  $("exFSrc").value = ""; fillSelect($("exFTopic"), topicsFor("", vis()), "Mọi chủ đề"); fillSelect($("exFGrade"), grades(), "Mọi lớp", (g) => "Lớp " + g);')
rep('    l.querySelector(".chip.grey").textContent = EX_TYPE_NAME[qType(q)] + (q.topic ? " · " + q.topic : "");', '    l.querySelector(".chip.grey").textContent = EX_TYPE_NAME[qType(q)] + (q.topic ? " · " + q.topic : "") + (tokChargeable(q) ? ` · 🪙 ${tokCostOf(q)} token · ${q.byName || "GV khác"}` : "");')
rep(': "· Chưa chọn câu nào";\n}', ': "· Chưa chọn câu nào";\n  const old = exEditId ? exams.find((x) => x.id === exEditId) : null, paid = new Set((old && old.paidQ) || []), cq = qs.filter((q) => tokChargeable(q) && !paid.has(q.id));\n  if (cq.length && isTeacher()) $("exPickSum").textContent += ` · ${cq.length} câu của GV khác trên ngân hàng chung: ${cq.reduce((s, q) => s + tokCostOf(q), 0)} token khi lưu`;\n}')
rep('  if (!qs.length) return err("Chọn ít nhất 1 câu hỏi.");\n', '  if (!qs.length) return err("Chọn ít nhất 1 câu hỏi.");\n  const tokOld = exEditId ? exams.find((x) => x.id === exEditId) : null, tokNew = qs.filter((q) => tokChargeable(q) && !((tokOld && tokOld.paidQ) || []).includes(q.id));\n')
rep('  const b1 = $("exSaveDraft"), b2 = $("exSaveOpen"); b1.disabled = b2.disabled = true;\n  try {\n    if (exEditId)', '  const b1 = $("exSaveDraft"), b2 = $("exSaveOpen"); b1.disabled = b2.disabled = true;\n  if (tokNew.length && !(await tokPayQs(tokNew, "Đưa câu hỏi vào đề kiểm tra"))) { b1.disabled = b2.disabled = false; return err("Chưa lưu: cần đủ token cho câu hỏi của giáo viên khác, hoặc bỏ bớt các câu đó."); }\n  doc.paidQ = [...new Set([...((tokOld && tokOld.paidQ) || []), ...tokNew.map((q) => q.id)])];\n  try {\n    if (exEditId)')

# thi đấu trực tiếp
rep('''      qids: shuffle(pool).slice(0, 300).map((q) => q.id), dur: +$("liveDur").value * 60000,''', '''      qids: tokQ, dur: +$("liveDur").value * 60000,''')
rep('''    const doc = { code, host: auth.id, hostName: auth.name || "", subject: curSubject, game: selGame, round: $("liveRound").value,''', '''    const tokQ = await tokRoomQids(pool, 300, "Mở phòng thi đấu trực tiếp"); if (!tokQ) return;
    const doc = { code, host: auth.id, hostName: auth.name || "", subject: curSubject, game: selGame, round: $("liveRound").value,''')

# học sinh kiếm thêm token
rep('''  $("scoreBig").textContent = `${s}/${n}`;''', '''  $("scoreBig").textContent = `${s}/${n}`;
  if (n >= 4) tokEarn(Math.min(20, Math.floor(s / 2)), "Luyện nhanh");''')
rep('''  if (mpRoom) { rMpDone(); r = { ...r, rec: null, passed: false }; }
  const ov = $("gOverlay"); ov.hidden = false;''', '''  if (mpRoom) { rMpDone(); r = { ...r, rec: null, passed: false }; }
  try { if (G && (G.total || 0) >= 4) tokEarn(Math.min(20, Math.floor((G.correct || 0) / 2)), "Đấu trường"); } catch (e) {}
  const ov = $("gOverlay"); ov.hidden = false;''')
rep('''  if (auto && reason !== "away") toast("Hết giờ, bài đã được nộp tự động");''', '''  if (auto && reason !== "away") toast("Hết giờ, bài đã được nộp tự động");
  if (!c.att.preview) tokEarn(10 + (g.score >= 8 ? 5 : 0), "Nộp bài kiểm tra" + (g.score >= 8 ? " (điểm cao)" : ""));''')

rep("exam: { ctx: () => exRunCtx,", "tok: { TK: () => TK, earn: (n, w) => tokEarn(n, w), spend: (n, w) => tokSpend(n, w), bank: () => bank, rq: (p, m) => tokRoomQids(p, m, 'test'), open: (t) => tokOpen(t), vc: (sl) => fVerifyCos(sl), srv: (f) => tokServerCheck(f) }, exam: { ctx: () => exRunCtx,")
F.write_text(s)
print("tok ok", len(s))
