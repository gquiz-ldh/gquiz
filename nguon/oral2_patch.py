# v114: Kiểm tra miệng chuyển sang tab Giải trí; giáo viên tự thêm tên học sinh (dán danh sách / Excel) cho từng lớp
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "oralAddBtn" in s: sys.exit("oral2: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("oral2: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

# 1) bỏ thẻ ở tab Học sinh
a = s.index('      <div class="oral-card section-gap" id="oralCard">'); b = s.index('<div id="oralSum"></div>\n      </div>', a) + len('<div id="oralSum"></div>\n      </div>')
s = s[:a].rstrip(" ").rstrip("\n") + s[b:]
rep('  try { oralSub(); oralSumRender(); } catch (er) {}\n', '  try { if (!$("view-fun").hidden) oralCardRender(); } catch (er) {}\n')

# 2) thẻ mới ở tab Đề kiểm tra (chỉ giáo viên)
CARD = '''<div id="funLobby">
        <div class="oral-card" id="oralCard" hidden style="margin-bottom:18px">
          <div class="row"><div style="flex:1;min-width:220px"><h3 style="margin:0">🎤 Kiểm tra miệng</h3><p class="hint" style="margin:4px 0 0">Quay tên ngẫu nhiên, bốc câu hỏi theo bài vừa học, chấm và lưu điểm miệng. Ưu tiên em lâu chưa được gọi.</p></div>
            <label class="ex-clsf"><span>Lớp</span><select id="oralSumCls" aria-label="Lớp kiểm tra miệng"></select></label>
            <button class="btn primary" id="oralOpen" type="button">Bắt đầu kiểm tra miệng</button></div>
          <details class="oral-add section-gap" id="oralAddBox"><summary>➕ Thêm tên học sinh vào lớp <span class="hint" id="oralAddSum"></span></summary>
            <p class="hint" style="margin:6px 0">Dùng cho học sinh chưa có tài khoản GQUIZ. Mỗi dòng một tên; có thể dán nguyên cột họ tên từ Excel. Dòng dạng <b>Tên, Lớp</b> (hoặc 2 cột Excel) sẽ tự vào đúng lớp.</p>
            <div class="grid">
              <div class="field"><label class="label" for="oralAddCls">Lớp</label><input id="oralAddCls" type="text" maxlength="20" placeholder="7A"></div>
              <div class="field" style="grid-column:1/-1"><label class="label" for="oralAddNames">Danh sách tên</label><textarea id="oralAddNames" rows="4" placeholder="Nguyễn Văn An&#10;Trần Thị Bình&#10;Lê Minh Chi, 7B"></textarea></div>
            </div>
            <div class="row section-gap"><button class="btn primary" id="oralAddBtn" type="button">Thêm vào danh sách</button><span class="stat" id="oralAddStat"></span></div>
            <div id="oralManual" class="section-gap"></div>
          </details>
          <div id="oralSum"></div>
        </div>'''
rep('<div id="funLobby">', CARD)
rep('  if (view === "fun") { try { fLobbyUi(); tokShopRender(); } catch (e) {} }', '  if (view === "fun") { try { fLobbyUi(); tokShopRender(); } catch (e) {} try { oralSub(); oralCardRender(); } catch (e) {} }')

rep('.oral-card { border: 2px solid var(--line);', '''.oral-add > summary { cursor: pointer; font-weight: 700; }
.oral-man { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin: 6px 0; }
.oral-man > b { min-width: 64px; }
.oral-quick { display: flex; gap: 6px; margin-top: 8px; flex-wrap: wrap; }
.oral-quick input { flex: 1; min-width: 160px; }
.oral-card { border: 2px solid var(--line);''')

# 3) danh sách tên giáo viên tự thêm (collection oralcls: {cls, names[], by, at})
rep('let oralAll = [], oralUnsub = null,', 'let oralManualDocs = [], oralManUnsub = null, oralAll = [], oralUnsub = null,')
rep('''  oralUnsub = q.onSnapshot((s) => {''', '''  if (oralManUnsub) { try { oralManUnsub(); } catch (er) {} oralManUnsub = null; } oralManualDocs = [];
  if (t) oralManUnsub = db.collection("oralcls").onSnapshot((s) => { if (oralKey !== key) return; oralManualDocs = s.docs.map((d) => ({ id: d.id, ...d.data() })).filter((d) => d && d.cls && Array.isArray(d.names)); try { oralManualRender(); oralSumRender(); if (oralS) { oralAtt(); oralDraw(); } } catch (er) {} }, () => {});
  oralUnsub = q.onSnapshot((s) => {''')
rep('''  const seen = new Set();
  return people.filter((p) => p.role === "student" && p.cls && mine(p) && !seen.has(p.id) && seen.add(p.id)).sort((a, b) => a.name.localeCompare(b.name, "vi"));''',
'''  const seen = new Set(), named = new Set();
  const list = people.filter((p) => p.role === "student" && p.cls && mine(p) && !seen.has(p.id) && seen.add(p.id));
  for (const p of list) named.add(oralNK(p.cls) + "|" + oralNK(p.name));
  for (const d of oralManualDocs) for (const n of d.names) {
    const k = oralNK(d.cls) + "|" + oralNK(n); if (named.has(k)) continue; named.add(k);
    list.push({ id: "m:" + oralNK(d.cls) + ":" + oralNK(n), name: n, cls: d.cls, role: "student", manual: true });
  }
  return list.sort((a, b) => a.name.localeCompare(b.name, "vi"));''')
rep('function oralSumRender() {', r'''function oralNK(x) { return String(x || "").normalize("NFC").trim().toLowerCase().replace(/\s+/g, " "); }
const oralClsClean = (c) => String(c || "").replace(/^\s*lớp\s*/i, "").trim().toUpperCase().slice(0, 20);
const oralDocId = (c) => "c_" + oralNK(c).normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d").replace(/[^a-z0-9]+/g, "_").slice(0, 40);
function oralParse(text, defCls) {
  const out = []; // [cls, name]
  for (let line of String(text || "").split(/\r?\n/)) {
    line = line.replace(/^\s*\d+\s*[.)\t]\s*/, "").trim(); if (!line) continue;
    let name = line, cls = defCls;
    const parts = line.split(/\t|,|;/).map((x) => x.trim()).filter(Boolean);
    if (parts.length >= 2) { const last = parts[parts.length - 1]; if (/^(lớp\s*)?\d{1,2}\s*[A-Za-zĐđ]?\d{0,2}$/i.test(last)) { cls = oralClsClean(last); name = parts.slice(0, -1).join(" "); } else name = parts[0]; }
    name = name.replace(/\s+/g, " ").slice(0, 40).split(" ").map((w) => w ? w[0].toLocaleUpperCase("vi") + w.slice(1) : w).join(" ");
    if (name.length >= 2 && cls) out.push([cls, name]);
  }
  return out;
}
async function oralAddNames(pairs) {
  const by = new Map(); for (const [c, n] of pairs) { if (!by.has(c)) by.set(c, []); by.get(c).push(n); }
  let added = 0;
  for (const [cls, names] of by) {
    const id = oralDocId(cls), cur = oralManualDocs.find((d) => d.id === id), have = new Set((cur?.names || []).map(oralNK).concat(oralPeople().filter((p) => oralNK(p.cls) === oralNK(cls)).map((p) => oralNK(p.name))));
    const all = (cur?.names || []).slice();
    for (const n of names) if (!have.has(oralNK(n))) { have.add(oralNK(n)); all.push(n); added++; }
    all.sort((a, b) => a.split(" ").pop().localeCompare(b.split(" ").pop(), "vi") || a.localeCompare(b, "vi"));
    const doc = { cls, names: all.slice(0, 120), by: auth.id, at: Date.now() };
    await db.doc("oralcls/" + id).set(doc);
    if (cur) Object.assign(cur, doc); else oralManualDocs.push({ id, ...doc });
  }
  return added;
}
async function oralRemoveName(cls, name) {
  const id = oralDocId(cls), cur = oralManualDocs.find((d) => d.id === id); if (!cur) return;
  const names = cur.names.filter((n) => oralNK(n) !== oralNK(name));
  if (names.length) await db.doc("oralcls/" + id).set({ cls: cur.cls, names, by: auth.id, at: Date.now() }); else await db.doc("oralcls/" + id).delete();
  if (names.length) cur.names = names; else oralManualDocs = oralManualDocs.filter((d) => d !== cur);
}
function oralManualRender() {
  const box = $("oralManual"); if (!box) return; box.innerHTML = "";
  const docs = oralManualDocs.slice().sort((a, b) => a.cls.localeCompare(b.cls, "vi", { numeric: true }));
  const tot = docs.reduce((x, d) => x + d.names.length, 0);
  $("oralAddSum").textContent = tot ? `(${tot} tên đã thêm ở ${docs.length} lớp)` : "";
  for (const d of docs) {
    const row = document.createElement("div"); row.className = "oral-man";
    const b = document.createElement("b"); b.textContent = "Lớp " + d.cls + ":"; row.appendChild(b);
    for (const n of d.names) {
      const pill = document.createElement("span"); pill.className = "oral-pill"; pill.append(n);
      const x = document.createElement("button"); x.type = "button"; x.textContent = "✕"; x.setAttribute("aria-label", "Bỏ " + n + " khỏi lớp " + d.cls);
      x.onclick = async () => { try { await oralRemoveName(d.cls, n); oralManualRender(); oralSumRender(); } catch (er) { toast("Không xoá được (" + (er?.code || "lỗi") + ")"); } };
      pill.appendChild(x); row.appendChild(pill);
    }
    box.appendChild(row);
  }
}
function oralClassList() { return [...new Set(oralPeople().map((p) => p.cls))].sort((a, b) => a.localeCompare(b, "vi", { numeric: true })); }
function oralCardRender() {
  const card = $("oralCard"); if (!card) return;
  card.hidden = !isTeacher() || auth.kind === "offline"; if (card.hidden) return;
  const sel = $("oralSumCls"), cur = sel.value || (() => { try { return localStorage.getItem("gq_oralCls") || ""; } catch (e) { return ""; } })();
  const cls = oralClassList();
  sel.innerHTML = `<option value="">Tất cả các lớp</option>` + cls.map((c) => `<option value="${esc(c)}">Lớp ${esc(c)}</option>`).join("");
  sel.value = cls.includes(cur) ? cur : "";
  if (!$("oralAddCls").value && sel.value) $("oralAddCls").value = sel.value;
  oralManualRender(); oralSumRender();
}
function oralSumRender() {''')
rep('const f = $("clsFilter").value, studs = oralPeople().filter((p) => !f || p.cls === f);', 'const f = $("oralSumCls").value, studs = oralPeople().filter((p) => !f || p.cls === f);')
rep('const want = $("clsFilter").value;', 'const want = $("oralSumCls").value;')
rep('if (!classes.length) { toast("Chưa có học sinh nào có lớp. Tạo tài khoản học sinh trước nhé."); return; }',
    'if (!classes.length) { $("oralAddBox").open = true; $("oralAddCls").focus(); toast("Chưa có học sinh nào. Thầy cô thêm tên học sinh ở mục “Thêm tên học sinh vào lớp” nhé."); return; }')
# ô thêm nhanh trong màn hình quay tên
rep('''  $("oralAttSum").textContent = `Điểm danh:''', '''  const q = document.createElement("div"); q.className = "oral-quick";
  q.innerHTML = `<input type="text" maxlength="40" placeholder="Thêm tên học sinh vào lớp này…" aria-label="Tên học sinh cần thêm"><button class="btn small" type="button">➕ Thêm</button>`;
  const qi = q.querySelector("input"), qb = q.querySelector("button");
  const go = async () => { const pairs = oralParse(qi.value, oralS.cls).map(([c, n]) => [oralS.cls, n]); if (!pairs.length) { qi.focus(); return; } qb.disabled = true; try { const k = await oralAddNames(pairs); qi.value = ""; toast(k ? "Đã thêm " + pairs.map((p) => p[1]).join(", ") : "Tên này đã có trong lớp"); oralAtt(); oralDraw(); oralManualRender(); oralSumRender(); qi.focus(); } catch (er) { toast("Không thêm được (" + (er?.code || "lỗi") + ")"); } qb.disabled = false; };
  qb.onclick = go; qi.addEventListener("keydown", (ev) => { if (ev.key === "Enter") { ev.preventDefault(); go(); } });
  box.appendChild(q);
  $("oralAttSum").textContent = `Điểm danh:''')
rep('$("oralOpen").addEventListener("click", oralOpen);', '''$("oralOpen").addEventListener("click", oralOpen);
$("oralSumCls").addEventListener("change", () => { try { localStorage.setItem("gq_oralCls", $("oralSumCls").value); } catch (e) {} if ($("oralSumCls").value) $("oralAddCls").value = $("oralSumCls").value; oralSumRender(); });
$("oralAddBtn").addEventListener("click", async () => {
  const defCls = oralClsClean($("oralAddCls").value), pairs = oralParse($("oralAddNames").value, defCls), st = $("oralAddStat");
  if (!pairs.length) { st.textContent = defCls ? "Chưa có tên nào để thêm." : "Nhập lớp (ví dụ 7A) và danh sách tên."; (defCls ? $("oralAddNames") : $("oralAddCls")).focus(); return; }
  const btn = $("oralAddBtn"); btn.disabled = true; st.textContent = "Đang lưu…";
  try { const k = await oralAddNames(pairs); $("oralAddNames").value = ""; st.textContent = k ? `Đã thêm ${k} học sinh.` : "Các tên này đã có sẵn."; oralCardRender(); }
  catch (er) { st.textContent = "Không lưu được (" + (er?.code || "lỗi") + ")"; }
  btn.disabled = false;
});''')
open(P, "w", encoding="utf-8").write(s); print("oral2 ok")
