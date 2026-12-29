# v115: nhiều cách gọi tên khi kiểm tra miệng: rút thăm, máy xổ số, xúc xắc, quay tổ, sơ đồ chỗ ngồi,
# đọc tên bằng giọng nói, không lặp lại, gọi tiếp sức, bạn cứu trợ
import sys
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if "oralAltRun" in s: sys.exit("oral3: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("oral3: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

# ---- HTML trong màn hình kiểm tra miệng ----
rep('''<div class="field"><label class="label" for="oralN">Số câu mỗi em</label>''',
'''<div class="field"><label class="label" for="oralMode">Cách gọi tên</label><select id="oralMode"><option value="wheel">🎡 Vòng quay tên</option><option value="box">🗳️ Rút thăm trong hộp</option><option value="slot">🎰 Máy xổ số</option><option value="dice">🎲 Gieo xúc xắc (số thứ tự)</option><option value="team">👥 Quay tổ rồi quay em</option><option value="seat">💺 Sơ đồ chỗ ngồi</option></select></div>
      <div class="field"><label class="label" for="oralN">Số câu mỗi em</label>''')
rep('''<details class="oral-att section-gap" id="oralAttBox">''',
'''<div class="oral-tools section-gap">
      <label><input type="checkbox" id="oralTTS"> 🔊 Đọc tên</label>
      <label><input type="checkbox" id="oralNoRep"> 🔁 Không lặp lại đến khi cả lớp được gọi</label>
      <label><input type="checkbox" id="oralRelay"> 🏃 Gọi tiếp sức</label>
      <span class="hint" id="oralRoundInfo"></span><button class="btn small" id="oralRoundReset" type="button" hidden>Bắt đầu lượt mới</button>
    </div>
    <details class="oral-cfg section-gap" id="oralCfg"><summary>⚙️ Chia tổ và sơ đồ chỗ ngồi của lớp</summary><div id="oralCfgBody"></div></details>
    <details class="oral-att section-gap" id="oralAttBox">''')
rep('''<canvas id="oralWheel" width="440" height="440" aria-label="Vòng quay tên học sinh"></canvas>''',
    '''<canvas id="oralWheel" width="440" height="440" aria-label="Vòng quay tên học sinh"></canvas><div class="oral-alt" id="oralAlt" hidden aria-live="polite"></div>''')

# ---- CSS ----
rep('.oral-mine { border: 2px solid var(--line);', '''.oral-tools { display: flex; flex-wrap: wrap; gap: 8px 18px; align-items: center; }
.oral-tools label { display: inline-flex; gap: 6px; align-items: center; cursor: pointer; font-weight: 600; }
.oral-cfg > summary { cursor: pointer; font-weight: 700; }
.oral-cfg h4 { margin: 14px 0 6px; }
.oral-alt { width: 100%; min-height: 320px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px; }
.oral-urn { font-size: 130px; line-height: 1; } .oral-urn.shake { animation: oralShake .22s infinite; }
@keyframes oralShake { 0%, 100% { transform: rotate(-9deg); } 50% { transform: rotate(9deg) translateY(-8px); } }
.oral-slip { background: #fffbe6; color: #3a2a00; border: 2px solid #e8c766; border-radius: 8px; padding: 12px 20px; font-size: clamp(20px, 3vw, 30px); font-weight: 800; box-shadow: 0 8px 16px rgba(0,0,0,.18); transform: rotate(-2deg); animation: oralSlip .6s ease-out; }
@keyframes oralSlip { from { transform: translateY(-70px) scale(.3); opacity: 0; } }
.oral-reels { display: flex; gap: 8px; padding: 12px; border-radius: 18px; background: linear-gradient(#c8102e, #8f0b20); box-shadow: inset 0 0 0 4px #f2b705; width: 100%; }
.oral-reel { flex: 1; min-width: 0; background: #fff; color: #222; border-radius: 10px; height: 92px; display: flex; align-items: center; justify-content: center; font-size: clamp(16px, 2.3vw, 26px); font-weight: 800; overflow: hidden; text-align: center; padding: 0 4px; }
.oral-reel.stop { box-shadow: inset 0 0 0 3px #2f9e55; }
.oral-reel-lb { display: flex; width: 100%; } .oral-reel-lb span { flex: 1; text-align: center; }
.oral-dice { display: flex; gap: 20px; }
.oral-die { width: 100px; height: 100px; border-radius: 20px; background: #fff; color: #c8102e; border: 3px solid #222; display: flex; align-items: center; justify-content: center; font-size: 60px; font-weight: 800; box-shadow: 0 6px 0 #222; }
.oral-dice-no { font-size: clamp(18px, 2.4vw, 26px); font-weight: 800; text-align: center; }
.oral-numlist { font-size: 13px; max-height: 170px; overflow: auto; columns: 2; width: 100%; margin: 0; padding-left: 26px; }
.oral-teams { display: grid; grid-template-columns: repeat(auto-fill, minmax(140px, 1fr)); gap: 8px; width: 100%; }
.oral-team { border: 2px solid var(--line); border-radius: 12px; padding: 8px; display: flex; flex-direction: column; gap: 3px; background: var(--card); }
.oral-team.hl { border-color: #f2b705; box-shadow: 0 0 0 3px #f2b705; }
.oral-tm { padding: 2px 6px; border-radius: 8px; border: 0; background: none; color: inherit; text-align: left; font: inherit; font-size: 13px; }
button.oral-tm { cursor: pointer; } button.oral-tm:hover { background: var(--accent-soft); }
.oral-tm.abs, .oral-seat.abs { opacity: .4; text-decoration: line-through; }
.oral-tm.hl, .oral-seat.hl { background: #f2b705 !important; color: #222 !important; font-weight: 800; opacity: 1; }
.oral-seatwrap { width: 100%; }
.oral-board { text-align: center; background: #2f5d3a; color: #fff; border-radius: 8px; padding: 4px; margin-bottom: 8px; font-size: 13px; }
.oral-seats { display: grid; gap: 5px; }
.oral-seat { min-height: 42px; border: 1px solid var(--line); border-radius: 8px; background: var(--card); color: inherit; font: inherit; font-size: 12px; padding: 2px; display: flex; align-items: center; justify-content: center; text-align: center; line-height: 1.15; overflow: hidden; }
button.oral-seat { cursor: pointer; }
.oral-seat.empty { background: transparent; border-style: dashed; }
.oral-seat.sel { outline: 3px solid var(--accent); }
.oral-rescue { border-top: 1px dashed var(--line); padding-top: 10px; }
.oral-rname { font-size: clamp(18px, 2.4vw, 26px); font-weight: 800; margin-top: 6px; }
.oral-relay { border: 2px dashed #f2b705; border-radius: 12px; padding: 10px 12px; }
.oral-mine { border: 2px solid var(--line);''')

# ---- dữ liệu cấu hình tổ / chỗ ngồi (oralcls/g_...) ----
rep('let oralManualDocs = [],', 'let oralCfgDocs = [], oralManualDocs = [],')
rep('oralManUnsub = null; } oralManualDocs = [];', 'oralManUnsub = null; } oralManualDocs = []; oralCfgDocs = [];')
rep('oralManualDocs = s.docs.map((d) => ({ id: d.id, ...d.data() })).filter((d) => d && d.cls && Array.isArray(d.names));',
    'oralCfgDocs = s.docs.map((d) => ({ id: d.id, ...d.data() })).filter((d) => d && d.kind === "cfg" && d.cls); oralManualDocs = s.docs.map((d) => ({ id: d.id, ...d.data() })).filter((d) => d && d.cls && Array.isArray(d.names));')
rep('try { oralManualRender(); oralSumRender(); if (oralS) { oralAtt(); oralDraw(); } }', 'try { oralManualRender(); oralSumRender(); if (oralS) { oralAtt(); oralDraw(); oralCfgRender(); } }')

# ---- móc vào luồng cũ ----
rep('''  const list = oralPresent(); oralS.list = list;
''', '''  const list = oralPresent(); oralS.list = list;
  if (oralMode() !== "wheel") { oralAltRender(); return; }
''')
rep('const p = oralChoose(list), i = list.indexOf(p),', 'const p = oralPick(list); if (oralMode() !== "wheel") { oralAltRun(p); return; } const i = list.indexOf(p),')
rep('function oralShow(p) {\n', 'function oralShow(p) {\n  oralCalled(p);\n')
rep('used: new Set(), list: [] };', 'used: new Set(), list: [], stars: [], tok: 0, seatSel: -1 };')
rep('''  oralTopics(); oralAtt(); oralDraw(); oralStage(); oralSide();
''', '''  oralTopics(); oralAtt(); oralDraw(); oralStage(); oralSide(); oralAltRender(); oralRoundHint(); oralCfgRender();
''')
rep('oralS.cls = $("oralCls").value; oralS.absent.clear(); oralS.cur = null; oralTopics(); oralAtt(); oralDraw(); oralStage();',
    'oralS.cls = $("oralCls").value; oralS.absent.clear(); oralS.cur = null; oralS.seatSel = -1; oralTopics(); oralAtt(); oralDraw(); oralStage(); oralRoundHint(); oralCfgRender();')
rep('''$("oralStage").querySelector("b").textContent = `✅ Đã lưu ${c.score} điểm cho ${c.p.name}`; }''',
    '''$("oralStage").querySelector("b").textContent = `✅ Đã lưu ${c.score} điểm cho ${c.p.name}`; oralRelay(c); }''')
rep('''  const sc = document.createElement("div"); sc.id = "oralScoreBox";''', '''  const rs = document.createElement("div"); rs.className = "oral-rescue section-gap";
  const rb = document.createElement("button"); rb.type = "button"; rb.className = "btn small"; rb.textContent = "🆘 Bạn cứu trợ"; rb.title = "Em đang bí: chọn ngẫu nhiên một bạn trả lời giúp";
  const rv = document.createElement("div"); rs.append(rb, rv); st.appendChild(rs); rb.onclick = () => oralRescue(c, rb, rv);
  const sc = document.createElement("div"); sc.id = "oralScoreBox";''')

a = s.index("function oralSide() {"); b = s.index("function oralOpen() {", a)
s = s[:a] + r'''function oralSide() {
  const box = $("oralSide"); if (!box || !oralS) return;
  const P = oralS.picked, S = oralS.stars || []; box.innerHTML = "";
  if (P.length) {
    const b = document.createElement("b"); b.textContent = `Đã kiểm tra trong buổi: ${P.length} em · điểm TB ${exNum(P.reduce((x, y) => x + y.score, 0) / P.length)}`;
    const host = document.createElement("div"); host.className = "oral-chips"; host.style.marginTop = "6px";
    for (const x of P) { const sp = document.createElement("span"); sp.className = "oral-pill"; sp.textContent = `${x.name}: ${x.score}`; host.appendChild(sp); }
    box.append(b, host);
  }
  if (S.length) {
    const b = document.createElement("b"); b.style.display = "block"; b.style.marginTop = "10px"; b.textContent = `⭐ Cứu trợ đúng: ${S.length} lượt`;
    const host = document.createElement("div"); host.className = "oral-chips"; host.style.marginTop = "6px";
    for (const x of S) { const sp = document.createElement("span"); sp.className = "oral-pill"; sp.textContent = `⭐ ${x.name} (giúp ${oralFirst(x.helped)})`; host.appendChild(sp); }
    box.append(b, host);
  }
}
''' + s[b:]

JS = r'''/* --- v115: nhiều cách gọi tên --- */
const ORAL_MODES = { wheel: "🎯 Quay tên", box: "🗳️ Rút thăm", slot: "🎰 Quay số", dice: "🎲 Gieo xúc xắc", team: "👥 Quay tổ", seat: "💺 Chọn chỗ ngồi" };
const oralMode = () => (ORAL_MODES[$("oralMode")?.value] ? $("oralMode").value : "wheel");
const oralReduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const oralShort = (n) => String(n || "").trim().split(/\s+/).slice(-2).join(" ");
const oralCfgId = (c) => "g" + oralDocId(c).slice(1);
const oralCfgOf = (c) => oralCfgDocs.find((d) => d.id === oralCfgId(c)) || null;
const oralClassAll = () => oralPeople().filter((p) => p.cls === oralS.cls);
function oralShuffle(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function oralSay(t) {
  if (!$("oralTTS").checked || !window.speechSynthesis || typeof SpeechSynthesisUtterance === "undefined") return;
  try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = "vi-VN"; u.rate = 0.95; const v = speechSynthesis.getVoices().find((x) => /^vi/i.test(x.lang)); if (v) u.voice = v; speechSynthesis.speak(u); } catch (e) {}
}
const oralRKey = () => "gq_oralRound_" + oralDocId(oralS.cls);
function oralRound() { try { return new Set(JSON.parse(localStorage.getItem(oralRKey()) || "[]")); } catch (e) { return new Set(); } }
function oralRoundSave(S) { try { localStorage.setItem(oralRKey(), JSON.stringify([...S])); } catch (e) {} }
function oralRoundHint() {
  const el = $("oralRoundInfo"); if (!el || !oralS) return;
  const on = $("oralNoRep").checked, all = oralClassAll(), R = oralRound(), k = all.filter((p) => R.has(p.id)).length;
  el.textContent = on ? `Lượt này: ${k}/${all.length} em đã được gọi` : ""; $("oralRoundReset").hidden = !on || !k;
}
function oralCands(list) { if (!$("oralNoRep").checked) return list; const R = oralRound(); return list.filter((p) => !R.has(p.id)); }
function oralPick(list) {
  let c = oralCands(list);
  if (!c.length) { oralRoundSave(new Set()); oralRoundHint(); toast("Cả lớp đã được gọi một lượt – bắt đầu lượt mới"); c = list; }
  return oralChoose(c);
}
function oralCalled(p) { const R = oralRound(); R.add(p.id); oralRoundSave(R); oralRoundHint(); oralSay("Mời em " + p.name); }
/* chạy hiệu ứng nhảy qua n phần tử, chậm dần rồi dừng ở target */
function oralCycle(n, target, ms, step, done) {
  const tok = oralS && oralS.tok;
  if (n < 2 || oralReduced()) { step(target); if (done) setTimeout(() => { if (oralS && oralS.tok === tok) done(); }, oralReduced() ? 150 : 0); return; }
  const k = Math.max(12, Math.min(30, n * 3)), seq = []; let prev = -1;
  for (let i = 0; i < k - 1; i++) { let j; do j = Math.floor(Math.random() * n); while (j === prev); seq.push(prev = j); }
  if (seq[seq.length - 1] === target) seq[seq.length - 1] = (target + 1) % n;
  seq.push(target);
  const w = seq.map((_, i) => 1 + 7 * Math.pow(i / (seq.length - 1), 2)), W = w.reduce((x, y) => x + y, 0);
  let t = 0; seq.forEach((j, i) => { t += w[i]; setTimeout(() => { if (!oralS || oralS.tok !== tok) return; step(j); if (i === seq.length - 1 && done) done(); }, t / W * ms); });
}
function oralTeams() {
  const all = oralClassAll(), ids = new Set(all.map((p) => p.id)), cfg = oralCfgOf(oralS.cls), seen = new Set();
  let T;
  if (cfg && Array.isArray(cfg.teams) && cfg.teams.length) T = cfg.teams.map((t) => (t && Array.isArray(t.ids) ? t.ids : []).filter((id) => ids.has(id) && !seen.has(id) && seen.add(id)));
  else { const k = Math.min(4, Math.max(1, all.length)); T = Array.from({ length: k }, () => []); all.forEach((p, i) => { T[Math.floor(i * k / all.length)].push(p.id); seen.add(p.id); }); }
  for (const p of all) if (!seen.has(p.id)) T.reduce((x, y) => (y.length < x.length ? y : x)).push(p.id);
  return T;
}
function oralSeats() {
  const all = oralClassAll(), ids = new Set(all.map((p) => p.id)), cfg = oralCfgOf(oralS.cls), seen = new Set();
  const cols = Math.min(10, Math.max(3, +(cfg && cfg.cols) || 6));
  const S = (cfg && Array.isArray(cfg.seats) ? cfg.seats : []).map((id) => (ids.has(id) && !seen.has(id) && seen.add(id) ? id : ""));
  for (const p of all) if (!seen.has(p.id)) { const e = S.indexOf(""); if (e >= 0) S[e] = p.id; else S.push(p.id); seen.add(p.id); }
  while (S.length && !S[S.length - 1] && S.length > all.length) S.pop();
  while (S.length % cols) S.push("");
  return { cols, S };
}
function oralTeamView(T, onClick) {
  const by = new Map(oralClassAll().map((p) => [p.id, p])), w = document.createElement("div"); w.className = "oral-teams";
  const teams = [], chips = new Map();
  T.forEach((ids, i) => {
    const t = document.createElement("div"); t.className = "oral-team";
    const h = document.createElement("b"); h.textContent = `Tổ ${i + 1}`; t.appendChild(h);
    for (const id of ids) {
      const p = by.get(id); if (!p) continue;
      const c = document.createElement(onClick ? "button" : "span"); if (onClick) { c.type = "button"; c.title = "Chuyển sang tổ kế tiếp"; c.onclick = () => onClick(id, i); }
      c.className = "oral-tm" + (oralS.absent.has(id) ? " abs" : ""); c.textContent = p.name; t.appendChild(c); chips.set(id, c);
    }
    w.appendChild(t); teams.push(t);
  });
  return { el: w, teams, chips };
}
function oralSeatView(L, onClick) {
  const by = new Map(oralClassAll().map((p) => [p.id, p])), w = document.createElement("div"); w.className = "oral-seatwrap";
  const bd = document.createElement("div"); bd.className = "oral-board"; bd.textContent = "🧑‍🏫 Bảng · bàn giáo viên"; w.appendChild(bd);
  const g = document.createElement("div"); g.className = "oral-seats"; g.style.gridTemplateColumns = `repeat(${L.cols}, minmax(0, 1fr))`;
  const cells = L.S.map((id, i) => {
    const c = document.createElement(onClick ? "button" : "div"); if (onClick) { c.type = "button"; c.onclick = () => onClick(i); }
    c.className = "oral-seat" + (id ? "" : " empty") + (id && oralS.absent.has(id) ? " abs" : "") + (onClick && i === oralS.seatSel ? " sel" : "");
    c.textContent = id ? oralShort(by.get(id)?.name) : ""; c.title = id ? by.get(id)?.name || "" : "Chỗ trống";
    g.appendChild(c); return c;
  });
  w.appendChild(g); return { el: w, cells };
}
const oralParts = (x) => { const w = String(x.name || "").trim().split(/\s+/); return [w[0] || "–", w.length > 2 ? w.slice(1, -1).join(" ") : "–", w.length > 1 ? w[w.length - 1] : "–"]; };
function oralAltRender() {
  if (!oralS) return;
  const m = oralMode(), alt = $("oralAlt"), wheel = m === "wheel";
  $("oralSpin").textContent = ORAL_MODES[m];
  if (oralS.spinning) return;
  $("oralWheel").hidden = !wheel; document.querySelector(".oral-ptr").hidden = !wheel; alt.hidden = wheel;
  if (wheel) return;
  alt.innerHTML = "";
  const pres = oralPresent(), n = oralCands(pres).length || pres.length;
  if (m === "box") alt.innerHTML = `<div class="oral-urn" aria-hidden="true">🗳️</div><div class="hint">${n} lá thăm trong hộp</div>`;
  else if (m === "slot") alt.innerHTML = `<div class="oral-reels"><div class="oral-reel"><span>?</span></div><div class="oral-reel"><span>?</span></div><div class="oral-reel"><span>?</span></div></div><div class="oral-reel-lb hint"><span>Họ</span><span>Tên đệm</span><span>Tên</span></div>`;
  else if (m === "dice") {
    alt.innerHTML = `<div class="oral-dice"><div class="oral-die">?</div><div class="oral-die">?</div></div><div class="hint">Hàng chục · hàng đơn vị = số thứ tự trong danh sách lớp</div><ol class="oral-numlist"></ol>`;
    const ol = alt.querySelector("ol"); for (const p of oralClassAll()) { const li = document.createElement("li"); li.textContent = p.name; if (oralS.absent.has(p.id)) li.style.opacity = ".4"; ol.appendChild(li); }
  } else if (m === "team") {
    const cfg = oralCfgOf(oralS.cls);
    if (!cfg || !Array.isArray(cfg.teams) || !cfg.teams.length) { const h = document.createElement("div"); h.className = "hint"; h.textContent = "Lớp chưa chia tổ – đang tạm chia theo tên. Mở “⚙️ Chia tổ và sơ đồ chỗ ngồi” để chia lại."; alt.appendChild(h); }
    alt.appendChild(oralTeamView(oralTeams()).el);
  } else if (m === "seat") alt.appendChild(oralSeatView(oralSeats()).el);
}
function oralAltRun(p) {
  const m = oralMode(), alt = $("oralAlt"), tok = Math.random();
  oralS.spinning = true; oralS.tok = tok; $("oralSpin").disabled = true; $("oralMode").disabled = true;
  $("oralStage").innerHTML = `<div class="empty"><b>Đang chọn…</b>Chúc may mắn!</div>`;
  const later = (f, ms) => setTimeout(() => { if (oralS && oralS.tok === tok) f(); }, oralReduced() ? Math.min(ms, 200) : ms);
  const fin = () => { if (!oralS || oralS.tok !== tok) return; oralS.spinning = false; $("oralSpin").disabled = false; $("oralMode").disabled = false; oralShow(p); };
  const L = oralCands(oralPresent()).length ? oralCands(oralPresent()) : oralPresent();
  if (!L.some((x) => x.id === p.id)) L.push(p);
  if (m === "box") {
    alt.innerHTML = `<div class="oral-urn shake" aria-hidden="true">🗳️</div><div class="oral-slip" hidden></div>`;
    later(() => { alt.querySelector(".oral-urn").classList.remove("shake"); const sl = alt.querySelector(".oral-slip"); sl.textContent = p.name; sl.hidden = false; later(fin, 900); }, 1900);
  } else if (m === "slot") {
    alt.innerHTML = `<div class="oral-reels"><div class="oral-reel"><span></span></div><div class="oral-reel"><span></span></div><div class="oral-reel"><span></span></div></div><div class="oral-reel-lb hint"><span>Họ</span><span>Tên đệm</span><span>Tên</span></div>`;
    const reels = [...alt.querySelectorAll(".oral-reel")], tp = oralParts(p); let left = 3;
    [0, 1, 2].forEach((r) => {
      const pool = [...new Set(L.map((x) => oralParts(x)[r]).concat(tp[r]))];
      oralCycle(pool.length, pool.indexOf(tp[r]), 1500 + r * 900, (j) => { reels[r].firstChild.textContent = pool[j]; }, () => { reels[r].classList.add("stop"); if (--left === 0) later(fin, 600); });
    });
  } else if (m === "dice") {
    const no = oralClassAll().findIndex((x) => x.id === p.id) + 1;
    alt.innerHTML = `<div class="oral-dice"><div class="oral-die">?</div><div class="oral-die">?</div></div><div class="oral-dice-no"></div>`;
    const d = alt.querySelectorAll(".oral-die");
    oralCycle(10, Math.floor(no / 10) % 10, 1500, (j) => { d[0].textContent = j; });
    oralCycle(10, no % 10, 2400, (j) => { d[1].textContent = j; }, () => { alt.querySelector(".oral-dice-no").textContent = `Số ${String(no).padStart(2, "0")}: ${p.name}`; later(fin, 900); });
  } else if (m === "team") {
    const T = oralTeams(), V = oralTeamView(T); alt.innerHTML = ""; alt.appendChild(V.el);
    const ti = Math.max(0, T.findIndex((ids) => ids.includes(p.id)));
    oralCycle(T.length, ti, 1700, (j) => V.teams.forEach((t, k) => t.classList.toggle("hl", k === j)), () => {
      oralSay("Tổ " + (ti + 1));
      const mem = T[ti].filter((id) => !oralS.absent.has(id) && V.chips.has(id)); if (!mem.includes(p.id)) mem.push(p.id);
      later(() => oralCycle(mem.length, mem.indexOf(p.id), 1900, (j) => mem.forEach((id, k) => V.chips.get(id)?.classList.toggle("hl", k === j)), () => later(fin, 600)), 500);
    });
  } else if (m === "seat") {
    const Ls = oralSeats(), V = oralSeatView(Ls); alt.innerHTML = ""; alt.appendChild(V.el);
    const idx = Ls.S.map((id, i) => (id && !oralS.absent.has(id) ? i : -1)).filter((i) => i >= 0), at = Ls.S.indexOf(p.id);
    if (!idx.includes(at)) idx.push(at);
    oralCycle(idx.length, idx.indexOf(at), 3000, (j) => V.cells.forEach((c, k) => c.classList.toggle("hl", k === idx[j])), () => later(fin, 700));
  } else fin();
}
function oralRelay(c) {
  if (!oralS || !$("oralRelay").checked) return;
  const st = $("oralStage"), d = document.createElement("div"); d.className = "oral-relay section-gap";
  if (c.score < 5) { d.textContent = `🏃 ${c.p.name} chưa đạt – quyền gọi bạn tiếp theo quay về thầy cô.`; st.appendChild(d); return; }
  const done = new Set(oralS.picked.map((x) => x.uid)); let cand = oralPresent().filter((q) => q.id !== c.p.id && !done.has(q.id));
  const c2 = oralCands(cand); if (c2.length) cand = c2;
  if (!cand.length) return;
  const h = document.createElement("b"); h.textContent = `🏃 Gọi tiếp sức: ${c.p.name} được quyền mời một bạn trả lời tiếp`; d.appendChild(h);
  const ch = document.createElement("div"); ch.className = "oral-chips"; ch.style.marginTop = "8px";
  for (const q of cand) { const b = document.createElement("button"); b.type = "button"; b.textContent = q.name; b.onclick = () => { if (oralS && !oralS.spinning) oralShow(q); }; ch.appendChild(b); }
  d.appendChild(ch); st.appendChild(d); oralSay("Em " + c.p.name + " được quyền gọi bạn tiếp theo");
}
function oralRescue(c, rb, rv) {
  if (!oralS) return;
  c.helped = c.helped || new Set();
  const cand = oralPresent().filter((p) => p.id !== c.p.id && !c.helped.has(p.id));
  if (!cand.length) { toast("Không còn bạn nào để cứu trợ"); return; }
  const h = oralChoose(cand); c.helped.add(h.id); rb.disabled = true;
  rv.innerHTML = `<div class="oral-rname"></div>`; const nm = rv.firstChild;
  oralCycle(cand.length, cand.indexOf(h), 1400, (j) => { nm.textContent = "🆘 " + cand[j].name; }, () => {
    rb.disabled = false; rb.textContent = "🆘 Gọi bạn cứu trợ khác"; nm.textContent = "🆘 Bạn cứu trợ: " + h.name; oralSay("Mời em " + h.name + " trả lời giúp bạn");
    const r = document.createElement("div"); r.className = "oral-mark";
    const ok = document.createElement("button"); ok.type = "button"; ok.className = "btn small"; ok.textContent = "⭐ Giúp đúng";
    const no = document.createElement("button"); no.type = "button"; no.className = "btn small"; no.textContent = "Chưa đúng";
    ok.onclick = () => { oralS.stars.push({ uid: h.id, name: h.name, helped: c.p.name }); oralSide(); r.remove(); nm.textContent += " ⭐"; toast("Ghi nhận ⭐ cứu trợ cho " + h.name); };
    no.onclick = () => { r.remove(); nm.textContent += " – chưa đúng"; };
    r.append(ok, no); rv.appendChild(r);
  });
}
async function oralCfgSave(patch) {
  const cls = oralS.cls, id = oralCfgId(cls), cur = oralCfgOf(cls) || {};
  const doc = { cls, kind: "cfg", teams: patch.teams || cur.teams || [], cols: patch.cols || cur.cols || 6, seats: patch.seats || cur.seats || [], by: auth.id, at: Date.now() };
  const i = oralCfgDocs.findIndex((d) => d.id === id); if (i >= 0) oralCfgDocs[i] = { id, ...doc }; else oralCfgDocs.push({ id, ...doc });
  oralCfgRender(); oralDraw();
  try { await db.doc("oralcls/" + id).set(doc); } catch (er) { toast("Không lưu được (" + (er?.code || "lỗi") + ")"); }
}
function oralCfgRender() {
  const body = $("oralCfgBody"); if (!body || !oralS) return;
  if (!$("oralCfg").open) { body.innerHTML = ""; return; }
  const all = oralClassAll(), T = oralTeams(), L = oralSeats(), opt = (a, b, v) => { let h = ""; for (let i = a; i <= b; i++) h += `<option value="${i}"${i === v ? " selected" : ""}>${i}</option>`; return h; };
  body.innerHTML = `<h4></h4><div class="row"><label class="ex-clsf"><span>Số tổ</span><select data-nt>${opt(2, 8, T.length)}</select></label><button class="btn small" type="button" data-tn>Chia theo tên</button><button class="btn small" type="button" data-tr>Chia ngẫu nhiên</button><span class="hint">Bấm vào tên để chuyển em sang tổ kế tiếp.</span></div><div data-teams class="section-gap"></div>
    <h4>💺 Sơ đồ chỗ ngồi</h4><div class="row"><label class="ex-clsf"><span>Số chỗ mỗi hàng</span><select data-nc>${opt(3, 10, L.cols)}</select></label><button class="btn small" type="button" data-sn>Xếp theo tên</button><button class="btn small" type="button" data-sr>Xếp ngẫu nhiên</button><span class="hint">Bấm 2 chỗ để đổi chỗ cho nhau (kể cả chỗ trống).</span></div><div data-seats class="section-gap"></div>`;
  body.querySelector("h4").textContent = `👥 Chia tổ – lớp ${oralS.cls} (${all.length} em)`;
  const split = (ids, k) => { const t = Array.from({ length: k }, () => []); ids.forEach((id, i) => t[Math.floor(i * k / ids.length)].push(id)); return t.map((x) => ({ ids: x })); };
  const deal = (ids, k) => { const t = Array.from({ length: k }, () => []); ids.forEach((id, i) => t[i % k].push(id)); return t.map((x) => ({ ids: x })); };
  body.querySelector("[data-teams]").appendChild(oralTeamView(T, (id, i) => { const t = T.map((x) => x.filter((y) => y !== id)); t[(i + 1) % t.length].push(id); oralCfgSave({ teams: t.map((x) => ({ ids: x })) }); }).el);
  body.querySelector("[data-nt]").onchange = (e) => oralCfgSave({ teams: split(all.map((p) => p.id), +e.target.value) });
  body.querySelector("[data-tn]").onclick = () => oralCfgSave({ teams: split(all.map((p) => p.id), T.length) });
  body.querySelector("[data-tr]").onclick = () => oralCfgSave({ teams: deal(oralShuffle(all.map((p) => p.id)), T.length) });
  body.querySelector("[data-seats]").appendChild(oralSeatView(L, (i) => {
    if (oralS.seatSel < 0) { oralS.seatSel = i; oralCfgRender(); return; }
    const S = L.S.slice(), j = oralS.seatSel; oralS.seatSel = -1; [S[i], S[j]] = [S[j], S[i]]; oralCfgSave({ seats: S });
  }).el);
  body.querySelector("[data-nc]").onchange = (e) => oralCfgSave({ cols: +e.target.value, seats: L.S.filter(Boolean) });
  body.querySelector("[data-sn]").onclick = () => oralCfgSave({ seats: all.map((p) => p.id) });
  body.querySelector("[data-sr]").onclick = () => oralCfgSave({ seats: oralShuffle(all.map((p) => p.id)) });
}
(() => {
  let o = {}; try { o = JSON.parse(localStorage.getItem("gq_oralOpt") || "{}") || {}; } catch (e) {}
  try { const m = localStorage.getItem("gq_oralMode"); if (ORAL_MODES[m]) $("oralMode").value = m; } catch (e) {}
  $("oralTTS").checked = !!o.tts; $("oralNoRep").checked = !!o.norep; $("oralRelay").checked = !!o.relay;
  if (!window.speechSynthesis) { $("oralTTS").disabled = true; $("oralTTS").parentNode.title = "Trình duyệt này không hỗ trợ đọc tên"; }
  const save = () => { try { localStorage.setItem("gq_oralOpt", JSON.stringify({ tts: $("oralTTS").checked, norep: $("oralNoRep").checked, relay: $("oralRelay").checked })); } catch (e) {} };
  for (const id of ["oralTTS", "oralNoRep", "oralRelay"]) $(id).addEventListener("change", () => { save(); if (oralS) { oralRoundHint(); oralAltRender(); } if (id === "oralTTS" && $(id).checked) oralSay("Đã bật đọc tên"); });
  $("oralMode").addEventListener("change", () => { try { localStorage.setItem("gq_oralMode", $("oralMode").value); } catch (e) {} if (oralS && !oralS.spinning) { oralAltRender(); oralDraw(); } });
  $("oralRoundReset").addEventListener("click", () => { if (!oralS) return; oralRoundSave(new Set()); oralRoundHint(); oralAltRender(); toast("Đã bắt đầu lượt gọi mới"); });
  $("oralCfg").addEventListener("toggle", () => { if (oralS) { oralS.seatSel = -1; oralCfgRender(); } });
})();
'''
rep('$("oralOpen").addEventListener("click", oralOpen);', JS + '$("oralOpen").addEventListener("click", oralOpen);')
open(P, "w", encoding="utf-8").write(s); print("oral3 ok")
